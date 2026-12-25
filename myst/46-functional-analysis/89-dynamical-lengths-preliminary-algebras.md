(sec-dynamical-lengths-preliminary-algebras)=
# Dynamical lengths of preliminary algebras

The automorphism length of a separable C*-algebra is an ordinal, or a fractional value between
two ordinals, that measures how far its inner automorphisms are from being a closed subgroup of
its automorphism group ({prf:ref}`def-la-spr-ranks`). This page determines its values for the
*preliminary* algebras, whose irreducible representations are all finite-dimensional. Even where
the dimension of these representations is constant, an automorphism that is locally implemented
by unitaries need not be implemented by a unitary multiplier. The main result says exactly which
triples the automorphism length forms with the Fell rank and the Pedersen rank of
[](#sec-spectral-ranks) ({prf:ref}`thm-la-spr-classification`): every ordinal and every
half-stage value of the automorphism length already occurs for algebras whose irreducible
representations all have dimension two, the upper fractional values need a genuine jump of the
dimension, and a Fell rank larger than one forces length at least one. For a unital preliminary
algebra the automorphism length is equal to the derivation length, and the positive values are
those of the separable unital AF algebras ({prf:ref}`thm-la-spr-unital`).

The scale of lengths and the tests for its values are recalled in [](#sec-spr-solecki). An
algebra of length less than one has continuous trace, and the length of an algebra with
continuous trace is an ordinal or a half-stage value ([](#sec-spr-exclusions)). For the other
algebras, the unitary multipliers that implement automorphisms are compared with scalar
functions. An incidence map records the differences of a function along the edges of a relation,
for functions with values in the real numbers ([](#sec-spr-real-incidence)) or in the circle
([](#sec-spr-circle)); its canonical stages, carried over to the inner automorphisms, exclude
the lower fractional values ([](#sec-spr-stone) and [](#sec-spr-bridge)). Homogeneous algebras
realise the ordinals and the half-stage values ([](#sec-spr-homogeneous)), and the boundary
algebras of incidence systems the upper fractional values ([](#sec-spr-upper-scalar) and
[](#sec-spr-upper-transport)). [](#sec-spr-assembly) combines them into the classification, and
[](#sec-spr-unital) treats the unital algebras.

(sec-spr-notation-main-results)=
## Notation and main results

In this subsection and those that follow, preliminary and liminary algebras are the
preliminary and the liminal algebras of {prf:ref}`def-type-i-continuous-trace`,
$r(A)=\operatorname{rk}_F(A)$ and $p(A)=\operatorname{rk}_P(A)$ are the ranks of
{prf:ref}`def-la-spr-ranks`, and $q(A)$ is the automorphism length defined there.
For unital $A$, $d(A)=\ell_{\operatorname{aut}}(A)$ and $q(A)=\ell_{\operatorname{Aut}}(A)$
({prf:ref}`def-la-dynamical-length`), and the set $\mathcal V$ of
{eq}`eq-spr-positive-dynamical-values` below is the set $V_{\mathsf{AF}}$ of
{prf:ref}`def-la-afs-spectra`.

From here on, C*-algebras are separable, and the algebras occurring
in the classification are nonzero. We use *preliminary* for the
finite-dimensional irreducibility condition.

(sec-spr-the-three-invariants)=
### The three invariants

Write $X=\operatorname{Prim}(A)$ and $w_A(x)=\dim H_x$, where
$\pi_x:A\to B(H_x)$ is an irreducible representation with kernel $x$.
For a positive finite weight $w$ on $X$, remove the open locus on which
$w$ is locally constant, repeat the operation in the remaining closed
space, and intersect at limit stages. If a point $x$ is removed at stage
$o_w(x)$, its weighted rank is $\omega o_w(x)+w(x)$. The dimension-weight
*Pedersen rank* is

$$
                 p(A)=\sup_{x\in X}\bigl(\omega o_{w_A}(x)+w_A(x)\bigr).
$$

The finite part matters: $p(M_n)=n$. This is the rank of one weight,
rather than the supremum of the ranks of the weights of all
elements $a\in A$. Restricting the latter supremum to positive elements
does not change it, since $w_a=w_{a^*a}$. Those two conventions need not agree, as
{prf:ref}`rem-spr-dimension-convention` shows.

The *Fell rank* permits a local change of the weight. For $a\in A_+$ put
$w_a(x)=\operatorname{rank}\pi_x(a)$. A positive local section at $x$ is a pair $(U,a)$ with $U$
an open neighbourhood of $x$ on which $0<w_a<\infty$. The point Fell rank is the least weighted
rank of such a section, and $r(A)$ is the supremum of the point Fell ranks. Thus $r(A)=1$ is
precisely Fell's local rank-one condition, which defines the Fell algebras
({prf:ref}`def-fell-algebra`). [](#sec-spectral-ranks) gives the rank arguments and the
realising algebras, and [](#sec-spr-automorphism-lengths-of-the-rank-examples) the automorphism
lengths of these algebras, which are needed here.

For the third invariant, give $\operatorname{Aut}(A)$ the point-norm topology and set

$$
N_A=\operatorname{Inn}(A)=\{\operatorname{Ad} u:u\in U(M(A))\},\qquad
 G_A=\overline{N_A}^{\operatorname{Aut}(A)}.
$$

The strict topology makes $U(M(A))$ a Polish group; the intrinsic Polish topology on $N_A$ is
the quotient by $U(Z(M(A)))$. The Solecki subgroups of this inclusion
({prf:ref}`def-cc-solecki-subgroups`) form a decreasing transfinite sequence of Polishable
subgroups, beginning with $G_A$, whose successor is the least relative $\Pi^0_3$ subgroup
containing $N_A$. The *automorphism length*

$$
q(A)=\ell_{\operatorname{Ph}}(\operatorname{Aut}(A)/N_A)=\ell_{\operatorname{Ph}}(G_A/N_A)
$$

records both the stage at which the denominator is reached and its
terminal Borel class. Length zero means that $N_A$ is closed. In the
scale, $\alpha+\tfrac12$ records a terminal $F_\sigma$ condition,
while $\alpha+\tfrac12+\varepsilon$ records the proper difference
class $D(\Pi^0_2)\setminus\Sigma^0_2$. At a successor base there is
also a lower fractional symbol $\sigma+\tfrac12-\varepsilon$, selected by an
additional ambient additive test. The symbols $\tfrac12$ and
$\varepsilon$ are formal ordered labels, not ordinals or real
parameters. [](#sec-spr-solecki) defines the scale and length, and gives the exact tests.

For a preliminary algebra, we call the rank pair $(r(A),p(A))$ its
*frank* and the triple

$$
                 \operatorname{frank}^{\mathrm{full}}(A)=(r(A),p(A),q(A))
$$

its *full frank*. This definition applies whether or not $A$ is
unital.

(sec-spr-the-classification)=
### The classification

Put

$$
\begin{aligned}
 \mathcal F&=\{\omega\alpha+1:\alpha<\omega_1\}
 \cup\{\omega\lambda:0<\lambda<\omega_1\text{ is a limit ordinal}\},\\
 \mathcal Q_0&=\{\alpha,\alpha+\tfrac12:\alpha<\omega_1\},\qquad
 \mathcal Q_+=\{\alpha+\tfrac12+\varepsilon:0<\alpha<\omega_1\}.
\end{aligned}
$$

All products in $\mathcal F$ are ordinal products on the left:
$\omega\alpha=\omega\cdot\alpha$. The sets $\mathcal Q_0$ and $\mathcal Q_+$ are subsets of the
scale $\omega_1^{\mathrm{Ph}}$ ({prf:ref}`def-la-phantom-length`).

By {prf:ref}`thm-la-spr-classification`, one may start with any spectral-rank pair
$\rho\in\mathcal F$, $\rho\leq\beta<\omega_1$, and any length
$q\in\mathcal Q_0\cup\mathcal Q_+$. Only three combinations are ruled
out: nonzero length at Pedersen rank one, length below one at Fell
rank greater than one, and an upper fractional length at Pedersen rank
at most $\omega$. The first restriction reflects commutativity when
$p(A)=1$; the other two express the sharp spectral thresholds for
automorphism complexity. Beyond them the three invariants are independent.

The bound for upper fractional values is sharp in a particularly concrete form:
they occur on unital two-subhomogeneous Fell AF algebras of rank pair
$(1,\omega+1)$. The ordinary values have a different realisation:
every $q\in\mathcal Q_0$ occurs on a degree-two homogeneous algebra
of rank pair $(1,2)$. In particular finite-dimensional irreducible
fibres and a constant dimension function do not bound the transfinite
automorphism complexity. Compactness of the spectrum would change this
picture: the noncompact telescope in the homogeneous construction is
what permits an obstruction to persist through arbitrarily many stages.

(sec-spr-the-unital-comparison)=
### The unital comparison

Unitality changes the dynamical spectrum. Let $d(A)$ be the derivation
length: it is zero when every bounded $*$-derivation is inner, and
otherwise it is one plus the phantom length of the norm-closure of the
inner derivations modulo the inner derivations. The shift is left
ordinal addition. [](#sec-spr-unital) recalls the precise cover;
the entire normed space of derivations need not be separable.
For a unital algebra $M(A)=A$, so the inner automorphisms are
implemented by the norm-Polish group $U(A)$.

In this class the comparison theorem and the zero-endpoint argument
below give $d(A)=q(A)$. Zero occurs exactly when the dimension weight
is locally constant, or equivalently when $\ell_P(A)=1$. The positive
values are

$$
\mathcal V=
 \{\gamma+1:\gamma<\omega_1\}
 \cup\{\alpha+\tfrac12,\alpha+\tfrac12+\varepsilon:0<\alpha<\omega_1\}.
$$ (eq-spr-positive-dynamical-values)

Every such value occurs at rank pair $(1,\omega+1)$ on a unital
$2$-subhomogeneous Fell AF algebra with Pedersen length two.
{prf:ref}`prop-spr-zero-profile` and
{prf:ref}`thm-spr-unital-dynamics` give the exact statements and show
that this rank pair is coordinatewise minimal for positive unital
dynamics. The complete full-frank classification in
{prf:ref}`thm-la-spr-classification` ranges over all preliminary algebras;
its realising algebras need not be unital, and it does not classify
every unital full frank.

(sec-spr-solecki)=
## Polish presentations and phantom length

We collect the parts of the Polishable-subgroup theory used in both
directions of the classification. The intrinsic topology on a denominator
must be retained throughout: an algebraic identification of quotient
groups does not suffice to identify canonical stages. The facts that this
section recalls without proof are the results on Polish subgroups that the
classification uses.

A subgroup is *Polishable* when it has a Polish group topology with
the same Borel sets as its relative Borel structure. This topology is
unique. All denominators below have this topology. If $N$ is a Polishable
normal subgroup of $G$, its canonical stages are
$G_0=\overline N^G$, $G_{\alpha+1}=s_1^N(G_\alpha)$, and
$G_\lambda=\bigcap_{\alpha<\lambda}G_\alpha$ with the projective
Polish topology at a countable limit. The first stage is the least
$\Pi^0_3$ subgroup containing $N$. Its topology has an identity
neighbourhood basis consisting of the relative closures of intrinsic
identity neighbourhoods of $N$. The denominator is dense at every
stage. These facts imply

$$
s_\alpha^N(s_\gamma^N(G))=s_{\gamma+\alpha}^N(G),
$$

with *left* ordinal addition, as well as functoriality under
continuous homomorphisms that carry denominators into denominators.
We use $D(\Pi^0_2)$ for differences of two $G_\delta$ sets.

(sec-spr-the-scale-and-endpoint-dictionary)=
### The scale and endpoint dictionary

The scale $\omega_1^{\mathrm{Ph}}$ contains every countable ordinal
$\alpha$, the half-stage symbol $\alpha+\tfrac12$, the upper fractional
symbol $\alpha+\tfrac12+\varepsilon$, and, for each positive successor
$\sigma$, the lower fractional symbol $\sigma+\tfrac12-\varepsilon$.
If $\lambda$ is zero or a countable limit, its order is specified by

$$
\lambda<\lambda+\tfrac12<\lambda+\tfrac12+\varepsilon<\lambda+1,
$$

and at a successor base by

$$
\sigma<\sigma+\tfrac12-\varepsilon<\sigma+\tfrac12
       <\sigma+\tfrac12+\varepsilon<\sigma+1.
$$

The ordinal intervals retain their usual order. The fractional symbols
are formal labels. Left addition extends by
$\beta+(\alpha+\tfrac12\pm\varepsilon)
=(\beta+\alpha)+\tfrac12\pm\varepsilon$ whenever defined, and similarly
for half-stage symbols; this convention alone makes no assertion about
canonical stages.

For completeness, the assigned global pointclasses are as follows,
where $\lambda$ is zero or limit and $n\geq1$:

$$
\begin{array}{c|c}
\theta&\Gamma_\theta\\\hline
\lambda&\Pi^0_{1+\lambda}\\
\lambda+\tfrac12&\Sigma^0_{1+\lambda+1}\\
\lambda+\tfrac12+\varepsilon&D(\Pi^0_{1+\lambda+1})\\
\lambda+n&\Pi^0_{1+\lambda+n+1}\\
\lambda+n+\tfrac12-\varepsilon&
   \Pi^0_{1+\lambda+n+1}\cup\Sigma^0_{1+\lambda+n+1}\\
\lambda+n+\tfrac12\ ,\ \lambda+n+\tfrac12+\varepsilon&
   D(\Pi^0_{1+\lambda+n+1})
\end{array}
$$

Here a union of pointclasses means membership in either class.
The Borel length $\ell_\Delta(G/N)$ is the least $\theta$ with
$N\in\Gamma_\theta(G)$. At a successor the two last assigned classes
coincide; their distinction is recorded by the relative tests below.

For a Polishable normal subgroup $N$ of a Polish group $G$, write
$S_\alpha=s^N_\alpha(G)$, with $S_0=\overline N^G$.
The *phantom length* $\ell_{\operatorname{Ph}}(G/N)$ is the least index in this
ordered scale whose test holds. The threshold tests are

$$
\ell_{\operatorname{Ph}}(G/N)\leq\alpha\iff S_\alpha=N,
 \qquad
 \ell_{\operatorname{Ph}}(G/N)\leq\alpha+\tfrac12
       \iff N\in\Sigma^0_2(S_\alpha),
$$

$$
\ell_{\operatorname{Ph}}(G/N)\leq\alpha+\tfrac12+\varepsilon
       \iff N\in D(\Pi^0_2)(S_\alpha).
$$

For a positive successor $\sigma$, the remaining threshold test is

$$
\ell_{\operatorname{Ph}}(G/N)\leq\sigma+\tfrac12-\varepsilon
\quad\Longleftrightarrow\quad
N\in\bigl(\Pi^0_{1+\sigma+1}\cup\Sigma^0_{1+\sigma+1}\bigr)(G).
$$

The rank of the canonical filtration is $\min\{\alpha:S_\alpha=N\}$. The exact lower fractional
value means that this rank is $\sigma+1$ and $N\in\Sigma^0_{1+\sigma+1}(G)$; it is not selected
by terminal $\Sigma^0_2$ membership alone. These tests are compatible and exhaustive by the
classification of the complexity classes of Polish subgroups, which is used here without proof.
By {prf:ref}`thm-dal-lupini-complexity`, $\ell_\Delta\leq\ell_{\operatorname{Ph}}$, with
equality except possibly for the pair
$(\ell_\Delta,\ell_{\operatorname{Ph}})
=(\sigma+\tfrac12,\sigma+\tfrac12+\varepsilon)$ at a
successor $\sigma$. In particular, a global difference class alone does not identify the
terminal relative class.

:::{prf:proposition}
:label: prop-spr-ds-prop-na

If $N$ is intrinsically non-Archimedean, the only possible phantom
lengths are countable ordinals and half-stage values
$\alpha+\tfrac12$. Every such value occurs for a non-Archimedean
Polishable subgroup of $(\mathbb Z/2)^{\mathbb N}$.
:::

:::{prf:proof}
For a non-Archimedean denominator the classification of the complexity classes excludes both terminal
$D(\Pi^0_2)\setminus\Sigma^0_2$ and the additional successor additive
case. For existence, apply {prf:ref}`thm-cc-complexitynap` with
nontrivial discrete base $\mathbb Z/2$. The multiplicative examples there give the ordinal
values. The examples denoted $Z_{1+\lambda+n}$ have rank
$\lambda+n+1$ and terminal $\Sigma^0_2$ denominator. When $n=0$
they have length $\lambda+\tfrac12$; when $n\geq1$, their global
difference complexity together with the excluded successor additive
case gives $\lambda+n+\tfrac12$. Zero is supplied by a closed subgroup.
:::

:::{prf:remark}
:label: rem-spr-the-scale-and-endpoint-dictionary

The discrete base group of these examples must be nontrivial, as $\mathbb Z/2$ is. In the case
$n\geq1$ the subscripts of the examples are $1+\lambda+n$, and not $1+\lambda$: they are the groups
$Z_{1+\lambda+n}$ and $F_{1+\lambda+n}$. Difference complexity at a
successor does not by itself distinguish the half-stage and upper fractional values;
the non-Archimedean terminal restriction does.
:::

The exact forest calculation will be used in [](#sec-spr-homogeneous), where the trees are
specified and realised by inverse towers. The canonical stages of the groups are those of
{prf:ref}`thm-cc-complexitynap`; that page adds the C*-algebraic realisation and its exact
transport of the denominator.

:::{prf:lemma}
:label: lem-spr-ds-lem-borel

Suppose a Borel map $f:G\to H$ induces a homomorphism
$F:G/N\to H/M$, where the denominators are normal and Polishable.
Then $f(S_\alpha)\subseteq T_\alpha$ for every $\alpha$, where
$T_\alpha=s^M_\alpha(H)$. If $F$ is an isomorphism, these maps give
bijections of the phantom subgroups, satisfy
$f^{-1}(T_\alpha)=S_\alpha$, and preserve phantom length. Moreover,
for every $1\leq\eta<\omega_1$ and
$\Gamma\in\{\Sigma^0_\eta,\Pi^0_\eta,
\Pi^0_\eta\cup\Sigma^0_\eta,D(\Pi^0_\eta)\}$,

$$
N\in\Gamma(S_\alpha)\quad\Longleftrightarrow\quad
M\in\Gamma(T_\alpha).
$$

The same equivalence holds in the original ambient groups $G$ and $H$.
:::

:::{prf:proof}
Set $K=f^{-1}(T_\alpha)$. The quotient homomorphism identity, rather
than any continuity of $f$, makes $K$ a Borel subgroup and gives

$$
x^{-1}y\in K\iff f(x)^{-1}f(y)\in T_\alpha.
$$

Thus $f$ is a Borel reduction of the coset relation of $K$ to that of $T_\alpha$. The
multiplicative potential-complexity criterion for *Borel* subgroups, which does not need the
Polishability of $K$, implies $K\in\Pi^0_{1+\alpha+1}(G)$. The canonical minimality theorem then
gives $S_\alpha\subseteq K$. Equivalently, the relative complexity theorem shows that
$K\cap S_\alpha$ is $G_\delta$ in $S_\alpha$, hence a closed subgroup containing the dense
subgroup $N$.

For an isomorphism, the idealistic-equivalence-relation lifting theorem
supplies a Borel lift $g$ of $F^{-1}$.
Applying the preceding argument in both directions proves
$f^{-1}(T_\alpha)=S_\alpha$ and equality of stage quotients.
The restrictions $f:S_\alpha\to T_\alpha$ and
$g:T_\alpha\to S_\alpha$ are Borel for the intrinsic Polish topologies:
each intrinsic Borel structure equals its ambient relative Borel
structure. The potential-complexity criterion, in both directions,
therefore preserves each of the stated pointclasses at every stage; membership in the union class
is membership in one of its two constituents. Applying the same
criterion to the original maps gives the ambient equivalences.
Thus all the tests defining phantom length are preserved.
:::

:::{prf:corollary} Closed-quotient comparison
:label: cor-spr-ds-cor-closed

Let $K\subseteq N$ be a closed normal subgroup of the Polish group $G$,
where $N$ is normal and Polishable. For the quotient map $p:G\to G/K$,
put $T_\alpha=s_\alpha^{N/K}(G/K)$. Then

$$
p^{-1}(T_\alpha)=s_\alpha^N(G),
$$

and the stage restriction of $p$ is a continuous open surjection for
the canonical Polish topologies. For every pointclass $\Gamma$ in
{prf:ref}`lem-spr-ds-lem-borel`,

$$
N\in\Gamma(s_\alpha^N(G))\quad\Longleftrightarrow\quad
N/K\in\Gamma(T_\alpha),
$$

also with the original ambient groups in place of the stages.
:::

:::{prf:proof}
The subgroup $K$ is closed in the
intrinsic topology of $N$, so $N/K$ is Polishable. Apply
{prf:ref}`lem-spr-ds-lem-borel` to $p$, which induces the natural quotient
isomorphism. Its restriction to each stage is a Borel surjective
homomorphism between Polish groups, hence continuous and open by
automatic continuity and the open mapping theorem. This also identifies
the stage topologies.
:::

:::{prf:remark}
:label: rem-spr-the-scale-and-endpoint-dictionary-2

No homomorphic refinement of the Borel lift is asserted or needed.
The subgroup identity for $K$ is the crucial extra input. An arbitrary
pointed Borel bijection of coset spaces need not preserve the stages:
there are counterexamples that swap two cosets.
An abstract group isomorphism without a Borel lift also gives no such
conclusion.
:::

(sec-spr-countable-structure-quotients)=
### Countable-structure quotients

:::{prf:lemma}
:label: lem-spr-ds-lem-cs

If the coset relation $E_N^G$ is classifiable by countable structures,
then $\ell_{\operatorname{Ph}}(G/N)$ is an ordinal or an half-stage value.
:::

:::{prf:proof}
We first show
that for every Polishable subgroup $K$ with $N\leq K\leq G$,

$$
N\in\Sigma^0_3(K)\quad\Longrightarrow\quad
               N\in\Sigma^0_2(K).
$$ (eq-spr-part1-eq)

The bounded-rank coding theorem and
classwise embedding for idealistic relations reduce the restriction $E_N^K$ to a Borel orbit
relation of $S_\infty$. The theorem that a
potentially $\Sigma^0_3$ Borel $S_\infty$ orbit relation is potentially
$\Sigma^0_2$, followed by the potential-complexity criterion, proves
{eq}`eq-spr-part1-eq`. In particular it applies to every canonical stage.

An upper fractional value would give
$N\in D(\Pi^0_2)(S_\alpha)\setminus\Sigma^0_2(S_\alpha)$,
contradicting {eq}`eq-spr-part1-eq`. For a lower fractional value at successor
$\sigma=\lambda+n$ with $n\geq1$, exact rank is $\sigma+1$ and
$N\in\Sigma^0_{1+\sigma+1}(G)$. The relative complexity theorem at stage $\sigma-1$ gives $N\in\Sigma^0_3(S_{\sigma-1})$.
By {eq}`eq-spr-part1-eq`, it is $\Sigma^0_2$ there, so
$s^N_1(S_{\sigma-1})=N$, contrary to rank $\sigma+1$.
:::

(sec-spr-exclusions)=
## Continuous trace and the low endpoints

Before addressing the general nonunital comparison, we isolate the
restrictions furnished by continuous trace. The multiplier derivation
dichotomy handles the first complexity threshold. A compact-exhaustion
argument then converts the remaining continuous-trace obstruction into
an inverse-limit difference subgroup. This gives the full endpoint
restriction in that class and disposes of the small Pedersen ranks.

:::{prf:theorem} Multiplier low-complexity restriction
:label: thm-spr-low-complexity

If $A$ is a separable preliminary algebra and $\operatorname{Inn}(A)$ is $\Sigma^0_3$ in
$\operatorname{Aut}(A)$, then $A$ has continuous trace. In particular $q(A)<1$
implies $r(A)=1$.
:::

:::{prf:proof}
We use the following precise nonunital form of the multiplier
derivation dichotomy:
if some derivation of a separable C*-algebra is not implemented by a
multiplier, the inner-equivalence relation on automorphisms is not
$\Sigma^0_3$. The inverse-image map
$(\alpha,\beta)\mapsto\alpha^{-1}\beta$ shows that
$\Sigma^0_3$ membership of $\operatorname{Inn}(A)$ would make this equivalence
relation $\Sigma^0_3$. The non-reducibility of $E_0^{\mathbb N}$ to
$\Sigma^0_3$ equivalence relations can be seen from
the non-Archimedean coset relation for
$\bigl((\mathbb Z/2)^{(\mathbb N)}\bigr)^\mathbb N\subseteq((\mathbb Z/2)^\mathbb N)^\mathbb N$. It is not potentially
$\Sigma^0_2$, since its denominator is not $F_\sigma$.
Indeed, a closed-set cover of that denominator, by Baire category
in its intrinsic product topology, would put an intrinsic cylinder
neighbourhood in one ambient closed set; its ambient closure contains
an unrestricted row and is not contained in the denominator.
Potential $\Sigma^0_3$ would force potential $\Sigma^0_2$, as it does for every
Borel orbit relation of $S_\infty$, a contradiction. Hence every derivation is multiplier inner.
By {prf:ref}`thm-only-inner-derivations`, $A$ is a direct sum of a
continuous-trace algebra and simple algebras. A simple preliminary algebra is
a full matrix algebra: any irreducible representation is faithful and
finite-dimensional. This makes the entire sum continuous trace.
The endpoint dictionary gives $\Sigma^0_3$ membership when $q(A)<1$,
and a continuous-trace algebra is Fell.
:::

We first record why the qualitative conclusion below also follows from the stable comparison.
The stabilisation map $\alpha\mapsto\alpha\otimes\mathrm{id}$ is continuous and reflects
multiplier-innerness. Indeed, if a unitary $v\in M(A\otimes\mathcal K)$ implements
$\alpha\otimes\mathrm{id}$, its multiplier extension fixes $p=1\otimes e$ for a rank-one
projection $e\in\mathcal K$. Thus $v$ commutes with $p$, and $pvp$ is a unitary in
$pM(A\otimes\mathcal K)p\cong M(A)$ implementing $\alpha$. Conversely, an implementing unitary
$u\in M(A)$ stabilises to $u\otimes1$. This gives an ordinary Borel reduction of the two coset
relations. For stable algebras with continuous trace the coset relation is classifiable by
countable structures. Then {prf:ref}`lem-spr-ds-lem-cs` proves the restriction. We retain the
direct proof to exhibit the nonstable implementing data.

:::{prf:theorem}
:label: thm-spr-ct-thm-ct

Let $A$ be any separable continuous-trace C*-algebra. Then

$$
\ell_{\operatorname{Ph}}(\operatorname{Aut}(A)/\operatorname{Inn}(A))\in
 \{\alpha:\alpha<\omega_1\}\cup
 \{\alpha+\tfrac12:\alpha<\omega_1\}.
$$

No stability, unitality, constant fibre dimension, or finite-fibre
assumption is required.
:::

:::{prf:proof}
Let $X$ be the spectrum, let $X_n$ be a compact exhaustion with
$X_n\subseteq\operatorname{int}X_{n+1}$, and set $A_n=A|_{X_n}$.
Put $G=\overline{\operatorname{Inn}(A)}$ in $\operatorname{Aut}(A)$ and $N=\operatorname{Inn}(A)$.
Passing to this closure leaves phantom length unchanged.

All elements of $G$ fix the spectrum. On $A_n$ the spectrum-fixing
outer quotient injects into $\check H^2(X_n,\mathbb Z)$ by
{prf:ref}`thm-phillips-raeburn`. This cohomology group is countable, because $X_n$ is
compact and metrizable. The inner subgroup is Polishable: the strict
unitary group of $M(A_n)$ is Polish, its central kernel is closed,
and the resulting quotient injects continuously into $\operatorname{Aut}(A_n)$.
It therefore has the Baire property. Countable index makes it
nonmeagre, hence open and closed, in the spectrum-fixing group.
Thus every $\alpha\in G$ restricts to an inner automorphism of $A_n$.

Define the closed Polish group

$$
\widetilde G=\{(\alpha,(u_n))\in
 G\times\prod_n U(M(A_n)):\operatorname{Ad} u_n=\alpha|_{A_n}\ \forall n\}.
$$

Restriction of automorphisms is point-norm continuous, and the unitary actions are
strict-to-point-norm continuous, so the defining equalities are closed. Projection
$\pi:\widetilde G\to G$ is a continuous surjective homomorphism. Its closed-kernel quotient has
a Borel section; the Polish-group open mapping theorem identifies that quotient with $G$.

Put

$$
D_n=C(X_n,\mathbb T)/\exp(2\pi i C(X_n,\mathbb R)),\qquad
 P=\prod_n D_n.
$$

Each $D_n\cong\check H^1(X_n,\mathbb Z)$ is countable discrete: functions
uniformly close to $1$ have continuous logarithms, so the denominator
is open in the separable group $C(X_n,\mathbb T)$. For restriction maps
$r_n:D_{n+1}\to D_n$, define

$$
\Delta:P\to P,\qquad
 \Delta((d_n))_n=r_n(d_{n+1})-d_n,
 \qquad B=\operatorname{Ran}\Delta.
$$

The intrinsic topology on $B$ is that transported from the Polish
quotient $P/\ker\Delta$. This quotient is non-Archimedean, because
images of open subgroups under a quotient homomorphism are open
subgroups. The continuous injection into $P$ identifies its Borel
structure with the relative one.

For $e=(\alpha,(u_n))$, the multiplier
$\lambda_n(e)=u_{n+1}|_{X_n}u_n^*$ is central, hence belongs to
$C(X_n,\mathbb T)$. Define

$$
q:\widetilde G\longrightarrow P,\qquad
 q(e)=([\lambda_n(e)])_n.
$$

Centrality makes $q$ a homomorphism. It is continuous. Indeed, multiplier
restriction and multiplication are strictly continuous on unitaries;
on central multipliers over a compact $X_n$, strict topology is the
uniform topology. For the last assertion choose finitely many
$a_j\in A_n$ whose fibre norms have maximum bounded below on $X_n$,
and test $\|fa_j\|$. Such sections exist by compactness and
continuity of the field. Passing to the discrete groups $D_n$ is
continuous.

We claim

$$
q^{-1}(B)=\pi^{-1}(N).
$$ (eq-spr-part9-eq)

If $\alpha=\operatorname{Ad} u$ globally, write $u_n=c_nu|_{X_n}$ with central
$c_n\in C(X_n,\mathbb T)$. Then
$[\lambda_n]=r_n[c_{n+1}]-[c_n]$, proving one inclusion.
Conversely, if $q(e)=\Delta((d_n))$, choose representatives
$c_n$ for $d_n$ and replace $u_n$ by $c_n^{-1}u_n$. All transition
scalars now have logarithms $\lambda_n=\exp(2\pi ih_n)$.
Choose $k_0=0$ and use Tietze extension recursively to arrange

$$
          k_{n+1}|_{X_n}=k_n-h_n.
$$

Replacing $u_n$ by $\exp(2\pi ik_n)u_n$ gives compatible unitary
multipliers. These glue to a multiplier unitary on $A$. To see this
explicitly, choose $f_k\in C_c(X)$, $0\leq f_k\leq1$, with
$f_k=1$ on $X_k$ and support in $\operatorname{int}X_{k+1}$.
For $b\in A$, each product of a compatible unitary field with $f_kb$,
on either side, is a continuous compactly supported section, hence
belongs to $A$. Since $\|b-f_kb\|\to0$ and the fields have norm one,
these products converge in norm in $A$. They define compatible left
and right multipliers. Applying the same argument to the adjoint
fields proves that the resulting multiplier is unitary. It implements
$\alpha$, proving {eq}`eq-spr-part9-eq`.

If $s:G\to\widetilde G$ is a Borel section of $\pi$, then $q\circ s$
is a Borel reduction of $E_N^G$ to $E_B^P$. Indeed, apply {eq}`eq-spr-part9-eq` to
$s(\alpha)^{-1}s(\beta)$. The latter relation is the orbit relation
of the non-Archimedean Polish group $B$ acting by translation, hence
is classifiable by countable structures. {prf:ref}`lem-spr-ds-lem-cs` proves
the conclusion.
:::

:::{prf:remark}
:label: rem-spr-continuous-trace-and-the-low-endpoints

Surjectivity of $q$ is neither claimed nor used. In particular, the proof
does not require extension of unitary fields across compact inclusions,
does not assume stable fibres, and does not prescribe representatives
of cohomology classes multiplicatively. The homomorphism $q$ is defined
on actual implementing data, so its multiplicative identity follows
from centrality of the transition scalars.
:::

:::{prf:remark} Lengths excluded by continuous trace
:label: rem-spr-companion-conflict

By {prf:ref}`thm-spr-ct-thm-ct`, no separable
continuous-trace algebra has inner subgroup of exact complexity
$D(\Pi^0_2)$: since stage zero is closed, this class would give phantom
length $\tfrac12+\varepsilon$, which the theorem excludes. The proof
explains the obstruction: the coset relation is classifiable by countable
structures, so {prf:ref}`lem-spr-ds-lem-cs` applies. Hence no continuous-trace algebra has
length $\tfrac12+\varepsilon$ or $\tfrac32-\varepsilon$.
These conclusions do not decide the possible values for arbitrary
nonunital algebras outside the classes considered here.
The value $\tfrac12$ is not excluded, even for stable algebras, by {prf:ref}`ex-spr-stable-half`.
:::

:::{prf:example} A stable half-stage
:label: ex-spr-stable-half

Let $X$ be the mapping telescope of the degree-two maps
$S^1\to S^1\to\cdots$ and put $A=C_0(X,\mathcal K)$, with $\mathcal K$ the compact
operators on a separable infinite-dimensional Hilbert space. Here
$\operatorname{Inn}(A)$ is dense and proper in the spectrum-fixing group.
In the proof of {prf:ref}`thm-spr-ct-thm-ct`, the finite telescopes give
$D_n=\mathbb Z$ with restriction multiplication by two. Thus $P=\mathbb Z^\mathbb N$ and

$$
B=\operatorname{Ran}\Delta
 =\left\{b\in\mathbb Z^\mathbb N:\sum_{n\geq0}2^nb_n\in\mathbb Z\right\},
\qquad \Delta(d)_n=2d_{n+1}-d_n,
$$

where the series is taken in $\mathbb Z_2$. Indeed, telescoping gives
$d_0=2^Kd_K-\sum_{n<K}2^nb_n$; conversely, if
$s=-\sum_n2^nb_n\in\mathbb Z$, then
$d_K=(s+\sum_{n<K}2^nb_n)/2^K$ is an integer solving the equations.
The summation map $P\to\mathbb Z_2$ is continuous, so $B$ is $F_\sigma$.
The Borel reduction constructed above and the
potential-complexity criterion for Polishable subgroups make $\operatorname{Inn}(A)$
$F_\sigma$ in its closure and hence in $\operatorname{Aut}(A)$. Nonclosedness then
gives $q(A)=\tfrac12$. Thus stability does allow the half-stage
$\tfrac12$.
:::

:::{prf:corollary}
:label: cor-spr-low-exclusions

The value $\frac12+\varepsilon$ does not occur for a preliminary algebra.
If $p(A)\leq\omega$, then $r(A)=1$ and $q(A)\in\mathcal Q_0$.
:::

:::{prf:proof}
The first claim follows from {prf:ref}`thm-spr-low-complexity` and
the continuous-trace theorem. The low dimension-weight proposition
expresses $A$ as a $c_0$ sum of homogeneous algebras, hence as a
continuous-trace algebra, proving the second claim.
:::

:::{prf:theorem}
:label: thm-la-spr-continuous-trace

1. If $A$ is a separable preliminary algebra and $\operatorname{Inn}(A)$ is a
   $\boldsymbol\Sigma^0_3$ subset of $\operatorname{Aut}(A)$, then $A$ has continuous
   trace; in particular $q(A)<1$ implies $\operatorname{rk}_F(A)=1$.
2. For every separable C*-algebra $A$ with continuous trace,
   $\ell_{\mathrm{Ph}}(\operatorname{Aut}(A)/\operatorname{Inn}(A))$ is a countable
   ordinal or a half-stage value $\alpha+\tfrac12$, without any assumption of
   stability, unitality, or constant dimension.
3. The value $\tfrac12+\varepsilon$ is not the automorphism length of a preliminary algebra,
   and $\operatorname{rk}_P(A)\leq\omega$ implies $\operatorname{rk}_F(A)=1$ and
   $q(A)\in\mathcal Q_0$.
4. If $X$ is the mapping telescope of the maps $S^1\to S^1$ of degree two and
   $\mathcal K$ the compact operators on $\ell^2$, then $q(C_0(X,\mathcal K))=\tfrac12$.
:::

:::{prf:proof}
Items (1)–(4) are {prf:ref}`thm-spr-low-complexity` and {prf:ref}`thm-spr-ct-thm-ct`,
{prf:ref}`cor-spr-low-exclusions`, and {prf:ref}`ex-spr-stable-half`.
:::

*Proof summary.* For (1): if some derivation were not implemented by a
multiplier, the derivation dichotomy ({prf:ref}`thm-la-der-dichotomy`) would reduce
$E_0^{\mathbb N}$, which is not reducible to a $\boldsymbol\Sigma^0_3$ equivalence
relation, to inner equivalence of automorphisms; so every derivation is implemented by
a multiplier, the Akemann–Pedersen theorem makes $A$ a sum of a continuous-trace
algebra and simple algebras, and a simple preliminary algebra is a matrix algebra. For (2),
exhaust the spectrum by compact sets $X_n$; every automorphism in the closure of
$\operatorname{Inn}(A)$ restricts to an inner automorphism over each $X_n$, because
the obstruction group is countable over a compact space, by the exact sequence in
{prf:ref}`thm-phillips-raeburn`. Comparing successive local implementers gives
central transition scalars, classes in the discrete groups
$\check H^1(X_n,\mathbb Z)$, and an automorphism is multiplier inner exactly when its
classes form a coboundary, after which the local implementers glue. This reduces the
coset relation to a translation action of a non-Archimedean Polish group, which is
classifiable by countable structures, and {prf:ref}`lem-spr-ds-lem-cs` then excludes the fractional values with $\varepsilon$. For (4),
the coboundaries form the $F_\sigma$ subgroup of the sequences $(b_n)$ with
$\sum_n2^nb_n\in\mathbb Z$ in the $2$-adic integers.

:::{prf:remark}
:label: rem-la-spr-corrections

By {prf:ref}`thm-la-spr-continuous-trace`(2) the inner automorphism group of a separable
continuous-trace algebra never has exact class
$D(\boldsymbol\Pi^0_2)$, which would give length $\tfrac12+\varepsilon$; by part (4) the value $\tfrac12$ does occur, for a stable algebra. The proof of part (2) also shows that inner equivalence of automorphisms of a
separable continuous-trace algebra is classifiable by countable structures.
:::

(sec-spr-real-incidence)=
## Real incidence and additive collapse

We now develop the scalar assertion needed for the remaining exclusions.
An incidence map records differences of a continuous function along the
edges of a relation. Its range carries two topologies: the quotient
topology of the functions, and the weaker topology of the recorded
differences. Their successive canonical comparisons are controlled by
closures of intrinsic balls. We first prove the category and localisation
lemmas, then establish a compact graph obstruction, and finally recover
the noncompact assertion by a compact restriction quotient. The last
step is what allows this theory to be applied to strict multipliers.

Finite-trip geometry and sums of two function algebras already occur in classical derivation
criteria. The compact transfinite core is that of the incidence relations in
[](#sec-dynamical-length-cartan-pairs). There the $c_0$ obstruction for a Banach denominator
already allows a Fréchet ambient space; the next lemma extends its intrinsic denominator to a
Fréchet space. We recall the compact graph, path-gauge, and relation-tower arguments below. The
weighted families and locally compact restriction quotients provide the additional steps needed
for the strict multiplier application.

:::{prf:lemma} Fréchet terminal $c_0$ obstruction
:label: lem-spr-ds-lem-frechet

Let $N\hookrightarrow Y$ be a continuous linear injection of separable
Fréchet spaces. Suppose $u_j\in N$ satisfy the following conditions:
some continuous seminorm $p$ on $N$ and $\delta>0$ satisfy
$p(u_j)\geq\delta$ for every $j$; for every continuous seminorm $q$
on $Y$, $\sum_jq(u_j)<\infty$; and the finite sums
$\sum_ja_ju_j$, with $|a_j|\leq1$, form a bounded subset of $N$.
Then $N\notin\Sigma^0_3(Y)$.
:::

:::{prf:proof}
Suppose that $N\in\Sigma^0_3(Y)$. We first obtain a $G_\delta$
set $F$ in $Y$ such that $U\subseteq F\subseteq N$ for an intrinsic
neighbourhood $U$ of zero. Write $N=\bigcup_j B_j$, where each $B_j$
is ambient $G_\delta$. For a nonempty member $V$ of a countable
intrinsic open basis, put

$$
A_{j,V}=\{y\in Y:\{v\in V:y-v\in B_j\}
                         \text{ is comeager in }V\}.
$$

These sets lie in $N$ and cover it, by Baire category in the intrinsic
topology. Write $B_j=\bigcap_k O_{j,k}$ with $O_{j,k}$ open in $Y$.
The condition defining $A_{j,V}$ says that, for every $k$ and every
nonempty basic $W\subseteq V$, there is $v\in W$ such that
$y-v\in O_{j,k}$. These are countably many open conditions on $y$,
so $A_{j,V}$ is ambient $G_\delta$. It is intrinsically closed:
since $B_j$ is intrinsically $G_\delta$, the same condition is
$y-V\subseteq\overline{B_j}^{\,N}$. One $A_{j,V}$ therefore has
nonempty intrinsic interior. Translating by an interior point gives
the asserted $F$ and $U$. This regularization will also be used in
the localisation and circle arguments below.

Boundedness of the finite sums permits $t>0$ such that every such sum
with $|a_j|\leq t$ belongs to $U$. The map

$$
\Phi:[-t,t]^{\mathbb N}\to Y,\qquad
 \Phi(a)=\sum_ja_ju_j
$$

is continuous, by uniform seminorm summability. The $G_\delta$
$D=\Phi^{-1}(F)$ contains the finitely supported points. For each
$b\in[-t,t]^{\mathbb N}$, both $D$ and $b+D$ are comeager in
$[-t,t]^{\mathbb N}\cap(b+[-t,t]^{\mathbb N})$: use density of finite support
in the latter box and in its translate by $-b$. Their intersection
shows $\Phi(b)\in N$. The restriction of $\Phi$ to $\{0,t\}^{\mathbb N}$
is therefore Borel into intrinsic $N$. Cover $N$ by countably many
$p$-balls of radius $t\delta/4$. One inverse image is comeager in
a basic cylinder. Flipping a sufficiently late bit preserves that
cylinder and gives two points in this inverse image whose difference
has $p$-seminorm $tp(u_j)\geq t\delta$, a contradiction.
:::

:::{prf:lemma} Localization forced by additive membership
:label: lem-spr-ds-lem-local

Let $N\hookrightarrow Y$ be a continuous linear injection of separable
Fréchet spaces, and suppose $N\in\Sigma^0_3(Y)$. There is a
continuous seminorm $p$ on $N$ such that $\ker p$ is closed in $Y$
and its intrinsic topology agrees with its subspace topology from $Y$.
If $N=C(X,\mathbb R)/I$ for locally compact second countable $X$
and a closed linear subspace $I$, the seminorm may be taken to be

$$
p_K(f+I)=\inf_{h\in I}\|f-h\|_{C(K)}
$$

for a compact $K\subseteq X$. Then $N/\ker p_K$ is the Banach
space $C(K,\mathbb R)/\overline{I|_K}$.
:::

:::{prf:proof}
Obtain $F$ and $U$ by the same regularization, and choose $p,r$ with
$\{p<r\}\subseteq U$. Put $V=\ker p$ and $L=\overline V^Y$.
The set $F\cap L$ is dense $G_\delta$ in $L$, so its differences
fill $L$; hence $L\subseteq N$. Inclusion $L\to N$ is Borel for
the intrinsic Polish topology, thus continuous by automatic continuity.
Since $V$ is closed in $N$, it is closed in $L$; density gives $V=L$.
The continuous bijection between its two Polish vector-space topologies
is an isomorphism by the open mapping theorem.

For the function-space quotient, the seminorms $p_K$ over a compact
exhaustion define its quotient topology. Restriction $C(X)\to C(K)$
is onto by the Tietze extension theorem and open by the Fréchet open mapping theorem.
The quotient by the kernel of $p_K$ is consequently the displayed
Banach quotient, with its quotient norm.
:::

:::{prf:theorem}
:label: thm-spr-ds-thm-frechetgauge

Let $N\hookrightarrow Y$ be a continuous injective linear map between
separable Fréchet spaces, and suppose that $N$ is dense in $Y$.
Choose increasing continuous seminorms $p_n$ defining the intrinsic
topology of $N$. Put

$$
C_n=\overline{\{x\in N:p_n(x)\leq1\}}^{\,Y},\qquad
 g_n(y)=\inf\{r>0:y\in rC_n\},\qquad
 D=\bigcap_n\bigcup_{m\geq1}mC_n.
$$

Give $D$ the topology of the finite seminorms $g_n$, and let $H$ be
the closure of $N$ in $D$. Then $D$ is a complete Hausdorff locally
convex space, $H$ is separable Fréchet, and

$$
                 s^N_1(Y)=H
$$

with its canonical Polishable topology. In particular, on the dense
subspace $N$ the next canonical topology is given by the relaxed
intrinsic seminorms $g_n|_N$.
:::

:::{prf:proof}
Each $C_n$ is closed, balanced, and convex; their sequence is
decreasing. Its gauge has closed sublevel sets
$\{y:g_n(y)\leq r\}=rC_n$ for $r>0$, by scaling and closedness.
Every continuous seminorm $q$ of $Y$ satisfies $q(x)\leq c p_n(x)$
on $N$ for some $n,c$, since the inclusion is continuous. Passing to
closures gives $q(y)\leq c g_n(y)$. Thus the $g_n$ separate points
of $D$ and make its inclusion in $Y$ continuous.

A sequence Cauchy for every $g_n$ is Cauchy in $Y$, hence has a
limit $y\in Y$. For each $n$ and $\epsilon>0$, its sufficiently
late differences belong to $\epsilon C_n$. Closedness of this set
implies that the differences from $y$ also belong to
$\epsilon C_n$. Consequently $y\in D$ and the sequence converges
to $y$ for all $g_n$. This proves completeness of $D$. The closed
subspace $H$ is complete and metrizable. Since $g_n(x)\leq p_n(x)$
on $N$, every countable intrinsically dense subset $A\subseteq N$
is dense in $H$, proving separability.

There is also the explicit ambient description

$$
H=\bigcap_{n,k\geq1}\ \bigcup_{a\in A}
                         \bigl(a+k^{-1}C_n\bigr).
$$

Indeed the right side first ensures membership in every
$\operatorname{span}(C_n)$ and then approximation in each $g_n$;
increasingness of the gauges gives approximation for their full
topology. Thus $H$ is a $\Pi^0_3$ subgroup of $Y$.

If $U$ is an intrinsic identity neighbourhood in $N$, choose $n$ and
$\delta>0$ with $\{p_n\leq\delta\}\subseteq U$. Then
$\overline U^{\,Y}\cap H$ contains the open neighbourhood
$\{y\in H:g_n(y)<\delta\}$ of zero in $H$. Therefore $N$ is dense
in $H$, all source-neighbourhood closures contain target
neighbourhoods, and $H$ is $\Pi^0_3$ in $Y$. The criterion of
{prf:ref}`lem-cc-characterize-solecki`, whose proof uses only Baire category and
closed-set approximation, gives $H=s^N_1(Y)$. Uniqueness of the
Polishable topology gives the asserted canonical topology.
:::

:::{prf:lemma} Closed-subgroup localisation
:label: lem-spr-ds-lem-grouplocal

Let $M\leq Y$ be a Polishable subgroup of a Polish group and suppose
$M\in\Sigma^0_3(Y)$. There is an intrinsic identity neighbourhood
$U\subseteq M$ such that every intrinsically closed subgroup
$V\leq M$ contained in $U$ is closed in $Y$.
:::

:::{prf:proof}
The Vaught regularization used in {prf:ref}`lem-spr-ds-lem-local` works for
Polish groups and yields a $G_\delta$ set $F\subseteq Y$ with
$U\subseteq F\subseteq M$. Put $L=\overline V^{\,Y}$. The set
$F\cap L$ is a dense $G_\delta$ subset of the Polish group $L$.
For every $x\in L$, the two comeager sets $F\cap L$ and
$x(F\cap L)$ meet, so $L\subseteq M$. The inclusion $L\to M$ is
a Borel homomorphism, since the intrinsic Borel structure of a
Polishable subgroup is its ambient relative Borel structure; hence
it is continuous. Since $V$ is intrinsically closed in $M$, it is
closed in $L$. It is dense there by definition, so $V=L$.
:::

For $M=C(X,\mathbb T)/I$, with $X$ locally compact second countable
and $I$ a closed subgroup, the compact restriction map

$$
M\longrightarrow C(K,\mathbb T)/\overline{I|_K}
$$

has intrinsically closed kernel. These kernels are contained in
arbitrarily small intrinsic neighbourhoods when the compact set $K$
runs through an exhaustion. Thus the preceding lemma provides the
group version of the localisation step. It does not by itself give
local logarithms on the quotient ambient cover.

(sec-spr-compact-incidence-obstruction)=
### Compact incidence obstruction

Let $K$ be compact metrizable and write $C(K)=C(K,\mathbb R)$. For a compact reflexive symmetric
relation $F\subseteq K^2$, put $T_Ff(x,y)=f(x)-f(y)$ and let $d_F$ be its integer shortest-path
distance, with value $\infty$ between different graph components. The graph powers $F^m$ are
compact, so $d_F$ is lower semicontinuous. We use the following form of the compact topometric
Urysohn theorem: if closed subsets $C,D$ satisfy $d_F(C,D)>t>0$, there is $u\in C(K,[0,1])$ with
$u|_C=0$, $u|_D=1$, and $\|T_Fu\|_\infty\leq1/t$. This is the topometric Urysohn theorem,
applied to the compact topometric space $(K,d_F)$; the metric topology is discrete and refines
the compact topology. The statement permits infinite distance.

We also use {prf:ref}`lem-dlc-inc-lem-graph-geometry`,
on finite radius-four covers and separated sequences for the closure
$Q=\overline R$ of an equivalence relation $R$ on $K$.

Let $F_1\subseteq F_2\subseteq\cdots$ be compact reflexive
symmetric relations on $K$. Define

$$
R=\operatorname{Eq}\Bigl(\bigcup_kF_k\Bigr),\qquad Q=\overline R,
 \qquad I=\{f\in C(K):T_{F_k}f=0\text{ for every }k\}.
$$

Give $N=C(K)/I$ its quotient Banach norm. Let $Y$ be its
Fréchet completion for $p_k(f+I)=\|T_{F_k}f\|_\infty$.
Continuous $R$-invariance and continuous $Q$-invariance coincide,
so $T_Q$ has the same kernel $I$. Write
$N_Q=T_QC(K)$ and $P_Q=\overline{N_Q}^{\,C(Q)}$.

:::{prf:theorem} Increasing-incidence obstruction
:label: thm-spr-co-obstruction

If $N_Q\ne P_Q$, there exist nonnegative $v_j\in C(K)$ and
constants $M<\infty$, $d>0$ such that

$$
\sum_jv_j\leq M\quad\hbox{pointwise},\qquad
 \|v_j+I\|_N\geq d,\qquad
 \sum_j\|T_{F_k}v_j\|_\infty<\infty
                         \quad\hbox{for every fixed }k.
$$ (eq-spr-co-co-eq-1)

Consequently $N\in\Sigma^0_3(Y)$ implies $N_Q=P_Q$.
:::

:::{prf:proof}
The argument has four steps, and the positive extension
in the fibre step is made explicit. We prove the geometric assertion by
contraposition. Assume no
sequence in {eq}`eq-spr-co-co-eq-1` exists. The closed unital real subalgebra $I$
is $\pi^*C(Z)$ for a continuous surjection $\pi:K\to Z$ onto
a compact metrizable space: take the quotient by equality of all
values of functions in $I$, and apply the Stone–Weierstrass theorem. Put

$$
K_z=\pi^{-1}(z),\quad E=\{(x,y):\pi(x)=\pi(y)\},\quad
 F_{k,z}=F_k\cap K_z^2,\quad R_z=R\cap K_z^2,\quad
 Q_z=\overline{R_z}^{\,K_z^2}.
$$

All edges lie in fibres, and
$R_z=\operatorname{Eq}(\bigcup_kF_{k,z})$, $Q_z\subseteq Q$. Also

$$
\|f+I\|_N=\tfrac12\sup_z\operatorname{osc}_{K_z}f.
$$ (eq-spr-co-co-eq-2)

The lower bound is immediate. For the upper bound, let the right
side be $r$ and fix $s>r$. The midpoint of the range of $f$ on
each fibre approximates $f$ there within $r$. Upper
semicontinuity of the fibre maximum gives an open neighbourhood
of that parameter where this same constant approximates within
$s$. A finite cover and a partition of unity on $Z$ combine
these constants to a continuous approximant. Let $s\downarrow r$.
For every fixed $v\in C(K)$ the function

$$
z\longmapsto\max_{(x,y)\in F_{k,z}}|v(x)-v(y)|
$$ (eq-spr-co-co-eq-3)

is upper semicontinuous, by compactness of $F_k$.

First, every continuous $R_z$-invariant on a fibre is constant.
Otherwise extend a nonconstant such function
$u\in C(K_z,[0,1])$ to $v\in C(K,[0,1])$. Choose decreasing
central cutoffs $\chi_n\in C(Z,[0,1])$, equal to one at $z$,
whose supports lie where {eq}`eq-spr-co-co-eq-3`, for $k=n$, is less than $2^{-n}$.
Multiplying each new cutoff by the previous ones ensures
decreasingness. Then $b_n=(\chi_n\circ\pi)v$ decreases,
$\|T_{F_n}b_n\|<2^{-n}$, and {eq}`eq-spr-co-co-eq-2` gives a fixed positive
lower bound on $\|b_n+I\|_N$. The sequence of quotient
classes cannot be norm Cauchy: its limit would have all gradients
zero, hence be zero, contrary to that bound. Choose successive
pairs $r_j<s_j<r_{j+1}$ with
$\|(b_{r_j}-b_{s_j})+I\|_N\geq d>0$. Their nonnegative
differences have pointwise sum at most one and, for every fixed
$k$, eventually have $F_k$-gradient at most
$2^{-r_j}+2^{-s_j}$. This is {eq}`eq-spr-co-co-eq-1`, a contradiction.

Second, a sequence satisfying {eq}`eq-spr-co-co-eq-1` on one fibre lifts to a global
such sequence. Its restricted invariant kernel consists of
constants by the preceding paragraph. Pass to a subsequence
$u_n\in C(K_z)_+$ for which
$\|T_{F_{n,z}}u_n\|<2^{-n}$. There is a positive unital
linear extension $L:C(K_z)\to C(K)$. Explicitly, on $K\setminus K_z$
take a locally finite partition of unity on open sets whose
diameters tend to zero with their distance from $K_z$, and on
each such set choose a nearby point of $K_z$. Weighted averages
of these point evaluations, together with the original values
on $K_z$, define $L$. Uniform continuity verifies continuity
at $K_z$; positivity, linearity, and $L1=1$ are immediate.
It follows that bounded pointwise sums of the $u_n$ remain
bounded after extension. By {eq}`eq-spr-co-co-eq-3`, choose $\eta_n\in C(Z,[0,1])$
equal to one at $z$, supported where
$\|T_{F_{n,w}}Lu_n\|<2^{1-n}$. Then
$v_n=(\eta_n\circ\pi)Lu_n$ retains the bounded pointwise
sum, has summable gradients on each $F_k$, and retains the
positive quotient-norm lower bound by restriction to $K_z$.
This is again a contradiction.

Third, every $K_z$ has finite $Q_z$-diameter. If no finite
collection of radius-four $Q_z$-balls covers $K_z$, choose
centres mutually at distance greater than four. By
{prf:ref}`lem-dlc-inc-lem-graph-geometry`, their closed $R_z$-classes have
neighbourhoods $U_n$ with disjoint closures. Every finite
$F_{n,z}$-path from the $n$th centre stays in its $R_z$-class,
so has infinite graph distance from $K_z\setminus U_n$.
Topometric Urysohn separation gives $u_n\in C(K_z,[0,1])$,
equal to one at that centre and zero off $U_n$, with
$\|T_{F_{n,z}}u_n\|\leq2^{-n}$. Their sum is at most one
and their quotient norms, modulo constants, are $1/2$.
The preceding lifting paragraph gives a contradiction.
Thus a finite radius-four cover exists. {prf:ref}`lem-dlc-inc-lem-graph-geometry`
makes the graph components finitely many clopen sets of finite
diameter. Their indicators are continuous $R_z$-invariants,
so there is only one component. We have proved

$$
K_z^2=Q_z^{m_z}
$$ (eq-spr-co-co-eq-4)

for some finite $m_z$.

Fourth, there are a finite set $S\subseteq Z$, an index $k$,
and an integer $l$ such that

$$
R_z\subseteq(F_{k,z})^l\quad(z\notin S).
$$ (eq-spr-co-co-eq-5)

If not, successively choose distinct $z_n$ and pairs
$(x_n,y_n)\in R_{z_n}$ with $d_{F_n}(x_n,y_n)>2^{n+1}$.
Pass to a subsequence whose parameters converge to a point
different from all retained parameters, and choose pairwise
disjoint open parameter neighbourhoods $V_n$. The original
indices are at least the new indices, so the distance bounds
for the relabeled $F_n$ still hold. Topometric separation on
$K$ supplies $w_n\in C(K,[0,1])$ with values zero and one
at $x_n,y_n$ and $\|T_{F_n}w_n\|\leq2^{-n}$.
Multiply by a central cutoff supported in $V_n$ and equal to
one at $z_n$. The products have disjoint nonzero sets and
quotient norms at least $1/2$ by {eq}`eq-spr-co-co-eq-2`. Central multiplication
does not increase an edge gradient, because both edge endpoints
have the same central parameter. Thus they satisfy {eq}`eq-spr-co-co-eq-1`, proving
{eq}`eq-spr-co-co-eq-5` by contradiction.

For $z\notin S$ the reverse inclusion in {eq}`eq-spr-co-co-eq-5` is automatic, so
$R_z=(F_{k,z})^l$ is a closed equivalence relation. If it had
more than one class, its compact Hausdorff quotient would have
a nonconstant continuous function, contrary to the first
paragraph. Hence $R_z=K_z^2\subseteq Q$ there. Combining
this with {eq}`eq-spr-co-co-eq-4` for the finitely many exceptional fibres gives
$E\subseteq Q^{m_*}$ for a single finite $m_*$. By {eq}`eq-spr-co-co-eq-2`,

$$
             \|f+I\|_N\leq\tfrac{m_*}{2}\|T_Qf\|_\infty.
$$

The converse inequality is boundedness of $T_Q$. Completeness
of $N$ now makes $N_Q$ closed in $C(Q)$, so $N_Q=P_Q$.
This completes the contraposition.

For the last assertion normalise the sequence from {eq}`eq-spr-co-co-eq-1` by its
intrinsic norms. The resulting $u_j\in N$ satisfy
$\|u_j\|_N=1$, summability of each ambient seminorm, and

$$
             \Big\|\sum_j a_ju_j\Big\|_N
                         \leq(M/d)\sup_j|a_j|
$$

for finite scalar sums. {prf:ref}`lem-spr-ds-lem-frechet` therefore gives
$N\notin\Sigma^0_3(Y)$, as required.
:::

:::{prf:lemma} Closed-ball path gauge
:label: lem-spr-co-pathgauge

Let $F$ be a compact reflexive symmetric relation, let
$N=C(K)/\ker T_F$, and let $P_F$ be the uniform gradient
completion. For $c\in P_F$, put

$$
W_F(c)=\sup\left\{\left|\sum_{i=1}^m c(x_{i-1},x_i)\right|:
                 m\geq1,\ (x_{i-1},x_i)\in F\right\}.
$$

The gauge of the ambient closure of the intrinsic unit ball of
$N$ is $W_F(c)/2$, with infinite values allowed.
:::

:::{prf:proof}
Uniform limits of gradients are antisymmetric and have zero
sums on finite cycles. The closure of the intrinsic quotient
unit ball equals the closure of
$T_F\{f:\|f\|_\infty\leq1\}$, by choosing representatives
with arbitrarily small excess norm and rescaling them.
Telescoping gives the lower bound $W_F/2$ for its gauge.

If $W=W_F(c)<\infty$, let $g(x)$ be the supremum of the sums
along paths starting at $x$, including the empty path. The
maximum for each fixed path length is upper semicontinuous,
by compactness of the path space; thus $g$ is Borel and
$0\leq g\leq W$. Prepending an edge, and then its reverse,
shows $g(x)-g(y)=c(x,y)$ on $F$.
For a signed regular measure $\mu$ on $F$, its adjoint
gradient measure is
$T_F^*\mu=(\pi_1)_*\mu-(\pi_2)_*\mu$. Hence

$$
\left|\int_Fc\,d\mu\right|
   =\left|\int_K(g-W/2)\,d(T_F^*\mu)\right|
                       \leq(W/2)\|T_F^*\mu\|.
$$

The support function of the gradient image of the unit ball
at $\mu$ is exactly $\|T_F^*\mu\|$. Hahn–Banach separation
therefore places $c$ in the closure of its $W/2$ dilate,
which proves the upper bound. In particular, on a continuous
gradient this gauge is
$\tfrac12\sup_{\operatorname{Eq}(F)}|f(x)-f(y)|$.
:::

:::{prf:corollary} All-stage compact incidence collapse
:label: cor-spr-co-compactcollapse

Let $F\subseteq K^2$ be compact, reflexive, and symmetric, put
$N=C(K)/\ker T_F$, and let $P_F$ be the uniform incidence
completion. Then for every countable ordinal $\alpha$,

$$
N\in\Sigma^0_3(s_\alpha^N(P_F))
                 \quad\Longrightarrow\quad s_{\alpha+1}^N(P_F)=N.
$$
:::

:::{prf:proof}
We use the tower of the following canonical
relation model:

$$
Q_0=\overline{\operatorname{Eq}(F)},\qquad
 Q_{\gamma+1}=\overline{\operatorname{Eq}(Q_\gamma)},\qquad
 Q_\lambda=\overline{\bigcup_{\gamma<\lambda}Q_\gamma}.
$$

The successor stage $H_{\gamma+1}=s_{\gamma+1}^N(P_F)$ is
the incidence completion $P_{Q_\gamma}$, with intrinsic
denominator $N$. Its norm on that denominator is
$\tfrac12\|T_{Q_\gamma}f\|_\infty$. This follows by
{prf:ref}`lem-spr-co-pathgauge` and the linear form of the canonical
first-stage construction. Explicitly, if $C_\alpha$ is the
$H_\alpha$-closure of the intrinsic unit ball, its gauge has
complete finite domain: a gauge Cauchy sequence converges in
$H_\alpha$, and closedness of all dilated balls gives convergence
in the gauge. Ambient seminorms are dominated by this gauge
because they are dominated by the intrinsic norm on $N$.
The linear canonical formula
$H_{\alpha+1}=\bigcap_{t>0}(N+tC_\alpha)$ is exactly the
gauge closure of $N$. At a limit, closures of the unit
ball are tested in every earlier stage, so the next gauge is
the supremum of their gauges. This gives the indicated
$Q_\lambda$ and the same formula. These are statements
about the actual canonical topologies, not merely their sets.

At stage zero apply {prf:ref}`thm-spr-co-obstruction` to the constant
family $F_k=F$. At a successor stage apply the same argument
to the corresponding compact relation $Q_\gamma$.
At a nonzero countable limit $\lambda$, choose increasing
cofinal indices $\gamma_k<\lambda$ and put $F_k=Q_{\gamma_k}$.
Their union is already an equivalence relation: a composite
of two pairs appears in $Q_{\gamma+1}$ after both pairs have
appeared in some $Q_\gamma$. Its closure is $Q_\lambda$.
The topology on $H_\lambda$ is the completion of $N$ for the
cofinal seminorms $\tfrac12\|T_{F_k}f\|_\infty$; density
follows from density in each earlier stage. The increasing
family theorem therefore gives $N_{Q_\lambda}=P_{Q_\lambda}$,
which is precisely $H_{\lambda+1}=N$.
:::

:::{prf:corollary} Weighted compact incidence families
:label: cor-spr-co-weightedcollapse

Let $R_{n,m}\subseteq K^2$ be compact symmetric relations, let
$c_{n,m}>0$ with $c_{n,m}\to0$ as $m\to\infty$ for each
$n$, and let $I$ be their common continuous invariant kernel.
Put $N=C(K)/I$ with its quotient Banach norm, and let $P_w$
be its completion for

$$
              p_n(f+I)=\sup_m c_{n,m}\|T_{R_{n,m}}f\|_\infty.
$$

Then, at every countable stage,

$$
N\in\Sigma^0_3(s_\alpha^N(P_w))
             \quad\Longrightarrow\quad s_{\alpha+1}^N(P_w)=N.
$$
:::

:::{prf:proof}
Enumerate the relations into increasing finite unions $F_l$,
adding the diagonal. They can be chosen to contain $R_{n,m}$
whenever $n\leq l$ and $m\leq L(n,l)$, where $L(n,l)\geq l$
is increasing in $l$ and

$$
\sup_{m>L(n,l)}c_{n,m}\leq2^{-l}.
$$ (eq-spr-co-co-eq-6)

Let $Y$ be the unweighted Fréchet incidence completion for
these $F_l$. On every intrinsically bounded subset of $N$,
the weighted and unweighted uniformities agree. In one direction,
each individual relation seminorm is bounded by
$c_{n,m}^{-1}p_n$, so the same holds for a finite union.
Conversely, on an intrinsic ball of radius $M$, the difference
of two points has all relation seminorms bounded by $4M$,
by choosing representatives with arbitrarily small excess norm.
The weighted tail is therefore at most
$4M\sup_{m>L}c_{n,m}$, while the finitely many initial terms
are controlled by one $F_l$-seminorm. This proves equality of
the uniformities, hence equality of the corresponding closed
ball completions and their gauges.

For the increasing family, put
$Q=\overline{\operatorname{Eq}(\bigcup_lF_l)}$. The gauge of its closed
intrinsic unit ball, on a source element, is

$$
\tfrac12\sup_l\sup_{\operatorname{Eq}(F_l)}|f(x)-f(y)|
                           =\tfrac12\|T_Qf\|_\infty.
$$

Indeed closed-ball membership is tested in every finite coordinate
family, so its gauge is the supremum of the single-family path
gauges from {prf:ref}`lem-spr-co-pathgauge`; every finite path in the
union lies in one $F_l$. The successor-gauge formula therefore
identifies both first canonical stages with $P_Q$, with the
same intrinsic denominator and the half-uniform norm.

If this first stage is proper over $N$, {prf:ref}`thm-spr-co-obstruction`
provides $v_j\geq0$ with bounded pointwise sum $M$, a fixed
positive quotient-norm lower bound, and gradients tending to
zero on each fixed $F_l$. Choose an increasing subsequence
$v_{j_l}$ so that
$\|T_{F_l}v_{j_l}\|_\infty<2^{-l}$. The pointwise-sum
and quotient-norm bounds remain valid. For each fixed $n$ and
all $l\geq n$, split the weighted seminorm at $L(n,l)$.
The initial terms are at most
$(\sup_m c_{n,m})2^{-l}$, and the tail is at most $2M2^{-l}$
by {eq}`eq-spr-co-co-eq-6`. Thus $\sum_lp_n(v_{j_l})<\infty$ for every $n$.
The terminal $c_0$ criterion now gives
$N\notin\Sigma^0_3(P_w)$, proving stage-zero collapse.
After the first stage the filtration is the compact incidence
filtration for $P_Q$. {prf:ref}`cor-spr-co-compactcollapse` gives
collapse at every subsequent stage.
:::

(sec-spr-locally-compact-incidence-spaces)=
### Locally compact incidence spaces

Let $X$ be locally compact, second countable, and Hausdorff. Fix an
increasing compact exhaustion $K_n\subseteq\operatorname{int}K_{n+1}$.
Let $F_n\subseteq X^2$ be increasing compact symmetric relations,
including $\Delta_{K_n}$ after harmless enlargement. Set

$$
E=\bigcup_nF_n,\quad R=\operatorname{Eq}(E),\quad
 I=\{f\in C(X,\mathbb R):f(x)=f(y)\ ((x,y)\in E)\}.
$$

Give $N=C(X,\mathbb R)/I$ its quotient Fréchet topology and write

$$
p_K(f+I)=\inf_{h\in I}\|f-h\|_{C(K)}.
$$

These seminorms over the exhaustion define the quotient topology.
Let $Y$ be the completion of $N$ for the incidence seminorms
$\|T_{F_n}f\|_\infty$. This is a Hausdorff separable Fréchet
space. Its dense intrinsic subgroup is $N$.

:::{prf:lemma} Relaxed local gauge
:label: lem-spr-ri-localgauge

Let $K\subseteq X$ be compact and let $C_K$ be the closure in $Y$
of $\{v\in N:p_K(v)\leq1\}$. If $g_K$ is its extended gauge, then
for every $f\in C(X,\mathbb R)$,

$$
g_K(f+I)=\frac12\sup_{(x,y)\in R\cap K^2}|f(x)-f(y)|.
$$ (eq-spr-part6-eq)

The supremum is unchanged on replacing $R\cap K^2$ by its closure
inside $K^2$.
:::

:::{prf:proof}
For necessity, take an $R$-path with endpoints $x,y\in K$;
intermediate vertices may lie outside $K$. Its edges
lie in some $F_n$. Convergence in $Y$ implies convergence of its
finite telescoping sum. Every representative of a point in the
$p_K$-ball can, by adding an invariant, be taken to have norm at
most $1+\eta$ on $K$, for arbitrarily small $\eta>0$.
Thus every point of $C_K$ has endpoint difference at most two
along this path. Scaling and taking an infimum prove the lower
bound in {eq}`eq-spr-part6-eq`.

For sufficiency put the right side of {eq}`eq-spr-part6-eq` equal to $t$. Fix a
compact testing graph $F_n$, a gradient tolerance $\epsilon>0$,
and $\eta>0$. Set $S=K\cup\pi_1(F_n)\cup\pi_2(F_n)$ and add
its diagonal to the graph. Its integer shortest-path metric $d$
has compact finite-radius relations, hence is lower semicontinuous;
its metric topology is discrete and refines the original topology.
The compact topometric space $(S,d)$ is normal.

Choose finitely many equally spaced thresholds $a_j$, of mesh
$\eta$, covering the range of $f|_K$ enlarged by $t+2\eta$ on
both sides. The closed sets

$$
L_j=K\cap\{f\leq a_j-t-\eta\},\qquad
 U_j=K\cap\{f\geq a_j+t+\eta\}
$$

have infinite $d$-distance. Indeed an $F_n$ path between them
would be an $R$ path with endpoints in $K$ whose $f$-difference
exceeds $2t$. The topometric Urysohn lemma therefore supplies
continuous $u_j:S\to[0,1]$ equal to zero on $L_j$, one on $U_j$,
with arbitrarily small $F_n$ gradient. If one of these sets is
empty a suitable constant function serves. Choose the gradients
so that the sum of their norms multiplied by $\eta$ is below
$\epsilon$.

The usual finite step-function sum $h=a_0+\eta\sum_j u_j$, with
the lower starting threshold $a_0$, has

$$
             \|h-f\|_{C(K)}\leq t+2\eta,
             \qquad \|T_{F_n}h\|_\infty<\epsilon.
$$

For the first estimate, all thresholds below
$f(x)-t-\eta$ contribute one and all thresholds above
$f(x)+t+\eta$ contribute zero; the mesh contributes at most one
further $\eta$. Ordinary Tietze extension extends $h$ continuously
from the compact closed set $S$ to $X$. Then $b=f-h$ has
$p_K(b+I)\leq t+2\eta$ and
$\|T_{F_n}b-T_{F_n}f\|<\epsilon$.

Increasingness of the testing graphs lets this approximation meet
any finite collection of target neighbourhoods. Thus $f+I$ lies in
the closure of every intrinsic $p_K$-ball of radius greater than
$t$, giving the upper bound in {eq}`eq-spr-part6-eq`. The final statement follows
from continuity of $f|_K$.
:::

:::{prf:proposition} Preservation of incidence presentations
:label: prop-spr-ri-localstages

Every canonical Solecki stage of $N$ in $Y$ is the completion of
the same intrinsic Fréchet space $N$ for a countable family of
compact incidence seminorms on $X$. At the first stage it is the
compact-open incidence completion on

$$
                         Q=\overline{\operatorname{Eq}(E)}^{X^2}.
$$
:::

:::{prf:proof}
Use {prf:ref}`thm-spr-ds-thm-frechetgauge`: the first Solecki stage is the
completion of $N$ for the relaxed gauges of the increasing
intrinsic seminorm balls $p_{K_n}$. {prf:ref}`lem-spr-ri-localgauge` identifies
these gauges with half the uniform gradient seminorms on

$$
Q_n=\overline{R\cap K_n^2}^{K_n^2}.
$$

These are compact relations. Moreover

$$
Q_n\subseteq Q\cap K_n^2\subseteq Q_{n+1}.
$$

For the second inclusion, points of $Q\cap K_n^2$ are limits of
$R$-pairs, which eventually lie in $K_{n+1}^2$ because
$K_n\subseteq\operatorname{int}K_{n+1}$. The two families of
seminorms are therefore cofinal, up to the common factor $1/2$.
This proves the first-stage identification.

Continuous invariance is unchanged by taking equivalence closure
and topological closure. Thus the intrinsic kernel remains $I$,
and the argument can be repeated at each successor stage. At a
countable limit, choose countably many cofinal earlier stages.
Their combined countable families of compact relations define
the projective topology; finite unions turn them into one increasing
family. The subgroup $N$ is dense for this topology: any finite
set of constraints belongs to one earlier stage, where $N$ is
dense. Its completion is exactly the limit stage. Transfinite
induction proves the assertion.
:::

:::{prf:lemma} Localized quotient seminorm
:label: lem-spr-ri-localquotient

Adopt the notation of [](#sec-spr-locally-compact-incidence-spaces), and let $K\subseteq X$ be compact.
Suppose $V=\ker p_K$ is closed in the incidence completion $Y$. Put $J=\overline{I|_K}^{C(K)}$. Then
$N/V=C(K,\mathbb R)/J$ with its quotient Banach topology.
For every compact testing graph $F$, the quotient seminorm is

$$
\overline q_F(f+J)
   =\inf_{v\in V}\|T_F(\widetilde f+v)\|_\infty
   =\sup_{m\geq1}\frac1m
        \|T_{F^m\cap K^2}f\|_\infty,
$$ (eq-spr-part6-eq-2)

where $\widetilde f$ is any continuous extension of $f$ to $X$,
and $v$ in the infimum is represented by any continuous function
in its source class. The expression is independent of this choice.
A diagonal is added on the compact vertex set so $F^m$
includes paths of length at most $m$.
Consequently $Y/V$ is a weighted compact incidence completion.
:::

:::{prf:proof}
The restriction map $C(X)\to C(K)$ is a continuous surjective
linear map of Fréchet spaces, by the Tietze extension theorem and the open mapping
theorem. Its composite with the quotient by $J$ has kernel
precisely the preimage of $V$. This proves the Banach quotient
identification.

Every $h\in J$ has equal values on $F$-path endpoints lying in
$K$, since global invariants do and uniform limits preserve this
property. Therefore minimising the left side of {eq}`eq-spr-part6-eq-2` allows
restriction $f+h$ with $h\in J$ but cannot alter any path endpoint
difference. Telescoping proves the lower bound in {eq}`eq-spr-part6-eq-2`.

Let $c$ be the right side. On
$S=K\cup\pi_1(F)\cup\pi_2(F)$ with the integer graph metric
$d_F$, it is exactly the Lipschitz constant of $f|_K$.
The compact topometric space is normal, as in the preceding
lemma. For every $c'>c$, the topometric Tietze theorem extends
$f$ to a continuous $c'$-Lipschitz function on $S$, with the same
bounded range; rescale its range to $[0,1]$ when applying that
theorem. Ordinary Tietze then extends it to $X$.
Its $F$-gradient is at most $c'$, proving the reverse inequality
as $c'\downarrow c$. The constant-function case is immediate.
This proves {eq}`eq-spr-part6-eq-2`.

Each $F^m\cap K^2$ is compact. The coefficients $1/m$ tend to
zero. The quotient seminorms generate the Fréchet topology on
$Y/V$, and $N/V$ is dense there. Closedness of $V$ also ensures
that their common kernel on $C(K)$ is exactly $J$.
Thus this is precisely the weighted completion considered above.
:::

:::{prf:theorem} Noncompact real incidence exclusion
:label: thm-spr-ri-noncompactexclusion

Let $N\subseteq Y$ be a locally compact real incidence pair as
above. For every countable $\alpha$,

$$
N\in\Sigma^0_3(s_\alpha^N(Y))
       \quad\Longrightarrow\quad s_{\alpha+1}^N(Y)=N.
$$

In particular $Y/N$ has no successor lower fractional phantom length.
:::

:::{prf:proof}
By {prf:ref}`prop-spr-ri-localstages`, the current stage still has an
incidence presentation on $X$, with the same intrinsic source
$C(X)/I$. {prf:ref}`lem-spr-ds-lem-local` says that the assumed $\Sigma^0_3$
membership makes $V=\ker p_K$ closed in that current stage for
some compact $K$. Quotienting by this closed subspace preserves
the canonical stage quotients. The image of the denominator is
still $\Sigma^0_3$ in the quotient by
{prf:ref}`cor-spr-ds-cor-closed`, applied to $V\subseteq N$ in the
current canonical stage.

{prf:ref}`lem-spr-ri-localquotient` identifies this quotient with a weighted
compact incidence pair. The stage-zero case of
{prf:ref}`cor-spr-co-weightedcollapse` makes its first Solecki stage equal
to its denominator. {prf:ref}`cor-spr-ds-cor-closed` therefore gives the same collapse before quotienting. The
successor lower-fraction test relativizes to the excluded failure
of this collapse, as in the proof of {prf:ref}`cor-spr-co-weightedcollapse`.
:::

(sec-spr-circle)=
## Circle incidence and the transfer theorem

Automorphism implementers carry circle phases rather than real
potentials. Exponentiation relates the two sources, but need not be onto
their ambient completions. The argument below therefore works with
small logarithm charts and with continuous comparison maps in two
directions. An integral separation estimate prevents a small real
obstruction from disappearing after exponentiation. The final transfer
theorem is stated in the precise form needed by the multiplier argument.

We use $\delta_R=T_R$, so $\delta_Rf(x,y)=f(x)-f(y)$. Write $e(t)=\exp(2\pi it)$ and give $\mathbb T$ its geodesic distance in
$\mathbb R/\mathbb Z$. A circle incidence seminorm means the invariant pseudometric
$q_F(u)=\sup_{(x,y)\in F}d_{\mathbb T}(u(x),u(y))$.

(sec-spr-compact-logarithms-and-a-terminal-chart-criterion)=
### Compact logarithms and a terminal chart criterion

Let $K$ be compact metrizable and zero-dimensional. Let $I$ be a
uniformly closed unital real subalgebra of $C(K,\mathbb R)$, and let $J$ be
a closed subgroup of $C(K,\mathbb T)$ such that

$$
e(I)\subseteq J,\qquad \Re j,\Im j\in I\quad(j\in J).
$$ (eq-spr-part7-eq-1)

Set $B=C(K,\mathbb R)/I$ and $M=C(K,\mathbb T)/J$, with their intrinsic quotient
topologies. Exponentiation induces an open surjective homomorphism
$B\to M$. Surjectivity holds because a finite clopen refinement of
local logarithm charts gives a real logarithm of every member of
$C(K,\mathbb T)$. Openness follows from the Polish open mapping theorem.
Its kernel is discrete: if $\|f+I\|<1/4$ and $e(f)\in J$, subtract
$h\in I$ so that $\|f-h\|<1/4$. The principal logarithm of
$e(f-h)$ belongs to $I$ by {eq}`eq-spr-part7-eq-1` and continuous functional calculus,
so $f\in I$. Thus $B\to M$ is a local chart. The quotient of the
uniform circle metric agrees with $\|f+I\|$ on a sufficiently
small chart, by the same principal-logarithm argument.

Give $B$ a weaker Hausdorff topology defined by weighted incidence
seminorms

$$
p_n(f)=\sup_{m\geq1}c_{n,m}\|\delta_{R_{n,m}}f\|_\infty,
 \qquad c_{n,m}>0,\quad c_{n,m}\longrightarrow0,
$$ (eq-spr-part7-eq-2)

where each $R_{n,m}\subseteq K^2$ is compact and symmetric and $I$
is their common continuous kernel. Let $P$ be the completion.
Repeated relations allow an ordinary compact incidence seminorm
as a special case. For every $a>0$ write

$$
D_a=\overline{\{b\in B:\|b\|\leq a\}}^{\,P},\quad
 V=\bigcup_{a>0}D_a,\quad p(v)=\inf\{a:v\in D_a\}.
$$

The real gauge lemma makes $V$ a Banach space, its closed balls
are $D_a$, and $s_1^B(P)=\overline B^{\,V}$. Every $v\in V$ has
continuous difference coordinates on all the $R_{n,m}$, satisfying

$$
\sup_{n,m}\|v|_{R_{n,m}}\|_\infty\leq2p(v).
$$ (eq-spr-part7-eq-3)

This follows first on intrinsic balls and then by their closure.

:::{prf:lemma} Integral separation at a terminal real chart
:label: lem-spr-ci-sep

If $s_1^B(P)=B$, then the classes in $V/B$ represented by
integer-valued difference fields are uniformly separated. Every
subgroup consisting of such classes is therefore closed.
:::

:::{prf:proof}
The intrinsic Banach norm and $p|_B$ are equivalent; choose
$C\geq1$ with $\|b\|\leq Cp(b)$. For an integer-valued
$k\in V$, a real $f\in C(K)$, and a Lipschitz one-periodic
function $\varphi$, the weighted incidence inequalities give

$$
p(\delta(\varphi\circ f))
                  \leq\operatorname{Lip}(\varphi)p(\delta f-k).
$$ (eq-spr-part7-eq-4)

Indeed approximate $\delta f-k$ in $P$ by $\delta g_j$ with
$\|g_j\|_\infty<a$, for any $a>p(\delta f-k)$.
Then $\delta(f-g_j)\to k$; periodicity and the pointwise
Lipschitz inequality imply
$\delta(\varphi\circ(f-g_j))\to0$ in every seminorm {eq}`eq-spr-part7-eq-2`.
The differences from $\varphi\circ f$ have sup norm at most
$\operatorname{Lip}(\varphi)a$, proving {eq}`eq-spr-part7-eq-4`.

Suppose $p(k-\delta f)<\eta<1/(100C)$. Applying {eq}`eq-spr-part7-eq-4` to sine
and cosine gives $a,b\in I$ satisfying

$$
\|a-\cos(2\pi f)\|_\infty<4\pi C\eta,\qquad
 \|b-\sin(2\pi f)\|_\infty<4\pi C\eta.
$$

The invariant complex function $w=a+ib$ is within
$c=4\sqrt2\pi C\eta<1/4$ of $e(f)$, hence has no zero.
Its invariant polar unitary $z=w/|w|$ is within $2c<1/2$ of
$e(f)$. The principal logarithm $\theta$ of $e(f)\overline z$
satisfies $\|\theta\|_\infty<c/2$; use
$|e(t)-1|\geq4|t|$ for $|t|\leq1/2$.
Put $h=f-\theta$. Then $e(h)=z$ is invariant on all the
relations, so $\delta h\in B$ is integer-valued. By {eq}`eq-spr-part7-eq-3`,

$$
\|k-\delta h\|_{\infty,\cup R_{n,m}}
       <2\eta+c<1.
$$

The integer field $k-\delta h$ is zero, so $k\in B$.
Thus every nonzero integral class has quotient norm at least
$1/(100C)$. Differences have the same gap, proving closedness.
:::

Here is a version that does not require a global exponential lift
of the ambient circle group.

:::{prf:proposition} Terminal local chart criterion
:label: prop-spr-ci-chart

With the notation of
[](#sec-spr-compact-logarithms-and-a-terminal-chart-criterion),
suppose $G$ is a complete separable
abelian group containing $M$ continuously and densely. Assume:

1. there are compatible invariant metrics generating its topology
   whose pullbacks along $B\to M$ agree with {eq}`eq-spr-part7-eq-2` whenever the
   intrinsic norm of the real argument is less than a fixed $r>0$;
2. for every $(x,y)$ in every $R_{n,m}$, the character
   $uJ\mapsto u(x)\overline{u(y)}$ is well-defined and extends
   continuously to $G$.

Then

$$
                M\in\Sigma^0_3(G)\quad\Longrightarrow\quad
                s_1^M(G)=M.
$$

Equality of metric families can be replaced by uniform equivalence
on every sufficiently small intrinsic ball.
:::

:::{prf:proof}
First the real weighted first stage must be $B$. Otherwise the
weighted incidence obstruction in [](#sec-spr-real-incidence)
supplies nonnegative $v_j\in C(K)$ with

$$
\sum_jv_j\leq A,\qquad \|v_j+I\|\geq\delta>0,
 \qquad\sum_jp_n(v_j)<\infty\quad(n\in\mathbb N).
$$ (eq-spr-part7-eq-5)

The terminal $c_0$ category argument works in the circle chart.
For completeness, choose a small $t>0$. For
$a\in[-t,t]^{\mathbb N}$ the products

$$
                   \Phi(a)=\lim_l e\left(\sum_{j\leq l}a_jv_j\right)
$$

converge in $G$, uniformly for each target metric, and define a
product-continuous map. Finite products have intrinsic chart norm
at most $At$. If $M$ were $\Sigma^0_3$, Vaught regularization
would give a $G_\delta$ subset of $G$, contained in $M$, and
containing a sufficiently small intrinsic identity neighbourhood.
Choose $t$ so the finite products lie there, and write $D$ for
the inverse image of the $G_\delta$ set. For $a\in[-t,t]^{\mathbb N}$
put $B_a=[-t,t]^{\mathbb N}\cap([-t,t]^{\mathbb N}-a)$. Each coordinate
interval has positive length and contains both $0$ and $-a_j$.
Thus finitely supported points are dense in $B_a$, and so are
the points $z$ for which $z+a$ is finitely supported. It follows
that $D\cap B_a$ and $(D-a)\cap B_a$ are dense $G_\delta$
sets. Choose $z$ in their intersection. Then
$\Phi(a)=\Phi(z+a)\Phi(z)^{-1}\in M$. Hence
$\Phi([-t,t]^{\mathbb N})\subseteq M$.
The restriction to $\{0,t\}^{\mathbb N}$ is Borel into intrinsic $M$.
A countable cover by intrinsic balls of radius less than
$t\delta/3$ has one inverse image comeager in a cylinder.
Flipping a sufficiently late coordinate produces two images in
the same ball, whereas their quotient is $e(tv_j)$ and has
intrinsic distance at least $t\delta$. Here $t$ was also chosen
so all these elements lie in the fixed logarithm chart.
This contradiction proves $s_1^B(P)=B$.

On each sufficiently small closed intrinsic real ball the local
metric hypothesis identifies its completion in $P$ with the
closure of its exponential image in $G$. Scaling and taking
powers therefore defines a homomorphism
$E:V\to G$, extending exponentiation on $B$, with

$$
E(D_a)=\overline{e(\{b:\|b\|\leq a\})}^{\,G}
$$ (eq-spr-part7-eq-6)

for sufficiently small $a$. More explicitly, represent $v$ by a
bounded sequence from $B$, scale that bound into the fixed chart,
take the target limit there, and raise to the corresponding
integer power. The local uniformity and the source exponential
identity prove independence of choices and additivity.

The coordinate characters in the second hypothesis imply that every
member of $\ker E$ is integer-valued on all the relations.
Since $e(B)=M$, the inverse image $E^{-1}(M)$ is
$B+\ker E$. By {prf:ref}`lem-spr-ci-sep`, its image in $V/B$ is closed.
If $x\in s_1^M(G)$, the canonical neighbourhood-closure formula
and {eq}`eq-spr-part7-eq-6` give $x\in\bigcap_{a>0}M E(D_a)$, with small $a$
sufficing. Fix $x=m_0E(v)$ for one such radius. For all small
$a$ write $x=m_aE(v_a)$ with $p(v_a)\leq a$. Then
$v-v_a\in B+\ker E$, so $v+B$ is in the closure of the
closed subgroup $(B+\ker E)/B$. Consequently $E(v)\in M$
and $x\in M$. This is the desired collapse.
:::

(sec-spr-all-stages-for-compact-circle-incidence)=
### All stages for compact circle incidence

Let the compact relations and weights be as in {eq}`eq-spr-part7-eq-2`, let $I$ be
their real invariants and $J$ their circle invariants, and complete
$M=C(K,\mathbb T)/J$ for the weighted circle metrics
$\sup_m c_{n,m}q_{R_{n,m}}$. Denote the result by $G_w$.
The assumptions of {prf:ref}`prop-spr-ci-chart` hold: sufficiently
small real functions have no wrapping in their endpoint
differences, and every endpoint evaluation is controlled by its
positive-weight coordinate. Hence $M\in\Sigma^0_3(G_w)$
implies $s_1^M(G_w)=M$.

:::{prf:lemma} First compact circle stage
:label: lem-spr-ci-compactstage

Put $R=\operatorname{Eq}(\bigcup_{n,m}R_{n,m})$ and $Q=\overline R^{K^2}$.
The first canonical stage is the completion of the same intrinsic
group $M$ for $q_Q$.
:::

:::{prf:proof}
Let $C_\epsilon$ be the closure in $G_w$ of an intrinsic circle
ball of radius $\epsilon$. Finite-path multiplication shows

$$
C_\epsilon\cap M\subseteq\{uJ:q_Q(u)\leq2\epsilon\}.
$$ (eq-spr-part7-eq-7)

For the reverse comparison near zero, suppose $q_Q(u)\leq d$
with $d$ small. The oscillations of $\Re u$ and $\Im u$ along
$R$ are at most $2\pi d$. The real increasing-incidence gauge
calculation, or its threshold-function proof, gives functions
$a,b\in C(K,\mathbb R)$ which approximate $\Re u,\Im u$ uniformly
within $\pi d+\eta$ and have arbitrarily small gradients on
any prescribed finite list of compact testing relations.
For $d,\eta$ small, $a+ib$ is everywhere bounded away from zero.
Its polar unitary $h$ therefore has arbitrarily small gradients
on those relations and satisfies $d_\infty(h,u)\leq C(d+\eta)$
for an absolute constant $C$. Thus $u/h$ lies in an intrinsic
ball of that radius and its incidence field approximates that
of $u$.

For weighted target metrics first truncate each of finitely many
weight sequences; the omitted tails are bounded by
$\frac12\sup_{m>L}c_{n,m}$ for every circle function. Then
make the gradients on the finite retained relations small.
This proves

$$
\{uJ:q_Q(u)<d\}\subseteq C_{C'd}
$$ (eq-spr-part7-eq-8)

for small $d$ and a fixed constant $C'$.

The comparisons {eq}`eq-spr-part7-eq-7`–{eq}`eq-spr-part7-eq-8` identify the completion as well as the
source topology. A $q_Q$-Cauchy sequence is target-Cauchy, and
{eq}`eq-spr-part7-eq-8` places its limit in every $M C_\epsilon$, hence in the
canonical first stage. Conversely, approximate a member of
$\bigcap_{\epsilon>0}M C_\epsilon$ by $u_j\in M$ with
errors in $C_{2^{-j}}$. Products of two such error closures
are contained in the closure of the corresponding larger source
ball, so {eq}`eq-spr-part7-eq-7` makes $(u_j)$ a $q_Q$-Cauchy sequence.
These constructions are inverse and identify the canonical
topology, whose basic neighbourhoods are these relative source-ball
closures. In particular the completion embeds in $G_w$: if its
image is the identity, all endpoint characters on $R$ vanish;
uniform continuity of the limiting incidence field on $Q$ then
makes that field zero on $Q=\overline R$ as well.
Continuous invariance is unchanged by equivalence and
topological closure, so the intrinsic group remains $M$.
:::

:::{prf:theorem} Compact weighted circle exclusion
:label: thm-spr-ci-compact

For every countable $\alpha$,

$$
M\in\Sigma^0_3(s_\alpha^M(G_w))
        \quad\Longrightarrow\quad s_{\alpha+1}^M(G_w)=M.
$$

Thus no successor lower fractional phantom length occurs.
:::

:::{prf:proof}
At the original stage use {prf:ref}`prop-spr-ci-chart`.
{prf:ref}`lem-spr-ci-compactstage` makes the first stage ordinary compact
circle incidence. Repeating it handles successors. At a countable
limit, a cofinal sequence of stages supplies a countable compact
incidence family; finite unions make it increasing. The dense
source and projective topology identify that stage with its
completion for this family. {prf:ref}`prop-spr-ci-chart` applies to
each such family (ordinary metrics are repeated-relation instances
of {eq}`eq-spr-part7-eq-2`). Therefore the same collapse holds at every stage.
The usual relative additive test for a successor lower fractional value
would require exactly a failure of this implication.
:::

(sec-spr-locally-compact-incidence-stages)=
### Locally compact incidence stages

Let $X$ be zero-dimensional locally compact second countable
Hausdorff, and let $F_n\subseteq X^2$ be increasing compact
symmetric relations, enlarged by exhaustion diagonals. Put

$$
I_X=C(X,\mathbb R)^{\operatorname{Eq}(\cup F_n)},\qquad
 J_X=C(X,\mathbb T)^{\operatorname{Eq}(\cup F_n)},\qquad M_X=C(X,\mathbb T)/J_X.
$$

Give $M_X$ its quotient compact-open topology.
Let $G_X$ be its completion for the $q_{F_n}$.

Let $N_X=C(X,\mathbb R)/I_X$, and let $P_X$ be its real incidence
completion. Write $P_\alpha=s_\alpha^{N_X}(P_X)$ and
$G_\alpha=s_\alpha^{M_X}(G_X)$. The real stage-preservation
theorem presents $P_\alpha$ by an increasing family of compact
relations $F_{\alpha,n}$ on $X$, with the unchanged intrinsic
source $N_X$. Let $C_\alpha$ be the circle incidence completion
of $M_X$ on this same family. We choose the real presentations
recursively: at a successor take the compact-open relations on
$\overline{\operatorname{Eq}(\cup_nF_{\alpha,n})}^{X^2}$, and at a limit
combine a countable cofinal collection of earlier families.

:::{prf:lemma} One-sided stage comparisons
:label: lem-spr-ci-sandwich

At every countable stage there are continuous homomorphisms

$$
P_\alpha\xrightarrow{\ e_\alpha\ }G_\alpha
                    \xrightarrow{\ \theta_\alpha\ }C_\alpha
$$ (eq-spr-part7-eq-10)

whose source restrictions are exponentiation and the identity,
respectively. Neither map is asserted to be surjective.
:::

:::{prf:proof}
At stage zero exponentiation is continuous in every compact
incidence seminorm, hence extends from $N_X$ to $P_X$; its image
lies in $G_X$ by density. The identity gives the other map.
Continuous homomorphisms of covers are functorial for the
canonical filtration. Explicitly, if the map exists at a stage,
the inverse image of the target's first canonical subgroup is a
$\Pi^0_3$ subgroup containing the source denominator. Minimality
places the source's next subgroup inside this inverse image.
The restricted map is Borel for the intrinsic Polishable
topologies, hence continuous by automatic continuity. At limits
use the projective topologies. This constructs $e_\alpha$.

For $\theta_\alpha$ argue separately by induction. Assume it is
continuous at $\alpha$. Fix compact $K\subseteq X$ and consider
the intrinsic neighbourhood of $M_X$ consisting of classes with
representative within $\epsilon$ of an invariant on $K$.
Every pair of endpoints in $K$ joined by a finite path in
$\cup_nF_{\alpha,n}$ has circle difference at most
$2\epsilon$ on this source neighbourhood. Its endpoint character
is continuous on $G_\alpha$: compose $\theta_\alpha$ with
the finite product of edge evaluations. Thus the same bound holds
on the closure of this neighbourhood in $G_\alpha$.

On the source $M_X$, continuity of its representing functions
preserves the bound on the closure of the endpoint relation
inside $K^2$. The relative closure of every intrinsic identity
neighbourhood contains an identity neighbourhood in the next
canonical topology. Hence incidence on

$$
       \overline{\operatorname{Eq}(\cup_nF_{\alpha,n})\cap K^2}^{K^2}
$$

is continuous on $M_X$ for the topology induced from
$G_{\alpha+1}$. Density extends this homomorphism into the
complete group of continuous circle functions on that compact
relation. Along an exhaustion $K_n\subseteq\operatorname{int}
K_{n+1}$ these compact relations are cofinal with the compact-open
relations on $\overline{\operatorname{Eq}(\cup_nF_{\alpha,n})}^{X^2}$.
The resulting compatible maps give $\theta_{\alpha+1}$.
At a countable limit, the projective topology supplies all the
cofinal earlier maps, hence their combined incidence map.
:::

:::{prf:theorem} Locally compact circle exclusion
:label: thm-spr-ci-local

For every countable $\alpha$,

$$
           M_X\in\Sigma^0_3(G_\alpha)
                  \quad\Longrightarrow\quad G_{\alpha+1}=M_X.
$$

Consequently these circle incidence pairs have no successor lower
fractional phantom length.
:::

:::{prf:proof}
Closed-subgroup localisation supplies a compact $K\subseteq X$
such that the kernel $W$ of

$$
M_X\longrightarrow C(K,\mathbb T)/J_K,\qquad
 J_K=\overline{J_X|_K},
$$

is closed in $G_\alpha$. Restriction is onto: every circle function on
the zero-dimensional compact $K$ has a real logarithm, and the Tietze extension theorem
extends that logarithm to $X$. The Polish open mapping theorem
identifies the intrinsic quotient with $M=C(K,\mathbb T)/J_K$.
Set $I_K=\overline{I_X|_K}$. This is a closed unital real algebra;
it satisfies {eq}`eq-spr-part7-eq-1`, because real and imaginary parts of global
circle invariants are real invariants and exponentials of real
invariants are circle invariants.

For a compact testing graph $F=F_{\alpha,n}$, add its vertex
diagonal and let $d_F$ be its integer shortest-path distance. Put

$$
p_F(f)=\sup_{m\geq1}\frac1m
             \|\delta_{F^m\cap K^2}f\|_\infty.
$$ (eq-spr-part7-eq-9)

By $\theta_\alpha$, circle incidence $q_F$ is a continuous
pseudometric on $G_\alpha$; its quotient pseudometric
$\overline q_F$ is continuous on $G_\alpha/W$. For
$\|f\|_\infty<1/8$,

$$
p_F(f)\leq\overline q_F(e(f)J_K).
$$ (eq-spr-part7-eq-11)

Indeed every $j\in J_K$ has identical values at
$F$-path endpoints in $K$. Telescope along a path and use the
geodesic triangle inequality; the small range makes its endpoint
distance exactly $|f(x)-f(y)|$.

Conversely let $U$ be any identity neighbourhood in $G_\alpha/W$. Continuity of $e_\alpha$ gives
a compact testing graph $F$ and $\delta>0$ such that $\|\delta_Fh\|<\delta$ implies
$e_\alpha(h+I_X)W\in U$. If $p_F(f)<\delta$, the real topometric Tietze theorem extends $f$ from
$K$ to $K\cup\pi_1(F)\cup\pi_2(F)$ with graph Lipschitz constant strictly below $\delta$, and
the ordinary Tietze theorem extends it to $X$. The resulting exponential represents $e(f)J_K$ in
the source quotient, so that class lies in $U$. Together with {eq}`eq-spr-part7-eq-11`, this
proves uniform equivalence of the quotient target topology and the weighted real topology
{eq}`eq-spr-part7-eq-9` on every sufficiently small intrinsic real ball. For differences of
points in such a ball choose its radius less than $1/16$.

The weighted real seminorms in {eq}`eq-spr-part7-eq-9` have common kernel exactly
$I_K$. The nontrivial inclusion follows from the upper comparison:
if all
these seminorms of $f$ vanish, scale $f$ into the small chart;
its exponential is zero in the Hausdorff quotient $G_\alpha/W$, hence
belongs to $J_K$. Its principal logarithm belongs to $I_K$.
Each endpoint character for $F^m\cap K^2$ descends through $W$
and extends to the target quotient, since $\theta_\alpha$ and
a fixed finite path give a continuous product of edge evaluations.
Consequently this quotient satisfies both hypotheses of
{prf:ref}`prop-spr-ci-chart`, with weights $1/m$.

{prf:ref}`cor-spr-ds-cor-closed`, applied to $W\subseteq M_X$,
preserves the denominator's $\Sigma^0_3$ membership in the quotient.
{prf:ref}`prop-spr-ci-chart` gives collapse there. The same corollary
returns the asserted collapse to $G_\alpha$.
The relative additive test excludes every successor lower fractional value.
:::

:::{prf:theorem} Transfer from initial one-sided comparisons
:label: thm-spr-ci-transfer

Retain the locally compact space, compact relations, intrinsic real
and circle groups $N_X,M_X$, and incidence completions $P_X,G_X$
above. Let $Q$ be any Polish abelian group containing $M_X$
continuously and densely. Suppose there are continuous homomorphisms

$$
P_X\longrightarrow Q\longrightarrow G_X
$$ (eq-spr-part7-eq-12)

whose restrictions to the intrinsic sources are exponentiation and
the identity, respectively. Then, at every countable stage,

$$
M_X\in\Sigma^0_3(s_\alpha^{M_X}(Q))
       \quad\Longrightarrow\quad s_{\alpha+1}^{M_X}(Q)=M_X.
$$

In particular this cover has no successor lower fractional length.
:::

:::{prf:proof}
The proof of {prf:ref}`lem-spr-ci-sandwich` uses at stage zero only the two
maps in {eq}`eq-spr-part7-eq-12`. Starting with those maps constructs continuous maps
from the real canonical stage to $s_\alpha^{M_X}(Q)$ and from
that group to circle incidence on the compact relations presenting
the real stage. Functoriality constructs the first map. The common
intrinsic compact-neighbourhood bound on every finite-path endpoint,
followed by relation closure and completion, constructs the second.
Their restrictions remain exponentiation and the identity.

The proof of {prf:ref}`thm-spr-ci-local` uses precisely these two maps.
Under the stated additive hypothesis, closed compact-restriction
localisation gives $C(K,\mathbb T)/J_K$. The second map supplies the
weighted shortest-path lower estimate {eq}`eq-spr-part7-eq-11`, and the first map
and real topometric extension supply the reverse continuity.
Endpoint characters descend because their endpoints belong to
$K$, and $J_K$ is invariant along the presenting relations.
Thus {prf:ref}`prop-spr-ci-chart` applies to the localised quotient.
{prf:ref}`cor-spr-ds-cor-closed`, applied to the closed
compact-restriction kernel contained in $M_X$, returns its collapse
to $s_\alpha^{M_X}(Q)$, as claimed.
:::

(sec-spr-stone)=
## Strict multiplier scalar geometry

The unital scalar models of [](#sec-derivation-automorphism-length) and
[](#sec-lengths-primitive-ideal-space) use a uniform norm on a compact Boolean model of the
primitive spectrum. Here the strict topology is encoded by a positive weight on a locally
compact part of that model. We construct the comparison group and its incidence coordinates
first; [](#sec-spr-bridge) will show that the real comparison already factors through the first
canonical automorphism stage.

Let $A\ne0$ be a separable C*-algebra all of whose irreducible
representations are finite-dimensional. Write $X=\operatorname{Prim}(A)$ and
fix the faithful representation $A\subseteq\prod_{x\in X}A/x$,
where $A/x\cong M_{d(x)}$. Fix a strictly positive contraction
$h\in A$. Every $h_x$ is an invertible positive matrix.
For bounded matrix fields $b$ put

$$
q_a(b)=\max\{\sup_x\|b_xa_x\|,\sup_x\|a_xb_x\|\},
 \qquad a\in A.
$$

On unitary fields, the metric $q_h(u-v)$ defines the same topology
as all the $q_a(u-v)$. Indeed $hA$ and $Ah$ are dense in $A$;
if $a$ is close to $hb$ and to $ch$, the two terms are bounded
respectively by $\|b\|q_h(u-v)+2\|a-hb\|$ and
$\|c\|q_h(u-v)+2\|a-ch\|$. Adjoint convergence is included,
since $q_h(u^*-v^*)=q_h(u-v)$.

(sec-spr-the-scalar-stone-space)=
### The scalar Stone space

Choose a countable norm-dense subset $\mathcal D\subseteq A$
containing $h$. Let $\mathcal B$ be the Boolean algebra generated
by the sets

$$
            \{x\in X:\|a_x\|>r\},\qquad
                  a\in\mathcal D,\quad r\in\mathbb Q.
$$

It is countable. Its Stone space $K$ is compact metrizable and
zero-dimensional. Evaluation gives a map $j:X\to K$ with dense
image: every nonempty Boolean set contains a point of $X$.
No continuity of $j$ for the primitive topology is asserted.
Let $F=C(K)$, identified with the uniform closure in
$\ell^\infty(X)$ of the Boolean step functions.

:::{prf:lemma} Continuous weights and the locally compact part
:label: lem-spr-st-weights

For every $a\in A$, the function $x\mapsto\|a_x\|$ extends
uniquely to $w_a\in C(K,[0,\infty))$. Put $w=w_h$ and
$K_*=\{w>0\}$. Then $j(X)\subseteq K_*$, and $K_*$ is
zero-dimensional locally compact second countable. Moreover

$$
\lim_{\delta\downarrow0}\sup_{\{w\leq\delta\}}w_a=0
                         \qquad(a\in A).
$$ (eq-spr-part8-eq-1)

On scalar unitary fields coming from $C(K_*,\mathbb T)$, the strict
topology is precisely compact-open convergence. The strict
completion of $U(F)$ is

$$
                         S=C(K_*,\mathbb T).
$$
:::

:::{prf:proof}
For $a\in\mathcal D$, finite rational step approximations using
the displayed level sets converge uniformly to the norm function.
For arbitrary $a$, use
$|\|a_x\|-\|b_x\||\leq\|a-b\|$ and norm approximation
by $b\in\mathcal D$. This proves extension and uniqueness.
Strict positivity of $h_x$ gives $j(X)\subseteq K_*$.

For {eq}`eq-spr-part8-eq-1`, take $e_n(t)=t/(t+1/n)$. Given $\epsilon>0$, choose
$n$ so that $\|a-e_n(h)a\|<\epsilon$. On $X$,

$$
        \|a_x\|\leq\epsilon+n\|h_x\|\|a\|.
$$

Both weights extend continuously to $K$, so
$w_a\leq\epsilon+n w\|a\|$ throughout $K$. In particular
the supremum in {eq}`eq-spr-part8-eq-1` is at most $\epsilon+n\delta\|a\|$.

For scalar phases $s,t$,

$$
q_h(s-t)=\sup_{K_*}w|s-t|.
$$ (eq-spr-part8-eq-2)

Every set $\{w\geq\delta\}$ is compact in $K_*$, and every
compact subset of $K_*$ lies in such a set. Since $|s-t|\leq2$,
{eq}`eq-spr-part8-eq-2` is equivalent to compact-open convergence; {eq}`eq-spr-part8-eq-1` handles the
other strict tests as well. The resulting metric is complete:
a Cauchy sequence converges uniformly on each such compact, and
the bound $2w$ controls the tail. Separability follows from the
usual compact-open topology on this second countable locally
compact space.

To prove density of $U(F)$, choose a compact clopen
$D\subseteq K$ with
$\{w\geq\epsilon\}\subseteq D\subseteq K_*$. Such $D$
exists by compactness and zero-dimensionality. For $s\in S$,
the function equal to $s$ on $D$ and to $1$ on $K\setminus D$
belongs to $U(C(K))$ and has weighted error at most $2\epsilon$.
:::

(sec-spr-reconstructing-a-phase-from-multiplier-norm-data)=
### Reconstructing a phase from multiplier norm data

:::{prf:lemma} Weighted scalar reconstruction
:label: lem-spr-st-reconstruction

Let $u\in U(M(A))$, let $t:X\to\mathbb T$ be any scalar field, and
let $\delta>0$ satisfy

$$
                    \sup_x\|(u_x-t(x))h_x\|\leq\delta.
$$

There is $z\in U(F)$ such that

$$
\sup_x\|h_x\|\,|z(j(x))-t(x)|
                                      \leq64\delta.
$$ (eq-spr-part8-eq-3)

In particular every central multiplier unitary belongs to $S$.
:::

:::{prf:proof}
For $\lambda\in\{1,-1,i,-i\}$, the element
$(u-\lambda)h$ belongs to $A$. Its fibre norm therefore extends
to a continuous function $N_\lambda$ on $K$. Define, on $K_*$,

$$
r=\frac{N_{-1}^2-N_1^2}{4w^2}
       +i\frac{N_{-i}^2-N_i^2}{4w^2}.
$$

At a point of $X$, the hypothesis gives

$$
       |N_\lambda(j(x))-|t(x)-\lambda|w(j(x))|\leq\delta.
$$

Both quantities compared are at most $2w(j(x))$. Taking squares
and using the four elementary scalar identities gives

$$
|r(j(x))-t(x)|\leq\frac{2\sqrt2\delta}{w(j(x))}.
$$ (eq-spr-part8-eq-4)

Choose a clopen $D\subseteq K$ with

$$
                 \{w\geq32\delta\}\subseteq D
                          \subseteq\{w>16\delta\}.
$$

The empty choice is allowed when the first set is empty. On
$j(X)\cap D$, {eq}`eq-spr-part8-eq-4` gives $|r|\geq1-\sqrt2/8$; density and
continuity give the same positive lower bound throughout $D$.
Set $z=r/|r|$ on $D$ and $z=1$ off $D$. This is in $U(F)$.
On $D$ its weighted error is at most $4\sqrt2\delta$ by {eq}`eq-spr-part8-eq-4`
and $|r/|r|-t|\leq2|r-t|$. Off $D$, $w<32\delta$, so its
weighted error is at most $64\delta$. This proves {eq}`eq-spr-part8-eq-3`.

For a central multiplier unitary its fibre is a scalar field $t$
and the hypothesis holds for every positive $\delta$. Thus {eq}`eq-spr-part8-eq-3`
and {prf:ref}`lem-spr-st-weights` place $t$ in $S$.
:::

This lemma only reconstructs an already approximately scalar
field. It does not say that an arbitrary multiplier unitary is
close to a scalar field when finitely many commutators are small.

(sec-spr-the-complete-polish-cover)=
### The complete Polish cover

Let $\mathcal U=\prod_xU(M_{d(x)})$ with the strict field metric
$q_h$. This is a complete metric space: a Cauchy sequence is
norm-Cauchy at each fibre because $h_x$ is invertible, hence has
a unitary fibrewise limit; the uniform Cauchy estimates pass to
that limit. Let

$$
\mathcal N_A=\{u\in\mathcal U:uAu^*=A\}.
$$

It is a closed complete topological group. Indeed strict
convergence of unitaries gives norm convergence of $uau^*$ for
every $a\in A$, using

$$
\|uau^*-vav^*\|\leq\|(u-v)a\|+\|a(u^*-v^*)\|.
$$ (eq-spr-part8-eq-5)

The same holds for inverse conjugations, so normalising is a
closed condition. For multiplication, fixed normalising fields
transport the tests $a$ to $uau^*\in A$; when that field varies,
{eq}`eq-spr-part8-eq-5` makes the transported tests converge in norm. The uniform
bound on unitary fields then proves joint continuity.
Inversion is continuous by the identity for $q_h$ above.

Set $U_A=U(M(A))$ and

$$
                       V=\overline{U_A S}^{\,\mathcal N_A}.
$$

The scalar factor $S$ is central and closed. The multiplier factor
$U_A$ is closed: strict limits preserve $ua,au\in A$, hence
define a multiplier. It is normal in $\mathcal N_A$, since a
normalising field induces an automorphism of $A$ and therefore
of its multiplier algebra. The source $U_A$ is separable for
the strict topology: its left and right products with a countable
dense family in $A$ embed it in a countable product of separable
spaces. Thus $U_A S$ is separable and its closure $V$ is a
Polish group.

:::{prf:theorem} Strict scalar cover
:label: thm-spr-st-cover

Conjugation gives a continuous injective homomorphism

$$
V/S\longrightarrow\operatorname{Aut}(A)
$$ (eq-spr-part8-eq-6)

whose image contains $\operatorname{Inn}(A)$. The image is a Polishable
subgroup, equipped here with the quotient topology of $V/S$.
The intersection $U_A\cap S$ is $U(Z(M(A)))$.

Give $D=U_A S$ its intrinsic quotient Polish topology from
$U_A\times S$. The closed factors give an exact comparison of
covers

$$
\frac{V/S}{D/S}\ \cong\ \frac{V/U_A}{D/U_A},
 \quad D/S\cong\frac{U(M(A))}{U(Z(M(A)))},
 \quad D/U_A\cong\frac{S}{U(Z(M(A)))}.
$$ (eq-spr-part8-eq-7)

These comparisons preserve canonical stages and relative Borel
pointclasses. The group $V/U_A$ is abelian.
:::

:::{prf:proof}
The only nonformal issue for {eq}`eq-spr-part8-eq-6` is its scalar kernel. If
$t\in V$ acts trivially on $A$, irreducibility makes each $t_x$
scalar. Choose $u_n\in U_A$ and $s_n\in S$ such that
$u_ns_n\to t$ strictly. Put $t_n=t/s_n$. Then

$$
                   q_h(u_n-t_n)=q_h(u_ns_n-t)\longrightarrow0.
$$

{prf:ref}`lem-spr-st-reconstruction`, with positive errors tending to zero,
gives $z_n\in U(F)$ for which $s_nz_n\to t$ strictly.
Closedness of $S$ gives $t\in S$. Thus the kernel is exactly
$S$, proving injectivity. Continuity follows from {eq}`eq-spr-part8-eq-5`, and the
image is Polishable by the injective continuous Polish-group map.

A multiplier field is scalar precisely when it commutes with
$A$, hence lies in $Z(M(A))$. {prf:ref}`lem-spr-st-reconstruction` already
puts all its unitary elements in $S$, proving the intersection
claim. The multiplication map $U_A\times S\to D$ has closed
kernel $\{(c,c^{-1}):c\in U(Z(M(A)))\}$, so gives the asserted
intrinsic Polish topology. Quotienting the cover by either closed
factor is covered by {prf:ref}`cor-spr-ds-cor-closed`, since both
factors are contained in $D$; applying it to both factors proves {eq}`eq-spr-part8-eq-7` and stagewise preservation.
Finally $D/U_A$ is the dense image of the abelian group $S$ in
$V/U_A$. Continuity of commutators makes that whole quotient
abelian.
:::

(sec-spr-exact-weighted-real-scalar-distance)=
### Exact weighted real scalar distance

For a bounded real function $f$ on $X=\operatorname{Prim}(A)$ put

$$
f^*(x)=\inf_{U\ni x}\sup_U f,\qquad
 f_*(x)=\sup_{U\ni x}\inf_U f,\qquad
 O_h(f)=\frac12\sup_{x\in X}\|h_x\|(f^*(x)-f_*(x)).
$$

The upper regularization is upper semicontinuous, and the lower
regularization is lower semicontinuous. Multiplication by the
scalar field $f$ is understood in the full fibre product.

:::{prf:lemma} Finite multiplier partitions
:label: lem-spr-st-partition

Let $B$ be a separable C*-algebra and let ideals $J_1,\ldots,J_l$
have sum $B$. There are positive contractions $e_i\in M(B)$
such that $\sum_i e_i=1$ and $e_iB\subseteq J_i$.
:::

:::{prf:proof}
For two ideals, Chinese remainders give the surjection
$B\to B/J_1\oplus B/J_2$. The noncommutative Tietze theorem
extends this to a surjection of multiplier algebras. Lift the
positive contraction $(0,1)$ to a positive contraction $e$ in
$M(B)$. Then $eB\subseteq J_1$ and $(1-e)B\subseteq J_2$.

For the induction let $J=J_1+\cdots+J_{l-1}$. Obtain $e$ with
$eB\subseteq J$ and $(1-e)B\subseteq J_l$. By induction choose
a partition $b_i\in M(J)$ subordinate to the first $l-1$ ideals.
The operators $e^{1/2}b_i e^{1/2}$ are multipliers of $B$:
$e^{1/2}B\subseteq J$, so their left and right products with
$B$ belong to $B$. Their products with $B$ belong to $J_i$,
and their sum is $e$. Add $1-e$ to obtain the desired partition.

The multiplier extension used here is the following: a surjection between
separable C*-algebras extends surjectively to multiplier algebras.
:::

The factor $\tfrac12$ in the following distance formula has the same
oscillation interpretation as the classical function-algebra distance
principle.

:::{prf:lemma} Unweighted multiplier scalar distance
:label: lem-spr-st-unweighted

For a bounded real $f$ on the primitive spectrum of any separable
C*-algebra $B$,

$$
\inf_{b\in M(B)_{\mathrm{sa}}}\sup_x\|f(x)1-b_x\|
                =\frac12\sup_x(f^*(x)-f_*(x)).
$$ (eq-spr-part8-eq-12)

Approximants for the infimum can be chosen with
$\|b\|\leq\|f\|_\infty$.
:::

:::{prf:proof}
Write the right side as $o$, fix $r>o$, and choose a sufficiently
fine finite grid of centres $c_i$ in $[-\|f\|_\infty,\|f\|_\infty]$.
The open sets

$$
           U_i=\{f^*<c_i+r\}\cap\{f_*>c_i-r\}
$$

cover the spectrum: at every point the interval
$(f^*(x)-r,f_*(x)+r)$ has length at least $2(r-o)>0$.
This is a finite cover because the range grid is finite;
quasicompactness of the entire spectrum is unnecessary.
Apply {prf:ref}`lem-spr-st-partition` to its ideals and put
$b=\sum_i c_i e_i$. At a fibre $x$, each nonzero $e_i(x)$
has $x\in U_i$, so $|c_i-f(x)|<r$. Positivity and
$\sum e_i(x)=1$ give $\|b_x-f(x)1\|\leq r$, and
$\|b\|\leq\|f\|_\infty$.

For necessity, suppose the left norm is at most $d$ and let
$t$ be any cluster value of $f$ along neighbourhoods of $x$.
For each $k\in B$ the function
$y\mapsto\|(b_y-t)k_y\|$ is lower semicontinuous. A net
$y\to x$ with $f(y)\to t$ therefore gives
$\|(b_x-t)k_x\|\leq d\|k\|$. Nondegeneracy of the
fibre representation (or an approximate unit) implies
$\|b_x-t\|\leq d$. Apply this to the two extreme cluster
values to get $f^*(x)-f_*(x)\leq2d$.
:::

:::{prf:theorem} Weighted multiplier scalar distance
:label: thm-spr-st-weightedreal

For every bounded real function $f$ on $X$,

$$
\boxed{\displaystyle
 \inf_{a\in M(A)_{\mathrm{sa}}}\|(f1-a)h\|=O_h(f).}
$$ (eq-spr-part8-eq-13)

Approximants can be chosen with $\|a\|\leq\|f\|_\infty$.
The equality is an infimum assertion; no minimising multiplier
is claimed.
:::

:::{prf:proof}
For necessity fix an approximant with error at most $d$.
If $t$ is a neighbourhood cluster value of $f$ at $x$, lower
semicontinuity of the norm of $(a-t)h\in A$ gives

$$
                         \|(a_x-t)h_x\|\leq d.
$$

Indeed along a net approaching that cluster value the norm is
at most $d+|f(y)-t|\|h\|$. Taking the two extreme cluster
values and subtracting proves
$\|h_x\|(f^*(x)-f_*(x))\leq2d$, so $O_h(f)\leq d$.

For the converse fix $r>O_h(f)$ and $c>1$. Choose continuous
functions $\varphi_j$ compactly supported in $(0,1]$ such that

$$
\sum_j\varphi_j(t)^2=1\quad(0<t\leq1),\qquad
 \operatorname{supp}\varphi_j\subseteq[\lambda_j,c\lambda_j]
$$ (eq-spr-part8-eq-14)

for positive $\lambda_j$, with locally finite supports. Such a
partition follows by using geometric intervals of ratio strictly
less than $c$ and normalising a subordinate partition. The sums
$\sum_j\varphi_j(h)^2$ converge strictly to $1$.

Let $J_j$ be the ideal generated by $\varphi_j(h)$. At every
$x\in\operatorname{Prim}(J_j)$ we have $\|h_x\|\geq\lambda_j$.
Oscillation relative to this open primitive subspace is no larger
than oscillation in $X$. {prf:ref}`lem-spr-st-unweighted` therefore gives
$a_j\in M(J_j)_{\mathrm{sa}}$ with

$$
\|f1-a_j\|_{\operatorname{Prim}(J_j)}\leq r/\lambda_j,
             \qquad\|a_j\|\leq M:=\|f\|_\infty.
$$ (eq-spr-part8-eq-15)

The norm bound follows from that lemma, or by clipping a real
approximant to $[-M,M]$ by functional calculus, which cannot
increase its distance from any scalar in that interval.

Set

$$
a=\sum_j\varphi_j(h)a_j\varphi_j(h).
$$ (eq-spr-part8-eq-16)

Each summand belongs to $J_j\subseteq A$. The series converges
strictly to a selfadjoint multiplier of norm at most $M$.
Here is the tail estimate: the row/column Cauchy–Schwarz inequality gives, for
$b\in A$ and a finite tail $T$,

$$
\left\|\sum_{j\in T}\varphi_j(h)a_j\varphi_j(h)b\right\|
 \leq M\left\|b^*\Bigl(\sum_{j\in T}\varphi_j(h)^2\Bigr)b
             \right\|^{1/2}.
$$

This tends to zero, and the adjoint estimate controls the left
products. Positivity bounds the norms of all partial sums by $M$.

Apply row/column Cauchy–Schwarz once more, now to

$$
                \sum_j\varphi_j(h)(f1-a_j)\varphi_j(h)h.
$$

By {eq}`eq-spr-part8-eq-15`, the square of the column norm is bounded by

$$
\begin{split}
 \left\|\sum_j h\varphi_j(h)(f1-a_j)^2\varphi_j(h)h\right\|
 &\leq\left\|\sum_j(r/\lambda_j)^2h^2\varphi_j(h)^2\right\|\\
 &\leq c^2r^2\left\|\sum_j\varphi_j(h)^2\right\|
 \leq c^2r^2.
 \end{split}
$$

Only $h$ and $\varphi_j(h)$ were commuted; no commutation with
$a_j$ was used. The row norm is at most one. Passing to the
strict limit in {eq}`eq-spr-part8-eq-16` gives $\|(f1-a)h\|\leq cr$.
Let $c\downarrow1$ and $r\downarrow O_h(f)$ to prove {eq}`eq-spr-part8-eq-13`.
:::

:::{prf:lemma} Uniformly small scalar logarithms
:label: lem-spr-st-smalllogs

Fix $0<a<\pi$. There is $L_a<\infty$ such that every bounded
real function $f$ on $X$ with $\|f\|_\infty\leq a$ satisfies

$$
\frac1{L_a}O_h(f)
     \leq\inf_{u\in U(M(A))}q_h(e^{if}-u)\leq O_h(f).
$$ (eq-spr-part8-eq-16a)

Thus bounded small logarithm charts have the same local uniformity
as the weighted real scalar distance.
:::

:::{prf:proof}
Choose a real Lipschitz function $\chi$ on $\mathbb T$, for its chord
metric, satisfying $\chi(e^{it})=t$ for $|t|\leq a$, and let
$L_a$ be a Lipschitz constant. For each such $t$, the divided
difference $(\chi(z)-t)/(z-e^{it})$ is bounded by $L_a$ on
$\mathbb T$. Functional calculus therefore gives, fibrewise,

$$
\|(\chi(u_x)-f(x)1)h_x\|
       \leq L_a\|(u_x-e^{if(x)})h_x\|.
$$

The value at the removable point can be chosen bounded; the
spectral theorem gives the estimate even if no continuous value
of the divided difference exists there. The same estimate on
the left follows by adjoints, since $\chi(u_x)-f(x)1$ is
selfadjoint. Taking suprema and using
$\chi(u)\in M(A)_{\rm sa}$ proves the first inequality through
{prf:ref}`thm-spr-st-weightedreal`. This argument uses scalar divided
differences, and requires no operator-Lipschitz assertion.

For any selfadjoint multiplier $b$, the scalar divided difference
$(e^{it}-e^{ir})/(t-r)$ has absolute value at most one on the
real line. As $f$ is scalar in every fibre, functional calculus
gives $q_h(e^{ib}-e^{if})\leq q_h(b-f1)$. Taking the
infimum over $b$ proves the second inequality.
:::

:::{prf:proposition} Compact weighted Stone relations
:label: prop-spr-st-stonerelations

For $x\in X$ put

$$
                  K_x=\bigcap_{U\ni x}\overline{j(U)}^{\,K}.
$$

This is a nonempty compact subset of $K_*$, and
$w\geq\|h_x\|$ on $K_x$. For $m\geq0$ put

$$
R_m=\overline{\bigcup_{\|h_x\|\geq2^{-m}}K_x\times K_x}^{\,K^2}.
$$ (eq-spr-part8-eq-17)

Each $R_m$ is compact and lies in
$\{w\geq2^{-m}\}^2\subseteq K_*^2$. If $f\in C(K,\mathbb R)$ is
restricted to $X$ through $j$, then

$$
O_h(f)\leq\sup_{m\geq0}2^{-m}\|\delta_{R_m}f\|_\infty
                         \leq2O_h(f).
$$ (eq-spr-part8-eq-18)

Thus the exact weighted real quotient distance is equivalent to
an explicitly specified countable weighted compact incidence
seminorm on the locally compact Stone space.
:::

:::{prf:proof}
The compact neighbourhood closures have the finite intersection
property. Lower semicontinuity of $x\mapsto\|h_x\|$ implies
$w\geq\|h_x\|$ on their intersection. Since $\|h_x\|>0$,
this places $K_x$ in $K_*$. Compactness and continuity give

$$
                  f^*(x)=\max_{K_x}f,\qquad
                  f_*(x)=\min_{K_x}f.
$$

The asserted containment proves compactness of {eq}`eq-spr-part8-eq-17` inside
$K_*^2$. For each $x$, choose $m$ with
$2^{-m}\leq\|h_x\|<2^{1-m}$; its contribution to $2O_h(f)$
is then bounded by twice the corresponding term in {eq}`eq-spr-part8-eq-18`.
Conversely every constituent $K_x^2$ of $R_m$ has coefficient
$2^{-m}\leq\|h_x\|$, giving the other inequality. Taking the
closure in {eq}`eq-spr-part8-eq-17` does not change the supremum for continuous $f$.
:::

:::{prf:remark} Bounded charts
:label: rem-spr-bounded-charts

The weighted distance theorem applies to bounded real functions.
In particular it applies to the bounded Stone logarithms used in
uniformly small circle charts. It does not equip all of
$C(K_*,\mathbb R)$ with finite continuous seminorms: an unbounded
function can have infinite weighted oscillation. That distinction
must be respected in a subsequent canonical-stage comparison.
:::

(sec-spr-a-comparison-with-the-automorphism-cover)=
### A $\Pi^0_3$ comparison with the automorphism cover

Put $G=\overline{\operatorname{Inn}(A)}^{\operatorname{Aut}(A)}$ and let $H$ be the image
of $V/S$ in $G$, with its quotient Polish topology. Every
automorphism in $G$ fixes every primitive ideal: this follows
by taking point-norm limits on each ideal, for the automorphisms
and their inverses. Thus it induces an automorphism of each
matrix fibre.

:::{prf:proposition} The cover is a $\Pi^0_3$ subgroup
:label: prop-spr-st-roofpi3

The subgroup $H$ is $\Pi^0_3$ in $G$. In particular the identity
on the inner denominator extends to a continuous homomorphism

$$
s_1^{\operatorname{Inn}(A)}(G)\longrightarrow H.
$$ (eq-spr-part8-eq-19)

The inclusion is all that will be needed; equality is not asserted.
:::

:::{prf:proof}
For $g,g'\in G$, choose arbitrary fibre implementers $u_x,v_x$
and define

$$
D_h(g,g')=\sup_x\min_{t\in\mathbb T}
     \max\{\|(u_x-v_xt)h_x\|,\|h_x(u_x-v_xt)\|\}.
$$ (eq-spr-part8-eq-20)

This is independent of the choices. At each fibre it is the
quotient metric for the isometric scalar action on the compact
unitary group with its $q_{h_x}$ metric. Consequently {eq}`eq-spr-part8-eq-20` is
a metric. Each fixed fibre automorphism coordinate is continuous
for point-norm convergence: lift finitely many matrix units to
$A$ and test their images. The fibre quotient metric is continuous
on this compact coordinate group. Therefore $D_h$, a supremum
of these continuous functions, is lower semicontinuous on
$G\times G$.

The quotient $V/S$ has the compatible metric

$$
                  d_S(uS,vS)=\inf_{s\in S}q_h(u-vs).
$$

It is complete. Indeed $S$ acts isometrically on the complete
metric space $V$; align representatives of a Cauchy subsequence
so successive distances are summable, take their limit in $V$,
and then return to the original Cauchy sequence.

On the inner source, with $u,v\in U(M(A))$, we have

$$
D_h(\operatorname{Ad} u,\operatorname{Ad} v)\leq d_S(uS,vS)
                                    \leq65D_h(\operatorname{Ad} u,\operatorname{Ad} v).
$$ (eq-spr-part8-eq-21)

The first bound is pointwise minimisation. For the second choose
minimising phases $t_x$ for {eq}`eq-spr-part8-eq-20`. If $D_h<\delta$, then

$$
                       \|(u_x^*v_x-\overline{t_x})h_x\|
                                     \leq\delta.
$$

{prf:ref}`lem-spr-st-reconstruction` gives $z\in U(F)$ with
$\sup_x\|h_x\||z_x-\overline{t_x}|\leq64\delta$.
Correcting $v$ by $\overline z$ changes either strict test by
at most $64\delta$, so $q_h(u-v\overline z)\leq65\delta$.
Let $\delta$ decrease to $D_h$. This argument uses no centrality
of $h$.

Moreover $D_h$ convergence implies point-norm convergence,
including inverses. To see this, choose minimising phases at
each fibre, use density of $hA$ and $Ah$ to transfer uniform
$q_h$ bounds to every $q_a$, and apply {eq}`eq-spr-part8-eq-5`. The adjoint
identity gives the inverse comparison.

It follows that $H$ is exactly the $D_h$-closure of the inner
source inside $G$. One inclusion follows by density of the
source in $V/S$ and $D_h\leq d_S$. For the other, a sequence
of source points tending in $D_h$ to $g\in G$ is $d_S$-Cauchy
by {eq}`eq-spr-part8-eq-21`, hence converges in $V/S$; its image in $G$ is $g$ by
the preceding point-norm comparison.

Choose a countable intrinsically dense source family $(n_j)$.
It is also dense for $d_S$ and $D_h$. Thus

$$
H=\bigcap_{m\geq1}\bigcup_j
                         \{g\in G:D_h(g,n_j)\leq2^{-m}\}.
$$ (eq-spr-part8-eq-22)

Each innermost set is closed by lower semicontinuity, proving
$\Pi^0_3$ membership. Minimality of the first canonical
subgroup gives its inclusion in $H$. This inclusion is Borel
for the intrinsic Polishable topologies, hence continuous by
automatic continuity, proving {eq}`eq-spr-part8-eq-19`.
:::

(sec-spr-initial-incidence-comparisons-for-the-scalar-cover)=
### Initial incidence comparisons for the scalar cover

Put $Q=V/U_A$, $J=S\cap U_A=U(Z(M(A)))$, and $M=S/J$,
where $M$ has its intrinsic quotient compact-open topology.
Let $I$ be the real continuous invariants of all the compact
relations $R_m$ on $K_*$. Add compact exhaustion diagonals to
these relations if necessary; they do not affect any differences.
Let $P$ be the real incidence completion of
$C(K_*,\mathbb R)/I$ for $\|\delta_{R_m}f\|_\infty$, and let $C$
be the corresponding circle incidence completion.

:::{prf:lemma} The intrinsic scalar kernel
:label: lem-spr-st-scalarkernel

The group $J$ consists exactly of the continuous circle functions
invariant on every $R_m$. In particular $\exp(iI)\subseteq J$,
and real and imaginary parts of members of $J$ belong to $I$.
:::

:::{prf:proof}
Suppose $s\in S$, $u\in U_A$, and $q_h(s-u)<\eta$.
For $x\in X$ and $t\in s(K_x)$ choose a net $x_i\to x$
such that $s(j(x_i))\to t$. Such a net exists by the definition
of $K_x$; all relevant Stone points eventually lie in a compact
subset of $K_*$ because $\|h_{x_i}\|$ is bounded below near $x$.
Lower semicontinuity of the fibre norm of $(u-t)h\in A$ gives

$$
\|(u_x-t)h_x\|\leq\eta.
$$ (eq-spr-part8-eq-23)

For $k,l\in K_x$ subtract the two bounds to obtain

$$
\|h_x\|\,|s(k)-s(l)|\leq2\eta.
$$ (eq-spr-part8-eq-24)

For $s\in J$ let $u=s$ and $\eta\downarrow0$, proving
invariance on the constituents of every $R_m$, then on their
closures by continuity.

Conversely, invariance of $s$ on $R_m$ gives zero local
oscillation on $X$ for the bounded real functions $\Re s$ and
$\Im s$. Their exact weighted real distances from selfadjoint
multipliers vanish by {prf:ref}`thm-spr-st-weightedreal`. The approximating
multipliers are uniformly bounded. A bounded strict Cauchy
sequence of multipliers has a multiplier limit: multiplying on
either side by any element of $A$ gives norm limits in $A$,
which define the limiting double centralizer. Thus $\Re s$
and $\Im s$ are scalar multipliers, and $s\in J$.
This also proves the final assertions, directly from invariance.
:::

:::{prf:lemma} Spectral cutoff exponential comparison
:label: lem-spr-st-cutoffexp

Exponentiation extends to a continuous homomorphism $P\to Q$.
There is also a continuous homomorphism $Q\to C$ restricting
to the identity on the intrinsic circle source $M$.
:::

:::{prf:proof}
We first prove continuity of exponentiation from the real
incidence source into $Q$. Fix $\epsilon,\delta>0$, with
$3\epsilon<1$, and choose $m$ so that $2^{-m}<\epsilon$.
Suppose $f\in C(K_*,\mathbb R)$ satisfies
$\|\delta_{R_m}f\|_\infty<\delta$. No global boundedness
of $f$ is assumed.

Let $B_\epsilon$ be the ideal generated by $(h-\epsilon)_+$.
Its primitive space is $\{x:\|h_x\|>\epsilon\}$.
The restriction of $f$ to this space is bounded, since its Stone
image lies in the compact set $\{w\geq\epsilon\}\subseteq K_*$.
Its local oscillation there is less than $\delta$, because its
cluster sets are contained in $K_x$ and $K_x^2\subseteq R_m$
for these $x$. {prf:ref}`lem-spr-st-unweighted` therefore supplies
$a\in M(B_\epsilon)_{\rm sa}$ with

$$
\sup_{x\in\operatorname{Prim}(B_\epsilon)}\|a_x-f(j(x))1\|
                          <\delta.
$$ (eq-spr-part8-eq-25)

Choose continuous functions $0\leq\varphi,\psi\leq1$ on
$[0,1]$ with $\varphi=0$ on $[0,\epsilon]$,
$\varphi=1$ on $[2\epsilon,1]$, $\psi=0$ on
$[0,2\epsilon]$, and $\psi=1$ on $[3\epsilon,1]$.
Then $\varphi\psi=\psi$. The selfadjoint element
$a'=\varphi(h)a\varphi(h)$ belongs to $A$, since
$\varphi(h)\in B_\epsilon$. Fibrewise scalarity of $f$ gives

$$
             (a'-f1)\psi(h)=\varphi(h)(a-f1)\psi(h),
$$

whose norm is at most $\delta$ by {eq}`eq-spr-part8-eq-25`; the left-sided
estimate follows by adjoints. For each scalar $t\in\mathbb R$,
the function $(e^{iz}-e^{it})/(z-t)$ on the real line has
absolute value at most one. Functional calculus therefore gives

$$
\|(e^{ia'}-e^{if})\psi(h)\|\leq\delta,
 \qquad\|\psi(h)(e^{ia'}-e^{if})\|\leq\delta.
$$

Since $\|(1-\psi(h))h\|\leq3\epsilon$ and both
exponentials are unitary, it follows that

$$
q_h(e^{ia'}-e^{if})\leq\delta+6\epsilon.
$$ (eq-spr-part8-eq-26)

As $e^{ia'}\in U_A$, this proves the required continuity
into the quotient $Q$. The map is a homomorphism because
its arguments are scalar phases. It kills $I$ by
{prf:ref}`lem-spr-st-scalarkernel`, and extends to the completion $P$
because the target $Q$ is a complete Polish abelian group.

For the reverse map, {eq}`eq-spr-part8-eq-24` and continuity on the compact
relation closure show

$$
\sup_{(k,l)\in R_m}|s(k)-s(l)|
       \leq 2^{m+1}\inf_{u\in U_A}q_h(s-u).
$$ (eq-spr-part8-eq-27)

The right-hand side describes quotient identity neighbourhoods:
$\inf_u q_h(s-u)<\eta$ means that the coset of $s$ meets
the strict $\eta$-ball about the identity. Hence every compact
circle incidence coordinate is continuous on the dense source
$M\subseteq Q$. These homomorphisms extend to $Q$, and
their compatible values lie in $C$ by source density.
:::

(sec-spr-bridge)=
## The first-stage multiplier bridge

We use $G,N,V,H,Q,S,J,M,I,P,C$ from [](#sec-spr-stone).
In this section write $B=C(K_*,\mathbb R)/I$ for the intrinsic real source.
The exponential $f\mapsto e^{if}$ is used in the estimates; composing
with $f\mapsto2\pi f$ gives the normalisation $e(f)=e^{2\pi if}$
in the transfer theorem of [](#sec-spr-circle).
The crucial point is that the real source map factors through a cover
of $s_1^N(G)$. A norm bound on a real implementer may depend on the
individual source element. The continuity estimate will instead use
a fixed positive spectral cutoff, followed by exponentiation.

:::{prf:lemma}
:label: lem-spr-gd-goldstine

Let $A$ be a separable C*-algebra, let $h\in A_+$, and suppose that
$b=b^*\in A^{**}$ satisfies

$$
\|b\|\le M,\qquad \|bh\|\le r,
 \qquad [ib,a]\in A\quad(a\in A),
$$ (eq-spr-part10-eq-1)

where $M,r>0$. Write $\delta(a)=[ib,a]$.
There is a sequence $(a_j)\subseteq A_{\rm sa}$ such that

$$
\|a_j\|\le M,\qquad \|a_jh\|\le r,
 \qquad \operatorname{ad}(ia_j)(a)\longrightarrow\delta(a)
                    \quad\hbox{in norm for every }a\in A.
$$ (eq-spr-part10-eq-2)

Since the implementers are self-adjoint, the same bounds hold for
$\|ha_j\|$ and $\|hb\|$.
:::

:::{prf:proof}
Give the real Banach space $A_{\rm sa}$ the equivalent norm

$$
       \nu(a)=\max\{M^{-1}\|a\|,r^{-1}\|ah\|\}.
$$

The real-linear map

$$
       a\longmapsto(M^{-1}a,r^{-1}ah)
$$

is an isometry into $(A_{\rm sa})\oplus_\infty A_{\mathbb R}$, where
$A_{\mathbb R}$ denotes the underlying real Banach space. Its second
adjoint is an isometry, and, under the canonical identifications
of the biduals, is the map

$$
       c\longmapsto(M^{-1}c,r^{-1}ch),\qquad c\in A^{**}_{\rm sa}.
$$

Here multiplication by the fixed $h\in A$ is weak-star continuous. Thus the bidual norm of $\nu$
is exactly $\max\{M^{-1}\|c\|,r^{-1}\|ch\|\}$. By Goldstine's theorem, {eq}`eq-spr-part10-eq-1`
admits a net $(c_\lambda)$ in the closed $\nu$-unit ball converging weak-star to $b$.

Fix $d_1,\ldots,d_k\in A$. The tuples

$$
([ic_\lambda,d_1],\ldots,[ic_\lambda,d_k])\in A^k
$$

converge weakly to $(\delta(d_1),\ldots,\delta(d_k))$.
Indeed each coordinate has that weak-star limit in $A^{**}$,
the limit belongs to $A$ by hypothesis, and the restrictions of
the weak-star coordinate functionals are precisely the weak
functionals of $A$.
The weak and norm closures of a convex set agree. Hence every
such tuple can be approximated in norm by a finite convex
combination of the displayed tuples. The corresponding convex
combination $a$ of the $c_\lambda$ remains in the closed
$\nu$-unit ball.

Apply this to the first $j$ members of a norm-dense sequence
in $A$, with error $1/j$. The resulting $a_j$ have the asserted
bounds. Since $\|\operatorname{ad}(ia_j)\|\le2M$ and $\|\delta\|\le2M$,
approximation on that dense sequence implies point-norm
convergence on all of $A$.
:::

:::{prf:corollary}
:label: cor-spr-gd-exponential

Under the hypotheses of {prf:ref}`lem-spr-gd-goldstine`, for every $t\in\mathbb R$
the automorphism $\exp(t\delta)$ is a point-norm limit of
$\operatorname{Ad}(e^{ita_j})$, with $e^{ita_j}\in U(\widetilde A)$ and

$$
\max\{\|(e^{ita_j}-1)h\|,\|h(e^{ita_j}-1)\|\}
                                   \le |t|r.
$$ (eq-spr-part10-eq-3)

The convergence of the automorphisms is uniform for $t$ in a
fixed compact interval, in each point-norm test.
:::

:::{prf:proof}
Put $D_j=\operatorname{ad}(ia_j)$. We have $D_j\to\delta$ pointwise and

$$
\|D_j\|,\|\delta\|\le2M.
$$

Induction gives $D_j^n(a)\to\delta^n(a)$ for each $a\in A$ and
each $n$. The uniformly bounded exponential-series tails give
$e^{tD_j}(a)\to e^{t\delta}(a)$ uniformly on bounded $t$-intervals.
The power-series identity gives $e^{tD_j}=\operatorname{Ad}(e^{ita_j})$.
The entire function

$$
g_t(s)=\begin{cases}(e^{its}-1)/s,&s\ne0,\\ it,&s=0\end{cases}
$$

has $\sup_{s\in\mathbb R}|g_t(s)|\le|t|$. Functional calculus gives
$(e^{ita_j}-1)h=g_t(a_j)a_jh$, proving the right bound in {eq}`eq-spr-part10-eq-3`.
The left bound follows by adjoints. The same argument works
with $-t$, so inverses converge as well.
:::

:::{prf:lemma}
:label: lem-spr-gd-central-stone

Let $X=\operatorname{Prim}(A)$, let $\mathcal B$ be a Boolean algebra
of subsets of $X$ generated by primitive open sets, and let $K$ be
its Stone space. With $j:X\to K$ the evaluation map, there is a
unital isometric $*$-homomorphism

$$
                 \iota:C(K)\longrightarrow Z(A^{**})
$$

which sends $1_U$ to the central support of the ideal with
primitive space $U$, for every generating open set $U$.
Moreover, for $a_1,\ldots,a_l\in A$ and $g_1,\ldots,g_l\in C(K)$,

$$
\left\|\sum_{i=1}^l a_i\iota(g_i)\right\|
   =\sup_{x\in X}\left\|\sum_{i=1}^l (a_i)_x g_i(j(x))\right\|.
$$ (eq-spr-part10-eq-6)
:::

:::{prf:proof}
For an open $U\subseteq X$, write $I_U$ for its ideal and
$z_U\in Z(A^{**})$ for the support projection, so
$I_U^{**}=z_UA^{**}$. The correspondence preserves finite unions
and intersections. Every atom of a finite Boolean algebra generated
by such opens has the form $U\setminus V$, for open $U,V$; assign
to it the projection $z_U(1-z_V)$. Empty atoms give zero projections,
because $U\subseteq V$ implies $I_U\subseteq I_V$ and $z_U\le z_V$.
Refinement of finite Boolean partitions respects these assignments.
Thus they define a Boolean homomorphism and a $*$-homomorphism on
Boolean step functions. A nonempty atom contains some $x\in X$;
the normal extension of the irreducible representation at $x$
takes its projection to the identity. Thus the homomorphism is
faithful and isometric, and extends to $C(K)$.

The von Neumann summand $z_U(1-z_V)A^{**}$ is the bidual of
$I_U/(I_U\cap I_V)$. The multiplier action of $a\in A$ on this
subquotient consequently has norm

$$
\|a z_U(1-z_V)\|
           =\sup_{x\in U\setminus V}\|a_x\|.
$$

Indeed the irreducible representations of the subquotient are
exactly those primitive coordinates, and they determine the norm
of its multiplier action. Taking maxima over a finite Boolean
partition proves {eq}`eq-spr-part10-eq-6` for step functions. Uniform approximation
proves it for arbitrary $g_i\in C(K)$.
:::

Put $Y=s_1^N(G)$. The $\Pi^0_3$ Stone-cover inclusion gives a
continuous map $Y\to H$. Define the closed pullback and its
closed normal quotient

$$
T_Y=\{(\alpha,v)\in Y\times V:\alpha=\operatorname{Ad} v\},\qquad
 Q_Y=T_Y/\{(\operatorname{Ad} u,u):u\in U_A\}.
$$ (eq-spr-part10-eq-11)

The maps to $H$ in the pullback are continuous, so $T_Y$ is
Polish. The displayed copy of $U_A$ is closed because $U_A$
is strict closed in $V$, and it is normal because $U_A$ is
normal in $V$. Thus $Q_Y$ is Polish. Its continuous injection
into $Q$ makes it abelian. The copy of $M$ in $Q_Y$ is
represented by $(1,s)$, $s\in S$. It is dense: the projection
$T_Y\to Y$ is open as a pullback of the open quotient
$V\to H$, and $N$ is dense in $Y$; points over $N$ map
precisely into $M$ after quotienting by $U_A$.

:::{prf:theorem} Real first-stage factorization
:label: thm-spr-br-realfirstfactor

Exponentiation on the intrinsic source extends to a continuous
homomorphism

$$
P\longrightarrow Q_Y.
$$ (eq-spr-part10-eq-12)

Together with the continuous map $Q_Y\to Q\to C$, this
gives the initial real-to-circle comparison for the first
canonical automorphism stage.
:::

:::{prf:proof}
We prove continuity on $B$ for the weaker incidence topology;
completion then gives {eq}`eq-spr-part10-eq-12`. Let a neighbourhood of the identity
in $Q_Y$ be given. By the quotient topology it suffices to find
a representative $(\alpha,v)$ with $\alpha$ in a prescribed
neighbourhood $W_Y$ of $1$ in $Y$ and $v$ in a prescribed
strict neighbourhood $W_V$ of $1$ in $V$.

The first canonical-stage topology has neighbourhood basis given
by $\overline U^{\,G}\cap Y$, where $U$ ranges over
intrinsic neighbourhoods in $N$. Choose $U$ so that
$\overline U^{\,G}\cap Y\subseteq W_Y$. Choose $\eta>0$
so small that

$$
\operatorname{Ad}\{u\in U_A:q_h(u-1)<\eta\}\subseteq U,
 \qquad \{v\in V:q_h(v-1)<\eta\}\subseteq W_V.
$$ (eq-spr-part10-eq-13)

Next choose $\epsilon,\delta>0$ with
$\delta+6\epsilon<\eta$ and $3\epsilon<1$, and choose
$m$ with $2^{-m}<\epsilon$.

Suppose $f\in C(K_*,\mathbb R)$ satisfies
$\|\delta_{R_m}f\|_\infty<\delta$. Set
$B_\epsilon=A((h-\epsilon)_+)$, the ideal generated by
$(h-\epsilon)_+$. Its primitive space is
$\{x:\|h_x\|>\epsilon\}$. The function $f$ is bounded
on its Stone image, whose closure lies in the compact set
$\{w\geq\epsilon\}$. The unweighted scalar distance
lemma in [](#sec-spr-stone) supplies
$a\in M(B_\epsilon)_{\rm sa}$ with

$$
                  \sup_{x\in\operatorname{Prim}(B_\epsilon)}
                       \|a_x-f(j(x))1\|<\delta.
$$

Choose continuous cutoff functions $0\leq\varphi,\psi\leq1$
on $[0,1]$ such that $\varphi=0$ on $[0,\epsilon]$,
$\varphi=1$ on $[2\epsilon,1]$, $\psi=0$ on
$[0,2\epsilon]$, and $\psi=1$ on $[3\epsilon,1]$.
Then $\varphi\psi=\psi$. Put
$a'=\varphi(h)a\varphi(h)\in A_{\rm sa}$. {prf:ref}`lem-spr-st-cutoffexp` gives

$$
\|(a'-f1)\psi(h)\|\leq\delta,
 \qquad q_h(e^{ia'}-e^{if})\leq\delta+6\epsilon.
$$ (eq-spr-part10-eq-14)

These are fibre-field norms in the first expression; the next
step realises that estimate in $A^{**}$.

Choose a compact clopen subset $D\subseteq K_*$ containing
$\{w\geq\epsilon\}$, and define $g\in C(K,\mathbb R)$
to equal $f$ on $D$ and zero off $D$. Such a $D$ exists by
zero-dimensionality and compactness. The selfadjoint element

$$
                          b=a'-\iota(g)\in A^{**}
$$

is bounded, satisfies $\operatorname{ad}(ib)|_A
=\operatorname{ad}(ia')|_A$, and by {prf:ref}`lem-spr-gd-central-stone` and {eq}`eq-spr-part10-eq-14` satisfies
$\|b\psi(h)\|\leq\delta$. Its norm may depend on $f$;
no uniform norm bound in $f$ is required.

Apply the weighted Goldstine lemma proved in
{prf:ref}`lem-spr-gd-goldstine`.
It gives selfadjoint $c_j\in A$ with a fixed norm bound
depending on $b$, with

$$
\|c_j\psi(h)\|\leq\delta,\qquad
 \operatorname{ad}(ic_j)\longrightarrow
                  \operatorname{ad}(ia')
                  \quad\hbox{pointwise in norm on }A.
$$

Uniform boundedness of these derivations allows exponentiation
term by term, so $\operatorname{Ad}(e^{-ic_j})\to\operatorname{Ad}(e^{-ia'})$ in
point-norm. The scalar divided-difference estimate and
$\|(1-\psi(h))h\|\leq3\epsilon$ give

$$
             q_h(e^{-ic_j}-1)\leq\delta+6\epsilon<\eta
$$

for every $j$. Therefore
$\alpha=\operatorname{Ad}(e^{-ia'})\in\overline U^{\,G}\cap N
\subseteq W_Y$.

Finally set $v=e^{if}e^{-ia'}\in V$. Its action on $A$ is
$\alpha$, and {eq}`eq-spr-part10-eq-14` places $v$ in $W_V$. The class of
$(\alpha,v)$ in $Q_Y$ is exactly the scalar source class
of $e^{if}$: multiplication by the copy of $e^{ia'}\in U_A$
turns this representative into $(1,e^{if})$.
Thus one incidence neighbourhood maps into the originally
prescribed neighbourhood of $Q_Y$. All choices of
$\epsilon,\delta,m$ depended only on that neighbourhood, not
on $f$. This proves continuity for the incidence topology.
The source homomorphism kills $I$ and extends uniquely to $P$,
since $Q_Y$ is a complete Polish abelian group.
:::

:::{prf:corollary} Additive collapse after the first stage
:label: cor-spr-br-firstcollapse

For every countable ordinal $\alpha$,

$$
N\in\Sigma^0_3(s_\alpha^N(Y))
             \quad\Longrightarrow\quad s_{\alpha+1}^N(Y)=N.
$$ (eq-spr-part10-eq-15)

Consequently, for every positive countable ordinal $\beta$,

$$
N\in\Sigma^0_3(s_\beta^N(G))
             \quad\Longrightarrow\quad s_{\beta+1}^N(G)=N.
$$ (eq-spr-part10-eq-16)
:::

:::{prf:proof}
{prf:ref}`thm-spr-br-realfirstfactor` and the continuous map $Q_Y\to C$
satisfy exactly the initial-comparison hypotheses of
{prf:ref}`thm-spr-ci-transfer`.
Hence the source $M$ has additive collapse at every canonical
stage of $Q_Y$.

The closed-factor cover $T_Y$ gives an exact Borel-definable
group isomorphism $Q_Y/M\cong Y/N$. Indeed the projections
onto $Y$ and onto $Q_Y$ are open Polish quotient maps, have
Borel sections, and have the same full preimage of the
respective denominators. These induced quotient maps are
inverse group homomorphisms, with Borel lifts.
{prf:ref}`cor-spr-ds-cor-closed`, applied to the kernels of both projections
of $T_Y$, therefore preserves the canonical stages and their relative
additive tests at every stage. This proves {eq}`eq-spr-part10-eq-15`.

Canonical iteration gives
$s_\alpha^N(Y)=s_{1+\alpha}^N(G)$. Every positive countable
$\beta$ has the form $1+\alpha$: take $\alpha=\beta-1$
for positive finite $\beta$, and $\alpha=\beta$ for infinite
$\beta$. The same identity with $\alpha+1$ proves {eq}`eq-spr-part10-eq-16`.
:::

:::{prf:corollary} All successor lower fractional values are excluded
:label: cor-spr-br-alllower

For every nonzero separable preliminary C*-algebra, including nonunital
algebras, the multiplier-inner automorphism length is never

$$
                    \sigma+\tfrac12-\varepsilon
$$

for a countable successor ordinal $\sigma$.
:::

:::{prf:proof}
Write $\sigma=\beta+1$. The phantom-length test
requires $N\in\Sigma^0_3(s_\beta^N(G))$ together with
$s_{\beta+1}^N(G)\ne N$. If $\beta>0$, this contradicts
{prf:ref}`cor-spr-br-firstcollapse`. If $\beta=0$, the additive membership in $G$ is additive membership
in $\operatorname{Aut}(A)$ as well, since $G$ is closed. {prf:ref}`thm-spr-low-complexity` forces $A$ to have continuous trace; {prf:ref}`thm-spr-ct-thm-ct` gives
first-stage collapse and the same contradiction. Thus every successor lower fractional value is excluded.
:::

(sec-spr-homogeneous)=
## Homogeneous dynamical carriers

The exclusions for continuous-trace algebras leave exactly the ordinals
and half-stage values. We show that all of them occur with constant fibre
dimension two. The construction has two independent parts. First, an
integer tower with prescribed binary reductions gives a homogeneous
algebra whose innerness obstruction is exactly the inverse-limit image.
Second, finite portions of a row forest produce the required integer
towers. The forests themselves are those that define the groups of
{prf:ref}`thm-cc-complexitynap`; their finite-dimensional C*-realisation
is the point of the construction.

(sec-spr-a-general-telescope-realisation)=
### A general telescope realisation

Write $D=\mathbb Z[1/2]$. The circle subgroup used below is

$$
\gamma:\mathbb T\longrightarrow\operatorname{PU}(2),\qquad
 \gamma(z)=[\operatorname{diag}(z,1)].
$$

It is a homomorphism and induces the quotient $\mathbb Z\to\mathbb Z/2$ on
fundamental groups. The loop $z\mapsto\gamma(z^2)$ has a based
nullhomotopy: it lifts to the loop
$\operatorname{diag}(z,z^{-1})$ in $\operatorname{SU}(2)\cong S^3$.
Fix one such based nullhomotopy once and for all.

:::{prf:lemma}
:label: lem-spr-hg-dual

Let $A$ be a countable torsion-free abelian group and
$K=\operatorname{Hom}(A,\mathbb T)$ with pointwise convergence. Then $K$ is a compact
metrizable connected abelian group and

$$
\check H^1(K;\mathbb Z)=A,\qquad
 \check H^1(K;\mathbb F_2)=A/2A.
$$

These identifications are natural, and $a\in A$ is represented by the
character $\chi_a:K\to\mathbb T$, $\chi_a(x)=x(a)$.
:::

:::{prf:proof}
Write $A=\bigcup_j A_j$, where the $A_j$ are finitely generated subgroups.
They are free abelian. Every character of $A_j$ extends to $A_{j+1}$,
since $\mathbb T$ is divisible (equivalently, solve the finite diagonal integer
system given by Smith normal form). Thus
$K=\varprojlim_j\operatorname{Hom}(A_j,\mathbb T)$ is an inverse limit of finite-dimensional
tori with surjective bonding maps. In particular it is connected,
compact, and metrizable. First cohomology of a finite torus is its character
lattice, integrally, and its reduction modulo two, with binary coefficients.
Continuity of Čech cohomology for inverse limits of compact Hausdorff
spaces
now gives the two formulas. The character representatives and
naturality are already true on each finite torus and pass to the limit.
:::

:::{prf:theorem}
:label: thm-spr-hg-transport

Let

$$
A_0\xleftarrow{r_0}A_1\xleftarrow{r_1}A_2\xleftarrow{}\cdots
$$

be a tower of countable torsion-free abelian groups. Suppose that
$F_n$ are increasing finite sets with countable union $I$, and that
there are compatible identifications

$$
A_n/2A_n\cong\mathbb F_2^{F_n},
$$

under which the bonding maps are coordinate restrictions. Define

$$
B=\mathbb F_2^I,\qquad
 H=\operatorname{im}\bigl(\varprojlim A_n\longrightarrow B\bigr).
$$

The group $H$ is Polishable and its intrinsic Polish group topology is
non-Archimedean.
There is a locally compact second countable noncompact Hausdorff space $X$
and a continuous surjective homomorphism

$$
\Phi:C(X,\operatorname{PU}(2))\longrightarrow B
$$

with a continuous section as a map of spaces, such that

$$
\Phi^{-1}(H)=\operatorname{Inn}(C_0(X,M_2)).
$$

Here $C(X,\operatorname{PU}(2))$ is identified topologically with the spectrum-fixing
automorphism group. Both Fell and dimension-weight ranks of the algebra
are respectively $1$ and $2$.
:::

:::{prf:proof}
The inverse limit $L=\varprojlim A_n$ is a closed subgroup of a
countable product of countable discrete groups, hence is non-Archimedean
Polish. The reduction map $L\to B$ is a continuous homomorphism with
closed kernel $J$. Its induced map $L/J\to B$ is continuous and injective.
The Lusin–Souslin theorem makes its image Borel and identifies its Borel
structure with that induced from $B$. Thus $H$ is Polishable, with
intrinsic topology $L/J$. A quotient of a non-Archimedean abelian Polish
group by a closed subgroup remains non-Archimedean: the images of open
subgroups form an open-subgroup neighbourhood basis.

Set $K_n=\operatorname{Hom}(A_n,\mathbb T)$ and let $f_n:K_n\to K_{n+1}$ be the dual
of $r_n$. These are based continuous maps between compact metrizable
connected groups. Let $X$ be their mapping telescope, with the cylinder
$K_n\times[n,n+1]$ attached to $K_{n+1}$ by $f_n$ at its upper end.
Mapping cylinders of maps between compact metrizable Hausdorff spaces
are compact metrizable Hausdorff. Gluing them along their compact closed
ends in a locally finite sequence gives the asserted properties of $X$.
The height map to $[0,\infty)$ is continuous and proper. Its unbounded
image proves noncompactness.

Let $\eta\in\check H^1(\operatorname{PU}(2);\mathbb F_2)$ be the class of the transition
signs of the double cover $\operatorname{SU}(2)\to\operatorname{PU}(2)$. For a map from a compact
space, vanishing of its pullback means that these signs are a
Čech coboundary: after refining the open cover, changing the local
lifts by signs makes them agree and gives a global $\operatorname{SU}(2)$ lift.
For $g:X\to\operatorname{PU}(2)$ its restrictions give compatible classes
$g|_{K_n}^*\eta\in A_n/2A_n$. Define $\Phi(g)$ by these classes.
The central double cover is multiplicative, so the class of a pointwise
product is the sum of the classes. Hence $\Phi$ is a homomorphism.
On a compact domain, sufficiently uniformly close maps to $\operatorname{PU}(2)$ are
homotopic by its logarithm chart. Every coordinate of $\Phi$ is therefore
continuous.

Choose, for every $n$, representatives $a_{n,i}\in A_n$ of the standard
basis of $\mathbb F_2^{F_n}$. For $b\in B$, put

$$
s_n(b)=\sum_{i\in F_n} b_i a_{n,i},\qquad
 g_n(b)=\gamma\circ\chi_{s_n(b)},
$$

where the bits $b_i$ are taken as the integers $0,1$. Compatibility of
the binary quotients gives

$$
r_n(s_{n+1}(b))-s_n(b)=2c_n(b),\qquad c_n(b)\in A_n.
$$

The group $A_n$ is torsion-free, so $c_n(b)$ is unique. It depends on
only finitely many coordinates of $b$. The chosen nullhomotopy of
$\gamma(z^2)$, composed with $\chi_{c_n(b)}$, gives a homotopy from
the identity to $\gamma\circ\chi_{2c_n(b)}$. Multiplying this by
$g_n(b)$ gives a homotopy from $g_n(b)$ to
$g_{n+1}(b)\circ f_n$. The maps and homotopies therefore glue into
$s(b):X\to\operatorname{PU}(2)$. On each finite subtelescope the result depends on
finitely many bits. Thus $s:B\to C(X,\operatorname{PU}(2))$ is continuous and
$\Phi\circ s=\mathrm{id}_B$. Also $s(0)=1$.

The multiplier algebra of $C_0(X,M_2)$ is $C_b(X,M_2)$, so its unitary
group consists of all continuous maps $X\to U(2)$. If $g$ is implemented
by such a map $u$, then the classes of $\det(u)|_{K_n}$ form an element
of $\varprojlim A_n$. The double-cover class of $\operatorname{Ad}(u)$ is its
reduction modulo two: this follows on $U(2)$ from the determinant and
the double cover, or from the model $\operatorname{diag}(z,1)$.
Consequently $\Phi(g)\in H$.

Conversely, suppose $\Phi(g)$ is represented by a compatible family
$(a_n)\in\varprojlim A_n$. The characters $v_n=\chi_{a_n}$ satisfy
$v_{n+1}\circ f_n=v_n$ exactly. Taking $v_n$ constant in the cylinder
coordinate constructs a continuous $v:X\to\mathbb T$. Set
$h=\operatorname{Ad}\operatorname{diag}(v,1)$. Then $k=gh^{-1}$ has zero covering
class on every $K_n$. It therefore lifts to $\operatorname{SU}(2)$ on every $K_n$.
Start with a chosen lift on $K_0$ and lift the cylinder homotopy.
At the upper end the resulting lift differs from any lift on
$K_{n+1}$ pulled back by $f_n$ by a continuous sign on $K_n$.
Connectedness makes the sign constant; change the next lift by that
sign. Proceeding inductively gives a global continuous $\operatorname{SU}(2)$ lift.
Multiplying by $\operatorname{diag}(v,1)$ gives a multiplier implementer
of $g$.

Finally, the conjugation identification
$C(X,\operatorname{PU}(2))\cong\operatorname{Aut}_X(C_0(X,M_2))$ is topological. Point-norm
convergence detects compact-open convergence by testing cutoff matrix
units; the reverse implication uses vanishing at infinity of all
sections. The subgroup $\operatorname{Aut}_X$ is closed in $\operatorname{Aut}$, since preservation
of each primitive ideal is closed. The stated ranks follow from
homogeneity.
:::

(sec-spr-exact-transport-of-the-canonical-filtration)=
### Exact transport of the canonical filtration

:::{prf:lemma}
:label: lem-spr-hg-exact

Suppose $\pi:G\to B$ is a continuous surjective homomorphism of Polish
groups with a continuous section $s:B\to G$, $s(1)=1$. Let $H$ be a
Polishable subgroup of $B$ and $N=\pi^{-1}(H)$. Then the canonical
Solecki subgroups satisfy

$$
s_\alpha^N(G)=\pi^{-1}(s_\alpha^H(B))
$$

for every countable $\alpha$, with their canonical Polish topologies.
At every stage the relative Borel complexity of the two denominators
is the same. In particular their phantom lengths agree.
:::

:::{prf:proof}
Put $K=\ker\pi$. The map
$(b,k)\mapsto s(b)k$ is a homeomorphism from $B\times K$ onto $G$.
Its multiplication is expressed using the continuous conjugation action
of $s(b)$ on $K$ and the continuous cocycle
$s(bb')^{-1}s(b)s(b')\in K$. For any Polishable subgroup $S\leq B$,
the same formulas give a Polish group topology on $S\times K$.
Its inclusion into $G$ is continuous. Its Borel sets are those induced
on $\pi^{-1}(S)$ from $G$: both the displayed parametrisation and its
inverse are Borel, and the intrinsic Borel structure of $S$ is the
induced one. Uniqueness of the Polishable topology therefore identifies
this product topology with the canonical Polish topology on
$\pi^{-1}(S)$. In particular the section restricts continuously to all
such groups.

At stage zero the assertion is just closure of a product. At a first
Solecki step use its characterization as the smallest $\Pi^0_3$
subgroup containing the denominator, in the current Polish group.
The preimage of the corresponding subgroup of $B$ supplies one
inclusion. Conversely, every subgroup $T$ containing $N$ contains
$K$ and is saturated; its image under $\pi$ is $s^{-1}(T)$.
Thus if $T$ is $\Pi^0_3$, so is its image, giving the reverse inclusion.
The preceding product-topology observation permits repetition inside
each successor stage. At a limit, take intersections with their
projective Polish topologies; the fixed factor $K$ remains a product
factor. This proves the filtration assertion by induction.

Inside each stage, continuous preimage under $\pi$ gives every Borel
upper bound in one direction, and continuous preimage under the
restricted section gives it in the other. This includes $F_\sigma$
and the difference class $D(\Pi^0_2)$ separately, so no endpoint
ambiguity remains.
:::

(sec-spr-towers-realising-iterated-convergence)=
### Towers realising iterated convergence

:::{prf:definition}
:label: def-spr-row-forest

A *row forest* is a countable set of nodes partitioned into leaves
and nonleaves, where each nonleaf $v$ has a sequence of distinct
children $v[0],v[1],\ldots$, every node has at most one parent, and
there is a countable ordinal rank strictly decreasing from parent to
child. In particular there is no infinite descending branch. We allow
a finite or countable disjoint union of such trees, and allow selected
*nonleaf* roots to have prescribed value zero. (A forced-zero
isolated leaf would instead be deleted from the ambient leaf index set.)

For a row forest $T$, let $I$ be its leaf set. Define $H_T\leq\mathbb F_2^I$ to consist of the
assignments extending to values on all nodes such that each child row
is eventually constant with value its parent, and the designated roots
are zero. Node values, if they exist, are unique, by induction on rank.
:::

:::{prf:theorem}
:label: thm-spr-hg-forest

For every row forest $T$ with countably infinitely many leaves,
there is a tower satisfying {prf:ref}`thm-spr-hg-transport` whose integral
inverse-limit image is exactly $H_T$.
:::

:::{prf:proof}
Enumerate the leaves, rows, and designated roots. Let $E_n$ consist
of the first $n$ whole rows, the first $n$ leaves, and the first $n$
designated roots. Each row is topologized as a convergent sequence
with its parent as limit. Glue shared nodes. Distinct rows intersect
in at most one node; finitely many rows thus form a finite gluing of
compact metrizable zero-dimensional spaces along closed points.
Consequently $E_n$ is compact, metrizable, and zero-dimensional.
The additional finitely many points are isolated unless already
present. The inclusions $E_n\subseteq E_{n+1}$ are closed topological
embeddings. Every leaf in $E_n$ is isolated.

Let $F_n$ be the first $n$ leaves, which are present in $E_n$, and set

$$
A_n=\{a\in C(E_n,D_{\mathrm{discrete}}):
       a|_{F_n}\in\mathbb Z^{F_n},\quad
       a(z)=0\text{ for each designated root }z\in E_n\}.
$$

A compact metrizable zero-dimensional space has countably many clopen
subsets: every clopen set is a finite union of members of a countable
clopen basis. A continuous map to the countable discrete group $D$
has finite image. Thus $A_n$ is countable. It is torsion-free as a
subgroup of a function group. Restriction gives the bonding maps.

Evaluation modulo two on $F_n$ is onto: any finite leaf assignment is
represented by the function supported on those finitely many isolated
leaves. Its kernel is exactly $2A_n$, since pointwise division by two
preserves continuity and root conditions, and remains integral at
$F_n$ precisely when those values are even. Hence
$A_n/2A_n=\mathbb F_2^{F_n}$, compatibly with restrictions.

An element of $\varprojlim A_n$ is a function on the union of all
nodes, continuous on every row, integral on every leaf, and zero at
the designated roots. Since $D$ has the discrete topology, row
continuity means eventual exact constancy. Induction on the ordinal
node rank shows that its value is integral at every node: all children
are integral by the inductive hypothesis, and the parent equals
eventually all their values. Reduction modulo two gives an element
of $H_T$.

Conversely, take a binary node assignment extending an element of
$H_T$. Represent every value by the integer $0$ or $1$. These values
remain eventually constant on every row with exactly the assigned
parent value. They are continuous on every $E_n$, are integral on
leaves, and obey the zero-root conditions. Their restrictions belong
to $A_n$ and are compatible. This proves equality of the image with
$H_T$.
:::

Fix, for every nonzero countable ordinal $\gamma$, a sequence
$(\gamma[n])_{n\in\mathbb N}$ of smaller ordinals: if $\gamma=\delta+1$,
put $\gamma[n]=\delta$ for every $n$, and if $\gamma$ is a limit,
choose it increasing and cofinal in $\gamma$. For $\alpha>0$ define
a rooted tree $T_\alpha\subseteq\mathbb N^{<\mathbb N}$ and its rank function
recursively. The empty sequence is its root and has rank $\alpha$.
A node $s$ of positive rank $\gamma$ has all children
$s^\frown n$, $n\in\mathbb N$, and their ranks are $\gamma[n]$.
A rank-zero node is a leaf and has no children. The tree is countable
and well-founded, since ranks strictly decrease along a branch.
Write $L_\alpha$ for its countably infinite set of leaves.

Put $H=\mathbb F_2^\mathbb N$. An element of the ambient product
$H^{L_\alpha}=\mathbb F_2^{L_\alpha\times\mathbb N}$ initially assigns a value
in $H$ to every leaf. At each positive-rank node $s$, whenever
the values at all its children have been defined and their sequence
converges in $H$, assign its limit to $s$. Equivalently, in every
coordinate $r\in\mathbb N$ the binary child row is eventually constant,
with its eventual value assigned to the parent. Transfinite induction
on node ranks makes these assignments unambiguous.

For $0<\gamma\leq\alpha$, let $F_\gamma$ consist of the leaf
assignments for which this rule succeeds at all nodes of positive
rank at most $\gamma$; put $F_0=H^{L_\alpha}$ and
$F_{<\gamma}=\bigcap_{\delta<\gamma}F_\delta$. In particular,
$F_\alpha$ imposes every row condition. The group $F_{<\alpha}$
imposes every proper-node row condition and imposes none at the
root. Finally, let $Z_\alpha\subseteq F_{<\alpha}$ impose the
additional condition that the zeroth coordinates of the root's
children are eventually zero; no convergence condition is imposed
on the other coordinates of this top row.

These are explicit row-forest presentations. For $F_\alpha$, take
one disjoint copy of $T_\alpha$ for each $r\in\mathbb N$, retaining all
rows. For $F_{<\alpha}$, remove the top root and its row in every
copy, so that its children become roots of the remaining forest.
This is the presentation used for $F_{<\lambda}$ when $\lambda$
is a nonzero limit. For $Z_\alpha$, retain all proper-node rows in
every coordinate, retain the top root and its row only in coordinate
zero, and prescribe the value of that root to be zero. In every
coordinate $r>0$ remove both the top root and its row, leaving the
disjoint union of its child subtrees. Thus no unused top root becomes
a new ambient leaf. The leaf set remains $L_\alpha\times\mathbb N$ in
all three cases.

The index tree in the construction of the groups of {prf:ref}`thm-cc-complexitynap` is exactly
$T_\alpha$: write a node's root-to-node sequence in reverse order, recording after each child
index the rank of that child. Its rank-$\gamma$ nodes are the indices denoted $I_\gamma^\alpha$
there, and prepending $(n,\gamma[n])$ is the child operation. Consequently the recursive
definitions above agree with the groups $F_\gamma$, $F_{<\gamma}$, and $Z_\alpha$ defined there.
We use the calculation of their Solecki stages stated in [](#sec-spr-solecki); the row forests
and the associated towers are fully specified here.

:::{prf:proposition} The homogeneous length spectrum
:label: prop-spr-hg-spectrum

Let $\alpha=1+\lambda+n$ and $\rho=\lambda+n$, where $\lambda$ is zero
or a countable limit and $n<\omega$. The resulting exact values are

$$
\begin{array}{c|c|c|c}
\text{denominator}&\text{Solecki rank}&
  \substack{\text{relative class in}\\\text{the preceding stage}}&q\\\hline
F_\alpha&\rho+1&\Pi^0_3\setminus\Sigma^0_3&\rho+1\\
Z_\alpha&\rho+1&\Sigma^0_2\setminus\Pi^0_1&\rho+\tfrac12\\
F_{<\lambda}\ (\lambda>0)&\lambda&\text{no predecessor stage}&\lambda
\end{array}
$$

In the first two rows the relative class is measured in stage
$\rho$, identified with $F_{<\alpha}$. The last row terminates
at the nonzero limit $\lambda$, which has no predecessor stage.
Consequently every countable ordinal and every half-stage value
$\rho+\tfrac12$ occurs at rank pair $(1,2)$.
:::

:::{prf:proof}
The forest identifications were just given. {prf:ref}`thm-cc-complexitynap` gives the indicated ranks, for the groups
$Z_{1+\lambda+n}$ and $F_{1+\lambda+n}$. Here $1+\rho=\alpha$, so the preceding stage is $F_{<\alpha}$.

For clarity, the terminal-class information is stronger than a global
complexity-class assertion. On $F_{<\alpha}$ the top-coordinate map is
continuous. The denominator $Z_\alpha$ is its inverse image of

$$
\sigma(\mathbb F_2^\mathbb N)=
 \{(x_k)_k:\text{the sequence }(x_k(0))_k
          \text{ is eventually zero}\},
$$

which is $F_\sigma$. The continuous insertion of arbitrary top sequences provided by the tree
construction gives the reverse reduction, so the class is exact and nonclosed. For $F_\alpha$
the terminal condition is convergence in $\mathbb F_2^\mathbb N$; its exact relative class is
$\Pi^0_3\setminus\Sigma^0_3$, using the same insertion and the standard $E_0^\mathbb N$ lower
reduction. At a successor preceding stage, terminal $F_\sigma$ membership alone would not
exclude the lower fractional symbol. Here the denominator is intrinsically non-Archimedean, as
proved in {prf:ref}`thm-spr-hg-transport`, and for such a denominator the successor additive
alternative is excluded, as in {prf:ref}`prop-spr-ds-prop-na`. Thus these are exactly the
half-stage and ordinal alternatives in the phantom-length dictionary. At a nonzero limit the
filtration terminates for the first time at that limit. The closed denominator, giving $q=0$, is
supplied for example by $C_0(\mathbb N,M_2)$.

{prf:ref}`thm-spr-hg-transport` and {prf:ref}`thm-spr-hg-forest`, and {prf:ref}`lem-spr-hg-exact`,
transport the actual Polish presentations and all their terminal
classes. In particular no inference from the global difference class
of $Z_\alpha$ to an upper fractional value is being made. The stage computation was given in [](#sec-spr-solecki).
:::

:::{prf:corollary}
:label: cor-spr-ct-nonsmooth

There is a separable degree-two homogeneous C*-algebra whose
automorphisms modulo multiplier-inner equivalence are classifiable by
countable structures but are not smoothly classifiable.
:::

:::{prf:proof}
Choose the homogeneous example with $q=\tfrac12$ from
{prf:ref}`prop-spr-hg-spectrum`. Its inner subgroup
is not closed, so its coset relation is not smooth. On the closure of
that subgroup, {prf:ref}`thm-spr-ct-thm-ct` gives a reduction to a
non-Archimedean translation relation. To pass to the full automorphism
group, take a Borel section for the quotient by the closed subgroup
$\overline{\operatorname{Inn}(A)}$. The coset relation then splits into equality of
the quotient coordinate and the inner-equivalence relation inside that
closed subgroup. This is still classifiable by countable structures.
:::

:::{prf:theorem}
:label: thm-la-spr-homogeneous

1. Every value in $\mathcal Q_0$ is the automorphism length of a separable
   $2$-homogeneous C*-algebra, which has Fell rank $1$ and Pedersen rank $2$.
2. There is a separable $2$-homogeneous C*-algebra whose automorphisms, up to
   multiplier-inner equivalence, are classifiable by countable structures but not
   smoothly classifiable.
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
non-Archimedean subgroups of {prf:ref}`thm-cc-complexitynap`, whose phantom lengths are every ordinal and
every half-stage value; the section transports all canonical stages. For (2), the
example of length $\tfrac12$ has a nonclosed, hence nonsmooth, inner subgroup, while
part (2) of {prf:ref}`thm-la-spr-continuous-trace` reduces its coset relation to a
non-Archimedean translation relation.

Part (2) shows that the automorphisms of a C*-algebra can be classifiable by countable
structures but not concretely classifiable up to unitary equivalence. The stable example of
{prf:ref}`thm-la-spr-continuous-trace`(4) has the same property; the homogeneous examples keep
every irreducible dimension equal to two.

(sec-spr-upper-scalar)=
## Upper-fractional scalar incidence systems

The following scalar constructions realise every residual upper fractional value
$\alpha+\tfrac12+\varepsilon$, including $\alpha=0$. We present the
successor suspension and the limit product construction with their canonical-stage
calculations. [](#sec-spr-upper-transport) carries these systems into
C*-algebras. We retain the successor and limit calculations in full,
since the exact terminal class, as well as the ordinal stage, is needed
for the joint theorem.

(sec-spr-canonical-gauges-and-two-elementary-tools)=
### Canonical gauges and two elementary tools

Let $N$ be a separable Banach space continuously and injectively included
in a separable Fréchet space $E$. Write $B_N$ for its intrinsic closed
unit ball, $C=\overline{B_N}^{E}$, $V=\bigcup_{t>0}tC$, and let $p$ be
the gauge of $C$. The canonical first Solecki stage satisfies

$$
s_1^N(E)=\overline N^{(V,p)}.
$$ (eq-spr-ur-first)

The topology on the right is its canonical topology. Here $p$ is a
complete norm with closed ball $tC$ of radius $t>0$. These facts and
{eq}`eq-spr-ur-first` are the single-seminorm case of
{prf:ref}`thm-spr-ds-thm-frechetgauge`, applied in $\overline N^{E}$;
closures of intrinsic balls are the same in this closed subspace
and in $E$. In particular, if a continuously included
Banach subspace $H\subseteq E$ contains $N$ densely, and $p|_H$ is
equivalent to the norm of $H$, then $s_1^N(E)=H$ topologically: $H$ is
$p$-complete and hence is exactly the $p$-closure of $N$.

Stages start with $s_0^N(P)=\overline N^P$, continue by
$s_{\alpha+1}^N(P)=s_1^N(s_\alpha^N(P))$, and at a limit are the
intersection with the projective topology. In the applications below
$N$ is dense in $P$. The terminal dictionary says that if

$$
N\ne H_\alpha=s_\alpha^N(P),\qquad
 N\in D(\Pi^0_2)(H_\alpha)\setminus\Sigma^0_2(H_\alpha),
$$ (eq-spr-ur-dictionary)

then $s_{\alpha+1}^N(P)=N$ and
$\ell_{\operatorname{Ph}}(P/N)=\alpha+\tfrac12+\varepsilon$.
This includes $\alpha=0$. At a nonzero limit $\lambda$, a proper
terminal $F_\sigma$ denominator instead has length
$\lambda+\tfrac12$. These are relative terminal tests; no ambient
successor additive test is needed for the upper fractional value.

We use the closed-ball test of {prf:ref}`lem-afs-fsigmatest`: $N$ is $F_\sigma$ in $E$ if and
only if $\overline{B_N}^{E}\subseteq N$. Thus a bounded intrinsic sequence in $N$ converging in
$E$ to a point outside $N$ disproves $F_\sigma$ membership.

The following is the real-valued case of {prf:ref}`thm-renault-bounded-cocycles`. For a
countable discrete group, the transformation groupoid has open range and source maps, and
$\mathbb R$ has no nontrivial compact subgroup, as required there. The case of a cyclic group is
the Gottschalk-Hedlund theorem ({prf:ref}`thm-gottschalk-hedlund`). We include the short scalar
proof.

:::{prf:lemma} Bounded cocycles on a minimal action
:label: lem-spr-ur-cocycle

Let a countable group $\Gamma$ act minimally on a compact metrizable
space $K$. If a real cocycle $b(g,x)$ is continuous in $x$ for every
$g$ and is bounded on $\Gamma\times K$, then there is $f\in C(K,\mathbb R)$
with $b(g,x)=f(gx)-f(x)$.
:::

:::{prf:proof}
The skew action $g(x,t)=(gx,t+b(g,x))$ has a bounded orbit, whose
closure is compact and invariant. Choose a nonempty minimal compact
invariant subset $Z$. Its projection onto $K$ is onto. If one fibre
contains heights with nonzero difference $e$, then $Z$ meets $Z+e$.
These two minimal compact invariant sets must coincide, contradicting
compactness under repeated translation by $e$. Thus every fibre is a
singleton. The projection $Z\to K$ is a homeomorphism, and its graph
function is the required $f$.
:::

For a compact incidence system $(K,E,s,t)$, meaning compact metrizable
vertex and edge spaces with continuous endpoint maps, put

$$
\partial f=f\circ s-f\circ t,\quad
 N=\partial C(K,\mathbb R),\quad P=\overline N^{C(E,\mathbb R)},\quad
 \|\partial f\|_N=\operatorname{dist}(f,\ker\partial).
$$

This makes $N$ a separable Banach space continuously included in $P$.

(sec-spr-an-explicit-upper-base-from-an-odometer)=
### An explicit upper base from an odometer

Choose distinct odd primes $q_n\to\infty$, all at least $7$, and set

$$
\widetilde K=\left(\prod_{n\geq1}\mathbb Z/q_n\mathbb Z\right)\times\mathbb Z/2\mathbb Z,
 \quad a=((1)_n,1),\quad \theta(w)=w+a.
$$

Every finite-coordinate quotient is cyclic under $a$, by the Chinese
remainder theorem, so $\theta$ is minimal. Set

$$
\xi^+=((0)_n,0),\qquad
 \xi^-=(((q_n-1)/2)_n,0),\qquad DF=F-F\circ\theta.
$$

Let $M=DC(\widetilde K,\mathbb R)$, with its quotient Banach norm, and let
$P=\overline M$ in $C(\widetilde K,\mathbb R)$. Minimality gives
$\ker D=\mathbb R1$, so

$$
\|DF\|_M=\tfrac12\operatorname{osc} F.
$$

Define the continuous intrinsic functional
$L(DF)=F(\xi^+)-F(\xi^-)$, and put $N=\ker L$ with the inherited
norm. Equivalently $N=D(X_0)$, where
$X_0=\{F:F(\xi^+)=F(\xi^-)\}$.

:::{prf:proposition}
:label: prop-spr-ur-base

The space $N$ is dense in $P$ and is
$D(\Pi^0_2)\setminus F_\sigma$ in $P$. It is the intrinsic gradient
range of a compact zero-dimensional incidence system. Consequently
$\ell_{\operatorname{Ph}}(P/N)=\tfrac12+\varepsilon$.
:::

:::{prf:proof}
For $g\in P$ define the lower semicontinuous extended seminorm

$$
Q(g)=\sup_{w\in\widetilde K,\ m\geq1}
       \left|\sum_{j=0}^{m-1}g(\theta^jw)\right|.
$$

Telescoping gives $Q(DF)\leq\operatorname{osc} F$. Conversely, if $Q(g)<\infty$,
the positive and negative orbit sums define a uniformly bounded
continuous cocycle for the $\mathbb Z$ action. {prf:ref}`lem-spr-ur-cocycle`, with the
sign convention adjusted, gives $g=DF$. Minimality then gives
$Q(DF)=\operatorname{osc} F$, since positive iterates are dense. Thus

$$
M=\{g\in P:Q(g)<\infty\}.
$$ (eq-spr-ur-boundedbase)

Let $P_j$ be Haar conditional expectation onto the first $j$ prime
coordinates and the final $\mathbb Z/2\mathbb Z$ coordinate. It commutes with $D$.
Every $g\in P$ has integral zero. On mean-zero functions on this
finite cyclic quotient, $D$ has a linear inverse $A_j$, chosen with
mean-zero output. Therefore

$$
b_j(g)=(A_jP_jg)(\xi^+)-(A_jP_jg)(\xi^-)
$$

is a continuous linear functional on $P$. For $g=DF$, $A_jP_jg$
differs from $P_jF$ by a constant. Since $P_jF\to F$ uniformly,
$b_j(g)\to L(g)$. It follows that

$$
N=\{Q<\infty\}\cap
 \bigcap_{r,j\geq1}\ \bigcup_{k\geq j}\{|b_k|<1/r\}.
$$

The first set is $F_\sigma$ and the second is $G_\delta$. Their
intersection is a difference of two $G_\delta$ sets: if $A$ is
$F_\sigma$ and $G$ is $G_\delta$, then $A\cap G=G\setminus(G\setminus A)$.

To prove density and non-$F_\sigma$ directly, set

$$
\phi_n(z,i)=\cos(2\pi z_n/q_n),\quad
 \rho_n=1+\cos(\pi/q_n),\quad u_n=D(\phi_n/\rho_n).
$$

The exact maximum and minimum of this cosine on the odd cyclic group
give $\operatorname{osc}\phi_n=\rho_n$, and hence

$$
\|u_n\|_M=\tfrac12,\qquad L(u_n)=1,\qquad
 \|u_n\|_\infty\leq |1-e^{2\pi i/q_n}|/\rho_n\longrightarrow0.
$$

For every $m\in M$, $m-L(m)u_n\in N$ converges uniformly to $m$.
Thus $\overline N=P$. Taking $m=u_1$, the sequence $m-u_n\in N$ is
bounded in the intrinsic norm and converges to $m\notin N$.
{prf:ref}`lem-afs-fsigmatest` proves that $N$ is not $F_\sigma$.

Finally let $q:\widetilde K\to K$ identify precisely $\xi^+$ and
$\xi^-$; let $E=\widetilde K$, $s=q$, and $t=q\theta$.
The equivalence relation is closed, so $K$ is compact metrizable.
It is zero-dimensional: at the identified pair use the union of two
clopen neighbourhoods, and elsewhere a clopen neighbourhood disjoint
from that pair. Pullback identifies $C(K,\mathbb R)$ isometrically with
$X_0$. The incidence gradient is $D|_{X_0}$, and its kernel consists
of constants. Its quotient norm is therefore the inherited norm of
$N$. Formula {eq}`eq-spr-ur-dictionary` at index zero proves the length.
:::

(sec-spr-ordinal-suspensions-every-gap-and-every-stage)=
### Ordinal suspensions: every gap and every stage

Fix separable Banach spaces $B\subseteq X\subseteq Y$, where $X$ is
closed in $Y$, $B$ is proper and dense in $X$, and the inclusion of
the Banach space $B$ is continuous. Fix a nonzero countable ordinal
$\beta$, and put

$$
L=[0,\omega^\beta],\quad \Omega=\omega^\beta,
 \quad Z=c_0(\Omega,Y),\quad
 \Delta F=(F(\xi+1)-F(\xi))_{\xi<\Omega}.
$$

Here $c_0$ means that for each positive threshold only finitely many
coordinates exceed it. Define

$$
N_\beta(B)=\{\Delta F:F\in C(L,Y),\ F(0)=0,\ F(\Omega)\in B\},
 \qquad \|\Delta F\|_N=\max\{\|F\|_\infty,\|F(\Omega)\|_B\}.
$$ (eq-spr-ur-suspension)

Every $\Delta F$ is $c_0$: infinitely many increments bounded away
from zero would have increasing indices converging to an ordinal
$\zeta$, with both endpoints converging to $\zeta$, contradicting
continuity. A continuous normalised primitive is unique, by transfinite
induction. The graph of the endpoint condition in $C(L,Y)\oplus B$
is closed, so {eq}`eq-spr-ur-suspension` defines a separable Banach space;
$\|n\|_\infty\leq2\|n\|_N$.

For $0<\delta\leq\beta$, set

$$
D_\delta=\{\omega^\delta\nu:\omega^\delta\nu\leq\Omega\}.
$$

A *$\delta$-gap* is the closed interval $J=[a,b]$ between two
consecutive members of $D_\delta$. It has order type
$[0,\omega^\delta]$ and carries the increment indices $a\leq\xi<b$.
The gaps partition increment indices, not their closed endpoint sets.
For $\delta=0$ use the atomic gaps $[\xi,\xi+1]$.

Put $H_0=Z$. For $0<\delta<\beta$ let $H_\delta$ consist of those
$d\in Z$ for which each gap $J=[a,b]$ has a continuous normalised
primitive $P_Jd$, with $P_Jd(a)=0$, and the family
$(\|P_Jd\|_\infty)_J$ is $c_0$. Set

$$
\|d\|_\delta=\max\{\|d\|_\infty,\sup_J\|P_Jd\|_\infty\}.
$$

At the top put

$$
H_\beta=\{\Delta F:F\in C(L,Y),\ F(0)=0,\ F(\Omega)\in X\},
 \qquad\|\Delta F\|_\beta=\|F\|_\infty.
$$

For $0<\delta\leq\beta$ define the predecessor space

$$
E_\delta=\begin{cases}
 H_{\delta-1},&\delta\text{ is a successor},\\
 \displaystyle\bigcap_{0<\eta<\delta}H_\eta,
       &\delta\text{ is a nonzero limit},
 \end{cases}
$$

with the projective topology in the limit case.

:::{prf:lemma}
:label: lem-spr-ur-gapbanach

Every $H_\delta$ is a separable Banach space. For $\eta<\delta$,

$$
N_\beta(B)\subseteq H_\delta\subseteq H_\eta,\qquad
 \|n\|_\delta\leq2\|n\|_N,\qquad
 \|d\|_\eta\leq2\|d\|_\delta.
$$

Each $E_\delta$ is a separable Fréchet space.
:::

:::{prf:proof}
Below the top, $H_\delta$ is the closed graph subspace of
$Z\oplus_\infty c_0\text{-}\bigoplus_J C(J,Y)$ defined by the
normalisation and increment equations. At the top use the closed
endpoint condition in $C(L,Y)$. All spaces are separable since $L$
and its gap set are countable. If an $\eta$-gap
$J'=[a',b']$ lies in a $\delta$-gap $J$, then

$$
P_{J'}d(\xi)=P_Jd(\xi)-P_Jd(a').
$$ (eq-spr-ur-primitive-refine)

This proves the norm estimates once the smaller-gap $c_0$ property is
checked. Outside finitely many larger gaps the norm bound makes their
oscillations small. Inside any one larger gap, infinitely many smaller
gaps with oscillation exceeding a fixed threshold would have increasing
left and right endpoints tending to the same ordinal, contradicting
continuity of $P_Jd$. The identical argument applied to a global
primitive proves the assertion for $N_\beta(B)$. Finally the projective
intersection is a closed diagonal in a countable product of Banach
spaces, since all inclusions into $Z$ are continuous.
:::

:::{prf:lemma} Density at each gap rank
:label: lem-spr-ur-gapdense

$N_\beta(B)$ is dense in $H_\delta$ for every $0\leq\delta\leq\beta$.
:::

:::{prf:proof}
For $\delta<\beta$, retain the finitely many gap primitives whose
norm exceeds $\eta$ and set all other increments to zero. The error
in $\|\cdot\|_\delta$ is at most $2\eta$. Concatenate the retained
primitives in ordinal order, keeping the potential constant between
them. This gives a continuous global primitive with some endpoint
$u\in Y$. There are infinitely many unused $\delta$-gaps. In $m$ of
them place the single increment $-u/m$ on one atomic edge. This is a
correction of $\delta$-norm $\|u\|/m$; the resulting global primitive
has endpoint zero, so its gradient belongs to $N_\beta(B)$. At
$\delta=0$ this is just truncation and correction on atomic gaps.
At the top, if $F(\Omega)=x\in X$, choose $b\in B$ close to $x$ and
add the function which is zero at $0$ and $b-x$ on $(0,\Omega]$.
It is continuous because $\{0\}$ is clopen. This changes the top norm
by $\|b-x\|$ and gives endpoint in $B$.
:::

:::{prf:lemma} Continuity before the right endpoint
:label: lem-spr-ur-partial

If $J=[a,b]$ is a $\delta$-gap and $a\leq\xi<b$, then there are
$\eta<\delta$ and $c<\infty$ such that
$\|P_Jd(\xi)\|\leq c\|d\|_\eta$ for $d\in H_\delta$.
:::

:::{prf:proof}
For $\delta=\eta+1$, the $\eta$-gaps in $J$ have endpoints
$a+\omega^\eta k$, $k<\omega$. If $\xi$ is in their $k$-th gap,
$P_Jd(\xi)$ is the sum of the $k$ preceding endpoint increments and
one current local value, so $c=k+1$ works. If $\delta$ is a limit,
write $\xi=a+\zeta$ with $\zeta<\omega^\delta$, choose $\eta<\delta$
with $\zeta<\omega^\eta$, and use the first $\eta$-gap, with $c=1$.
:::

:::{prf:proposition} The complete successor calculation
:label: prop-spr-ur-gapfirst

For every $0<\delta\leq\beta$,
$s_1^{N_\beta(B)}(E_\delta)=H_\delta$ with its displayed Banach topology.
:::

:::{prf:proof}
Let $C_\delta$ be the closure in $E_\delta$ of the intrinsic unit ball
of $N_\beta(B)$, and $p_\delta$ its gauge. We prove

$$
\tfrac12\|d\|_\delta\leq p_\delta(d)\leq\|d\|_\delta
       \quad(d\in H_\delta).
$$ (eq-spr-ur-gapgauge)

For the upper estimate normalise $\|d\|_\delta=1$. A basic
$E_\delta$-neighbourhood is controlled by one seminorm
$\|\cdot\|_\eta$, $\eta<\delta$, up to a factor two, by
{prf:ref}`lem-spr-ur-gapbanach`. Fix a desired error $\rho>0$. Below the top,
retain just the finitely many $\delta$-gaps whose primitive norms exceed
$\rho/4$; the discarded part has $\eta$-norm at most $\rho/2$.
At the top retain its single gap.

In a retained $J=[a,b]$, continuity at $b$ gives a skeleton point
$c\in D_\eta\cap[a,b)$ with
$\operatorname{osc}(P_Jd|_{[c,b]})<\rho/4$. There are infinitely many $\eta$-gaps
after $c$ and before $b$. Keep the original increments before $c$;
delete its remaining increments; and place $-P_Jd(c)/m$ on one atomic
edge of each of $m$ such $\eta$-gaps. The modified primitive agrees
with $P_Jd$ up to $c$, then follows the values
$(1-k/m)P_Jd(c)$ and finally is zero. It is continuous, vanishes at
both endpoints of $J$, and stays in the closed unit ball of $Y$.
Its $\eta$-error is at most $\rho/4+1/m$. Choose $m>4/\rho$.
Patch these finitely many modified primitives by zero off their gaps.
The resulting global primitive has norm at most one and endpoint zero;
its gradient $e$ lies in the intrinsic unit ball, with
$\|e-d\|_\eta<\rho$. Thus $d\in C_\delta$.

For the lower estimate, let $e_j=\Delta F_j\to d$ in $E_\delta$,
with $\|e_j\|_N\leq t$. At every point $\xi<b$ of a $\delta$-gap,
{prf:ref}`lem-spr-ur-partial` gives

$$
P_Jd(\xi)=\lim_j(F_j(\xi)-F_j(a)),\qquad
 \|P_Jd(\xi)\|\leq2t.
$$

Continuity extends the bound to $b$; coordinatewise convergence gives
$\|d\|_\infty\leq2t$. At the top, normalisation at zero improves
the primitive bound to $t$, but $2t$ suffices. Taking the infimum over
$t>p_\delta(d)$ proves {eq}`eq-spr-ur-gapgauge`. Density
({prf:ref}`lem-spr-ur-gapdense`), completeness, and {eq}`eq-spr-ur-first` now give the
claimed first stage and its topology.
:::

Define

$$
\operatorname{ind}(\delta)=\begin{cases}\delta,&0<\delta<\omega,\\
                              \delta+1,&\delta\geq\omega.
                 \end{cases}
 \qquad
 Q_\gamma=\bigcap_{\substack{0<\delta\leq\beta\\
                                  \operatorname{ind}(\delta)\leq\gamma}}H_\delta,
$$

where an empty intersection is $Z$ and intersections have the
projective topology.

:::{prf:theorem} Exact transfinite indexing
:label: thm-spr-ur-gapindices

For every $\gamma\leq\operatorname{ind}(\beta)$,
$s_\gamma^{N_\beta(B)}(Z)=Q_\gamma$ topologically. In particular
$s_{\operatorname{ind}(\beta)}^{N_\beta(B)}(Z)=H_\beta$.
:::

:::{prf:proof}
The zero stage is $Z$ by {prf:ref}`lem-spr-ur-gapdense`. No $\operatorname{ind}(\delta)$ is
a limit ordinal, so at a limit $\gamma$ the intersection of earlier
$Q_\xi$ is exactly $Q_\gamma$, with the same projective topology.
For a successor $\gamma+1\leq\operatorname{ind}(\beta)$ there is a unique
$\delta$ with $\operatorname{ind}(\delta)=\gamma+1$. If $\gamma+1$ is finite,
$\delta=\gamma+1$, and $Q_\gamma=E_\delta$. If it is infinite,
$\delta=\gamma$. When this $\delta$ is a successor, the last earlier
activated gap space is $H_{\delta-1}=E_\delta$; when it is a limit,
the activated gap spaces are exactly those $H_\eta$ with
$0<\eta<\delta$, again giving $E_\delta$. All these equalities are
topological: the norm of a last activated gap controls the preceding
ones by {prf:ref}`lem-spr-ur-gapbanach`, and the limit case uses exactly their
projective family. {prf:ref}`prop-spr-ur-gapfirst` proves the successor
step. At the final index, $H_\beta$ is contained continuously in all
earlier gap spaces, so the intersection is precisely $H_\beta$ with
its Banach topology.
:::

For completeness, each $H_\delta$ is a proper subspace of $E_\delta$
when $Y\ne0$. For $\delta=\eta+1$, in one $\delta$-gap put
$v/(n+1)$ on the first atomic edge of its $n$-th $\eta$-gap. These
local primitive norms form a $c_0$ family, but their accumulated
partial sums are unbounded. For limit $\delta$, choose strictly
increasing cofinal $\eta_n<\delta$ and divide a $\delta$-gap into
successive regions tending to its right endpoint, each containing
infinitely many $\eta_n$-gaps. In the $n$-th region choose $2k_n$
gaps, with $k_n\geq2^n\|v\|$, and put $v/k_n$ on one atomic edge
in each of the first $k_n$, then $-v/k_n$ in each of the next $k_n$.
For every fixed $\eta<\delta$, all sufficiently late regions have
local $\eta$-primitive norms at most $2^{-n}$, while the finitely
many earlier regions have finite support. Hence the field lies in
every $H_\eta$. Its primitive returns to zero and attains $v$ in
every region, so has no limit at the final endpoint. Explicit regions
may be taken between $a+\omega^{\eta_n}$ and
$a+\omega^{\eta_{n+1}}$, starting with $a$; refining the cofinal
sequence ensures $\eta_n+1\leq\eta_{n+1}$.

:::{prf:proposition} Terminal upper class
:label: prop-spr-ur-gapupper

If $B\in D(\Pi^0_2)(X)\setminus F_\sigma(X)$, then

$$
\ell_{\operatorname{Ph}}\bigl(Z/N_\beta(B)\bigr)
       =\operatorname{ind}(\beta)+\tfrac12+\varepsilon.
$$
:::

:::{prf:proof}
The bounded endpoint map $q:H_\beta\to X$, $q(\Delta F)=F(\Omega)$,
has bounded section $x\mapsto\Delta F_x$, where $F_x$ is zero at
$0$ and $x$ on $(0,\Omega]$. Moreover $q^{-1}(B)=N_\beta(B)$.
This gives a topological pair decomposition

$$
(H_\beta,N_\beta(B))\cong(\ker q\times X,\ker q\times B),
$$

including the intrinsic topology: the norms

$$
\max(\|F\|_\infty,\|F(\Omega)\|_B)
 \quad\text{and}\quad
 \max(\|F-F_{F(\Omega)}\|_\infty,\|F(\Omega)\|_B)
$$

are equivalent
by continuity of $B\to Y$. Thus $N_\beta(B)$ is proper and
$D(\Pi^0_2)\setminus F_\sigma$ in $H_\beta$, with nonmembership
reflected by the section. {prf:ref}`thm-spr-ur-gapindices` and
{eq}`eq-spr-ur-dictionary` give the claim. Properness at this last stage
also precludes termination at any earlier stage.
:::

(sec-spr-the-suspension-is-a-compact-zero-dimensional-incidence-range)=
### The suspension is a compact zero-dimensional incidence range

Take the base incidence system of {prf:ref}`prop-spr-ur-base`, with
$Y=C(E,\mathbb R)$, $B=\partial C(K,\mathbb R)$, and $X=\overline B^Y$.
For the ordinal interval $L$ above, set

$$
K_\beta=(K\sqcup(E\times L))/\!\sim,
 \qquad(e,0)\sim s(e),\quad(e,\Omega)\sim t(e),
$$

and

$$
S_\beta=\{(\xi,\xi):\xi\leq\Omega\}
        \cup\{(\xi,\xi+1):\xi<\Omega\},
 \qquad E_\beta=E\times S_\beta.
$$

The endpoints of $(e,(\xi,\xi'))$ are $[e,\xi]$ and $[e,\xi']$.

The identification relation is the diagonal together with the kernel
of the continuous map on $K\sqcup(E\times\{0,\Omega\})$ that is the
identity on $K$ and $s,t$ at the two ends. It is closed, so $K_\beta$
is compact metrizable. For zero-dimensionality, internal points are
separated by images of saturated clopen sets
$U\times(\zeta,\xi]$ with $U\subseteq E$ clopen and
$\zeta<\xi<\Omega$. Distinct boundary points are separated by
the images, for clopen $V\subseteq K$, of

$$
V\sqcup(s^{-1}V\times\{0\})\sqcup(t^{-1}V\times(0,\Omega]).
$$

These are saturated clopen subsets. The relation $S_\beta$ is closed:
a convergent sequence of distinct successor pairs can only converge
to a diagonal pair. Each successor pair is isolated in $S_\beta$.
Thus $E_\beta$ is also compact metrizable and zero-dimensional.

Restriction to successor edges is an isometry from the continuous
edge fields vanishing on loop edges onto $c_0(\Omega,C(E,\mathbb R))$.
Indeed, continuity and compactness force the $c_0$ condition, and
a $c_0$ family extends continuously by zero on loops.

If $F\in C(K_\beta,\mathbb R)$ and $f=F|_K$, define

$$
P(e,\xi)=f(s(e))-F([e,\xi]).
$$

This is a continuous $Y$-valued function of $\xi$, starts at zero,
and has endpoint $\partial f\in B$. Its increments are exactly
the restricted incidence gradient of $F$. Conversely, any such $P$
with endpoint $\partial f$ gives the continuous potential
$F([e,\xi])=f(s(e))-P(e,\xi)$, compatible with both endpoint
identifications. Therefore the incidence range corresponds exactly
to $N_\beta(B)$.

The identification preserves intrinsic norms within a factor two.
From a potential $F$ one obtains
$\|P\|_\infty\leq2\|F\|_\infty$ and
$\|P(\Omega)\|_B\leq\|F\|_\infty$, and these remain true after
minimisation modulo the invariant kernel. Conversely choose $f$
representing $P(\Omega)$ with norm arbitrarily close to
$\|P(\Omega)\|_B$; then
$\|F\|_\infty\leq\|f\|_\infty+\|P\|_\infty$.
Its uniform range closure is $Z$ by {prf:ref}`lem-spr-ur-gapdense`.
Thus this is an isomorphism of Banach covered pairs, preserving
all canonical topologies and the terminal classes. For every nonzero
countable successor $\sigma$, take

$$
\beta=\begin{cases}\sigma,&\sigma<\omega,\\
                     \text{the predecessor of }\sigma,&\sigma\geq\omega.
        \end{cases}
$$

Then $\operatorname{ind}(\beta)=\sigma$, giving an actual compact
zero-dimensional incidence cover of length $\sigma+\tfrac12+\varepsilon$.

(sec-spr-compact-relation-gauges-and-their-stages)=
### Compact relation gauges and their stages

We give the analytic input for the limit construction explicitly.
Throughout this section $F\subseteq K^2$ is a compact reflexive
symmetric relation on a compact metrizable space. Put
$T_Ff(x,y)=f(x)-f(y)$ and write $\operatorname{Eq}(F)$ for the equivalence relation
generated by finite $F$-paths. Products of relations mean relational
composition; $F^m$ is compact, by projection of a compact path space.

:::{prf:lemma} Gauge on continuous gradients
:label: lem-spr-ur-pathgauge

Let $I$ be any closed subspace of $\ker T_F$, and give
$C(K,\mathbb R)/I$ its quotient Banach norm. In the completion for the
seminorm $\|T_Ff\|_\infty$, the gauge of the closure of its intrinsic
unit ball, evaluated on a continuous gradient, is

$$
p(T_Ff)=\tfrac12\sup_{(x,y)\in\operatorname{Eq}(F)}|f(x)-f(y)|.
$$ (eq-spr-ur-pathformula)

The same conclusion holds in the completion for an increasing sequence
of compact reflexive symmetric relations $F_j$, with
$I=\bigcap_j\ker T_{F_j}$: the first-stage gauge on $f+I$ is

$$
\tfrac12\|T_Qf\|_\infty,
 \qquad Q=\overline{\operatorname{Eq}(\bigcup_jF_j)}.
$$ (eq-spr-ur-increasinggauge)
:::

:::{prf:proof}
The closure of the gradient image of the unit ball of $C(K)/I$ equals
the closure of $T_F\{u:\|u\|_\infty\leq1\}$. Indeed, the image of
the latter ball lies in the former, and quotient representatives with
norm at most $1+\eta$, followed by rescaling and $\eta\downarrow0$,
give the reverse inclusion of closures. This argument applies to every
$I\subseteq\ker T_F$. {prf:ref}`lem-spr-co-pathgauge` therefore proves
{eq}`eq-spr-ur-pathformula` without requiring $I=\ker T_F$.

For increasing $F_j$, every finite collection of neighbourhood tests
is controlled by one $F_j$. The closure of an intrinsic ball in the
projective completion is consequently the intersection of its
coordinate closures, and its gauge is the supremum of the coordinate
gauges. On a continuous gradient these are
$\tfrac12\sup_{\operatorname{Eq}(F_j)}|f(x)-f(y)|$. Every finite path in
$\bigcup_jF_j$ lies in one $F_j$, and taking the compact closure
does not change the supremum of a continuous gradient. This gives
{eq}`eq-spr-ur-increasinggauge`.
:::

Let $N_F=T_FC(K,\mathbb R)$ with its intrinsic quotient norm,
$P_F=\overline{N_F}^{C(F)}$, and $H_\alpha=s_\alpha^{N_F}(P_F)$.
Define compact reflexive symmetric relations

$$
Q_0=\overline{\operatorname{Eq}(F)},\qquad
 Q_{\beta+1}=\overline{\operatorname{Eq}(Q_\beta)},\qquad
 Q_\lambda=\overline{\bigcup_{\beta<\lambda}Q_\beta}
 \quad(\lambda>0\text{ a limit}).
$$ (eq-spr-ur-relations)

Every continuous $F$-invariant function is invariant under all these
relations, and conversely. Thus their intrinsic quotient spaces are
the same $C(K,\mathbb R)/\ker T_F$.

:::{prf:proposition} Full relation-stage induction
:label: prop-spr-ur-relationstages

For every countable $\beta$,

$$
H_{\beta+1}\cong P_{Q_\beta}
       =\overline{T_{Q_\beta}C(K,\mathbb R)}^{C(Q_\beta)},
 \qquad \|T_{Q_\beta}f\|_{H_{\beta+1}}
       =\tfrac12\|T_{Q_\beta}f\|_\infty.
$$ (eq-spr-ur-relationnorm)

The identifications fix continuous gradients and the maps between
stages are restrictions of fields. At a nonzero countable limit
$\lambda$, elements of $H_\lambda$ are compatible continuous fields
on the $Q_\beta$, $\beta<\lambda$, with the projective uniform topology.
They define a cocycle $c$ on $Q_{<\lambda}=\bigcup_{\beta<\lambda}Q_\beta$,
and the extended gauge of $\overline{B_{N_F}}^{H_\lambda}$ is

$$
p_{\lambda+1}(h)=\sup_{\beta<\lambda}p_{\beta+1}(h)
                 =\tfrac12\sup_{Q_{<\lambda}}|c|.
$$ (eq-spr-ur-limitgauge)
:::

:::{prf:proof}
The canonical relation model proved in
{prf:ref}`cor-spr-co-compactcollapse` gives
{eq}`eq-spr-ur-relationnorm`, including its factor $\tfrac12$, with the
relations in {eq}`eq-spr-ur-relations`. The identifications and restriction
maps agree on the dense continuous gradients and hence on their
completions. At a limit $\lambda$, the canonical topology is the
projective topology of the earlier stages. Applying the successor
identifications gives the stated compatible-field description on
$Q_{<\lambda}$.

For the last assertion, a point of $H_\lambda$ is in the closure
of the intrinsic unit ball if and only if its images are in the
closures of that ball at every earlier stage. A finite list of
neighbourhood tests is dominated by one later stage, which proves
the reverse implication as well as the forward one. At the earlier
stage $H_\beta$, the closure test is the extended-gauge condition
$p_{\beta+1}\leq1$. Since $\lambda$ is a limit, our point $h$ lies
in $H_{\beta+1}$ for every $\beta<\lambda$; there this gauge is
the norm in {eq}`eq-spr-ur-relationnorm`, namely half its uniform norm on
$Q_\beta$. This is not a claim that the closure of the intrinsic
ball *in* $H_{\beta+1}$ is its own norm unit ball: that
closure is tested by $p_{\beta+2}$. Scaling the tests in $H_\beta$
proves the first equality in {eq}`eq-spr-ur-limitgauge`, and
{eq}`eq-spr-ur-relationnorm` proves the second. The cocycle identities hold
because any fixed composable triple in the union lies in one compact
relation at a later index, where its field is a uniform limit of
gradients. Compatibility ensures that this gives a well-defined
cocycle on the union.
:::

(sec-spr-ordinal-blocks-product-relations-and-explicit-staircases)=
### Ordinal blocks, product relations, and explicit staircases

For $a>0$ countable let $K_a=[0,\omega^a]$. For $0\leq\eta\leq a$
define $B^a_\eta\subseteq K_a^2$ as the union of the squares of the
closed blocks

$$
[\omega^\eta\rho,\omega^\eta(\rho+1)]\cap K_a,
       \qquad\omega^\eta\rho\leq\omega^a,
$$

including the last singleton block. In particular $B^a_0$ contains
the diagonal and the adjacent pairs in both directions.

:::{prf:lemma} Block computations
:label: lem-spr-ur-blocks

These relations are compact, reflexive, and symmetric, and

$$
\overline{\operatorname{Eq}(B^a_\eta)}=B^a_{\eta+1}\quad(\eta<a),\qquad
 \overline{\bigcup_{\xi<\eta}B^a_\xi}=B^a_\eta
       \quad(0<\eta\leq a\text{ a limit}).
$$

Also $B^a_a=K_a^2$. Consequently the iteration {eq}`eq-spr-ur-relations`
starting from $B^a_0$ is

$$
Q_\beta=B^a_{\min\{a,1+\beta\}}.
$$ (eq-spr-ur-blockiteration)
:::

:::{prf:proof}
To check compactness, take a convergent sequence of pairs in block
squares. Their block indices have a subsequence which is constant or
strictly increasing. A constant subsequence stays in a single closed
square. In the increasing case the left and right endpoints of the
blocks converge to the same ordinal, so the pair limit is diagonal.
This proves closedness in the compact metrizable square.

Consecutive $\omega^\eta$-blocks share an endpoint. Finite chains of
them connect exactly the half-open blocks
$[\omega^{\eta+1}\kappa,\omega^{\eta+1}(\kappa+1))$, intersected
with $K_a$, with the final endpoint a singleton when appropriate.
Indeed, within one such interval the block indices differ through
finitely many consecutive indices, whereas a finite chain cannot
cross their missing limit endpoint. Closing each component square
adds its right endpoint, giving the closed
$\omega^{\eta+1}$-block square. The compactness argument just given
shows that closing their union adds no off-diagonal pairs beyond
$B^a_{\eta+1}$.

For the limit formula, the finer relations lie in $B^a_\eta$.
Within one $\omega^\eta$-block, any two points strictly below its
right endpoint have offsets below $\omega^\xi$ for some $\xi<\eta$;
the left endpoint is a multiple of $\omega^\xi$, so these points
are in its first $\omega^\xi$-block. Approximation from below adds
the right endpoint. This proves density in every block square.
The full-square statement is immediate. Induction now gives
{eq}`eq-spr-ur-blockiteration`; the index at a nonzero limit uses
$1+\beta=\beta$.
:::

If $\gamma$ is countable, set $\eta=1+\gamma$ and $a=\eta+1$.
For any positive integer $k$, the explicit continuous staircase

$$
f(\xi)=\frac1k\sum_{j=0}^{k-1}
                   1_{(\omega^\eta j,\,\omega^a]}(\xi)
$$ (eq-spr-ur-stairs)

has $f(0)=0$, $f(\omega^a)=1$, and
$\operatorname{osc}_{B^a_\eta}f\leq1/k$. Each final segment is clopen, and a
closed $\omega^\eta$-block sees at most one jump: the jump just
after its left endpoint is inside it, while the jump just after its
right endpoint is outside it.

:::{prf:lemma} Product relation iteration
:label: lem-spr-ur-productrelations

Let $Z_n$ be compact metrizable spaces with compact reflexive symmetric
relations $F_n$. On $K=\prod_n Z_n$, let $F$ consist of the diagonal
and pairs differing in at most one coordinate $n$, with their
$n$-th pair in $F_n$. Then $F$ is compact, and

$$
Q_\beta=\prod_n Q^{(n)}_\beta
$$ (eq-spr-ur-productformula)

for every countable $\beta$, where each side uses
{eq}`eq-spr-ur-relations` for its respective initial relation.
:::

:::{prf:proof}
Use bounded metrics on the factors and product weights $2^{-n}$.
A sequence of single-coordinate pairs either has a subsequence in
one fixed closed coordinate relation or has changing coordinate
tending to infinity, when its pair limits are diagonal. Thus $F$
is closed and compact.

Finite $F$-paths change finitely many coordinates and in each changed
coordinate follow an $F_n$-path. Conversely any such finite list of
paths can be concatenated. Closure in the product topology gives
$\overline{\operatorname{Eq}(F)}=\prod_n\overline{\operatorname{Eq}(F_n)}$.
For arbitrary compact reflexive symmetric $R_n$, the same argument
gives

$$
\overline{\operatorname{Eq}(\prod_nR_n)}
       =\prod_n\overline{\operatorname{Eq}(R_n)}.
$$

For the nontrivial inclusion, approximate only finitely many
coordinates of the desired pair by finite-path endpoints, make the
other coordinate pairs diagonal, and pad the finitely many paths
by diagonal steps to equal length. At a limit, closure of an
increasing union commutes with this product, since a basic
neighbourhood tests only finitely many coordinates, all satisfiable
at one sufficiently late stage. These facts prove
{eq}`eq-spr-ur-productformula` by transfinite induction.
:::

(sec-spr-the-limit-stage-and-its-terminal-closed-balls)=
### The limit stage and its terminal closed balls

Fix a nonzero countable limit ordinal $\lambda$ and a strictly
increasing cofinal sequence $\gamma_n<\lambda$. Put

$$
\eta_n=1+\gamma_n,\quad a_n=\eta_n+1,\quad
 Z_n=[0,\omega^{a_n}]\times2^\mathbb N.
$$ (eq-spr-ur-limitfactors)

Both $a_n$ and $\gamma_n+1$ are below $\lambda$. Each $Z_n$ is a
Cantor space: it is nonempty, compact metrizable, zero-dimensional,
and has no isolated points. On $Z_n$ put

$$
F_n=\{((x,u),(y,v)):(x,y)\in B^{a_n}_0\}.
$$

The Cantor coordinate is unrestricted. Generated equivalence
relations, closures, and increasing limit unions commute with this
unrestricted factor, so {prf:ref}`lem-spr-ur-blocks` gives

$$
Q^{(n)}_\beta=B^{a_n}_{\min\{a_n,1+\beta\}}\times(2^\mathbb N)^2,
 \qquad Q^{(n)}_{\gamma_n+1}=Z_n^2.
$$ (eq-spr-ur-factorformula)

Form the product relation $F$ of {prf:ref}`lem-spr-ur-productrelations` on
$K=\prod_nZ_n$, and let $M=T_FC(K,\mathbb R)$, $P=\overline M^{C(F)}$,
and $H_\alpha=s_\alpha^M(P)$.

Since $Q_\lambda=K^2$, the invariant continuous functions are
constant, and

$$
\|T_Ff\|_M=\tfrac12\operatorname{osc}_K f.
$$ (eq-spr-ur-oscnorm)

Let $T_m\subseteq K^2$ consist of pairs agreeing after coordinate
$m$. By {eq}`eq-spr-ur-factorformula`, for each $m$ there is $\kappa_m<\lambda$
with $T_m\subseteq Q_{\kappa_m}$.

:::{prf:theorem} Identification of the finite terminal gauge
:label: thm-spr-ur-terminalm

In $H_\lambda$, the finite-gauge domain is exactly $M$, and

$$
\sup_{\beta<\lambda}p_{\beta+1}(T_Ff)=\|T_Ff\|_M.
$$

Every intrinsic ball of $M$ is closed in $H_\lambda$, but
$H_\lambda\ne M$. Consequently $\ell_{\operatorname{Ph}}(P/M)=\lambda+\tfrac12$.
:::

:::{prf:proof}
Let $h\in H_\lambda$ have bounded earlier gauges. By
{prf:ref}`prop-spr-ur-relationstages` it determines a bounded cocycle
$c$ on $Q_{<\lambda}$, continuous on each $Q_\beta$. Choose a minimal
odometer homeomorphism on each Cantor factor $Z_n$. Independent
powers in finitely many coordinates give a minimal action of
$\Gamma=\bigoplus_n\mathbb Z$ on $K$. Every group-element graph lies in
some $T_m\subseteq Q_{\kappa_m}$, so
$b(g,x)=c(gx,x)$ is a bounded continuous action cocycle.
{prf:ref}`lem-spr-ur-cocycle` gives $f\in C(K,\mathbb R)$ with
$c(gx,x)=f(gx)-f(x)$.

This equality holds beyond action arrows. For fixed $m$ and fixed
tail, the orbit of the first $m$ coordinate odometers is dense in
that tail fibre. Continuity on $T_m\subseteq Q_{\kappa_m}$ gives
$c(y,x)=f(y)-f(x)$ on all of $T_m$. Now fix $(x,y)\in Q_\beta$.
Let $y^{(m)}$ agree with $y$ in the first $m$ coordinates and with
$x$ thereafter. The product formula gives

$$
(x,y^{(m)})\in T_m\cap Q_\beta,\qquad
 (x,y^{(m)})\longrightarrow(x,y).
$$

The approximants stay in the same compact $Q_\beta$. Its continuity
therefore gives $c(x,y)=f(x)-f(y)$. Thus $h=T_Ff\in M$.
If all earlier gauges are at most one, $|c|\leq2$, and density of
$Q_{<\lambda}$ in $K^2$ implies $\operatorname{osc} f\leq2$.
Conversely a member of the intrinsic unit ball has every earlier
gauge at most one, by {eq}`eq-spr-ur-relationnorm`. Formula
{eq}`eq-spr-ur-limitgauge` now says precisely that the closure of the
intrinsic unit ball in $H_\lambda$ is that same ball. Scaling
proves the norm identity and the assertion about all balls.

To prove properness, use the staircase {eq}`eq-spr-ur-stairs` with
$\gamma=\gamma_n$ and $k=2^n$, pulled back to $Z_n$, and call it
$f_n$. It takes values zero and one at the two ordinal endpoints,
and $\operatorname{osc}_{Q^{(n)}_{\gamma_n}}f_n\leq2^{-n}$. Put
$u_n=T_F(f_n\circ\pi_n)$. For every fixed $\beta<\lambda$,
eventually $\beta\leq\gamma_n$, whence

$$
p_{\beta+1}(u_n)=\tfrac12\operatorname{osc}_{Q^{(n)}_\beta}f_n\leq2^{-n-1}.
$$ (eq-spr-ur-earlierdecay)

Thus $\sum_nu_n$ converges in every earlier successor stage and
hence in the complete projective space $H_\lambda$. Denote its
sum by $h$. Choose $x_n,y_n$ with $f_n(x_n)=1$ and $f_n(y_n)=0$,
put $x=(x_n)$, and let $y^{(m)}$ agree with $(y_n)$ through
coordinate $m$ and with $x$ afterwards. Evaluation on
$(x,y^{(m)})\in T_m$ is continuous at an earlier stage. Evaluation
of the convergent series gives $c(x,y^{(m)})=m$. Its cocycle is
unbounded, so $h\notin M$.

The unit-ball result shows that $M$ is $F_\sigma$ in $H_\lambda$
and that the next stage is $M$ in its intrinsic norm. Its
properness precludes earlier termination. The limit terminal
dictionary gives the asserted half-value; this intermediate
half-value is used only to prepare the upper refinement.
:::

(sec-spr-a-hyperplane-changes-the-terminal-class-not-the-earlier-stages)=
### A hyperplane changes the terminal class, not the earlier stages

The hyperplane refinement is {prf:ref}`lem-afs-limref-hyperplane`. We apply it to the preceding
product construction. Fix $w_n\in2^\mathbb N$ and put

$$
v_0=((0,w_n))_n,\qquad v_1=((\omega^{a_n},w_n))_n,
 \qquad L(T_Ff)=f(v_1)-f(v_0).
$$

By {eq}`eq-spr-ur-oscnorm`, $|L(m)|\leq2\|m\|_M$.
Let $v_1^{(j)}$ agree with $v_1$ through coordinate $j$ and with
$v_0$ thereafter. Its pair with $v_0$ belongs to some
$T_j\subseteq Q_{\kappa_j}$, so

$$
L_j(h)=h(v_1^{(j)},v_0)
$$

is continuous on $H_\lambda$. It converges to $L$ on $M$ by
continuity of each genuine potential. The staircases already used
give $u_n=T_F(f_n\circ\pi_n)$ with

$$
\|u_n\|_M=\tfrac12,\qquad L(u_n)=1,\qquad u_n\to0
       \text{ in }H_\lambda
$$

by {eq}`eq-spr-ur-earlierdecay`. Thus all hypotheses of
{prf:ref}`lem-afs-limref-hyperplane` hold.

Finally identify precisely $v_0,v_1$ in the vertex space, with
quotient $q:K\to K^\sharp$, keep the old edge space $F$, and replace
the two endpoints by $q(x),q(y)$. As in {prf:ref}`prop-spr-ur-base`, the
quotient is compact metrizable and zero-dimensional. Pullback gives

$$
C(K^\sharp,\mathbb R)=\{f\in C(K,\mathbb R):f(v_0)=f(v_1)\},
$$

so its incidence range is exactly $N=\ker L\subseteq C(F,\mathbb R)$.
Its invariant continuous functions are constants, and pullback
preserves suprema and infima. Its intrinsic norm is therefore
exactly the inherited norm of $N$. Density was proved in
{prf:ref}`lem-afs-limref-hyperplane`. We have constructed, for every nonzero
countable limit $\lambda$, an actual compact zero-dimensional
incidence cover with length $\lambda+\tfrac12+\varepsilon$.

(sec-spr-upper-transport)=
## Boundary algebras and upper-fractional transport

We apply the scalar constructions to the polarized boundary model of
[](#sec-dynamical-spectra-af). Its traceless matrix fields identify
the derivation residual directly with the scalar incidence quotient.
The automorphism comparison then takes place entirely in a unital
algebra, where the first canonical topology is the uniform topology.
We give the small-chart argument, and use the already established
lower fractional exclusion to select the upper alternative. This order
keeps the exclusion independent of the realisation theorem.

:::{prf:lemma} The first unital automorphism stage
:label: lem-spr-unital-first

For a separable unital algebra $B$, the group $s_1^{\operatorname{Inn}(B)}(\operatorname{Aut}(B))$
is the uniform closure $H$ of $\operatorname{Inn}(B)$, with its uniform topology.
:::

:::{prf:proof}
The uniform automorphism metric is complete: uniform limits of an
automorphism Cauchy sequence and of its inverse sequence are inverse
*-homomorphisms. The subgroup $H$ is separable, since $U(B)$ is norm
separable, and

$$
H=\bigcap_k\bigcup_j
       \{\alpha:\|\alpha-\operatorname{Ad} u_j\|\leq2^{-k}\}
$$

for any norm-dense sequence $(u_j)$ in $U(B)$. Each set in braces
is point-norm closed, by testing a countable dense subset of the
unit ball of $B$. Thus $H$ is $\Pi^0_3$, and canonical minimality gives $s_1\subseteq H$.

Conversely take $\alpha\in H$ and an intrinsic neighbourhood
$U=\operatorname{Ad}\{v:\|v-1\|<\epsilon\}$ of the inner identity.
Choose an inner translate $\beta=\operatorname{Ad} u\circ\alpha$ uniformly
so close to the identity that its principal operator logarithm
$\delta=\operatorname{Log}\beta$ is a bounded *-derivation of arbitrarily small
norm. The normal extension to $B^{**}$
has a selfadjoint implementer of norm at most $\|\delta\|/2$, after a central
scalar adjustment. Goldstine's theorem and convex combinations, as in
{prf:ref}`lem-spr-gd-goldstine` with test $1$, give selfadjoint $b_j\in B$
of arbitrarily small norm with $\operatorname{ad}(ib_j)\to\delta$ pointwise.
Then $\operatorname{Ad}(e^{ib_j})\to\beta$ point-norm and
$\|e^{ib_j}-1\|<\epsilon$. Hence $\alpha\in\operatorname{Inn}(B)\overline U$
for every such $U$, exactly the first-stage membership criterion.
The uniform topology is Polish and embeds continuously into
$\operatorname{Aut}(B)$, so uniqueness of the Polishable topology identifies it
with the canonical topology.
:::

(sec-spr-the-boundary-algebra-and-its-derivation-residual)=
### The boundary algebra and its derivation residual

Let $K,E$ be compact metrizable, let $s,t:E\to K$ be continuous with $s(E)\cup t(E)=K$, and let
$(e_n)$ have every tail dense in $E$. The boundary algebra is

$$
B=\{(f,(a_n)):\ f\in C(K),\ a_n-\operatorname{diag}
 (f(s(e_n)),f(t(e_n)))\longrightarrow0\}.
$$

This is a separable unital algebra with ideal $c_0(\mathbb N,M_2)$ and quotient
$C(K)$. The central coordinate projections show that its irreducible
representations are exactly the matrix coordinates and the quotient
characters. In particular it is $2$-subhomogeneous.

Put $\partial f=f\circ s-f\circ t$, $N=\partial C(K,\mathbb R)$, and
$P=\overline N^{\|\cdot\|_\infty}$. Give $N$ its quotient Banach norm.
Set $C_0=c_0(\mathbb N,(M_2)_{\rm sa}^0)$ and
$R(g)_n=\operatorname{diag}(g(e_n),-g(e_n))$.

:::{prf:proposition}
:label: prop-spr-up-boundary

The norm completion of the inner derivations of $B$, with its intrinsic
inner-derivation denominator, is the pair

$$
(R(P)+C_0,\ R(N)+C_0).
$$

Canceling $C_0$ identifies its first residual cover with $P/N$, including
the canonical Polish topologies and all relative endpoint tests.
:::

:::{prf:proof}
Every derivation preserves each matrix-coordinate ideal, where it has a
unique traceless self-adjoint implementer $h_n$. The norm of the
coordinate derivation is $2\|h_n\|$. A derivation is determined by these
restrictions: the coordinate ideal is essential, since an element whose
matrix coordinates all vanish has $f=0$ by tail density and the endpoint
covering assumption.

For an inner derivation implemented by $(f,(a_n))\in B_{\rm sa}$,
traceless reduction gives

$$
h_n=\tfrac12 R(\partial f)_n+c_n,
 \qquad(c_n)\in C_0.
$$

Conversely every such field is obtained from an element of $B_{\rm sa}$.
For any bounded traceless field which occurs in the norm closure, the
commutator norm is exactly twice its supremum norm: the upper bound is
the commutator estimate, and matrix units in individual coordinate
ideals give the lower bound. Thus the stated ambient completion follows.
The factor $1/2$ does not change either real range.

Tail density gives

$$
\operatorname{dist}(R(g),C_0)=\limsup_n|g(e_n)|=\|g\|_\infty.
$$

Hence $R(P)\cap C_0=0$, the sum is closed, and
$R(g)+c\mapsto g$ is continuous with continuous section $R$.
For the intrinsic topology use the bounded linear parameterization
$C(K,\mathbb R)\oplus c_0(\mathbb N,(M_2)_{\rm sa})\to B_{\rm sa}$.
After traceless reduction its kernel consists of the invariant scalar
functions and the scalar coordinate sequences. Quotienting gives
precisely $N\oplus C_0$ with its quotient Banach topology. Thus cancellation
is an isomorphism of Polish covers, rather than merely an algebraic
identification of ranges. The product formula (also {prf:ref}`lem-spr-hg-exact`) preserves every stage;
projection and section preserve and reflect the relative pointclasses.
:::

Write $D_B$ for the norm completion of the inner derivations and
$\mathfrak n_B$ for their intrinsic Banach denominator. Thus
{prf:ref}`prop-spr-up-boundary` gives the exact residual comparison
$D_B/\mathfrak n_B\cong P/N$. We will compare this cover with the
first automorphism stage, using the uniform topology of
{prf:ref}`lem-spr-unital-first`.

(sec-spr-compactification-polarization-and-ranks)=
### Compactification, polarization, and ranks

For any compact symmetric reflexive $F\subseteq K^2$, polarize by using
vertices $K\times\{0,1\}$ and the endpoints $(x,0),(y,1)$ of $(x,y)$.
Writing $f=(a+b)/2$ and $h=(a-b)/2$ gives

$$
a(x)-b(y)=\partial f(x,y)+Jh(x,y),\qquad Jh(x,y)=h(x)+h(y).
$$

The bounded inverse is

$$
g=(z-z^\top)/2,\qquad h(x)=z(x,x)/2,
 \qquad \|Jh\|_\infty=2\|h\|_\infty.
$$

The intrinsic kernel is $\{(i,i):i\in\ker\partial\}$, which the change of
variables sends to $(\ker\partial)\oplus0$. Thus the polarized pair is
$(P\oplus C(K,\mathbb R),N\oplus C(K,\mathbb R))$ with the correct intrinsic topology.
All canonical stages and endpoint tests survive this product-factor
cancellation by {prf:ref}`lem-cc-characterize-solecki-product` and
{prf:ref}`lem-spr-hg-exact`. Arbitrary compact incidence data can first be replaced
by its endpoint relation, its reverse, and the diagonal; the gradient
norm and kernel are again unchanged.

If $K$ is zero-dimensional, finite clopen partitions and finitely many
free matrix coordinates give directed finite-dimensional subalgebras
whose union is dense in $B$. The inclusion of each old matrix summand is
unchanged; a newly freed matrix coordinate receives diagonal boundary
projections. These maps preserve the displayed diagonals. This proves the AF
claim directly.

In the polarized algebra the projection $p$ with boundary values $1$ on
$K\times\{0\}$ and $0$ on $K\times\{1\}$ has matrix value
$\operatorname{diag}(1,0)$. Every nonzero irreducible image of $p$, and
of $1-p$, has rank one, and their open supports cover the spectrum.
Hence $r(B)=1$.

If $K\neq\varnothing$, both irreducible degrees $1,2$ occur. Every
matrix coordinate is isolated. Every boundary character is approached
by matrix coordinates: if $f(x)\neq0$, tail density supplies infinitely
many endpoints near $x$, and the corresponding matrix values remain
nonzero. The first dimension derivative is exactly the boundary, where
the dimension is constantly $1$. Thus

$$
                         p(B)=\omega+1.
$$

This direct rank check does not use a continuous-trace criterion or any
unital length comparison.

(sec-spr-small-charts-and-upper-fractional-values)=
### Small charts and upper fractional values

Write $N_A=\operatorname{inn}(A)$ with norm
$\|\operatorname{ad}(ih)\|_{N_A}=\operatorname{dist}(h,Z(A)_{\rm sa})$, and $M_A=\operatorname{Inn}(A)$ with
$q(\operatorname{Ad} u,\operatorname{Ad} v)=\inf_{z\in U(Z(A))}\|u-vz\|$. Let $D$ be the norm closure of $N_A$ in the bounded derivations,
and let $H$ be the uniform closure of $M_A$. Put
$X_\beta=s_\beta^{N_A}(D)$ and $Y_\beta=s_\beta^{M_A}(H)$.
By {prf:ref}`lem-spr-unital-first`, $Y_\beta$ is the actual
$1+\beta$ automorphism stage. At $\beta=0$, both ambient
topologies are the operator norm topologies.

:::{prf:lemma}
:label: lem-spr-up-small

For sufficiently small fixed $R>0$, exponentiation is a homeomorphism

$$
\overline{\{d\in N_A:\|d\|_{N_A}\leq R\}}^{X_\beta}
 \ \longrightarrow\
 \overline{\{\exp d:d\in N_A,\|d\|_{N_A}\leq R\}}^{Y_\beta}
$$

at every countable stage. The image of the denominator inside the
left-hand closed set is contained in $M_A$ and contains an intrinsic
identity neighbourhood of $M_A$.
:::

:::{prf:proof}
We use an induction over charts, including the intrinsic
correction estimate which makes the successor step work.

For $\|d\|\leq s<\log2$, the principal operator logarithm gives

$$
\operatorname{Log}(\exp d)=d.
$$

Its inverse chart has closed image. If $q(w,1)<t<1$,
central adjustment of an implementing unitary
makes it norm-$t$ close to $1$. Hence

$$
w=\exp e,\qquad e\in N_A,\qquad
 \|e\|_{N_A}\leq2\arcsin(t/2).
$$

The intrinsic BCH correction estimate can also be proved without
importing a Banach–Lie majorant. Choose self-adjoint representatives
$h,k$ of small $d,e\in N_A$, with norms arbitrarily close to their
intrinsic quotient norms. Put

$$
h'=-i\operatorname{Log}(e^{ik}e^{ih}).
$$

For a fixed small radius, the logarithm series is Lipschitz on the
relevant operator ball, uniformly in $h,k$, whence

$$
\|h'-h\|\leq C_R\|k\|.
$$

All corresponding derivations lie in the principal chart, and

$$
\operatorname{Log}(\exp e\exp d)=\operatorname{ad}(ih'),\qquad
 \|\operatorname{Log}(\exp e\exp d)-d\|_{N_A}\leq C_R\|e\|_{N_A}.
$$

Taking representatives with arbitrarily small error proves the last
inequality. This uniform bound is the correction estimate used in the successor step.

For forward continuity of exponentiation at every stage, the
following perturbation cocycle gives the required uniform control: for
$\alpha_t=\exp(t\delta)$, solve $u'_t=u_t\alpha_t(ih)$, $u_0=1$.
Differentiation gives

$$
\exp(t(\delta+\operatorname{ad} ih))=\operatorname{Ad}(u_t)\alpha_t,
 \qquad q(\operatorname{Ad} u_1,\operatorname{Ad} v_1)\leq
 \|\operatorname{ad}(ih)-\operatorname{ad}(ih')\|_{N_A}.
$$

The estimate is uniform in $\delta$. It verifies the local perturbation
condition, and the successor neighbourhood-closure formula propagates
continuity; limits use the projective topology.

For inverse continuity, suppose $d_n$ stays in the intrinsic $R$-ball
and $\exp d_n\to\exp d$ at successor stage $\gamma+1$. The canonical
metric supplies $w_{n,k}\in M_A$ with $q(w_{n,k},1)<\epsilon_n\to0$
and $w_{n,k}\to\exp d\exp(-d_n)$ at stage $\gamma$. The small logarithm
and correction estimate produce $c_{n,k}\in N_A$ with

$$
\exp c_{n,k}=w_{n,k}\exp d_n,
 \qquad\|c_{n,k}-d_n\|_{N_A}\leq C_R'\epsilon_n.
$$

Apply the induction hypothesis inside a slightly larger intrinsic ball,
still in the fixed chart. Hence $d-d_n$ belongs to the stage-$\gamma$
closure of that shrinking intrinsic ball, exactly the successor
membership and convergence criterion. Limit stages are projective.
This proves the lemma, including closedness of the image.
:::

:::{prf:proposition} Upper-endpoint comparison
:label: prop-spr-upper-comparison

With the preceding notation, if the real residual at stage $\beta$
has length $\xi+\tfrac12+\varepsilon$, the circle residual at that
stage has length either $\xi+\tfrac12+\varepsilon$ or
$(\xi+1)+\tfrac12-\varepsilon$.
:::

:::{prf:proof}
We first need reflection of innerness, which is the last assertion of {prf:ref}`thm-klr-closed`. Here is its short proof. If $\exp(t\delta)$ is inner for uncountably many
$t$, separability of $A$ permits two arbitrarily close distinct times
whose implementing unitaries are arbitrarily norm close. Their quotient
implements $\exp((t-s)\delta)$ and has a small self-adjoint logarithm
$h$. Both $(t-s)\delta$ and $\operatorname{ad}(ih)$ lie in the principal operator
chart, so equality of their exponentials makes them equal. Thus
$\delta$ is inner.

For $d\in X_\beta$, continuously shrink $d$ by a positive scalar $c(d)$
so that $tc(d)d$ stays in the chart for $0<t<1$. The section of

$$
\{(d,t):\exp(tc(d)d)\in M_A\}
$$

is the whole interval if $d\in N_A$, and countable otherwise.
Category quantifiers therefore reflect additive, multiplicative, and
difference classes from $M_A$ to $N_A$. In the difference case
$S=P\setminus Q$, the reflection is $P^*\setminus Q^*$: outside the
denominator, a comeager $P$-section forces a comeager $Q$-section.

Conversely {prf:ref}`lem-spr-up-small` and countably many intrinsic translates
show

$$
N_A\in\Sigma^0_\eta(X_\beta)
 \iff M_A\in\Sigma^0_\eta(Y_\beta)\quad(\eta\geq2),
$$

and $N_A\in D(\Pi^0_\eta)$ implies $M_A\in\Sigma^0_{\eta+1}$.

For completeness we extract the exact upper-endpoint consequence of these estimates. Write
$a=\ell_{\operatorname{Ph}}(X_\beta/N_A)$ and $b=\ell_{\operatorname{Ph}}(Y_\beta/M_A)$. Ordinal
reflection and reflection of the relative fractional tests, applied at every later stage, give
$a\leq b$. Suppose $a=\xi+\tfrac12+\varepsilon$, and put $\eta=1+\xi+1$. The dictionary gives
$N_A\in D(\Pi^0_\eta)(X_\beta)$; the closed-chart estimate therefore gives
$M_A\in\Sigma^0_{\eta+1}(Y_\beta)$. The successor additive threshold, with $\sigma=\xi+1$,
bounds $b\leq(\xi+1)+\tfrac12-\varepsilon$, because $\eta+1=1+(\xi+1)+1$. The only candidates
between these lower and upper bounds, with their exact global classes, are

$$
\begin{array}{c|c}
 b&\text{exact complexity of }M_A\text{ in }Y_\beta\\\hline
 \xi+\tfrac12+\varepsilon&D(\Pi^0_\eta)\\
 \xi+1&\Pi^0_{\eta+1}\\
 (\xi+1)+\tfrac12-\varepsilon&\Sigma^0_{\eta+1}.
\end{array}
$$

Here “exact” multiplicative complexity includes failure of the
additive class at the same index. Thus the middle candidate contradicts
$M_A\in\Sigma^0_{\eta+1}(Y_\beta)$. We have proved

$$
\ell_{\operatorname{Ph}}(X_\beta/N_A)=\xi+\tfrac12+\varepsilon
 \ \Longrightarrow\
 \ell_{\operatorname{Ph}}(Y_\beta/M_A)\in
 \{\xi+\tfrac12+\varepsilon,
       (\xi+1)+\tfrac12-\varepsilon\}.
$$ (eq-spr-up-upper-alternatives)

The argument uses the global additive test as well as the terminal difference test; the latter
alone would leave an additional possibility.
:::

:::{prf:theorem}
:label: thm-la-spr-upper

For every countable ordinal $\alpha>0$ there is a separable unital $2$-subhomogeneous
AF Fell algebra $U_\alpha$ with
$\operatorname{frank}^{\mathrm{full}}(U_\alpha)=(1,\omega+1,\alpha+\tfrac12+\varepsilon)$.
:::

:::{prf:proof}
Choose a compact zero-dimensional scalar incidence system of residual
length $\xi+\tfrac12+\varepsilon$, where $1+\xi=\alpha$.
For positive finite $\alpha$ take $\xi=\alpha-1$; for infinite
$\alpha$ take $\xi=\alpha$. The preceding scalar construction
supplies this system, including $\xi=0$. Polarization and the boundary
model give the stated algebra and its rank pair. Its first derivation
residual is exactly the scalar incidence cover, by
{prf:ref}`prop-spr-up-boundary`. The small-chart comparison gives for
the first automorphism residual the upper fractional value
$\xi+\frac12+\varepsilon$ or the next successor lower fractional value.
{prf:ref}`cor-spr-br-alllower`, already proved for every separable preliminary
algebra, excludes that lower alternative after the positive shift.
The first automorphism residual therefore has exactly the upper fractional value.
The canonical first-stage shift is left addition by one, so
$q(U_\alpha)=\alpha+\frac12+\varepsilon$.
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

(sec-spr-assembly)=
## Assembly of the full franks

The constructions have separated spectral rank from automorphism
complexity. To combine them we need the canonical product formula and
two elementary consequences: a closed denominator can be adjoined at
any stage, and a denominator reached at stage one can be adjoined above
that stage. We prove precisely these rules before completing the theorem.

For a countable family of Polish presentations $G_j/N_j$, the canonical
Solecki stages satisfy, including
their Polish topologies,

$$
\left(\prod_jG_j\right)_\xi=\prod_j(G_j)_\xi.
$$

At zero this is the product formula for closures. At a successor it
follows from the construction by neighbourhood closures: product identity
neighbourhoods restrict only finitely many coordinates, and their closures
are the corresponding products of closures. The resulting neighbourhood
families give the product of the canonical topologies. At a limit,
both the sets and the projective-limit topologies commute with the
countable product.

Consequently, adjoining a factor whose stage one is its denominator preserves exact ordinal and
half-stage and upper fractional lengths strictly larger than one. At every stage $\xi\geq1$ it
amounts to a product with a Polish space equal to its denominator; continuous projection and a
fixed-coordinate continuous section preserve and reflect the terminal relative $F_\sigma$ and
$D(\Pi^0_2)$ conditions.

These statements apply to $c_0$ direct sums of C*-algebras. The subgroup
of automorphisms preserving every summand is closed, is topologically
the product of the individual automorphism groups, and contains every
inner automorphism. Passing from a closed ambient subgroup to the full
automorphism group preserves all the canonical stages and the lengths.
This argument does not assert a maximum rule for arbitrary phantom
lengths of arbitrary products.

:::{prf:theorem}
:label: thm-la-spr-classification

A triple $(\rho,\beta,q)$ is the full frank of a nonzero separable preliminary C*-algebra if
and only if $\rho\in\mathcal F$, $\rho\leq\beta<\omega_1$, and
$q\in\mathcal Q_0\cup\mathcal Q_+$, subject to the three conditions

$$
\beta=1\Rightarrow q=0,\qquad
\rho>1\Rightarrow q\geq1,\qquad
q\in\mathcal Q_+\Rightarrow\beta>\omega.
$$

The zero algebra adds only the triple $(0,0,0)$.
:::

:::{prf:proof}
For necessity, {prf:ref}`prop-spr-rank-pairs` gives exactly the
restrictions on $\rho$ and $\beta$. If $\beta=1$, every irreducible
representation is one-dimensional, so the algebra is commutative and
the triple is $(1,1,0)$. Suppose $\beta\geq2$. The general phantom-length
dictionary permits only ordinals, half-stage values, upper fractional values, and
successor lower fractional values. {prf:ref}`cor-spr-br-alllower` excludes every
lower fractional value, and {prf:ref}`cor-spr-low-exclusions` excludes
$\tfrac12+\varepsilon$ and requires $\beta\geq\omega+1$ for all remaining upper
halves. {prf:ref}`thm-spr-low-complexity` requires $q\geq1$ when
$\rho>1$. These are precisely the stated conditions.

For sufficiency, $(1,1,0)$ is realised by $\mathbb C$. Let $\beta\geq2$, and let $D_\rho$ and
$B_\beta$ be the algebras of {prf:ref}`thm-spr-ra-carriers` and
{prf:ref}`prop-spr-zero-carrier`.
For $q\in\mathcal Q_0$ choose a homogeneous algebra $C_q$ with
$(r,p,q)=(1,2,q)$ from [](#sec-spr-homogeneous); for $q=0$ one
may simply take $M_2$. At $\rho=1$, use $C_q\oplus B_\beta$.
The second summand has closed inner subgroup, so this sum retains
the exact phantom length, including $\tfrac12$. At $\rho>1$
the allowed $q$ is at least one; use

$$
                   C_q\oplus D_\rho\oplus B_\beta.
$$

The carrier $D_\rho$ has length one. The product-stage argument above
preserves the exact length for $q>1$, and for $q=1$ the product
$\Pi^0_3$ upper bound and a coordinate lower bound give equality.
The direct-sum rank formulas give $(\rho,\beta)$.

For $q=\alpha+\tfrac12+\varepsilon$ with $\alpha>0$, choose the
unital degree-two boundary carrier $U_q$ of rank pair $(1,\omega+1)$
and length $q$, constructed in [](#sec-spr-upper-transport).
Use $U_q\oplus B_\beta$ when $\rho=1$, and
$U_q\oplus D_\rho\oplus B_\beta$ otherwise. Here $q>1$, so the
same product-stage calculation preserves the exact upper fractional value.
The hypothesis $\beta\geq\max\{\omega+1,\rho\}$ gives exactly
the desired ranks. Every construction uses finite-dimensional
irreducible fibres and a countable construction, so all resulting
algebras are separable and preliminary.

(Added for the encyclopaedia.) The zero algebra has full frank $(0,0,0)$, by
{prf:ref}`rem-spr-zero`.
:::

*Proof summary.* Necessity combines {prf:ref}`thm-la-spr-ranks`, the
commutativity of algebras of Pedersen rank one, {prf:ref}`thm-la-spr-continuous-trace`,
and the exclusion of every lower fractional value for separable preliminary algebras. For
sufficiency, the rank carriers $D_\rho$ have length zero for $\rho=1$ and one
otherwise, and the Fell algebras $B_\beta$ of {prf:ref}`thm-la-spr-ranks` have
length zero. Direct sums of these with a homogeneous algebra of
{prf:ref}`thm-la-spr-homogeneous` or an algebra $U_\alpha$ of
{prf:ref}`thm-la-spr-upper` adjust the ranks, while the canonical Solecki stages of
a product are the products of the stages, so that the length is preserved.

:::{prf:remark} Two sharp boundaries
:label: rem-spr-two-sharp-boundaries

Nonunital homogeneous algebras already realise all ordinal and half-stage
lengths at the smallest noncommutative rank pair $(1,2)$.
The upper fractions require the first genuine failure of local constancy
of the dimension weight, namely $p=\omega+1$. A larger Fell rank
imposes exactly the lower bound $q\geq1$ and no further restriction.
:::

(sec-spr-unital)=
## Unital automorphism lengths and optimal rank pairs

The general classification allows a locally constant dimension function
to coexist with complicated multiplier-innerness. For unital
preliminary algebras, compactness removes that possibility. We first
identify the zero endpoint from classical structure theorems; the
comparison of derivations with automorphisms then gives the remaining
unital spectrum and its least possible rank pair.

(sec-spr-derivation-length-and-the-comparison-theorem)=
### Derivation length and the comparison theorem

Let $A$ be separable and unital. Write $\operatorname{aut}(A)$ for the real normed
space of bounded $*$-derivations, and $\operatorname{inn}(A)$ for its subspace of
inner $*$-derivations. Set

$$
H_A=\overline{\operatorname{inn}(A)}^{\,\|\cdot\|},\qquad
 d(A)=
 \begin{cases}
 0,&\operatorname{aut}(A)=\operatorname{inn}(A),\\
 1+\ell_{\operatorname{Ph}}(H_A/\operatorname{inn}(A)),&\operatorname{aut}(A)\neq\operatorname{inn}(A).
 \end{cases}
$$

The quotient $H_A/\operatorname{inn}(A)$ is a phantom Banach space ([](#sec-dal-phantom)). In
particular, it has the separable Polish presentation needed for the definition, although
$\operatorname{aut}(A)$ itself need not be separable. Only $d$ has this shift; $q(A)$ remains
the unshifted automorphism length defined in [](#sec-spr-the-three-invariants).

The full frank defined there uses automorphism length
as its dynamical coordinate. We retain $d(A)$ for the unital comparison
and its proofs; equality with $q(A)$ in the preliminary class is
established below.

We use the fine-scale comparison: for every separable unital
C*-algebra, $d(A)>0$ implies $q(A)=d(A)$, while $d(A)=0$ permits
only $q(A)=0$ or $\tfrac12$. Neither length is a nonzero limit ordinal.
This is {prf:ref}`thm-la-der-equality`, on the same fine phantom
scale used in [](#sec-spr-solecki).

At the first norm level, norm-closedness of $\operatorname{inn}(A)$ is equivalent to
uniform-closedness of $\operatorname{Inn}(A)$ ({prf:ref}`thm-klr-closed`). In these
normalisations this is $d(A)\leq1$ if and only if $q(A)\leq1$.

(sec-spr-the-zero-endpoint)=
### The zero endpoint

:::{prf:proposition}
:label: prop-spr-zero-profile

For a nonzero separable unital preliminary C*-algebra $A$, the following
are equivalent:

- (i) $d(A)=0$;
- (ii) $q(A)=0$;
- (iii) the dimension weight $w_A$ is locally constant;
- (iv) $\ell_P(A)=1$.

If these conditions hold, then for a unique $n\in\mathbb N$,

$$
                       \operatorname{frank}^{\mathrm{full}}(A)=(1,n,0),
                       \qquad \ell_P(A)=1.
$$

Conversely every displayed profile occurs, already for $A=M_n$.
:::

:::{prf:proof}
If $d(A)=0$, {prf:ref}`thm-only-inner-derivations` makes $A$ a finite
direct sum of homogeneous and simple algebras. A simple preliminary
algebra is a matrix algebra: any irreducible representation is faithful
and has full finite-dimensional image. Thus $w_A$ is locally constant.
Conversely, local constancy and quasicompactness give a finite
homogeneous decomposition. Its summands are unital, and every derivation
preserves them, since it vanishes on their central unit projections.
Each restricted derivation is inner by {prf:ref}`thm-continuous-trace-derivations`.
This proves (i)$\Leftrightarrow$(iii).

For (iii)$\Rightarrow$(ii), homogeneous algebras have continuous trace. The spectrum is compact
because $A$ is unital, so its second integral cohomology is countable. Hence
$\operatorname{Inn}(A)$ is closed in the pointwise norm topology
({prf:ref}`thm-la-der-continuous-trace`), which is equivalent to $q(A)=0$.

If $q(A)=0$, then $A$ has continuous trace, by the same theorem. Put $n=\dim\pi_t$ at a
primitive point $t$. Fell's condition gives $a\in A_+$ whose images are rank-one projections on
a neighbourhood $U$ of $t$. Choose $y_1,\ldots,y_n\in A$ with $\pi_t(z)=1$, where
$z=\sum_i y_iay_i^*$. This is possible since $\pi_t(A)=M_n$. On $U$, the rank of $\pi_s(z)$ is
at most $n$. The spectrum is Hausdorff, so the function $s\mapsto\|\pi_s((1-z)^2)\|$ is
continuous by {prf:ref}`prop-prim-norm-functions`. It vanishes at $t$; near $t$ it is less than
one, making $\pi_s(z)$ invertible and giving $\dim\pi_s\leq n$. Lower semicontinuity of $w_A$
gives the reverse inequality after another shrink. Thus the dimension is locally constant and
(ii)$\Rightarrow$(iii). Finally, the first Pedersen derivative removes exactly the locally
constant locus, so (iii)$\Leftrightarrow$(iv).

Suppose these conditions hold.  The fibres $w_A^{-1}(m)$ are clopen and
cover the quasicompact space $\operatorname{Prim}(A)$; hence only finitely many are
nonempty.  Their corresponding ideals form a finite direct sum of
homogeneous algebras.  Homogeneous algebras are Fell, so $r(A)=1$.
Every point has Pedersen order zero, and therefore

$$
p(A)=\max\{w_A(t):t\in\operatorname{Prim}(A)\}=:n.
$$

This proves the asserted form and uniqueness of $n$.  The matrix algebra
$M_n$ has constant weight $n$ and realises the profile.
:::

(sec-spr-the-least-positive-frank)=
### The least positive frank

:::{prf:lemma}
:label: lem-spr-positive-rank-lower-bound

If $A$ is a nonzero separable unital preliminary C*-algebra and $q(A)>0$,
then

$$
             r(A)\geq1,\qquad
             \ell_P(A)\geq2,\qquad
             p(A)\geq\omega+1.
$$
:::

:::{prf:proof}
The first inequality is immediate.  By
{prf:ref}`prop-spr-zero-profile`, the dimension weight is not locally
constant.  Thus the first residual $\partial_1\operatorname{Prim}(A)$ is nonempty and
the Pedersen length is at least two.  A point in this residual has order
at least one and positive finite weight, so its Pedersen point rank is at
least $\omega+1$.
:::

For any $2$-subhomogeneous algebra $A$, the dimension-two locus is open
and the first Pedersen residual is contained in the dimension-one
locus. The latter has constant weight, so the second residual is
empty. Consequently $\ell_P(A)\leq2$ and $p(A)\leq\omega+1$; if $A$
is unital and $q(A)>0$, {prf:ref}`lem-spr-positive-rank-lower-bound`
makes both bounds equalities.

:::{prf:theorem} Unital dynamics
:label: thm-spr-unital-dynamics

For every nonzero separable unital preliminary C*-algebra,

$$
                   d(A)=q(A)\in\{0\}\cup\mathcal V,
$$

where $\mathcal V$ is defined in
{eq}`eq-spr-positive-dynamical-values`. At frank $(1,\omega+1)$,
the full franks are exactly

$$
           \{(1,\omega+1,v):v\in\mathcal V\}.
$$ (eq-spr-unital-minimal-full-franks)

Each value has a unital $2$-subhomogeneous Fell AF realisation with
Pedersen length two. The pair $(1,\omega+1)$ is coordinatewise
minimal among the franks with positive automorphism length.
:::

:::{prf:proof}
{prf:ref}`prop-spr-zero-profile` eliminates the exceptional pair
$(0,\tfrac12)$ in the preliminary class. For positive $d(A)$, the
comparison theorem gives equality and excludes nonzero limit ordinals.
The definition makes $d(A)\geq1$. Applying the general
classification, or its endpoint exclusions, leaves exactly the
values in $\mathcal V$: {prf:ref}`cor-spr-br-alllower` excludes the
successor lower fractional symbols, and
{prf:ref}`cor-spr-low-exclusions` excludes $\tfrac12+\varepsilon$.

Conversely, the unital $2$-subhomogeneous Fell AF realisations of
every $v\in\mathcal V$ are supplied by
[](#sec-dynamical-spectra-af).
For the upper fractional values the boundary construction and its
rank calculation have already been given in
{prf:ref}`thm-la-spr-upper`. For each of these algebras, Fell's
condition gives $r(A)=1$. The preceding dimension-two bound and
{prf:ref}`lem-spr-positive-rank-lower-bound` give
$\ell_P(A)=2$ and $p(A)=\omega+1$, proving every realisation in
{eq}`eq-spr-unital-minimal-full-franks`. The same lemma proves
coordinatewise minimality. Finally, a unital algebra of this frank
cannot have zero dynamical length by
{prf:ref}`prop-spr-zero-profile`; the first part of the theorem
therefore proves that the displayed list is exhaustive.
:::

:::{prf:theorem}
:label: thm-la-spr-unital

Let $A$ be a nonzero separable unital preliminary C*-algebra.

1. The conditions $\ell_{\operatorname{aut}}(A)=0$, $\ell_{\operatorname{Aut}}(A)=0$,
   that the dimension function is locally constant, and $\ell_P(A)=1$ are equivalent,
   and then $\operatorname{frank}^{\mathrm{full}}(A)=(1,n,0)$ for some $n\geq1$; each of
   these occurs, for $A=M_n$.
2. $\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)\in\{0\}\cup V_{\mathsf{AF}}$,
   with $V_{\mathsf{AF}}$ as in {prf:ref}`def-la-afs-spectra`. The full franks of
   these algebras with $(\operatorname{rk}_F(A),\operatorname{rk}_P(A))=(1,\omega+1)$ are
   exactly the triples $(1,\omega+1,v)$, $v\in V_{\mathsf{AF}}$, each realised by a
   $2$-subhomogeneous AF Fell algebra of Pedersen length two, and $(1,\omega+1)$ is
   coordinatewise minimal among the rank pairs of algebras with positive automorphism
   length.
:::

:::{prf:proof}
Item (1) is {prf:ref}`prop-spr-zero-profile` and item (2) is
{prf:ref}`thm-spr-unital-dynamics`.
:::

*Proof summary.* If the dimension function is locally constant, the algebra is a
finite sum of unital homogeneous algebras, whose derivations are inner ({prf:ref}`thm-continuous-trace-derivations`) and whose inner automorphisms
form a closed subgroup, the spectrum being
compact. Conversely, length zero forces
continuous trace, and then Fell's condition and the
Hausdorff spectrum make the dimension locally constant. Otherwise the first residual
$\partial_1\operatorname{Prim}(A)$ is nonempty, so the Pedersen length is at least two
and the Pedersen rank at least $\omega+1$. Positive derivation and automorphism lengths
agree for unital algebras ({prf:ref}`thm-la-der-equality`). The general exclusions leave the values in
$V_{\mathsf{AF}}$, and the AF realisations of
[](#sec-dynamical-spectra-af) and {prf:ref}`thm-la-spr-upper` have ranks
$(1,\omega+1)$.

The fractional realisations at a nonzero limit base are genuine constructions, not a consequence
of continuity of lengths. The AF construction uses cofinal delayed ordinal blocks and an
additional hyperplane condition for the upper symbol. The upper constructions are given in
[](#sec-spr-upper-scalar) and [](#sec-spr-upper-transport). The half-stage constructions are
those of [](#sec-fractional-dynamical-lengths-af), and the successor-ordinal realisations those
of [](#sec-dynamical-spectra-af).

The distinction between the general and unital realisation problems
is visible in the constructions. The diagonal pairs of
{prf:ref}`prop-spr-diagonal-successor-form` and the finite pairs
realised by $M_n$ are unital; the off-diagonal and limit-rank direct
sums used for the general classification need not be. The constructions
also do not determine every rank profile $(r(A),\ell_P(A),p(A))$.

% history

The two spectral ranks, whose history is told in [](#sec-spectral-ranks), and their joint
classification with the automorphism length are due to LogicArtificialis. The classification,
with the rest of this page, is from a preprint of 2026, posted on Zenodo
{cite:p}`LupiniSpectralRanks2026`. Its Lemmas
5.5, 10.1, and 10.15 (Lemmas 5.5, 10.1, and 10.15 of {cite}`LupiniSpectralRanks2026`) are
{prf:ref}`lem-dlc-inc-lem-graph-geometry`, {prf:ref}`lem-afs-fsigmatest`, and
{prf:ref}`lem-afs-limref-hyperplane`. The preprint has not been refereed.

The automorphism length rests on the theory of Polish subgroups. Solecki attached in 1999 a
transfinite sequence of approximations to every Polish subgroup (Theorem 2.1 and Lemma 2.3 of
{cite}`Solecki1999`), and Lupini related it to the Borel classes of the subgroups (Sections 4
and 5 of {cite}`LupiniJEMS2026`). The scale of lengths is that of a preprint of
LogicArtificialis on derivation length (Section 2 of {cite}`LupiniDerivationLength2026`); for
its elements and their order see Sections 2.1–2.3, Definition 2.2, and Theorem 2.3 of
{cite}`LupiniDerivationLength2026`. The tests for its values rest on the classification of the
Borel classes, as corrected by Lupini (Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`).
The corrigendum also contains the criterion for Borel subgroups and the lifting of isomorphisms
(Proposition 6 and Corollary 4 of {cite}`LupiniCorrigendum2026`), the counterexample in which
two cosets are swapped (Example 5 of {cite}`LupiniCorrigendum2026`), and the exclusion of
{prf:ref}`lem-spr-ds-lem-cs` (Theorem 13, equation (19) of {cite}`LupiniCorrigendum2026`), which
uses a theorem of Hjorth, Kechris, and Louveau of 1998 on the actions of the symmetric group
(Theorem 4.1(ii) of {cite}`HKL1998`). The forests of [](#sec-spr-homogeneous) are those of the
article on Polish subgroups (Section 8, pp. 2213 and 2218–2219 of {cite}`LupiniJEMS2026`), where
their stages are computed (Proposition 8.7 and Theorems 8.11–8.12 of {cite}`LupiniJEMS2026`).
The corrigendum corrects the statements (Section 4.1 of {cite}`LupiniCorrigendum2026`): Theorem
8.11 needs a nontrivial base group, and the subscripts $1+\lambda$ in Theorem 8.12(3) must be
$1+\lambda+n$.

For algebras with continuous trace the text relies on the work of Raeburn and Rosenberg of 1988,
who proved that the inner automorphisms are closed when the spectrum is compact (Theorem 0.8 of
{cite}`RaeburnRosenberg1988`), with Theorem 0.5(b) and Lemma 0.3 of {cite}`RaeburnRosenberg1988`
for the second cohomology group and Remark 0.9 of {cite}`RaeburnRosenberg1988` for the algebra
of {prf:ref}`ex-spr-stable-half`. The reduction in {prf:ref}`thm-spr-ct-thm-ct` is adapted from
the work in preparation of Bergfalk, Lupini, and Panagiotopoulos on stable algebras (Theorem
6.11, draft of 2 September 2026 of {cite}`BergfalkLupiniPanagiotopoulos2026`). An earlier draft
notes that stabilisation reflects innerness (Section 8.3, draft of 4 August 2026 of
{cite}`BergfalkLupiniPanagiotopoulos2026`) and states that the automorphisms of a separable
algebra with continuous trace are classifiable by countable structures up to inner equivalence
(Theorem 8.4, draft of 4 August 2026 of {cite}`BergfalkLupiniPanagiotopoulos2026`). Two
assertions in these sources are corrected here. The preprint on derivation length says that the
inner automorphisms of such an algebra can have the exact class $D(\boldsymbol\Pi^0_2)$
(Corollary 8.5 of {cite}`LupiniDerivationLength2026`), which {prf:ref}`thm-spr-ct-thm-ct`
excludes; the draft excludes the length $\tfrac12$ for stable algebras (Theorem 8.5, draft of 4
August 2026 of {cite}`BergfalkLupiniPanagiotopoulos2026`), which {prf:ref}`ex-spr-stable-half`
realises. Lupini asked in 2014 whether the automorphisms of a C*-algebra can be classifiable by
countable structures without being concretely classifiable, up to unitary equivalence (Question
7.1 of {cite}`Lupini2014`). {prf:ref}`thm-la-spr-homogeneous`(2) answers this positively. The
preprint on the spectral ranks remarks that the stable example with the comparison of the three
authors already does so (Section 1.4 of {cite}`LupiniSpectralRanks2026`), and the draft has an example with
irreducible representations of dimension two (Proposition 7.13, draft of 4 August 2026 of
{cite}`BergfalkLupiniPanagiotopoulos2026`).

The scalar problems have a longer history. Sums of two algebras of continuous functions were
studied by Marshall and O'Farrell, whose paper of 1979 contains a distance formula of the kind
of {prf:ref}`lem-spr-st-unweighted` (Section 4, Lemma 1, p. 208 of
{cite}`MarshallOFarrell1979`). Sproston and Strauss were led to such sums in 1992 by derivations
of C*-algebras (Theorem 1, Remark 2, and Appendix of {cite}`SprostonStrauss1992`), and Somerset
described in 2000 by a quotient of such a sum the derivations of $2$-subhomogeneous algebras
(Lemma 2.2 and Proposition 2.3 of {cite}`Somerset2000`). The transfinite form for incidence
relations is from a preprint of LogicArtificialis on Cartan pairs (Sections 5.1–5.4 of
{cite}`LupiniCartanLength2026`), whose obstruction for Banach denominators (Lemma 5.2 and
Theorem 5.3 of {cite}`LupiniCartanLength2026`) is extended here; the graph obstruction, the path
gauge, and the relation tower are Theorem 5.5, Lemma 5.7, Proposition 5.8, and Corollary 5.9 of
{cite}`LupiniCartanLength2026`. The topometric forms of the theorems of Urysohn and Tietze are
due to Ben Yaacov (Theorems 1.6 and 1.9 of {cite}`BenYaacov2013`). The unital scalar models are
in Section 9 of {cite}`LupiniDerivationLength2026` and Sections 3–7 of
{cite}`LupiniPrimitive2026`. The suspension and the product over a limit ordinal are from a
further preprint of LogicArtificialis (Sections 8–9 of {cite}`LupiniAFSpectra2026`), and so are
the boundary algebra (Section 5.1, equation (20), and Lemma 5.1 of {cite}`LupiniAFSpectra2026`),
its polarisation (Section 5.3 of {cite}`LupiniAFSpectra2026`) and the unital realisations
(Theorems 1.3 and 5.11 and Corollary 5.8 of {cite}`LupiniAFSpectra2026`). For bounded cocycles
see Theorem 14.11, pp. 135–136 of {cite}`GottschalkHedlund1955` and Theorem 1.2, p. 120 of
{cite}`Renault2012`, and for the continuity of Čech cohomology (Chapter X, Theorem 3.1 of
{cite}`EilenbergSteenrod1952`). These preprints have not been refereed.

Kadison, Lance, and Ringrose compared inner derivations and inner automorphisms in 1967 (Theorems
4.3 and 5.3 of {cite}`KadisonLanceRingrose1967`). The comparison of the two lengths is Theorem
9.29 of {cite}`LupiniDerivationLength2026`; for the space of derivations modulo inner ones see
Remark 6.1, Lemma 6.2, and Definition 6.3 of {cite}`LupiniDerivationLength2026`. An earlier
version on arXiv uses a coarser scale, without the lower fractional symbols (Theorem 9.15 and
Corollary 9.16 of {cite}`LupiniDerivationLengthArXiv2026`). The case of length zero combines the
theorem of Akemann and Pedersen on algebras with only inner derivations (Theorem 3.9 and
Corollary 3.10 of {cite}`AkemannPedersen1979`), Sproston's theorem on homogeneous algebras
(Theorem 1 of {cite}`Sproston1976`), and the theorem of Phillips that closed inner automorphisms
force continuous trace (Theorem 3.1 of {cite}`Phillips1987`).

Fell proved in 1961 that homogeneous algebras have continuous trace (Theorem 4.3 of
{cite}`Fell1961`). The facts on multipliers, derivations, and automorphisms are in the book of
Pedersen: the extension of surjections to the multiplier algebras (Proposition 3.12.10 of
{cite}`Pedersen2018`), the continuity of the norm functions when the primitive ideal space is
Hausdorff (4.4.5 of {cite}`Pedersen2018`), the implementation of derivations in the enveloping
von Neumann algebra (Theorem 8.6.5 of {cite}`Pedersen2018`), and the logarithms of automorphisms
close to the identity (Theorem 8.7.7 of {cite}`Pedersen2018`). Those on Polish groups are in
Theorem 12.17 of {cite}`Kechris1995`.
