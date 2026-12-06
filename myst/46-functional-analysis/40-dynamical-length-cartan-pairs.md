(sec-dynamical-length-cartan-pairs)=
# Dynamical length of Cartan pairs

A Cartan pair $(A,D)$ ([](#sec-cartan-pairs)) carries two kinds of
symmetry: the continuous cocycles of its Weyl groupoid, modulo the coboundaries,
and the derivations and automorphisms of the algebra, modulo the inner ones.
LogicArtificialis measures both by phantom lengths
({prf:ref}`def-la-phantom-length`) and collects five of them, two from the
groupoid and three from the algebra, in the *dynamical length*
$\ell(A,D)=(\rho,\tau,d,p,q)$. The results of this section, from a preprint of
LogicArtificialis posted on Zenodo {cite}`LupiniCartanLength2026`, determine all
the relations among the five coordinates. Above the first level of the scale
$\omega_1^{\mathrm{Ph}}$ all five agree; at or below it exactly six quintuples
occur; and only one coordinate, the setwise relative automorphism length, can
depend on the twist, and only on one sheet. The comparison yields exclusions of
values on the scale for every separable unital C*-algebra, rigidity results for
residually topologically principal Weyl groupoids, invariance under groupoid
equivalence, and answers to two questions on cohomological lengths of groupoids
({prf:ref}`rem-la-gcl-open-problems`). The preprint has not been refereed;
its proofs are reproduced in
[](#sec-proofs-dynamical-length-cartan-pairs).

The cohomological lengths $\ell^1(G;\mathbb{R})$, $\ell^1(G;\mathbb{T})$ and
$\ell^1_{\mathrm b}(G;\mathbb{R})$ of a groupoid are those of
{prf:ref}`def-la-cohomological-length`
and {prf:ref}`def-la-bounded-cohomological-length`, and the derivation and
automorphism lengths $\ell_{\operatorname{aut}}(A)$ and
$\ell_{\operatorname{Aut}}(A)$ those of {prf:ref}`def-la-dynamical-length`.
A locally compact Hausdorff étale groupoid $G$ is *residually topologically
principal* if its reduction $G|_F$ to every closed invariant subset $F$ of
$G^{(0)}$ is topologically principal (Definition 6.1 and the paragraph after
it of {cite}`LupiniNormalizer2026`).

:::{prf:definition} Relative lengths
:label: def-la-dlc-relative-lengths

Let $A$ be a separable unital C*-algebra and $D$ a Cartan subalgebra of $A$.
Write $\operatorname{aut}(A|D)$ for the bounded $*$-derivations of $A$ that vanish
on $D$, equivalently that map $D$ into itself, and
$\operatorname{inn}(A|D)=\{\operatorname{ad}(h):h\in iD_{\mathrm{sa}}\}$;
$\operatorname{Aut}^D(A)$ for the automorphisms that fix $D$ pointwise and
$\operatorname{Inn}^D(A)=\{\operatorname{Ad}(u):u\in U(D)\}$; and
$\operatorname{Aut}(A|D)$ for the automorphisms that map $D$ onto itself and
$\operatorname{Inn}(A|D)=\operatorname{Inn}(A)\cap\operatorname{Aut}(A|D)$. Put

$$
\operatorname{out}(A|D)=\operatorname{aut}(A|D)/\operatorname{inn}(A|D),\quad
\operatorname{Out}^D(A)=\operatorname{Aut}^D(A)/\operatorname{Inn}^D(A),\quad
\operatorname{Out}(A|D)=\operatorname{Aut}(A|D)/\operatorname{Inn}(A|D).
$$

The *relative derivation length* $\ell_{\operatorname{aut}}(A|D)$ is $0$ if
$\operatorname{out}(A|D)=0$ and otherwise $1$ plus the phantom length of the
quotient of the norm closure of $\operatorname{inn}(A|D)$ by
$\operatorname{inn}(A|D)$. The *pointwise* and *setwise relative
automorphism lengths* are
$\ell^D_{\operatorname{Aut}}(A)=\ell_{\mathrm{Ph}}(\operatorname{Out}^D(A))$ and
$\ell_{\operatorname{Aut}}(A|D)=\ell_{\mathrm{Ph}}(\operatorname{Out}(A|D))$
(Section 2 of {cite}`LupiniCartanLength2026`), called the $D$-fixed and the
$D$-invariant lengths in Definition 5.13 of {cite}`LupiniNormalizer2026`.
:::

:::{prf:definition} Dynamical length of a Cartan pair
:label: def-la-dlc-dynamical-length

Let $(A,D)$ be a separable unital Cartan pair with Weyl twist $\Sigma\to G$
({prf:ref}`thm-renault-cartan`). Its *dynamical length* is

$$
\ell(A,D)=(\rho,\tau,d,p,q),\qquad
\rho=\ell^1_{\mathrm b}(G;\mathbb{R}),\quad \tau=\ell^1(G;\mathbb{T}),\quad
d=\ell_{\operatorname{aut}}(A),\quad p=\ell_{\operatorname{Aut}}(A|D),\quad
q=\ell_{\operatorname{Aut}}(A)
$$

(equation (6) of {cite}`LupiniCartanLength2026`). It depends only on the pair, since
the Weyl twist is unique up to isomorphism; the pair $(d,q)$ is the dynamical
length $\ell(A)$ of $A$ ({prf:ref}`def-la-dynamical-length`). Tuples are
compared coordinatewise.
:::

:::{prf:theorem} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-comparison

Let $\Sigma\to G$ be a twist over an effective locally compact Polish étale
groupoid with compact unit space, and put $A=C^*_{\mathrm{r}}(G;\Sigma)$ and
$D=C(G^{(0)})$.

1. $\ell^1_{\mathrm b}(G;\mathbb{R})=\ell_{\operatorname{aut}}(A|D)$ and
   $\ell^1(G;\mathbb{T})=\ell^D_{\operatorname{Aut}}(A)$.
2. 
   
   $\ell^1_{\mathrm b}(G;\mathbb{R})\leq\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})
     \leq\ell_{\operatorname{Aut}}(A|D)\leq\ell_{\operatorname{Aut}}(A)$
   
   , and
   $\ell^1(G;\mathbb{T})=0$ if and only if $\ell^1(G;\mathbb{R})=0$, if and only if
   $\ell^1_{\mathrm b}(G;\mathbb{R})=\ell^1(G;\mathbb{T})=0$.
3. Either $\ell_{\operatorname{aut}}(A)=\ell^1_{\mathrm b}(G;\mathbb{R})$, or
   $(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell_{\operatorname{aut}}(A))=(0,1)$.
4. At or below the first level the dynamical length is one of
   
   
   $$
     (0,0,0,0,0),\ (0,0,1,0,1),\ (0,0,1,\tfrac12,1),\
     (0,\tfrac12,0,\tfrac12,\tfrac12),\ (0,\tfrac12,1,\tfrac12,1),\ (1,1,1,1,1),
   $$
   
   
   the first three when $\tau=0$, the next two when $\tau=\tfrac12$ and the last
   when $\tau=1$; and the five coordinates exceed $1$ together.
5. If $\ell^1(G;\mathbb{T})=L\geq1$, then $\ell(A,D)=(L,L,L,L,L)$.
6. No coordinate of $\ell(A,D)$ is a nonzero limit ordinal, equals
   $\tfrac12+\varepsilon$, or equals $\sigma+\tfrac12-\varepsilon$ for a countable
   successor ordinal $\sigma$.

In particular these conclusions hold for every separable unital Cartan pair,
with $G$ its Weyl groupoid (Theorem 4.1 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
Items (1)–(6) are the assertions of
{prf:ref}`thm-dlc-five-length-comparison`: (1) is
{eq}`eq-dlc-five-length-dictionary`; (2) combines
{eq}`eq-dlc-five-unconditional-cohomological-order`,
{eq}`eq-dlc-five-length-automorphism-chain` and
{eq}`eq-dlc-five-length-zero-endpoint`; (3) is
{eq}`eq-dlc-five-length-derivation-alternative`; (4) is
{eq}`eq-dlc-five-length-complete-low-table` with
{eq}`eq-dlc-five-length-common-high-threshold`; (5) is
{eq}`eq-dlc-five-length-high-equality`; and (6) is the last item of that
theorem. For a separable unital Cartan pair $(A,D)$, Renault's theorem
({prf:ref}`thm-renault-cartan`) identifies $(A,D)$ with
$(C^*_{\mathrm r}(G;\Sigma),C(G^{(0)}))$ for its Weyl twist $\Sigma\to G$, where
$G$ is second countable, locally compact, Hausdorff, topologically principal and
étale, hence Polish and effective; its unit space, the spectrum of $D$, is compact
because $D$ contains the unit of $A$.
:::

*Proof summary.* A bounded real cocycle $c$ on $G$ acts on the sections of
the line bundle of the twist by multiplication by $ic$; this is a $*$-derivation
vanishing on $D$, and the map $c\mapsto D_c$ identifies the bounded cocycles,
the coboundaries and the norm closure of the coboundaries with
$\operatorname{aut}(A|D)$, $\operatorname{inn}(A|D)$ and its closure, because $G$
is effective. Multiplication by circle cocycles identifies $Z^1(G;\mathbb{T})$
with $\operatorname{Aut}^D(A)$ as Polish groups, carrying $B^1(G;\mathbb{T})$ onto
$\operatorname{Inn}^D(A)$. This gives (1). The remaining comparisons combine this
dictionary with the relative comparison theorems for Cartan inclusions of
{cite}`LupiniNormalizer2026` (the relative first dichotomy and the threshold above
which relative and absolute lengths agree), the absolute comparison of derivation
and automorphism lengths ({prf:ref}`thm-la-der-equality`), the comparison of
coefficients ({prf:ref}`thm-la-gcl-coefficients`) and the zero–half
equivalence ({prf:ref}`prop-la-gcl-zero-half`). The excluded values in (6)
come from the same sources and from
{prf:ref}`thm-la-dlc-successor-exclusion`. That all six quintuples in (4)
occur is {prf:ref}`thm-la-dlc-small-values`.

:::{prf:theorem} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-small-values

Each of the six quintuples of {prf:ref}`thm-la-dlc-comparison`(4) is the
dynamical length of a nuclear Cartan pair with trivial twist. Let $D_2$ be the
diagonal subalgebra of $M_2$, let $(A_{\mathrm{CAR}},D_{\mathrm{CAR}})$ be the CAR
algebra with its canonical tensor-product diagonal, and let
$(A_Y,D_Y)=(C(Y)\rtimes_\sigma\mathbb{Z}/2\mathbb{Z},C(Y))$ with $\sigma(x)=-x$, for
$Y=[-1,1]$ or $Y=X_0=\{0\}\cup\{\pm1/n:n\geq1\}$. Then

$$
\begin{array}{ll}
\ell(M_2,D_2)=(0,0,0,0,0), & \ell(A_{[-1,1]},D_{[-1,1]})=(0,0,1,0,1),\\
\ell(A_{X_0},D_{X_0})=(0,0,1,\tfrac12,1), &
\ell(A_{\mathrm{CAR}},D_{\mathrm{CAR}})=(0,\tfrac12,0,\tfrac12,\tfrac12),\\
\ell(A_{\mathrm{CAR}}\oplus A_{[-1,1]},D_{\mathrm{CAR}}\oplus D_{[-1,1]})
=(0,\tfrac12,1,\tfrac12,1), &
\ell(\widetilde{c_0(\mathbb{N},M_2)},\widetilde{c_0(\mathbb{N},D_2)})=(1,1,1,1,1),
\end{array}
$$

where the tilde denotes the unitisation
(Theorem 4.2 and Table 2 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-dlc-five-small-value-realization-rigidity` with
[](#tab-dlc-small-value-realizations).
:::

*Proof summary.* The derivation and automorphism lengths of these algebras,
absolute and relative, are computed in Propositions 7.13, 7.14
and 7.15 of {cite}`LupiniNormalizer2026`. For the two reflection pairs the relative
derivation and pointwise relative automorphism lengths vanish, so the dictionary
of {prf:ref}`thm-la-dlc-comparison`(1) gives $\rho=\tau=0$. The quintuple
$(0,\tfrac12,1,\tfrac12,1)$ comes from the direct-sum formula of
{prf:ref}`prop-la-dlc-direct-sums`, and the last example has setwise and
absolute automorphism lengths $1$, which the list of
{prf:ref}`thm-la-dlc-comparison`(4) completes to $(1,1,1,1,1)$.

:::{prf:theorem} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-successor-exclusion

Let $A$ be a separable unital C*-algebra and $\sigma$ a countable successor
ordinal. Then $\ell_{\operatorname{aut}}(A)\neq\sigma+\tfrac12-\varepsilon$ and
$\ell_{\operatorname{Aut}}(A)\neq\sigma+\tfrac12-\varepsilon$. Hence no coordinate
of the dynamical length of a separable unital Cartan pair takes such a value,
and neither does the real cohomological length of its Weyl groupoid
(Theorem 5.1 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-dlc-absolute-successor-exclusion` and {prf:ref}`cor-dlc-cartan-successor-exclusion`.
:::

*Proof summary.* By the absolute comparison
({prf:ref}`thm-la-der-equality`) it suffices to treat the derivation length,
and the case $\sigma=1$ was known (Corollary 8.5 of {cite}`LupiniDerivationLength2026`).
The residual of the inner derivations has a scalar presentation by the gradients
of continuous real functions on a compact metrizable space along a closed
symmetric incidence relation (Proposition 9.20 and
Lemma 9.21 of {cite}`LupiniDerivationLength2026`). The proof then works with such compact
incidence ranges: a $\boldsymbol\Sigma^0_3$ obstruction for a Banach space
continuously included in a Fréchet space, proved by a Vaught regularisation
argument; compact graph separation, which produces this obstruction whenever the
next incidence completion is proper; increasing countable families of compact
relations for the canonical limit topologies; and additive relativisation at all
canonical stages.

:::{prf:proposition} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: prop-la-dlc-direct-sums

For separable unital Cartan pairs $(A_1,D_1),\dots,(A_m,D_m)$,

$$
\ell\Bigl(\bigoplus_{j=1}^mA_j,\bigoplus_{j=1}^mD_j\Bigr)=\max_{1\leq j\leq m}\ell(A_j,D_j),
$$

the maximum being taken coordinatewise (Proposition 6.12 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`prop-dlc-five-universal-finite-sums`.
:::

*Proof summary.* The Weyl groupoid and twist of the sum are the disjoint
unions of those of the summands, so the cocycle pairs and the derivation and
automorphism pairs of the sum are finite products of those of the summands. The
phantom length of a finite product is computed by an operation on the scale that
agrees with the maximum except at lower fractional values, and these are excluded
by {prf:ref}`thm-la-dlc-successor-exclusion`.

:::{prf:corollary} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-twist-rigidity

Let $G$ be an effective locally compact Polish étale groupoid with compact unit
space, and for a twist $\Sigma\to G$ write
$\ell(C^*_{\mathrm r}(G;\Sigma),C(G^{(0)}))=(\rho,\tau,d_\Sigma,p_\Sigma,q_\Sigma)$.
Then $d_\Sigma$ and $q_\Sigma=\max\{d_\Sigma,\tau\}$ do not depend on $\Sigma$, so
the four coordinates $(\rho,\tau,d_\Sigma,q_\Sigma)$ depend only on $G$. The
coordinate $p_\Sigma$ equals $\tau$ unless $(\tau,d_\Sigma,q_\Sigma)=(0,1,1)$, in
which case it is $0$ or $\tfrac12$. Moreover $C^*_{\mathrm r}(G;\Sigma)$ has
continuous trace for some twist if and only if $G$ is proper and principal, if and
only if it has continuous trace for every twist
(Corollary 4.14 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
These are the assertions
{eq}`eq-dlc-five-geometric-absolute-automorphism-formula`,
{eq}`eq-dlc-five-four-twist-independent-coordinates`,
{eq}`eq-dlc-five-only-twist-sensitive-sheets` and
{eq}`eq-dlc-five-continuous-trace-twist-independence` of
{prf:ref}`cor-dlc-five-zero-derivation-twist-rigidity`, together with the
statement there that $p_\Sigma=\tau$ outside the displayed sheet.
:::

*Proof summary.* When the derivation length is $0$, the groupoid splits into
a proper principal part and finitely many minimal parts on which every twisted
algebra is simple and unital, and this geometric decomposition does not refer to
the twist; when it is positive, the comparison theorem expresses it through $\rho$.
Proper principal groupoids are amenable, so full and reduced twisted algebras
agree and have continuous trace, while continuous trace forces properness. The
remaining coordinates are then read off the list in
{prf:ref}`thm-la-dlc-comparison`(4).

:::{prf:proposition} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: prop-la-dlc-twist-dependence

There are a compact metrizable, effective, amenable Hausdorff étale groupoid $G$
and a twist $\Sigma_L\to G$ such that, with $D=C(G^{(0)})$,

$$
\ell(C^*_{\mathrm r}(G;\Sigma_L),D)=(0,0,1,0,1),\qquad
\ell(C^*_{\mathrm r}(G),D)=(0,0,1,\tfrac12,1)
$$

(Proposition 6.28 of {cite}`LupiniCartanLength2026`). Thus the exceptional sheet of
{prf:ref}`cor-la-dlc-twist-rigidity` occurs.
:::

:::{prf:proof}
This is {prf:ref}`prop-dlc-twist-dependent-setwise-length`; its two
quintuples lie on the sheet $(\tau,d,q)=(0,1,1)$ and differ in the coordinate $p$.
:::

*Proof summary.* Let $Y$ be the real projective plane and
$S=\{0\}\cup\{\pm1/n:n\geq1\}$, and let $G$ be the transformation groupoid of the
action of $\mathbb{Z}/2\mathbb{Z}$ on $Y\times S$ by $(y,x)\mapsto(y,-x)$. The twist
$\Sigma_L$ is built from the Hermitian line bundle $L$ on $Y$ obtained from the
trivial bundle on the sphere by the antipodal identification $(z,w)\sim(-z,-w)$;
its square is trivial, but it has no nowhere-zero continuous section. For this
reason every unitary normaliser of $D$ in $C^*_{\mathrm r}(G;\Sigma_L)$ lies in
$D$, so the setwise relative inner automorphisms coincide with the pointwise ones,
which form a closed subgroup, and $p=0$. For the trivial twist, automorphisms that
flip infinitely many of the pairs $\{1/n,-1/n\}$ are limits of inner ones without
being inner, and $p=\tfrac12$. The other coordinates are computed directly.

:::{prf:corollary} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-residual-collapse

Let $G$ be a residually topologically principal locally compact Polish étale
groupoid with compact unit space. For every twist $\Sigma\to G$, writing
$\ell(C^*_{\mathrm r}(G;\Sigma),C(G^{(0)}))=(\rho,\tau,d,p,q)$, one has $\rho=d$
and $\tau=p=q$; at or below the first level the dynamical length is
$(0,0,0,0,0)$, $(0,\tfrac12,0,\tfrac12,\tfrac12)$ or $(1,1,1,1,1)$, and if $d>0$
all five coordinates agree. No exactness hypothesis is needed, and the dynamical
length does not depend on the twist (Corollary 4.37 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-dlc-five-length-principal-inner-exact`.
:::

*Proof summary.* By {prf:ref}`thm-la-dlc-comparison` the only possible
failure of $\rho=d$ is $(\rho,d)=(0,1)$. If $\rho=0$, the geometric decomposition
of a residually topologically principal groupoid with vanishing bounded cohomology
into a compact principal part and finitely many minimal parts makes every twisted
algebra a finite direct sum of a unital continuous-trace algebra and simple unital
algebras, so all its derivations are inner and $d=0$. The list of
{prf:ref}`thm-la-dlc-comparison`(4) then gives the rest.

:::{prf:corollary} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-outer-vanishing

Let $G$ be as in {prf:ref}`cor-la-dlc-residual-collapse`, let $\Omega\to G$ be
a twist, and put $A=C^*_{\mathrm r}(G;\Omega)$ and $D=C(G^{(0)})$. The following
are equivalent: $\ell^1_{\mathrm b}(G;\mathbb{R})=0$; every derivation of $A$ is
inner; every derivation of $A$ vanishing on $D$ is inner;
$\ell^D_{\operatorname{Aut}}(A)\leq\tfrac12$; $\ell_{\operatorname{Aut}}(A|D)\leq\tfrac12$;
$\ell_{\operatorname{Aut}}(A)\leq\tfrac12$; $\operatorname{Inn}^D(A)$ is a
$\boldsymbol\Sigma^0_3$ subset of $\operatorname{Aut}^D(A)$; the pair $(A,D)$ does
not have the diagonal Akemann–Pedersen–Elliott property of
Definition 6.5 of {cite}`LupiniNormalizer2026`. Moreover
$\ell_{\operatorname{aut}}(A|D)=\ell_{\operatorname{aut}}(A)=\ell^1_{\mathrm b}(G;\mathbb{R})$
(Corollary 4.38 of {cite}`LupiniCartanLength2026`). This answers
(Problem 7.18 of {cite}`LupiniNormalizer2026`), which asked whether these equivalences
hold without an exact reference twist.
:::

:::{prf:proof}
This is {prf:ref}`cor-dlc-five-residual-exact-witness-outer-vanishing`: the
condition $\operatorname{out}(A)=0$ says that every derivation of $A$ is inner,
since every derivation of a C*-algebra is a combination of two $*$-derivations,
and $\operatorname{out}(A|D)=0$ says the same of the derivations vanishing on $D$.
:::

*Proof summary.* The dictionary of
{prf:ref}`thm-la-dlc-comparison`(1) and {prf:ref}`cor-la-dlc-residual-collapse`
give $\ell_{\operatorname{aut}}(A|D)=\ell^1_{\mathrm b}(G;\mathbb{R})=\ell_{\operatorname{aut}}(A)$
and $\ell^D_{\operatorname{Aut}}(A)=\ell^1(G;\mathbb{T})=\ell_{\operatorname{Aut}}(A|D)
=\ell_{\operatorname{Aut}}(A)$. The relative first dichotomy for Cartan inclusions
(Theorem 5.21 of {cite}`LupiniNormalizer2026`) identifies the vanishing of
$\operatorname{out}(A|D)$ with the bounds by $\tfrac12$. If
$\operatorname{out}(A|D)\neq0$ the pair has the diagonal APE property
(Proposition 6.13 of {cite}`LupiniNormalizer2026`), and the diagonal APE property forces
$\ell^D_{\operatorname{Aut}}(A)\geq1$ and prevents $\operatorname{Inn}^D(A)$ from being
$\boldsymbol\Sigma^0_3$ (Proposition 6.9 of {cite}`LupiniNormalizer2026`).

:::{prf:theorem} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-categorical-invariance

Let $G$ and $H$ be locally compact Polish groupoids, and suppose there are
continuous functors $F\colon G\to H$ and $K\colon H\to G$ with continuous natural
isomorphisms $\operatorname{id}_G\Rightarrow KF$ and $\operatorname{id}_H\Rightarrow FK$.
Then $\ell^1(G;\mathbb{R})=\ell^1(H;\mathbb{R})$ and
$\ell^1(G;\mathbb{T})=\ell^1(H;\mathbb{T})$, and if both unit spaces are compact,
$\ell^1_{\mathrm b}(G;\mathbb{R})=\ell^1_{\mathrm b}(H;\mathbb{R})$. If moreover $G$
and $H$ are effective and étale, then for all twists $\Sigma\to G$ and
$\Omega\to H$ the associated Cartan pairs have the same coordinates $\rho$,
$\tau$, $d$, $q$, and the same dynamical length unless
$(\tau,d,q)=(0,1,1)$ for both; this exception disappears if $G$ and $H$ are
residually topologically principal (Theorem 6.21 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-dlc-five-categorical-equivalence-invariance`.
:::

*Proof summary.* Pullback along $F$ and $K$ maps cocycles to cocycles and
coboundaries to coboundaries, and the natural isomorphisms provide explicit
potentials showing that the composites act as the identity on cohomology. The
resulting isomorphisms of groups with a Polish cover preserve phantom lengths.
The statements on Cartan pairs follow from
{prf:ref}`cor-la-dlc-twist-rigidity` and {prf:ref}`cor-la-dlc-residual-collapse`.

:::{prf:corollary} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-morita-kakutani

The conclusions of {prf:ref}`thm-la-dlc-categorical-invariance` hold for locally
compact Polish ample groupoids that are Morita equivalent, Kakutani equivalent or
weakly Kakutani equivalent in the sense of Theorem 3.12 of {cite}`FarsiKumjianPaskSims2019`
(Corollary 6.25 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-dlc-five-morita-kakutani-invariance`.
:::

*Proof summary.* By Theorem 3.12 of {cite}`FarsiKumjianPaskSims2019` the two
groupoids have isomorphic reductions $G|_U\cong H|_V$ to full clopen subsets of
their unit spaces. For an ample groupoid, reduction to a full open subset of the
unit space preserves the cohomology and, under the hypotheses of the
theorem, the dynamical length, and
{prf:ref}`thm-la-dlc-categorical-invariance` applies to the isomorphism of the
reductions. Residual topological principality is preserved by groupoid
equivalence (Theorem 3.4(ii) of {cite}`VanWykWilliams2024`).

:::{prf:corollary} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-no-lower-pair

No locally compact Polish groupoid $G$ with compact unit space has
$(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))=(\tfrac32,\tfrac32-\varepsilon)$
(Corollary 7.2 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-dlc-op-cor-no-lower-pair`.
:::

*Proof summary.* Since $\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})$
({prf:ref}`thm-la-gcl-coefficients`), the value $\tfrac32-\varepsilon$ makes the
real coboundaries a $\boldsymbol\Sigma^0_3$ subset of the cocycles. The norms of
coboundaries on an increasing sequence of compact sets of arrows are the norms of
gradients along compact incidence relations on the unit space, and the incidence
theorem behind {prf:ref}`thm-la-dlc-successor-exclusion` shows that a
$\boldsymbol\Sigma^0_3$ space of coboundaries is closed in the bounded cocycles for
the uniform norm, which forces $\ell^1_{\mathrm b}(G;\mathbb{R})\leq1$.

:::{prf:theorem} LogicArtificialis {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-exceptional-pair

There is a locally compact Polish principal groupoid $G$ with unit space
$\mathbb{R}/\mathbb{Z}$ and nonopen source map such that
$H^1_{\mathrm b}(G;\mathbb{R})\cong\mathbb{R}$ and the real coboundaries are the
difference of two $G_\delta$ subsets of the real cocycles but not an $F_\sigma$
subset; consequently

$$
\bigl(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{R}),\ell^1(G;\mathbb{T})\bigr)
=(1,\tfrac12+\varepsilon,\tfrac12+\varepsilon)
$$

(Theorem 7.14 of {cite}`LupiniCartanLength2026`). By
{prf:ref}`thm-la-gcl-open-source` such a groupoid cannot have an open source
map, so it is not the Weyl groupoid of a Cartan pair.
:::

:::{prf:proof}
The construction is {prf:ref}`thm-dlc-op-thm-exceptional-pair-realization`;
$D(\boldsymbol\Pi^0_2)$ is the class of differences of two $G_\delta$ sets and
$\boldsymbol\Sigma^0_2$ the class of $F_\sigma$ sets. By
{prf:ref}`thm-la-gcl-open-source` the pair
$(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))=(1,\tfrac12+\varepsilon)$
does not occur when the source map is open, and the Weyl groupoid of a Cartan pair
is étale, so its source map is open.
:::

*Proof summary.* The groupoid is the orbit equivalence relation of an
irrational rotation of the circle, with the usual topology on the unit space but a
finer topology on the arrows of each length $n$, obtained by splitting them at a
finite set of points that depends on $n$; this makes the source map nonopen. Its bounded real cohomology is spanned by one cocycle, the
coboundaries are uniformly closed in the bounded cocycles, which gives
$\ell^1_{\mathrm b}=1$, and an exact computation of the Borel class of the
coboundaries in the cocycles gives the value $\tfrac12+\varepsilon$.

:::{prf:remark}
:label: rem-la-dlc-af

Every value $L>1$ of the scale not excluded by
{prf:ref}`thm-la-dlc-comparison`(6) is the common value of all five
coordinates of the dynamical length of a separable unital Cartan pair, already
with trivial twist and principal amenable Weyl groupoid: standard AF diagonals of
$2$-subhomogeneous AF algebras realise every countable successor ordinal and,
over every nonzero countable ordinal $\mu$, both $\mu+\tfrac12$ and
$\mu+\tfrac12+\varepsilon$ (Remark 6.27 of {cite}`LupiniCartanLength2026`)
({prf:ref}`thm-la-afs-spectrum` and {prf:ref}`thm-la-afs-realizations`).
[](#sec-dynamical-spectra-af) computes all the dynamical spectra of AF
algebras and their Cartan pairs.
:::
