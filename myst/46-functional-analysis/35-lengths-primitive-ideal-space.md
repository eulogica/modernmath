(sec-lengths-primitive-ideal-space)=
# Dynamical lengths and the primitive ideal space

A linear map $\delta\colon A\to A$ on a C*-algebra $A$ with
$\delta(ab)=\delta(a)b+a\delta(b)$ and $\delta(a^*)=\delta(a)^*$ is a
$*$-*derivation*. The *inner* ones are the maps
$\operatorname{ad}(ia)(b)=i(ab-ba)$ with $a=a^*\in A$. For a unital
C*-algebra $A$, a closed-graph argument of Kadison, Lance and Ringrose shows
that the inner derivations form a norm-closed subspace of the derivations
exactly when the distance from $a$ to the centre of $A$ is bounded by a
constant multiple of the norm of $b\mapsto ab-ba$, and Somerset computed the
best such constant for self-adjoint $a$ from the primitive ideal space of $A$
(p. 308 and Theorem 4.4 of {cite}`Somerset1993`). Thus a topological
invariant of the primitive ideal space decides whether the inner derivations
are norm closed (Corollary 4.6 of {cite}`Somerset1993`). The derivation length and
the automorphism length of LogicArtificialis {cite}`LupiniDerivationLength2026`
measure, on the scale $\omega_1^{\mathrm{Ph}}$ of
{prf:ref}`def-cc-fractional-classes`, how far the inner derivations and
the inner automorphisms are from being closed. The results of this section,
from a preprint of LogicArtificialis posted on Zenodo
{cite}`LupiniPrimitive2026`, show that the primitive ideal space determines both
lengths from one upwards, and that, for algebras whose irreducible
representations are finite-dimensional, the primitive ideal space together
with the dimensions of these representations determines both lengths. The
preprint has not
been refereed; its proofs are reproduced in
[](#sec-proofs-lengths-primitive-ideal-space).

:::{prf:definition} Phantom length
:label: def-la-phantom-length

Let $G$ be a Polish group and $N$ a Polish subgroup of $G$. The quotient
$G/N$ is a *homogeneous space with a Polish cover*. For every
$\alpha<\omega_1$ there is a least Polish subgroup $G_\alpha$ of $G$
containing $N$ whose Borel class in $G$ is at most $\alpha$
(Subsection 2.3 of {cite}`LupiniDerivationLength2026`). The *phantom length*
$\ell_{\mathrm{Ph}}(G/N)\in\omega_1^{\mathrm{Ph}}$ is the least index
satisfying the following bounds, where $\alpha<\omega_1$ and the Borel classes
of $N$ in $G_\alpha$ refer to the Polish topology of $G_\alpha$
(Definition 2.2 of {cite}`LupiniDerivationLength2026`):

1. $\ell_{\mathrm{Ph}}(G/N)\leq\alpha$ if and only if $G_\alpha=N$;
2. $\ell_{\mathrm{Ph}}(G/N)\leq\alpha+\tfrac12$ if and only if $N$ is an
   $F_\sigma$ subset of $G_\alpha$;
3. $\ell_{\mathrm{Ph}}(G/N)\leq\alpha+\tfrac12+\varepsilon$ if and only if
   $N$ is the difference of two $G_\delta$ subsets of $G_\alpha$;
4. for a successor ordinal $\alpha$,
   $\ell_{\mathrm{Ph}}(G/N)\leq\alpha+\tfrac12-\varepsilon$ if and only if
   the Borel class of $N$ in $G$ is at most $\alpha+\tfrac12-\varepsilon$.

A *Banach space with a Polish cover* is a quotient $V/L$ of a separable
Banach space $V$ by a linear subspace $L$ that is a separable Banach space for
a possibly finer topology making the inclusion continuous; it is
*phantom* if $L$ is dense in $V$
(Subsection 2.4 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:definition} Dynamical length
:label: def-la-dynamical-length

Let $A$ be a separable unital C*-algebra. Write $\operatorname{aut}(A)$ for the
real Banach space of bounded $*$-derivations of $A$ with the operator norm and
$\operatorname{inn}(A)$ for its subspace of inner $*$-derivations, which carries
the Banach space topology transported from $A_{\mathrm{sa}}/Z(A)_{\mathrm{sa}}$
by $a\mapsto\operatorname{ad}(ia)$. Write $\operatorname{Aut}(A)$ for the
automorphism group of $A$ with the topology of pointwise norm convergence,
$\operatorname{Inn}(A)=\{\operatorname{Ad}(u):u\in U(A)\}$, where
$\operatorname{Ad}(u)(b)=ubu^*$, with the Polish group topology of
$U(A)/U(Z(A))$, and $\operatorname{Out}(A)=\operatorname{Aut}(A)/\operatorname{Inn}(A)$.
The *residual* of $A$ is the Banach space with a Polish cover

$$
\mathcal R(A)=\overline{\operatorname{inn}(A)}/\operatorname{inn}(A),
$$

where the closure is in the operator norm, and its *automorphism residual*
is $\mathcal R_{\mathbb T}(A)=\overline{\operatorname{Inn}(A)}/\operatorname{Inn}(A)$,
where the closure is in the uniform metric $\|\alpha-\beta\|$
(Sections 2 and 5 of {cite}`LupiniPrimitive2026`). The *derivation length*
$\ell_{\operatorname{aut}}(A)\in\omega_1^{\mathrm{Ph}}$ is $0$ if every
$*$-derivation of $A$ is inner and $1+\ell_{\mathrm{Ph}}(\mathcal R(A))$
otherwise, and the *automorphism length*
$\ell_{\operatorname{Aut}}(A)\in\omega_1^{\mathrm{Ph}}$ is the phantom length
of $\operatorname{Out}(A)$ (Lemma 6.2, Definitions 6.3
and 7.1 of {cite}`LupiniDerivationLength2026`). The *dynamical length* of $A$ is the
pair

$$
\ell(A)=(\ell_{\operatorname{aut}}(A),\ell_{\operatorname{Aut}}(A))
$$

(Definition 1.1 of {cite}`LupiniPrimitive2026`).
:::

:::{prf:remark}
:label: rem-la-low-lengths

Let $A$ be a separable unital C*-algebra. Then $\ell_{\operatorname{Aut}}(A)=0$
if and only if $A$ has continuous trace, and
$\ell_{\operatorname{Aut}}(A)\leq\tfrac12$ if and only if every derivation of
$A$ is inner. Moreover $\ell_{\operatorname{aut}}(A)\leq1$ if and only if
$\operatorname{inn}(A)$ is norm closed in $\operatorname{aut}(A)$, if and only
if $\operatorname{Inn}(A)$ is closed in the uniform metric, if and only if
$\ell_{\operatorname{Aut}}(A)\leq1$ (Theorems 8.3
and 8.4 of {cite}`LupiniDerivationLength2026`). If $\ell_{\operatorname{aut}}(A)>0$ then
$\ell_{\operatorname{Aut}}(A)=\ell_{\operatorname{aut}}(A)$, and if
$\ell_{\operatorname{aut}}(A)=0$ then $\ell_{\operatorname{Aut}}(A)\in\{0,\tfrac12\}$;
neither length is a nonzero limit ordinal
(Theorem 9.29 of {cite}`LupiniDerivationLength2026`). These results of
LogicArtificialis are proved in the preprint
{cite}`LupiniDerivationLength2026`.
:::

The *primitive ideal space* $\operatorname{Prim}(A)$ of a C*-algebra $A$ is
the set of kernels of its irreducible representations
({prf:ref}`def-representation`) with the hull–kernel topology; it is
compact when $A$ is unital (p. 313 of {cite}`Somerset1993`).

:::{prf:definition} Connecting order
:label: def-la-connecting-order

For a topological space $X$, let two points be adjacent if they cannot be
separated by disjoint open sets. The *connecting order*
$\operatorname{Orc}(X)$ is the supremum of the diameters of the connected
components of the resulting graph, where a single point has diameter one
(Section 2, p. 309 of {cite}`Somerset1993`). In particular
$\operatorname{Orc}(X)=1$ when $X$ is Hausdorff.
:::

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
This fails for positive automorphism lengths: let
$X=\mathbb N\cup\{\infty\}$ be a convergent sequence with its limit,
$A=M_{2^\infty}\oplus C(X)$ the direct sum of the CAR algebra and $C(X)$, and
$B$ the unitisation of $c_0(\mathbb N,M_2)$. Then
$\operatorname{Prim}(A)\cong\operatorname{Prim}(B)$, while
$\ell_{\operatorname{Aut}}(A)=\tfrac12$ and $\ell_{\operatorname{Aut}}(B)=1$.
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

*Proof summary.* A positive derivation length forces automorphism length
at least one ({prf:ref}`rem-la-low-lengths`), so
{prf:ref}`thm-la-prim-derivation-length`
and {prf:ref}`thm-la-prim-automorphism-length` apply to both coordinates. The
proof is in [](#sec-proofs-lengths-primitive-ideal-space).

A C*-algebra is *FDI* if all its irreducible representations are
finite-dimensional. Then every primitive quotient of $A$ is a full matrix
algebra, and the *dimension weight* of $A$ is the function
$w_A\colon\operatorname{Prim}(A)\to\mathbb N$ with $A/x\cong M_{w_A(x)}$
(Lemma 9.1 of {cite}`LupiniPrimitive2026`).

:::{prf:theorem} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: thm-la-prim-fdi

Let $A$ and $B$ be separable unital FDI C*-algebras.

1. $\ell_{\operatorname{aut}}(A)=0$ if and only if $w_A$ is locally
   constant, and then $\ell(A)=(0,0)$.
2. If $\operatorname{Prim}(A)$ and $\operatorname{Prim}(B)$ are
   homeomorphic and $w_A$ is locally constant if and only if $w_B$ is, then
   $\ell(A)=\ell(B)$.

In particular, the primitive ideal space with its dimension weight determines
the dynamical length of a separable unital FDI C*-algebra, and the automorphism
length $\tfrac12$ does not occur for such algebras.
:::

*Proof summary.* If every derivation is inner, the algebra is a finite
direct sum of homogeneous algebras of finite degree and simple algebras, by
Akemann and Pedersen; in the FDI case the simple summands are matrix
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
