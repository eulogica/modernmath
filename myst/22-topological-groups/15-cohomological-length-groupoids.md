(sec-cohomological-length-groupoids)=
# Cohomological length of groupoids

The first cohomology of a groupoid ([](#sec-topological-groupoids)) is
the quotient of the cocycles by the coboundaries. When the coboundaries do not
form a closed subgroup of the Polish group of cocycles, this quotient forgets
how closely a cocycle can be approximated by coboundaries. LogicArtificialis
keeps this information by regarding the cohomology as a group with a Polish
cover and measuring it by its phantom length
({prf:ref}`def-la-phantom-length`), a countable, possibly fractional,
ordinal. The results of this section, from a preprint of LogicArtificialis
posted on Zenodo {cite}`LupiniGroupoidLength2026`, compare three versions of
this length for a locally compact Polish groupoid with compact unit space: with
real coefficients, with bounded real coefficients and with coefficients in the
circle. Passing from real to circle coefficients preserves the length exactly;
the bounded real length differs from it only in three low pairs of values, two
of which cannot occur when the source map is open, in particular for étale
groupoids and so for the Weyl groupoids of Cartan pairs. For these, once the
circle length is at least $1$, all the lengths agree with the derivation and
automorphism lengths of [](#sec-derivation-automorphism-length). The preprint has not been
refereed; its proofs are reproduced in
[](#sec-proofs-cohomological-length-groupoids).

:::{prf:definition} Cohomological length
:label: def-la-cohomological-length

Let $G$ be a locally compact Polish groupoid and $M$ a Polish abelian group.
With the topology of uniform convergence on compact sets, every group of
continuous cochains $C^n(G;M)$ is a Polish group and the differentials are
continuous, so the cocycles $Z^n(G;M)$ form a closed subgroup. The coboundaries
$B^n(G;M)$ need not be closed, but carry the Polish group topology that makes
$d^{n-1}\colon C^{n-1}(G;M)\to B^n(G;M)$ a quotient map, and the inclusion of
$B^n(G;M)$ in $Z^n(G;M)$ is continuous. Thus $H^n(G;M)=Z^n(G;M)/B^n(G;M)$ is a
group with a Polish cover. Its phantom length is the *cohomological length*
$\ell^n(G;M)\in\omega_1^{\mathrm{Ph}}$ of $G$ in degree $n$ with coefficients in
$M$ (Definition 3.1 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:definition} Bounded-real cohomological length
:label: def-la-bounded-cohomological-length

Let $G$ be a locally compact Polish groupoid with compact unit space. The bounded
continuous real $1$-cocycles $Z^1_{\mathrm b}(G;\mathbb{R})$ form a Banach space
for the supremum norm $\|c\|_\infty=\sup_{\gamma\in G}|c(\gamma)|$. Since the unit
space is compact, every real coboundary is bounded, and $B^1(G;\mathbb{R})$, with
the quotient Banach norm of $C(G^{(0)},\mathbb{R})$, is a subspace of
$Z^1_{\mathrm b}(G;\mathbb{R})$. Write $H^1_{\mathrm b}(G;\mathbb{R})
=Z^1_{\mathrm b}(G;\mathbb{R})/B^1(G;\mathbb{R})$, and let
$\operatorname{Ph}^0Z^1_{\mathrm b}(G;\mathbb{R})$ be the norm closure of
$B^1(G;\mathbb{R})$; the quotient
$\operatorname{Ph}^0H^1_{\mathrm b}(G;\mathbb{R})
=\operatorname{Ph}^0Z^1_{\mathrm b}(G;\mathbb{R})/B^1(G;\mathbb{R})$ is a phantom
Banach space with a Polish cover. The *bounded-real cohomological length* is
$\ell^1_{\mathrm b}(G;\mathbb{R})=0$ if $H^1_{\mathrm b}(G;\mathbb{R})=0$, and
otherwise

$$
\ell^1_{\mathrm b}(G;\mathbb{R})
=1+\ell_{\mathrm{Ph}}\bigl(\operatorname{Ph}^0H^1_{\mathrm b}(G;\mathbb{R})\bigr)
$$

(Definition 3.2 of {cite}`LupiniGroupoidLength2026`). The shift by one places it on the
same scale as $\ell^1(G;\mathbb{R})$ (compare {prf:ref}`prop-la-gcl-first-solecki`).
:::

:::{prf:proposition} LogicArtificialis {cite}`LupiniGroupoidLength2026`
:label: prop-la-gcl-first-solecki

Let $G$ be a locally compact Polish groupoid with compact unit space. The first
Solecki subgroup of $B^1(G;\mathbb{R})$ in $Z^1(G;\mathbb{R})$ is the norm closure
$\operatorname{Ph}^0Z^1_{\mathrm b}(G;\mathbb{R})$ of $B^1(G;\mathbb{R})$ in the
bounded cocycles, and the first Solecki subgroup of $B^1(G;\mathbb{T})$ in
$Z^1(G;\mathbb{T})$ is the closure of $B^1(G;\mathbb{T})$ for the uniform metric;
in both cases the canonical Polish topology is the uniform one. Consequently
$\operatorname{Ph}^1H^1(G;\mathbb{R})=\operatorname{Ph}^0H^1_{\mathrm b}(G;\mathbb{R})$
(Proposition 3.3 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`prop-gcl-first-uniform-solecki-subgroups`.
:::

*Proof summary.* A bounded cocycle $c$ has the potential $h=(p+q)/2$, where
$p$ and $q$ are the supremum and the infimum of $c$ on the range fibres: $h$ is
universally measurable, $\|h\|_\infty\leq\|c\|_\infty/2$ and $c=h\circ r-h\circ s$.
Integrating $h$ against the measures that represent continuous functionals,
the Hahn–Banach theorem places $c$ in the compact-open closure of the
coboundaries of continuous functions of norm at most $\|c\|_\infty/2$. Solecki's
formula for the first Solecki subgroup then identifies it with the norm closure
of the coboundaries, and the Lusin–Souslin theorem and the uniqueness of Polish
group topologies identify the canonical topology with the uniform one. The circle
case reduces to the real one through the principal argument of cocycles close
to $1$. The proof is in
[](#sec-proofs-cohomological-length-groupoids).

:::{prf:theorem} LogicArtificialis {cite}`LupiniGroupoidLength2026`
:label: thm-la-gcl-closed-range

Let $G$ be a locally compact Polish groupoid with compact unit space $X$, and let
$I_{\mathbb{R}}$ be the continuous real functions on $X$ that are constant on
orbits. The following are equivalent
(Theorem 3.6 of {cite}`LupiniGroupoidLength2026`):

1. $\ell^1(G;\mathbb{R})=0$, that is, $B^1(G;\mathbb{R})$ is closed in
   $Z^1(G;\mathbb{R})$;
2. there are a compact set $K\subseteq G$ and a constant $C>0$ such that
   
   
   $\inf_{a\in I_{\mathbb{R}}}\|f-a\|_\infty\leq
     C\sup_{\gamma\in K}|f(r(\gamma))-f(s(\gamma))|$
   
    for every $f\in C(X,\mathbb{R})$;
3. $\ell^1(G;\mathbb{T})=0$, that is, $B^1(G;\mathbb{T})$ is closed in
   $Z^1(G;\mathbb{T})$.

:::

:::{prf:proof}
This is {prf:ref}`thm-gcl-compact-open-real-closed-range`; the projection
$\pi_{\mathrm c}$ fixes every value at most $1$, so the projected and the
unprojected lengths vanish together.
:::

*Proof summary.* If the real coboundaries are closed, the open mapping theorem
applied to $f\mapsto f\circ r-f\circ s$ on $C(X,\mathbb{R})/I_{\mathbb{R}}$ gives
the inequality in (2), and conversely the inequality turns a compact-open
convergent sequence of coboundaries into a uniformly convergent sequence of
potentials. For the circle, the inequality lets one correct the potentials by
invariant functions so that they converge uniformly; conversely, if (2) failed,
exponentiating suitable small real functions would contradict the continuity of
the inverse of the quotient map onto the closed group $B^1(G;\mathbb{T})$. The
proof is in [](#sec-proofs-cohomological-length-groupoids).

:::{prf:proposition} LogicArtificialis {cite}`LupiniGroupoidLength2026`
:label: prop-la-gcl-zero-half

Let $G$ be a locally compact Polish groupoid with compact unit space. The
following are equivalent (Proposition 3.23 of {cite}`LupiniGroupoidLength2026`):

1. $H^1_{\mathrm b}(G;\mathbb{R})=0$, that is, $\ell^1_{\mathrm b}(G;\mathbb{R})=0$;
2. $B^1(G;\mathbb{R})$ is an $F_\sigma$ subset of $Z^1(G;\mathbb{R})$, that is,
   $\ell^1(G;\mathbb{R})\leq\tfrac12$;
3. $B^1(G;\mathbb{T})$ is an $F_\sigma$ subset of $Z^1(G;\mathbb{T})$, that is,
   $\ell^1(G;\mathbb{T})\leq\tfrac12$.

When they hold, $\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})\in\{0,\tfrac12\}$; when
they fail, both lengths are at least $\tfrac12+\varepsilon$.
:::

:::{prf:proof}
This is {prf:ref}`prop-gcl-value-zero-half-equivalence`, in which the
projection $\pi_{\mathrm c}$ fixes every value involved.
:::

*Proof summary.* If every bounded cocycle is a coboundary, $B^1(G;\mathbb{R})$
is the union of the compact-open closed sets of cocycles of norm at most $n$, and
exponentiation is a homeomorphism from a small closed ball onto a closed set of
circle cocycles, so both coboundary groups are $F_\sigma$. Conversely, the Baire
category theorem gives a closed identity neighbourhood of the coboundaries; the
approximation of {prf:ref}`prop-la-gcl-first-solecki` then puts $e^{itc}$
among the circle coboundaries for uncountably many $t$, for every bounded cocycle
$c$, and a radial rigidity lemma gives that $c$ is a coboundary. Equality at $0$
is {prf:ref}`thm-la-gcl-closed-range`. The proof is in
[](#sec-proofs-cohomological-length-groupoids).

:::{prf:theorem} LogicArtificialis {cite}`LupiniGroupoidLength2026`
:label: thm-la-gcl-coefficients

Let $G$ be a locally compact Polish groupoid with compact unit space, and give the
cocycle groups $E=Z^1(G;\mathbb{R})$ and $F=Z^1(G;\mathbb{T})$ the compact-open
topology. For every $2\leq\eta<\omega_1$, $B^1(G;\mathbb{R})$ is
$\boldsymbol{\Sigma}^0_\eta$ in $E$ if and only if $B^1(G;\mathbb{T})$ is
$\boldsymbol{\Sigma}^0_\eta$ in $F$. Consequently
$\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})$ in $\omega_1^{\mathrm{Ph}}$
(Theorem 4.1 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-gcl-additive-coefficients`.
:::

*Proof summary.* On the closed set of bounded cocycles of norm at most $a<\pi$,
exponentiation $c\mapsto e^{ic}$ is a homeomorphism onto a closed set of circle
cocycles whose image of the real coboundaries contains an identity neighbourhood
of the circle coboundaries; countably many translates give the forward
implication. For the converse, a real cocycle $c$ with $e^{itc}$ a circle
coboundary for uncountably many $t$ is a coboundary, and the category quantifier
transfers the Borel class back. The equality of the lengths is first proved up to
the projection that identifies $\sigma+\tfrac12-\varepsilon$ with
$\sigma+\tfrac12$ for successors $\sigma$, from a stagewise comparison of the
canonical filtrations under exponentiation; the additive equivalence then
separates the two values in each identified pair. The proof is in
[](#sec-proofs-cohomological-length-groupoids).

:::{prf:theorem} LogicArtificialis {cite}`LupiniGroupoidLength2026`
:label: thm-la-gcl-open-source

Let $G$ be a locally compact Polish groupoid with compact unit space and open
source map. If $H^1_{\mathrm b}(G;\mathbb{R})\neq0$, then neither
$B^1(G;\mathbb{R})$ nor $B^1(G;\mathbb{T})$ is $\boldsymbol{\Sigma}^0_3$ in the
corresponding cocycle group. In particular $\ell^1(G;\mathbb{R})\geq1$ and
$\ell^1(G;\mathbb{T})\geq1$. No assumption of effectiveness, étaleness or a Haar
system is needed (Theorem 3.42 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-gcl-open-source-exclusion`; since $\pi_{\mathrm c}$ is
monotone and fixes $1$, a projected length is at least $1$ exactly when the
length is.
:::

*Proof summary.* If $H^1_{\mathrm b}(G;\mathbb{R})\neq0$, the bounded map
$f\mapsto f\circ r-f\circ s$ into the bounded cocycles is not onto, which gives a
bounded cocycle $c$ at positive distance from the coboundaries of functions in the
unit ball. Openness of the source map makes the potential
$p(x)=\sup_{r(\gamma)=x}c(\gamma)$ lower semicontinuous, hence an increasing limit
of continuous functions. Disjoint positive blocks of these approximations,
selected with Rosenthal's disjointness lemma, give a map $T$ from the bounded real
sequences to the cocycles that sends the null sequences to coboundaries and is
bounded below. If the coboundaries were $\boldsymbol{\Sigma}^0_3$, the Baire
category theorem on a product cube would make a norm-separable set comeager,
which is impossible. The proof is in
[](#sec-proofs-cohomological-length-groupoids).

:::{prf:theorem} LogicArtificialis {cite}`LupiniGroupoidLength2026`
:label: thm-la-gcl-value-pairs

Let $G$ be a locally compact Polish groupoid with compact unit space, and put
$\rho=\ell^1_{\mathrm b}(G;\mathbb{R})$ and $\tau=\ell^1(G;\mathbb{T})$, which
equals $\ell^1(G;\mathbb{R})$. The only possible pairs $(\rho,\tau)$ with
$\rho\neq\tau$ are

$$
(0,\tfrac12),\qquad(1,\tfrac12+\varepsilon),\qquad(\tfrac32,\tfrac32-\varepsilon).
$$

The first is realized (see also {prf:ref}`ex-la-gcl-rotation`); the second and the third
are excluded when the source map is open, so that for groupoids with open source
map $\rho>0$ implies $\rho=\tau$, and $\rho=0$ implies $\tau\in\{0,\tfrac12\}$.
Neither $\rho$ nor $\tau$ is a nonzero limit ordinal
(Theorem 4.3 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-gcl-value-pairs`.
:::

*Proof summary.* Write $Y$ for the norm closure of the real coboundaries in
the bounded cocycles, so that $\rho=1+b$ with $b=\ell_{\mathrm{Ph}}(Y/B^1(G;\mathbb{R}))$
when $H^1_{\mathrm b}(G;\mathbb{R})\neq0$. If $H^1_{\mathrm b}(G;\mathbb{R})=0$,
{prf:ref}`prop-la-gcl-zero-half` gives $\tau\in\{0,\tfrac12\}$. If $b=0$,
the real coboundaries are closed in $Y$, which forces $\tau\in\{\tfrac12+\varepsilon,1\}$.
If $b>0$, a first-stage shift lemma for the uniform topology of $Y$ gives
$\tau=1+b=\rho$, except possibly for the pair $(\tfrac32,\tfrac32-\varepsilon)$.
In the two exceptional pairs above $0$ the coboundaries are
$\boldsymbol{\Sigma}^0_3$, which {prf:ref}`thm-la-gcl-open-source` excludes for
an open source map. A lemma on the bounded residual excludes nonzero limit
values. The proof is in [](#sec-proofs-cohomological-length-groupoids).

:::{prf:example} LogicArtificialis {cite}`LupiniGroupoidLength2026`
:label: ex-la-gcl-rotation

Let $\vartheta$ be irrational, let $T$ be the rotation of the circle $X=\mathbb{T}$ by
$e^{2\pi i\vartheta}$ and let $G=X\rtimes_T\mathbb{Z}$. Then
$\ell^1_{\mathrm b}(G;\mathbb{R})=0$ and
$\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})=\tfrac12$, which realizes the pair
$(0,\tfrac12)$ (Example 3.24 of {cite}`LupiniGroupoidLength2026`). Indeed $G$ is
minimal, so every bounded continuous real cocycle is a coboundary
({prf:ref}`thm-gottschalk-hedlund` and {prf:ref}`thm-renault-bounded-cocycles`),
while condition (2) of {prf:ref}`thm-la-gcl-closed-range` fails for the
functions $z\mapsto\operatorname{Re}(z^{n_k})$, where the $n_k$ are the
denominators of the continued fraction convergents of $\vartheta$.
:::

:::{prf:proof}
This is {prf:ref}`ex-gcl-best-irrational-rotation`; the projected values
$0$ and $\tfrac12$ found there are the lengths themselves.
:::

:::{prf:example} LogicArtificialis {cite}`LupiniGroupoidLength2026`
:label: ex-la-gcl-nonopen

Let $X=\{0\}\cup\{1/n:n\geq1\}$, and give the pair groupoid $X\times X$ the
topology in which the units $\{(x,x):x\in X\}$ keep the topology of $X$ and every
other arrow is isolated. This is a principal, hence effective, locally compact
Polish groupoid whose source map is not open, and the potential
$p(x)=\sup_{r(\gamma)=x}c(\gamma)$ of the bounded cocycle $c(x,y)=h(x)-h(y)$, with
$h(0)=0$ and $h(1/n)=(-1)^n$, is not lower semicontinuous. Here
$(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))=(1,1)$
(Example 3.43 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`ex-gcl-nonopen-source-effective`.
:::

:::{prf:corollary} LogicArtificialis {cite}`LupiniGroupoidLength2026`
:label: cor-la-gcl-cartan

Let $A$ be a separable unital C*-algebra, let $D$ be a Cartan subalgebra of $A$
(Definition 5.1 of {cite}`Renault2008`), and let $G$ be the Weyl groupoid of the pair
$(A,D)$ (Definition 4.11 of {cite}`Renault2008`). Then $G$ is a second countable,
locally compact Hausdorff, topologically principal étale groupoid
(Theorem 5.9 of {cite}`Renault2008`), whose unit space, the spectrum of $D$, is compact
because $D$ contains the unit of $A$; so the conclusions of
{prf:ref}`thm-la-gcl-value-pairs` for open source maps hold. If moreover
$\ell^1(G;\mathbb{T})\geq1$, equivalently $\ell^1_{\mathrm b}(G;\mathbb{R})>0$, then

$$
\ell^1_{\mathrm b}(G;\mathbb{R})=\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})
=\ell_{\mathrm{aut}}(A)=\ell_{\mathrm{Aut}}(A),
$$

and these also equal the setwise relative automorphism length
$\ell_{\mathrm{Aut}}(A|D)$ of Section 2 of {cite}`LupiniCartanLength2026`. In
particular the pair $(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))
=(1,\tfrac12+\varepsilon)$ never occurs for a separable unital Cartan pair
(Corollary 4.6 of {cite}`LupiniGroupoidLength2026`).
:::

:::{prf:proof}
The groupoid assertions are those of {prf:ref}`thm-gcl-value-pairs` for groupoids
with open source map, and the rest is
{prf:ref}`cor-gcl-open-source-cartan-value-pairs`.
:::

*Proof summary.* By Renault's reconstruction theorem $(A,D)$ is the reduced
C*-algebra of a twist over its Weyl groupoid, with $D$ the functions on the unit
space; the groupoid is étale, so its source map is open, and its unit space is
compact because $D$ is unital. Being Hausdorff and topologically principal, it is
effective ({prf:ref}`prop-effective-topologically-principal`). The
groupoid assertions are {prf:ref}`thm-la-gcl-value-pairs`, and the
operator-algebraic equalities follow from the comparison of cohomological,
derivation and automorphism lengths in Theorem 4.1(4) of {cite}`LupiniCartanLength2026`
together with {prf:ref}`thm-la-gcl-coefficients`. The proof is in
[](#sec-proofs-cohomological-length-groupoids).

:::{prf:remark} The two exceptional pairs
:label: rem-la-gcl-open-problems

The preprint asks whether a locally compact Polish groupoid with compact unit
space realizes either of the pairs
$(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))=(1,\tfrac12+\varepsilon)$
or $(\tfrac32,\tfrac32-\varepsilon)$; by {prf:ref}`thm-la-gcl-open-source` such a
groupoid would have a source map that is not open
(Question 3.44 and Problem 4.8 of {cite}`LupiniGroupoidLength2026`). A later preprint
of LogicArtificialis answers both questions: the first pair is realized by a
principal groupoid on the circle whose source map is not open
({prf:ref}`thm-la-dlc-exceptional-pair`), and the second pair never occurs
({prf:ref}`cor-la-dlc-no-lower-pair`).
:::
