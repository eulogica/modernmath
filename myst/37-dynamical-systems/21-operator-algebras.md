(sec-operator-algebras)=
# Automorphism groups of C*-algebras

Automorphism groups of separable C*-algebras, with the point-norm topology
($\alpha_i\to\alpha$ if and only if $\alpha_i(a)\to\alpha(a)$ in norm for
every $a$), are Polish groups. For Kirchberg algebras and AF algebras their
universal minimal flows reduce to classification invariants, because a large
normal subgroup of approximately inner automorphisms is extremely amenable
and can be divided out ({prf:ref}`prop-ea-normal`). A *Kirchberg
algebra* is a non-zero separable, simple, nuclear, purely infinite C*-algebra
(see {prf:ref}`def-nuclear` and {prf:ref}`def-purely-infinite`). The
results in this section are taken from preprints of Lupini posted on
Zenodo {cite}`LupiniCuntz2026,LupiniStable2026,LupiniUnital2026`; they have
not been refereed.

(sec-pw-operator)=
## Unitary groups with the weak topology

The universal minimal flows of the unitary groups of injective von Neumann algebras,
with the strong topology, and of separable nuclear C*-algebras, with the weak
topology, are products of the unitary groups of their finite-dimensional summands.
The results of this subsection are from a preprint of Lupini posted on Zenodo
{cite}`LupiniPointwise2026`, which has not been refereed.

The decomposition of these unitary groups as a compact group times an extremely
amenable group is due to Giordano and Pestov (Corollary 3.6 of {cite}`GiordanoPestov2002`),
with a fuller proof in {cite}`GiordanoPestov2007`; the compact factor can be
identified explicitly. Let $N$
be an injective von Neumann algebra and let
$\{z_i:i\in I_{\mathrm{fd}}(N)\}$ be the family of minimal central
projections for which $z_iN$ is finite-dimensional. Write
$z_iN\cong M_{n_i}(\mathbb C)$ and put

$$
\mathcal C_N=\prod_{i\in I_{\mathrm{fd}}(N)}\mathrm U(n_i).
$$

:::{prf:theorem} Theorem 5.16 of {cite}`LupiniPointwise2026`
:label: thm-pw-injective-vn-umf

For the $s(N,N_{\ast})$-topology,

$$
M(\mathrm U(N)_{\mathrm s})\cong\mathcal C_N.
$$

Thus $\mathrm U(N)_{\mathrm s}$ is extremely amenable precisely when $N$ has no
nonzero finite-dimensional factor summand.
:::

:::{prf:proof}
Let $z=\sum_{i\in I_{\mathrm{fd}}(N)}z_i$. The central decomposition

$$
N=zN\oplus(1-z)N
$$

gives a topological direct product decomposition of the strong-topological
unitary group. The first factor is the compact group $\mathcal C_N$.
Giordano and Pestov's proof of Theorem 3.3 of {cite}`GiordanoPestov2007` shows that the unitary
group of the complementary summand is extremely amenable: the nonatomic
finite type-I, finite continuous, and properly infinite injective parts are
handled in their Proposition 3.4, Proposition 3.7, and Corollary 3.6,
respectively. {prf:ref}`prop-ea-normal` gives the formula.
:::

For example, if

$$
N=L^\infty(Y,\mu)\,\overline\otimes\,M_n(\mathbb C),
$$

then $\mathrm U(N)_{\mathrm s}=L^0(Y,\mu;\mathrm U(n))$, where $A_\mu$ is the set of atoms of $\mu$,
Lemma 3.2 of {cite}`GiordanoPestov2007`, and {prf:ref}`thm-pw-injective-vn-umf` recovers

$$
M(\mathrm U(N)_{\mathrm s})\cong\mathrm U(n)^{A_\mu}.
$$

{prf:ref}`thm-pw-injective-vn-umf` also gives a formula directly at the $C^*$-algebra
level. For a unital $C^*$-algebra $A$, let
$\widehat A_{\mathrm{fd}}$ be the set of unitary-equivalence classes of
finite-dimensional irreducible representations, and choose a representative
$\pi:A\to\mathcal B(H_\pi)$ in each class.

:::{prf:lemma} Lemma 5.17 of {cite}`LupiniPointwise2026`
:label: lem-pw-finite-dimensional-envelope-summands

Let $A$ be a unital $C^*$-algebra. The finite-dimensional factor summands
of its universal von Neumann envelope $A^{**}$ are in canonical bijection
with $\widehat A_{\mathrm{fd}}$. If $z_{\mathrm{fd}}$ is their central
sum, then

$$
 z_{\mathrm{fd}}A^{**}
 \cong
 \bigoplus_{[\pi]\in\widehat A_{\mathrm{fd}}}^{\ell^\infty}
 \mathcal B(H_\pi),
\qquad
 \mathrm U(z_{\mathrm{fd}}A^{**})_{\mathrm s}
 \cong
 \prod_{[\pi]\in\widehat A_{\mathrm{fd}}}\mathrm U(H_\pi),
$$

where the last group has the product topology.
:::

:::{prf:proof}
A finite-dimensional irreducible representation $\pi$ has a normal
surjective extension
$\widetilde\pi:A^{**}\to\mathcal B(H_\pi)$. Its kernel is a weak-star
closed ideal, hence has the form $(1-z_\pi)A^{**}$ for a central projection
$z_\pi$, and
$z_\pi A^{**}\cong\mathcal B(H_\pi)$. In particular, $z_\pi$ is a
minimal nonzero central projection. Hence two such central projections are
either orthogonal or equal. If two such central summands agree,
the corresponding finite-dimensional quotient representations differ by an
automorphism of a full matrix algebra and are therefore unitarily equivalent.
Thus inequivalent irreducible representations give orthogonal summands.

Conversely, restricting a finite-dimensional factor-summand representation of
$A^{**}$ to the weak-star dense copy of $A$ gives an irreducible
finite-dimensional representation: in finite dimension weak-star density is
norm density, so the image is the full matrix algebra. These two constructions
are inverse. The first displayed decomposition follows by taking the central
sum. The strong-topological unitary group of a von Neumann direct sum is the
product of the strong-topological unitary groups of its summands
(Lemma 3.1 of {cite}`GiordanoPestov2007`); on each finite-dimensional summand this is the usual
compact topology.
:::

:::{prf:theorem} Theorem 5.18 of {cite}`LupiniPointwise2026`
:label: thm-pw-nuclear-weak-umf

Let $A$ be a unital separable nuclear $C^*$-algebra. Equip
$\mathrm U(A)$ with the relative weak topology $\sigma(A,A^*)$. Then

$$
M(\mathrm U(A)_{\mathrm w})
 \cong
 \prod_{[\pi]\in\widehat A_{\mathrm{fd}}}\mathrm U(H_\pi),
$$

where $u\in\mathrm U(A)$ acts through the coordinates $\pi(u)$.
In particular, $\mathrm U(A)_{\mathrm w}$ is extremely amenable when
$A$ has no finite-dimensional irreducible representations.
:::

:::{prf:proof}
The two-sided completion of $\mathrm U(A)$ in the relative weak topology is
$\mathrm U(A^{**})$ with the $s(A^{**},A^*)$-topology; see the proof of
Theorem 3.8 of {cite}`GiordanoPestov2007`. Nuclearity makes $A^{**}$ injective. Its
finite-dimensional factor summands are indexed precisely by
$\widehat A_{\mathrm{fd}}$, by
{prf:ref}`lem-pw-finite-dimensional-envelope-summands`, and their unitary groups
form the displayed compact product. {prf:ref}`thm-pw-injective-vn-umf` computes the universal
minimal flow of the completion. Universal minimal flows are unchanged on
passing to the two-sided completion by Fact 2.3 of {cite}`BassoZucker2021`.
:::

:::{prf:remark}
:label: rem-lupini-nuclear

{prf:ref}`thm-pw-nuclear-weak-umf` makes explicit the compact factors in a
decomposition of Giordano and Pestov {cite}`GiordanoPestov2002,GiordanoPestov2007`.
:::

:::{prf:corollary} Corollary 5.19 of {cite}`LupiniPointwise2026`
:label: cor-pw-nuclear-weak-examples

Let $X$ be compact metrizable.

1. $M(\mathrm U(C(X))_{\mathrm w})\cong\mathbb T^X$.
2. If $A$ is unital, separable, nuclear, and has no finite-dimensional
   representations, then $M(\mathrm U(A)_{\mathrm w})$ is a point.
3. For the one-dimensional NCCW algebra in
   {prf:ref}`prop-pw-nccw-umf`,

   $$
   M(\mathrm U(A)_{\mathrm w})\cong\mathcal B_A.
   $$

   Thus $\mathcal B_A$ is the full universal minimal flow in both the
   pointwise and relative weak topologies, but remains only a known factor in the
   norm topology.
:::

:::{prf:proof}
The irreducible representations of $C(X)$ are its characters, indexed by
$X$. The second assertion is the empty-product case of
{prf:ref}`thm-pw-nuclear-weak-umf`. For a one-dimensional NCCW algebra, the
finite-dimensional irreducible representations consist of the interior fibre
representations together with the representations of the finite-dimensional
quotient $E$. Consequently, the product in
{prf:ref}`thm-pw-nuclear-weak-umf` is naturally
$\mathrm U(E)\times\mathrm U(F)^{(0,1)}$, which is isomorphic to
$\mathcal B_A$ by filling in the endpoint coordinates using
$\phi_{\mathrm U}$.
:::

There is a corresponding formula after dividing by scalar unitaries. Put

$$
 \operatorname{PU}(A)=\mathrm U(A)/(\mathbb T1_A),
 \qquad
 \mathcal Q_A=
 \prod_{[\pi]\in\widehat A_{\mathrm{fd}}}\mathrm U(H_\pi),
$$

and, when the product is nonempty, let

$$
 \Delta\mathbb T
 =\{(\lambda1_{H_\pi})_{[\pi]}:\lambda\in\mathbb T\}
 \leq\mathcal Q_A.
$$

For the empty product, $\mathcal Q_A/\Delta\mathbb T$ is understood to be a
point.

The following elementary completion fact is used below. If $G$ is a Hausdorff
topological group with two-sided completion $\widehat G$, and $C\leq G$
is compact and central, then the two-sided completion of $G/C$ is
$\widehat G/C$. Indeed, compactness makes $C$ closed in $\widehat G$;
the quotient uniformity on $G/C$ is the restriction of that on
$\widehat G/C$, and the image of $G/C$ is dense. This also shows that no
additional kernel appears when the scalar circle is removed.

:::{prf:theorem} Theorem 5.20 of {cite}`LupiniPointwise2026`
:label: thm-pw-projective-nuclear-weak-umf

Let $A$ be a unital separable nuclear $C^*$-algebra, and equip
$\operatorname{PU}(A)$ with the quotient of the relative weak topology on
$\mathrm U(A)$. Then

$$
 M(\operatorname{PU}(A)_{\mathrm w})
 \cong \mathcal Q_A/\Delta\mathbb T.
$$

The action is induced coordinatewise by the finite-dimensional irreducible
representations: the class of $u\in\mathrm U(A)$ sends the class of
$(v_\pi)_{[\pi]}$ to the class of
$(\pi(u)v_\pi)_{[\pi]}$.
:::

:::{prf:proof}
Let $z\in A^{**}$ be the sum of the finite-dimensional factor summands and
set

$$
 E_A=\mathrm U((1-z)A^{**}).
$$

The proof of {prf:ref}`thm-pw-nuclear-weak-umf` identifies the two-sided
completion of $\mathrm U(A)_{\mathrm w}$ with
$E_A\times\mathcal Q_A$, and {prf:ref}`thm-pw-injective-vn-umf` shows that
$E_A$ is extremely amenable. Since the scalar circle is compact and central,
the completion of $\operatorname{PU}(A)_{\mathrm w}$ is

$$
 (E_A\times\mathcal Q_A)/\Delta_A\mathbb T,
 \qquad
 \Delta_A\mathbb T
 =\{(\lambda1_{(1-z)A^{**}},
       (\lambda1_{H_\pi})_{[\pi]}):\lambda\in\mathbb T\}.
$$

If $\mathcal Q_A$ is nontrivial, projection onto the second coordinate
induces a quotient onto $\mathcal Q_A/\Delta\mathbb T$ whose kernel is
isomorphic to $E_A$. If $\mathcal Q_A$ is trivial, the completion is
$E_A/(\mathbb T1)$, which is extremely amenable because quotients of
extremely amenable groups are extremely amenable. Thus in either case the
displayed compact quotient has an extremely amenable closed normal kernel.
{prf:ref}`prop-ea-normal`, followed by invariance of the universal minimal
flow under two-sided completion (Fact 2.3 of {cite}`BassoZucker2021`), proves the formula.
:::

:::{prf:corollary} Corollary 5.21 of {cite}`LupiniPointwise2026`
:label: cor-pw-projective-nuclear-weak-examples

Let $X$ be compact metrizable.

1.

   $$
    M(\operatorname{PU}(C(X))_{\mathrm w})
    \cong\mathbb T^X/\Delta\mathbb T.
   $$
2. If $A$ is unital, separable, nuclear, and has no finite-dimensional
   irreducible representations, then $\operatorname{PU}(A)_{\mathrm w}$ is
   extremely amenable.
3. For the one-dimensional NCCW algebra in
   {prf:ref}`prop-pw-nccw-umf`,

   $$
    M(\operatorname{PU}(A)_{\mathrm w})
    \cong\mathcal B_A/\Delta\mathbb T.
   $$
:::

:::{prf:proof}
For $C(X)$, the finite-dimensional irreducible representations are the
characters indexed by $X$. The second assertion is the empty-product case of
{prf:ref}`thm-pw-projective-nuclear-weak-umf`. The identification
$\mathcal Q_A\cong\mathcal B_A$ in the proof of
{prf:ref}`cor-pw-nuclear-weak-examples` intertwines the two diagonal scalar
circles, which gives the last formula.
:::

The projective unitary formula of {prf:ref}`thm-pw-projective-nuclear-weak-umf` is a
consequence of the completion argument above. For $A=M_n(\mathbb C)$,
the formula reduces, as it should, to the compact group
$\operatorname{PU}(n)=\mathrm U(n)/\mathbb T$.

(sec-cu-prelim)=
## Dynamical and operator-algebraic preliminaries

This subsection and the six that follow prove {prf:ref}`thm-lupini-cuntz`
and {prf:ref}`thm-cu-finite-main`, following the preprint of Lupini {cite}`LupiniCuntz2026` in its
version of 12 September 2026, which has not been refereed. Citations of the companion
preprints point to the entries where the cited statement is proved.

### Topologies and compact actions

All compact spaces are nonempty Hausdorff spaces and all group actions are
jointly continuous. The group $\mathrm{Aut}(B)$ of a separable C*-algebra
is Polish in the point-norm topology. Norm unitary groups and their compact
central quotients are Polish SIN groups. Multiplier unitary groups, when
used, carry the strict topology. These conventions are not interchangeable.

A group is amenable if it has a left-invariant mean on $\mathrm{RUCB}(G)$,
the bounded right-uniformly continuous functions. Equivalently, every
compact action admits an invariant regular probability. A group is extremely
amenable if every compact action has a fixed point.

:::{prf:definition} Definition 2.1 of {cite}`LupiniCuntz2026`
:label: def-cu-definition-1

We call a group *whirly* if every invariant regular probability in
every compact action has support contained in the fixed-point set.
:::

We use this fixed-support formulation throughout. Whirliness does not assert
existence of invariant probabilities. A whirly amenable group is extremely
amenable. The term is used here for a property of a topological group and
its compact actions; it is an analogue, not a special case, of the
measure-theoretic whirliness of Glasner–Tsirelson–Weiss {cite}`GlasnerTsirelsonWeiss2005` for
measure-preserving actions.

:::{prf:lemma} Lemma 2.2 of {cite}`LupiniCuntz2026`
:label: lem-cu-permanence

Extreme amenability passes through continuous
homomorphisms with dense image, through finite products, and through groups
with a dense directed union of extremely amenable subgroups. Whirliness
passes through continuous dense homomorphisms and through groups
topologically generated by continuous images of whirly groups.
:::

:::{prf:proof}
Pull back an action along the homomorphism. A point fixed by its image is
fixed by its closure. For products, first take the fixed points of one
factor and then of the other. For a directed union, the closed fixed-point
sets have the finite intersection property. For the whirly statements, apply
the same argument to the closed support of an invariant probability: this
one set is fixed by every generating image and hence by its generated
closure.
:::

:::{prf:lemma} Lemma 2.3 of {cite}`LupiniCuntz2026`
:label: lem-cu-kernel

Let $q:G\to Q$ be a continuous open surjective
homomorphism with extremely amenable kernel. Then $M(G)\cong q^*M(Q)$. For a
compact group $C$ and any topological group $L$,

$$
M(C\times L)\cong C\times M(L).
$$
:::

:::{prf:proof}
In a minimal $G$-flow, the kernel has a nonempty closed fixed-point set.
Normality makes it $G$-invariant, so it is the entire flow. The action
descends continuously through the open quotient. This identifies minimal
flows and their factor maps. For the second assertion, in a minimal $C\times
L$-flow $X$ choose an $L$-minimal subflow $Y$. The set $CY$ is compact and
invariant, hence equals $X$. An $L$-factor map $f:M(L)\to Y$ gives the
factor map $(c,x)\mapsto cf(x)$. The displayed product is minimal under its
independent actions.
:::

:::{prf:lemma} Homogeneous completion, Lemma 2.4 of {cite}`LupiniCuntz2026`
:label: lem-cu-completion-criterion

Let $G$ be a topological group and $H\leq G$
a closed, extremely amenable, co-precompact subgroup. Let $\widehat{G/H}$ be
the completion of $G/H$ in the quotient right uniformity. If $\widehat{G/H}$
is a minimal $G$-flow, then $M(G)\cong\widehat{G/H}$.
:::

:::{prf:proof}
Let $X$ be a compact minimal $G$-flow and choose an $H$-fixed point $x\in X$. Joint continuity of the action, uniformly over the compact space $X$,
makes $g\mapsto gx$ right-uniformly continuous; it is constant on left
cosets of $H$, so it descends to a uniformly continuous map $G/H\to X$ and
extends to $\widehat{G/H}$. The extension is equivariant, and its image is a
nonempty closed invariant subset of $X$, hence all of $X$. Thus $\widehat{G/H}$ factors onto every minimal flow; being minimal itself, it is the
universal one.
:::

The converse direction is the substantial one and is due to Melleray–Nguyen
Van Thé–Tsankov: a Polish group whose universal minimal flow is
metrizable with a $G_\delta$ orbit admits such a subgroup (Theorem 1.2 of {cite}`MNT2016`).

### Norm transport and finite means

For a bounded metric $d$, write

$$
\mathsf{W}_1^d(\mu,\nu)= \inf_{\gamma\in\mathrm{Cpl}(\mu,\nu)} \int
d(x,y)\,d\gamma(x,y).
$$

We omit $d$ when it is the operator-norm metric.

:::{prf:lemma} Lemma 2.5 of {cite}`LupiniCuntz2026`
:label: lem-cu-transport

Let $G$ have a bounded compatible bi-invariant metric $d$. Suppose that for every finite $E\subset G$ and $\varepsilon>0$ there is
a finitely supported probability $\mu$ with

$$
\max_{u\in E}\mathsf{W}_1^d(\mu,(R_u)_*\mu)<\varepsilon, \qquad R_u(x)=xu.
$$

Then $G$ is amenable. A compactly supported law with this property may be
replaced by an equal-weight finite law, at arbitrarily small additional
error. For equal-weight laws, permutation couplings attain the minimum
transport cost.
:::

:::{prf:proof}
For a bounded $L$-Lipschitz function $f$, a coupling gives

$$
\left|\int f(xu)\,d\mu(x)-\int f(x)\,d\mu(x)\right| \leq L\mathsf{W}_1^d(\mu,(R_u)_*\mu).
$$

Take a weak-* cluster point of the averaging functionals as $E$ increases
and the error decreases. Bounded Lipschitz functions are uniformly dense in
the bounded uniformly continuous functions on a metric space (apply infimal
convolution to real and imaginary parts). Thus the cluster point is a
right-invariant mean on that algebra. Inversion converts it to a
left-invariant mean; the two uniformities agree by bi-invariance.

For compact support, push the law to a finite $\delta$-net and then
approximate its weights by rationals. The transport error of this
replacement tends to zero. Right translations are isometries, so replacing a
law within transport distance $\tau$ increases each invariance error by at
most $2\tau$. Rational weights give equal weights after repetition. The
coupling polytope for two equal-weight labelled laws is the polytope of
doubly stochastic matrices. Its extreme points are permutation matrices,
which proves the last assertion.
:::

The full equivalence with finite matching criteria is due to Schneider–Thom
{cite}`SchneiderThom2018`. The elementary implication above is the one needed in the
construction.

### Two CP tools

We use the following consequences of {cite}`KirchbergPhillips2000`.

:::{prf:lemma} Finite-target CP repair, Lemma 2.6 of {cite}`LupiniCuntz2026`
:label: lem-cu-repair

Let $\mathcal{S}$ be an operator system in a unital C*-algebra $B$, let $F$ be a finite-dimensional C*-algebra, and let $L:\mathcal{S}\to F$ be unital, selfadjoint, and completely bounded. There is a
UCP map $T:B\to F$ such that

$$
\left\|T|_{\mathcal{S}}-L\right\|_{\mathrm{cb}}\leq\left\|L\right\|_{\mathrm{cb}}-1.
$$
:::

:::{prf:proof}
Represent $F$ faithfully and unitally as a block-diagonal subalgebra of $M_d$. Apply Lemma 1.6 of {cite}`KirchbergPhillips2000` with target $B(\mathbb{C}^d)=M_d$, and compose
with the UCP block-diagonal conditional expectation onto $F$.
:::

:::{prf:lemma} Two-way CP comparison, Lemma 2.7 of {cite}`LupiniCuntz2026`
:label: lem-cu-kp

Let $B_0,B_1$ be separable exact unital C*-algebras, with
unitaries $x_{ij}\in B_i$, $1\leq j\leq m$, and faithful unital embeddings $\iota_i:B_i\to\mathcal{O}_2$. If there are UCP maps $T_i:B_i\to\mathcal{O}_2$
satisfying

$$
\left\|T_0(x_{0j})-\iota_1(x_{1j})\right\|\leq\eta,\qquad
\left\|T_1(x_{1j})-\iota_0(x_{0j})\right\|\leq\eta,
$$

then for every $\tau>0$ there is $z\in U(\mathcal{O}_2)$ such that

$$
\max_j\left\|z\iota_0(x_{0j})z^*-\iota_1(x_{1j})\right\| <11\sqrt\eta+\tau.
$$

The listed unitaries need not generate $B_0$ or $B_1$.
:::

:::{prf:proof}
Apply Proposition 1.13 of {cite}`KirchbergPhillipsFields2000` to the discrete two-point continuous
field with fibers $B_0,B_1$, section algebra $B_0\oplus B_1$, and unitary
sections $(x_{0j},x_{1j})$. A two-point discrete space is compact metric,
and exactness of the section algebra is immediate from that of its fibers,
so the hypotheses of Lemma 1.10 of {cite}`KirchbergPhillipsFields2000` hold. The directed
comparison quantity $\rho_0$ of Proposition 1.11 of {cite}`KirchbergPhillipsFields2000` is an
infimum over unital completely positive maps and, by part (1) of that
proposition, does not depend on the choice of the injective unital
homomorphisms; the maps $T_0,T_1$ therefore bound both of its values by $\eta$. The conclusion of Proposition 1.13 of {cite}`KirchbergPhillipsFields2000` bounds an
infimum over $z\in U(\mathcal{O}_2)$ by $11\sqrt\eta$, whence the
arbitrarily small $\tau$. The proposition is stated for arbitrary continuous
unitary sections and imposes no generating assumption on them. The exponent $1/2$ cannot be improved (Remark 3.11 of {cite}`KirchbergPhillipsFields2000`).
:::

We also use the embedding and uniqueness theorems of {cite}`KirchbergPhillips2000`: every
separable exact unital algebra embeds unitally in $\mathcal{O}_2$, and any
two such embeddings are approximately unitarily equivalent. All the
assertions with ambient target $\mathcal{O}_2$ also hold in a matrix algebra
over $\mathcal{O}_2$, since $M_k(\mathcal{O}_2)\cong\mathcal{O}_2$. {prf:ref}`lem-cu-repair`, however, is used with finite-dimensional target; no
CP-extension property of $\mathcal{O}_2$ is being assumed.

(sec-cu-boundary)=
## Boundary factorizations and a complete inverse estimate

Let $\Gamma=\mathbb{F}_2=\langle g_1,g_2\rangle$, let $X=\partial\Gamma$ be
its boundary of infinite reduced words, and put

$$
\mathcal{E}=C(X)\rtimes_r\Gamma.
$$

Write $\lambda_g$ for the canonical unitary and $\alpha_g(f)(\xi)=f(g^{-1}\xi)$. The boundary crossed-product description is classical; see, for
example, Robertson's preprint *Boundary crossed products from the free group* (1990), as cited in {cite}`LupiniCuntz2026`. We give the approximation maps explicitly,
including a proof of the nuclearity needed below.

### Prefix averages

For $n\geq1$, set $S_n=\{x\in\Gamma:|x|<n\}$ and $r=|S_n|$. Define $m_x\in
C(X)$ by setting $m_x(\xi)=1/n$ if $x$ is one of the first $n$ vertices of
the ray from $1$ to $\xi$, and zero otherwise. The identity vertex is
included. These are locally constant functions and

$$
\sum_{x\in S_n}m_x=1,\qquad 0\leq m_x\leq 1/n.
$$ (eq-cu-prefix)

Define a column over $\mathcal{E}$ by

$$
a=(a_x)_{x\in S_n},\qquad a_x=\lambda_x^*\sqrt{m_x}.
$$

Thus $a^*a=1$. Compression of the regular representation on the Hilbert $C(X)$-module $\ell^2(\Gamma,C(X))$ gives a UCP map

$$
\theta_n:\mathcal{E}\longrightarrow M_r(C(X)),\qquad
\theta_n(f\lambda_h)_{x,y} =\mathbf{1}_{\{x=hy\}}\alpha_{x^{-1}}(f).
$$

The return map $Y\mapsto a^*Ya$ is also UCP.

:::{prf:lemma} Lemma 3.1 of {cite}`LupiniCuntz2026`
:label: lem-cu-boundary-recovery

For $f\in C(X)$ and $h\in\Gamma$,

$$
a^*\theta_n(f\lambda_h)a=fc_{n,h}\lambda_h,\qquad c_{n,h}=\sum_x\sqrt{m_x\alpha_h(m_{h^{-1}x})},
$$

where missing indices have coefficient zero. Moreover,

$$
0\leq c_{n,h}\leq1,\qquad \left\|1-c_{n,h}\right\|\leq\min\{|h|/n,1\}.
$$

Consequently $a^*\theta_n(y)a\to y$ in norm for every $y\in\mathcal{E}$. The
algebra $\mathcal{E}$ is separable, unital and nuclear.
:::

:::{prf:proof}
Matrix multiplication and the covariance relation give the displayed
formula. At $\xi$, the function $c_{n,h}$ is $1/n$ times the size of the
intersection of the first $n$ vertices of the rays from $1$ and from $h$
toward $\xi$. In a tree their common terminal ray starts after at most $|h|$
vertices have been lost from either initial segment. The intersection
therefore has at least $\max\{n-|h|,0\}$ vertices. The upper bound also
follows from Cauchy–Schwarz and {eq}`eq-cu-prefix`. Norm convergence follows
on the algebraic crossed product, and then on $\mathcal{E}$ by contractivity.

For a finite set of inputs and a fixed $n$, a sufficiently fine finite
clopen partition of $X$ gives a finite-dimensional subalgebra $B_n\subset
C(X)$ and a UCP map $J_n:M_r(C(X))\to M_r(B_n)$ approximating their images
under $\theta_n$. Namely, evaluate at one point of each partition atom and
extend constantly on that atom. The maps

$$
\mathcal{E}\xrightarrow{J_n\theta_n}M_r(B_n) \xrightarrow{Y\mapsto a^*Ya}\mathcal{E }
$$

give finite-dimensional completely positive approximations to the identity.
This proves nuclearity. Separability and unitality follow from the
construction.
:::

:::{figure} ../../figures/tree-rays.svg
:name: fig-tree-rays
:figclass: enc-figure
:alt: Rays toward a boundary point of the tree of the free group, from 1 and from h, and the vertices their first n vertices share
:width: 100%

{prf:ref}`lem-cu-boundary-recovery` at a boundary point $\xi$ of the tree of $\mathbb{F}_2$, for $n=6$ and $|h|=3$: the first $n$ vertices of the rays from $1$ and from $h$ toward $\xi$ share $4$ vertices, at least $n-|h|$. Hence $c_{n,h}(\xi)=4/6\geq1-|h|/n$. (Illustration added for the encyclopaedia.)
:::

We will use embeddings in both directions between $\mathcal{E}$ and $\mathcal{O}_2$. The embedding $\mathcal{E}\hookrightarrow\mathcal{O}_2$
follows from Kirchberg–Phillips {cite}`KirchbergPhillips2000`. The other one has a simple
formula. Let $P_x$, for $x=g_1,g_1^{-1},g_2,g_2^{-1}$, be the first-letter
projections, and set $S_x=\lambda_x(1-P_{x^{-1}})$. Then

$$
S_x^*S_x=1-P_{x^{-1}},\qquad S_xS_x^*=P_x.
$$

The elements

$$
t_1=S_{g_1}+P_{g_1^{-1}},\qquad t_2=S_{g_2}+P_{g_2^{-1}}
$$ (eq-cu-cuntz-boundary)

are isometries. Their final projections are $P_{g_1}+P_{g_1^{-1}}$ and $P_{g_2}+P_{g_2^{-1}}$, respectively, and add to $1$. The cross terms vanish
because the initial and final pieces are orthogonal. Thus {eq}`eq-cu-cuntz-boundary` determines a unital embedding $j:\mathcal{O}_2\hookrightarrow\mathcal{E}$, injective by simplicity.

### Dilations and complementary unitaries

Fix arbitrary $u_1,\ldots,u_m\in U(\mathcal{E})$. Choose the preceding
clopen approximations so that

$$
t_{n,j}=J_n\theta_n(u_j^*),\qquad
\epsilon_n=\max_j\left\|a^*t_{n,j}a-u_j^*\right\|\longrightarrow0.
$$

Each $t_{n,j}$ is a contraction. Its Halmos dilation is

$$
Q_{n,j}^0=
\begin{pmatrix}
t_{n,j} & (1-t_{n,j}t_{n,j}^*)^{1/2} \\
(1-t_{n,j}^*t_{n,j})^{1/2} & -t_{n,j}^*\end{pmatrix}\in U(M_{2r}(B_n)).
$$

Put $b=(a,0)^t$. Then $b^*b=1$, and expansion of the square gives

$$
\left\|Q_{n,j}^0bu_j-b\right\|^2\leq2\epsilon_n.
$$ (eq-cu-column-error)

For $N=2r+1$, the matrix

$$
V=V_n=\begin{pmatrix}
b & 1-bb^* \\
0 & b^*\end{pmatrix}
\in U(M_N(\mathcal{E}))
$$

is unitary. Here its row blocks have sizes $2r,1$ and its column blocks have
sizes $1,2r$. In particular its first column is $\widetilde a=(b,0)^t$. Set

$$
Q_j=Q_{n,j}^0\oplus1,\quad U_j=\mathrm{diag}(u_j,1_{N-1}),\quad
R_j=V^*Q_jVU_j,\quad p=e_{11},\quad q=1-p.
$$

With $\delta_n=\sqrt{2\epsilon_n}$, equation {eq}`eq-cu-column-error` says $\left\|(R_j-1)p\right\|\leq\delta_n$.

:::{prf:lemma} Lemma 3.2 of {cite}`LupiniCuntz2026`
:label: lem-cu-polar

If $\delta_n<1$, then $d_j=qR_jq$ is invertible in the $q$-corner. Its polar unitary $c_j$ satisfies

$$
\left\|c_j-d_j\right\|\leq s_n:=1-\sqrt{1-\delta_n^2},\qquad
\left\|R_j-(p+c_j)\right\|\leq\beta_n:=\sqrt2\delta_n+s_n.
$$
:::

:::{prf:proof}
For any unitary $R$, the two operators $(R-1)p$ and $p(R-1)$ have the same
norm: the squares of these norms both equal $\left\|p(2-R-R^*)p\right\|$.
Thus both off-diagonal blocks of $R_j$ have norm at most $\delta_n$. It
follows that

$$
\left\|q-d_j^*d_j\right\|,\ \left\|q-d_jd_j^*\right\|\leq\delta_n^2.
$$

Functional calculus proves invertibility and the asserted polar bound.
Finally,

$$
R_j-(p+d_j)=(R_j-1)p+pR_jq.
$$

The two summands have orthogonal initial supports, and the norm of their sum
is at most the square root of the sum of their squared norms. Adding the
polar error proves the result.
:::

### The complete inverse

Consider the finite-dimensional unital algebra and its UCP compression

$$
F_n=M_{2r}(B_n)\oplus\mathbb{C}\subset M_N(C(X)),\qquad \Phi_n(Y)=qV^*YVq.
$$ (eq-cu-compression)

Its range is in $qM_N(\mathcal{E})q$, whose unit is $q$. Since $U_jq=q$,

$$
\Phi_n(Q_j)=d_j.
$$ (eq-cu-compression-tuple)

:::{prf:theorem} Complete inverse estimate, Theorem 3.3 of {cite}`LupiniCuntz2026`
:label: thm-cu-inverse

For $n>4$, the map $\Phi_n$ is injective and

$$
\left\|\Phi_n^{-1}:\Phi_n(F_n)\to F_n\right\|_{\mathrm{cb}} \leq
\gamma_n:=(1-2/\sqrt n)^{-1}.
$$

The estimate is independent of the clopen partition, $r$, and the matrix
amplification level.
:::

:::{prf:proof}
For $\xi\in X$, the regular covariant representation on $\ell^2(\Gamma)$ is

$$
\pi_\xi(f)\delta_h=f(h\xi)\delta_h,\qquad
\pi_\xi(\lambda_x)\delta_h=\delta_{xh}.
$$

Write $\Pi=\widetilde a\widetilde a^*$. Let $v\in\mathbb{C}^k\otimes\mathbb{C}^N$. The terms of $(1_k\otimes\widetilde a^*)(v\otimes\delta_h)$
corresponding to different $x\in S_n$ have different group coordinates $xh$.
Indeed $a_x^*=\sqrt{m_x}\lambda_x$. Each coefficient has modulus at most $n^{-1/2}$. Orthogonality and the fact that $\widetilde a$ is an isometry
imply

$$
\left\|(1_k\otimes\Pi)(v\otimes\delta_h)\right\| \leq
n^{-1/2}\left\|v\right\|.
$$ (eq-cu-small-projection)

Take $Y\in M_k(M_N(C(X)))$. Choose $\xi\in X$ and a unit vector $v$ with $\left\|Y(\xi)v\right\|=\left\|Y\right\|$; compactness of $X$ and finite
dimensionality permit this. Elements of the coefficient algebra preserve the
group coordinate, so

$$
\pi_\xi^{(kN)}(Y)(v\otimes\delta_1)=Y(\xi)v\otimes\delta_1.
$$

Suppressing matrix amplifications, put $e=1-\Pi$. The identity

$$
eYe-Y=-\Pi Y-eY\Pi
$$

and {eq}`eq-cu-small-projection`, applied to both $v$ and $Y(\xi)v$, give

$$
\left\|(eYe-Y)(v\otimes\delta_1)\right\| \leq 2n^{-1/2}\left\|Y\right\|.
$$

The norm in the crossed product dominates this represented norm. Therefore

$$
\left\|eYe\right\|\geq(1-2/\sqrt n)\left\|Y\right\|.
$$

Since $VqV^*=1-\Pi$, unitary conjugation identifies this compression with
the amplification of $\Phi_n$. Restriction to $M_k(F_n)$, for every $k$,
proves the theorem.
:::

The only input from the group is the pair of facts that the prefix weights
satisfy $m_x\leq1/n$ and that the translates $xh$, $x\in S_n$, are pairwise
distinct. Freeness enters exactly here: in the tree, the first $n$ vertices
of a ray are distinct group elements, so the column $\widetilde a$ spreads a
unit vector over $\left|S_n\right|$ orthogonal group coordinates with
weights $n^{-1/2}$. No other property of $\mathbb{F}_2$ is used.

The operator system $\Phi_n(F_n)$ has unit $q$, and its inverse map is
unital and selfadjoint. {prf:ref}`lem-cu-repair` therefore gives a UCP map

$$
\Psi_n:qM_N(\mathcal{E})q\longrightarrow F_n,\qquad \left\|\Psi_n\Phi_n-\mathrm{id}_{F_n}\right\|_{\mathrm{cb}}\leq\gamma_n-1.
$$

Combining this with {prf:ref}`lem-cu-polar` gives

$$
\left\|\Psi_n(c_j)-Q_j\right\|\leq s_n+\gamma_n-1.
$$ (eq-cu-reverse-comparison)

Thus the inverse estimate produces a reverse CP comparison for the actual
complementary tuple. It is stronger than CP approximation of the original
inputs alone.

(sec-cu-norm)=
## Simultaneous corrections and norm amenability

Let $D=\mathcal{O}_2\otimes\mathcal{K}$, and first suppose the inputs belong
to a copy of $\mathcal{E}$ in a corner $fDf\cong\mathcal{O}_2$. All matrices
from [](#sec-cu-boundary) are now taken over this corner. The
complementary corner

$$
C=qM_N(fDf)q\cong\mathcal{O}_2
$$

contains $c_1,\ldots,c_m$. Choose a unital embedding $\iota:F_n\to C$. To
apply {prf:ref}`lem-cu-kp`, take

$$
B_0=F_n,\qquad B_1=C^*(q,c_1,\ldots,c_m),
$$

embed them in $C\cong\mathcal{O}_2$ by $\iota$ and the inclusion, and use
the UCP maps $\Phi_n:B_0\to C$ and $\iota\Psi_n|_{B_1}:B_1\to C$. Equations {eq}`eq-cu-compression-tuple` and {eq}`eq-cu-reverse-comparison` compare the
tuples $(Q_j)$ and $(c_j)$ in both directions, with error at most

$$
\eta_n=s_n+\gamma_n-1\longrightarrow0.
$$

Both source algebras are separable and exact. {prf:ref}`lem-cu-kp` therefore
gives a unitary $z_n\in U(C)$ such that the representation

$$
\pi_n=\mathrm{Ad}(z_n)\circ\iota:F_n\to C
$$

satisfies, for any chosen sequence $\tau_n>0$ tending to zero,

$$
\max_j\left\|c_j-\pi_n(Q_j)\right\|<11\sqrt{\eta_n}+\tau_n.
$$ (eq-cu-one-representation)

In particular a single representation works for all inputs. It is defined on
$F_n$, irrespective of whether the chosen tuple generates that algebra.

:::{prf:proposition} Proposition 4.1 of {cite}`LupiniCuntz2026`
:label: prop-cu-haar-law

For each finite tuple of inputs in $U(\mathcal{E})$,
embedded in $fDf$, there are compactly supported probability laws on $U_1(D)$
whose norm transport costs under the corresponding normalised right
translations tend to zero.
:::

:::{prf:proof}
Let $K_n=U(F_n)$, with Haar probability. For $P\in K_n$, put

$$
\Theta_P=p+\pi_n(P)^*,\qquad w_P=PV_n\Theta_P.
$$

These are unitaries in $M_N(fDf)$, with the first expression written in the $p,q$ decomposition. Each $\Theta_P$ commutes with each $U_j=\mathrm{diag}(u_j,1_{N-1})$. Direct multiplication yields

$$
w_P^*w_{PQ_j}U_j=\Theta_P^*R_j\Theta_{PQ_j}.
$$ (eq-cu-relative)

If $R_j$ is replaced by $p+\pi_n(Q_j)$, the right side is the identity,
since its complementary block becomes

$$
\pi_n(P)\pi_n(Q_j)\pi_n(PQ_j)^*=q.
$$

Hence {prf:ref}`lem-cu-polar` and {eq}`eq-cu-one-representation` imply

$$
\sup_{P\in K_n}\max_j\left\|w_{PQ_j}U_j-w_P\right\| \leq\beta_n+11\sqrt{\eta_n}+\tau_n\longrightarrow0.
$$ (eq-cu-haar-bound)

Realise $M_N(fDf)$ as a finite matrix corner in $D$, with first diagonal
corner $f$. Extend its unitaries by the identity on the complement. Let $\mu_n$ be the push-forward of Haar probability under $P\mapsto w_P$. For
every $j$, the map

$$
P\longmapsto(w_P,w_{PQ_j}U_j)
$$

is a coupling of $\mu_n$ with its right translate by $U_j$. This uses right
invariance of Haar probability on the same compact group $K_n$. Equation {eq}`eq-cu-haar-bound` bounds the transport cost. The image is norm compact
because the parametrization is norm continuous.
:::

:::{prf:theorem} Theorem B of {cite}`LupiniCuntz2026`
:label: thm-cu-finite-main

For every finite tuple $u_1,\ldots,u_m\in U_1(D)$
and every $\varepsilon>0$, there are $w_1,\ldots,w_l\in U_1(D)$ and
permutations $\sigma_j$ of $\{1,\ldots,l\}$ such that

$$
\frac1l\sum_{a=1}^l \left\|w_{\sigma_j(a)}u_j-w_a\right\|<\varepsilon
\qquad(1\leq j\leq m).
$$

The witnessing unitaries $w_a$ can be supported on one finite matrix corner
of $D$, with the identity on its complement.
:::

:::{prf:proof}
We transfer {prf:ref}`prop-cu-haar-law` twice. First fix a finite
unitary tuple in a corner $fDf\cong\mathcal{O}_2$. Choose a unital embedding
$\mathcal{E}\hookrightarrow fDf$, and compose it with $j:\mathcal{O}_2\hookrightarrow\mathcal{E}$ from {eq}`eq-cu-cuntz-boundary`. This composite
embedding and an isomorphism $\mathcal{O}_2\to fDf$ are approximately
unitarily equivalent by Theorem 1.13 of {cite}`KirchbergPhillips2000`. Consequently the prescribed
tuple, after one common corner-unitary conjugation, is arbitrarily close to
a tuple in the chosen copy of $\mathcal{E}$. Apply {prf:ref}`prop-cu-haar-law` and conjugate the resulting law back. The conjugating corner
unitary, extended by $1-f$, belongs to $U_1(D)$. Conjugation is an isometry,
and changing a translating unitary by less than $t$ changes its transport
cost by at most $t$.

Second, let $u_1,\ldots,u_m\in U_1(D)$ be arbitrary. Let $f_l=1_{\mathcal{O}_2}\otimes p_l$, where $p_l$ are increasing finite-rank projections forming
an approximate identity of $\mathcal{K}$. Since $u_j-1\in D$,

$$
(1-f_l)+f_lu_jf_l\longrightarrow u_j
$$

in norm. For sufficiently large $l$, every compression $f_lu_jf_l$ is
invertible in $f_lDf_l$; its polar unitary, extended by $1-f_l$, still
converges to $u_j$. The corner $f_lDf_l\cong M_l(\mathcal{O}_2)\cong\mathcal{O}_2$ is of the kind already treated. Disjoint rank-$l$ blocks in $\mathcal{K}$ supply as many equivalent diagonal corners as the construction requires.
The first transfer, followed by this truncation, gives laws with arbitrarily
small costs for all prescribed inputs.

Finally apply {prf:ref}`lem-cu-transport`: compactly supported laws can be
approximated in norm transport by equal-weight finite laws. Right
translations are isometries, so an approximation within $t$ adds at most $2t$
to every cost. For equal-weight atomic laws, a minimum-cost coupling is a
permutation coupling by the doubly stochastic matrix theorem. All sampled
unitaries lie in the same finite corner used in the construction. This is
exactly the assertion of {prf:ref}`thm-cu-finite-main`.
:::

:::{prf:corollary} Corollary 4.2 of {cite}`LupiniCuntz2026`
:label: cor-cu-strong-diagonal

Let $D=\mathcal{O}_2\otimes\mathcal{K}$. For
every finite set $E\subset U(D^+)$ and every $\eta>0$, there are $z_1,\ldots,z_M\in U_1(D)$, supported on one finite matrix corner, such that

$$
\Delta=\frac1M\sum_{t=1}^M z_t^*\otimes z_t \in D^+\widehat\otimes_\pi D^+
$$

lies in $\mathrm{co}\{v^*\otimes v:v\in U_1(D)\}$ and satisfies

$$
m(\Delta)=1,\qquad \left\|\Delta\right\|_\pi\leq1,\qquad \mathrm{flip}(\Delta)=\Delta,\qquad \max_{g\in E}\left\|g\Delta-\Delta g\right\|_\pi<\eta,
$$

where $m(x\otimes y)=xy$ and the tensor product has its usual outer bimodule
actions. Consequently $D^+$ has a strong approximate diagonal with
finite-corner witnesses.
:::

:::{prf:proof}
Write every $g\in E$ as $g=\zeta_g u_g$, where $\zeta_g\in\mathbb{T}$ and $u_g\in U_1(D)$. Apply {prf:ref}`thm-cu-finite-main` to the finite tuple $(u_g^*)_{g\in E}$, with tolerance $\eta/2$. Thus there are $w_1,\ldots,w_l$,
supported on one finite corner, and permutations $\sigma_g$ such that

$$
\frac1l\sum_{b=1}^l \left\|w_{\sigma_g(b)}u_g^*-w_b\right\|<\frac\eta2.
$$

Index a new list, counting repetitions, by ordered pairs and put $z_{a,b}=w_a^*w_b$, so that $M=l^2$. It stays in the same corner and is
invariant under taking adjoints, since $z_{a,b}^*=z_{b,a}$. Hence the
element

$$
\Delta=\frac1{l^2}\sum_{a,b=1}^l z_{a,b}^*\otimes z_{a,b}
$$

is flip invariant; also $m(\Delta)=1$ and $\left\|\Delta\right\|_\pi\leq1$.

Fix $g\in E$, and reindex the sum by $\rho_g(a,b)=(a,\sigma_g(b))$. If

$$
e_{a,b}=\left\|z_{\rho_g(a,b)}u_g^*-z_{a,b}\right\|,
$$

then $e_{a,b}=\left\|w_{\sigma_g(b)}u_g^*-w_b\right\|$. The two factors in

$$
u_g z_{\rho_g(a,b)}^*\otimes z_{\rho_g(a,b)} \quad\hbox{and}\quad
z_{a,b}^*\otimes z_{a,b}u_g
$$

differ by at most $e_{a,b}$ each. The projective tensor estimate and the
displayed average therefore give

$$
\left\|u_g\Delta-\Delta u_g\right\|_\pi \leq\frac2{l^2}\sum_{a,b=1}^l
e_{a,b}<\eta.
$$

The scalar $\zeta_g$ does not change this bound. Every element of the unital
C*-algebra $D^+$ is a linear combination of four unitaries. Directing
these elements by finite subsets and decreasing $\eta$ therefore gives
centrality on all of $D^+$, and hence the asserted strong approximate
diagonal.
:::

:::{prf:remark}
:label: rem-cu-remark-1

The qualitative conclusion also follows from norm amenability through (Theorem 2.4 of {cite}`AlekseevSchmidtThom2025`). The construction above retains the quantitative
centrality bound and the common finite-corner support furnished by {prf:ref}`thm-cu-finite-main`.
:::

:::{prf:corollary} Corollary 4.4 of {cite}`LupiniCuntz2026`
:label: cor-cu-w-amenable

The norm group $U_1(\mathcal{O}_2\otimes\mathcal{K})$
is amenable.
:::

:::{prf:proof}
Apply the transport criterion in {prf:ref}`lem-cu-transport` to {prf:ref}`thm-cu-finite-main`.
:::

:::{prf:remark}
:label: rem-cu-remark-2

The corrections above take place in the full $\mathcal{O}_2$ tail corner.
They are not required to remain in the boundary coefficient algebra. This
freedom is essential: the argument uses Kirchberg–Phillips uniqueness after
the reverse CP map has been constructed. Neither a column averaging
statement alone nor independent corrections for individual generators would
establish the common-law assertion {eq}`eq-cu-haar-bound`.
:::

(sec-cu-stabilizers)=
## Extreme amenability and pure-state stabilisers

### Whirliness of stable identity components

We first record the concentration input in a form that also applies to the
general Kirchberg discussion.

:::{prf:lemma} Lemma 5.1 of {cite}`LupiniCuntz2026`
:label: lem-cu-stable-whirly

Let $B$ be a unital C*-algebra such that $B\otimes\mathcal{K}$ has real rank zero. The identity component $U_1(B\otimes \mathcal{K})_0$, with its norm topology, is whirly.
:::

:::{prf:proof}
The Hilbert–Schmidt unitary group

$$
U_2=\{u\in U(\ell^2):u-1\text{ is Hilbert--Schmidt}\}
$$

with its unnormalized Hilbert–Schmidt metric is a Lévy group (Example 2.15 of {cite}`GiordanoPestov2007`). Its invariant probabilities on compact flows are
supported on fixed points, by Theorem 1.1 and Remark 1.4 of {cite}`GlasnerTsirelsonWeiss2005`. The
inclusion into norm $U_1(\mathcal{K})$ is continuous and has dense image,
since finite-rank perturbations of the identity are dense. Thus norm $U_1(\mathcal{K})$ is whirly by {prf:ref}`lem-cu-permanence`.

Every nonzero projection $p\in B\otimes\mathcal{K}$ can be the first
diagonal matrix unit of a copy of $\mathcal{K}$ in $B\otimes\mathcal{K}$. To
see this, compress $p$ to a sufficiently large canonical finite corner and
use functional calculus to obtain a projection $p^{\prime }$ with $\left\|p-p^{\prime }\right\|<1$. A unitary in the unitisation conjugates $p^{\prime }$ to $p$. Infinitely many disjoint copies of the finite corner
give equivalent copies of $p^{\prime }$, and partial isometries between them
give matrix units. Conjugate these back; the resulting matrix units remain
in the ideal $B\otimes\mathcal{K}$, since a unitary of its unitisation
normalises that ideal. In particular the projection circle

$$
\{1+(z-1)p:z\in\mathbb{T}\}
$$

is contained in a copy of $U_1(\mathcal{K})$.

By real rank zero, every selfadjoint element of $B\otimes\mathcal{K}$ is a
norm limit of finite-spectrum selfadjoint elements. After zero spectral
projections are omitted, their exponentials are products of
projection-circle elements. Such exponentials generate $U_1(B\otimes\mathcal{K})_0$. If a compact action of this group has an invariant probability, its
support is fixed by each of the copies of $U_1(\mathcal{K})$, then by the
group they generate, and finally by its closure. This proves whirliness.
:::

:::{prf:theorem} Theorem 5.2 of {cite}`LupiniCuntz2026`
:label: thm-cu-w-ea

The norm group $W=U_1(\mathcal{O}_2\otimes\mathcal{K})$ is
extremely amenable.
:::

:::{prf:proof}
The algebra $\mathcal{O}_2\otimes\mathcal{K}$ has real rank zero, and its $K_1$-group vanishes (Theorem 1.2(ii) of {cite}`Zhang1992`), {cite}`Cuntz1981`. For this
stabilised algebra, stability identifies $W/W_0$ with $K_1(\mathcal{O}_2\otimes\mathcal{K})$ (8.1.1 of {cite}`Blackadar1998`), so $W=W_0$. {prf:ref}`lem-cu-stable-whirly` makes $W$ whirly. {prf:ref}`cor-cu-w-amenable`
supplies an invariant probability in every compact $W$-flow, and its
nonempty support consists of fixed points. Thus $W$ is extremely amenable.
:::

### The hereditary algebra of a pure state

Fix a pure state $\varphi$ on $A=\mathcal{O}_2$, with GNS triple $(\pi_\varphi,\mathcal{H}_\varphi,\xi_\varphi)$, and define

$$
D_\varphi=\{a\in A: \varphi(a^*a)=\varphi(aa^*)=0\}.
$$

This is the hereditary subalgebra with open support $1-p_\varphi$, where $p_\varphi$ is the minimal support projection of $\varphi$ in $A^{**}$.

:::{prf:lemma} Lemma 5.3 of {cite}`LupiniCuntz2026`
:label: lem-cu-hereditary

The algebra $D_\varphi$ is isomorphic to $\mathcal{O}_2\otimes\mathcal{K}$. Under its unitisation embedding in $A$,

$$
U_1(D_\varphi) =\{u\in U(A):\pi_\varphi(u)\xi_\varphi=\xi_\varphi\}.
$$
:::

:::{prf:proof}
The hereditary algebra is nonzero: otherwise its support would vanish and $1=p_\varphi$ would be minimal, forcing $A=\mathbb{C}$. It is full by
simplicity. It is nonunital, since a unit for it would equal $1-p_\varphi$
and would put the nonzero minimal projection $p_\varphi$ in $A$, impossible
in a purely infinite simple algebra. It is separable. Zhang's stability
theorem (Theorem 1.2(i) of {cite}`Zhang1992`) makes this nonunital hereditary algebra
stable, and Brown's full hereditary subalgebra theorem (Theorem 2.8 of {cite}`Brown1977`) identifies its stabilisation with $A\otimes\mathcal{K}$. Thus $D_\varphi\cong A\otimes\mathcal{K}$.

For a unitary $u$, the condition $\pi_\varphi(u)\xi_\varphi =\xi_\varphi$
implies the same condition for $u^*$. It is therefore equivalent to $u-1\in
D_\varphi$, directly from the definition.
:::

:::{prf:proposition} Proposition 5.4 of {cite}`LupiniCuntz2026`
:label: prop-cu-stabilizer-density

The group $H_\varphi=\mathrm{Aut}(A,\varphi)$
is a closed Polish subgroup of $\mathrm{Aut}(A)$, and the continuous
homomorphism

$$
\mathrm{Ad}:U_1(D_\varphi)\longrightarrow H_\varphi
$$

has dense image.
:::

:::{prf:proof}
Closedness follows from continuity of $\alpha\mapsto\varphi\circ\alpha$ for
the point-norm and weak-* topologies. Thus $H_\varphi$ is Polish. Let $\alpha\in H_\varphi$, and prescribe finite point-norm tests and an error. By
$\mathcal{O}_2$-uniqueness (Theorem 1.13 of {cite}`KirchbergPhillips2000`), approximate $\alpha$ on
these tests and on an additional finite state-correction test by $\gamma=\mathrm{Ad} u$, $u\in U(A)$. The state $\psi=\varphi\gamma$ is unitarily
equivalent to $\varphi$ and sufficiently close to it on the additional test,
since $\varphi\alpha=\varphi$.

Property 1.2 of {cite}`KishimotoOzawaSakai2003` gives a continuous path of unitaries from the
identity implementing $\psi=\varphi\mathrm{Ad} v$ with $\mathrm{Ad} v$ as
close to the identity on the original tests as prescribed. Applicability
uses that an irreducible representation of $A$ contains no nonzero compact
operators. Nuclearity of $A$ is not required for Property 1.2: Theorem 4.3 of {cite}`KishimotoOzawaSakai2003` proves Property 1.3 for every C*-algebra, and Theorem 3.1 of {cite}`KishimotoOzawaSakai2003` upgrades Property 1.3 to Property 1.2. Put $z=uv^*$. Then $\varphi\mathrm{Ad} z=\varphi$, and

$$
\left\|\mathrm{Ad} z(a)-\alpha(a)\right\| \leq\left\|\mathrm{Ad}
v^*(a)-a\right\|+\left\|\gamma(a)-\alpha(a)\right\|.
$$

Both terms are small. Equality of the two pure vector states implies $\pi_\varphi(z)\xi_\varphi=\lambda\xi_\varphi$ for some $\lambda\in\mathbb{T}$. Replacing $z$ by $\lambda^{-1}z$ does not change its adjoint action and
puts it in $U_1(D_\varphi)$. Finally, norm continuity of the adjoint map
follows from $\left\|\mathrm{Ad} u(a)-\mathrm{Ad} v(a)\right\|\leq2\left\|a\right\|\left\|u-v\right\|$.
:::

:::{prf:corollary} Corollary 5.5 of {cite}`LupiniCuntz2026`
:label: cor-cu-h-ea

Every pure-state stabiliser $H_\varphi$ in $\mathrm{Aut}(\mathcal{O}_2)$ is extremely amenable.
:::

:::{prf:proof}
Apply {prf:ref}`thm-cu-w-ea`, {prf:ref}`lem-cu-hereditary`, {prf:ref}`prop-cu-stabilizer-density`, and permanence under continuous homomorphisms
with dense image.
:::

:::{prf:corollary} Corollary 5.6 of {cite}`LupiniCuntz2026`
:label: cor-cu-scalar-umf

The universal minimal flow of norm $U((\mathcal{O}_2\otimes\mathcal{K})^+)$ is $\mathbb{T}$, acted on through the scalar
quotient.
:::

:::{prf:proof}
The scalar character $\chi:D^+\to\mathbb{C}$ gives the topological direct
product

$$
U(D^+)\longrightarrow\mathbb{T}\times W,\qquad u\longmapsto\bigl(\chi(u),\overline{\chi(u)}u\bigr).
$$

The normal subgroup $W$ is extremely amenable. Apply {prf:ref}`lem-cu-kernel`;
the UMF of the compact quotient $\mathbb{T}$ is its translation action.
:::

(sec-cu-state)=
## Uniform pure-state homogeneity and the state-space flow

The local argument in this section is stated for a larger class of algebras.
Its purpose is to make the uniformity in the base state explicit. All state
neighbourhoods below are weak-* neighbourhoods.

### Approximately central UCP rows

:::{prf:lemma} Lemma 6.1 of {cite}`LupiniCuntz2026`
:label: lem-cu-central-row

Let $A$ be unital and nuclear. For every finite $F\subset A$ and $\tau>0$, there are $x_1,\ldots,x_n\in A$ such that

$$
\sum_i x_ix_i^*=1,\qquad
\sup_{\left\|b\right\|\leq1}\left\|[a,\Phi(b)]\right\|<\tau\quad(a\in F),
\qquad \Phi(b)=\sum_i x_i b x_i^*.
$$

The row depends only on $F,\tau$.
:::

:::{prf:proof}
Apply Lemma 4.2 of {cite}`KishimotoOzawaSakai2003` to the universal representation. Nuclearity
makes its weak closure injective. The lemma gives finite positive-form
tensors

$$
T=\sum_i y_i\otimes y_i^*,\qquad \sum_i\left\|y_i\right\|^2\leq1,
$$

with $\left\|aT-Ta\right\|_\pi$ arbitrarily small on $F$, and with $c=\sum_i
y_iy_i^*$ converging weakly to $1$. Here $\left\|\cdot\right\|_\pi$ is the
Banach projective tensor norm, with the usual outer bimodule actions.
Convexification of tails makes $c\to1$ in norm, preserving the positive form
and the centrality estimates: concatenate rows multiplied by square roots of
the convex weights. Also $0\leq c\leq1$. Choose $c$ invertible and put $d=c^{-1/2}$, $x_i=dy_i$.

For $\Psi(b)=\sum_i y_i b y_i^*$, the projective estimate gives $\left\|\mathrm{ad}(a)\circ\Psi\right\|\leq\left\|aT-Ta\right\|_\pi$. Moreover

$$
\left\|\Phi-\Psi\right\|\leq(\left\|d\right\|+1)\left\|d-1\right\|.
$$

Consequently

$$
\left\|\mathrm{ad}(a)\circ\Phi\right\| \leq\left\|aT-Ta\right\|_\pi+
2\left\|a\right\|(\left\|d\right\|+1)\left\|d-1\right\|.
$$

Both terms can be made arbitrarily small, and $\sum_i x_ix_i^*=dcd=1$.
:::

:::{prf:lemma} Gram comparison, Lemma 6.2 of {cite}`LupiniCuntz2026`
:label: lem-cu-gram

Let $X,Y:\mathbb{C}^n\to\mathcal{H}$ have orthogonal
ranges. If their Gram matrices $G_0=X^*X$, $G_1=Y^*Y$ differ entrywise by at
most $\delta$, there is a positive contraction $f$ on the sum of their
ranges such that, on each standard basis vector $e_i$,

$$
\left\|fXe_i-(Xe_i-Ye_i)/2\right\|,\ \left\|fYe_i-(Ye_i-Xe_i)/2\right\|
\leq\tfrac12\sqrt{n\delta}.
$$
:::

:::{prf:proof}
Write $X=U\sqrt{G_0}$, $Y=V\sqrt{G_1}$ in polar form and put $Z=VU^*$. Since
the ranges are orthogonal, $Z+Z^*$ is a selfadjoint contraction on their
sum. Set $f=(1-Z-Z^*)/2$. The support identities give

$$
ZX-Y=V(\sqrt{G_0}-\sqrt{G_1}),\qquad Z^*Y-X=U(\sqrt{G_1}-\sqrt{G_0}).
$$

Also $Z^*X=ZY=0$. The square-root estimate $\left\|\sqrt{G_0}-\sqrt{G_1}\right\|\leq\left\|G_0-G_1\right\|^{1/2} \leq\sqrt{n\delta}$ proves the
claim, including singular Gram matrices.
:::

:::{prf:lemma} Glimm approximation with avoidance, Lemma 6.3 of {cite}`LupiniCuntz2026`
:label: lem-cu-glimm-avoid

Let $A$ be separable and unital, and let $\pi:A\to B(\mathcal{H})$ be a faithful irreducible representation with $\pi(A)\cap \mathcal{K}(\mathcal{H})=0$. Given a state $\theta$, a finite set $E\subset
A$, a finite-dimensional subspace $M\subset\mathcal{H}$, and $r>0$, there
is a unit vector $\zeta\in M^\perp$ such that

$$
\bigl|\langle\pi(a)\zeta,\zeta\rangle-\theta(a)\bigr|<r \qquad(a\in E).
$$
:::

:::{prf:proof}
Glimm's vector-state approximation theorem {cite}`Glimm1961` gives unit vectors $\zeta_j$ converging weakly to zero whose vector states converge weak-* to $\theta$. If $P_M$ is the projection onto $M$, then $\left\|P_M\zeta_j\right \|\to0$. Consequently the normalised vectors

$$
\frac{(1-P_M)\zeta_j}{\left\|(1-P_M)\zeta_j\right\|}
$$

belong to $M^\perp$, converge in norm to $\zeta_j$, and retain the required
finite weak-* approximation. Here one may use

$$
\bigl|\langle\pi(a)\xi,\xi\rangle- \langle\pi(a)\eta,\eta\rangle\bigr| \leq
2\left\|a\right\|\left\|\xi-\eta\right\|
$$

for unit vectors $\xi,\eta$.
:::

### Uniform local correction

:::{prf:proposition} Proposition 6.4 of {cite}`LupiniCuntz2026`
:label: prop-cu-approx-alignment

Let $A$ be simple, separable, unital, infinite
dimensional and nuclear. Given finite $F\subset A$ and $\varepsilon>0$,
there are finite $E\subset A$ and $\delta>0$ with the following property. If
pure states $\omega,\nu$ satisfy $\left|\omega(a)-\nu(a)\right|<\delta$ for $a\in E$, then for every finite $K\subset A$ and $t>0$ there is a unitary
path $(u_s)_{0\leq s\leq1}$, starting at $1$, such that

$$
\sup_s\max_{a\in F}\left\|\mathrm{Ad} u_s(a)-a\right\|<\varepsilon,\qquad
\max_{a\in K}\left|\omega(\mathrm{Ad} u_1(a))-\nu(a)\right|<t.
$$

If the GNS representations of the two pure states are unitarily equivalent, $u_1$ may be chosen so that $\omega\circ\mathrm{Ad} u_1=\nu$.
:::

:::{prf:proof}
Let $c=\max\bigl(\{1\}\cup\{\left\|a\right\|:a\in F\}\bigr)$. It suffices to
prove the assertion for $c^{-1}F$ with tolerance $c^{-1}\varepsilon$;
relabeling, assume that $F$ is in the unit ball. Choose $\tau,\kappa>0$ such
that

$$
\kappa<1/(16\pi),\qquad 2\pi\tau+40\pi\kappa<\varepsilon.
$$

Take the row of {prf:ref}`lem-cu-central-row` with commutator bound $\tau$,
let its length be $n$, and put

$$
E=\{x_ix_j^*:1\leq i,j\leq n\},\qquad \delta_0=\kappa^2/(2n^2).
$$

These choices precede the choice of either state.

First suppose that $\omega,\nu$ are represented by unit vectors $\xi,\eta$
in one irreducible representation $\pi$, and are $\delta_0$-close on $E$.
The representation is faithful and essential: a nonzero intersection of $\pi(A)$ with the compact operators would, by simplicity, make $A$
elementary. {prf:ref}`lem-cu-glimm-avoid`, applied to the state of $\xi$,
gives a unit vector $\zeta$ whose state is $\delta_0$-close to that of $\xi$
on $E$, and which is orthogonal to

$$
\mathrm{span}\{\pi(x_ix_j^*)\xi,\pi(x_ix_j^*)\eta:1\leq i,j\leq n\}.
$$

The displayed span contains $\xi,\eta$, because $\sum_i x_ix_i^*=1$. The
row-adjoint spans belonging to $\zeta$ and to either $\xi$ or $\eta$ are
orthogonal. The corresponding Gram matrices differ entrywise by less than $2\delta_0$.

Apply {prf:ref}`lem-cu-gram` to the tuples $(\pi(x_i^*)\xi)_i$ and $(\pi(x_i^*)\zeta)_i$. Let $M$ be their finite-dimensional summed span.
Extend the positive contraction furnished by {prf:ref}`lem-cu-gram` by zero on
$M^\perp$. Positive Kadison transitivity (Theorem II.6.1.13 of {cite}`Blackadar2006`) gives $a\in A_+$ whose restriction to $M$ is that contraction.
The subspace $M$ reduces $\pi(a)$, so replacing $a$ by $h=\min(a,1)$ through
continuous functional calculus preserves its restriction and gives $0\leq
h\leq1$. Put $k=\Phi(h)$. Multiplication by the row $(\pi(x_i))_i$, whose
norm is one, shows

$$
\left\|\pi(k)\xi-(\xi-\zeta)/2\right\|<\kappa,\qquad
\left\|\pi(k)\zeta-(\zeta-\xi)/2\right\|<\kappa.
$$

Indeed the bound before enlarging it to $\kappa$ is $\sqrt n\,\sqrt{2n\delta_0}/2=\kappa/2$. Thus

$$
\left\|\pi(k)(\xi+\zeta)\right\|<2\kappa,\qquad
\left\|(\pi(k)-1)(\xi-\zeta)\right\|<2\kappa.
$$

The integral formula for the exponential gives

$$
\begin{split}
\left\|(\pi(e^{i\pi k})-1)(\xi+\zeta)\right\|&<2\pi\kappa, \\
\left\|(\pi(e^{i\pi k})+1)(\xi-\zeta)\right\|&<2\pi\kappa.
\end{split}
$$

Taking their half-sum yields

$$
\left\|\pi(e^{i\pi k})\xi-\zeta\right\|<2\pi\kappa.
$$

The path $e^{is\pi k}$ moves each $a\in F$ by less than $\pi\tau$.

For completeness, two unit vectors at distance $d<1/4$ can be joined by a
unitary on their two-dimensional span whose selfadjoint logarithm has norm
at most $4d$. Extend the two-vector isometry to that span and use the
principal logarithm; the estimate also follows from the elementary plane
rotation formula. Norm-controlled selfadjoint Kadison transitivity (Theorem II.6.1.13 of {cite}`Blackadar2006`) lifts the logarithm to an element of $A$ of
norm less than $5d$. Its exponential path therefore has norm distance from $1$ less than $5d$, and moves each element of the unit ball by less than $10d<20\pi\kappa$. Apply this to correct $\pi(e^{i\pi k})\xi$ exactly to $\zeta$. The concatenated path ends at $U$ with $\pi(U)\xi=\zeta$ and moves $F$ by less than

$$
B=\pi\tau+20\pi\kappa.
$$

The same construction for $\eta,\zeta$ gives $V$ with $\pi(V)\eta=\zeta$ and
the same bound. Concatenate the reversed adjoint path $U_s^*$ with $U^*V_s$.
Its endpoint $w=U^*V$ satisfies $\pi(w^*)\xi=\eta$, so $\omega\mathrm{Ad}
w=\nu$, and its movement on $F$ is less than $2B<\varepsilon$.

For arbitrary pure states take $\delta=\delta_0/3$. In the essential
irreducible representation of $\omega$, {prf:ref}`lem-cu-glimm-avoid` (with no
avoidance subspace) approximates $\nu$ on $E\cup K$ by a vector state $\nu^{\prime }$, with error smaller than $\min\{\delta_0/3,t\}$. The vector
state is pure and has GNS representation equivalent to that of $\omega$,
since $\pi$ is irreducible. Moreover $\omega,\nu^{\prime }$ are less than $2\delta_0/3$, hence $\delta_0$, apart on $E$. Apply the exact
equivalent-state result just proved.
:::

:::{prf:theorem} Uniform exact alignment, Theorem 6.5 of {cite}`LupiniCuntz2026`
:label: thm-cu-alignment

Under the hypotheses of {prf:ref}`prop-cu-approx-alignment`, for every finite $F\subset A$ and $\varepsilon>0$
there are finite $E\subset A$ and $\delta>0$ such that any two pure states $\rho_0,\rho_1$ that are $\delta$-close on $E$ satisfy

$$
\rho_1=\rho_0\circ v^{-1},\qquad \max_{a\in
F}\left\|v(a)-a\right\|<\varepsilon
$$

for some $v\in\mathrm{Aut}(A)$.
:::

:::{prf:proof}
We give the alternating construction, including inverse control. We write $\rho\gamma=\rho\circ\gamma$; thus $(\rho\mathrm{Ad} R)\mathrm{Ad} u=\rho \mathrm{Ad}(Ru)$. Let $(a_j)$ be dense in the unit ball and choose positive $(\eta_n)_{n\geq1}$ with $\sum_n\eta_n<\varepsilon/4$. Set $P=Q=1$ initially
and $L_0=F\cup\{a_1\}$. Let $(G_0,\delta_0)$ be the test from {prf:ref}`prop-cu-approx-alignment` for $(L_0,\eta_1)$. This is the required initial
test, independent of the states. Assume the states pass it.

At stage $n\geq1$, update $Q$ if $n$ is odd and $P$ if $n$ is even. Denote
the product to be updated by $R$ and the other one by $S$. Before choosing
its correction, set

$$
L_n=F\cup\mathrm{Ad}(S^*)(F)\cup \{a_j,\mathrm{Ad}(S^*)(a_j):j\leq n+1\}.
$$

Choose the next test $(G_n,\delta_n)$ for control $(L_n,\eta_{n+1})$,
enlarge $G_n$ by $G_{n-1}$ and $\{a_1,\ldots,a_n\}$, and decrease $\delta_n$
below $2^{-n}$. The current states $\rho_0\mathrm{Ad} Q,\rho_1\mathrm{Ad} P$
are $\delta_{n-1}$-close on $G_{n-1}$. Apply the proposition with control $(L_{n-1},\eta_n)$, ordering the two states so that the active one is
changed, and request final closeness on $G_n$ within $\delta_n$. If $u_n$ is
the resulting unitary, replace $R$ by $Ru_n$.

There is no circular choice: $G_n$ is chosen before $u_n$. At stage $n\geq2$, the product $R$ to be updated was the fixed opposite product when $L_{n-1}$
was formed. Hence

$$
F\cup\{a_j:j\leq n\}\cup \mathrm{Ad}(R^*)\bigl(F\cup\{a_j:j\leq n\}\bigr)\subset L_{n-1}.
$$

For $n=1$, the same inclusion follows from $R=1$ and $L_0=F\cup\{a_1\}$.
Therefore, for every $a\in F\cup\{a_j:j\leq n\}$,

$$
\begin{split}
\left\|\mathrm{Ad}(Ru_n)(a)-\mathrm{Ad} R(a)\right\| &=\left\|\mathrm{Ad}
u_n(a)-a\right\|<\eta_n, \\
\left\|\mathrm{Ad}((Ru_n)^*)(a)-\mathrm{Ad}(R^*)(a)\right\| &=\left\|\mathrm{Ad} u_n^*(\mathrm{Ad}(R^*)(a))-\mathrm{Ad}(R^*)(a)\right\|<\eta_n.
\end{split}
$$

Here $\left\|\mathrm{Ad} u_n^*(b)-b\right\|=\left\|\mathrm{Ad}
u_n(b)-b\right\|$.

Write $P_n,Q_n$ for the products after stage $n$. Summability and density
now imply point-norm convergence of their adjoint actions and of the adjoint
actions of their inverses. Write

$$
\mathrm{Ad} P_n\to\alpha,\quad \mathrm{Ad}(P_n^*)\to\widetilde\alpha, \qquad
\mathrm{Ad} Q_n\to\beta,\quad \mathrm{Ad}(Q_n^*)\to\widetilde\beta.
$$

For example, for every $a\in A$,

$$
\begin{split}
\left\|\alpha(\widetilde\alpha(a))-a\right\| &\leq
\left\|\alpha(\widetilde\alpha(a))- \mathrm{Ad} P_n(\widetilde\alpha(a))\right\| \\
&\quad+\left\|\widetilde\alpha(a)-\mathrm{Ad}(P_n^*)(a)\right\|\longrightarrow0.
\end{split}
$$

The other compositions are identical, so $\widetilde\alpha=\alpha^{-1}$ and $\widetilde\beta=\beta^{-1}$; in particular $\alpha,\beta$ are automorphisms.

For $n\geq j$, the stage-$n$ state test gives

$$
\left|\rho_0\mathrm{Ad} Q_n(a_j)-\rho_1\mathrm{Ad} P_n(a_j)\right|
<\delta_n<2^{-n}.
$$

Passing to the limit and then using density gives $\rho_0\beta=\rho_1\alpha$. Thus $v=\alpha\beta^{-1}$ has $\rho_0v^{-1}=\rho_1$. Every control set
contains $F$. Applying the isometry $\alpha^{-1}$ gives $\left\|v(a)-a\right \|=\left\|\beta^{-1}(a)-\alpha^{-1}(a)\right\|$, and $\left\|\alpha^{-1}(a)-a\right\|=\left\|\alpha(a)-a\right\|$, so

$$
\left\|v(a)-a\right\|\leq\left\|\beta^{-1}(a)-a\right\|
+\left\|\alpha(a)-a\right\| \leq2\sum_n\eta_n<\varepsilon\quad(a\in F).
$$

Scaling handles finite sets outside the unit ball.
:::

### Completion and minimality

:::{prf:proposition} Proposition 6.6 of {cite}`LupiniCuntz2026`
:label: prop-cu-completion

Let $A$ be simple, separable, unital, infinite
dimensional and nuclear, let $\varphi$ be a pure state, and put $G=\mathrm{Aut}(A)$ and $H=H_\varphi=\mathrm{Aut}(A,\varphi)$. The orbit map

$$
G/H\longrightarrow P(A),\qquad gH\longmapsto\varphi\circ g^{-1}
$$

is a uniform isomorphism from the quotient right uniformity onto the weak-*
subspace uniformity. Its compact completion is $S(A)$. In particular $H$ is
co-precompact.
:::

:::{prf:proof}
Pure-state homogeneity {cite}`KishimotoOzawaSakai2003` makes the map bijective. The quotient
right uniformity is generated by pairs $(ugH,gH)$ for $u$ in a neighbourhood
of $1$. Their image states have the form $(\rho u^{-1},\rho)$, and

$$
\left|\rho(u^{-1}(a))-\rho(a)\right|
\leq\left\|u^{-1}(a)-a\right\|=\left\|u(a)-a\right\|.
$$

This proves uniform continuity. {prf:ref}`thm-cu-alignment` proves uniform
continuity of the inverse, with tests independent of $\rho$. Pure states are
weak-* dense by {prf:ref}`lem-cu-glimm-avoid`, applied in any essential
irreducible representation. Since the state space is compact, it is the
completion.
:::

:::{prf:corollary} State-space criterion, Corollary 6.7 of {cite}`LupiniCuntz2026`
:label: cor-cu-state-criterion

Under the hypotheses of {prf:ref}`prop-cu-completion`, if $H_\varphi$ is extremely amenable and the action of $\mathrm{Aut}(A)$ on $S(A)$ is minimal, then

$$
M(\mathrm{Aut}(A))\cong S(A).
$$
:::

:::{prf:proof}
Apply {prf:ref}`lem-cu-completion-criterion` to {prf:ref}`prop-cu-completion`.
:::

:::{prf:proposition} Proposition 6.8 of {cite}`LupiniCuntz2026`
:label: prop-cu-minimal

The action of $\mathrm{Aut}(\mathcal{O}_2)$ on $S(\mathcal{O}_2)$ is minimal and strongly proximal. Its pure-state orbit is
comeager.
:::

:::{prf:proof}
Fix a source state $\rho$, a target pure state $\sigma$, and a finite set $F$
in the unit ball. Pure-state excision (Proposition 2.2 of {cite}`AkemannAndersonPedersen1986`) first
gives a positive contraction $h$ of norm one, with tolerances chosen
sufficiently small, for which $\left\|hah-\sigma(a)h^2\right\|$ is small on $F$. For small $\gamma>0$, real rank zero (Theorem 2.6(iii) of {cite}`BrownPedersen1991`) gives a nonzero projection $p$ in the hereditary algebra
generated by $(h-(1-\gamma))_+$. Since $\left\|hp-p\right\|\leq\gamma$,
compression and the triangle inequality give

$$
\left\|pap-\sigma(a)p\right\|<\epsilon\qquad(a\in F).
$$

One may ensure properness by passing to a nonzero proper subprojection. For $L$ large, the $2^L$ Cuntz word-range projections sum to $1$; one of them, $z$, satisfies $\rho(z)\leq2^{-L}$. Put $q=1-z$. Nonzero projections in $\mathcal{O}_2$ are Murray–von Neumann equivalent {cite}`Cuntz1981`. Applying
this to $p,q$ and to their complements gives a unitary $v$ with $vpv^*=q$.
The state $\rho^{\prime }=\rho\mathrm{Ad} v$ has $\rho^{\prime -L}$.
Cauchy–Schwarz, applied to the two off-diagonal corners of $a$, gives

$$
\left|\rho^{\prime }(a)-\sigma(a)\right| \leq\epsilon+2\sqrt{2^{-L}}+2\,2^{-L}\qquad(a\in F).
$$

Thus every orbit approaches every pure state. Pure-state density proves
minimality.

For strong proximality, let $\mu$ be a probability measure on $S(\mathcal{O}_2)$ and let $\bar\mu$ be its barycenter. By minimality, a net of translates
of $\bar\mu$ converges to a pure state $\sigma$. A cluster point of the
corresponding translated measures has barycenter $\sigma$; extremality
forces that measure to be $\delta_\sigma$. Finally the extreme points of a
metrizable compact convex set form a $G_\delta$. Here they are dense and
form one orbit.
:::

:::{prf:theorem} Lupini, Theorem A of {cite}`LupiniCuntz2026`
:label: thm-lupini-cuntz

Let $\mathcal{O}_2$ be the Cuntz algebra, $\mathcal{K}$ the algebra of
compact operators and $D=\mathcal{O}_2\otimes\mathcal{K}$, with minimal
unitisation $D^+$.

1. The group $U_1(D)=\{u\in U(D^+) : u-1\in D\}$, with the norm topology,
   is extremely amenable.
2. For every pure state $\varphi$ of $\mathcal{O}_2$, the stabiliser
   $\{\alpha\in\mathrm{Aut}(\mathcal{O}_2) : \varphi\circ\alpha=\varphi\}$, with
   the point-norm topology, is extremely amenable.
3. With the point-norm topology, $M(\mathrm{Aut}(\mathcal{O}_2))$ is the
   state space $S(\mathcal{O}_2)$, with the weak* topology and the action
   $\alpha\cdot\rho=\rho\circ\alpha^{-1}$.
4. With the norm topology, $M(U(D^+))$ is the circle $\mathbb{T}$, on which
   $U(D^+)$ acts through the scalar character of $D^+$.
:::

:::{prf:proof}
{prf:ref}`thm-cu-w-ea`, {prf:ref}`cor-cu-h-ea`, and {prf:ref}`cor-cu-scalar-umf` prove the first, second, and fourth assertions. For the
third, apply {prf:ref}`lem-cu-completion-criterion`. Its hypotheses are
precisely {prf:ref}`cor-cu-h-ea` and {prf:ref}`prop-cu-completion`
and {prf:ref}`prop-cu-minimal`.
:::

:::{prf:remark}
:label: rem-lupini-cuntz

Since $\mathcal{O}_2$ is strongly self-absorbing and its state space is not a
point, part (3) answers negatively a question of Eagle, Farah, Hart, Kadets,
Kalashnyk and Lupini, whether the automorphism group of every strongly
self-absorbing C*-algebra is extremely amenable. Alekseev, Schmidt and Thom
asked, as a case of a conjecture of theirs, whether
$U((\mathcal{O}_n\otimes\mathcal{K})^+)$ is amenable in the norm topology;
parts (1) and (4) answer this affirmatively for $n=2$ {cite}`LupiniCuntz2026`,
and {prf:ref}`thm-lupini-stable-norm` below answers it for every $n$.
Part (3) is obtained from part (2) as in
{prf:ref}`prop-coprecompact-ea`: the stabiliser of a pure state is a
co-precompact subgroup whose completion is the whole state space.
:::

:::{prf:corollary} Corollary 6.9 of {cite}`LupiniCuntz2026`
:label: cor-cu-furstenberg

The state-space action is the universal minimal
strongly proximal flow, or Furstenberg boundary, of $\mathrm{Aut}(\mathcal{O}_2)$. Every minimal compact $\mathrm{Aut}(\mathcal{O}_2)$-flow is metrizable
and strongly proximal; in particular, $S(\mathcal{O}_2)$ is also the
universal minimal proximal flow.
:::

:::{prf:proof}
{prf:ref}`thm-lupini-cuntz` identifies the universal minimal flow with $S(\mathcal{O}_2)$, and {prf:ref}`prop-cu-minimal` makes this flow strongly
proximal. Every minimal flow is a factor of the universal minimal flow;
metrizability and strong proximality pass to factors.
:::

:::{prf:corollary} Corollary 6.10 of {cite}`LupiniCuntz2026`
:label: cor-cu-radicals

The group $\mathrm{Aut}(\mathcal{O}_2)$ has trivial
Bohr compactification and no nontrivial closed normal amenable subgroup.
:::

:::{prf:proof}
A nontrivial compact group compactification of $\mathrm{Aut}(\mathcal{O}_2)$
would give a nontrivial minimal translation flow carrying Haar probability,
contradicting {prf:ref}`cor-cu-furstenberg`. For the second assertion, let
$N$ be closed, normal, and amenable. It fixes a probability $\mu$ on $S(\mathcal{O}_2)$. Normality makes every $G$-translate of $\mu$ again $N$-invariant. Strong proximality therefore gives an $N$-fixed state, and
normality plus minimality makes $N$ fix the whole state space. States
separate automorphisms, so $N$ is trivial.
:::

:::{prf:remark}
:label: rem-cu-aut-nonamenable

The state-space flow has no invariant
probability. Such a probability would have an inner-invariant barycenter,
hence a tracial state on $\mathcal{O}_2$. The Cuntz relations would give $1=\tau(s_1s_1^*)+\tau(s_2s_2^*)=2$. Thus $\mathrm{Aut}(\mathcal{O}_2)$ is
nonamenable, although its UMF is metrizable.
:::

(sec-cu-related)=
## Related Cuntz groups

Throughout this section $A=\mathcal{O}_2$ and $D=A\otimes\mathcal{K}$. The
formulas specify the acting quotient as well as the compact space.

### Stable automorphisms and rigidity

:::{prf:corollary} Corollary 7.5 of {cite}`LupiniCuntz2026`
:label: cor-cu-stable-o2

Both $\mathrm{Aut}(D)$ and $\mathrm{Aut}(D^+)$, with
point-norm topology, are extremely amenable.
:::

:::{prf:proof}
We show that $\mathrm{Ad} U_1(D)$ is dense in $\mathrm{Aut}(D)$. Let $\alpha\in\mathrm{Aut}(D)$. Approximate a given finite test set by a
canonical corner $pDp$. The projections $\alpha(p)$ and $p$ can be
conjugated by a unitary in $1+D$. Indeed approximate $\alpha(p)$ by a
projection in a finite canonical corner and first use the close-projection
unitary. Enlarge that corner to contain both projections with nonzero
complements. In this matrix algebra over $\mathcal{O}_2$, the projections
and their respective complements are equivalent; the implementing partial
isometries sum to a corner unitary. Extend it by the identity.

After this conjugation $\alpha$ preserves $pDp\cong\mathcal{O}_2$, where its
restriction is approximately inner by {cite}`KirchbergPhillips2000`. Extending the resulting
corner unitary by $1-p$ approximates $\alpha$ on the original tests. Density
and {prf:ref}`thm-cu-w-ea` imply extreme amenability. Every automorphism of $D^+$ preserves its unique nonzero proper ideal $D$, and every automorphism
of $D$ extends uniquely. Restriction is a point-norm topological isomorphism.
:::

:::{prf:proposition} Proposition 7.6 of {cite}`LupiniCuntz2026`
:label: prop-cu-rigidity

The only $H_\varphi$-invariant state on $A$ is $\varphi$. In particular $N_{\mathrm{Aut}(A)}(H_\varphi)=H_\varphi$, and the
only continuous $\mathrm{Aut}(A)$-equivariant self-map of $S(A)$ is the
identity.
:::

:::{prf:proof}
An invariant state $\rho$, restricted to $D_\varphi$, is invariant under all
its unitisation inner automorphisms, so its restriction is a bounded trace.
A stable algebra has no nonzero bounded trace: arbitrarily many orthogonal
equivalent copies of a positive element force its trace to vanish. Thus $\rho|_{D_\varphi}=0$. The support of $D_\varphi$ is $1-p_\varphi$, so the
normal extension of $\rho$ is supported on the minimal projection $p_\varphi$, forcing $\rho=\varphi$. If $g$ normalises $H_\varphi$, then $g\cdot\varphi$
is $H_\varphi$-fixed and hence equals $\varphi$. An equivariant self-map
likewise fixes $\varphi$, then the dense pure-state orbit, and therefore the
whole space.
:::

:::{prf:remark}
:label: rem-cu-remark-3

The norm groups $U(\mathcal{O}_2)$ and $\mathrm{PU}(\mathcal{O}_2)$ are
nonamenable, by the tracial-barycenter obstruction in [](#sec-cu-state). Their UMFs are nonmetrizable: a Polish SIN group with metrizable UMF is
amenable (Corollary 3.4 of {cite}`BYMT2017`). These groups differ from both the
point-norm automorphism group and the stabilised unitisation group computed
above.
:::

(sec-cu-kirchberg)=
## Stable UCT Kirchberg automorphism groups

A Kirchberg algebra is nonzero, separable, nuclear, simple and purely
infinite. Here $B$ is stable and satisfies the universal coefficient theorem
(UCT). Write $\underline K(B)$ for total $K$-theory: the ordinary graded
groups, the groups with finite coefficients, and the coefficient and
Bockstein operations. Give

$$
Q_B=\mathrm{Aut}_\Lambda(\underline K(B))
$$

pointwise convergence on this countable discrete invariant. Preservation of
operations is closed in the corresponding permutation group, so $Q_B$ is
Polish. Coefficient information is necessary even for some finite $K$-groups.

:::{prf:lemma} Strict multiplier unitaries, Lemma 8.2 of {cite}`LupiniCuntz2026`
:label: lem-cu-strict-ea

Let $A$ be a unital separable simple nuclear C*-algebra and put $B=A\otimes\mathcal{K}$. The group $U(M(B))$, equipped with
the strict topology, is extremely amenable. In particular this applies when $B$ is a stable Kirchberg algebra.
:::

:::{prf:proof}
The group is Polish. Nuclearity of $A$ is equivalent to the AF-property of $M(B)$ in the strict topology (Theorem 3.3 of {cite}`NgRuiz2012`): there is an
increasing sequence of finite-dimensional unital C*-subalgebras $F_n\subset M(B)$ whose union is strictly dense. A Kaplansky-type density
statement in the same paper (Proposition 4.1(vi) of {cite}`NgRuiz2012`) then makes $\bigcup_n U(F_n)$ strictly dense in $U(M(B))$.

Stability supplies a coherent amplification that keeps the sequence
increasing. Identify $B\cong M_n(B)$ and therefore $M(B)\cong M_n(M(B))$.
Transport $F_n$ to $F_n^{\prime }:=F_n\otimes 1_{M_n}$ under this
isomorphism. Every matrix summand of $F_n^{\prime }$ then has size at least $n$, and one may choose the identifications so that $F_n^{\prime }\subset
F_{n+1}^{\prime }$. Write $U(F_n^{\prime })$ again as $U(F_n)$. Write $F_n\cong\bigoplus_iM_{k_i}$, so that $U(F_n)=\prod_iU(k_i)$, and let $\left\|\cdot\right\|_{\mathrm{HS}}$ denote the unnormalized Hilbert–Schmidt
norm of this finite-dimensional algebra. For $b\in B$ the strict seminorm
obeys

$$
\left\|(u-v)b\right\|\leq\left\|b\right\|\,\left\|u-v\right\|
\leq\left\|b\right\|\,\left\|u-v\right\|_{\mathrm{HS}},
$$

so every strict entourage of $U(F_n)$ contains a Hilbert–Schmidt ball of
fixed radius, and concentration in a coarser metric is implied by
concentration in a finer one. On $U(k)$, Gromov–Milman concentration in the
unnormalized Hilbert–Schmidt metric {cite}`GromovMilman1983` bounds the deviation of a $1$-Lipschitz function from its mean by $2e^{-ckt^2}$, and tensorization gives
the same bound on the product with $k=\min_ik_i$. The amplification above
forces $\min_ik_i\geq n$. Hence $\bigl(U(F_n)\bigr)_n$ is a Lévy family
for the ambient strict entourages. The union $\bigcup_n U(F_n)$ is still
strictly dense, so $U(M(B))$ is a Lévy group in the sense of
Giordano–Pestov (Section 2 of {cite}`GiordanoPestov2007`) and is therefore extremely amenable.
:::

:::{prf:remark}
:label: rem-cu-remark-4

The strict topology is essential. This argument concerns point-norm
automorphisms and does not prove amenability of norm $U(B^+)$. Kučerovsky–Ng (Theorem 3.11 of {cite}`KucerovskyNg2009`) obtain fixed points on compact
metric spaces for the strict unitary group of a stable AH-algebra; that
statement is close to extreme amenability but is restricted to the AH case.
The original citation {cite}`KucerovskyNg2010` established nuclearity criteria via
absorbing extensions and does not by itself supply {prf:ref}`lem-cu-strict-ea`. Ng–Ruiz prove the corresponding structural statement for the projective
group, namely that $U(M(A\otimes\mathcal{K}))/\mathbb{T}$ is the closure of
an increasing union of compact subgroups (Theorem 4.2(ii) of {cite}`NgRuiz2012`); the
concentration estimate is what is added here. The lemma is not used for
{prf:ref}`thm-lupini-cuntz`: extreme amenability of $\mathrm{Aut}(D)$ is already
{prf:ref}`cor-cu-stable-o2`. It is used only for the Kirchberg table in
this section.
:::

:::{prf:theorem} Theorem 8.1 of {cite}`LupiniCuntz2026`
:label: thm-cu-stable-general

The total-$K$-theory homomorphism is a continuous
open surjection

$$
q_B:\mathrm{Aut}(B)\longrightarrow Q_B
$$

whose kernel is extremely amenable. Consequently

$$
M(\mathrm{Aut}(B))\cong q_B^*M(Q_B),
$$

where $q_B^*$ denotes pullback of the action.
:::

:::{prf:proof}
Let

$$
N_B=\overline{\{\mathrm{Ad} u:u\in U(M(B))\}}^{\,\text{point-norm}}.
$$

Choose a nonzero projection $p\in B$. It is full, and Brown's theorem (Theorem 2.8 of {cite}`Brown1977`) gives $B\cong B_0\otimes\mathcal{K}$ for the unital
Kirchberg algebra $B_0=pBp$. The adjoint map $\mathrm{Ad}\colon U(M(B))\to \mathrm{Aut}(B)$ is continuous for the strict topology on the source and the
point-norm topology on the target: strict convergence controls $(u_i-u)a$
and $(u_i-u)a^*$, which bound the two terms in $\mathrm{Ad} u_i(a)-\mathrm{Ad} u(a)$. {prf:ref}`lem-cu-strict-ea` makes $U(M(B))$ extremely amenable,
and dense-image permanence makes $N_B$ extremely amenable.

With the standard convention for stable algebras, approximate unitary
equivalence is implemented by multiplier unitaries. Thus the group denoted $\overline{\mathrm{Inn}}(B)$ in the classification literature is precisely $N_B$. Kirchberg–Phillips classification together with the universal
multicoefficient theorem {cite}`KirchbergPhillips2000,Phillips2000,RosenbergSchochet1987,DadarlatLoring1996,Dadarlat2005` give the exact
sequence

$$
1\longrightarrow N_B\longrightarrow\mathrm{Aut}(B) \xrightarrow{q_B}Q_B\longrightarrow1.
$$ (eq-cu-classification-sequence)

Surjectivity can be read directly from those ingredients. The universal
multicoefficient theorem lifts any $\theta\in Q_B$ to $x\in KK(B,B)$, and
invertibility of $\theta$ on total $K$-theory makes $x$ invertible. Via $B\cong B_0\otimes\mathcal{K}$ and Morita invariance, regard $x$ as a class
in $KK(B_0,B_0)$. Stable Kirchberg classification (Theorem 4.2.1 of {cite}`Phillips2000`) then realises the class by an isomorphism of stabilisations,
hence by an automorphism of $B_0\otimes\mathcal{K}\cong B$. The kernel
assertion in {eq}`eq-cu-classification-sequence` says exactly that trivial
total $K$-theory class is equivalent to approximate unitary equivalence to
the identity. Continuity can be checked on representatives: each coefficient
$K$-class is represented by a projection or unitary in a fixed coefficient
algebra and amplification, and a sufficiently small perturbation leaves its
class unchanged. Dadarlat identifies the corresponding quotient topology on $KK/\overline 0$ with pointwise convergence on total $K$-theory (Theorem
4.1(b) of {cite}`Dadarlat2005`). A continuous surjective homomorphism between Polish
groups is open. Apply {prf:ref}`lem-cu-kernel` to this topological exact
sequence. The group $Q_B$ is discrete precisely when $\underline K(B)$ is
finitely generated. If in addition $Q_B$ is finite, then $M(\mathrm{Aut}(B))\cong Q_B$ as a translation flow; this is the case for the stabilised
Cuntz algebras in {prf:ref}`cor-cu-cuntz-stable`. If $Q_B$ is infinite
discrete, $M(\mathrm{Aut}(B))$ is the pullback of the (typically
nonmetrizable) universal minimal flow of that discrete group, not $Q_B$
itself. For infinitely generated invariants, $Q_B$ need not be discrete and
the formula remains a pullback of $M(Q_B)$.
:::

### Ordinary and total $K$-theory

Let $G_i=K_i(B)$, and set

$$
E_B=\mathrm{Ext}^1_\mathbb{Z}(G_0,G_1)\oplus\mathrm{Ext}^1_\mathbb{Z}(G_1,G_0),\qquad P_B=\mathrm{Pext}^1_\mathbb{Z}(G_0,G_1)\oplus\mathrm{Pext}^1_\mathbb{Z}(G_1,G_0).
$$

Put $R_B=\mathrm{End}_\Lambda(\underline K(B))$. The UCT maps the Kasparov
endomorphism ring onto $\mathrm{End}(G_0)\times\mathrm{End}(G_1)$ with
kernel $E_B$, whereas the multicoefficient theorem maps the same ring onto $R_B$ with kernel $P_B\subset E_B$. Passing between these two quotients gives
the exact sequence of rings

$$
0\longrightarrow E_B/P_B\longrightarrow R_B \longrightarrow\mathrm{End}(G_0)\times\mathrm{End}(G_1)\longrightarrow0.
$$

The kernel is square-zero: products of filtration-one UCT classes land in $\mathrm{Ext}^2_\mathbb{Z}=0$. Units lift modulo a square-zero ideal, and the
units in the kernel are exactly $1+E_B/P_B$, with group law given by
addition. Passing to units, with $e\mapsto1+e$, therefore gives the group
exact sequence

$$
1\longrightarrow(E_B/P_B,+)\longrightarrow Q_B \longrightarrow\mathrm{Aut}(G_0)\times\mathrm{Aut}(G_1)\longrightarrow1.
$$ (eq-cu-total-extension)

Quotienting by pure extensions gives the total-$K$-theory ring {cite}`RosenbergSchochet1987,DadarlatLoring1996,Dadarlat2005`. No splitting of the displayed sequence is asserted.
Equation {eq}`eq-cu-total-extension` is used algebraically; the topology on $Q_B$ remains pointwise convergence.

:::{prf:corollary} Corollary 8.4 of {cite}`LupiniCuntz2026`
:label: cor-cu-k1zero

If $K_1(B)=0$, then, topologically,

$$
Q_B\cong\mathrm{Aut}(K_0(B)),\qquad M(\mathrm{Aut}(B))\cong M(\mathrm{Aut}(K_0(B))).
$$

The right-hand group carries pointwise convergence on $K_0(B)$. The degrees
may be interchanged.
:::

:::{prf:proof}
Both cross-degree extension terms vanish. Restriction is a continuous
bijection of Polish groups and hence a topological isomorphism.
:::

:::{prf:corollary} Corollary 8.5 of {cite}`LupiniCuntz2026`
:label: cor-cu-cuntz-stable

For $2\leq n<\infty$,

$$
M(\mathrm{Aut}(\mathcal{O}_n\otimes\mathcal{K})) \cong(\mathbb{Z}/(n-1)\mathbb{Z})^\times.
$$

For $\mathcal{O}_\infty$, the stable automorphism UMF is the two-point group
$\{1,-1\}$. These are translation actions through $K_0$. For $n=2$ the
quotient is trivial.
:::

:::{prf:proof}
Use $K_0(\mathcal{O}_n)=\mathbb{Z}/(n-1)\mathbb{Z}$, $K_0(\mathcal{O}_\infty)=\mathbb{Z}$, and $K_1=0$ {cite}`Cuntz1981`. Their automorphism groups
are finite and equal to their own universal minimal flows. Table {eq}`eq-cu-cuntz` lists small cases.
:::

:::{table} Stable Cuntz algebras and the universal minimal flows of their automorphism groups, from {prf:ref}`cor-cu-k1zero`.
:name: eq-cu-cuntz

| Stable algebra $B$ | $K_0(B)$ | $M(\mathrm{Aut}(B))$ |
|---|---|---|
| $\mathcal{O}_2\otimes\mathcal{K}$ | $0$ | singleton |
| $\mathcal{O}_3\otimes\mathcal{K}$ | $\mathbb{Z}/2$ | singleton |
| $\mathcal{O}_4\otimes\mathcal{K}$ | $\mathbb{Z}/3$ | $C_2$ |
| $\mathcal{O}_6\otimes\mathcal{K}$ | $\mathbb{Z}/5$ | $C_4$ |
| $\mathcal{O}_9\otimes\mathcal{K}$ | $\mathbb{Z}/8$ | $C_2\times C_2$ |
| $\mathcal{O}_\infty\otimes\mathcal{K}$ | $\mathbb{Z}$ | $C_2$ |
:::

:::{prf:example} Example 8.6 of {cite}`LupiniCuntz2026`
:label: ex-cu-example-1

The range theorem (Theorem 4.2.5 of {cite}`Phillips2000`), followed by stabilisation,
realises arbitrary countable graded abelian $K$-groups by stable UCT
Kirchberg algebras. Let $p$ be prime and $d\geq1$. If $G_0=(\mathbb{Z}/p)^d$
and $G_1=0$, the UMF is the finite translation group $\mathrm{GL}_d(\mathbb{F}_p)$. If $G_0=\mathbb{Z}[1/p]$ and $G_1=0$, then

$$
Q_B=\{\pm p^k:k\in\mathbb{Z}\}\cong C_2\times\mathbb{Z}.
$$

It is discrete because fixing $1$ forces the identity. Its UMF is $C_2\times
M(\mathbb{Z})$, which is nonmetrizable.
:::

:::{prf:example} Example 8.7 of {cite}`LupiniCuntz2026`
:label: ex-cu-coefficient

If $G_0=G_1=\mathbb{Z}/2$, the ordinary graded
automorphism group is trivial. However $P_B=0$, since pure extensions of
finitely generated groups split, and $E_B=(\mathbb{Z}/2)^2$. Thus $Q_B=(\mathbb{Z}/2)^2$ and the automorphism UMF is its four-point translation
action. Replacing total $K$-theory by the ordinary graded invariant would
give a wrong answer.
:::

:::{prf:proposition} Proposition 8.8 of {cite}`LupiniCuntz2026`
:label: prop-cu-finite-k

Suppose $G_0,G_1$ are finitely generated. Then $Q_B$
is countable discrete, and finite exactly when both free ranks are at most
one. In the finite case,

$$
|M(\mathrm{Aut}(B))| =|\mathrm{Aut}(G_0)|\,|\mathrm{Aut}(G_1)|\, |\mathrm{Ext}^1_\mathbb{Z}(G_0,G_1)|\,|\mathrm{Ext}^1_\mathbb{Z}(G_1,G_0)|.
$$

If either free rank is at least two, $M(\mathrm{Aut}(B))$ is nonmetrizable.
:::

:::{prf:proof}
Pure extensions vanish, and both extension groups are finite. Equation {eq}`eq-cu-total-extension` makes $Q_B$ countable. A countable Polish group
is discrete by Baire. For $\mathbb{Z}^r\oplus T$, with $T$ finite, the
automorphism group maps onto $\mathrm{GL}_r(\mathbb{Z})$ with finite kernel.
It is finite exactly when $r\leq1$, proving the criterion and the
cardinality formula. Otherwise $Q_B$ is infinite discrete, hence locally
compact and noncompact, and therefore has nonmetrizable universal minimal
flow by Veech's theorem together with Corollary 3.9 and the remark
following it of {cite}`BYMT2017`; for locally compact groups this is the theorem of
Kechris–Pestov–Todorčević {cite}`KPT2005`.
:::

For general countable $K$-groups, {prf:ref}`thm-cu-stable-general` is a
reduction to $Q_B$; it does not assert that every such group's UMF has a
known geometric model.

:::{prf:example} A natural-order flow, Example 8.9 of {cite}`LupiniCuntz2026`
:label: ex-cu-vector-space

For a prime $p$, let $V_p=\bigoplus_{j=1}^{\infty}\mathbb{Z}/p\mathbb{Z}$, viewed as the countable-dimensional vector space
over $\mathbb{F}_p$, and use the range theorem to choose a stable UCT
Kirchberg algebra $B_p$ with $K_0(B_p)=V_p$ and $K_1(B_p)=0$. Then

$$
M(\mathrm{Aut}(B_p))\cong M(\mathrm{GL}(V_p)) \cong\mathrm{NO}(V_p),
$$

where $\mathrm{NO}(V_p)$ is the space of those linear orders on $V_p$ whose
restriction to every finite-dimensional subspace is natural, that is,
antilexicographic with respect to some ordered basis. It is a closed, hence
compact, subspace of $2^{V_p\times V_p}$. The last identification is the
vector-space computation in the KPT correspondence (Theorem 8.2(ii) of {cite}`KPT2005`). This gives an infinite, metrizable, nontrivial UMF for a stable
Kirchberg automorphism group.
:::

:::{prf:example} Compact $p$-adic flows, Example 8.10 of {cite}`LupiniCuntz2026`
:label: ex-cu-prufer

For a prime $p$ and $d\geq1$, let $C_{p^\infty}$ be the
Prüfer $p$-group and let $B_{p,d}$ be a stable UCT Kirchberg algebra with $K_0(B_{p,d})=C_{p^\infty}^{\,d}$ and $K_1(B_{p,d})=0$. Then

$$
\mathrm{Aut}(K_0(B_{p,d}))\cong\mathrm{GL}_d(\mathbb{Z}_p)
$$

with its compact $p$-adic topology: fixing the subgroup of elements of order
at most $p^n$ is congruence modulo $p^n$. Indeed, restriction to the $p^n$-torsion subgroups identifies $\mathrm{End}(C_{p^\infty})$ with $\varprojlim_n\mathbb{Z}/p^n\mathbb{Z}=\mathbb{Z}_p$; taking matrices and
units gives the displayed topological group. Hence

$$
M(\mathrm{Aut}(B_{p,d}))\cong\mathrm{GL}_d(\mathbb{Z}_p)
$$

as a translation flow. For $d=1$ this is $\mathbb{Z}_p^\times$.
:::

(sec-st-dynamics)=
## Minimal flows and whirly amenable kernels

This subsection and the seven that follow prove {prf:ref}`thm-st-kk`,
{prf:ref}`thm-st-nuclear-norm`, {prf:ref}`thm-st-geometric` and {prf:ref}`thm-st-stable-stabilizer`,
following the preprint of Lupini {cite}`LupiniStable2026` in its version of 15 September
2026, which has not been refereed. Citations of the companion preprints point to the
entries where the cited statement is proved.

All compact spaces are nonempty and Hausdorff. A $G$-flow is a compact space with a jointly continuous $G$-action. It is minimal
if every orbit is dense. Every flow contains a minimal subflow, by
compactness and Zorn's lemma. The universal minimal flow exists and is
unique up to equivariant homeomorphism. A group is extremely amenable if
every compact flow has a fixed point, equivalently if its universal minimal
flow is a singleton.

Call a topological group *whirly* if every invariant regular Borel
probability measure in every continuous action on a compact Hausdorff space
has support contained in the fixed-point set. It is *whirly amenable*
if it is also amenable; the terminology is Schneider's
(Corollary 5.7 of {cite}`Schneider2019`). Whirly amenability implies extreme amenability,
since amenability provides an invariant probability measure and its
nonempty support consists of fixed points. Whirliness alone does not imply
amenability {cite}`HollSchneider2026`.

We use the following *dense-image principle*. If a continuous
homomorphism $f:H\to G$ has dense image, then amenability, extreme
amenability and whirliness pass from $H$ to $G$. Indeed, restrict
any compact $G$-flow to $H$. By continuity and density, every
$H$-fixed point is $G$-fixed, and every $H$-invariant regular
probability is $G$-invariant. These observations prove the first two
assertions. If $H$ is whirly, a $G$-invariant regular probability
has support fixed by $H$, hence by $G$, proving the third.
In particular, whirly amenability passes to continuous dense images.

:::{prf:lemma} Lemma 2.1 of {cite}`LupiniStable2026`
:label: lem-st-products

Finite products of extremely amenable groups are
extremely amenable. A group with a dense directed union of extremely
amenable subgroups is extremely amenable. Consequently arbitrary products,
with the product topology, preserve extreme amenability.
The same statements hold for whirly amenability.
:::

:::{prf:proof}
For an $E\times F$-action on $X$, the nonempty closed set $\operatorname{Fix}_E(X)$ is $F$-invariant and contains an $F$-fixed point. Induction gives finite products.
For a directed family $(E_j)$, the nonempty closed sets $\operatorname{Fix}_{E_j}(X)$ have
the finite intersection property. A point in their intersection is fixed by
the dense union, hence by the whole group. Apply this to the subgroups
supported on finitely many coordinates of an arbitrary product.
For whirly amenability, the preceding argument supplies extreme amenability
and hence amenability. If $\mu$ is an invariant regular probability measure
on a compact action, its support is fixed by each whirly amenable factor or
subgroup. It is therefore fixed by the subgroup they generate and its
closure, proving whirliness in every case.
:::

A Polish group is a *Lévy group* if it has increasing compact
subgroups with dense union whose Haar probabilities form a concentrating
family for its group uniformity. Every Polish Lévy group is whirly
amenable by Theorem 1.1 and Remark 1.4 of {cite}`GlasnerTsirelsonWeiss2005`, and hence extremely
amenable. We will use the following finite-dimensional input.

The matrix concentration input is the classical Haar concentration
on $U(n)$. Its Hilbert–Schmidt form is recorded in
{prf:ref}`lem-st-unitary-levy`, and implies operator-norm concentration.

:::{prf:lemma} Lemma 2.2 of {cite}`LupiniStable2026`
:label: lem-st-nonarch-whirly

A Polish non-Archimedean group is whirly
amenable if and only if it is trivial.
:::

:::{prf:proof}
A Polish non-Archimedean group $Q$ has a faithful continuous permutation
action on a countable discrete set $D$: take the disjoint union of the
countable coset spaces for a countable basis of open subgroups. Its induced
action on $\{0,1\}^D$ is jointly continuous and preserves the fair product
probability measure, which has full support. Whirliness would force every
configuration to be fixed, so the faithful action and $Q$ must be trivial.
The converse is immediate.
:::

:::{prf:proposition} Proposition 2.3 of {cite}`LupiniStable2026`
:label: prop-st-transfer

The minimal-flow assertion is {prf:ref}`lem-cu-kernel`; the additional consequences are recorded together here. Let $q:G\to Q$ be a continuous open surjective
homomorphism, and suppose $N=\ker q$ is extremely amenable. Every minimal $G$-flow factors through $q$, and

$$
M(G)\cong q^*M(Q).
$$ (eq-st-transfer)

Consequently, $G$ is extremely amenable, respectively amenable, if and only
if $Q$ is, and $M(G)$ is metrizable if and only if $M(Q)$ is metrizable. The
universal minimal flow of $G$ carries a unique invariant probability measure
if and only if that of $Q$ does. Moreover, writing $bG$ for the Bohr
compactification, $q$ induces an isomorphism

$$
bG\cong bQ.
$$ (eq-st-transfer-bohr)

If, in addition, $N$ is whirly amenable, then $G$ is whirly amenable if and
only if $Q$ is whirly amenable.
:::

:::{prf:proof}
For a minimal $G$-flow $X$, $\operatorname{Fix}_N(X)$ is nonempty and closed. Normality
makes it invariant: for $n\in N$, $g\in G$, and $x\in\operatorname{Fix}_N(X)$, $n(gx)=g(g^{-1}ng)x=gx$. Minimality implies $\operatorname{Fix}_N(X)=X$. The descended
action on $Q\times X$ is continuous because $q\times\mathrm{id}_X$ is an
open quotient map. Conversely a minimal $Q$-flow remains minimal after
pullback. Factor maps are unchanged, proving universality in {eq}`eq-st-transfer`. The assertions about extreme amenability and
metrizability are immediate. A group is amenable exactly when its universal
minimal flow carries an invariant regular probability measure: such a
measure maps onto a minimal subflow of any compact action. Under {eq}`eq-st-transfer`, invariance under $G$ is the same as invariance under $Q$, which also proves the unique-measure assertion.

Finally, let $f:G\to C$ be a continuous homomorphism into a compact group.
The closure of $f(N)$, with the left-translation action pulled back to $N$,
is a compact minimal $N$-flow. Extreme amenability forces it to be trivial.
Thus $f$ factors continuously through the open quotient $q$, and {eq}`eq-st-transfer-bohr` follows from the universal property of the Bohr
compactification.
For the additional assertion, the forward implication follows by pulling
compact actions and invariant measures back from $Q$; amenability also
passes to quotients. Conversely, suppose $N$ and $Q$ are whirly amenable.
The preceding amenability equivalence makes $G$ amenable. For an invariant
regular probability measure $\mu$ on a compact $G$-flow $X$, whirliness of
$N$ gives $\operatorname{supp}\mu\subseteq X^N$. This closed $G$-invariant subspace
carries a continuous $Q$-action, and $\mu$, viewed as a regular probability
on $X^N$, is $Q$-invariant. Whirliness of $Q$ therefore gives
$\operatorname{supp}\mu\subseteq (X^N)^Q=X^G$.
:::

:::{prf:lemma} Lemma 2.4 of {cite}`LupiniStable2026`
:label: lem-st-amenable-extensions

Let $N$ be a closed normal subgroup of a
topological group $G$. If $N$ and $G/N$ are amenable, then $G$ is amenable.
:::

:::{prf:proof}
Let $G$ act continuously on a compact space $X$. Amenability of $N$ makes
the compact convex set

$$
\mathcal{P}(X)^N=\{\mu\in\mathcal{P}(X):n\mu=\mu\text{ for all }n\in N\}
$$

nonempty. Normality makes it $G$-invariant, and $N$ acts trivially on it, so
the continuous affine action factors through $G/N$. Amenability of $G/N$, in
its equivalent affine fixed-point form, gives a fixed point in $\mathcal{P}(X)^N$. This is a $G$-invariant probability measure on $X$.
:::

:::{prf:lemma} Lemma 2.5 of {cite}`LupiniStable2026`
:label: lem-st-amenable-products

A topological group with a dense directed
union of amenable subgroups is amenable. Consequently arbitrary products of
amenable topological groups are amenable.
:::

:::{prf:proof}
Let $(H_j)$ be directed with dense union in $G$, and let $G$ act
continuously on a compact space $X$. The nonempty closed subsets $\mathcal{P}(X)^{H_j}$ of $H_j$-invariant probability measures have the finite
intersection property. A measure in their intersection is fixed by the dense
union and hence by $G$.

Finite products of amenable groups are amenable by repeated application of
{prf:ref}`lem-st-amenable-extensions`. In an arbitrary product, the
finite-coordinate subgroups form a dense directed union of such finite
products, so the first assertion applies.
:::

Call a topological group *minimally almost periodic* if its Bohr
compactification is trivial. Equivalently, it has no nontrivial continuous
finite-dimensional unitary representation.

:::{prf:corollary} Corollary 2.6 of {cite}`LupiniStable2026`
:label: cor-st-finite-dimensional-representations

Under the hypotheses of
{prf:ref}`prop-st-transfer`, pullback along $q$ gives an equivalence
between the categories of continuous finite-dimensional unitary
representations of $Q$ and of $G$. In particular,

$$
G\text{ is minimally almost periodic}  \quad\Longleftrightarrow\quad  Q\text{
is minimally almost periodic}.
$$
:::

:::{prf:proof}
If $\pi:G\to U(n)$ is continuous, the closure of $\pi(N)$, with its
left-translation action pulled back to $N$, is a compact minimal $N$-flow.
Thus $\pi(N)=1$, and $\pi$ factors uniquely and continuously through the
open quotient $q$. The converse and the assertion about intertwiners follow
from surjectivity of $q$.
:::

:::{prf:lemma} Lemma 2.7 of {cite}`LupiniStable2026`
:label: lem-st-minap-tools

The following statements hold.

1. An arbitrary product of minimally almost periodic groups is minimally
   almost periodic.
2. Suppose that $H$ is a dense subgroup of $G$ and that, for every $h\in H$, there are $g_n\in G$ such that $g_nhg_n^{-1}\to1$. Then $G$ is minimally
   almost periodic.
:::

:::{prf:proof}
For (i), let $\pi:\prod_iG_i\to U(n)$ be continuous. Choose an identity
neighbourhood in $U(n)$ containing no nontrivial subgroup. The preimage
contains a basic product neighbourhood, so $\pi$ is trivial on every
coordinate group outside a finite set. It therefore factors through a finite
product, where it is trivial on each factor.

For (ii), unitary invariance of the operator norm gives

$$
\|\pi(h)-1\|=\|\pi(g_nhg_n^{-1})-1\|\longrightarrow0
$$

for every continuous finite-dimensional unitary representation $\pi$. Thus $\pi$ is trivial on $H$, and hence on $G$. The Peter–Weyl theorem identifies
this with triviality of the Bohr compactification.
:::

:::{prf:lemma} Lemma 2.8 of {cite}`LupiniStable2026`
:label: lem-st-bohr-finite-products

For finitely many topological groups $G_1,\ldots,G_n$, the canonical map induces

$$
b(G_1\times\cdots\times G_n)\cong bG_1\times\cdots\times bG_n.
$$
:::

:::{prf:proof}
It is enough to consider two factors. Given a continuous homomorphism $f:G_1\times G_2\to K$ into a compact group, the restrictions to the two
factors have commuting images. Their extensions to $bG_1$ and $bG_2$ still
have commuting images, by density, and their product is the unique
continuous extension of $f$ to $bG_1\times bG_2$. The universal property and
induction prove the assertion.
:::

:::{prf:corollary} Corollary 2.9 of {cite}`LupiniStable2026`
:label: cor-st-wreath-minap

For every topological group $E$ and every infinite
set $I$, with the product topology on $E^I$ and the pointwise topology on $\operatorname{Sym}(I)$,

$$
E^I\rtimes\operatorname{Sym}(I)
$$

is minimally almost periodic. Here $\operatorname{Sym}(I)$ permutes the coordinates of $E^I$.
:::

:::{prf:proof}
The subgroup $E^{(I)}\rtimes\operatorname{Sym}_{\mathrm{fin}}(I)$ is dense. Each of its
elements is supported on a finite set of coordinates. Conjugating by
permutations that move this support through pairwise disjoint finite subsets
of $I$ makes the conjugates converge to the identity in the product and
pointwise topologies. Apply {prf:ref}`lem-st-minap-tools`(ii).
:::

The canonical quotient map by a closed normal subgroup is open. For Polish
groups, the quotient is again Polish.

For compact $C$, minimal flows are homogeneous translation quotients,
and the compact-factor rule from {prf:ref}`lem-cu-kernel` gives

$$
 M(C\times L)=C\times M(L).
$$ (eq-st-compact-product)

The Bohr counterpart follows from {prf:ref}`lem-st-bohr-finite-products`:

$$
 b(C\times L)=C\times bL.
$$ (eq-st-compact-product-bohr)

:::{prf:lemma} Lemma 2.10 of {cite}`LupiniStable2026`
:label: lem-st-locally-compact-umf

For a locally compact Polish group $L$, the
universal minimal flow $M(L)$ is metrizable if and only if $L$ is compact.
:::

:::{prf:proof}
The action of a locally compact group on its universal minimal flow is free;
see the discussion following Corollary 3.9 in {cite}`BYMT2017`. Thus, if $M(L)$
is metrizable, Corollary 3.9 of {cite}`BYMT2017` implies that $L$ is compact. The
converse follows from the compact-group facts recalled above.
:::

:::{prf:corollary} Corollary 2.11 of {cite}`LupiniStable2026`
:label: cor-st-compact-quotient-minimal

Under the hypotheses of {prf:ref}`prop-st-transfer`, suppose in addition that $Q$ is compact. Then every minimal
$G$-flow is, through $q$, a homogeneous space $Q/L$ for a closed subgroup $L\leq Q$. In particular, every minimal $G$-flow is equicontinuous and
uniquely ergodic, and

$$
M(G)\cong Q,\qquad bG\cong Q.
$$
:::

:::{prf:proof}
{prf:ref}`prop-st-transfer` makes every minimal $G$-flow a minimal $Q$-flow. The compact-group facts recalled above give the dynamical properties and the
formula for $M(G)$; the Bohr formula follows from {eq}`eq-st-transfer-bohr`
and $bQ\cong Q$.
:::

We also use the Polish open mapping theorem: a continuous surjective
homomorphism between Polish groups is open (Theorem 1.2.6 of {cite}`BeckerKechris1996`). The
point-norm automorphism group of a separable $C^*$-algebra is Polish; a
complete compatible metric is obtained by testing automorphisms and their
inverses on a countable dense subset of its unit ball. Checking openness
will ensure that the algebraic quotients below carry precisely the required
topology.

(sec-st-kernel)=
## The approximately inner subgroup

For nonunital $A$, write $M(A)$ for the multiplier
algebra and $A^+$ for the minimal unitisation. The strict topology on $M(A)$
is generated by

$$
u\longmapsto\left\|ua\right\|+\left\|au\right\|\qquad(a\in A).
$$

Its restriction makes $U(M(A))$ a topological group. Set

$$
\operatorname{Inn}_M(A)=\{\operatorname{Ad}(u):u\in U(M(A))\},\qquad  N_A=\overline{\operatorname{Inn}_M(A)}.
$$

This notation fixes the implementer convention for nonunital algebras.

The stable nuclear norm-unitary theorem proved in
[](#sec-st-unitaries) gives the multiplier conclusion through
strict approximation. Its proof uses stable uniqueness and Haar
concentration and does not depend on the present section.

:::{prf:theorem} Strict multiplier unitaries, Theorem 3.1 of {cite}`LupiniStable2026`
:label: thm-st-multiplier-whirly

If $B$ is unital, separable, simple, and
nuclear, put $A=B\otimes\mathcal K$. The inclusion

$$
 \bigl(U_1(A)_0\bigr)_{\|\cdot\|}\longrightarrow U(M(A))_{\mathrm{strict}}
$$

is continuous with dense image. The target is a Polish group and is
whirly amenable, hence extremely amenable.
:::

:::{prf:proof}
The strict multiplier-unitary group is Polish because $A$ is separable,
and norm convergence implies strict convergence. Cuntz–Higson's Kuiper
theorem makes $U(M(A))$ norm contractible {cite}`CuntzHigson1987`. Thus every
$u\in U(M(A))$ is a finite product
$u=\prod_{j=1}^k\exp(ih_j)$, with $h_j=h_j^*\in M(A)$.
Let $e_n=1_B\otimes\sum_{\ell=1}^n e_{\ell\ell}$ be the canonical
projection approximate identity of $A$. For each $j$,
$e_nh_je_n\to h_j$ strictly and $\|e_nh_je_n\|\leq\|h_j\|$.
Multiplication is jointly strictly continuous on bounded sets, so
polynomial approximation to the exponential gives

$$
 u_n:=\prod_{j=1}^k\exp(ie_nh_je_n)\longrightarrow u
 \qquad\text{strictly}.
$$

The path $t\mapsto\prod_{j=1}^k\exp(it e_nh_je_n)$ lies in $U_1(A)$
and joins $1$ to $u_n$. Hence $u_n\in U_1(A)_0$, proving density.
{prf:ref}`thm-st-v` makes $U_1(A)_0$ whirly amenable in norm.
The dense-image principle now gives the assertion for the strict group.
:::

:::{prf:remark}
:label: rem-st-remark-1

The strict-density argument above uses stability and the canonical
projection approximate identity; nuclearity enters only through
{prf:ref}`thm-st-v`. Ng–Ruiz establish strict AF approximation and
unitary density (Theorem 3.3 and Proposition 4.1(vi) of {cite}`NgRuiz2012`).
The proof here obtains whirly amenability directly from the norm group.
Whether a concentrating family of compact subgroups realises the strict
multiplier group as a Lévy group requires a separate construction.
:::

:::{prf:lemma} Lemma 3.3 of {cite}`LupiniStable2026`
:label: lem-st-adjoint

The homomorphism $\operatorname{Ad}:U(M(A))_{\mathrm{strict}}\to\operatorname{Aut}(A)$ is continuous, and $N_A$ is closed and normal.
:::

:::{prf:proof}
For unitaries $u,v$ and $a\in A$,

$$
uau^*-vav^*=(u-v)au^*+va(u^*-v^*),
$$

whence

$$
\left\|uau^*-vav^*\right\|
\leq\left\|(u-v)a\right\|+\left\|(u-v)a^*\right\|.
$$

This proves continuity. Every $\alpha\in\operatorname{Aut}(A)$ extends uniquely to $\widetilde\alpha\in\operatorname{Aut}(M(A))$, and $\alpha\operatorname{Ad}(u)\alpha^{-1}=\operatorname{Ad} (\widetilde\alpha(u))$. Thus the image and its closure are normal.
:::

:::{prf:theorem} Theorem 3.4 of {cite}`LupiniStable2026`
:label: thm-st-kernel-ea

If $A\cong B\otimes\mathcal{K}$ for a unital separable
simple nuclear algebra $B$, then $N_A$ is whirly amenable. In particular
for every stable Kirchberg algebra, without a UCT assumption, $N_A$ is
whirly amenable, and

$$
M(\operatorname{Aut}(A))\cong M(\operatorname{Aut}(A)/N_A)
$$ (eq-st-general-quotient)

with the quotient action.
:::

:::{prf:proof}
{prf:ref}`thm-st-multiplier-whirly` and {prf:ref}`lem-st-adjoint` and the dense-image principle prove
the first assertion. A stable Kirchberg algebra contains a nonzero
projection $p$. Simplicity makes it full, and $B=pAp$ is unital, separable,
simple, and nuclear. Brown's full hereditary subalgebra theorem (Theorem 2.8 of {cite}`Brown1977`)
gives $B\otimes\mathcal{K}\cong A\otimes\mathcal{K}\cong A$. Apply the first
assertion to obtain whirly amenability of $N_A$.

Finally,
{prf:ref}`prop-st-transfer` gives the quotient-flow formula. For a second
argument for whirliness of $N_A$ in the Kirchberg case, see also
{prf:ref}`rem-st-alternative-whirly` below.
:::

:::{prf:remark}
:label: rem-st-no-norm

The adjoint map here has the strict topology on its
multiplier-unitary source and point-norm convergence on its automorphism
target. The norm-topology assertion used in its proof concerns the
scalar-one identity component $U_1(A)_0$, as stated in
{prf:ref}`thm-st-v`. Passing to a finer group topology enlarges the class
of continuous compact actions.
:::

(sec-st-definable-kk)=
## Definable $KK$-units and the Hausdorff quotient

Throughout this section $A$ is a stable Kirchberg
algebra; no UCT assumption is made. We use the degree-zero Kasparov group
and the composition convention for its product, so that $\alpha\mapsto
KK(\alpha)$ is a homomorphism on automorphism groups. Put

$$
\mathsf G_A=\operatorname{Aut}(A),\qquad  J_A=\{\alpha\in \mathsf G_A:KK(\alpha)=1\},\qquad
R_A=KL(A,A)=KK(A,A)/\overline{\{0\}}.
$$

The closure of zero is taken in the natural topology on $KK(A,A)$. It is an
ideal by continuity of multiplication. Dadarlat proves that $R_A$ is a
Polish additive group and that Kasparov products are continuous
(Proposition 2.8 and Theorem 3.5 of {cite}`Dadarlat2005`). Point-norm convergence
of homomorphisms induces convergence of their classes: if
$\varphi_n\to\varphi$ point-norm, then
$a\mapsto(\varphi_n(a))_{n\in\overline{\mathbb N}}$, with $\varphi(a)$ in
the coordinate at infinity, is a $^*$-homomorphism into
$C(\overline{\mathbb N})\otimes B$, so (Theorem 3.3 of {cite}`Dadarlat2005`) gives
$[\varphi_n]\to[\varphi]$.

### The topology and realisation of $KL$-units

For a unital Polish topological ring $R$, endow $R^\times$ with the topology
of the inverse-pair space

$$
\{(x,y)\in R\times R:xy=yx=1\}, \qquad x\longleftrightarrow(x,x^{-1}).
$$ (eq-st-inverse-pair)

The displayed space is closed in $R^2$. Multiplication is $(x,y)(x^{\prime
},y^{\prime })=(xx^{\prime },y^{\prime }y)$, and inversion interchanges the
two coordinates. Thus $R^\times$ is a Polish group. We use this topology on $R_A^\times$, including when inversion has not separately been shown
continuous for the subspace topology from $R_A$.

We recall the classification inputs needed without UCT. Every invertible $KK$-class of a stable Kirchberg algebra is represented by an automorphism (Theorem 4.2.1 of {cite}`Phillips2000`), and two such automorphisms with the same $KK$-class are isotopic (Theorem 4.1.4(2) of {cite}`Phillips2000`). Here an isotopy is a
point-norm continuous path consisting of automorphisms. For unital Kirchberg
algebras, equality of $KL$-classes of unital homomorphisms is equivalent to
approximate unitary equivalence (Theorem 5.1(a) of {cite}`Dadarlat2005`), the
converse implication being (Theorem 3.3 of {cite}`Dadarlat2005`).

:::{prf:lemma} Lemma 4.1 of {cite}`LupiniStable2026`
:label: lem-st-stable-kl-uniqueness

For $\alpha,\beta\in\operatorname{Aut}(A)$, equality of
their $KL$-classes is equivalent to approximate unitary equivalence by
multiplier unitaries. Consequently the continuous homomorphism

$$
\kappa_A:\mathsf G_A\longrightarrow R_A^\times,\qquad  \alpha\longmapsto[\alpha]_{KL},
$$

has kernel $N_A$.
:::

:::{prf:proof}
It suffices to compare an automorphism $\gamma$ with the identity. Write $A=B\otimes\mathcal{K}$ for a unital Kirchberg algebra $B$, and let $e_{ij}=1_B\otimes e_{ij}^{\mathcal{K}}$. Equality of $KL$-classes implies $[\gamma(e_{11})]=[e_{11}]$ in $K_0(A)$. Nonzero projections with the same $K_0$-class in a purely infinite simple algebra are Murray–von Neumann
equivalent. We record explicitly why the equivalence extends to a multiplier
unitary. The strictly convergent sum

$$
s=\sum_{i\geq1}e_{i+1,i}\in M(A)
$$

satisfies $s^*s=1$ and $ss^*=1-e_{11}$. The automorphism $\gamma$ has a
strictly continuous extension $\bar\gamma$ to $M(A)$, so $\bar\gamma(s)\bar\gamma(s)^*=1-\gamma(e_{11})$. Thus the two complementary
multiplier projections are both Murray–von Neumann equivalent to $1$.
Adding a partial isometry between the complements to one between $\gamma(e_{11})$ and $e_{11}$ gives a multiplier unitary carrying $\gamma(e_{11})$ to $e_{11}$. After the corresponding multiplier-inner
perturbation, assume $\gamma(e_{11})=e_{11}$.

The strict sum

$$
w=\sum_{i\geq1}e_{i1}\gamma(e_{1i})
$$

is a multiplier unitary, and $\operatorname{Ad}(w)\gamma$ fixes every $e_{ij}$. Indeed the
summands have pairwise orthogonal initial projections $\gamma(e_{ii})$ and
final projections $e_{ii}$, both summing strictly to one. Hence $\operatorname{Ad} (w)\gamma=\theta\otimes\mathrm{id}_{\mathcal{K}}$ for a unital automorphism $\theta$ of $B$. Passing to the full corner preserves equality of $KL$-classes, since the Morita equivalence and its inverse act continuously by
Kasparov product. Dadarlat's unital uniqueness theorem makes $\theta$
approximately inner. The implementing unitaries $v_n\in U(B)$ give
multiplier unitaries $v_n\otimes1$, proving the stable assertion.

Conversely, every multiplier-inner automorphism has $KK$-class one: left
multiplication by the implementing unitary's adjoint intertwines its
Kasparov correspondence with the identity correspondence. Continuity into
the Hausdorff group $R_A$ then implies equality of $KL$-classes under
approximate unitary equivalence. Continuity of $\kappa_A$ for {eq}`eq-st-inverse-pair` follows by applying continuity of the class map to
both $\alpha$ and $\alpha^{-1}$.
:::

:::{prf:lemma} Lemma 4.2 of {cite}`LupiniStable2026`
:label: lem-st-kl-realization

Every unit of $R_A$ is represented by an
automorphism of $A$.
:::

:::{prf:proof}
Choose a full corner $B=pAp$ with $[p]=0$ in $K_0(A)$. To find $p$, take an
infinite nonzero projection $e$ and a proper subprojection $f<e$ equivalent
to $e$; then $p=e-f\ne0$ has class zero and is full. Brown's theorem gives $B\otimes\mathcal{K}\cong A$. Thus $B$ is a unital Kirchberg algebra in
standard form, meaning $[1_B]=0$.

Transport a given unit $x\in R_A$, and its inverse, to $KL(B,B)$. Choose $KK$-lifts of these two classes. The Kirchberg–Phillips existence theorem
(Theorem 8.2.1(i) of {cite}`RordamStormer2002`) realises these lifts by full
homomorphisms into $B\otimes\mathcal{K}$, and
Proposition 4.1.4 of {cite}`RordamStormer2002` cuts them down to unital
homomorphisms $\varphi,\psi:B\to B$, the unit-class condition being
automatic in standard form. This is precisely the existence step used in
proof of Theorem 5.1(a) of {cite}`Dadarlat2005`. Their composites have the identity $KL$-class,
so the uniqueness theorem gives $\psi\varphi\approx_u\mathrm{id}_B$ and $\varphi\psi\approx_u\mathrm{id}_B$.

Here are the intertwining details. Choose summable positive numbers $\varepsilon_n$ and increasing finite selfadjoint subsets $F_n$ of the unit
ball whose union is dense. We enlarge the sets during the construction by
finitely many images, without changing these properties. Starting with $\varphi_1=\varphi$, construct maps $\varphi_n,\psi_n$ such that every $\varphi_n$ is an inner perturbation of $\varphi$, every $\psi_n$ is an inner
perturbation of $\psi$, and

$$
\begin{aligned}
\left\|\psi_n\varphi_n(a)-a\right\|&<\varepsilon_n & &(a\in F_n),
\end{aligned}
$$ (eq-st-kl-intertwining-one)

$$
\begin{aligned}
\left\|\varphi_{n+1}\psi_n(b)-b\right\|&<\varepsilon_n & &(b\in
F_n\cup\varphi_n(F_n)).
\end{aligned}
$$ (eq-st-kl-intertwining-two)

Indeed, if $\varphi_n=\operatorname{Ad}(u)\varphi$, then $\psi\varphi_n=\operatorname{Ad} (\psi(u))\psi\varphi$ is approximately unitarily equivalent to the identity,
so a post-inner perturbation of $\psi$ gives {eq}`eq-st-kl-intertwining-one`.
Similarly, after $\psi_n=\operatorname{Ad}(v)\psi$ has been chosen, $\varphi\psi_n=\operatorname{Ad} (\varphi(v))\varphi\psi$ is approximately unitarily equivalent to the
identity, and a post-inner perturbation of $\varphi$ gives {eq}`eq-st-kl-intertwining-two`. Before the next step, enlarge $F_{n+1}$ so
that it contains $F_n\cup\psi_n(F_n)$.

For $a\in F_n$, the two displayed estimates give

$$
\left\|\varphi_{n+1}(a)-\varphi_n(a)\right\|<2\varepsilon_n.
$$

At the next half-step, for $b\in F_n$, applying $\psi_{n+1}$ to {eq}`eq-st-kl-intertwining-two` and using $\psi_n(b)\in F_{n+1}$ gives

$$
\left\|\psi_{n+1}(b)-\psi_n(b)\right\|  <\varepsilon_n+\varepsilon_{n+1}.
$$

Thus $\varphi_n$ and $\psi_n$ converge point-norm, on a dense union and
hence on all of $B$, to unital homomorphisms $\theta$ and $\eta$. Passing to
the limit in {eq}`eq-st-kl-intertwining-one`–{eq}`eq-st-kl-intertwining-two`
yields $\eta\theta=\mathrm{id}_B$ and $\theta\eta=\mathrm{id}_B$.
Consequently $\theta$ is an automorphism.

Every $\varphi_n$ has the prescribed $KL$-class, and the class map is
continuous with Hausdorff target. Thus $[\theta]_{KL}=x$, after the chosen
transport. Stabilisation and the fixed Morita identification return an
automorphism of $A$ with the original class. The proof does not require the
two initially chosen $KK$-lifts to be inverse to one another.
:::

### Path components as Polish subgroups

In this paper, a subgroup $H$ of a Polish group $G$ is called a *Polish
subgroup* if it admits a Polish group topology whose Borel sets are exactly
those inherited from $G$; this topology need not be the subspace topology. A
quotient $G/H$, where $H$ is a normal Borel Polish subgroup, is called a
*group with a Polish cover*; its quotient topology need not be
Hausdorff (Remark 1.17 of {cite}`LupiniDefinableKHomology2020`). This category was introduced by
Bergfalk–Lupini–Panagiotopoulos in the first part of their work on
definable homological invariants {cite}`BergfalkLupiniPanagiotopoulos2024a` and developed further in the
second {cite}`BergfalkLupiniPanagiotopoulos2024b`. Its full subcategory of abelian groups with a Polish
cover is the left heart of the derived category of the quasi-abelian
category of abelian Polish groups {cite}`Lupini2024Heart`, while the category of
groups with a Polish cover and Borel-definable homomorphisms is the exact
completion, as a regular category, of the homological category of Polish
groups and continuous homomorphisms {cite}`LupiniExactCompletion2026`.

:::{prf:lemma} Lemma 4.3 of {cite}`LupiniStable2026`
:label: lem-st-path-polish

The identity path component $G_{\mathrm{path}}$ of
every Polish group $G$ is a normal Borel Polish subgroup.
:::

:::{prf:proof}
With pointwise multiplication and the compact-open topology,

$$
P_eG=\{\gamma\in C([0,1],G):\gamma(0)=e\}
$$

is a Polish group. Endpoint evaluation is a continuous homomorphism, with
image $G_{\mathrm{path}}$ and closed kernel $L_eG$. The induced continuous
injection $P_eG/L_eG\to G$ has Borel image by the Lusin–Souslin theorem and
is a Borel isomorphism onto that image. Transporting the Polish group
topology of $P_eG/L_eG$ proves that $G_{\mathrm{path}}$ is a Polish
subgroup. Normality follows by conjugating paths.
:::

:::{prf:proposition} Proposition 4.4 of {cite}`LupiniStable2026`
:label: prop-st-kk-path-cover

One has

$$
J_A=(\mathsf G_A)_{\mathrm{path}},\qquad \overline{J_A}=N_A.
$$

The map $\alpha\mapsto KK(\alpha)$ induces an algebraic isomorphism $\mathsf G_A/J_A\cong KK(A,A)^\times$, giving the latter a group-with-a-Polish-cover
presentation. The maximal Hausdorff quotient of $\mathsf G_A/J_A$, with its quotient
topology, is $\mathsf G_A/N_A$.
:::

:::{prf:proof}
The isotopy theorem recalled above and homotopy invariance of $KK$-theory
give $J_A=(\mathsf G_A)_{\mathrm{path}}$. Classification realises every $KK$-unit,
giving the algebraic isomorphism, and {prf:ref}`lem-st-path-polish` supplies
the Polish cover. {prf:ref}`lem-st-stable-kl-uniqueness` gives $J_A\subseteq
N_A$. Multiplier inners have $KK$-class one, so $\operatorname{Inn}_M(A)\subseteq J_A$,
whence $\overline{J_A}=N_A$. Finally, the closure of the identity in $\mathsf G_A/J_A$ is $N_A/J_A$. Quotienting by it gives $\mathsf G_A/N_A$; every continuous
homomorphism to a Hausdorff group annihilates this closure and therefore
factors through that quotient.
:::

### Compatibility with the Cuntz presentation

The preceding Polish cover agrees definably with the natural cycle
presentation of the $KK$-unit group. We give the details because this
conclusion does not require a definable theory of all additive groups $KK(A,B)$.

We use the terminology of Sections 1.3–1.5 of {cite}`LupiniDefinableKHomology2020`. A *semidefinable set* is a quotient of a standard Borel space by an analytic
equivalence relation. It is *definable* when the relation is Borel and
idealistic. A relation is idealistic if its classes admit an assignment of
proper sigma-filters, with the Borel measurability condition of Definition 1.6 of {cite}`LupiniDefinableKHomology2020`; coset relations of Polish subgroups have this
property. A map between quotient sets is *definable* if it admits a
Borel lift to the representative spaces. We use the following transfer
principle:

:::{prf:theorem} Corollary 1.14 of {cite}`LupiniDefinableKHomology2020`
:label: thm-st-definable-transfer

A definable bijection from a definable set to
a semidefinable set is a definable isomorphism, and its target is definable.
:::

Let $qA=\ker(A*A\to A)$, where the map is the identity on both free-product
copies, and put $C_A=\mathcal{K}\otimes qA$. The stabilised Cuntz picture
identifies

$$
KK(A,A)\cong[C_A,C_A],
$$ (eq-st-cuntz-endomorphism)

where brackets denote homotopy classes of homomorphisms and composition
represents the Kasparov product (Section 5.6 of {cite}`LupiniDefinableKHomology2020`). The same
source constructs $KK(A,B)$ as a semidefinable group, with Borel-lifted
product, but leaves definability for arbitrary coefficient algebras open.

Write $\mathcal{H}_A=\operatorname{Hom}_*(C_A,C_A)$ for the Polish space of all, possibly
nonunital, $^*$-homomorphisms, with point-norm topology. Composition is
jointly continuous: on a fixed $c$,

$$
\|f_n(g_n(c))-f(g(c))\|  \leq\|g_n(c)-g(c)\|+\|f_n(g(c))-f(g(c))\|.
$$

Consider the closed Polish subspace

$$
\begin{split}
\mathcal{W}_A=\{(f,g,h,k)\in \mathcal{H}_A^2\times C([0,1],\mathcal{H}_A)^2:\quad& \\
h(0)=gf,\ h(1)=\mathrm{id}_{C_A},\quad k(0)=fg,\ k(1)=\mathrm{id}_{C_A}&\}.
\end{split}
$$ (eq-st-unit-witnesses)

Two quadruples are equivalent when their first coordinates are homotopic.
This relation is analytic, since a homotopy is a witness in the Polish path
space. The quotient represents exactly the units of $[C_A,C_A]$: $g$
represents the inverse of $f$. It is a semidefinable group. Inversion swaps $f,g$ and $h,k$. For multiplication, the representatives are $ff^{\prime }$
and $g^{\prime }g$; concatenating the paths $g^{\prime }hf^{\prime }$ and $h^{\prime }$, and the paths $fk^{\prime }g$ and $k$, gives the required
inverse witnesses. These operations have Borel, in fact continuous, lifts.

:::{prf:proposition} Proposition 4.6 of {cite}`LupiniStable2026`
:label: prop-st-definable-kk-units

The unit group $KK(A,A)^\times$, with the
witnessed Cuntz presentation $\mathcal{W}_A/{\sim}$, is definable. The
natural isomorphism

$$
\mathsf G_A/J_A\longrightarrow KK(A,A)^\times
$$

is a definable isomorphism.
:::

:::{prf:proof}
An automorphism $\alpha$ induces the automorphism $f_\alpha=\mathrm{id}_{\mathcal{K}}\otimes q\alpha$ of $C_A$. The map

$$
\alpha\longmapsto  (f_\alpha,f_{\alpha^{-1}},\mathrm{const}_{\mathrm{id}},
\mathrm{const}_{\mathrm{id}})
$$

is Borel, indeed continuous. Naturality of {eq}`eq-st-cuntz-endomorphism`
identifies its class with $KK(\alpha)$. {prf:ref}`prop-st-kk-path-cover`
shows that the induced map on quotients is bijective and that its source is
definable. Apply {prf:ref}`thm-st-definable-transfer`.
:::

:::{prf:theorem} Theorem A of {cite}`LupiniStable2026`
:label: thm-st-kk

Let $A$ be a stable Kirchberg algebra, with no UCT
assumption, and put

$$
\begin{aligned}
 \mathsf G_A&=\operatorname{Aut}(A), & J_A&=\{\alpha:KK(\alpha)=1\},\\
 \operatorname{Inn}_M(A)&=\{\operatorname{Ad}(u):u\in U(M(A))\}, &
 N_A&=\overline{\operatorname{Inn}_M(A)}.
 \end{aligned}
$$

Then $J_A$ is the identity path component of $\mathsf G_A$, it is a Borel Polish
subgroup of $\mathsf G_A$, and $\overline{J_A}=N_A$. The natural map identifies $\mathsf G_A/J_A$ definably with $KK(A,A)^\times$ in its witnessed Cuntz
presentation. The homomorphism

$$
\kappa_A:\mathsf G_A\longrightarrow R_A^\times,\qquad  \alpha\longmapsto[\alpha]_{KL},
$$

is continuous, open, and surjective, with whirly amenable kernel $N_A$.
Thus $R_A^\times$ is the maximal Hausdorff quotient of $\mathsf G_A/J_A$ with its
quotient topology, and

$$
M(\mathsf G_A)\cong\kappa_A^*M(R_A^\times),\qquad b\mathsf G_A\cong bR_A^\times.
$$ (eq-st-main-kl)

Moreover, $\mathsf G_A$ is whirly amenable if and only if $R_A^\times$ is whirly
amenable.
:::

:::{prf:proof}
{prf:ref}`lem-st-stable-kl-uniqueness` and {prf:ref}`lem-st-kl-realization` make $\kappa_A$ a continuous surjective homomorphism of Polish groups with kernel $N_A$. It is open by the Polish open mapping theorem. {prf:ref}`thm-st-kernel-ea` gives whirly amenability of $N_A$, and
{prf:ref}`prop-st-transfer` gives the universal-minimal-flow and Bohr
formulas. {prf:ref}`prop-st-kk-path-cover` and {prf:ref}`prop-st-definable-kk-units` prove the assertions
about the definable unit group and its Hausdorff quotient.
The whirly-amenability equivalence is the additional assertion of
{prf:ref}`prop-st-transfer`.
:::

Throughout the paper $Q_A=\mathsf G_A/N_A$ denotes this Hausdorff
quotient. {prf:ref}`thm-st-kk` identifies it with
$R_A^\times=KL(A,A)^\times$, and [](#sec-st-total) identifies it,
under UCT, with $\operatorname{Aut}_\Lambda(\underline K(A))$; the single symbol $Q_A$
is used for all three descriptions. The kernel $N_A$ is the closure of
the multiplier-inner automorphisms; the companion unital paper
{cite}`LupiniUnital2026` instead divides by the closure of
$\operatorname{Ad} U_0(A)$, and its quotient is written $Q_A^0$ there.

:::{prf:corollary} Corollary 4.7 of {cite}`LupiniStable2026`
:label: cor-st-kirchberg-fd-representations

For every stable Kirchberg algebra $A$, without a UCT assumption, pullback along $\kappa_A$ gives an equivalence

$$
\operatorname{Rep}_{\mathrm{fd}}(KL(A,A)^\times)  \simeq  \operatorname{Rep}_{\mathrm{fd}}(\operatorname{Aut}(A))
$$

between continuous finite-dimensional unitary representation categories. In
particular, $\operatorname{Aut}(A)$ is minimally almost periodic if and only if $KL(A,A)^\times$ is. Under UCT, the latter group is $\operatorname{Aut}_\Lambda(\underline
K(A))$.
:::

:::{prf:proof}
Apply {prf:ref}`cor-st-finite-dimensional-representations` to $\kappa_A$,
and then the UCT identification of [](#sec-st-total) under UCT.
:::

View $KK(A,A)^\times$ as the quotient topological group $\mathsf G_A/J_A$ in
{prf:ref}`prop-st-kk-path-cover`. Although this topology need not be
Hausdorff, amenability still has its usual compact-dynamical meaning: every
continuous action on a compact Hausdorff space admits an invariant
probability measure.

:::{prf:corollary} UCT-free amenability criterion, Corollary 4.8 of {cite}`LupiniStable2026`
:label: cor-st-kirchberg-amenability-no-uct

For every stable Kirchberg algebra $A$, without a UCT assumption, the following are equivalent:

1. $\operatorname{Aut}(A)$ is amenable;
2. $KL(A,A)^\times$ is amenable;
3. the definable group $KK(A,A)^\times$, with its
   group-with-a-Polish-cover topology, is amenable.

Equivalently, every compact Hausdorff action of the definable $KK$-unit
group has an invariant probability measure.
:::

:::{prf:proof}
The equivalence of (i) and (ii) follows from {prf:ref}`thm-st-kk`, or
directly from {prf:ref}`prop-st-transfer`. The closure of the identity
in $\mathsf G_A/J_A$ is $N_A/J_A$. It acts trivially in every continuous action on a
Hausdorff space: for each point, continuity of its orbit map identifies the
action of every element in that closure with the action of the identity.
Hence every compact Hausdorff action of $\mathsf G_A/J_A$ factors through its
maximal Hausdorff quotient $\mathsf G_A/N_A\cong KL(A,A)^\times$, and conversely
every action of the latter pulls back to the former. This proves the
equivalence of (ii) and (iii).
:::

:::{prf:corollary} Locally compact $KL$-quotients, Corollary 4.9 of {cite}`LupiniStable2026`
:label: cor-st-locally-compact-kl

Let $A$ be a stable Kirchberg algebra,
without a UCT assumption, and suppose that $KL(A,A)^\times$ is locally
compact. Then the following are equivalent:

1. $M(\operatorname{Aut}(A))$ is metrizable;
2. $KL(A,A)^\times$ is compact.

When these conditions hold,

$$
M(\operatorname{Aut}(A))\cong\kappa_A^*KL(A,A)^\times,  \qquad b\operatorname{Aut}(A)\cong
KL(A,A)^\times,
$$

where the quotient acts on itself by left translation. In particular, $\operatorname{Aut} (A)$ is amenable and its universal minimal flow is uniquely ergodic, with
Haar measure on the displayed quotient.
:::

:::{prf:proof}
{prf:ref}`thm-st-kk` and {prf:ref}`lem-st-locally-compact-umf` prove the
equivalence. When it holds, the displayed formulas follow from {prf:ref}`thm-st-kk` and the compact-group facts in [](#sec-st-dynamics); Haar measure is the unique invariant
probability measure on the left-translation flow.
:::

(sec-st-total)=
## Total $K$-theory and the automorphism quotient

Throughout this section $A$ is a stable UCT Kirchberg
algebra. We identify the quotient of [](#sec-st-definable-kk) in terms
of total $K$-theory and then describe its phantom kernel. The UCT of
Rosenberg and Schochet {cite}`RosenbergSchochet1987` gives the degree-zero exact sequence

$$
\begin{split}
0\longrightarrow \operatorname{Ext}^1_\mathbb{Z}(K_0(A),K_1(A))\oplus \operatorname{Ext}^1_\mathbb{Z}(K_1(A),K_0(A)) \longrightarrow KK(A,A) \\
\longrightarrow \operatorname{Hom}(K_0(A),K_0(A))\oplus \operatorname{Hom}(K_1(A),K_1(A))
\longrightarrow0.
\end{split}
$$ (eq-st-uct)

We retain the composition convention for the Kasparov product.

Total $K$-theory retains the coefficient exact sequences

$$
K_i(A)\xrightarrow{n}K_i(A) \xrightarrow{\rho_n}K_i(A;\mathbb{Z}/n) \xrightarrow{\beta_n}K_{i-1}(A) \xrightarrow{n}K_{i-1}(A),
$$ (eq-st-bockstein)

as well as all coefficient-change operations. The notation $\Lambda$
includes these operations and their compositions, not only the maps in a
single displayed sequence.

The universal multicoefficient theorem of Dadarlat–Loring {cite}`DadarlatLoring1996`
identifies

$$
KL(A,A)\cong\operatorname{Hom}_\Lambda(\underline K(A),\underline K(A)),
$$ (eq-st-umct)

where

$$
KL(A,A)=KK(A,A)/P_A,\qquad  P_A=\operatorname{Pext}^1_\mathbb{Z}(K_0(A),K_1(A))  \oplus \operatorname{Pext}^1_\mathbb{Z}(K_1(A),K_0(A)).
$$

Here pure extensions are those whose restrictions to finitely generated
subgroups of the quotient split; $P_A$ is embedded by the UCT. We use
exactness, not a splitting of the multicoefficient sequence: contrary to the
statement in {cite}`DadarlatLoring1996`, it need not split, as recorded in the discussion
following Theorem 1.3 of {cite}`EilersRestorffRuiz2011`. Dadarlat identifies the topology in {eq}`eq-st-umct` with pointwise
convergence and, for $A$ in the UCT class, $P_A$ with the closure of zero
in the natural $KK$-topology (Theorem 4.1 and p. 411 of {cite}`Dadarlat2005`). On
units the topology of {eq}`eq-st-inverse-pair` is exactly the pointwise
automorphism topology: if bijections converge pointwise to a bijection,
their inverses also converge pointwise. Thus the $KL$-unit quotient in
{prf:ref}`thm-st-kk` is precisely the group appearing in {prf:ref}`thm-cu-stable-general`.

For the UCT presentation we use the topological identification from
{prf:ref}`thm-cu-stable-general`:

$$
 q_A:\operatorname{Aut}(A)\longrightarrow Q_A\cong\operatorname{Aut}_\Lambda(\underline K(A)),
 \qquad \ker q_A=N_A.
$$

The map is continuous, surjective, and open. Its realisation and
uniqueness proof, including continuity on coefficient classes, belongs
to the cited theorem. The strengthened whirly-kernel conclusion follows
from the norm-unitary theorem and strict approximation, as proved in
[](#sec-st-kernel).

:::{prf:proposition} Proposition 5.1 of {cite}`LupiniStable2026`
:label: prop-st-pure-state-quotient

Let $A$ be a stable UCT Kirchberg algebra,
let $\varphi$ be a pure state, and put $H_\varphi=\operatorname{Aut}(A,\varphi)$.
Restriction gives a continuous open surjection

$$
q_A|_{H_\varphi}:H_\varphi\longrightarrow  \operatorname{Aut}_\Lambda(\underline
K(A))
$$

with whirly amenable kernel $H_\varphi\cap N_A$. Consequently,

$$
\begin{split}
M(H_\varphi)&\cong (q_A|_{H_\varphi})^*M(\operatorname{Aut}_\Lambda(\underline
K(A))), \\
bH_\varphi&\cong b\operatorname{Aut}_\Lambda(\underline K(A)).
\end{split}
$$

The restriction of $M(\operatorname{Aut}(A))$ to $H_\varphi$ is universal minimal.
Amenability and extreme amenability of these two groups are equivalent to
the corresponding properties of the total-$K$ quotient.
Both groups are whirly amenable exactly when that quotient is trivial.
:::

:::{prf:proof}
Apply {prf:ref}`cor-st-stable-stabilizer-umf`, proved in [](#sec-st-stable-stabilizers), and the topological total-$K$ identification
above. Its kernel theorem is independent of UCT and does not use the present
proposition.
The whirly criterion follows from {prf:ref}`prop-st-transfer` and
{prf:ref}`lem-st-nonarch-whirly`.
:::

:::{prf:corollary} Corollary 5.2 of {cite}`LupiniStable2026`
:label: cor-st-aut-bohr

For a stable UCT Kirchberg
algebra $A$, extreme amenability, amenability, and metrizability of the
universal minimal flow hold for $\operatorname{Aut}(A)$ exactly when they hold for
$\operatorname{Aut}_\Lambda(\underline K(A))$, respectively, and

$$
b\operatorname{Aut}(A)\cong b\operatorname{Aut}_\Lambda(\underline K(A)).
$$

Furthermore, $\operatorname{Aut}(A)$ is whirly amenable exactly when
$\operatorname{Aut}_\Lambda(\underline K(A))=1$, equivalently when $\operatorname{Aut}(A)=N_A$.
:::

:::{prf:proof}
Apply {prf:ref}`prop-st-transfer` and {eq}`eq-st-transfer-bohr` to
$q_A$; for the whirly assertion also use {prf:ref}`lem-st-nonarch-whirly`,
since the total-$K$ quotient is a closed permutation group on a countable
discrete invariant.
:::

:::{prf:corollary} Corollary 5.3 of {cite}`LupiniStable2026`
:label: cor-st-closed-preimages

Let $L$ be a closed subgroup of $Q_A=\operatorname{Aut} _\Lambda(\underline K(A))$, and put

$$
G_{A,L}=q_A^{-1}(L).
$$

Then the restriction $q_A:G_{A,L}\to L$ is a continuous open surjection with
whirly amenable kernel $N_A$. Consequently

$$
M(G_{A,L})\cong M(L),\qquad bG_{A,L}\cong bL,
$$

where the first action is pulled back along $q_A$.
Moreover, $G_{A,L}$ is whirly amenable if and only if $L=1$.
:::

:::{prf:proof}
Only openness requires comment. If $U=V\cap G_{A,L}$, where $V$ is open in $\operatorname{Aut}(A)$, then

$$
q_A(U)=q_A(V)\cap L,
$$

which is open in $L$. The kernel is $N_A$, so {prf:ref}`prop-st-transfer`
applies.
For the additional assertion, apply its whirly-amenability part and
{prf:ref}`lem-st-nonarch-whirly` to the Polish non-Archimedean group $L$.
:::

### The extension term invisible to ordinary $K$-theory

Put $G_i=K_i(A)$ and

$$
E_A=\operatorname{Ext}^1_\mathbb{Z}(G_0,G_1)\oplus\operatorname{Ext}^1_\mathbb{Z}(G_1,G_0).
$$

Restriction gives a continuous open surjection

$$
r:Q_A\longrightarrow\operatorname{Aut}(G_0)\times\operatorname{Aut}(G_1).
$$

Surjectivity follows by lifting a graded isomorphism through the UCT and
using classification; openness follows from the Polish open mapping theorem.

We recall the algebraic extension from
Section 8.1 of {cite}`LupiniCuntz2026`:

$$
 1\longrightarrow E_A/P_A\longrightarrow Q_A
 \xrightarrow{r}\operatorname{Aut}(G_0)\times\operatorname{Aut}(G_1)\longrightarrow1.
$$ (eq-st-ext-kernel)

The kernel is additive, with its inherited topology. No general
splitting or discreteness is assumed. The square-zero argument belongs
to the cited proof. We use this sequence to obtain the following
amenability consequence.

:::{prf:corollary} Ordinary $K$-theory amenability
criterion {(Corollary 5.4 of {cite}`LupiniStable2026`)}
:label: cor-st-amenability-k-groups

For every stable UCT Kirchberg algebra $A$,

$$
\operatorname{Aut}(A)\text{ is amenable}  \quad\Longleftrightarrow\quad  \operatorname{Aut}(K_0(A))\text{
and }\operatorname{Aut}(K_1(A))\text{ are amenable}.
$$

The automorphism groups of the $K$-groups carry pointwise convergence on the
underlying countable discrete groups.
:::

:::{prf:proof}
The kernel $E_A/P_A$ in {eq}`eq-st-ext-kernel` is an abelian topological
group and hence is amenable, by the Markov–Kakutani fixed-point theorem.
Therefore {prf:ref}`lem-st-amenable-extensions` shows that $Q_A$ is amenable
whenever $\operatorname{Aut}(G_0)\times\operatorname{Aut}(G_1)$ is amenable. Conversely, amenability
passes to continuous quotients, so amenability of $Q_A$ implies amenability
of both factors. Finally apply {prf:ref}`cor-st-aut-bohr`.
:::

:::{prf:corollary} Vanishing Hausdorff extension kernel, Corollary 5.5 of {cite}`LupiniStable2026`
:label: cor-st-vanishing-ext

If $E_A=P_A$, restriction induces a topological isomorphism

$$
 Q_A\cong\operatorname{Aut}(G_0)\times\operatorname{Aut}(G_1).
$$
:::

:::{prf:proof}
In {eq}`eq-st-ext-kernel`, restriction is then a continuous bijective
homomorphism of Polish groups, hence an isomorphism by the open mapping
theorem. This criterion permits both degrees to be nonzero.
:::

When one $K$-group vanishes, the reduction to automorphisms of the
other is {prf:ref}`cor-cu-k1zero`; the four-point
$K_0=K_1=\mathbb Z/2$ example is its Example 8.7. These existing computations
are not reproved here. Phantom information, which disappears from the
Hausdorff quotient, is considered next.

:::{prf:theorem} Lupini, Theorems A and D of {cite}`LupiniStable2026`)}, {(Theorem 8.1 and Proposition 8.8 of {cite}`LupiniCuntz2026`
:label: thm-lupini-stable

Let $A$ be a stable Kirchberg algebra, and let $N_A$ be the closure in
$\mathrm{Aut}(A)$ of the automorphisms $\mathrm{Ad}(u)$, for $u$ a unitary of
the multiplier algebra of $A$.

1. The group $N_A$ is extremely amenable, and the map
   $\mathrm{Aut}(A)\to KL(A,A)^\times$ to the group of invertible elements of
   $KL(A,A)$ is continuous, open and surjective, with kernel $N_A$. Hence
   $M(\mathrm{Aut}(A))$ is $M(KL(A,A)^\times)$ with $\mathrm{Aut}(A)$ acting
   through this map, and the two groups have the same Bohr compactification.
   No UCT assumption is needed.
2. If $A$ satisfies the UCT, the same holds with $KL(A,A)^\times$ replaced
   by the automorphism group of total K-theory $\underline{K}(A)$ with its
   coefficient operations, with the topology of pointwise convergence.
3. If $A$ satisfies the UCT and the groups $G_i=K_i(A)$ are finitely
   generated, then the quotient group in (2) is countable and discrete, and it
   is finite exactly when the free ranks of $G_0$ and $G_1$ are at most one. In
   that case $M(\mathrm{Aut}(A))$ is the translation flow of this finite group,
   of order
   $|\mathrm{Aut}(G_0)|\,|\mathrm{Aut}(G_1)|\,|\mathrm{Ext}(G_0,G_1)|\,|\mathrm{Ext}(G_1,G_0)|$;
   otherwise $M(\mathrm{Aut}(A))$ is not metrizable. Moreover,
   $\mathrm{Aut}(A)$ is amenable if and only if both free ranks are at most
   one.

Part (3) is proved in {cite}`LupiniCuntz2026`, except for the amenability
criterion, which is proved in {cite}`LupiniStable2026`.
:::

:::{prf:proof}
Part (1) is {prf:ref}`thm-st-kk`; whirly amenability of $N_A$ implies its
extreme amenability. Part (2) is {prf:ref}`cor-st-closed-preimages` with
$L=Q_A$. For part (3), the quotient in (2) is the group $Q_B$ of
{prf:ref}`thm-cu-stable-general`, and {prf:ref}`prop-cu-finite-k`
shows that it is countable and discrete, finite exactly when both free ranks
are at most one, and gives the order of the finite group and the
nonmetrizability in the other case. When $Q_B$ is finite,
$M(\mathrm{Aut}(A))$ is the translation flow of $Q_B$, by
{prf:ref}`thm-cu-stable-general` and {prf:ref}`prop-ea-normal`.
Finally, $\mathrm{Aut}(A)$ is amenable if and only if
$\mathrm{Aut}(K_0(A))$ and $\mathrm{Aut}(K_1(A))$ are, by
{prf:ref}`cor-st-amenability-k-groups`; for finitely generated groups
this means that both free ranks are at most one, as recorded in
[](#sec-st-computations).
:::

:::{prf:example}
:label: ex-lupini-stable-cuntz

For $2\leq n<\infty$, the stabilised Cuntz algebra $\mathcal{O}_n\otimes\mathcal{K}$
satisfies the UCT, with $K_0=\mathbb{Z}/(n-1)$ and $K_1=0$. When $K_1(A)=0$
the total K-theory quotient reduces to $\mathrm{Aut}(K_0(A))$, so
$M(\mathrm{Aut}(\mathcal{O}_n\otimes\mathcal{K}))$ is the translation flow of
the group $(\mathbb{Z}/(n-1))^\times$ of units of $\mathbb{Z}/(n-1)$; for
$\mathcal{O}_\infty\otimes\mathcal{K}$, where $K_0=\mathbb{Z}$, it is the
two-point group $\{1,-1\}$ {cite}`LupiniCuntz2026`. In particular, the
automorphism groups of $\mathcal{O}_2\otimes\mathcal{K}$ and
$\mathcal{O}_3\otimes\mathcal{K}$ are extremely amenable.
:::

:::{prf:proof}
By {prf:ref}`cor-cu-k1zero` the quotient is $\mathrm{Aut}(K_0(A))$ when
$K_1(A)=0$, and {prf:ref}`cor-cu-cuntz-stable` computes the universal
minimal flows: $(\mathbb{Z}/(n-1))^\times$ for $2\leq n<\infty$, and
$\{1,-1\}$ for $\mathcal{O}_\infty\otimes\mathcal{K}$. For $n=2$ and $n=3$ the
group $(\mathbb{Z}/(n-1))^\times$ is trivial.
:::

(sec-st-computations)=
## Explicit $K$-theoretic computations

### The existing finitely generated computation

The discreteness, finite-rank criterion, and finite cardinality formula
for finitely generated $K$-groups are
{prf:ref}`prop-cu-finite-k`. The stabilised Cuntz flows and
their table are {prf:ref}`cor-cu-cuntz-stable`; we do not reproduce
them. The additional amenability criterion here is
{prf:ref}`cor-st-amenability-k-groups`: in the finitely generated
family amenability is equivalent to both free ranks being at most one.
We now turn to infinite invariants and extensions of the existing
Prüfer and vector-space examples.

(sec-st-stable-stabilizers)=
## Pure-state stabilisers of stable Kirchberg algebras

We now return to a stable Kirchberg algebra $A$, without UCT. Write $H=\operatorname{Aut} (A,\varphi)$, $N=N_A$, and $L=H\cap N$. The norm-unitary theorem gives a direct proof once the relative inner density is established.

:::{prf:lemma} Lemma 7.1 of {cite}`LupiniStable2026`
:label: lem-st-stable-u0-density

For every stable Kirchberg algebra $A$,

$$
N_A=\overline{\operatorname{Ad} U_0(1+A)},
$$

where $U_0(1+A)$ denotes the component of one in the scalar-part-one
unitaries of the minimal unitisation.
:::

:::{prf:proof}
Write $A\cong B\otimes\mathcal K$ with $B$ a unital Kirchberg algebra, by
Brown's theorem ({prf:ref}`thm-brown-stable-isomorphism`); compare the proof of
{prf:ref}`thm-st-kernel-ea`.
The strict-density assertion of {prf:ref}`thm-st-multiplier-whirly`
makes $U_0(1+A)=U_1(A)_0$ strictly dense in $U(M(A))$.
Continuity of the adjoint map, {prf:ref}`lem-st-adjoint`, then gives
the equality of the two point-norm closures. Only the strict-density
part of that theorem is used here.
:::

:::{prf:lemma} Lemma 7.2 of {cite}`LupiniStable2026`
:label: lem-st-state-projections

For every pure state $\varphi$ of $A$, there
is an increasing projection approximate identity $(e_n)$ with $\varphi(e_n)=1$.
:::

:::{prf:proof}
Choose a nonzero projection $p\in A$. The irreducible GNS representation is
faithful. Kadison unitary transitivity in $A^+$ therefore gives a unitary
moving the cyclic vector into the range of $\pi_\varphi(p)$. Conjugating $p$
back gives a projection $e_0\in A$ with $\varphi(e_0)=1$. The hereditary
algebra $(1-e_0)A(1-e_0)$ has real rank zero and an increasing projection
approximate identity $(f_n)$. Set $e_n=e_0+f_n$. These projections
approximate the diagonal corners of every element. For an off-diagonal
corner $x=e_0a(1-e_0)$, one has

$$
\left\|x(1-f_n)\right\|^2
=\left\|(1-f_n)x^*x(1-f_n)\right\|\longrightarrow0.
$$

The other corner is similar. Thus $(e_n)$ is an approximate identity of $A$,
and every $e_n$ fixes the cyclic vector.
:::

:::{prf:lemma} Lemma 7.3 of {cite}`LupiniStable2026`
:label: lem-st-stable-marked-inner

Put

$$
D_\varphi=\{a\in A:\varphi(aa^*)=\varphi(a^*a)=0\},\qquad  W^{(0)}=\{u\in
U_1(D_\varphi):[u]=0\in K_1(D_\varphi)\}.
$$

Then $L=\overline{\operatorname{Ad} W^{(0)}}$.
:::

:::{prf:proof}
Fix $\alpha\in L$, a finite test set $F\subset A$, and a tolerance. Apply
Property 1.2 of {cite}`KishimotoOzawaSakai2003`, which holds for every $C^*$-algebra by
Theorems 3.1 and 4.3 of that paper, to $(F,\varphi)$, obtaining additional tests and a
tolerance for exact correction of equivalent pure states. The essentiality
hypothesis holds: the faithful irreducible image of a simple purely infinite
algebra contains no nonzero compact operators. By {prf:ref}`lem-st-stable-u0-density`, choose $v\in U_0(1+A)$ whose conjugation
approximates $\alpha$ on both sets of tests. Property 1.2 supplies $w\in
U_0(1+A)$ such that

$$
\varphi\operatorname{Ad} v=\varphi\operatorname{Ad} w,\qquad  \operatorname{Ad} w\approx\mathrm{id}\text{ on }F.
$$

A unitary path in $A^+$ can be normalised continuously by its scalar
quotient, so the scalar part can be kept equal to one. Then $z=vw^*$ lies in
$U_0(1+A)$, its conjugation fixes $\varphi$, and $\operatorname{Ad} z$ approximates $\alpha$ on $F$. Purity gives $\pi_\varphi(z)\xi_\varphi=e^{it}\xi_\varphi$ for
some real $t$.

Use the projections from {prf:ref}`lem-st-state-projections` and put

$$
q_n=\exp(-it e_n),\qquad u_n=zq_n.
$$

The unitaries $u_n$ have scalar part one, belong to $U_0(1+A)$, and fix $\xi_\varphi$. Moreover, $q_n\to e^{-it}1$ strictly, so $\operatorname{Ad} u_n\to\operatorname{Ad} z$
point-norm. Both $u_n-1$ and its adjoint annihilate $\xi_\varphi$; hence $u_n-1\in D_\varphi$. The nonzero hereditary algebra $D_\varphi$ is full in $A$, and its inclusion induces a $K_1$-isomorphism. Thus $[u_n]=0$ also in $K_1(D_\varphi)$, proving the required density. Conversely, every element of $\operatorname{Ad} W^{(0)}$ fixes $\varphi$ and is multiplier inner, so belongs to $L$.
:::

:::{prf:theorem} Theorem 7.4 of {cite}`LupiniStable2026`
:label: thm-st-stable-marked-kernel

For every stable Kirchberg algebra $A$ and
every pure state $\varphi$, the group $\operatorname{Aut}(A,\varphi)\cap N_A$ is whirly
amenable.
:::

:::{prf:proof}
Kadison transitivity makes $D_\varphi$ nonzero, and simplicity
makes this hereditary algebra full. It is $\sigma$-unital by
separability. If it had an identity $e$, its bidual support would be
$1-s_\varphi$, where $s_\varphi$ is the minimal support projection
of the pure state. For $a\in A$ with $\varphi(a)\ne0$,

$$
 (1-e)a(1-e)=\varphi(a)(1-e)\in A.
$$

Thus $1-e\in A$ and $1\in A$, contradicting nonzero stability.
So $D_\varphi$ is nonunital. Zhang's dichotomy (Theorem 1.2(i) of {cite}`Zhang1992`) makes it stable, and
Brown's theorem (Theorem 2.8 of {cite}`Brown1977`) identifies it stably with
$A$. Choosing a
nonzero projection in $D_\varphi$ expresses it as $C\otimes\mathcal K$
for a unital nuclear Kirchberg corner $C$. The stable component
identification makes $W^{(0)}=U_1(D_\varphi)_0$. {prf:ref}`thm-st-v`
therefore makes $W^{(0)}$ whirly amenable in norm. Its continuous
adjoint image is point-norm dense in $L$ by
{prf:ref}`lem-st-stable-marked-inner`. Dense-image permanence proves the
assertion. No extension of a corner automorphism is required.
:::

:::{prf:corollary} Corollary 7.5 of {cite}`LupiniStable2026`
:label: cor-st-stable-stabilizer-umf

Let $A$ be a stable Kirchberg algebra, $Q_A=\operatorname{Aut}(A)/N_A$, and $H=\operatorname{Aut}(A,\varphi)$ for a pure state $\varphi$.
Restriction of the quotient map is an open continuous surjection $H\to Q_A$
with whirly amenable kernel. In particular,

$$
M(H)\cong(q_A|_H)^*M(Q_A),\qquad bH\cong bQ_A.
$$

The restriction of $M(\operatorname{Aut}(A))$ to $H$ is itself universal minimal. The
groups $H$, $\operatorname{Aut}(A)$, and $Q_A$ are simultaneously extremely amenable, and
simultaneously amenable.
They are also simultaneously whirly amenable; if $Q_A$ is
non-Archimedean, in particular under UCT, this occurs exactly when $Q_A=1$.
:::

:::{prf:proof}
For $\alpha\in\operatorname{Aut}(A)$, pure-state homogeneity (Theorem 2.1 of {cite}`KishimotoOzawaSakai2003`)
gives $\beta\in\operatorname{AInn}_0(A)\subseteq N_A$ with $\varphi\alpha\beta=\varphi$. Thus $\alpha\beta\in H$ represents
the same quotient element as $\alpha$, proving surjectivity. The Polish open
mapping theorem gives openness. Apply {prf:ref}`thm-st-stable-marked-kernel`
and {prf:ref}`prop-st-transfer`, including its whirly-amenability
assertion. {prf:ref}`lem-st-nonarch-whirly` gives the criterion when $Q_A$
is non-Archimedean. The same transfer theorem for $\operatorname{Aut}(A)$
identifies both minimal flows with the indicated pullbacks. Surjectivity of $H\to Q_A$ gives the assertion about restriction.
:::

:::{prf:theorem} Theorem D of {cite}`LupiniStable2026`
:label: thm-st-stable-stabilizer

Let $A$ be a stable Kirchberg algebra,
without UCT, and let $\varphi$ be a pure state. Then

$$
\operatorname{Aut}(A,\varphi)\cap N_A
$$

is whirly amenable. Restriction of the quotient map to $H_\varphi=\operatorname{Aut} (A,\varphi)$ is an open surjection onto $Q_A=\operatorname{Aut}(A)/N_A\cong KL(A,A)^\times$, and

$$
M(H_\varphi)\cong(q_A|_{H_\varphi})^*M(Q_A),\qquad  bH_\varphi\cong bQ_A.
$$

In particular, restricting $M(\operatorname{Aut}(A))$ to $H_\varphi$ gives its universal
minimal flow.
The groups $H_\varphi$, $\operatorname{Aut}(A)$, and $Q_A$ are simultaneously whirly
amenable. Under UCT, this occurs exactly when $Q_A$ is trivial.
:::

:::{prf:proof}
Combine {prf:ref}`thm-st-stable-marked-kernel` and {prf:ref}`cor-st-stable-stabilizer-umf`.
:::

(sec-st-geometric)=
## Direct sums and zero-dimensional fields

Throughout this section, $B$ is a stable
Kirchberg algebra such that $E=\operatorname{Aut}(B)$ is extremely amenable. By {prf:ref}`thm-st-kk`, this is equivalent to extreme amenability of $KL(B,B)^\times$; under UCT it is equivalent to extreme amenability of $\operatorname{Aut} _\Lambda(\underline K(B))$. The hypothesis holds, in particular, for $B=\mathcal{O}_2\otimes\mathcal{K}$ and $B=\mathcal{O}_3\otimes\mathcal{K}$.
These two examples have $E=N_B$ whirly amenable. More generally, whenever
$E$ is whirly amenable the coordinate and field kernels below have that
stronger property. We retain the extreme-amenability hypothesis for the
general UMF formulas.

### Permutations of summand ideals

:::{prf:proposition} Proposition 8.1 of {cite}`LupiniStable2026`
:label: prop-st-direct-sum

For a nonempty finite or countable set $I$,

$$
\operatorname{Aut}(c_0(I,B))\cong E^I\rtimes\operatorname{Sym}(I)
$$

as topological groups, with the product topology on $E^I$ and the pointwise
topology on $\operatorname{Sym}(I)$. Consequently

$$
M(\operatorname{Aut}(c_0(I,B)))\cong M(\operatorname{Sym}(I)).
$$

If $E$ is whirly amenable, then the normal coordinate kernel $E^I$ is
whirly amenable.
:::

:::{prf:proof}
The coordinate ideals are exactly the minimal nonzero ideals, so an
automorphism permutes them. After specifying a permutation $\sigma$, the
restrictions are automorphisms $\gamma_j\in E$, and the formula is

$$
(\alpha a)_j=\gamma_j(a_{\sigma^{-1}(j)}).
$$ (eq-st-sum-action)

Conversely this formula defines an automorphism for any such data.

For a norm-one element supported in a single coordinate, images supported in
different coordinates have distance one. Thus point-norm convergence forces
eventual agreement on the image of each coordinate, proving continuity of
the permutation map. Once the relevant permutation coordinates agree,
testing supported elements gives point-norm convergence of each $\gamma_j$.
Conversely, coordinate convergence and eventual agreement of the
permutations give convergence on finitely supported elements. These are
dense in $c_0(I,B)$, and the maps are isometric, so convergence holds
everywhere. This proves the topological identification.

The kernel $E^I$ is extremely amenable by {prf:ref}`lem-st-products`. Apply
{prf:ref}`prop-st-transfer`.
The whirly assertion follows from the stronger part of {prf:ref}`lem-st-products`.
:::

:::{prf:corollary} Corollary 8.2 of {cite}`LupiniStable2026`
:label: cor-st-direct-sum-bohr-general

For every nonzero simple stable $C^*$-algebra $C$ and every nonempty set $I$, put $E=\operatorname{Aut}(C)$. With the
coordinate-permutation action on $(bE)^I$, one has

$$
b\operatorname{Aut}(c_0(I,C))\cong
\begin{cases}
(bE)^I\rtimes\operatorname{Sym}(I), & I\text{ finite}, \\
1, & I\text{ infinite}.\end{cases}
$$

Thus every infinite direct sum is minimally almost periodic, with no
separability, nuclearity, or amenability assumption. If $E$ is
amenable, then $\operatorname{Aut}(c_0(I,C))$ is amenable for every $I$. When $C$ is a
stable Kirchberg algebra, this last hypothesis is equivalent to amenability
of $KL(C,C)^\times$.
:::

:::{prf:proof}
The algebraic and topological parts of the proof of {prf:ref}`prop-st-direct-sum` use only that $C$ is nonzero and simple; using nets in the
possibly nonmetrizable case, they give

$$
\operatorname{Aut}(c_0(I,C))\cong E^I\rtimes\operatorname{Sym}(I)
$$

for every nonempty $I$. If $I$ is infinite, apply {prf:ref}`cor-st-wreath-minap`.

Suppose that $I$ is finite. The canonical homomorphism

$$
E^I\rtimes\operatorname{Sym}(I)\longrightarrow(bE)^I\rtimes\operatorname{Sym}(I)
$$

has dense image and compact target. To verify its universal property, let $\rho:E^I\rtimes\operatorname{Sym}(I)\to K$ be a continuous homomorphism to a compact
group. By {prf:ref}`lem-st-bohr-finite-products`, the restriction of $\rho$ to
$E^I$ extends uniquely to a continuous homomorphism $\bar\rho:(bE)^I\to K$.
The conjugacy relations with the finite coordinate-permutation subgroup
continue to hold on $(bE)^I$, by density. Consequently

$$
(x,\sigma)\longmapsto  \bar\rho(x)\rho(1,\sigma)
$$

is the unique extension of $\rho$ to $(bE)^I\rtimes\operatorname{Sym}(I)$, proving the
finite formula.

Finally, if $E$ is amenable, then $E^I$ is amenable by {prf:ref}`lem-st-amenable-products`. The finitary permutations form a dense directed
union of finite groups in $\operatorname{Sym}(I)$, so that group is amenable by the same
lemma. {prf:ref}`lem-st-amenable-extensions` now proves amenability of the
semidirect product. The last assertion is {prf:ref}`cor-st-kirchberg-amenability-no-uct`.
:::

For finite $I$, the UMF is the regular $|I|!$-point flow of $\operatorname{Sym}(I)$. For $I=\mathbb{N}$, Glasner–Weiss {cite}`GlasnerWeiss2002,Glasner2002Orders` identify $M(\operatorname{Sym}(\mathbb{N}))$ with the compact subspace $\operatorname{LO}(\mathbb{N})\subseteq2^{\mathbb{N}\times\mathbb{N}}$ of strict linear orders. The action is

$$
i<_{\alpha\cdot L}j  \quad\Longleftrightarrow\quad
\sigma_\alpha^{-1}(i)<_L\sigma_\alpha^{-1}(j).
$$

This also specifies the action of the full algebra automorphism group.

For any closed subgroup $P\leq\operatorname{Sym}(\mathbb{N})$, its preimage under the
permutation map is a closed Polish group $E^\mathbb{N}\rtimes P$ with UMF $M(P)$. Thus the construction transfers other known permutation-group
computations.

### Continuous fields over zero-dimensional spaces

:::{prf:lemma} Lemma 8.3 of {cite}`LupiniStable2026`
:label: lem-st-continuous-maps

If $X$ is compact and zero-dimensional and $E$
is extremely amenable, respectively whirly amenable, then $C(X,E)$, with
the compact-open group topology, has the corresponding property.
:::

:::{prf:proof}
For each finite clopen partition $\mathcal{P}$ of $X$, the maps constant on
its parts form a subgroup isomorphic to $E^{|\mathcal{P}|}$. These subgroups
are extremely amenable and directed by refinement. They have dense union:
uniform continuity and a finite clopen refinement allow a continuous map to
be approximated by choosing its value at one point of each part. Apply {prf:ref}`lem-st-products`.
If $E$ is whirly amenable, those finite products are whirly amenable, so
the stronger part of the same lemma applies.
:::

:::{prf:proposition} Proposition 8.4 of {cite}`LupiniStable2026`
:label: prop-st-field

For nonempty compact metrizable zero-dimensional $X$,

$$
\operatorname{Aut}(C(X)\otimes B)  \cong C(X,E)\rtimes\operatorname{Homeo}(X)
$$

topologically. Hence

$$
M(\operatorname{Aut}(C(X)\otimes B))\cong M(\operatorname{Homeo}(X)).
$$

If $E$ is whirly amenable, then the normal field kernel $C(X,E)$ is
whirly amenable.
:::

:::{prf:proof}
Write $C(X)\otimes B=C(X,B)$. Since $B$ is simple, the primitive ideals are
the kernels of the evaluations at points of $X$. An automorphism induces a
homeomorphism $h$ of $X$. Its fiber maps give

$$
(\alpha f)(x)=\gamma_x(f(h^{-1}(x))),\qquad  \gamma_x\in E.
$$

For a constant section $a$, the function $x\mapsto\gamma_x(a)=\alpha(a)(x)$
is continuous. Thus $x\mapsto\gamma_x$ is point-norm continuous. Conversely
this formula for continuous $\gamma$ and $h$ defines an automorphism.

We check the topology. If $U$ is clopen and $\left\|a\right\|=1$, then

$$
\left\|\alpha(1_Ua)(x)\right\|=1_{h(U)}(x).
$$

Point-norm closeness less than one forces equality of these supports.
Agreement on finite clopen partitions describes the topology of $\operatorname{Homeo}(X)$,
so the quotient map is continuous. The pullback map $h\mapsto(f\mapsto
f\circ h^{-1})$ is a continuous section.

On the kernel, convergence is uniform on $X$ in each point-norm test $a\in B$, by constant sections. These tests describe the compact-open topology on $C(X,E)$. They also imply convergence on arbitrary sections: approximate the
compact range of a section by finitely many values in $B$, and use the
isometry of all fiber maps. The semidirect product identification is
therefore topological. {prf:ref}`lem-st-continuous-maps` makes the kernel
extremely amenable, so {prf:ref}`prop-st-transfer` applies.
The same lemma gives whirly amenability of the kernel when $E$ is whirly
amenable.
:::

If $X$ is the Cantor set, let $\mathcal{F}(X)$ be the Vietoris hyperspace of
nonempty closed subsets. Let $\Phi(X)\subseteq\mathcal{F}(\mathcal{F}(X))$
be the space of chains maximal under inclusion. Glasner–Weiss (Theorem
6.1 of {cite}`GlasnerWeiss2003`) prove that $\Phi(X)$ is the universal minimal flow of $\operatorname{Homeo} (X)$. Thus the flow in {prf:ref}`prop-st-field` is

$$
\alpha\cdot\mathcal{C}=\{h_\alpha(F):F\in\mathcal{C}\}.
$$

This is a compact metrizable flow. Zero-dimensionality was used essentially
in the kernel argument; no extension to arbitrary compact bases is asserted.

:::{prf:corollary} Corollary 8.5 of {cite}`LupiniStable2026`
:label: cor-st-geometric-bohr

Under the hypotheses of this section, one has

$$
b\operatorname{Aut}(c_0(I,B))\cong\operatorname{Sym}(I)  \quad\text{for finite nonempty }I,
$$

while

$$
b\operatorname{Aut}(c_0(\mathbb{N},B))=1,  \qquad  b\operatorname{Aut}(C(2^{\mathbb{N}})\otimes B)=1.
$$

Thus the last two automorphism groups have nontrivial universal minimal
flows but no nontrivial continuous homomorphisms to compact groups.
:::

:::{prf:proof}
{prf:ref}`prop-st-transfer` reduces the three Bohr compactifications to
those of $\operatorname{Sym}(I)$, $\operatorname{Sym}(\mathbb{N})$, and $\operatorname{Homeo}(2^{\mathbb{N}})$,
respectively. The finite case is immediate.

The countable direct-sum assertion also follows, without the extreme-amenability hypothesis, from {prf:ref}`cor-st-direct-sum-bohr-general`. For the Cantor-field group, use Tsankov's description of the irreducible
continuous unitary representations of the automorphism group of an
$\omega$-categorical structure with weak elimination of imaginaries: each is
induced from an irreducible representation of the automorphism group of a
finite algebraically closed substructure (Corollary 5.2 of {cite}`Tsankov2012`). The countable atomless Boolean algebra, whose
automorphism group is $\operatorname{Homeo}(2^{\mathbb{N}})$, is one of the structures
covered there, as the discussion following that corollary records. An
induced representation is finite dimensional only if the inducing subgroup
has finite index; every finite subalgebra larger than $\{0,1\}$ has
infinitely many conjugates, while the subalgebra $\{0,1\}$ gives only the
trivial representation. Hence the group has no nontrivial finite-dimensional
continuous unitary representation. By the Peter–Weyl theorem its Bohr
compactification is trivial.
:::

:::{prf:corollary} Corollary 8.6 of {cite}`LupiniStable2026`
:label: cor-st-geometric-amenability

For every nonempty finite or countable set
$I$, the group $\operatorname{Aut}(c_0(I,B))$ is amenable and its universal minimal flow
is uniquely ergodic. For $I=\mathbb{N}$, the unique measure on $\operatorname{LO}(\mathbb{N})$ is the uniform random-order measure, characterised by

$$
\mu\{L:L|_F=\ell\}=\frac1{|F|!}
$$

for every finite $F\subseteq\mathbb{N}$ and every linear order $\ell$ on $F$. In contrast, $\operatorname{Aut}(C(2^{\mathbb{N}})\otimes B)$ is nonamenable. Thus the
two infinite geometric examples in {prf:ref}`cor-st-geometric-bohr` are
both minimally almost periodic, but lie on opposite sides of amenability.
:::

:::{prf:proof}
The finitary permutations form a dense directed union of finite groups in $\operatorname{Sym}(\mathbb{N})$, so $\operatorname{Sym}(\mathbb{N})$ is amenable. Invariance forces all $|F|!$ orders on each finite set $F$ to have equal mass; these compatible
finite distributions define the random-order measure and determine it
uniquely. The finite symmetric-group case is Haar measure on the regular
finite flow. The group $\operatorname{Homeo}(2^{\mathbb{N}})$ is nonamenable (remark
following Theorem 6.7 of {cite}`Tsankov2012`). Apply {prf:ref}`prop-st-transfer`, including its unique-measure assertion, to {prf:ref}`prop-st-direct-sum` and {prf:ref}`prop-st-field`.
:::

### Unitisation

:::{prf:lemma} Lemma 8.7 of {cite}`LupiniStable2026`
:label: lem-st-unitization

If $B$ is nonunital and has no characters,
restriction induces a topological isomorphism

$$
\operatorname{Aut}(B^+)\cong\operatorname{Aut}(B).
$$
:::

:::{prf:proof}
The scalar quotient $B^+\to\mathbb{C}$ is the unique character: every
character restricts to either zero or a character on $B$, and the latter is
excluded. Its kernel $B$ is therefore characteristic. Restriction is inverse
to $\alpha(b+\lambda1)=\alpha(b)+\lambda1$. Both operations are point-norm
continuous.
:::

Stable Kirchberg algebras, their sums and fields here, and nonzero
stable AF algebras have no characters. Their automorphism conclusions
therefore persist for minimal unitisations. In particular this verifies
the unitisation assertion in {prf:ref}`thm-st-geometric`. Weighted
states on sums of unital fibers are treated in {cite}`LupiniUnital2026`.

:::{prf:theorem} Theorem E of {cite}`LupiniStable2026`
:label: thm-st-geometric

Let $B$ be a stable Kirchberg algebra such that $\operatorname{Aut} (B)$ is extremely amenable. For a nonempty finite set $I$, for $\mathbb{N}$,
and for the Cantor set $X$, respectively,

$$
\begin{aligned}
M(\operatorname{Aut}(c_0(I,B)))&\cong\operatorname{Sym}(I), \\
M(\operatorname{Aut}(c_0(\mathbb{N},B)))&\cong\operatorname{LO}(\mathbb{N}), \\
M(\operatorname{Aut}(C(X)\otimes B))&\cong\Phi(X).
\end{aligned}
$$

Their Bohr compactifications are

$$
\begin{aligned}
b\operatorname{Aut}(c_0(I,B))&\cong\operatorname{Sym}(I), \\
b\operatorname{Aut}(c_0(\mathbb{N},B))&=1, \\
b\operatorname{Aut}(C(X)\otimes B)&=1.
\end{aligned}
$$

The actions are induced by the permutations of summand ideals and the
homeomorphisms of $X$. In particular the formulas apply to both $B=\mathcal{O}_2\otimes\mathcal{K}$ and $B=\mathcal{O}_3\otimes\mathcal{K}$. Here $\operatorname{LO}(\mathbb{N})$ is the space of linear orders, and $\Phi(X)$ the space of
maximal chains of nonempty closed subsets. The computations also hold after
unitisation. The groups $\operatorname{Aut}(c_0(I,B))$, for finite nonempty $I$ and for $I=\mathbb{N}$, are amenable and their universal minimal flows are uniquely
ergodic; on $\operatorname{LO}(\mathbb{N})$ the unique measure is the uniform random-order
measure. In contrast, $\operatorname{Aut}(C(X)\otimes B)$ is nonamenable. Thus the two
infinite geometric groups are both minimally almost periodic, although only
the direct-sum group is amenable. The direct-sum Bohr conclusion also extends beyond this class: {prf:ref}`cor-st-direct-sum-bohr-general`
computes it for every nonzero simple stable $C^*$-algebra $C$ and every index set $I$. It is $(b\operatorname{Aut}(C))^I\rtimes\operatorname{Sym}(I)$ for finite $I$ and trivial for
infinite $I$, without separability, nuclearity, or amenability assumptions. Moreover, amenability of $\operatorname{Aut}(C)$ implies amenability of the
direct-sum automorphism group.
:::

:::{prf:proof}
The hypothesis holds for
$B=\mathcal{O}_2\otimes\mathcal{K}$ and $B=\mathcal{O}_3\otimes\mathcal{K}$, as recorded at the
start of this section. By {prf:ref}`prop-st-direct-sum` and {prf:ref}`prop-st-field`, the
universal minimal flows of $\operatorname{Aut}(c_0(I,B))$ and $\operatorname{Aut}(C(X)\otimes B)$ are those of
$\operatorname{Sym}(I)$ and $\operatorname{Homeo}(X)$, through the permutation of summand ideals and the
induced homeomorphism of $X$. For finite $I$ this is the regular flow of
$\operatorname{Sym}(I)$. For $I=\mathbb{N}$ and for the Cantor set it is $\operatorname{LO}(\mathbb{N})$ and
$\Phi(X)$, by the results of Glasner and Weiss recalled above
{cite}`GlasnerWeiss2002,Glasner2002Orders` and Theorem 6.1 of {cite}`GlasnerWeiss2003`.
The Bohr compactifications are computed in {prf:ref}`cor-st-geometric-bohr`, and
amenability, unique ergodicity and nonamenability in
{prf:ref}`cor-st-geometric-amenability`. {prf:ref}`lem-st-unitization` and the paragraph
following it give the statements after unitisation. The final assertions, for
nonzero simple stable $C$, are {prf:ref}`cor-st-direct-sum-bohr-general`.
:::

:::{prf:theorem} Lupini, Theorem E of {cite}`LupiniStable2026`
:label: thm-lupini-stable-geometric

Let $B$ be a stable Kirchberg algebra whose automorphism group is extremely
amenable, such as $\mathcal{O}_2\otimes\mathcal{K}$. For a nonempty finite set
$I$ and for the Cantor set $X$,

$$
\begin{gathered}
M(\mathrm{Aut}(c_0(I,B)))\cong\mathrm{Sym}(I),\qquad
M(\mathrm{Aut}(c_0(\mathbb{N},B)))\cong\mathrm{LO}(\mathbb{N}),\\
M(\mathrm{Aut}(C(X)\otimes B))\cong\Phi(X),
\end{gathered}
$$

with the actions induced by permutations of the summands and by
homeomorphisms of $X$.
:::

:::{prf:proof}
By {prf:ref}`prop-st-direct-sum`,
$M(\mathrm{Aut}(c_0(I,B)))\cong M(\mathrm{Sym}(I))$. For finite $I$ this is
$\mathrm{Sym}(I)$, as for every compact group
({prf:ref}`prop-ea-normal`), and for $I=\mathbb{N}$ it is
$\mathrm{LO}(\mathbb{N})$ by {prf:ref}`thm-glasner-weiss`. By
{prf:ref}`prop-st-field`,
$M(\mathrm{Aut}(C(X)\otimes B))\cong M(\mathrm{Homeo}(X))$, which is $\Phi(X)$
for the Cantor set $X$ by {prf:ref}`thm-gw-cantor`.
:::

(sec-st-unitaries)=
## Stable nuclear norm-unitary groups

For this section $A$ denotes a unital coefficient algebra and
$B=A\otimes\mathcal K$ its stabilisation. No separability of $A$ is
assumed. In the notation of Section 1 of {cite}`LupiniStable2026`, the group under
study is $V_B=U_1(B)_0$; the coefficient
algebra supplies the finite matrix corners, not a claim about norm
amenability of $U(A)$.

We use throughout two standard identifications, valid for every stable
$C^*$-algebra $B$. Writing $\lambda:B^+\to\mathbb C$ for the scalar quotient,
evaluation and normalization give the topological direct product

$$
 U(B^+)\cong\mathbb T\times W_B,\qquad
 u\longmapsto(\lambda(u),\lambda(u)^{-1}u),
$$ (eq-st-scalar-splitting)

with inverse $(z,w)\mapsto zw$; and stability identifies the component
group of $W_B$ with $K$-theory,

$$
 W_B/V_B\cong K_1(B)_{\mathrm{disc}}
$$ (eq-st-component-identification)

Section 8.1 of {cite}`Blackadar1998`, the quotient being discrete because $V_B$
is open: every sufficiently small norm neighbourhood of the identity
consists of unitaries admitting logarithms in $B$. When $B=A\otimes\mathcal K$ we
write $K_1(B)=K_1(A)$.

For the norm metric $d(u,v)=\left\|u-v\right\|$, multiplication on either
side and inversion are isometries. A bounded family $\mathcal F$ of
functions is uniformly equicontinuous and bounded (UEB) if it is
bounded in supremum norm and has a common modulus of uniform continuity.
For a general topological group, UEB means uniformly bounded and
equicontinuous for the right uniformity: for each $\varepsilon>0$
there is an identity neighbourhood $V$ such that
$\left|f(vg)-f(g)\right|<\varepsilon$ for all $f\in\mathcal F$,
$v\in V$, and $g\in G$.
A net $\mu_i$ of Borel probabilities is asymptotically left invariant
in the UEB topology if, for each $g$ and each such $\mathcal F$,

$$
 \sup_{f\in\mathcal F}
 \left|\int f(gx)\,d\mu_i(x)-\int f(x)\,d\mu_i(x)\right|\longrightarrow0.
$$

A net $(\mu_i)$ is a Lévy net if, for every open identity
neighbourhood $V$ and every net of Borel sets $B_i$ with
$\liminf_i\mu_i(B_i)>0$, one has $\mu_i(VB_i)\to1$.
In a metric group this is the usual concentration property at every
fixed positive radius. A Lévy group is a group admitting an increasing
directed family of compact subgroups with dense union whose normalised
Haar probabilities form a Lévy net; for Polish groups and sequences
this is the notion already used in [](#sec-st-dynamics).

:::{prf:theorem} Concentration criterion, Theorem 10.1 of {cite}`LupiniStable2026`
:label: thm-st-schneider

If a Hausdorff topological group admits a Lévy net of Borel
probability measures converging to invariance in the UEB topology,
then it is whirly amenable.
:::

:::{prf:proof}
The general assertion is Corollary 5.7 of {cite}`Schneider2019`.
We give a direct proof for the compactly supported regular probabilities
used in this paper, including the assertion about all invariant measures.

First, compactness and joint continuity of a compact $G$-flow $X$
imply that, for every real $f\in C(X)$, the orbit functions
$g\mapsto f(gx)$, as $x$ varies over $X$, form a UEB family.
Fix $x_0\in X$ and push $\mu_i$ forward by $g\mapsto gx_0$.
UEB convergence to left invariance makes every weak-* cluster point
of these probabilities $G$-invariant. Such a cluster point exists
by compactness of the space of regular probabilities on $X$.
This proves amenability.

We next record the consequence of concentration that, for every
real UEB family $\mathcal F$,

$$
 \sup_{a\in\mathcal F}
 \int\left|a-\int a\,d\mu_i\right|^2d\mu_i\longrightarrow0.
$$ (eq-st-levy-variance)

Indeed, choose a median $m_i(a)$ of each $a$. The two sets
$\{a\leq m_i(a)\}$ and $\{a\geq m_i(a)\}$ have measure at least
$1/2$. Given $\varepsilon>0$, choose an identity neighbourhood
$V$ for which the oscillation of every $a\in\mathcal F$ on each
pair $(vg,g)$ is below $\varepsilon$. The Lévy property makes
the measures of both $V$-neighbourhoods tend to one, uniformly
over all these sets. This convergence is uniform: otherwise, for some
$c>0$, choose at a cofinal set of indices Borel sets $B_i$ with
$\mu_i(B_i)\geq1/2$ and $\mu_i(VB_i)\leq1-c$, and put
$B_i=G$ at the remaining indices, contradicting the Lévy-net
condition. Hence
$\mu_i\{|a-m_i(a)|>\varepsilon\}\to0$ uniformly in $a$.
Uniform boundedness gives convergence of the second moment about
the median to zero. The variance is no larger than that second
moment, proving {eq}`eq-st-levy-variance`.

Now let $\nu$ be any invariant regular probability measure on $X$,
fix $h\in G$ and real $f\in C(X)$, and put

$$
 a_x(g)=f(gx),\qquad b_x(g)=f(hgx).
$$

These functions, for all $x\in X$, form a single UEB family.
By left UEB invariance,

$$
 \sup_{x\in X}\left|\int b_x\,d\mu_i-\int a_x\,d\mu_i\right|\longrightarrow0.
$$

Equation {eq}`eq-st-levy-variance` and

$$
 \int|b_x-a_x|^2d\mu_i
 \leq2\operatorname{Var}_{\mu_i}(a_x)
      +2\operatorname{Var}_{\mu_i}(b_x)
      +\left|\int b_x\,d\mu_i-\int a_x\,d\mu_i\right|^2
$$

therefore give $\sup_x\int|f(hgx)-f(gx)|^2d\mu_i(g)\to0$.
Integrate over $\nu$. Integration of the continuous function on
$\operatorname{supp}\mu_i\times X$ can be interchanged, and
$G$-invariance of $\nu$ yields

$$
 \int_X|f(hx)-f(x)|^2d\nu(x)
 =\int_G\int_X|f(hgx)-f(gx)|^2d\nu(x)d\mu_i(g)
 \longrightarrow0.
$$

The left side is independent of $i$, so it is zero.
A continuous nonnegative function with zero integral vanishes on
$\operatorname{supp}\nu$. Since real continuous functions separate
points and $h$ was arbitrary, every point of this support is fixed
by $G$. This proves whirly amenability.
Extreme amenability follows because every compact flow has an
invariant probability with nonempty support.
:::

### A finite-dimensional correction

We use the following form of published stable uniqueness.

:::{prf:theorem} Dadarlat–Eilers, Theorem 10.2 of {cite}`LupiniStable2026`
:label: thm-st-de

Let $E$ be separable, unital and residually finite dimensional, and
let $D$ be unital. Choose separating finite-dimensional unital
representations $\pi_k$ of $E$, each repeated infinitely often,
and put $\gamma_n=\bigoplus_{k\leq n}\pi_k:E\to M_{r_n}(\mathbb C)$.
If unital nuclear homomorphisms $\varphi,\psi:E\to D$ have equal
classes in $KK_{\mathrm{nuc}}(E,D)$, there are
$t_n\in U(M_{r_n+1}(D))$ such that

$$
 \left\|t_n(\varphi(a)\oplus(\gamma_n(a)\otimes1_D))t_n^*
       -(\psi(a)\oplus(\gamma_n(a)\otimes1_D))\right\|\longrightarrow0
$$

for every $a\in E$.
:::

:::{prf:proof}
This is Corollary 4.6 of {cite}`DadarlatEilers2002`, in its published formulation.
Nuclearity of the source is not a hypothesis. Nuclear homotopies give
equal $KK_{\mathrm{nuc}}$-classes; when either algebra is nuclear,
$KK_{\mathrm{nuc}}$ agrees with $KK$, as explained in
Section 3.1 of {cite}`DadarlatEilers2002`.
:::

:::{prf:lemma} Simultaneous scalar-matrix correction, Lemma 10.3 of {cite}`LupiniStable2026`
:label: lem-st-correction

Let $D$ be unital and nuclear. Given $u_1,\ldots,u_m\in U_0(D)$,
$\varepsilon>0$, and $R\in\mathbb N$, there exist $r\geq R$,
$q_1,\ldots,q_m\in U(r)$, and $t\in U(M_{r+1}(D))$ such that,
on writing

$$
 \lambda_r(P)=\operatorname{diag}(1_D,P\otimes1_D),\qquad
 U_j=\operatorname{diag}(u_j,1_r\otimes1_D),
$$

one has

$$
 \max_j\left\|t^*\lambda_r(q_j)tU_j-\lambda_r(q_j)\right\|<\varepsilon.
$$ (eq-st-correction)
:::

:::{prf:proof}
Take the *full* free-group algebra $E=C^*(\mathbb F_m)$, with
canonical generators $g_j$. It is residually finite dimensional:
Theorem 7 of {cite}`Choi1980` proves this for $m=2$, and the general case
reduces to it: $\mathbb F_m$ embeds as a subgroup of $\mathbb F_2$ for every finite
$m$, full group $C^*$-algebras of subgroups embed, and residual finite
dimensionality passes to $C^*$-subalgebras. For $m=1$ the algebra is
$C(\mathbb T)$, whose evaluations separate points. Define
$\varphi(g_j)=u_j^*$ and $\psi(g_j)=1_D$.
The universal property gives unital homomorphisms, and nuclearity
of the target makes both maps nuclear. Paths $u_j(s)$ from $1$
to $u_j$ define a homotopy

$$
 \Phi:E\longrightarrow C([0,1],D),\qquad
 \Phi(g_j)(s)=u_j(s)^*.
$$

Its target is nuclear, so it is a nuclear homotopy.
Apply {prf:ref}`thm-st-de` to the generators. With
$q_j=\gamma_n(g_j)$ and $t=t_n$, the conclusion is

$$
 \left\|t\operatorname{diag}(u_j^*,q_j\otimes1_D)t^*-\lambda_r(q_j)\right\|
 <\varepsilon.
$$

Conjugate back and multiply on the right by $U_j$ to obtain
{eq}`eq-st-correction`. Finally, replacing $q_j$ by $q_j\oplus1_s$
and $t$ by $t\oplus(1_s\otimes1_D)$ preserves this estimate.
Thus $r$ can be made arbitrarily large.
:::

### Haar averaging by commutators

For the data in {prf:ref}`lem-st-correction`, define

$$
 z_P=t^*\lambda_r(P)t\lambda_r(P)^*\qquad(P\in U(r)).
$$ (eq-st-z)

The map is continuous and $z_1=1$. Connectedness of $U(r)$
therefore puts its entire image in $U_0(M_{r+1}(D))$.
No connectedness assumption on $t$ is needed.

:::{prf:lemma} Haar coupling, Lemma 10.4 of {cite}`LupiniStable2026`
:label: lem-st-haar

Let $\mu$ be the image of Haar probability on $U(r)$ under
{eq}`eq-st-z`. For every $j$, $\mu$ and its right $U_j$-translate
admit a coupling supported on pairs at norm distance less than
$\varepsilon$. Also

$$
 \left\|z_P-z_Q\right\|\leq 2\left\|P-Q\right\|_{\mathrm{op}}
                  \leq2\left\|P-Q\right\|_{\mathrm{HS}}.
$$ (eq-st-lipschitz)

The Hilbert–Schmidt norm here is unnormalized.
:::

:::{prf:proof}
Each $U_j$ commutes with every $\lambda_r(P)$. Direct multiplication
therefore gives

$$
 \begin{split}
 z_P^*z_{Pq_j}U_j
 &=\lambda_r(P)t^*\lambda_r(q_j)t\lambda_r(Pq_j)^*U_j\\
 &=\lambda_r(P)\bigl(t^*\lambda_r(q_j)tU_j\bigr)\lambda_r(Pq_j)^*.
 \end{split}
$$

Equation {eq}`eq-st-correction` makes this element
$\varepsilon$-close to $1$. Consequently

$$
 \sup_P\left\|z_{Pq_j}U_j-z_P\right\|<\varepsilon.
$$ (eq-st-coupling)

Since $P$ and $Pq_j$ have the same Haar law,
$(z_P,z_{Pq_j}U_j)$ is the required coupling.
For {eq}`eq-st-lipschitz`, change the two occurrences of $P$
one at a time and use the norm-one unitary factors.
Scalar matrix inclusion in $M_r(D)$ is isometric, independently
of $D$.
:::

:::{prf:lemma} Lemma 10.5 of {cite}`LupiniStable2026`
:label: lem-st-unitary-levy

Haar probability on $U(r)$, with unnormalized Hilbert–Schmidt
distance, is a Lévy family as $r\to\infty$.
:::

:::{prf:proof}
The assertion for $SU(r)$ is the classical concentration theorem;
see Example 2.5 of {cite}`GiordanoPestov2007`, and Theorem 5.17 of {cite}`Meckes2019` for a
quantitative form that covers $U(r)$ directly. Let $S$ be Haar in $SU(r)$ and let
$\theta$ be independent and uniform on $[-\pi,\pi]$.
Then $P=e^{i\theta/r}S$ is Haar in $U(r)$. Indeed its determinant
is uniform and, conditionally on it, its law is Haar on the
corresponding determinant coset. Moreover

$$
 \left\|P-S\right\|_{\mathrm{HS}}
 =\sqrt r\,|e^{i\theta/r}-1|\leq\pi/\sqrt r.
$$

This coupling transfers concentration to $U(r)$.
:::

### The stable group

:::{prf:theorem} Theorem 10.6 of {cite}`LupiniStable2026`
:label: thm-st-v

For every unital nuclear $A$, the norm group
$V_B=U_1(A\otimes\mathcal K)_0$ is whirly amenable.
:::

:::{prf:proof}
Put $B=A\otimes\mathcal K$ and
$e_k=1_A\otimes\sum_{\ell=1}^k e_{\ell\ell}$.
Fix $v_1,\ldots,v_m\in V_B$, and choose paths $v_j(s)$ from
$1$ to $v_j$. The set of all $v_j(s)-1$ is norm compact in $B$.
It follows that

$$
 x_{j,k}(s)=1+e_k(v_j(s)-1)e_k\longrightarrow v_j(s)
$$

uniformly in $j,s$. For large $k$ these elements are invertible,
and their polar parts have the form

$$
 b_{j,k}(s)=x_{j,k}(s)(x_{j,k}(s)^*x_{j,k}(s))^{-1/2}
          =1-e_k+a_{j,k}(s).
$$

They converge uniformly to $v_j(s)$, start at $1$, and
$a_{j,k}(s)\in U(M_k(A))$. In particular, the endpoints
$a_j=a_{j,k}(1)$ lie in $U_0(M_k(A))$.

Given $\eta>0$, choose $k$ so that
$\left\|1-e_k+a_j-v_j\right\|<\eta/2$.
Apply {prf:ref}`lem-st-correction` and {prf:ref}`lem-st-haar` with
$D=M_k(A)$ and error below $\eta/2$.
The matrix algebra $M_{r+1}(D)$ is a larger corner of $B$, with
its first $D$-block equal to the chosen $e_k$-corner.
Extend each $z_P$ by the identity outside this larger corner.
Its compact image lies in $V_B$.
Equation {eq}`eq-st-coupling` now gives, for each $j$, a coupling
of its Haar image $\mu$ with the right $v_j$-translate of $\mu$
at distance below $\eta$.

Direct the construction by triples $(F,\eta,R)$, with finite
$F\subset V_B$ increasing, $\eta\downarrow0$, and $R\to\infty$,
and require $r\geq R$. For a UEB family with common modulus
$\omega$, the preceding couplings bound the translation error
by $\omega(\eta)$. Thus the resulting net is asymptotically right
invariant in the UEB topology.

The maps defining its measures are uniformly $2$-Lipschitz for
unnormalized Hilbert–Schmidt distance by
{eq}`eq-st-lipschitz`. {prf:ref}`lem-st-unitary-levy` and $r\to\infty$
show that their images form a Lévy net for the norm uniformity
of $V_B$. Push the measures forward by inversion.
Inversion is an isometry and converts right invariance into left
invariance (with $g$ replaced by $g^{-1}$).
{prf:ref}`thm-st-schneider` applies.

The auxiliary source $C^*(\mathbb F_m)$ in {prf:ref}`lem-st-correction`
is separable even when $A$ is not; {prf:ref}`thm-st-de` permits an
arbitrary unital target $D=M_k(A)$. The corner approximation uses
norm compactness of finitely many paths, and the concentrating
probabilities are indexed by a net. Thus the proof requires no
separability assumption on $A$.
:::

:::{prf:remark}
:label: rem-st-stable-essential

The argument takes place in arbitrarily large finite corners of
$A\otimes\mathcal K$. It does not give norm amenability of $U(A)$ or
of a fixed $U(M_k(A))$. Also the matrices $q_j$ represent
$C^*(\mathbb F_m)$; they need not respect additional joint relations
of the original $u_j$. For example, a null-homotopic symmetry
$1-2p$ need not be supplemented by another symmetry.
There is consequently no assertion that projection $K_0$-classes
can be discarded in a fixed matrix corner.
:::

:::{prf:corollary} Nuclearity of stabilisations of unital algebras, Corollary 10.8 of {cite}`LupiniStable2026`
:label: cor-st-nuclearity

Let $B=A\otimes\mathcal K$, with $A$ unital. The following are equivalent:

1. $B$ is nuclear;
2. $V_B$ is norm amenable;
3. $V_B$ is extremely amenable in norm;
4. $V_B$ is whirly amenable in norm;
5. $U((A\otimes\mathcal K)^+)$ is norm amenable.
:::

:::{prf:proof}
Nuclearity passes between $A$ and $A\otimes\mathcal K$, so {prf:ref}`thm-st-v` proves (i)$\Rightarrow$(iv), and
(iv)$\Rightarrow$(iii)$\Rightarrow$(ii) are immediate.
By {eq}`eq-st-scalar-splitting` and {eq}`eq-st-component-identification`
the two quotients of $U(B^+)$ by $V_B$ are abelian, so amenability of
$V_B$ implies (v) by extension stability.
Put $D=(A\otimes\mathcal K)^+$. Norm amenability of $U(D)$ makes $D$
strongly amenable by Theorem 2.6 of {cite}`AlekseevSchmidtThom2025`, hence nuclear by Ozawa's
theorem (Theorem 2.2 of {cite}`AlekseevSchmidtThom2025`). Its ideal $A\otimes\mathcal K$ is nuclear, proving
(v)$\Rightarrow$(i). Alternatively, and directly: the norm
metric on $U(D)$ is bi-invariant, so inversion turns a left-invariant
mean on bounded norm-uniformly continuous functions into a
right-invariant mean on the same space; Paterson's invariant function
space $B_{22}(D)$ consists of functions uniformly continuous for the
relative weak topology (Proposition 3(d) of {cite}`Paterson1991`), hence also for
the norm topology, and restricting the right-invariant mean to
$B_{22}(D)$ and applying Theorem 1 of {cite}`Paterson1991` makes $D$
nuclear. Paterson's criterion is stated for the weak topology on the
unitary group; the norm topology is finer, so the restriction is
legitimate.
:::

:::{prf:remark}
:label: rem-st-ast

{prf:ref}`cor-st-nuclearity` proves the implication from nuclearity to
norm amenability of the unitary group, which is the open direction of
Conjecture 1.1 of {cite}`AlekseevSchmidtThom2025`, for every algebra of the form
$D=(A\otimes\mathcal K)^+$ with $A$ unital and nuclear. For such a $D$ the
quotient tracial state property is automatic. Put $B=A\otimes\mathcal K$,
and let $I$ be a proper closed ideal of $D$. If $I\not\subseteq B$,
then $D=B+I$, so $D/I\cong B/(I\cap B)$ is stable. This is
impossible for the nonzero unital algebra $D/I$. Hence $I\subseteq B$,
and the scalar character $D\to\mathbb C$ descends to a tracial state on
$D/I$. Strong amenability of $(\mathcal O_n\otimes\mathcal K)^+$ was
already observed by Rosenberg {cite}`Rosenberg1977`; the norm
amenability of its unitary group is asked in Section 4.1 of {cite}`AlekseevSchmidtThom2025` and in
Question 9.3 of {cite}`LupiniCuntz2026`, and
{prf:ref}`cor-st-cuntz-norm` answers both.
:::

(sec-st-unitary-flow)=
### The scalar-and-component flow

Applied to $B=A\otimes\mathcal K$, the identifications
{eq}`eq-st-scalar-splitting` and {eq}`eq-st-component-identification` read

$$
 U(B^+)\cong\mathbb T\times W_B,\qquad W_B/V_B\cong K_1(A)_{\mathrm{disc}};
$$

the first is also recalled in Section 5 of {cite}`LupiniCuntz2026`, and the
second can be seen directly by compressing compact paths into finite
matrix corners as in the proof of {prf:ref}`thm-st-v`.

:::{prf:theorem} Theorem B of {cite}`LupiniStable2026`
:label: thm-st-nuclear-norm

If $C$ is unital and nuclear, $V_{C\otimes\mathcal K}$ is whirly amenable in
norm, and

$$
 M(U((C\otimes\mathcal K)^+))\cong\mathbb T\times M(K_1(C)).
$$

The action is through scalar evaluation and the stable component class.
For arbitrary unital $C$, put $B=C\otimes\mathcal K$. Nuclearity of $B$ is equivalent to norm
amenability of $U(B^+)$, and to amenability, extreme amenability, or
whirly amenability of $U_1(B)_0$.
:::

:::{prf:proof}
These two identifications give the continuous open map

$$
 q_U:U((A\otimes\mathcal K)^+)\longrightarrow\mathbb T\times K_1(A),\qquad
 q_U(u)=(\lambda(u),[\lambda(u)^{-1}u]),
$$

with kernel $V_B$. {prf:ref}`thm-st-v`, the kernel reduction in
{prf:ref}`prop-st-transfer`, and the compact-factor rule give

$$
 M(U((A\otimes\mathcal K)^+))=\mathbb T\times M(K_1(A)).
$$

The action is $u\cdot(z,x)=(\lambda(u)z,[\lambda(u)^{-1}u]\cdot x)$.
{prf:ref}`cor-st-nuclearity` gives the nuclearity equivalences.
:::

:::{prf:theorem} Lupini, Theorem B of {cite}`LupiniStable2026`
:label: thm-lupini-stable-norm

Let $C$ be a unital C*-algebra, let $B=C\otimes\mathcal{K}$, with minimal
unitisation $B^+$, and give $U(B^+)$ the norm topology. Then $U(B^+)$ is
amenable if and only if $B$ is nuclear. If $C$ is nuclear, then

$$
M(U(B^+))\cong\mathbb{T}\times M(K_1(C)),
$$

with $K_1(C)$ discrete, and $U(B^+)$ acting through the scalar character of
$B^+$ and the $K_1$-class. For $C=\mathcal{O}_n$, where $K_1=0$, this gives
$M(U((\mathcal{O}_n\otimes\mathcal{K})^+))\cong\mathbb{T}$ for every $n$.
:::

:::{prf:proof}
The first two assertions are {prf:ref}`thm-st-nuclear-norm`. For
$C=\mathcal{O}_n$ one has $K_1(\mathcal{O}_n)=0$ {cite}`Cuntz1981`, so the
second factor is a point.
:::

:::{prf:corollary} Corollary 10.10 of {cite}`LupiniStable2026`
:label: cor-st-unitary-consequences

Let $A$ be unital and nuclear.

1. $W_B$ is whirly amenable exactly when it is extremely amenable,
   and exactly when $K_1(A)=0$.
2. $M(U((A\otimes\mathcal K)^+))$ is metrizable exactly when $K_1(A)$
   is finite. In that case it is $\mathbb T\times K_1(A)$, with translation
   through $q_U$.
3. $bU((A\otimes\mathcal K)^+)\cong\mathbb T\times b(K_1(A))$.
4. The full group $U((A\otimes\mathcal K)^+)$ is amenable and is never
   extremely amenable or whirly amenable.
5. For every compact $U((A\otimes\mathcal K)^+)$-flow $X$ and every
   invariant regular probability measure $\nu$,
   $\operatorname{supp}\nu\subseteq X^{V_B}$; the action on its support
   descends through $q_U$ to $\mathbb T\times K_1(A)$.
:::

:::{prf:proof}
For (i), if $K_1(A)=0$, then $W_B=V_B$, so use
{prf:ref}`thm-st-v`. Conversely, use the quotient by $V_B$;
a nontrivial discrete abelian
group has a nontrivial compact character and cannot be extremely
amenable. For (ii), a finite group is its own UMF, whereas an
infinite discrete group has nonmetrizable UMF {cite}`Pestov2006`.
Statement (iii) follows from
{prf:ref}`prop-st-transfer`. Amenability in (iv) follows by
extensions, and the nontrivial scalar quotient $\mathbb T$ excludes
extreme amenability and hence whirly amenability.
Statement (v) is the whirly-kernel part of {prf:ref}`prop-st-transfer`.
:::

:::{prf:example} Example 10.11 of {cite}`LupiniStable2026`
:label: ex-st-example-1

For a UCT Kirchberg algebra with $K_1(A)=\mathbb Z/2$, the stabilised
norm-unitary UMF is
$\mathbb T\times\mathbb Z/2$; with $K_1(A)=\mathbb Z$ it is
$\mathbb T\times M(\mathbb Z_{\mathrm{disc}})$.
The latter is not the Bohr compactification of $\mathbb Z$.
:::

### The real-rank-zero framework beyond nuclearity

The conditional component-and-flow theorem for stabilisations of
Kirchberg algebras is Theorem 9.1 of {cite}`LupiniCuntz2026`. The theorem below
extends that framework to every separable stable real-rank-zero algebra,
including nonnuclear algebras, and adds the whirly-amenability equivalence
together with separate metrizability and Bohr conclusions. Its whirliness
input is recalled from {prf:ref}`lem-cu-stable-whirly`.

Here $A$ is again a stable algebra, and $W_A=U_1(A)$, $V_A=(W_A)_0$ in
the notation fixed in Section 1 of {cite}`LupiniStable2026`; the scalar splitting
{eq}`eq-st-scalar-splitting` and the component identification
{eq}`eq-st-component-identification` apply to it verbatim.

Polish Lévy groups are whirly by Glasner–Tsirelson–Weiss
(Theorem 1.1 and Remark 1.4 of {cite}`GlasnerTsirelsonWeiss2005`). Whirliness passes to topological
groups generated by continuous images of whirly groups: for an invariant
probability $\mu$, the same closed set $\operatorname{supp}\mu$ is fixed by each image and
then by the generated closure. This support argument avoids intersections of
arbitrarily many measurable sets of full measure.

:::{prf:proposition} Proposition 10.13 of {cite}`LupiniStable2026`
:label: prop-st-whirly

If $A$ is a separable stable $C^*$-algebra of real rank
zero, then the norm group $V_A=U_1(A)_0$ is whirly.
:::

:::{prf:proof}
The proof of {prf:ref}`lem-cu-stable-whirly` uses only stability to
place each projection circle in a copy of $U_1(\mathcal K)$, and real rank
zero to generate the identity component by those circles. These
hypotheses hold for the present algebra; nuclearity and simplicity
are not used. The same fixed-support argument applies.
:::

:::{prf:remark}
:label: rem-st-alternative-whirly

{prf:ref}`prop-st-whirly`, together
with the strict-density argument in [](#sec-st-kernel), gives a
second proof of the whirliness half of {prf:ref}`thm-st-kernel-ea`.
Let $A$ be a stable Kirchberg algebra. It has
real rank zero (Theorem 1.2(ii) of {cite}`Zhang1992`), so
{prf:ref}`prop-st-whirly` makes $V_A$ whirly in norm, and
{prf:ref}`lem-st-stable-u0-density` gives $N_A=\overline{\operatorname{Ad}(V_A)}$ in the
point-norm topology. The adjoint map $V_A\to N_A$ is continuous, since
norm convergence of unitaries implies point-norm convergence of their
conjugations. If $X$ is a compact Hausdorff $N_A$-flow with invariant
regular Borel probability measure $\mu$, pulling the action back along
$\operatorname{Ad}$ gives a continuous $V_A$-action preserving $\mu$, so whirliness of
$V_A$ gives

$$
\operatorname{supp}\mu\subseteq\operatorname{Fix}_{\operatorname{Ad}(V_A)}(X)=\operatorname{Fix}_{N_A}(X),
$$

the equality by density and closedness of point stabilisers. Amenability
of $N_A$ is not supplied by this argument, and is taken from
{prf:ref}`thm-st-kernel-ea`.
:::

:::{prf:theorem} Theorem 10.15 of {cite}`LupiniStable2026`
:label: thm-st-norm-dichotomy

Let $A$ be a separable stable $C^*$-algebra of
real rank zero. The following are equivalent:

1. $V_A$ is whirly amenable;
2. $V_A$ is extremely amenable;
3. $V_A$ is amenable;
4. $W_A$ is amenable;
5. $U(A^+)$ is amenable.

When these conditions hold,

$$
\begin{aligned}
M(W_A)&\cong M(K_1(A)_{\mathrm{disc}}),   \\
M(U(A^+))&\cong \mathbb{T}\times M(K_1(A)_{\mathrm{disc}}),
\end{aligned}
$$ (eq-st-norm-umf-k1)

with action through the scalar and component quotients. Moreover,

$$
\begin{split}
M(V_A)\text{ is metrizable} &\quad\Longleftrightarrow\quad V_A\text{ is
amenable} \\
&\quad\Longleftrightarrow\quad V_A\text{ is extremely amenable}
\\
&\quad\Longleftrightarrow\quad V_A\text{ is whirly amenable}
\quad\Longleftrightarrow\quad M(V_A)=\{*\},
\end{split}
$$ (eq-st-va-dichotomy)

and

$$
M(W_A)\text{ is metrizable} \quad\Longleftrightarrow\quad \bigl[K_1(A)\text{
is finite and }W_A\text{ is amenable}\bigr].
$$ (eq-st-wa-metrizability)

Finally,

$$
M(U(A^+))\text{ is metrizable} \quad\Longleftrightarrow\quad \bigl[K_1(A)\text{ is finite and }U(A^+)\text{ is amenable}\bigr].
$$ (eq-st-norm-metrizability)

In the metrizable case the flow in {eq}`eq-st-norm-umf-k1` is the compact
left-translation flow $\mathbb{T}\times K_1(A)$.
Furthermore, $W_A$ is whirly amenable if and only if it is extremely
amenable, and these conditions are equivalent to $K_1(A)=0$ and
amenability of $V_A$.
:::

:::{prf:proof}
The scalar splitting {eq}`eq-st-scalar-splitting` shows that $U(A^+)$ is amenable
exactly when $W_A$ is amenable. Amenability passes to open subgroups and is
preserved under extensions by amenable groups (Theorem 2.8 of {cite}`AlekseevSchmidtThom2025`). Since
$V_A$ is open in $W_A$ and the quotient in {eq}`eq-st-component-identification` is
abelian, $W_A$ is amenable exactly when $V_A$ is amenable. {prf:ref}`prop-st-whirly` makes the latter equivalent to whirly amenability of $V_A$,
which implies extreme amenability. Conversely, extreme amenability implies
amenability, proving all five equivalences.

Under these conditions, the whirly amenable normal-kernel reduction and {eq}`eq-st-component-identification` give

$$
M(W_A)\cong M(K_1(A)_{\mathrm{disc}}),  \qquad  M(U(A^+))\cong M(\mathbb{T}\times K_1(A)_{\mathrm{disc}}).
$$

The compact-factor rule recalled in [](#sec-st-dynamics) gives {eq}`eq-st-norm-umf-k1`.

The norm metric makes both $V_A$ and $W_A$ Polish SIN groups. If $M(V_A)$ is
metrizable, then $V_A$ is amenable by Corollary 3.4 of {cite}`BYMT2017`; the
equivalences already proved and the definition of extreme amenability give {eq}`eq-st-va-dichotomy`. If $M(W_A)$ is metrizable, the same result makes $W_A$ amenable, while the universal minimal flow of its discrete quotient $K_1(A)$ is a metrizable factor and hence $K_1(A)$ is finite. Conversely,
amenability of $W_A$ makes $V_A$ whirly amenable, and finiteness of the
quotient makes the displayed formula for $M(W_A)$ metrizable. This proves {eq}`eq-st-wa-metrizability`.

For {eq}`eq-st-norm-metrizability`, first suppose the universal minimal flow
is metrizable. The norm metric makes $U(A^+)$ a Polish SIN group, so it is
amenable by Corollary 3.4 of {cite}`BYMT2017`. The universal minimal flow of the
discrete quotient $K_1(A)$ is a factor. Since $K_1(A)$ is discrete, {prf:ref}`lem-st-locally-compact-umf` shows that metrizability forces it to be
finite. Conversely, amenability and finiteness of $K_1(A)$ make {eq}`eq-st-norm-umf-k1` the compact metrizable flow $\mathbb{T}\times K_1(A)$.
Finally, if $W_A$ is extremely amenable, it is amenable and its discrete
quotient $K_1(A)$ is extremely amenable. A discrete group with this property
is trivial, by {prf:ref}`lem-st-locally-compact-umf` and the compact-group
case. Thus $K_1(A)=0$ and $V_A$ is amenable. Conversely, those conditions
give $W_A=V_A$, which is whirly amenable by the equivalences above.
Whirly amenability implies extreme amenability, completing the last claim.
:::

:::{prf:corollary} Corollary 10.16 of {cite}`LupiniStable2026`
:label: cor-st-norm-bohr

Under the hypotheses of {prf:ref}`thm-st-norm-dichotomy`, the Bohr compactifications are

$$
bV_A=1,\qquad  bW_A\cong b(K_1(A)_{\mathrm{disc}}),\qquad  bU(A^+)\cong b(K_1(A)_{\mathrm{disc}})\times\mathbb{T}.
$$

These conclusions do not require amenability.
:::

:::{prf:proof}
Let $f:V_A\to C$ be a continuous homomorphism into a compact group, and
replace $C$ by the closure of its image. Haar probability on $C$, for the
left-translation action pulled back along $f$, has support all of $C$.
Whirliness therefore forces every point of $C$ to be fixed, so $f$ is
trivial. Thus every compact group image of $W_A$ factors through {eq}`eq-st-component-identification`. The first two formulas follow from the
universal property of the Bohr compactification, and the last follows from
the scalar splitting {eq}`eq-st-scalar-splitting`.
:::

:::{prf:corollary} The remaining stabilised Cuntz cases, Corollary 10.17 of {cite}`LupiniStable2026`
:label: cor-st-cuntz-norm

For $3\leq n<\infty$, and for $n=\infty$, the norm group
$U_1(\mathcal O_n\otimes\mathcal K)$ is whirly amenable and

$$
 M(U((\mathcal O_n\otimes\mathcal K)^+))=\mathbb T.
$$
:::

:::{prf:proof}
Each coefficient algebra is unital nuclear with $K_1=0$, so apply
{prf:ref}`thm-st-nuclear-norm`. The $n=2$ calculation remains the
existing result {prf:ref}`thm-lupini-cuntz`.
:::

Every stable Kirchberg algebra has a full unital nuclear corner.
Brown's theorem therefore lets {prf:ref}`thm-st-nuclear-norm` apply
to all of them, without UCT. Norm amenability is no longer an unresolved
input for this class. The conditional real-rank-zero formulation above
retains its purpose for algebras outside the nuclear class.

(sec-un-prelim)=
## Dynamical inputs

This subsection and the six that follow prove {prf:ref}`thm-un-main-kirchberg`
and {prf:ref}`thm-un-main-af`, following the preprint of Lupini {cite}`LupiniUnital2026` in its
version of 15 September 2026, which has not been refereed. Citations of the companion
preprints point to the entries where the cited statement is proved.

We use continuous actions on nonempty compact Hausdorff spaces. Extreme
amenability means that every such action has a fixed point. Whirly
amenability adds amenability to the requirement that every invariant
regular probability measure have support in the fixed-point set.
The following permanence and quotient principles are used in the forms established
in Section 2 of {cite}`LupiniCuntz2026` and
Section 2 of {cite}`LupiniStable2026`; they are recalled as inputs.

:::{prf:proposition} Permanence and quotient principles, Section 2 of {cite}`LupiniCuntz2026` and Section 2 of {cite}`LupiniStable2026`
:label: prop-un-dynamical-inputs

1. Continuous homomorphisms with dense image preserve extreme and
   whirly amenability. Products with the product topology preserve these
   properties, as do dense directed unions of subgroups with the property.
2. An open continuous quotient $q:G\to Q$ with extremely amenable
   kernel satisfies $M(G)=q^*M(Q)$ and $bG=bQ$; amenability transfers
   in both directions. If the kernel is whirly amenable, whirly amenability
   also transfers in both directions. When the kernel is whirly amenable,
   any invariant measure on a compact $G$-flow has support fixed by the
   kernel, and the action on that support descends to $Q$.
3. For a compact group $K$,
   $M(K\times L)=K\times M(L)$. A locally compact Polish group has
   metrizable universal minimal flow exactly when it is compact.
4. A non-Archimedean Polish group is whirly amenable exactly when it
   is trivial.
5. An infinite permutation wreath product
   $E^I\rtimes\operatorname{Sym}(I)$, with product and pointwise topologies, has
   trivial Bohr compactification.
:::

The right uniformity of $G$ compares $vg$ with $g$ for small
$v$. We use the corresponding quotient uniformity on $G/H$.
The Samuel compactification is defined by bounded uniformly continuous
functions; for a group it is the greatest right ambit $S_R(G)$.
Here a UEB family consists of bounded right uniformly continuous
functions that are uniformly bounded and share a modulus of uniform
continuity. UEB convergence to left invariance means that, for each
$g\in G$, the differences between integration against $\mu_i$ and
against $g\mu_i$ tend to zero uniformly over each such family.
Schneider's criterion (Corollary 5.7 of {cite}`Schneider2019`) implies that every
Polish Lévy group is whirly amenable: the Haar measures of its increasing
compact subgroups concentrate and UEB-converge to invariance.

:::{prf:lemma} Samuel-space criterion, Lemma 2.2 of {cite}`LupiniUnital2026`
:label: lem-un-samuel

Let $H\leq G$ be extremely amenable. Every minimal subflow of
$\operatorname{Samuel}(G/H)$ is a model of $M(G)$.
In particular, if the right-uniform completion of $G/H$ is compact
and minimal, that completion is $M(G)$.
:::

:::{prf:proof}
Every compact $G$-flow $X$ has an $H$-fixed point $x$.
The map $gH\mapsto gx$ is right uniformly continuous: for each
entourage of $X$, compactness and joint continuity supply an
identity neighbourhood moving every point by that entourage.
The orbit map extends to the Samuel compactification.
If $X$ is minimal, the image of any nonempty minimal subflow is
all of $X$. This proves universality. In the precompact case the
Samuel compactification is the compact uniform completion.
:::

Polish automorphism groups and their closed quotients obey the open
mapping theorem: a continuous surjective homomorphism is open
(Theorem 1.2.6 of {cite}`BeckerKechris1996`). This will determine the topology of each
classification quotient.

(sec-un-alignment)=
## The alignment input from the Cuntz paper

The uniform alignment theorem
{prf:ref}`thm-cu-alignment` applies to every simple, separable,
unital, infinite-dimensional nuclear algebra. For each finite
$F\subset A$ and $\varepsilon>0$, it supplies finite
$E\subset A$ and $\delta>0$, independent of the pure states,
such that pure states $\rho_0,\rho_1$ that are $\delta$-close on $E$
can be aligned by an automorphism moving $F$ by less than
$\varepsilon$.

We use the identity-component refinement of this input:

$$
 \rho_1=\rho_0\circ v^{-1},\qquad
 \max_{a\in F}\left\lVert v(a)-a\right\rVert<\varepsilon,
 \qquad v\in N_A^0.
$$

It follows from the cited construction: the corrections produced by
{prf:ref}`prop-cu-approx-alignment` are endpoints of unitary paths
starting at one, hence lie in $U_0(A)$, and the automorphisms of
{prf:ref}`thm-cu-alignment` are point-norm limits of adjoint
actions of finite products of such unitaries. Its limiting adjoint
actions therefore lie in $N_A^0$. This observation records the subgroup needed below;
the UCP-row, Gram-matrix, and alternating-construction proofs remain
in the Cuntz paper. For unitarily equivalent states we also use the
exact unitary correction of {prf:ref}`prop-cu-approx-alignment`,
or equivalently Property 1.2 of {cite}`KishimotoOzawaSakai2003`, which holds for every
$C^*$-algebra by Theorems 3.1 and 4.3 of that paper.

(sec-un-kirchberg-stabilizer)=
## Pure-state stabilisers of unital Kirchberg algebras

Fix a unital Kirchberg algebra $A$ and a pure state $\varphi$, with
GNS triple $(\pi,\mathcal H,\xi)$. Use the notation

$$
 \begin{gathered}
 G=\operatorname{Aut}(A),\quad N^0=\overline{\operatorname{Ad} U_0(A)},\quad Q=G/N^0,\\
 q=q_A^0:G\longrightarrow Q,\\
 H=\operatorname{Aut}(A,\varphi),\qquad H^0=H\cap N^0,\\
 D_\varphi=\{a\in A:\varphi(a^*a)=\varphi(aa^*)=0\}.
 \end{gathered}
$$

The notation $H^0$ denotes this intersection; it is not a definition
of the identity component of $H$.

For $A=\mathcal O_2$, the following hereditary-algebra identification
is {prf:ref}`lem-cu-hereditary`; the point here is its form for every
unital Kirchberg algebra.

:::{prf:lemma} Lemma 4.1 of {cite}`LupiniUnital2026`
:label: lem-un-hereditary

The hereditary algebra $D_\varphi$ is a full, nonunital, stable
Kirchberg algebra, and

$$
 D_\varphi\cong A\otimes\mathcal K.
$$

Its inclusion in $A$ induces isomorphisms on $K$-theory.
Furthermore, viewing $D_\varphi^+=D_\varphi+\mathbb C1_A$ inside $A$,

$$
 U_1(D_\varphi)
   =\{u\in U(A):\pi(u)\xi=\xi\},\qquad
 U_1(D_\varphi)_0=U_1(D_\varphi)\cap U_0(A).
$$
:::

:::{prf:proof}
The algebra $D_\varphi$ is hereditary. Kadison transitivity applied
on a two-dimensional subspace gives a nonzero selfadjoint element
annihilating $\xi$, so $D_\varphi\neq0$; simplicity makes it full.
The support of a pure state is a minimal projection in $A^{**}$.
If $D_\varphi$ had an identity $e$, its bidual support would give
$e=1-s_\varphi$. Thus $s_\varphi=1-e$ would be a nonzero minimal
projection in $A$, contrary to pure infiniteness.
Zhang's dichotomy (Theorem 1.2 of {cite}`Zhang1992`) makes the nonunital,
$\sigma$-unital, purely infinite simple algebra $D_\varphi$ stable.
Brown's full-hereditary theorem (Theorem 2.8 of {cite}`Brown1977`) then gives
the displayed isomorphism and the $K$-theory equivalence.

For a unitary, $\pi(u)\xi=\xi$ is equivalent to
$u-1\in D_\varphi$; the condition also gives $\pi(u^*)\xi=\xi$.
The stable component identification gives

$$
 U_1(D_\varphi)/U_1(D_\varphi)_0\cong K_1(D_\varphi).
$$

On the other hand, purely infinite $K_1$-injectivity gives
$U(A)/U_0(A)\cong K_1(A)$ {cite}`Cuntz1981`; see also Proposition 8.1.4 of {cite}`Blackadar1998`.
Since the inclusion induces a $K_1$-isomorphism, the final equality
follows.
:::

:::{prf:lemma} Relative inner approximation, Lemma 4.2 of {cite}`LupiniUnital2026`
:label: lem-un-marked-inner

One has

$$
 H^0=\overline{\operatorname{Ad} U_1(D_\varphi)_0}.
$$
:::

:::{prf:proof}
Let $\alpha\in H^0$, and fix a finite test set $F\subset A$ and a
tolerance. Choose the state tests $E,\delta$ in the exact unitary
correction recalled in [](#sec-un-alignment), with small movement
on $F$. Take $v\in U_0(A)$ such that $\operatorname{Ad} v$ approximates
$\alpha$ on $F\cup E$. Since $\varphi\alpha=\varphi$,
the equivalent pure states $\varphi\circ\operatorname{Ad} v$ and $\varphi$ are
$\delta$-close on $E$.
That correction {prf:ref}`prop-cu-approx-alignment` supplies
$w\in U_0(A)$, almost central on $F$,
such that $\varphi\circ\operatorname{Ad} v=\varphi\circ\operatorname{Ad} w$.
Then $z=vw^*\in U_0(A)$ preserves $\varphi$, and $\operatorname{Ad} z$
approximates $\alpha$ on $F$.

Equality of the vector states of $\xi$ and $\pi(z^*)\xi$ in an
irreducible representation makes these vectors scalar multiples:
the intertwiner they define lies in the scalar commutant.
After multiplying $z$ by a scalar, which does not change
$\operatorname{Ad} z$ or its component, we have $\pi(z)\xi=\xi$.
{prf:ref}`lem-un-hereditary` puts $z$ in $U_1(D_\varphi)_0$.
The reverse inclusion in the asserted equality is immediate.
:::

:::{prf:theorem} Theorem 4.3 of {cite}`LupiniUnital2026`
:label: thm-un-marked-whirly

The group $H^0=\operatorname{Aut}(A,\varphi)\cap\overline{\operatorname{Ad} U_0(A)}$
is whirly amenable in the point-norm topology, and hence extremely
amenable.
:::

:::{prf:proof}
By {prf:ref}`lem-un-hereditary` and the stable nuclear norm-unitary theorem
{prf:ref}`thm-st-v`,
$U_1(D_\varphi)_0$ is whirly amenable in norm.
Its adjoint map to the point-norm automorphism group is continuous,
since
$\left\lVert uau^*-vav^*\right\rVert\leq2\left\lVert a\right\rVert\left\lVert u-v\right\rVert$.
Its image has dense closure $H^0$ by {prf:ref}`lem-un-marked-inner`.
{prf:ref}`prop-un-dynamical-inputs` (item 1) gives whirly amenability of
$H^0$.
:::

The hereditary algebra $D_\varphi$ identifies the connected
unitaries fixing the chosen GNS vector with a stabilised norm-unitary
group. Its dense adjoint image gives the pure-state stabiliser in
$N^0$.

(sec-un-kirchberg-product)=
## The state space and the Kirchberg product formula

:::{prf:lemma} Lemma 5.1 of {cite}`LupiniUnital2026`
:label: lem-un-state-minimal

The action $N^0\curvearrowright S(A)$,
$\alpha\cdot\rho=\rho\circ\alpha^{-1}$, is minimal and strongly
proximal. Its pure states form a comeager orbit.
:::

:::{prf:proof}
Fix $\rho\in S(A)$, a pure state $\sigma$, a finite subset $F$
of the unit ball, and $\varepsilon>0$. Pure-state excision
{cite}`AkemannAndersonPedersen1986` and real rank zero (Theorem 1.2 of {cite}`Zhang1992`) give a nonzero proper projection $p$
such that

$$
 \left\lVert pap-\sigma(a)p\right\rVert<\varepsilon\qquad(a\in F).
$$

For detail, excise by a norm-one positive contraction $h$, and take
a nonzero projection in the hereditary algebra generated by
$(h-(1-\gamma))_+$. Then $\left\lVert hp-p\right\rVert\leq\gamma$.
Choosing the excision and $\gamma$ errors small gives the estimate;
a proper nonzero subprojection preserves it.

Choose $m\geq2$ mutually orthogonal nonzero projections in $A$.
One of them, $z$, has $\rho(z)\leq1/m$.
Pure infiniteness gives $r\leq z$ with $r\sim1-p$.
Set $q=1-r$. Both $q,r$ are nonzero and
$[q]=[p]$. Classification of nonzero projections in a purely
infinite simple algebra gives $q\sim p$
(Corollary 6.11.9 of {cite}`Blackadar1998`).
The two equivalences combine to a unitary $v$ with $vpv^*=q$.

We can choose $v\in U_0(A)$. Indeed the full corner $pAp$ has
the same $K_1$-group as $A$, and its unitary group surjects onto
$K_1$. Choose $w\in U(pAp)$ with
$[w+(1-p)]=-[v]$ and replace $v$ by $v(w+(1-p))$.
This keeps $vpv^*=q$, and $K_1$-injectivity puts the new
unitary in $U_0(A)$.

For $\rho'=\rho\circ\operatorname{Ad} v$, we have
$t=\rho'(1-p)=\rho(r)\leq1/m$. The two off-diagonal corners are
bounded by Cauchy–Schwarz, so

$$
 |\rho'(a)-\sigma(a)|
 \leq \varepsilon+2\sqrt t+2t
 \leq \varepsilon+2m^{-1/2}+2m^{-1}\qquad(a\in F).
$$

Every $N^0$-orbit therefore approaches every pure state.
Pure states are weak-* dense by Glimm approximation, as used in {prf:ref}`lem-cu-glimm-avoid` in a
faithful essential irreducible representation. This proves minimality.

For strong proximality, move the barycenter of a probability measure
on $S(A)$ towards a pure state. Any cluster point of the translated
measures has that pure barycenter, so it must be the corresponding
Dirac measure. Finally, pure-state homogeneity by asymptotically
inner automorphisms implemented by paths starting at $1$
(Theorem 2.1 of {cite}`KishimotoOzawaSakai2003`) makes the pure states one $N^0$-orbit.
Extreme points of a compact metrizable convex set form a $G_\delta$.
Their density then makes this orbit comeager.
:::

:::{prf:proposition} Proposition 5.2 of {cite}`LupiniUnital2026`
:label: prop-un-state-completion

The orbit map

$$
 N^0/H^0\longrightarrow P(A),\qquad
 nH^0\longmapsto\varphi\circ n^{-1},
$$

is a uniform isomorphism for quotient right uniformity and weak-*
uniformity. Its compact completion is $S(A)$.
Consequently $M(N^0)=S(A)$.
:::

:::{prf:proof}
Pure-state homogeneity gives bijectivity. For every state $\rho$
and every automorphism $v$,

$$
 |(\rho\circ v^{-1})(a)-\rho(a)|
 \leq\left\lVert v^{-1}(a)-a\right\rVert=\left\lVert v(a)-a\right\rVert.
$$

This gives forward uniform continuity.
The alignment input in [](#sec-un-alignment), including $v\in N^0$, gives
inverse uniform continuity with tests independent of the base state.
Weak-* density of pure states identifies the completion with $S(A)$.
Now use {prf:ref}`thm-un-marked-whirly`,
{prf:ref}`lem-un-state-minimal`, and {prf:ref}`lem-un-samuel`.
:::

:::{prf:theorem} Unital Kirchberg automorphisms, Theorem 1.1 of {cite}`LupiniUnital2026`
:label: thm-un-main-kirchberg

For every unital Kirchberg algebra $A$,

$$
 M(\operatorname{Aut}(A))\cong S(A)\times M(Q_A^0),
$$ (eq-un-main-kirchberg)

where $\alpha\cdot(\rho,x)=(\rho\circ\alpha^{-1},q_A^0(\alpha)\cdot x)$.
Moreover $M(N_A^0)=S(A)$, and $S(A)$ is the Furstenberg boundary
of $N_A^0$. If $\varphi$ is pure, the restriction

$$
 \operatorname{Aut}(A,\varphi)\longrightarrow Q_A^0
$$

is an open surjection with whirly amenable kernel. If $A$ satisfies
the UCT and $K_1(A)=0$, then

$$
 Q_A^0\cong\operatorname{Aut}(K_0(A),[1_A])
$$

with pointwise convergence on the countable discrete group $K_0(A)$.
:::

:::{prf:proof}
The preceding proposition gives $M(N^0)=S(A)$.
Since this flow is strongly proximal, it is also the Furstenberg
boundary of $N^0$.
Pure-state transitivity under $N^0$ gives $G=N^0H$. Hence
$q|_H:H\to Q$ is a continuous surjection, with kernel $H^0$.
Both groups are Polish, so the Polish open mapping theorem makes
it open. {prf:ref}`prop-un-dynamical-inputs` (item 2) gives $M(H)=q^*M(Q)$.

We verify the additional uniformity needed for the full-group product.
The map

$$
 G/H^0\longrightarrow P(A)\times Q,\qquad
 gH^0\longmapsto(g\cdot\varphi,q(g))
$$ (eq-un-quotient-product)

is an equivariant bijection. For surjectivity, first choose an element
with the prescribed quotient and then correct its state using $N^0$.
For injectivity, equality of both coordinates gives a difference
in $H\cap N^0$.
The state estimate above and uniform continuity of the group quotient
give forward uniform continuity.

For the converse fix an identity neighbourhood $V$ in $G$, and
choose $V_1V_2\subseteq V$. Uniform alignment gives a weak-*
entourage $\mathcal U$ such that pairs of pure states in
$\mathcal U$ can be aligned by $V_1\cap N^0$.
Choose a symmetric $\mathcal U_0$ with
$\mathcal U_0\circ\mathcal U_0\subseteq\mathcal U$.
Compactness of $S(A)$ gives $V_3\subseteq V_2$ moving every
state by $\mathcal U_0$. Since $q$ is open, $q(V_3)$ is an
identity neighbourhood in $Q$.
If $(\rho',\rho)\in\mathcal U_0$ and $t't^{-1}\in q(V_3)$,
lift the latter difference to $v\in V_3$, and then choose
$n\in V_1\cap N^0$ with $nv\cdot\rho=\rho'$.
The element $nv\in V$ carries one corresponding coset to the
other. This proves inverse uniform continuity.

It follows that

$$
 \operatorname{Samuel}(G/H^0)\cong S(A)\times S_R(Q).
$$ (eq-un-samuel-product)

Here is a justification of the compactification step. A bounded
uniformly continuous function on $P(A)\times Q$ extends to
$S(A)\times Q$, uniformly in the second coordinate.
A finite partition of unity on $S(A)$ approximates it, uniformly,
by sums $h_i(\rho)f_i(q)$ with $f_i$ right uniformly continuous.
These sums extend to $S(A)\times S_R(Q)$.
Conversely, Stone–Weierstrass gives uniform approximation of every
continuous function on the compact product by such sums.

{prf:ref}`thm-un-marked-whirly` and {prf:ref}`lem-un-samuel` make every
minimal subflow of {eq}`eq-un-samuel-product` universal.
The group $N^0$ acts minimally on $S(A)$ and trivially on
$S_R(Q)$. Thus every nonempty closed $G$-invariant subset of
the product is $S(A)\times Y$, with $Y$ closed and
$Q$-invariant: each nonempty fiber contains a dense $N^0$-orbit
in the first coordinate. It is minimal exactly when $Y$ is
$Q$-minimal. This proves the product formula and its action.
The UCT assertion follows from {prf:ref}`thm-un-uct` below.
:::

:::{prf:theorem} Lupini, Theorem 1.1 of {cite}`LupiniUnital2026`
:label: thm-lupini-unital

Let $A$ be a unital Kirchberg algebra, let $N^0_A$ be the closure of the
group of automorphisms $\mathrm{Ad}(u)$ with $u$ in the identity component
of the unitary group of $A$, and let $q\colon\mathrm{Aut}(A)\to
Q^0_A=\mathrm{Aut}(A)/N^0_A$ be the quotient map. Then

$$
M(\mathrm{Aut}(A))\cong S(A)\times M(Q^0_A),
\qquad \alpha\cdot(\rho,x)=(\rho\circ\alpha^{-1},q(\alpha)x),
$$

and $M(N^0_A)=S(A)$. No UCT assumption is needed. If $A$ satisfies the UCT
and $K_1(A)=0$, then $Q^0_A$ is the group of automorphisms of $K_0(A)$
fixing the class of the unit, with the topology of pointwise convergence.
:::

:::{prf:proof}
This is part of {prf:ref}`thm-un-main-kirchberg`.
:::

:::{prf:remark}
:label: rem-lupini-unital

For $A=\mathcal{O}_2$ the group $Q^0_A$ is trivial, and
{prf:ref}`thm-lupini-unital` recovers part (3) of
{prf:ref}`thm-lupini-cuntz`. The same holds for $\mathcal{O}_n$ with
$3\leq n\leq\infty$, and for every purely infinite strongly self-absorbing
C*-algebra $A$: then $\mathrm{Aut}(A)=N^0_A$ and
$M(\mathrm{Aut}(A))\cong S(A)$. For separable stable AF algebras $B$, the map
$\mathrm{Aut}(B)\to\mathrm{Aut}(K_0(B),K_0(B)^+)$ is continuous, open and
surjective with extremely amenable kernel, so $M(\mathrm{Aut}(B))$ is again
computed from the ordered $K_0$-group {cite}`LupiniStable2026`; see also {prf:ref}`cor-af-automorphisms`. The proofs give more
{cite}`LupiniUnital2026`. In the AF case the unitary group, in the norm
topology, and the inner automorphism group are *whirly amenable*, a
property stronger than extreme amenability. In the Kirchberg case $N^0_A$ is
not amenable; the whirly amenable kernel is the stabiliser in $N^0_A$ of a
pure state, and the state space, the universal minimal flow of $N^0_A$,
accounts for the rest.
:::

:::{prf:corollary} Invariant measures for pure-state stabilisers, Corollary 5.3 of {cite}`LupiniUnital2026`
:label: cor-un-marked-measures

Let $A$ be a unital Kirchberg algebra and $\varphi$ a pure state.
Put $H=\operatorname{Aut}(A,\varphi)$ and $H^0=H\cap N_A^0$.
In every compact $H$-flow $X$, any invariant regular probability
measure has support in $X^{H^0}$, and the action on its support
descends to $Q_A^0$ through $q_A^0|_H$. Moreover,

$$
 H\text{ is whirly amenable}
 \quad\Longleftrightarrow\quad Q_A^0\text{ is whirly amenable}.
$$

In particular, if $Q_A^0=1$, the entire pure-state stabiliser $H$
is whirly amenable.
If $Q_A^0$ is non-Archimedean, then $H$ is whirly amenable
exactly when $Q_A^0=1$. In particular, when $A$ satisfies the UCT
and $K_1(A)=0$, this is equivalent to
$\operatorname{Aut}(K_0(A),[1_A])=1$.
:::

:::{prf:proof}
The preceding proof shows that $q_A^0|_H$ is an open surjection
with kernel $H^0$. Apply {prf:ref}`thm-un-marked-whirly` and
{prf:ref}`prop-un-dynamical-inputs` (item 2).
For the final assertions use {prf:ref}`prop-un-dynamical-inputs` (item 4) and the
quotient identification in {prf:ref}`thm-un-main-kirchberg`.
:::

:::{prf:corollary} Corollary 5.4 of {cite}`LupiniUnital2026`
:label: cor-un-kirchberg-dynamics

For a unital Kirchberg algebra $A$:

1. $\operatorname{Aut}(A)$ and $N_A^0$ are not amenable.
2. $bN_A^0=1$, and $b\operatorname{Aut}(A)\cong bQ_A^0$.
3. $M(\operatorname{Aut}(A))$ is metrizable if and only if $M(Q_A^0)$ is.
   If $Q_A^0$ is locally compact, this is equivalent to its
   compactness, and then $M(\operatorname{Aut}(A))=S(A)\times Q_A^0$.
:::

:::{prf:proof}
A nontrivial minimal strongly proximal flow has no invariant
probability measure: translating one would leave it unchanged,
while strong proximality would make it a Dirac mass at a fixed point.
The state space here is nontrivial, so (i) follows for either group.
Every compact group image of $N_A^0$ is a factor of its UMF,
hence strongly proximal; a compact group translation flow is
strongly proximal only when trivial. This proves (ii), using the
open quotient to factor continuous homomorphisms.
For (iii), use the product formula and compact metrizability of
$S(A)$. A noncompact locally compact group has nonmetrizable
UMF, whereas a compact group is its own UMF {cite}`Pestov2006`.
:::

(sec-un-uct)=
## The residual unital quotient under the UCT

Assume in this section that $A$ is a unital UCT Kirchberg algebra.
Write $G_i=K_i(A)$, $u=[1_A]$, and

$$
 N_A=\overline{\operatorname{Ad} U(A)},\qquad N_A^0=\overline{\operatorname{Ad} U_0(A)}.
$$

For a subgroup $F\subseteq G_0$ containing $u$, write

$$
 H_u(F,G_1)=\{f(u):f\in\operatorname{Hom}(F,G_1)\}.
$$

Choose increasing finitely generated subgroups $F_n\subseteq G_0$
containing $u$, with union $G_0$, and define

$$
 H_n=H_u(F_n,G_1),\qquad
 L_A=\varprojlim_n G_1/H_n.
$$ (eq-un-l)

Restriction gives $H_{n+1}\subseteq H_n$, so the bonding maps
are the quotient maps. Each coordinate is discrete. Thus $L_A$
is an abelian Polish group. The map

$$
 \delta:G_1\longrightarrow L_A,\qquad
 x\longmapsto(x+H_n)_n
$$

has dense image: a compatible finite list of coordinates is realised
by any representative of its last coordinate.

Let $\underline K(A)$ denote the ordinary graded $K$-groups
and the finite-coefficient $K$-groups, with their coefficient
and Bockstein operations. Put

$$
 T_A=\operatorname{Aut}_\Lambda(\underline K(A),u).
$$

Its topology is pointwise convergence on this countable collection
of countable discrete groups. Preservation of operations and of the
unit is closed, so $T_A$ is a non-Archimedean Polish group.

:::{prf:theorem} The unit obstruction, Theorem 6.1 of {cite}`LupiniUnital2026`
:label: thm-un-uct

There is an exact sequence of Polish groups

$$
 1\longrightarrow L_A\longrightarrow Q_A^0
 \longrightarrow T_A\longrightarrow1.
$$ (eq-un-uct-sequence)

The last map is open. The first identifies $L_A$ homeomorphically
with the closed subgroup $N_A/N_A^0$, by

$$
 \delta([v])\longmapsto \operatorname{Ad} v\,N_A^0\qquad(v\in U(A)).
$$

If $\alpha\in\operatorname{Aut}(A)$, conjugation by its class on $L_A$ is

$$
 (x_n+H_n)_n\longmapsto
 (K_1(\alpha)(x_n)+H_n)_n.
$$ (eq-un-l-action)

In particular, if $G_1=0$, then
$Q_A^0\cong\operatorname{Aut}(G_0,u)$ topologically.
:::

:::{prf:proof}
Ng–Ruiz prove Property (C) for unital simple nuclear separable UCT
purely infinite algebras (Theorem 3 of {cite}`NgRuiz2008`), and identify
$N_A/N_A^0$ with {eq}`eq-un-l` through precisely the displayed dense map
(Theorem 2 of {cite}`NgRuiz2008`). The latter assumes in addition that the natural map
$U(A)/U_0(A)\to K_1(A)$ is an isomorphism; this holds here by pure
infiniteness, as they note, by {cite}`Cuntz1981` and
Proposition 8.1.4 of {cite}`Blackadar1998`.
The identification of $\operatorname{Aut}(A)/N_A$ with $T_A$ is the unital
Kirchberg classification theorem (Theorem 4.2.1 and
Corollary 4.2.2 of {cite}`Phillips2000`) together with the universal multicoefficient
theorem {cite}`DadarlatLoring1996` and the uniqueness theorem
(Theorem 5.1(a) of {cite}`Dadarlat2005`); the positivity condition appearing in
the stably finite formulations is vacuous in the purely infinite simple
case.
These statements give algebraic exactness in {eq}`eq-un-uct-sequence`.
The action on total $K$-theory is continuous, since sufficiently
close projection and unitary representatives have the same class.
The induced surjection of Polish groups is open.
The topology on $N_A/N_A^0$ agrees with its subspace topology in $Q_A^0$,
since $N_A$ is closed and contains $N_A^0$.

Every automorphism $a_1$ of $G_1$ preserves every $H_n$, by
composing homomorphisms $F_n\to G_1$ with $a_1$ and its inverse.
The identity
$\alpha\circ\operatorname{Ad} v\circ\alpha^{-1}=\operatorname{Ad}(\alpha(v))$ proves
{eq}`eq-un-l-action` on $\delta(G_1)$, and continuity extends it.
The intrinsic identification with $N_A/N_A^0$ also proves independence
of the exhaustion $F_n$.
When $G_1=0$, $L_A=0$, and both even UCT extension terms
vanish. The multicoefficient invariant therefore has precisely the
unit-preserving $G_0$-automorphisms. Equivalently this follows
directly from unital Kirchberg classification {cite}`RosenbergSchochet1987,Phillips2000`.
:::

:::{prf:remark}
:label: rem-un-remark-1

We cite the theorem numbering of the published Ng–Ruiz paper:
Theorems 2 and 3 correspond to Theorems 2.7 and 3.1, respectively,
in the linked 2007 preprint. In that paper the notation for
the approximately inner group denotes a closure; it does not mean only
the algebraically inner automorphisms.
Sequence {eq}`eq-un-uct-sequence` is an extension with specified
topology and conjugation action. These data alone do not supply a
splitting or determine its extension class.
:::

:::{prf:proposition} Computing $L_A$, Proposition 6.3 of {cite}`LupiniUnital2026`
:label: prop-un-l-computation

If $G_0$ is finitely generated, then

$$
 L_A=G_1/H_u(G_0,G_1)
$$

discretely. More explicitly, if

$$
 G_0=\mathbb Z^r\oplus\bigoplus_{j=1}^s\mathbb Z/n_j,\qquad
 u=(a_1,\ldots,a_r;b_1,\ldots,b_s),
$$

then

$$
 H_u(G_0,G_1)=\sum_{i=1}^r a_iG_1+
             \sum_{j=1}^s b_jG_1[n_j],
$$ (eq-un-h-formula)

where $G_1[n]=\{x:nx=0\}$.
For arbitrary countable $G_0$, $L_A=0$ if $u$ generates
a free direct summand, and $L_A=G_1$ discretely if $u=0$.
:::

:::{prf:proof}
A finite set of generators eventually lies in $F_n$, after which
the inverse system is constant. Evaluation of homomorphisms on
the indicated generators gives {eq}`eq-un-h-formula`.
If a homomorphism $r:G_0\to\mathbb Z$ satisfies $r(u)=1$, the maps
$g\mapsto r(g)x$ realise every $x\in G_1$, already after
restriction to each $F_n$. If $u=0$, all $H_n=0$.
:::

:::{prf:proposition} Finite $K$-groups, Proposition 6.4 of {cite}`LupiniUnital2026`
:label: prop-un-finite-k

If $G_0,G_1$ are finite, $Q_A^0$ is finite, with

$$
 \begin{split}
 |Q_A^0|={}&|G_1/H_u(G_0,G_1)|\,
 |\operatorname{Aut}(G_0,u)|\,|\operatorname{Aut}(G_1)|\\
 &{}\cdot|\operatorname{Ext}^1(G_0,G_1)|\,|\operatorname{Ext}^1(G_1,G_0)|.
 \end{split}
$$

In this case

$$
 M(\operatorname{Aut}(A))=S(A)\times Q_A^0.
$$

The order formula is not a description of the multiplication in $Q_A^0$.
:::

:::{prf:proof}
The even UCT kernel is the square-zero ideal

$$
 E=\operatorname{Ext}^1(G_0,G_1)\oplus\operatorname{Ext}^1(G_1,G_0).
$$

Pure extensions from finitely generated groups split, so the
pure-extension subgroup is zero here. The multicoefficient theorem
{cite}`DadarlatLoring1996,Dadarlat2005` identifies the kernel of
$T_A\to\operatorname{Aut}(G_0,u)\times\operatorname{Aut}(G_1)$ with $1+E$, whose group
law is addition in $E$.
Every lift of a graded automorphism is invertible: lift its inverse,
and correct the errors $1+e$ by $1-e$, using $E^2=0$.
Counting this exact sequence and {eq}`eq-un-uct-sequence` gives
the formula. The UMF assertion follows from {prf:ref}`thm-un-main-kirchberg`.
:::

:::{prf:example} Two different component effects, Example 6.5 of {cite}`LupiniUnital2026`
:label: ex-un-two-components

The range theorem for UCT Kirchberg algebras (Theorem 4.2.5(1) of {cite}`Phillips2000`) realises
$(G_0,u,G_1)=(0,0,\mathbb Z/2)$. Here $T_A=1$, while $L_A=\mathbb Z/2$.
All automorphisms are approximately inner, but $N_A^0$ has index two:

$$
 M(\operatorname{Aut}(A))=S(A)\times\mathbb Z/2.
$$

The example shows why $\overline{\operatorname{Inn}(A)}$ cannot simply replace
$\overline{\operatorname{Ad} U_0(A)}$ in the unital Kirchberg product formula.
:::

:::{prf:example} A profinite unit obstruction, Example 6.6 of {cite}`LupiniUnital2026`
:label: ex-un-profinite

Let $p$ be prime, and take

$$
 (G_0,u,G_1)=(\mathbb Z[1/p],1,\mathbb Z).
$$

For $F_n=p^{-n}\mathbb Z$, a homomorphism $F_n\to\mathbb Z$ takes $1$
to a multiple of $p^n$. Hence

$$
 L_A=\varprojlim_n\mathbb Z/p^n\mathbb Z=\mathbb Z_p.
$$

The group $\mathbb Z[1/p]$ is torsion free, so every extension from it
by $\mathbb Z$ is pure: the quotient has no torsion.
Also $\operatorname{Ext}^1(\mathbb Z,\mathbb Z[1/p])=0$.
Thus the Hausdorff UCT kernel vanishes and $T_A=\{\pm1\}$,
acting by signs on $G_1$.
Conjugation on $L_A$ is inversion for the nontrivial element.
If $s$ is any lift of that element, $s^2\in L_A$.
It commutes with $s$, so $s^2=-s^2$ in the additive notation
on $L_A$. The group $\mathbb Z_p$ has no two-torsion, whence $s^2=1$.
Therefore

$$
 Q_A^0\cong\mathbb Z_p\rtimes\{\pm1\}.
$$

It is compact. The automorphism UMF is the metrizable space
$S(A)\times(\mathbb Z_p\rtimes\{\pm1\})$. The unit obstruction is compact even though its defining dense group $\mathbb Z$ is discrete and infinite.
:::

(sec-un-af)=
## Unital AF algebras and dimension groups

### Concentration with arbitrarily many matrix blocks

The AF argument uses the following estimate, whose independence of the
number of factors is essential.

:::{prf:lemma} Product concentration, Lemma 8.1 of {cite}`LupiniUnital2026`
:label: lem-un-product-concentration

For positive integers $d_1,\ldots,d_k$, put

$$
 K=\prod_{j=1}^k U(d_j),\quad d_*=\min_jd_j,\quad
 d_2(P,Q)=\left(\sum_j\left\lVert P_j-Q_j\right\rVert_{\mathrm{HS}}^2\right)^{1/2}.
$$

If $f:K\to\mathbb R$ is $1$-Lipschitz for $d_2$, Haar probability $h$
satisfies, for $d_*>2$ and $t>0$,

$$
 h\{|f-\textstyle\int f\,dh|\geq t\}
 \leq2\exp\bigl(-(d_*-2)t^2/24\bigr).
$$ (eq-un-product-concentration)

Consequently, as $d_*\to\infty$, these groups with Haar measure
are a Lévy family for the maximum operator-norm metric, with
no restriction on $k$.
:::

:::{prf:proof}
The estimate follows by applying Theorem 5.17 of {cite}`Meckes2019`
to $f$ and $-f$. Its proof uses the logarithmic
Sobolev inequality for each matrix group and its tensorization
with the maximum of the factor constants.
To obtain the assertion about operator norm, observe

$$
 \max_j\left\lVert P_j-Q_j\right\rVert_{\mathrm{op}}\leq d_2(P,Q).
$$

Thus distance from any set in the maximum norm is $1$-Lipschitz
for $d_2$. If the set has measure at least $a>0$, the lower
tail estimate forces the mean of that distance to tend to zero;
the upper tail estimate makes the measure outside any fixed
positive neighbourhood tend to zero.
:::

:::{prf:lemma} Growing block sizes, Lemma 8.2 of {cite}`LupiniUnital2026`
:label: lem-un-block-growth

Let $A=\overline{\bigcup_n F_n}$ be a unital AF algebra, with
$F_n\subseteq F_{n+1}$ finite dimensional and containing $1_A$.
Write $F_n=\bigoplus_{j=1}^{k_n}M_{d_{n,j}}$.
Then $A$ has no nonzero finite-dimensional representations if
and only if

$$
 \min_j d_{n,j}\longrightarrow\infty.
$$
:::

:::{prf:proof}
A unital representation of $A$ into $M_d$ restricts to a unital
representation of each $F_n$, so at least one block of $F_n$
has size at most $d$.
Conversely, if the displayed limit fails, pass to a sequence of
levels with a block of the same size $d$, for some fixed $d$.
Projection onto that block gives unital homomorphisms
$\pi_\ell:F_{n_\ell}\to M_d$.
For each fixed $m$, the unital homomorphisms $F_m\to M_d$
form a compact space: there are finitely many multiplicity types,
and each type is a compact unitary orbit.
A diagonal subsequence makes $\pi_\ell|_{F_m}$ converge for
every $m$. The limits are compatible unital homomorphisms.
Their union extends by continuity to a unital homomorphism $A\to M_d$,
a contradiction. A nonzero finite-dimensional representation can
always be restricted to its support and regarded as unital.
:::

:::{figure} ../../figures/bratteli.svg
:name: fig-bratteli
:figclass: enc-figure
:alt: Two Bratteli diagrams with their block sizes: in one every block grows, in the other a block of size 1 survives at every level
:width: 100%

Bratteli diagrams of two unital AF algebras $\overline{\bigcup_nF_n}$, where each $F_n$ has two matrix blocks, labelled by their sizes $d_{n,j}$; every edge has multiplicity one. (a) Every block grows, so by {prf:ref}`lem-un-block-growth` the algebra has no nonzero finite-dimensional representations. (b) A block of size $1$ survives at every level and receives an edge only from the block of size $1$ above it, so the projections onto it are compatible and give a one-dimensional representation. Panel (b) is the Bratteli diagram of the unitisation $\mathbb{C}1+\mathcal{K}$ of {prf:ref}`ex-af-examples`, drawn in {numref}`fig-bratteli-cs`(b) with its columns exchanged. (Illustration added for the encyclopaedia.)
:::

:::{prf:theorem} Theorem 8.3 of {cite}`LupiniUnital2026`
:label: thm-un-af-unitary

For a separable unital AF algebra $A$, the following are equivalent:

1. $A$ has no nonzero finite-dimensional representations;
2. the norm group $U(A)$ is a Lévy group;
3. $U(A)$ is whirly amenable in norm;
4. $U(A)$ is extremely amenable in norm.
:::

:::{prf:proof}
Choose $F_n$ as in {prf:ref}`lem-un-block-growth`. The compact groups

$$
 K_n=U(F_n)\cong\prod_jU(d_{n,j})
$$

are increasing. Their union is norm dense in $U(A)$, by approximating
a unitary in $F_n$ and taking its polar part.
Under (i), the minimum block size tends to infinity.
{prf:ref}`lem-un-product-concentration` shows that the Haar measures
of $K_n$, viewed in $U(A)$, form a Lévy sequence. This is
(ii). For completeness, any increasing sequence of compact groups
with dense union has asymptotically invariant Haar measures in the
UEB topology: given $u\in U(A)$, approximate it by $v\in K_m$.
For $n\geq m$, Haar invariance under $v$, together with
$\left\lVert ux-vx\right\rVert=\left\lVert u-v\right\rVert$, bounds the error by the common
continuity modulus. The concentration criterion (Corollary 5.7 of {cite}`Schneider2019`) proves
(ii)$\Rightarrow$(iii), and (iii) implies (iv).

If $\pi:A\to M_d$ is a nonzero irreducible finite-dimensional
representation, its image is $M_d$. Its unitary map is onto:
every matrix unitary is $e^{ih}$, and a selfadjoint lift of $h$
can be exponentiated in $A$.
Thus $U(A)$ has a continuous surjection onto the nontrivial
compact group $U(d)$. Its translation action has no fixed point,
contradicting (iv). Any nonzero finite-dimensional representation
has an irreducible summand. This proves (iv)$\Rightarrow$(i).
:::

The concentration arguments for the UHF and fixed-width AF examples
treated in Proposition 5.1 of {cite}`EFHKKL2016` are special cases.
Here the number of summands at the $n$-th stage may grow arbitrarily
fast. An estimate obtained by a union bound over those summands
would not suffice; the tensorized concentration bound does.

### Automorphisms and the scaled dimension group

For every separable unital AF algebra $A$, Elliott classification and
finite-dimensional uniqueness give a surjection

$$
 q_A:\operatorname{Aut}(A)\longrightarrow\Gamma_A=\operatorname{Aut}(\mathsf D_A),\qquad
 q_A(\alpha)=K_0(\alpha),
$$ (eq-un-af-quotient)

with kernel

$$
 N_A=\overline{\operatorname{Inn}(A)}
 =\overline{\{\operatorname{Ad}(u):u\in U(A)\}}
$$

{cite}`Elliott1976`; see also Exercise 7.7.5 of {cite}`Blackadar1998`. In particular the inner groups used in
this formula are not equipped with their discrete topology.

:::{prf:proposition} Proposition 8.4 of {cite}`LupiniUnital2026`
:label: prop-un-af-quotient

The map {eq}`eq-un-af-quotient` is continuous and open.
Its target is a non-Archimedean Polish group. Its kernel is always
amenable. If $A$ has no nonzero finite-dimensional representations,
that kernel is whirly amenable in the point-norm topology.
:::

:::{prf:proof}
Represent $K_0$-classes by projections in matrix algebras over $A$.
Sufficiently close projections are equivalent, so their classes are
locally constant under point-norm changes in the automorphism.
This proves continuity.
The countable dimension group, with its addition, order and distinguished unit,
is a countable structure; its automorphism group is a closed
permutation group. Surjectivity and the kernel description are
the existence and uniqueness parts of AF classification. The
Polish open mapping theorem gives openness.

The unitary group $U(A)$ is the norm closure of an
increasing union of compact finite-dimensional unitary groups,
and hence is amenable. Passing through the adjoint map and taking its
closure proves amenability of $N_A$. When $A$ has no nonzero
finite-dimensional representations, use
{prf:ref}`thm-un-af-unitary` and the continuous adjoint map
$U(A)\to N_A$, whose image is dense. {prf:ref}`prop-un-dynamical-inputs` (item 1)
gives whirly amenability of $N_A$.
:::

:::{prf:theorem} Unital AF automorphisms, Theorem 1.2 of {cite}`LupiniUnital2026`
:label: thm-un-main-af

Suppose that $A$ is separable, unital and AF, and has no nonzero
finite-dimensional representations. Then $U(A)$ is whirly amenable
in norm, $\overline{\operatorname{Inn}(A)}$ is whirly amenable in the point-norm
topology, and

$$
 M(\operatorname{Aut}(A))\cong q_A^*M(\Gamma_A),
 \qquad q_A(\alpha)=K_0(\alpha).
$$ (eq-un-main-af)

In particular {eq}`eq-un-main-af` applies to every infinite-dimensional
simple separable unital AF algebra.
Moreover, $\operatorname{Aut}(A)$ is whirly amenable if and only if $\Gamma_A=1$.
:::

:::{prf:proof}
Combine {prf:ref}`prop-un-af-quotient` with
{prf:ref}`prop-un-dynamical-inputs` (item 2);
for the whirly-amenability criterion also use
{prf:ref}`prop-un-dynamical-inputs` (item 4).
If $A$ is simple, unital and infinite dimensional, any nonzero
finite-dimensional representation would be injective, which is
impossible; thus the representation hypothesis holds.
:::

:::{prf:corollary} Corollary 8.5 of {cite}`LupiniUnital2026`
:label: cor-un-af-consequences

For the unital AF algebras in {prf:ref}`thm-un-main-af`,

$$
 b\operatorname{Aut}(A)\cong b\Gamma_A,\qquad
\operatorname{Aut}(A)\text{ amenable}\ \Longleftrightarrow\
\Gamma_A\text{ amenable}.
$$

In every compact $\operatorname{Aut}(A)$-flow $X$, an invariant regular
probability measure has support in $X^{N_A}$, and the action on its
support descends to $\Gamma_A$ through $q_A$.
If $\Gamma_A$ is compact, $M(\operatorname{Aut}(A))$ is its translation
flow through $q_A$. If $\Gamma_A$ is infinite discrete, that
UMF is nonmetrizable.
:::

:::{prf:proof}
Apply {prf:ref}`prop-un-dynamical-inputs` (item 2)– (item 3).
:::

### Finite-dimensional algebras and finite sums of simple algebras

:::{prf:lemma} Lemma 8.7 of {cite}`LupiniUnital2026`
:label: lem-un-finite-af

Let $A$ be finite dimensional and write
$A=\bigoplus_{d\in J}M_d(\mathbb C)^{m_d}$, where $J$ is a finite set of
distinct positive integers. Then

$$
 \operatorname{Aut}(A)\cong
 \prod_{d\in J}\left(\operatorname{PU}(d)^{m_d}
                    \rtimes\operatorname{Sym}(m_d)\right)
$$

topologically, and in particular $\operatorname{Aut}(A)$ is compact.
:::

:::{prf:proof}
An automorphism permutes isomorphic simple summands. On each
matrix summand it is inner, with unitary implementer unique up
to a scalar. This gives the indicated continuous isomorphism;
both sides are compact Hausdorff.
:::

The finite-dimensional case of the next proposition then returns
$M(\operatorname{Aut}(A))=\operatorname{Aut}(A)$ itself, a compact group acting on itself by left
translation.

:::{prf:proposition} Finite sums of simple unital AF algebras, Proposition 8.8 of {cite}`LupiniUnital2026`
:label: prop-un-finite-simple-sum

Let

$$
 A=\bigoplus_{t=1}^s B_t^{m_t}
$$

where the $B_t$ are pairwise nonisomorphic simple unital AF
algebras. Define

$$
 R_t=
 \begin{cases}
 \operatorname{PU}(d),& B_t=M_d(\mathbb C),\\
 \operatorname{Aut}(\mathsf D_{B_t}),& B_t\text{ infinite dimensional}.
 \end{cases}
$$

There is an open continuous quotient with whirly amenable kernel
from $\operatorname{Aut}(A)$ onto

$$
 R_A=\prod_{t=1}^s (R_t^{m_t}\rtimes\operatorname{Sym}(m_t)).
$$

Thus $M(\operatorname{Aut}(A))=q^*M(R_A)$.
If all the $R_t$ are compact, the answer is $R_A$ itself.
:::

:::{prf:proof}
Permuting isomorphic simple summands identifies
$\operatorname{Aut}(A)=\prod_t(\operatorname{Aut}(B_t)^{m_t}\rtimes\operatorname{Sym}(m_t))$.
For an infinite-dimensional $B_t$, take the dimension-group
quotient from {prf:ref}`thm-un-main-af`; for a matrix algebra,
take its identity quotient, $\operatorname{Aut}(M_d(\mathbb C))=\operatorname{PU}(d)$ being
{prf:ref}`lem-un-finite-af`.
Their product respects the permutations. Its kernel is a finite
product of whirly amenable groups, hence whirly amenable by
{prf:ref}`prop-un-dynamical-inputs` (item 1).
It is open, and {prf:ref}`prop-un-dynamical-inputs` (item 2) applies.
:::

:::{prf:theorem} Lupini, Theorem 1.2 of {cite}`LupiniUnital2026`
:label: thm-lupini-af

Let $A$ be a separable unital AF algebra with no nonzero finite-dimensional
representations, and let $\Gamma_A$ be the group of automorphisms of the
scaled dimension group $(K_0(A),K_0(A)^+,[1_A])$, with the topology of
pointwise convergence. Then the closure of the group of inner automorphisms of
$A$ is extremely amenable, and $M(\mathrm{Aut}(A))$ is $M(\Gamma_A)$ with
$\mathrm{Aut}(A)$ acting through $\alpha\mapsto K_0(\alpha)$
({prf:ref}`cor-af-automorphisms`). This applies to
every infinite-dimensional simple separable unital AF algebra. The hypothesis
on representations cannot be dropped: for the matrix algebra $M_d(\mathbb{C})$
with $d\geq2$ the group $\Gamma_A$ is trivial, while $\mathrm{Aut}(A)$ is the
nontrivial compact group $PU(d)$.
:::

:::{prf:proof}
The first assertions, including the case of infinite-dimensional simple
separable unital AF algebras, are {prf:ref}`thm-un-main-af`. Let
$A=M_d(\mathbb{C})$ with $d\geq2$. Its scaled dimension group is
$(\mathbb{Z},\mathbb{Z}_{\geq0},d)$, whose only automorphism is the identity,
so $\Gamma_A$ is trivial. Every automorphism of $M_d(\mathbb{C})$ is inner, so
$\mathrm{Aut}(A)=PU(d)$, and {prf:ref}`prop-un-finite-simple-sum`, with
a single summand, gives $M(\mathrm{Aut}(A))\cong PU(d)$, which is not a
point.
:::

(sec-un-af-gap)=
## What remains for arbitrary separable unital AF automorphisms

The representation hypothesis in {prf:ref}`thm-un-af-unitary` has an
exact meaning for unitary groups. For automorphism groups it is a
sufficient hypothesis for discarding the approximately inner kernel,
but it is not necessary. Commutative AF algebras have trivial inner
groups, despite having many characters. At the other extreme,
matrix algebras retain nontrivial compact inner groups.
In general these behaviours occur over a nontrivial space of ideals.

:::{prf:proposition} A finite-dimensional obstruction in the kernel, Proposition 9.1 of {cite}`LupiniUnital2026`
:label: prop-un-fd-obstruction

If a unital AF algebra $A$ has an irreducible representation
$\pi:A\to M_d$ with $d\geq2$, then $N_A=\overline{\operatorname{Inn}(A)}$
has a continuous surjection onto $\operatorname{PU}(d)$.
In particular $N_A$ is not extremely amenable.
:::

:::{prf:proof}
Every inner automorphism preserves $I=\ker\pi$.
A point-norm limit of inner automorphisms, and its inverse, preserve
$I$, so every element of $N_A$ induces an automorphism of $A/I$.
This gives a continuous map $N_A\to\operatorname{Aut}(M_d)=\operatorname{PU}(d)$:
to test convergence on a matrix, choose any lift in $A$.
It is onto because every matrix unitary lifts to a unitary of $A$,
by lifting a selfadjoint logarithm and exponentiating.
A nontrivial compact translation quotient prevents extreme amenability.
:::

Even this obstruction does not describe all residual dynamics of
$N_A$. A basic test class is a continuous matrix bundle over a
zero-dimensional compact space.

:::{prf:proposition} The homogeneous AF test class, Proposition 9.2 of {cite}`LupiniUnital2026`
:label: prop-un-gauge

Let $X$ be a nonempty compact metrizable zero-dimensional space
and $d\geq2$. For $A=C(X,M_d)$, one has topological isomorphisms

$$
 \operatorname{Aut}(A)\cong C(X,\operatorname{PU}(d))\rtimes\operatorname{Homeo}(X),
 \qquad
 \Gamma_A\cong\operatorname{Homeo}(X),
$$

and $N_A=C(X,\operatorname{PU}(d))$.
The function group has the uniform topology, and the homeomorphism
group has the compact-open topology.
:::

:::{prf:proof}
The action of an automorphism on the centre $C(X)$ specifies a
homeomorphism. After composing with its inverse action on the base,
the automorphism acts fiberwise by a continuous map
$X\to\operatorname{Aut}(M_d)=\operatorname{PU}(d)$.
Continuity can be tested on a finite matrix-unit basis, which also
identifies the uniform topology on this kernel with its point-norm
topology on $A$.
Conversely these data give an automorphism, continuously in both
coordinates, with multiplication given by the indicated semidirect
product.
The dimension group is $C(X,\mathbb Z)$ with pointwise order and order
unit the constant function $d$. Its order-unit automorphisms are
the homeomorphisms of $X$: they preserve the unique element $1$
with $d1=u$, and hence the Boolean algebra of characteristic
functions in the interval $[0,1]$. Stone duality gives the claim.
Finally, finite locally constant $\operatorname{PU}(d)$-valued
maps lift to unitary-valued maps. They are uniformly dense in
$C(X,\operatorname{PU}(d))$, by zero dimensionality and compactness.
They act by inner automorphisms, proving the kernel assertion.
:::

When $X$ is infinite, the uniform function group in
{prf:ref}`prop-un-gauge` is not compact. Choose infinitely
many pairwise disjoint nonempty clopen subsets of $X$, and
functions taking a fixed nonidentity value on one of them and
the identity elsewhere. They are uniformly separated.
Thus the residual issue cannot in general be handled merely by
adjoining a finite-dimensional compact inner factor.

:::{prf:remark} Question
:label: rem-un-general-af

Compute the universal minimal flow of $\operatorname{Aut}(A)$ for every separable
unital AF algebra that has finite-dimensional representations.
Already for $A=C(X,M_d)$, find an effective description of

$$
 M\bigl(C(X,\operatorname{PU}(d))
             \rtimes\operatorname{Homeo}(X)\bigr)
$$

for arbitrary compact metrizable zero-dimensional $X$.
Describe how this information combines with the dimension-group
quotient in a general Bratteli system.
:::

Thus Problem {prf:ref}`rem-un-general-af` is precisely the part of the
arbitrary-unital-AF case not covered by {prf:ref}`thm-un-main-af`;
the general realisation of a UMF as a minimal Samuel subflow does
not resolve this AF-specific problem.
