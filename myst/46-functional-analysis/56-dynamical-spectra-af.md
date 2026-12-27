(sec-dynamical-spectra-af)=
# Dynamical spectra of AF and scattered C*-algebras

The dynamical spectrum of a class of separable unital C*-algebras is the set of the dynamical
lengths $\ell(A)=(\ell_{\operatorname{aut}}(A),\ell_{\operatorname{Aut}}(A))$ of its members
({prf:ref}`def-la-dynamical-length`), and that of a class of Cartan pairs the set of their
dynamical lengths $\ell(A,D)=(\rho,\tau,d,p,q)$ ({prf:ref}`def-la-dlc-dynamical-length`). This
page computes the spectra of AF algebras, of their standard diagonals, of their C*-diagonals,
and of all their Cartan subalgebras. The positive derivation lengths of AF algebras are exactly
the countable successor ordinals and the two upper fractional values $\alpha+\tfrac12$ and
$\alpha+\tfrac12+\varepsilon$ of the scale $\omega_1^{\mathrm{Ph}}$ over every nonzero countable
ordinal $\alpha$; each is the common value of the five coordinates of a standard diagonal of a
$2$-subhomogeneous Fell AF algebra ([](#sec-fell-algebras)). AF algebras thus realise every
dynamical length of a separable unital C*-algebra and every dynamical length of a C*-diagonal;
of the Cartan values, they miss only $(0,0,1,0,1)$. The fractional values are those of the
boundary algebras of compact zero-dimensional incidence systems, which are constructed in
[](#sec-fractional-dynamical-lengths-af). This page also computes the spectra of the scattered,
continuous-trace, simple, and homogeneous classes, and shows that a calculation on finite blocks
need not determine the length of their compact wedge. For scattered algebras
([](#sec-afs-scattered-algebras)) the five coordinates are a common countable successor ordinal,
except at the zero tuple and at the single tuple $\mathbf S$ of a compact Weyl groupoid with
isotropy. The realisations of the successor values rest on diagonal boundary extensions, which
give scattered Fell algebras of every countable successor derivation and automorphism length
([](#sec-afs-boundary-fell)).

:::{prf:definition} Dynamical spectra
:label: def-la-afs-spectra

The *dynamical spectrum* $\operatorname{Spec}_{\mathrm{dyn}}(\mathcal X)$ of a
class $\mathcal X$ of separable unital C*-algebras is
$\{\ell(A):A\in\mathcal X\}$, and that of a class $\mathcal X$ of separable unital
Cartan pairs is $\{\ell(A,D):(A,D)\in\mathcal X\}$. Write $\mathsf{AF}$ for the
class of separable unital AF algebras, $\mathsf{AF}_{\mathsf{std}}$ for the
standard AF pairs ({prf:ref}`def-standard-af-diagonal`),
$\mathsf{AF}_{\mathsf{diag}}$ for the C*-diagonals in algebras of $\mathsf{AF}$, and
$\mathsf{AF}_{\mathsf{Cart}}$ for all Cartan pairs $(A,D)$ with $A\in\mathsf{AF}$;
and $\mathcal A$, $\mathcal K$, and $\mathcal C$ for the separable unital
C*-algebras, their C*-diagonal pairs, and their Cartan pairs. For $v$ in the scale
let $\Delta_k(v)=(v,\ldots,v)$, with $k$ entries, and put

$$
O=\{\beta+1:\beta<\omega_1\},\qquad
\mathcal F=\{\alpha+\tfrac12,\ \alpha+\tfrac12+\varepsilon:0<\alpha<\omega_1\},
\qquad V_{\mathsf{AF}}=O\cup\mathcal F,
$$

$$
\mathbf H=(0,\tfrac12,0,\tfrac12,\tfrac12),\quad
\mathbf S=(0,0,1,\tfrac12,1),\quad
\mathbf J=(0,\tfrac12,1,\tfrac12,1),\quad
\mathbf T=(0,0,1,0,1)
$$
:::

(sec-afs-notation-and-main-results)=
## Notation and the lower fractional exclusion

Standard AF pairs, C*-diagonals (also called Kumjian diagonals), and Cartan
pairs are as in [](#sec-fell-algebras) and [](#sec-cartan-pairs);
the lengths $d$, $q$, and $\ell(A,D)=(\rho,\tau,d,p,q)$ are defined in
[](#sec-afs-definitions). The *dynamical spectrum* of a class
is the set of lengths its members realise.

Let $\Delta_k(v)=(v,\ldots,v)$, with $k$ entries, and put

$$
\begin{aligned}
 O&=\{\beta+1:\beta<\omega_1\},\\
 \mathcal F&=
 \{\alpha+\tfrac12,\alpha+\tfrac12+\varepsilon:0<\alpha<\omega_1\},\\
 V_{\mathsf{AF}}&=O\cup\mathcal F.
\end{aligned}
$$ (eq-afs-vaffinal)

For each spectrum below, $V_{\mathsf{AF}}$ is the set of positive values
occurring in constant tuples. To state the low exceptions compactly, write

$$
\begin{aligned}
 \Delta_5(0)&=(0,0,0,0,0),& \mathbf H&=(0,\tfrac12,0,\tfrac12,\tfrac12),\\
 \mathbf S&=(0,0,1,\tfrac12,1),& \mathbf J&=(0,\tfrac12,1,\tfrac12,1).
\end{aligned}
$$

For general Cartan pairs we also use $\mathbf T=(0,0,1,0,1)$.

Write $\mathsf{AF}_{\mathsf{std}}$ for standard AF pairs, $\mathsf{AF}_{\mathsf{diag}}$ for
C*-diagonals in AF algebras, and $\mathsf{AF}_{\mathsf{Cart}}$ for arbitrary Cartan
pairs whose ambient algebra is AF.

:::{prf:theorem} Lower fractional exclusion
:label: thm-afs-lowerexclusion

Let $A$ be a separable unital C*-algebra and let $\sigma$ be a countable
successor ordinal. Then

$$
 d(A)\neq\sigma+\tfrac12-\varepsilon,\qquad q(A)\neq\sigma+\tfrac12-\varepsilon.
$$ (eq-afs-lowerexclusion)

For any separable unital Cartan pair $(A,D)$, no coordinate of
$\ell(A,D)$ takes such a value.
:::

:::{prf:proof}
This is {prf:ref}`thm-dlc-absolute-successor-exclusion` and {prf:ref}`cor-dlc-cartan-successor-exclusion`, proved in
[](#sec-dynamical-length-cartan-pairs).
:::

Let $\mathcal A$ be the class of all separable unital C*-algebras,
$\mathcal K$ the class of their Kumjian diagonal pairs, and
$\mathcal C$ the class of their Cartan pairs. For $\mathcal A$ the
spectrum records $\ell(A)$; for the other two it records $\ell(A,D)$.

:::{prf:remark} Structural classes
:label: rem-afs-determination-status

{prf:ref}`thm-afs-structural-spectra` gives the spectra for the
scattered, continuous-trace, simple, and homogeneous classes.
The scattered result persists under AF, preliminary, Fell, and fixed
$n$-subhomogeneous restrictions for $n\geq2$, including their
intersections. The simple AF class has the same spectra as the
general simple class. For preliminary, Fell, and fixed $n$-subhomogeneous
classes with $n\geq2$, the positive value set is
{eq}`eq-afs-vaffinal`.
:::

(sec-afs-definitions)=
## Background and comparison results

Each length used here comes from a subgroup with a Polish cover and
the canonical stages associated with that cover. We first recall the
scale on which the stages are measured, then identify the covers for
absolute and Cartan invariants, and finally record the comparisons
that let us pass among them.

(sec-afs-polish-covers-and-the-scale)=
### Polish covers and the scale

Let $N$ be a subgroup of a Polish group $P$ that admits a Polish group
topology for which the inclusion $N\hookrightarrow P$ is continuous.
Such a subgroup is called *Polishable*; its Polish
topology need not be the subspace topology. We write $P/N$ for the
quotient equipped with this Polish cover. Write
$H_\alpha=s_\alpha^N(P)$ for its canonically topologized Solecki
stages ({prf:ref}`def-cc-solecki-subgroups`), beginning with $H_0=\overline{N}^P$.
When it exists, the least ordinal $\alpha$ such that $H_\alpha=N$ is
the *Solecki rank* of the cover $P/N$.

Lengths are measured on the scale $\omega_1^{\mathrm{Ph}}$. At a zero or limit base $\lambda$,
and at a successor base $\sigma$, respectively, its order is

$$
\begin{aligned}
 \lambda<\lambda+\tfrac12<\lambda+\tfrac12+\varepsilon<\lambda+1,\\
 \sigma<\sigma+\tfrac12-\varepsilon<\sigma+\tfrac12
                  <\sigma+\tfrac12+\varepsilon<\sigma+1.
\end{aligned}
$$

Here $\varepsilon$ is formal. Left addition satisfies
$\beta+(\alpha+i)=(\beta+\alpha)+i$ whenever the symbols exist.

We now specify the ambient complexity classes.
Write an ordinal as $\lambda+n$, with $\lambda$ zero or limit and
$n<\omega$. The assigned pointclasses are:

$$
\begin{array}{c|c}
\text{index}&\Gamma_{\text{index}}\\ \hline
\lambda&\boldsymbol\Pi^0_{1+\lambda}\\
\lambda+\tfrac12&\boldsymbol\Sigma^0_{1+\lambda+1}\\
\lambda+\tfrac12+\varepsilon&D(\boldsymbol\Pi^0_{1+\lambda+1})\\
\lambda+n,\ n\geq1&\boldsymbol\Pi^0_{1+\lambda+n+1}\\
\lambda+n+\tfrac12-\varepsilon,\ n\geq1&
 \boldsymbol\Pi^0_{1+\lambda+n+1}\cup\boldsymbol\Sigma^0_{1+\lambda+n+1}\\
\lambda+n+\tfrac12,\ \lambda+n+\tfrac12+\varepsilon,\ n\geq1&
 D(\boldsymbol\Pi^0_{1+\lambda+n+1}).
\end{array}
$$

Here $D(\boldsymbol\Pi^0_\eta)$ is the class of differences of two
$\boldsymbol\Pi^0_\eta$ sets, equivalently intersections of a $\boldsymbol\Pi^0_\eta$
set with a $\boldsymbol\Sigma^0_\eta$ set. The Borel length
$\ell_{\boldsymbol\Delta}(P/N)$ is the least index $v$ with $N\in\Gamma_v(P)$.
At a successor $\sigma$ the multiplicative class is already assigned at
$\sigma$, so the sets newly available at $\sigma+\tfrac12-\varepsilon$ are the
additive ones and the assigned classes form an increasing family. The
condition
$\ell_{\boldsymbol\Delta}(P/N)\leq\sigma+\tfrac12-\varepsilon$ means that either
$\ell_{\boldsymbol\Delta}(P/N)\leq\sigma$ or
$N\in\boldsymbol\Sigma^0_{1+\sigma+1}(P)$.
The phantom length is specified by

$$
\begin{aligned}
 \ell_{\mathrm{Ph}}(P/N)\leq\alpha
 &\ \Longleftrightarrow\ H_\alpha=N,\\
 \ell_{\mathrm{Ph}}(P/N)\leq\alpha+\tfrac12
 &\ \Longleftrightarrow\ N\in\boldsymbol\Sigma^0_2(H_\alpha),\\
 \ell_{\mathrm{Ph}}(P/N)\leq\alpha+\tfrac12+\varepsilon
 &\ \Longleftrightarrow\ N\in D(\boldsymbol\Pi^0_2)(H_\alpha),\\
 \ell_{\mathrm{Ph}}(P/N)\leq\sigma+\tfrac12-\varepsilon
 &\ \Longleftrightarrow\ \ell_{\boldsymbol\Delta}(P/N)\leq\sigma+\tfrac12-\varepsilon
                  \quad(\sigma\text{ a successor}).
\end{aligned}
$$

Thus terminal $F_\sigma$ membership at a successor does not determine
the exact half-value without an ambient test. The phantom-to-Borel
map $\theta$ sends $\sigma+\tfrac12+\varepsilon$ to $\sigma+\tfrac12$ at
successor bases and fixes every other value; one has
$\ell_{\boldsymbol\Delta}=\theta\circ\ell_{\mathrm{Ph}}$
({prf:ref}`thm-dal-lupini-complexity`).

In the additive cases used below the first operation has the formula

$$
 s_1^N(H)=\bigcap_{U\ni0}(N+\overline{U}^{\,H}),
$$ (eq-afs-solecki)

where $U$ ranges over neighbourhoods in the Polish topology of $N$.
Successor stages carry the canonical neighbourhood topology; limit
stages are projective intersections. For Banach denominators the successor
stages are Banachable, while the limit stages are Fréchet.
For arbitrary Polish groups we use the canonical stages of
{prf:ref}`def-cc-solecki-subgroups`, which are characterised in
{prf:ref}`thm-cc-characterize-solecki`.

Canonical iteration gives
$s_\eta^N(s_\beta^N(P))=s_{\beta+\eta}^N(P)$. If
$\ell_{\mathrm{Ph}}(P/N)\geq1$, its numerical consequence needed here is
the threshold rule

$$
 \ell_{\mathrm{Ph}}(P/N)\leq1+\xi+i
 \ \Longleftrightarrow\
 \ell_{\mathrm{Ph}}(s_1^N(P)/N)\leq\xi+i,
 \quad i\in\{0,\tfrac12,\tfrac12+\varepsilon\}.
$$ (eq-afs-shift)

The lower fractional values are governed by the ambient test above.
For the absolute automorphism cover, {prf:ref}`lem-dal-automorphism-shift` gives
an exact shift identity.

For a Polishable subgroup, potential $\boldsymbol\Sigma^0_2$ complexity of its coset relation is
equivalent to $\boldsymbol\Sigma^0_2$ membership of the subgroup in its original ambient
topology, and the same equivalence holds at every level of the scale
({prf:ref}`thm-cc-polishable-complexity`).

:::{prf:lemma} Nesting of the successor thresholds
:label: lem-afs-threshold-nesting

Let $N$ be a Polishable additive subgroup of $P$, and write
$H_\alpha=s_\alpha^N(P)$. If $\sigma=\beta+1$ is countable, then

$$
 N\in\boldsymbol\Sigma^0_{1+\sigma+1}(P)
 \quad\Longrightarrow\quad
 N\in\boldsymbol\Sigma^0_3(H_\beta)
 \quad\Longrightarrow\quad N\in\boldsymbol\Sigma^0_2(H_\sigma).
$$

Thus the lower successor threshold is no larger than the half-threshold,
and terminal $D(\boldsymbol\Pi^0_2)\setminus\boldsymbol\Sigma^0_2$ membership precludes the
lower ambient additive alternative.
:::

:::{prf:proof}
Both implications follow from {prf:ref}`cor-cc-relativize`.
For the first, apply it with stage parameter $\beta$ and remaining
exponent $2$, since $1+\sigma+1=1+\beta+2$.
For the second, apply it inside $T=H_\beta$, with stage parameter $1$
and remaining exponent $1$. It gives
$N\in\boldsymbol\Sigma^0_2(s_1^N(T))=\boldsymbol\Sigma^0_2(H_\sigma)$.
:::

(sec-afs-the-two-absolute-coordinates)=
### The two absolute coordinates

Let $\operatorname{Der}(A)$ be the Banach space of bounded *-derivations of a
separable unital C*-algebra $A$. Its inner subspace is

$$
 N_A=\operatorname{inn}(A)=\{\operatorname{ad}(ih):h\in A_{\mathrm{sa}}\},
 \qquad
 \|\operatorname{ad}(ih)\|_{N_A}=\operatorname{dist}(h,Z(A)_{\mathrm{sa}}).
$$

This is a separable Banach space in its intrinsic quotient norm.
Write $P_A=\overline{N_A}^{\,\|\cdot\|_{\operatorname{Der}(A)}}$. It is separable even if
the full derivation space is not. The first outer-derivation residual is
$\mathrm{Ph}^1\operatorname{out}(A)=P_A/N_A$, with this Banach cover.
As in {prf:ref}`def-dal-derivation-length`, put

$$
 d(A)=
 \begin{cases}
 0,&\operatorname{Der}(A)=N_A,\\
 1+\ell_{\mathrm{Ph}}(P_A/N_A),&\operatorname{Der}(A)\ne N_A.
 \end{cases}
$$ (eq-afs-ddef)

Thus norm-closed inner derivations and the existence of an outer
derivation give $d(A)=1$, not $0$.
Also

$$
 q(A)=\ell_{\mathrm{Ph}}(\operatorname{Aut}(A)/\operatorname{Inn}(A)),
$$ (eq-afs-qdef)

where $\operatorname{Aut}(A)$ has the point-norm topology and $\operatorname{Inn}(A)$ has the
intrinsic quotient topology of $U(A)/U(Z(A))$.
For a class $\mathfrak A$ of algebras, set
$\operatorname{Spec}_{\mathrm{dyn}}(\mathfrak A)=\{(d(A),q(A)):A\in\mathfrak A\}$. The symbol
$\mathcal C$ remains reserved for classes of Cartan pairs.

(sec-afs-the-five-cartan-coordinates)=
### The five Cartan coordinates

For a separable unital Cartan pair $(A,D)$, {prf:ref}`thm-renault-cartan` gives a
second-countable locally compact Hausdorff topologically principal étale groupoid $G$ and a
twist $\Sigma\to G$. The groupoid is effective by
{prf:ref}`prop-effective-topologically-principal`; its unit space $X$ is compact because $D$ is
unital. One has

$$
                  (A,D)\cong(C^*_{\mathrm r}(G;\Sigma),C(X)).
$$

For $M=\mathbb R$ or $\mathbb T$, let $Z^1(G,M)$ be the continuous cocycles, with
the compact-open topology, and let
$B^1(G,M)=\partial C(X,M)$ carry the quotient Polish topology.
For real functions, $\partial f(\gamma)=f(r\gamma)-f(s\gamma)$;
for circle functions the difference is replaced by a quotient. Set

$$
 r(G)=\ell_{\mathrm{Ph}}(Z^1(G,\mathbb R)/B^1(G,\mathbb R)),\qquad
 \tau(G)=\ell_{\mathrm{Ph}}(Z^1(G,\mathbb T)/B^1(G,\mathbb T)).
$$

Let $Z^1_b(G,\mathbb R)$ have the uniform norm, and let
$P_G=\overline{B^1(G,\mathbb R)}^{\,\|\cdot\|_\infty}$. Define

$$
 \rho(G)=
 \begin{cases}
 0,&Z^1_b(G,\mathbb R)=B^1(G,\mathbb R),\\
 1+\ell_{\mathrm{Ph}}(P_G/B^1(G,\mathbb R)),&\text{otherwise}.
 \end{cases}
$$

Finally, with point-norm topologies on the ambient automorphism groups,

$$
 p(A;D)=\ell_{\mathrm{Ph}}\bigl(\operatorname{Aut}(A\mid D)/\operatorname{Inn}(A\mid D)\bigr),
$$

where the vertical bar denotes setwise preservation. The denominator
consists of the inner automorphisms preserving $D$, with its quotient
Polish topology from the unitary normaliser. For pointwise preservation
write $\operatorname{Aut}(A,D)$, with denominator
$\operatorname{Inn}(A)\cap\operatorname{Aut}(A,D)$. The cocycle dictionary identifies its quotient
with $Z^1(G,\mathbb T)/B^1(G,\mathbb T)$ as a group with a Polish cover
({prf:ref}`prop-dlc-cohomological-circle`).

Retaining the phantom length at every entry, define the *dynamical length* of a Cartan pair and
the *absolute dynamical length* of an algebra by

$$
 \ell(A,D)=(\rho(G),\tau(G),d(A),p(A;D),q(A)),
 \qquad
 \ell(A)=(d(A),q(A)).
$$ (eq-afs-elldef)

The dynamical spectrum of a class of pairs is the range of the quintuple, and the dynamical
spectrum of a class of algebras is the range of the pair $\ell(A)$. The ordinary real length $r$
is auxiliary and equals $\tau$ on the scale by {prf:ref}`thm-la-gcl-coefficients`. No coordinate
is projected in the displayed quintuple.

(sec-afs-comparison-theorems)=
### Comparison theorems

:::{prf:proposition} Comparison inputs on the scale
:label: prop-afs-inputs

The following statements hold with the preceding conventions.

- (i) The absolute coordinates agree when $d>0$. If $d=0$, then
  $q\in\{0,\tfrac12\}$. Neither is a nonzero limit ordinal,
  $\tfrac12+\varepsilon$, or $1+\tfrac12-\varepsilon$; $d$ cannot be $\tfrac12$.
- (ii) For a Cartan pair, $\rho=d$ or $(\rho,d)=(0,1)$.
  For a C*-diagonal with nuclear ambient algebra, $\rho=d$.
- (iii) One has $\rho\leq\tau\leq p\leq q$. If $\tau\geq1$, then
  $\rho=\tau=d=p=q$. If any coordinate exceeds $1$, all do
  and the tuple is $\Delta_5(v)$ for their common value $v$.
- (iv) When all coordinates are at most $1$, the universal list is

  $$
   \Delta_5(0),\quad \mathbf H,\quad \mathbf S,\quad \mathbf J,\quad\Delta_5(1),\quad
   \mathbf T=(0,0,1,0,1).
  $$

  Moreover, real–circle coefficient stability gives $r=0$ if and only if
  $\tau=0$.
:::

:::{prf:proof}

*Sources and conventions.* Part (i) is {prf:ref}`thm-la-der-equality` and {prf:ref}`cor-la-der-excluded-values`, together
with the shifted derivation definition. The bounded-real dictionary
is an isomorphism of Banach covers ({prf:ref}`prop-dlc-cohomological`); it therefore identifies the
length $\rho$ with the relative derivation length. Part (ii) follows
from {prf:ref}`thm-dlc-main-derivation` for general Cartan pairs;
metric normality is supplied by {prf:ref}`cor-cp-cartan-nc`(1).
For the
nuclear C*-diagonal clause, the Weyl groupoid is principal, hence residually topologically
principal, and nuclearity makes its twist exact, as recorded in
{prf:ref}`prop-dlc-semiregular-diagonal-ideal-generation`. Thus
{prf:ref}`thm-dlc-inner-exact-diagonal-derivation-zero` applies.

The circle dictionary is an isomorphism of Polish covers, so it identifies $\tau$ with the
pointwise relative automorphism length. Apply {prf:ref}`thm-dlc-automorphism-main` and
{prf:ref}`thm-dlc-high-relative-collapse`: parts (1) and (3) of
{prf:ref}`thm-dlc-high-relative-collapse` identify the first residuals and the global lengths
above the first level; the Cartan clause is {prf:ref}`cor-dlc-automorphism-main`. The
inequalities $\rho\leq\tau\leq p$ and the initial exclusions are in
{prf:ref}`thm-dlc-cartan-refined-half-exclusion`; $p\leq q$ is
{prf:ref}`prop-dlc-relative-basic-comparisons`(1). Together with part (ii) and the relative
first dichotomy {prf:ref}`thm-dlc-relative-first-dichotomy`, these give both the high equality
and the assertion that if one coordinate exceeds $1$, all five do. These statements use the
scale, including its ambient tests.

The six low quintuples are the list in
{prf:ref}`thm-dlc-five-small-value-realization-rigidity`, stated there on the same scale.
The initial relative fractional exclusions are also proved
directly in {prf:ref}`thm-dlc-cartan-refined-half-exclusion`. The assertion about $r=0$
follows from {prf:ref}`thm-la-gcl-closed-range`.
:::

The low list in part (iv) is an additional theorem, not a consequence
of the inequalities in parts (i)–(iii). The dependencies used here and in
[](#sec-fractional-dynamical-lengths-af) can be summarised as follows.

- Positive absolute equality: {prf:ref}`thm-la-der-equality`;
  {prf:ref}`prop-afs-inputs`(i).
- Real and circle dictionaries: {prf:ref}`prop-dlc-cohomological` and
  {prf:ref}`prop-dlc-cohomological-circle`; coefficient stability:
  {prf:ref}`thm-la-gcl-coefficients`.
- High comparison and independent low list: {prf:ref}`thm-dlc-relative-first-dichotomy`,
  {prf:ref}`thm-dlc-high-relative-collapse`, and
  {prf:ref}`thm-dlc-cartan-refined-half-exclusion`,
  {prf:ref}`prop-dlc-relative-basic-comparisons`(1), and
  {prf:ref}`cor-dlc-automorphism-main`;
  {prf:ref}`thm-dlc-five-small-value-realization-rigidity`.
- Relative cocycle dichotomy: {prf:ref}`prop-dlc-relative-outer-diagonal-ape` and
  {prf:ref}`cor-dlc-relative-elliott-dichotomy`.
- Boundary lifts and scalar terminal hardness: {prf:ref}`prop-afs-boundary-cartan-model` and
  {prf:ref}`prop-afs-boundary-derivations`,
  {prf:ref}`lem-afs-boundary-cocycle-sequences` and {prf:ref}`lem-afs-boundary-cocycle-first-stage`,
  and {prf:ref}`thm-afs-transfinite-summation`.
- General lower-fraction exclusion: {prf:ref}`thm-dlc-absolute-successor-exclusion`; compact
  incidence separation and tower transport.
- Limit incidence gauges and towers: {prf:ref}`lem-dlc-inc-lem-path-gauge` and
  {prf:ref}`prop-dlc-inc-prop-relation-tower` and
  {prf:ref}`prop-afs-lim-prop-relation-tower`.
- Finite products: {prf:ref}`lem-dlc-five-finite-product-operation` and
  {prf:ref}`lem-afs-directsum`.
- Scattered rigidity and ordinal witnesses: {prf:ref}`thm-gcl-scattered-real-rigidity`,
  {prf:ref}`prop-afs-scattered-compact-endpoint`, {prf:ref}`cor-afs-scattered-trichotomy`,
  {prf:ref}`prop-afs-realize`, and {prf:ref}`cor-afs-ordinal-fell-cartan`.
- Geometric decomposition and residual comparison: {prf:ref}`thm-dlc-geo-thm-main`,
  {prf:ref}`prop-dlc-geo-prop-compact-remainder`, and
  {prf:ref}`cor-dlc-five-length-principal-inner-exact`; [](#sec-afs-residual-vanishing) and
  the preliminary rows of {prf:ref}`thm-afs-structural-spectra`.

In particular, the high comparison excludes unequal positive successor
coordinates.

(sec-afs-periodic)=
## Intrinsic-ball gauges and terminal tests

We collect the completion and terminal tests used throughout the
incidence constructions. At a successor base the terminal pointclass
must be accompanied by its ambient additive test.

:::{prf:lemma} Intrinsic-ball completion
:label: lem-afs-suc-lem-completion

Let $E$ be a separable Fréchet space and let $N\subseteq E$ be a
Banachable linear subspace whose inclusion is continuous. Let $B_N$
be the closed unit ball of $N$ for its intrinsic norm and put

$$
 C=\overline{B_N}^{\,E},\qquad V=\bigcup_{t>0}tC,\qquad
 p(v)=\inf\{t>0:v\in tC\}.
$$

Then $p$ is a complete norm on $V$, its closed unit ball is $C$, the
inclusion $(V,p)\to E$ is continuous, and

$$
 s_1^N(E)=\overline{N}^{\,(V,p)},
$$

the canonical topology of the left side being the topology induced
by $p$.
:::

:::{prf:proof}
The set $C$ is closed, absolutely convex, and bounded for every
continuous seminorm $q$ of $E$: indeed $q$ is bounded on $B_N$ by
continuity of the inclusion, say by $M_q$, hence $q\le M_q$ on $C$.
Consequently $p$ is a norm on its linear span $V$ and
$q(v)\le M_qp(v)$ for all $v\in V$; in particular, the inclusion
$(V,p)\to E$ is continuous. For $t>0$, if $p(v)\le t$, then
$v\in(t+\eta)C$ for every $\eta>0$; since $C$ is closed, letting
$\eta\downarrow0$ gives $v\in tC$. The converse is immediate, and
the case $t=0$ follows from boundedness of $C$. Thus the closed
$p$-ball of radius $t$ is exactly $tC$.

Let $(v_n)$ be $p$-Cauchy. It is $p$-bounded, and hence lies in
$RC$ for some $R$ after enlarging $R$ to include finitely many initial
terms. It is Cauchy in every continuous seminorm of $E$, so completeness
of $E$ gives $v_n\to v$ in $E$; closedness of $RC$ gives $v\in V$.
Given $\varepsilon>0$, for all sufficiently large $m,n$ one has
$v_n-v_m\in\varepsilon C$. Fix such an $n$ and let $m\to\infty$ in
$E$. Since $\varepsilon C$ is closed, $v_n-v\in\varepsilon C$, or
$p(v_n-v)\le\varepsilon$. Thus $(V,p)$ is a Banach space.

By the canonical first-stage formula {eq}`eq-afs-solecki`,

$$
 s_1^N(E)=\bigcap_{m\ge1}\bigl(N+2^{-m}C\bigr),
$$

the intersection over the basic intrinsic neighbourhoods $2^{-m}B_N$
of $0$ in $N$. The right-hand side is precisely the set of $v\in V$
which lie within $p$-distance $2^{-m}$ of $N$ for every $m$, that is,
the $p$-closure of $N$ in $V$. The closures in $E$ of the intrinsic
neighbourhoods of $0$ in $N$, intersected with this subgroup, are
exactly its $p$-neighbourhoods of $0$, which identifies the canonical
topology.
:::

:::{prf:corollary} Sandwich criterion
:label: cor-afs-suc-cor-sandwich

Let $E$ and $N$ be as in {prf:ref}`lem-afs-suc-lem-completion` and let
$H\subseteq E$ be a Banach subspace, continuously included in $E$,
with $N\subseteq H$. Assume

- (a) $N$ is dense in $H$ for the norm of $H$;
- (b) $H\subseteq V$ and $p$ is equivalent to the norm of $H$ on $H$.

Then $s_1^N(E)=H$, with canonical topology the given Banach topology
of $H$.
:::

:::{prf:proof}
By (b) the space $H$ is $p$-complete, hence $p$-closed in $V$, and by
(a) it is the $p$-closure of $N$. Now apply
{prf:ref}`lem-afs-suc-lem-completion`.
:::

(sec-afs-successor-gauges-for-incidence-ranges)=
### Successor gauges for incidence ranges

Let $K$ be compact metrizable, let $E$ be a topological space, and let
$s,t:E\to K$ be continuous. Put

$$
 \partial f=f\circ s-f\circ t,\qquad
 I=\ker\partial,\qquad N=\partial C(K,\mathbb R),\qquad
 \|\partial f\|_N=\operatorname{dist}(f,I).
$$

The complexification $I+iI$ is a unital C*-subalgebra of $C(K)$.
Let $P$ be the uniform closure of $N$ in $C_b(E,\mathbb R)$ and put
$H_\alpha=s_\alpha^N(P)$. We have $\|n\|_\infty\leq2\|n\|_N$.
For $a>0$ write

$$
\begin{aligned}
 D_{\alpha,a}&=\overline{B_N(a)}^{\,H_\alpha},\qquad
 V_\alpha=\bigcup_{a>0}D_{\alpha,a},\\
 p_{\alpha+1}(x)&=\inf\{a>0:x\in D_{\alpha,a}\}.
\end{aligned}
$$

Closed and open intrinsic balls give the same gauge.
{prf:ref}`lem-afs-suc-lem-completion` shows that $(V_\alpha,p_{\alpha+1})$ is Banach,
$\|x\|_\infty\leq2p_{\alpha+1}(x)$, and

$$
 H_{\alpha+1}=\overline{N}^{\,(V_\alpha,p_{\alpha+1})}
$$

as canonically topologized spaces. If $H_{\alpha+1}=N$, uniqueness of
Polishable topologies and the Banach open mapping theorem give $C\geq1$
such that

$$
 \|n\|_N\leq C p_{\alpha+1}(n)\qquad(n\in N).
$$ (eq-afs-terminalconstant)

The ball is closed in stage $\alpha$, while its gauge $p_{\alpha+1}$
induces the topology of stage $\alpha+1$. In particular, $p_1$ is
the gauge of the intrinsic ball closed in $H_0=P$.

(sec-afs-an-exact-test-for-a-limit-half-step)=
### An exact test for a limit half-step

Let $N$ be a Banachable linear subspace of a separable
Fréchet space $Y$, continuously included, and let
$B_N$ denote its closed intrinsic unit ball.

:::{prf:lemma} The closed-ball test
:label: lem-afs-fsigmatest

The subspace $N$ is $F_\sigma$ in $Y$ if and only if
$\overline{B_N}^{\,Y}\subseteq N$.
:::

:::{prf:proof}
If the containment holds, then
$N=\bigcup_{m\ge1}m\overline{B_N}^{\,Y}$ is $F_\sigma$.
Conversely, write $N=\bigcup_jF_j$ with $F_j$ closed in $Y$.
Their inverse images under the intrinsic inclusion are closed
in the Banach space $N$. By Baire's theorem some $F_j$
contains an intrinsic ball $n_0+aB_N$, for some $n_0\in N$
and $a>0$. Taking its closure in $Y$ gives
$n_0+a\overline{B_N}^{\,Y}\subseteq F_j\subseteq N$.
Translate and scale to obtain the required containment.
:::

:::{prf:proposition} Limit-stage characterization
:label: prop-afs-limittest

Let $N\subseteq P$ be a dense Banachable subspace of a separable
Banach space, and let $\lambda$ be a nonzero
countable limit ordinal. Put $H_\lambda=s_\lambda^N(P)$.
Then

$$
\begin{aligned}
 \ell_{\mathrm{Ph}}(P/N)=\lambda+\tfrac12
 &\ \Longleftrightarrow\
 H_\lambda\ne N\ \text{ and }\ \overline{B_N}^{\,H_\lambda}\subseteq N,\\
 \ell_{\mathrm{Ph}}(P/N)=\lambda+\tfrac12+\varepsilon
 &\ \Longleftrightarrow\
 N\text{ is }D(\boldsymbol\Pi^0_2)\text{ but not }F_\sigma
                       \text{ in }H_\lambda.
\end{aligned}
$$
:::

:::{prf:proof}
The first equivalence follows from {prf:ref}`lem-afs-fsigmatest`
and the terminal threshold definition. If a
previous stage had already terminated, $H_\lambda=N$.
For the second equivalence, the stated terminal complexity makes
the next Solecki stage equal to $N$ and precludes earlier termination.
Since $N$ is not $F_\sigma$ in $H_\lambda$, one also has
$H_\lambda\ne N$.
:::

:::{prf:remark}
:label: rem-afs-limitshift

If $(P,N)$ is the real boundary pair of a standard AF groupoid, either
equality of {prf:ref}`prop-afs-limittest` gives the same full
absolute and standard Cartan value, because $1+\lambda=\lambda$; this
is how the two limit values are transported in
[](#sec-afs-limitfrac).
:::

(sec-afs-the-additional-successor-test)=
### The additional successor test

:::{prf:proposition} Separating the two successor half-values
:label: prop-afs-successortest

Let $P/N$ have Solecki rank $\sigma+1$, with $\sigma$ a
countable successor, and suppose $N$ is $F_\sigma$ in
$H_\sigma=s_\sigma^N(P)$. Then

$$
\begin{aligned}
 \ell_{\mathrm{Ph}}(P/N)=\sigma+\tfrac12-\varepsilon
 &\ \Longleftrightarrow\ N\in\boldsymbol\Sigma^0_{1+\sigma+1}(P),\\
 \ell_{\mathrm{Ph}}(P/N)=\sigma+\tfrac12
 &\ \Longleftrightarrow\ N\notin\boldsymbol\Sigma^0_{1+\sigma+1}(P).
\end{aligned}
$$

If instead $N\in D(\boldsymbol\Pi^0_2)(H_\sigma)\setminus\boldsymbol\Sigma^0_2(H_\sigma)$,
then $\ell_{\mathrm{Ph}}(P/N)=\sigma+\tfrac12+\varepsilon$.
:::

:::{prf:proof}
The $F_\sigma$ hypothesis gives the half-threshold, while the
rank hypothesis excludes all values at most $\sigma$. The
ambient additive alternative is exactly the lower fractional
threshold in the definition. {prf:ref}`thm-cc-complexity`(2d) gives the two alternatives. The last assertion
is case (2b) of the same theorem and the phantom definition;
{prf:ref}`lem-afs-threshold-nesting` excludes a lower ambient value.
:::

For derivation lengths this proposition is applied to the Banach residual $P_A/N_A$, and then
the defining shift {eq}`eq-afs-ddef` is applied. For automorphism lengths it can be applied in
the point-norm cover; alternatively {prf:ref}`lem-dal-automorphism-shift` applies to the first
uniform residual. At a nonzero limit base the additional lower symbol does not exist, so
{prf:ref}`prop-afs-limittest` needs no ambient additive split. Thus successor bases require an
additional ambient test, while the two limit tests suffice at limit bases.

:::{prf:theorem}
:label: thm-la-afs-rigidity

Let $A$ be a separable unital AF algebra with $\ell_{\operatorname{aut}}(A)>0$.
Then $\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)$. If $D$ is a
C*-diagonal of $A$, in particular a standard AF diagonal, then
$\ell(A,D)=\Delta_5(\ell_{\operatorname{aut}}(A))$; for an arbitrary Cartan
subalgebra $D$ of $A$ the same holds when $\ell_{\operatorname{aut}}(A)>1$.
For every separable unital Cartan pair, $\tau\geq1$ implies
$\rho=\tau=d=p=q$.
:::

:::{prf:proof}
The absolute equality is {prf:ref}`prop-afs-inputs`(i), which
holds without the AF hypothesis. For a C*-diagonal in the nuclear
algebra $A$, part (ii) gives $\rho=d$. If $d=1$, the low list
forces $\Delta_5(1)$; if $d>1$, part (iii) gives the constant
quintuple. The latter argument applies to every Cartan subalgebra.
The assertion for $\tau\geq1$ is part (iii).
:::

*Proof summary.* The first assertion is the equality of positive derivation
and automorphism lengths ({prf:ref}`thm-la-der-equality`), which needs no AF
hypothesis. For a C*-diagonal of a nuclear algebra, the Weyl groupoid is principal
and its twist exact, and the relative comparison of
{prf:ref}`thm-dlc-inner-exact-diagonal-derivation-zero` gives $\rho=d$. If $d=1$, the list of low quintuples
in {prf:ref}`thm-la-dlc-comparison`(4) leaves only $\Delta_5(1)$; if $d>1$, all
five coordinates exceed $1$ and agree, by {prf:ref}`thm-la-dlc-comparison`, for
every Cartan subalgebra. The last assertion is
{prf:ref}`thm-la-dlc-comparison`(5).

(sec-afs-low)=
## The low spectrum for arbitrary AF Cartan pairs

The positive rigidity theorem leaves a small number of low tuples to
consider. Among them, $\mathbf T=(0,0,1,0,1)$ occurs for a compact
groupoid with non-zero-dimensional unit space. We show
that it is excluded for every Cartan subalgebra of an AF algebra.

:::{prf:lemma} Closed real coboundaries force compactness
:label: lem-afs-compact

Let $G$ be an effective second-countable locally compact Hausdorff
étale groupoid with compact unit space $X$. Then
$B^1(G,\mathbb R)$ is closed in $Z^1(G,\mathbb R)$ if and only if $G$ is compact.
:::

:::{prf:proof}
Suppose the boundary group is closed. The open mapping theorem,
applied to the intrinsic Banach quotient of $C(X,\mathbb R)$ and its
closed Fréchet image, gives a compact symmetric $K\subseteq G$
containing $X$ and a constant $C$ such that

$$
 \operatorname{dist}(f,\ker\partial)\le C\sup_{\gamma\in K}|\partial f(\gamma)|
                       \quad(f\in C(X,\mathbb R)).
$$ (eq-afs-finitecontrol)

Choose an integer $n>2C$. We claim that any two points in the
same orbit are joined by an element of $K^{n-1}$.

Otherwise choose such $x,y$ with $y\notin K^{n-1}x$.
The compact relation induced by $K$ permits open sets
$U_0,\ldots,U_{n-1}$ with

$$
 K^jx\subseteq U_j,\qquad
 K\overline{U_j}\subseteq U_{j+1}\ (j<n-1),\qquad
 y\notin\overline{U_{n-1}}.
$$

To construct them, first separate the compact set $K^{n-1}x$
from $y$, then work backwards: for a compact relation the set
of points whose images lie in a prescribed open set is open.
Shrink the neighbourhoods using compactness and normality of $X$.
Choose continuous $0\le f_j\le1$ supported in $U_j$, with
$f_0(x)=1$ and $f_j=1$ on $K\operatorname{supp} f_{j-1}$ for $j\ge1$.
For $f=\sum_{j<n}f_j$, one has $f(x)=n$ and $f(y)=0$.
Symmetry of $K$ gives
$f_j(s\gamma)\le f_{j+1}(r\gamma)$ and the reversed inequality
for $\gamma\in K$, $j<n-1$. Summing gives
$|\partial f|\le1$ on $K$. Invariant functions have the same value
at $x$ and $y$, so $\operatorname{dist}(f,\ker\partial)\ge n/2>C$,
contradicting {eq}`eq-afs-finitecontrol`.

An effective second-countable étale groupoid is topologically
principal. The arrows with trivial-isotropy source are dense.
For each such arrow its endpoints determine it uniquely, so the
claim puts it in the compact set $K^{n-1}$. That set is closed
in $G$ and hence contains all of $G$. Thus $G$ is compact.

Conversely, a compact étale groupoid has finite source fibres
of locally constant cardinality. For a real cocycle $c$, set

$$
 f(x)=\frac{1}{|G_x|}\sum_{\gamma\in G_x}c(\gamma),
                    \qquad G_x=s^{-1}(x).
$$

Finite-cover charts show that $f$ is continuous. If
$\eta$ has $s(\eta)=x$ and $r(\eta)=y$, right multiplication by
$\eta$ is a bijection $G_y\to G_x$ and
$c(\gamma\eta)=c(\gamma)+c(\eta)$. Hence
$f(x)=f(y)+c(\eta)$, so, for the convention
$\partial f(\eta)=f(r\eta)-f(s\eta)$ used here, $c=-\partial f$.
Thus all real cocycles are coboundaries. For zero-dimensional unit spaces the
same argument works with clopen sets in place of the functions $f_j$.
:::

:::{prf:lemma} Compact groupoids with AF twisted algebras
:label: lem-afs-afunits

Suppose $G$ is compact étale Hausdorff and
$C^*_{\mathrm r}(G;\Sigma)$ is AF for some twist. Then $G^{(0)}$
is zero-dimensional.
:::

:::{prf:proof}
Write $X=G^{(0)}$ and $m(x)=|G_x|$. Properness of the local
homeomorphism $s$ makes it a finite covering locally, and $m$ is
locally constant. In local source and twist trivialisations,
the regular representations $\pi_x$ are continuous families of
$m(x)\times m(x)$ matrices. For a projection $e$ in the algebra,
$x\mapsto\operatorname{rank}\pi_x(e)$ is locally constant. Hence normalised
regular traces of self-adjoint finite-spectrum elements are
locally constant.

If $f\in C(X,\mathbb R)$ is invariant, then
$\pi_x(f)=f(x)1_{m(x)}$. AF algebras have dense self-adjoint
finite-spectrum elements. Taking normalised regular traces of
such approximants shows that $f$ is a uniform limit of locally
constant functions. It is therefore constant on every connected
component of $X$.
The orbit relation is compact, hence closed, and the orbit
space is compact Hausdorff. Invariant continuous functions
separate its points. Each connected component of $X$ is thus
contained in one orbit, which is finite. It is a singleton.
A compact Hausdorff totally disconnected space is
zero-dimensional, proving the assertion. The proof uses only the
density of self-adjoint finite-spectrum elements, so the same
conclusion holds when the twisted algebra has real rank zero.
:::

:::{prf:lemma} Free clopen matrix corners
:label: lem-afs-freematrix

Let $G$ be a compact second-countable Hausdorff étale groupoid with
zero-dimensional unit space $X$, and let $\Sigma$ be a twist over $G$.
Suppose that $B\subseteq X$ is a clopen transversal contained in the
free-unit locus, its saturation $O=[B]$ is clopen, and $|G_y|=m$ on
$B$. Then

$$
 (C^*_{\mathrm r}(G|_O;\Sigma),C(O))
 \cong (C(B,M_m),C(B,\operatorname{diag}_m)).
$$
:::

:::{prf:proof}
The source map over $B$ is a finite covering. After partitioning $B$
into finitely many clopen sets, its fibres can be enumerated by compact
open bisections $U_1,\ldots,U_m$ whose ranges are pairwise disjoint.
Thus $O$ is identified with $B\times\{1,\ldots,m\}$. Freeness gives a
unique arrow between any two sheets over the same point of $B$.

The circle bundles obtained by restricting the twist to the $U_i$ are
trivial after a further finite clopen refinement of $B$. Choose
continuous sections. Their quotients give continuous matrix units for
the arrows between sheets, and hence identify the twisted convolution
algebra with $C(B,M_m)$. Under this identification the functions on
$O$ are precisely the diagonal matrices.
:::

:::{prf:lemma} Isotropy produces nonclosed inner normalisers
:label: lem-afs-normalizers

Let $G$ be compact, effective, second-countable, Hausdorff, and
étale, with zero-dimensional unit space, and let $\Sigma$ be
any twist. If $G$ is not principal, then
$p(C^*_{\mathrm r}(G;\Sigma);C(G^{(0)}))>0$.
:::

:::{prf:proof}
Choose $x$ with nontrivial isotropy and a nonidentity isotropy element.
On the finite-dimensional regular space at $x$, its right twisted
translation is a monomial unitary $W$ with nonidentity permutation and
commutes with $\pi_x(A)$. Properness of the local homeomorphism $s$
makes the source fibres finite and their cardinality locally constant.
After restricting to a clopen neighbourhood of $x$, label the source
fibres and trivialise the twist, so the matrices $\pi_y(a)$ vary
continuously with $y$. For a dense sequence $(a_j)$ in the unit ball of
$A$, the commutators with the fixed matrix $W$ therefore tend uniformly
to zero as $y\to x$, for each fixed finite initial segment.

The nonunit isotropy is compact, and its source image is closed.
Effectiveness, together with second countability and the étale
Hausdorff hypotheses, makes the free-unit locus dense; in the present
compact situation it is therefore open and dense.

To obtain disjoint saturations, let $\pi:X\to X/G$ be the
orbit quotient. Saturation takes open sets to open sets and compact
sets to compact sets, so $\pi$ is open and closed and $X/G$ is compact
Hausdorff. It is also zero-dimensional: if a finite orbit is contained
in an invariant open set $U$, choose a clopen $C$ with the orbit
contained in $C\subseteq U$ and replace $C$ by
$X\setminus[X\setminus C]$. This is a clopen saturated neighbourhood of
the orbit contained in $U$.

Choose recursively a free point $y_n$ in the fixed source-label chart,
tending to $x$, and decreasing clopen neighbourhoods $V_n$ of $\pi(x)$
in $X/G$, so that
$\pi(y_n)\in V_n\setminus V_{n+1}$. The points can be taken close
enough to $x$ that the first $n$ commutator estimates are below $1/n$;
after choosing $y_n$, zero-dimensionality gives $V_{n+1}$ excluding
$\pi(y_n)$. Shrink a clopen neighbourhood $B_n$ of $y_n$ inside
$\pi^{-1}(V_n\setminus V_{n+1})$ so that the chosen source labels have
disjoint ranges and the estimates hold uniformly on $B_n$. The
disjoint ranges imply that $B_n$ meets each orbit in its saturation
exactly once, so it is a clopen transversal. The saturation
$O_n=[B_n]$ is clopen and remains inside
$\pi^{-1}(V_n\setminus V_{n+1})$; hence the $O_n$ are pairwise
disjoint. On each $B_n$ the source-fibre degree is the same number
$m$, and

$$
 \sup_{y\in B_n}\|[W,\pi_y(a_j)]\|<1/n\quad(j\le n).
$$

Apply {prf:ref}`lem-afs-freematrix` with the source labels and twist
trivialisation already fixed for the commutator estimates. It identifies
each restricted pair with $(C(B_n,M_m),C(B_n,\operatorname{diag}_m))$. The fixed monomial
matrix $W$ therefore defines a unitary $v_n$ in this corner.
With the central projection $e_n=1_{O_n}$, the unitary
$u_n=1-e_n+v_n$ normalises $D$. Its action on $D$ is nontrivial,
because $W$ has nonidentity permutation and the free sheets
are distinct. The commutator estimates, and the fact that
$e_n$ is central, imply $\operatorname{Ad}(u_n)\to\mathrm{id}$ point-norm: for
$a$ in the unit ball, first choose $a_j$ close to $a$ and then take
$n\ge j$, giving
$\|[u_n,a]\|\leq2\|a-a_j\|+\|[u_n,a_j]\|$.

Let $P=\operatorname{Aut}(A\mid D)$, $N_0=\operatorname{Inn}(A\mid D)$, and let
$B=\operatorname{Inn}(A)\cap\operatorname{Aut}(A,D)$ denote the pointwise inner subgroup.
Compactness and {prf:ref}`prop-afs-inputs` give $\tau=0$,
so $B$ is closed in the pointwise group, hence in $P$.
It is normal in $P$. The quotient $N_0/B$ is countable:
unitary normalisers act on $D$ by full compact open bisections,
and a second-countable ample groupoid has only countably many
compact open bisections. If $N_0$ were closed in $P$, this
quotient would be a countable Polish group, hence discrete.
But the nonidentity classes of $\operatorname{Ad}(u_n)$ converge to its
identity. This contradiction proves $N_0$ is not closed,
or equivalently $p>0$. For scattered unit spaces the free units $y_n$ can be
chosen isolated, with pairwise distinct finite orbits.
:::

:::{prf:proposition} The additional low tuple is excluded in AF algebras
:label: prop-afs-lowexclude

No Cartan pair with separable unital AF ambient algebra has
dynamical length $\mathbf T=(0,0,1,0,1)$.
:::

:::{prf:proof}
Suppose such a pair exists. Since $r=0$, the real boundary group
is closed.
{prf:ref}`lem-afs-compact` makes its Weyl groupoid compact, and
{prf:ref}`lem-afs-afunits` makes the unit space zero-dimensional.
Compactness makes the groupoid proper with Hausdorff orbit space.
If it is principal, its isotropy is trivial. Three facts are then used without
proof: the groupoid is measurewise
amenable; therefore the full and
reduced algebras of the Fell line bundle defined by the twist agree; and the full twisted algebra, hence also the
reduced one, has continuous trace. Every bounded derivation of a
separable unital continuous-trace algebra is inner ({prf:ref}`thm-continuous-trace-derivations`), so $d=0$,
a contradiction.
Otherwise {prf:ref}`lem-afs-normalizers` gives $p>0$, again a
contradiction.
:::

:::{prf:proposition}
:label: prop-la-afs-low-exclusion

No Cartan pair whose ambient algebra is a separable unital AF algebra has dynamical
length $\mathbf T=(0,0,1,0,1)$, although $\mathbf T$ is the dynamical length of the
reflection crossed product $(C([-1,1])\rtimes\mathbb{Z}/2\mathbb{Z},C([-1,1]))$
({prf:ref}`thm-la-dlc-small-values`).
:::

:::{prf:proof}
This is {prf:ref}`prop-afs-lowexclude`; the reflection crossed product of
the interval realises $\mathbf T$ by {prf:ref}`thm-la-dlc-small-values`.
:::

*Proof summary.* For $\mathbf T$ the real cohomological length vanishes, so
the real coboundaries of the Weyl groupoid form a closed subspace. For an effective
groupoid with compact unit space this forces the groupoid to be compact, and a
compact étale groupoid whose twisted algebra is AF has a zero-dimensional unit
space. A compact
principal groupoid has a Hausdorff orbit space and trivial isotropy, so it is
measurewise amenable; the reduced algebra of its
twist then has continuous trace, so every derivation is inner and $d=0$. If
the groupoid is not principal, a nonclosed set of inner normalisers coming from the
isotropy over the zero-dimensional unit space gives $p>0$. Either conclusion is
incompatible with $\mathbf T$.

(sec-afs-explicit-realisations-at-the-first-level)=
### Explicit realisations at the first level

:::{prf:example} The tuples $\Delta_5(0)$ and $\mathbf H$
:label: ex-afs-car

A finite-dimensional matrix algebra with its diagonal realises
$\Delta_5(0)$. The CAR algebra with a standard diagonal realises $\mathbf H$.
For a simple unital AF algebra every bounded derivation is
inner by {prf:ref}`thm-simple-derivations`;
for the infinite-dimensional CAR algebra its inner automorphism
group is a nonclosed $F_\sigma$ subgroup, giving $q=\tfrac12$.
The exact tuple follows from the principal comparison and the
low list (see also {prf:ref}`thm-la-dlc-small-values`). In particular, the assertion $d=q$ must
exclude $d=0$.
:::

:::{prf:example} The diagonal tuple at $1$
:label: ex-afs-one

Let $A_1=(\bigoplus_{n\ge1}^{c_0}M_2)^{\sim}$, with its
standard diagonal $D_1$. A bounded sequence of traceless self-adjoint
matrices implements a derivation on $A_1$; it is inner precisely
when that sequence tends to zero. On traceless $2\times2$
matrices the implementer norm and derivation norm are equivalent,
uniformly in the coordinate. Hence inner derivations are
norm-closed and proper, so $d(A_1)=1$.
{prf:ref}`thm-la-afs-rigidity` gives $\ell(A_1,D_1)=\Delta_5(1)$.
:::

:::{prf:lemma} Finite direct sums
:label: lem-afs-directsum

For finitely many phantom-scale values $v_1,\ldots,v_m$, put
$v=\max_jv_j$ and define

$$
 \mathcal J(v_1,\ldots,v_m)=
 \begin{cases}
 \sigma+\tfrac12,&v=\sigma+\tfrac12-\varepsilon\text{ for a successor }\sigma
                  \text{ and }v_j=\sigma\text{ for some }j,\\
 v,&\text{otherwise}.
 \end{cases}
$$ (eq-afs-finite-product-operation)

Each of the five dynamical lengths of a finite direct sum of
unital Cartan pairs is $\mathcal J$ of the corresponding lengths
of the summands. The same assertion holds for the two absolute lengths.
In particular, the maximum formula holds when all input lengths
are at most $1$, when all are equal, or when no lower successor
fraction is the largest input.
:::

:::{prf:proof}
For a finite product of groups with Polish covers, the length rule
{eq}`eq-afs-finite-product-operation` is
{prf:ref}`lem-dlc-five-finite-product-operation`. It rests on the product formula for
canonical stages and on the ambient pointclasses, and includes the exceptional mixture of an ordinal and a lower
successor fraction. We apply that rule to the covers defining the
dynamical coordinates, with the following normalisation for derivations.

Derivations preserve central summands, and their residual covers
are finite products. If every summand has derivation length zero,
so does the direct sum. Otherwise, writing $a_j$ for the residual
phantom lengths, the direct-sum derivation length is
$1+\mathcal J(a_1,\ldots,a_m)$. Left addition by $1$ preserves
the exceptional mixture in {eq}`eq-afs-finite-product-operation`.
A zero derivation coordinate has trivial residual and contributes
$a_j=0$; replacing such a coordinate by $1$ when evaluating a
nonzero sum cannot create an exceptional mixture. Hence the
normalised derivation coordinate obeys the same $\mathcal J$ rule.
The bounded-real coordinate has the identical normalisation and argument.

For automorphisms, the subgroup preserving each of the chosen
central summand projections is open in the point-norm topology.
It contains the inner subgroup, so passing to it does not
alter the length. Inside it the covers are finite products.
The real and circle cocycles on a finite groupoid disjoint
union are likewise finite products. Applying the product rule
to these covers proves the remaining coordinate formulas.
:::

:::{prf:example} The countable reflection model
:label: ex-afs-reflection

The ambient algebra of the following example is scattered, and the example supplies one of the
AF low-spectrum points. Let $X=\{a_n,b_n:n\ge1\}\cup\{\infty\}$ be the one-point
compactification of the displayed discrete set. The involution exchanges $a_n,b_n$ and fixes
$\infty$. Its transformation groupoid is compact and effective, and its reduced crossed product
has the concrete form

$$
 A_0=\{(F_n)\in\prod_nM_2:
                F_n\longrightarrow F_\infty\in C^*(J_2)\},
 \qquad J_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$ (eq-afs-reflectionalgebra)

The finite-dimensional algebras of sequences with arbitrary
finite head and constant tail in $C^*(J_2)$ have dense union.
Thus $A_0$ is unital AF. It is also scattered: it is an extension
of $C^*(J_2)\cong\mathbb C^2$ by $c_0(\mathbb N,M_2)$, and both ideal and
quotient are scattered. Its canonical Cartan subalgebra is
$C(X)$. Compactness gives $\rho=r=\tau=0$, while
{prf:ref}`lem-afs-normalizers` gives $p>0$.

For completeness, the formula
$\delta((F_n))=([i(-1)^nJ_2,F_n])$ defines a bounded derivation:
the commutators tend to zero since $F_\infty$ commutes with
$J_2$. It is outer, since an implementing convergent sequence
would have traceless parts $(-1)^nJ_2$, which do not converge.
The low comparison therefore gives the tuple $\mathbf S$.
The direct sum of this pair with the standard CAR pair has
tuple $\mathbf J$: all coordinates of the two summands are at most $1$,
so the product operation in {prf:ref}`lem-afs-directsum` is the maximum.
:::

For abstract Polish covers the exceptional branch of $\mathcal J$ remains
possible. For operator lengths and Cartan coordinates, however,
{prf:ref}`thm-afs-lowerexclusion` excludes every lower successor fraction,
so the exceptional branch never occurs. Finite direct sums of C*-algebras
and Cartan pairs therefore obey the ordinary coordinatewise maximum
formula. In particular, adjoining a summand whose coordinates are at most
$1$ to a common high-value tuple leaves the latter value unchanged.

(sec-afs-boundary-fell)=
## Boundary extensions and Fell algebras of every successor length

(sec-afs-diagonal-boundary)=
### Diagonal boundary extensions

The diagonal boundary algebras are split essential extensions of a commutative
algebra by $c_0(\mathbb N,M_2)$. Their Cartan subalgebras, derivations, and
automorphisms are computed from the boundary data.

:::{prf:definition} Diagonal boundary extensions
:label: def-afs-diagonal-boundary-extension

All function spaces here carry the uniform norm. Let $Y$ and $S$
be compact Polish spaces, and let

$$
r_{0},r_{1}:S\longrightarrow Y
$$

be continuous functions such that $r_{0}(S)\cup r_{1}(S)=Y$. Choose a
sequence $(s_{m})_{m\in \mathbb{N}}$ in $S$ such that every tail is dense in
$S$. Set

$$
J:=c_{0}(\mathbb{N},M_{2})
$$

and define

$$
\pi :C(Y)\longrightarrow \ell ^{\infty }(\mathbb{N},M_{2}),\qquad \pi
(f)_{m}=\begin{pmatrix}
f(r_{0}(s_{m})) & 0 \\
0 & f(r_{1}(s_{m}))\end{pmatrix}.
$$

Set

$$
A(Y,S,r_{0},r_{1})=\pi (C(Y))+J\subseteq \ell ^{\infty }\left( \mathbb{N},M_{2}\right) \text{.}
$$ (eq-afs-general-algebra)

Let $D_{2}\subseteq
M_{2}$ be the diagonal algebra and set

$$
D(Y,S,r_{0},r_{1}):=A(Y,S,r_{0},r_{1})\cap \ell ^{\infty}(\mathbb{N},D_{2})
=\pi(C(Y))+c_{0}(\mathbb{N},D_{2}).
$$ (eq-afs-canonical-diagonal)

We call $(Y,S,r_0,r_1,(s_m))$ *boundary data*; when they are fixed we abbreviate
$A(Y,S,r_0,r_1)$ to $A$.
:::

Since
every tail of $(s_{m})$ is dense,

$$
\limsup_{m\rightarrow \infty }\Vert \pi (f)_{m}\Vert =\Vert f\Vert _{\infty
}.
$$

Thus, $\pi$ induces an injective *-homomorphism

$$
C\left( Y\right) \rightarrow \left( \ell ^{\infty }/c_{0}\right) \left(
\mathbb{N},M_{2}\right)
$$

which is the Busby invariant for a *split essential* extension

$$
0\longrightarrow J\longrightarrow A(Y,S,r_{0},r_{1})\longrightarrow
C(Y)\longrightarrow 0
$$

with splitting $\pi$. Since $C\left( Y\right)$ is $1$-homogeneous (commutative) and $J$ is
$2$-homogeneous, it follows that $A$ is $2$-subhomogeneous. Furthermore, by
{prf:ref}`thm-scattered-cstar`(2), since $J$ is scattered, $A\left(
Y,S,r_{0},r_{1}\right)$ is
scattered if and only if $C\left( Y\right)$ is, which happens precisely when $Y$ is a countable
compact Polish space.

:::{prf:proposition} Canonical Cartan model
:label: prop-afs-boundary-cartan-model

For boundary data $(Y,S,r_0,r_1,(s_m))$, the algebra $D(Y,S,r_{0},r_{1})$ is a
Cartan subalgebra of $A(Y,S,r_{0},r_{1})$. Its Weyl groupoid is a principal
amenable étale equivalence relation with compact unit space, all of
whose orbits have cardinality at most two, and its Weyl twist is trivial.
:::

:::{prf:proof}
Put

$$
X=\bigl(\mathbb{N}\times\{0,1\}\bigr)\sqcup Y.
$$

Declare the points of $\mathbb{N}\times\{0,1\}$ isolated and take as a
neighbourhood base at $y\in Y$ the sets

$$
U\cup\{(m,i):m\geq N,\ r_i(s_m)\in U\},
$$

where $U$ is a neighbourhood of $y$ and $N\in\mathbb{N}$. This makes $X$ a
compact Polish space. Let $R$ be the equivalence relation on $X$ whose only
nontrivial classes are $\{(m,0),(m,1)\}$, topologized as the disjoint union
of its unit space and its discrete set of nonunit arrows. Then $R$ is a
locally compact Polish principal étale groupoid. It is the increasing
union of the open proper subgroupoids obtained by retaining only finitely
many nontrivial orbits, and hence it is amenable.

The two-point orbits are dense in the unit space. Indeed, every
neighbourhood of a point $y\in Y$ meets infinitely many of them, since
$r_0(S)\cup r_1(S)=Y$ and every tail of $(s_m)$ is dense in $S$.
The singleton-orbit representations are norm dominated by the family of
two-point-orbit representations: on $C_c(R)$ each singleton value is a
limit of the corresponding diagonal matrix entries along such a tail.
This inequality extends to the reduced completion. Consequently the
family of two-point-orbit regular representations is faithful.
The regular representation on the orbit $\{(m,0),(m,1)\}$ identifies an
element of $C_{\mathrm{r}}^{*}(R)$ with a matrix sequence whose diagonal
entries differ by a null sequence from

$$
\bigl(f(r_0(s_m)),f(r_1(s_m))\bigr),\qquad f\in C(Y),
$$

and whose off-diagonal entries tend to zero. Hence $C_{\mathrm{r}}^{*}(R)\cong A(Y,S,r_0,r_1)$, with $C(X)$ corresponding to the algebra in {eq}`eq-afs-canonical-diagonal`. The coordinatewise diagonal expectation is
faithful. To check maximal abelianness, if an element of $A$ commutes
with $D$, then it commutes with the two diagonal matrix units at each
coordinate; hence each of its matrices is diagonal and the element lies
in $D$. The finitely supported coordinate matrix units normalise $D$;
together with $D$ they generate $A$. Finally, $D$ contains the unit of
$A$. These facts verify all the Cartan conditions.
The preceding untwisted realisation identifies its Weyl groupoid with $R$
and its Weyl twist with the trivial twist.
:::

(sec-afs-boundary-ranges)=
### Boundary ranges

:::{prf:definition} Boundary ranges
:label: def-afs-boundary-ranges

For boundary data $(Y,S,r_0,r_1,(s_m))$, define the additive and
multiplicative boundary ranges

$$
\begin{aligned}
\mathcal{H}_{\mathbb{R}}& =\{f\circ r_{0}-f\circ r_{1}:f\in C(Y,\mathbb{R})\}\subseteq C(S,\mathbb{R}),
\end{aligned}
$$ (eq-afs-additive-range)

$$
\begin{aligned}
\mathcal{H}_{\mathbb{T}}& =\{\left( u\circ r_{0}\right) \,\left( u\circ
r_{1}\right) ^{\ast }:u\in C(Y,\mathbb{T})\}\subseteq C(S,\mathbb{T}).
\end{aligned}
$$ (eq-afs-multiplicative-range)

We equip $\mathcal{H}_{\mathbb{R}}$ with the quotient Banach topology
induced by the additive boundary map

$$
C(Y,\mathbb{R})\longrightarrow \mathcal{H}_{\mathbb{R}},\qquad f\longmapsto
f\circ r_{0}-f\circ r_{1},
$$

and $\mathcal{H}_{\mathbb{T}}$ with the quotient Polish group topology
induced by the multiplicative boundary map

$$
C(Y,\mathbb{T})\longrightarrow \mathcal{H}_{\mathbb{T}},\qquad u\longmapsto
(u\circ r_{0})(u\circ r_{1})^{*}.
$$

These topologies may be finer than the corresponding subspace topologies.
For $g\in C(S,\mathbb{R})$, let

$$
R^{\mathrm{sa}}(g)=\left( \mathrm{diag}\left( g\left( s_{m}\right) ,-g\left(
s_{m}\right) \right) \right) _{m\in \mathbb{N}}\in \ell ^{\infty }\left(
\mathbb{N},M_{2}\right) \text{.}
$$

Let $\left( M_{2}\right) _{\mathrm{sa}}$ be the space of self-adjoint $2\times 2$ matrices, and $\left( M_{2}\right) _{\mathrm{sa}}^{0}$ be the
space of $2\times 2$ self-adjoint matrices of trace $0$. If $a=\pi (f)+c\in
A(Y,S,r_{0},r_{1})_{\mathrm{sa}}$, where $f\in C(Y,\mathbb{R})$ and $c=(c_{m})_{m}\in c_{0}(\mathbb{N},(M_{2})_{\mathrm{sa}})$, put $c_{m}^{\circ
}=c_{m}-\frac{1}{2}\mathrm{tr}(c_{m})1$. The *traceless reduction* of $\left( a_{m}\right)$ is

$$
(a_{m}^{\circ })_{m}:=(a_{m}-\tfrac{1}{2}\mathrm{tr}(a_{m})1)_{m}=\frac{1}{2}R^{\mathrm{sa}}(f\circ r_{0}-f\circ r_{1})+(c_{m}^{\circ })_{m}.
$$

Put

$$
\mathcal{N}_{\mathbb{R}}=R^{\mathrm{sa}}(\mathcal{H}_{\mathbb{R}})+c_{0}(\mathbb{N},(M_{2})_{\mathrm{sa}}^{0}),\qquad
\widehat{\mathcal{N}}_{\mathbb{R}}:=R^{\mathrm{sa}}(\overline{\mathcal{H}}_{\mathbb{R}})+c_{0}(\mathbb{N},(M_{2})_{\mathrm{sa}}^{0}),
$$

subspaces of $\ell ^{\infty }(\mathbb{N},( M_{2}) _{\mathrm{sa}}^{0})$, the first with the
Banach topology transported by the algebraic bijection
$\mathcal{H}_{\mathbb{R}}\oplus c_{0}(\mathbb{N},(M_{2})_{\mathrm{sa}}^{0})\to\mathcal{N}_{\mathbb{R}}$,
$(h,c)\mapsto R^{\mathrm{sa}}(h)+c$. Finally let

$$
R^{\mathrm{pu}}(z)_{m}=\left[\begin{pmatrix}
z(s_{m}) & 0 \\
0 & 1\end{pmatrix}\right]\in PU(2)\qquad(z\in C(S,\mathbb T)),
$$

and let $G=\{(u_k)\in PU(2)^{\mathbb N}:\lim_ku_k=1\}$.
:::

Since $J$ is essential and each coordinate of $J$ is a full copy of $M_{2}$,
restriction to $J$ identifies $\mathrm{inn}\left( A\right)$ with

$$
\mathcal{N}_{\mathbb{R}}=R^{\mathrm{sa}}(\mathcal{H}_{\mathbb{R}})+c_{0}(\mathbb{N},(M_{2})_{\mathrm{sa}}^{0})\subseteq \ell ^{\infty }(\mathbb{N},\left( M_{2}\right) _{\mathrm{sa}}^{0})
$$ (eq-afs-general-inner-derivation-model)

with the Banach topology transported from $\mathrm{inn}(A)$ by restriction.
Equivalently, this is the topology transported by the algebraic bijection

$$
\mathcal{H}_{\mathbb{R}}\oplus c_{0}(\mathbb{N},(M_{2})_{\mathrm{sa}}^{0})
\longrightarrow \mathcal{N}_{\mathbb{R}},\qquad (h,c)\longmapsto R^{\mathrm{sa}}(h)+c.
$$

Restriction also identifies $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$
with

$$
\widehat{\mathcal{N}}_{\mathbb{R}}:=R^{\mathrm{sa}}(\overline{\mathcal{H}}_{\mathbb{R}})+c_{0}(\mathbb{N},(M_{2})_{\mathrm{sa}}^{0})\subseteq \ell
^{\infty }(\mathbb{N},\left( M_{2}\right) _{\mathrm{sa}}^{0})\text{.}
$$

:::{prf:proposition} Derivations of boundary extensions
:label: prop-afs-boundary-derivations

Let $Y$ and $S$ be compact Polish
spaces, and

$$
r_{0},r_{1}:S\longrightarrow Y
$$

be continuous functions such that $r_{0}(S)\cup r_{1}(S)=Y$. Choose
a sequence $(s_{m})_{m\in \mathbb{N}}$ in $S$ such that every tail is dense
in $S$. Define the corresponding C*-algebra $A:=A\left(
Y,S,r_{0},r_{1}\right)$. Then there exist iso-airomorphisms

$$
\mathrm{Ph}^{1}\mathrm{out}\left( A\right) \cong \widehat{\mathcal{N}}_{\mathbb{R}}/\mathcal{N}_{\mathbb{R}}\cong \overline{\mathcal{H}}_{\mathbb{R}}/\mathcal{H}_{\mathbb{R}}\text{.}
$$
:::

:::{prf:proof}
To simplify the notation, we denote $R^{\mathrm{sa}}$ simply by $R$, $\mathcal{H}_{\mathbb{R}}$ by $\mathcal{H}$, $\mathcal{N}_{\mathbb{R}}$ by $\mathcal{N}$, $\widehat{\mathcal{N}}_{\mathbb{R}}$ by $\widehat{\mathcal{N}}$, and $\left( M_{2}\right) _{\mathrm{sa}}^{0}$ by $V$.

Since the ideal $J$ is essential, the universal property of the multiplier
algebra determines an injective *-homomorphism $A\rightarrow M\left(
J\right)$. By this and the derivation property, the restriction map

$$
\mathrm{aut}\left( A\right) \rightarrow \mathrm{aut}\left( J\right) \text{, }\delta \mapsto \delta |_{J}
$$

produces a bi-Lipschitz Banach space embedding

$$
\mathrm{aut}\left( A\right) \rightarrow \mathrm{aut}\left( J\right) \cong
\ell ^{\infty }(\mathbb{N},V)\text{;}
$$

this is used here without proof. By the traceless-reduction formula above, this embedding maps
$\mathrm{inn}\left(
A\right)$ onto $\mathcal{N}_{\mathbb{R}}$; the factor $1/2$ does not change
the range because $\mathcal{H}_{\mathbb{R}}$ is a real vector space. Using tail density of
$\left( s_{m}\right)$, we have

$$
\operatorname{dist}(R(g),c_{0}(\mathbb{N},V))=\Vert g\Vert _{\infty }\qquad (g\in
C(S,\mathbb{R})).
$$ (eq-afs-additive-boundary-distance)

Notice that, for every

$$
a\in X:=R(C\left( S,\mathbb{R}\right) )+c_{0}(\mathbb{N},V)
$$

there exist unique $R^{\dagger }\left( a\right) \in C\left( S,\mathbb{R}\right)$ and $c\in c_{0}(\mathbb{N},V)$ such that

$$
a=R(R^{\dagger }\left( a\right) )+c
$$

and

$$
\mathrm{dist}(a,c_{0}(\mathbb{N},V))=\Vert R^{\dagger }(a)\Vert _{\infty }\text{.}
$$

This shows that

$$
0\rightarrow c_{0}(\mathbb{N},V)\rightarrow X\overset{R^{\dagger }}{\rightarrow }C\left( S,\mathbb{R}\right) \rightarrow 0
$$

is a *split* extension of Banach spaces, with splitting map $R$. Thus,
it restricts to a split extension of Banach spaces

$$
0\rightarrow c_{0}(\mathbb{N},V)\rightarrow \widehat{\mathcal{N}}\overset{R^{\dagger }}{\rightarrow }\overline{\mathcal{H}}\rightarrow 0\text{.}
$$

It follows that $\widehat{\mathcal{N}}$ is the closure of $\mathcal{N}$
inside $\ell ^{\infty }\left( \mathbb{N},V\right)$, and hence is the image
of $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$ under the restriction
embedding. Thus restriction induces a linear bijection

$$
\mathrm{Ph}^{1}\mathrm{aut}\left( A\right) \longrightarrow \widehat{\mathcal{N}}
$$

which, together with its inverse, is continuous and which maps $\mathrm{inn}\left( A\right)$ onto $\mathcal{N}$. Passing to the quotients therefore
gives an algebraic isomorphism

$$
\mathrm{Ph}^{1}\mathrm{out}\left( A\right) \longrightarrow \widehat{\mathcal{N}}/\mathcal{N}\text{.}
$$

The restriction map and its inverse are continuous linear lifts of this
isomorphism and its inverse, respectively. Hence this is an iso-airomorphism.

The quotient map $R^{\dagger }$ and its section $R$ satisfy

$$
(R^\dagger)^{-1}(\mathcal{H})=\mathcal{N}, \qquad R^{-1}(\mathcal{N})=\mathcal{H}.
$$

Consequently they induce mutually inverse algebraic isomorphisms

$$
\widehat{\mathcal{N}}/\mathcal{N}\rightleftarrows \overline{\mathcal{H}}/\mathcal{H}\text{.}
$$

Since $R^{\dagger }$ and $R$ are continuous linear lifts, these isomorphisms
are airomorphisms in both directions. This proves the second claimed
iso-airomorphism.
:::

There is an analogous result for automorphism length. With $G$ as in
{prf:ref}`def-afs-boundary-ranges`, restriction to $J$ identifies the inner
automorphisms with

$$
R^{\mathrm{pu}}(\mathcal{H}_{\mathbb{T}})G,
$$ (eq-afs-general-inner-automorphism-model)

which we equip with the Polish group topology transported from $\mathrm{Inn}(A)$
by restriction.

:::{prf:proposition} Automorphisms of boundary extensions
:label: prop-afs-boundary-automorphisms

Let $Y$ and $S$ be compact Polish
spaces, and

$$
r_{0},r_{1}:S\longrightarrow Y
$$

be continuous functions such that $r_{0}(S)\cup r_{1}(S)=Y$. Choose
a sequence $(s_{m})_{m\in \mathbb{N}}$ in $S$ such that every tail is dense
in $S$. Define the corresponding C*-algebra $A:=A\left(
Y,S,r_{0},r_{1}\right)$. Define

$$
G=\{\left( u_{k}\right) \in PU\left( 2\right) ^{\mathbb{N}}:\lim_{k}u_{k}=1\}\text{.}
$$

Then there exist iso-airomorphisms

$$
\mathrm{Ph}^{1}\mathrm{Out}\left( A\right) \cong \frac{R^{\mathrm{pu}}(\overline{\mathcal{H}}_{\mathbb{T}})G}{R^{\mathrm{pu}}(\mathcal{H}_{\mathbb{T}})G}\cong \overline{\mathcal{H}}_{\mathbb{T}}/\mathcal{H}_{\mathbb{T}}\text{.}
$$
:::

:::{prf:proof}
Write $R=R^{\mathrm{pu}}$, $\mathcal{H}=\mathcal{H}_{\mathbb{T}}$, and

$$
\mathcal{E}:=R(C(S,\mathbb{T}))G\subseteq PU(2)^{\mathbb{N}}.
$$

Endow $PU(2)$ with the compatible bi-invariant metric

$$
d_{\mathrm{pu}}(u,v):=\|\mathrm{Ad}(u)-\mathrm{Ad}(v)\|_{B(M_2)}
$$

and use the corresponding uniform metric $d_\infty$ on sequences. The group $G$ is a closed normal subgroup of $\mathcal{E}$. Tail density gives, for
every $z\in C(S,\mathbb{T})$,

$$
\begin{aligned}
\inf_{g\in G}d_\infty(R(z),g) &=\limsup_{m\to\infty}d_{\mathrm{pu}}(R(z)_m,1)
 \\
&=\sup_{s\in S}d_{\mathrm{pu}}\left( \left[\begin{pmatrix}
z(s) & 0 \\
0 & 1\end{pmatrix}\right],1\right).
\end{aligned}
$$ (eq-afs-multiplicative-boundary-distance)

Indeed, the first equality follows by truncating a sequence and replacing
its tail by the identity, and the second follows because every tail of $(s_m)_m$ is dense in $S$. The same formula shows that $\mathcal{E}$ is
closed in $PU(2)^{\mathbb{N}}$ for $d_\infty$. Indeed, suppose that

$$
p_n=R(z_n)g_n\longrightarrow p
$$

in $d_\infty$, where $z_n\in C(S,\mathbb{T})$ and $g_n\in G$. The
boundary-distance formula, applied to pairs of cosets, shows that $(z_n)_n$
is Cauchy for the uniform metric induced by

$$
\iota:\mathbb{T}\longrightarrow PU(2),\qquad \iota(z)=\left[\begin{pmatrix}
z & 0 \\
0 & 1\end{pmatrix}\right].
$$

The map $\iota$ is a continuous injection from the compact space $\mathbb{T}$
into the Hausdorff space $PU(2)$, hence is a homeomorphism onto its image;
the two compatible metrics on $\mathbb{T}$ are therefore uniformly
equivalent. Thus $(z_n)_n$ is uniformly Cauchy in the usual metric. Write $z_n\to z$. Then

$$
g_n=R(z_n)^{-1}p_n\longrightarrow R(z)^{-1}p.
$$

Since $G$ is closed, $g:=R(z)^{-1}p$ belongs to $G$, and hence $p=R(z)g\in\mathcal{E}$. In particular, $R(z)\in G$ only when $z=1$. Consequently

$$
q:\mathcal{E}\longrightarrow C(S,\mathbb{T}),\qquad q(R(z)g)=z,
$$ (eq-afs-multiplicative-boundary-quotient)

is a well-defined continuous quotient homomorphism with continuous section $R$. Formula {eq}`eq-afs-multiplicative-boundary-distance` also shows directly
that the quotient topology is the uniform topology of $C(S,\mathbb{T})$.
Moreover, $G$ and $C(S,\mathbb{T})$ are separable Polish groups, and the map

$$
C(S,\mathbb{T})\times G\longrightarrow \mathcal{E},\qquad (z,g)\longmapsto
R(z)g,
$$

is continuous and onto. Thus $\mathcal{E}$ is separable; since it is closed
in the complete uniform-metric group $PU(2)^{\mathbb{N}}$, it is Polish.

We next identify the inner automorphisms. Let $v\in U(A)$, and let $u\in C(Y,\mathbb{T})$ be its image in the quotient $A/J\cong C(Y)$. Then

$$
v-\pi(u)\in J,
$$

so, after passing to projective-unitary classes coordinatewise,

$$
([v_m])_m\in R\left((u\circ r_0)(u\circ r_1)^*\right)G.
$$

This proves that restriction to $J$ maps $\mathrm{Inn}(A)$ into $R(\mathcal{H})G$. Conversely, suppose $h=(u\circ r_0)(u\circ r_1)^*\in\mathcal{H}$ and $g=(g_m)_m\in G$. Since $U(2)\to PU(2)$ has local continuous sections, one
can choose lifts $\widetilde g_m\in U(2)$ of $g_m$ such that $\widetilde
g_m\to1$. The sequence

$$
v_m=
\begin{pmatrix}
u(r_0(s_m)) & 0 \\
0 & u(r_1(s_m))\end{pmatrix}\widetilde g_m
$$

is a unitary in $A$, and its projective-unitary sequence is $R(h)g$.
Therefore restriction maps $\mathrm{Inn}(A)$ exactly onto

$$
\mathcal{N}_{\mathbb{T}}:=R(\mathcal{H})G.
$$ (eq-afs-multiplicative-inner-model)

This restriction is isometric for the norm topology relevant here. More
precisely, if two coordinatewise inner automorphisms have projective-unitary
sequences $p=(p_m)_m$ and $p^{\prime }=(p^{\prime }_m)_m$, then

$$
\|\mathrm{Ad}(p)-\mathrm{Ad}(p^{\prime })\|_{B(A)} =\sup_m d_{\mathrm{pu}}(p_m,p^{\prime }_m).
$$ (eq-afs-automorphism-restriction-isometry)

The inequality from left to right follows by evaluating coordinatewise. For
the reverse inequality, use the copy of the unit ball of $M_2$ supported in
the $m$th summand of the essential ideal $J$, and then take the supremum
over $m$.

By {eq}`eq-afs-multiplicative-boundary-quotient`,

$$
\overline{\mathcal{N}_{\mathbb{T}}}^{\,d_\infty} =R(\overline{\mathcal{H}})G.
$$ (eq-afs-multiplicative-inner-closure)

Indeed, continuity of $q$ gives one inclusion, while approximating $z\in\overline{\mathcal{H}}$ uniformly by elements of $\mathcal{H}$ gives the
other. In particular, $R(\overline{\mathcal{H}})G=q^{-1}(\overline{\mathcal{H}})$ is a closed Polish subgroup of $\mathcal{E}$. Furthermore,

$$
\mathcal{N}_{\mathbb{T}}=q^{-1}(\mathcal{H})\vartriangleleft q^{-1}(\overline{\mathcal{H}})=R(\overline{\mathcal{H}})G,
$$

because $C(S,\mathbb{T})$ is abelian. Equation {eq}`eq-afs-automorphism-restriction-isometry` now shows that restriction
identifies the norm closure of $\mathrm{Inn}(A)$ with the right-hand side of {eq}`eq-afs-multiplicative-inner-closure`. To spell out the only completeness
point, a $d_\infty$-convergent sequence of coordinatewise inner
automorphisms has a convergent sequence of inverses as well, by
bi-invariance of $d_{\mathrm{pu}}$. Equation {eq}`eq-afs-automorphism-restriction-isometry` shows that the automorphisms
and their inverses converge uniformly on $A$; their limits are mutually
inverse *-homomorphisms. Thus the limit is again an automorphism of $A$.
Restriction is injective because an automorphism that fixes the essential
ideal $J$ pointwise fixes $A\subseteq M(J)$. By the norm-closure description
of $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ recalled above, restriction therefore
gives a topological group isomorphism

$$
\rho:\mathrm{Ph}^{1}\mathrm{Aut}(A)\longrightarrow R(\overline{\mathcal{H}})G
$$

which maps $\mathrm{Inn}(A)$ onto $\mathcal{N}_{\mathbb{T}}=R(\mathcal{H})G$. It follows that $\rho$ induces an algebraic isomorphism

$$
\mathrm{Ph}^{1}\mathrm{Out}(A)\longrightarrow \frac{R(\overline{\mathcal{H}})G}{R(\mathcal{H})G}\text{.}
$$

The maps $\rho$ and $\rho^{-1}$ are continuous homomorphic lifts of the
induced isomorphism and its inverse. Thus this is an iso-airomorphism.

Finally, restricting $q$ to $R(\overline{\mathcal{H}})G$ gives

$$
q^{-1}(\mathcal{H})=\mathcal{N}_{\mathbb{T}}, \qquad R^{-1}(\mathcal{N}_{\mathbb{T}})=\mathcal{H}.
$$

Thus $q$ and $R$ induce mutually inverse algebraic isomorphisms

$$
\frac{R(\overline{\mathcal{H}})G}{R(\mathcal{H})G} \rightleftarrows
\overline{\mathcal{H}}/\mathcal{H}\text{.}
$$

Since $q$ and $R$ are continuous homomorphic lifts, the two induced maps are
airomorphisms. This proves the second claimed iso-airomorphism.
:::

(sec-afs-length-one-example)=
### A Fell algebra of length one

The algebra of sequences of $2\times2$ matrices that converge to a diagonal matrix has as primitive spectrum the two-point $T_{1}$
compactification of the discrete space $\mathbb{N}$.

:::{prf:proposition} A Fell algebra of length one
:label: prop-afs-length-one-fell

Let $A_{0}\subseteq \ell ^{\infty }( \mathbb{N},M_{2})$ be the algebra of
sequences that converge to a diagonal matrix. Equivalently, $A_0=A(Y,S,r_0,r_1)$
for the two-point space $Y=\{0,1\}$, a one-point space $S=\{s\}$, and
$r_i(s)=i$. Then $A_{0}$ is separable, unital, $2$-subhomogeneous, scattered, and
satisfies Fell's condition. Moreover,

$$
\ell _{\operatorname{aut}}(A_{0})=\ell _{\operatorname{Aut}}(A_{0})=1.
$$
:::

:::{prf:proof}
The irreducible representations are the coordinate representations $\rho
_{m}:A_{0}\rightarrow M_{2}$ and the two quotient characters

$$
\chi _{0},\chi _{1}:A_{0}\longrightarrow \mathbb{C}
$$

obtained from the two diagonal entries. Thus $A_{0}$ is separable, unital,
and $2$-subhomogeneous. It is scattered because it is an extension of the
scattered algebras $c_{0}(\mathbb{N},M_{2})$ and $\mathbb{C}^{2}$. Every $\rho _{m}$ is isolated in the primitive spectrum. Every neighbourhood of
either $\chi _{0}$ or $\chi _{1}$ contains all but finitely many of the
coordinate points $\rho _{m}$. Hence the two quotient characters cannot be
separated by disjoint open sets, so $\mathrm{Prim}(A_{0})$ is not Hausdorff
and $A_{0}$ does not have continuous trace. A rank-one projection in the $m$-th summand of $c_{0}(\mathbb{N},M_{2})$ is a Fell section there. At the two
quotient characters, the constant projections

$$
e_{11}=\begin{pmatrix}
1 & 0 \\
0 & 0\end{pmatrix},\qquad e_{22}=\begin{pmatrix}
0 & 0 \\
0 & 1\end{pmatrix}
$$

are rank-one in $\rho _{m}$ for every $m\in \mathbb{N}$, and have value one
at $\chi _0$ and $\chi _1$, respectively. The projection $e_{11}$ has
rank one throughout the open neighbourhood
$\operatorname{Prim}(A_0)\setminus\{\chi_1\}$ of $\chi_0$, and $e_{22}$
does so on $\operatorname{Prim}(A_0)\setminus\{\chi_0\}$.
Since $\mathrm{Prim}(A_{0})$
is infinite and non-Hausdorff, $A_{0}$ is not a finite direct sum of simple
and homogeneous C*-algebras. The Akemann–Elliott–Pedersen theorem ({prf:ref}`thm-dal-aep`) therefore shows that $A_{0}$ has an outer
derivation. Here the boundary model has $S$ a singleton and
$Y=\{0,1\}$, so $\mathcal H_{\mathbb R}=C(S,\mathbb R)=\mathbb R$.
{prf:ref}`prop-afs-boundary-derivations` therefore gives
$\mathrm{Ph}^1\mathrm{out}(A_0)=0$. Since $\mathrm{out}(A_0)\ne0$,
the definition gives $\ell_{\mathrm{aut}}(A_0)=1$.
The comparison theorem
({prf:ref}`thm-la-der-equality`) then yields
$\ell_{\mathrm{Aut}}(A_0)=1$.
:::

(sec-afs-ordinal-fell)=
### Summation spaces

Separable unital $2$-subhomogeneous scattered Fell algebras of every countable
successor derivation and automorphism length are constructed from the diagonal
boundary extensions of [](#sec-afs-diagonal-boundary). The boundary
obstruction is a summation quotient on a countable ordinal interval, whose
phantom length is computed by peeling one Cantor–Bendixson level at a time.

The difference operator below is the basic analytic model. Its range
consists of increments that can be summed continuously not only at successor
points but also at every limit point of the ordinal. An arbitrary $c_{0}$-family has the required small individual increments, but its partial sums
need not have the compatibility demanded at limit points. This gap between
small increments and continuous summability is what produces higher
complexity.

:::{prf:definition} Summation spaces
:label: def-afs-summation-spaces

Throughout the summation and peeling arguments, $K$ is a compact ordered subset of $\omega_1$
increasingly order-isomorphic to $[0,\omega^\theta]$ for a nonzero countable ordinal $\theta$.
All assertions are transported along this increasing order isomorphism. This ordered hypothesis
is stronger than merely specifying the homeomorphism type of $K$; it ensures that the gaps used
below have the required ordinal order types. We also use the elementary interval $[0,1]$
separately. The Cantor–Bendixson derivatives of $K$ are obtained by removing the isolated points
repeatedly, with intersections at the limit steps. For a subset $J$ of $K$ with a largest
element $J_{\max }$, define $J^{-}=J\setminus \left\{ J_{\max }\right\}$. In particular,
$K^{-}=K\setminus \left\{ K_{\max }\right\}$. Define then

$$
c_{0}^{K}=\Delta _{0}^{K}:=c_{0}\left( K^{-},\mathbb{R}\right)
$$

where $K^{-}$ is regarded as a countable discrete space. Define also

$$
C^{K}:=C\left( K,\mathbb{R}\right)
$$

where $K$ is here regarded as a compact Polish space with respect to the
order topology. For an element $\xi$ of $K^{-}$ define $\xi +_{0}^{K}1$ to
be the immediate successor of $\xi$ in $K$, i.e., the least element of $K$
that is larger than $\xi$. Define the *difference operator* on $K$ by

$$
D^{K}:C^{K}\rightarrow \Delta _{0}^{K}\text{,\qquad }(D^{K}F)\left( \xi
\right) =F(\xi +_{0}^{K}1)-F\left( \xi \right) \text{\qquad }\left( \xi \in
K^{-}\right) \text{.}
$$

Define $\Delta _{\infty }^{K}\subseteq \Delta _{0}^{K}$ to be its range.
This is a Banach subspace of $\Delta _{0}^{K}$, called the subspace of $\infty$-summable sequences.

For $f\in \Delta _{0}^{K}$ one defines a *primitive* of $f$ to be a
preimage of $f$ under $D^{K}$, i.e., a function $F\in C^{K}$ such that $D^{K}F=f$. We also define $\hat{\Delta}_{\infty }^{K}$ to be the subspace of
$\Delta _{\infty }^{K}$ obtained as the image under $D^{K}$ of the closed
subspace

$$
\left\{ f\in C^{K}:f\left( K_{\min }\right) =f\left( K_{\max }\right)
=0\right\} \text{.}
$$

Thus, $\hat{\Delta}_{\infty }^{K}$ comprises the elements that admit a
primitive vanishing at the endpoints (smallest and largest element) of $K$.

Define the space with a Banach cover

$$
\mathcal{S}^{K}:=\Delta _{0}^{K}/\Delta _{\infty }^{K}\text{.}
$$

We let $\Vert \cdot \Vert _{\Delta _{0}^{K}}$ be the $\infty$-norm on $\Delta _{0}^{K}$, so that

$$
\Vert f\Vert _{\Delta _{0}^{K}}=\sup \left\{ \Vert f(\xi )\Vert :\xi \in
K^{-}\right\} \text{.}
$$

We also let $\Vert \cdot \Vert _{\Delta _{\infty }^{K}}$ be the norm on $\Delta _{\infty }^{K}$, which is given by

$$
\Vert D^{K}F\Vert _{\Delta _{\infty }^{K}}=\inf_{\lambda \in \mathbb{R}}\Vert F+\lambda \Vert _{C^{K}}=\tfrac{1}{2}\operatorname{osc}(F).
$$

We define $c_{00}^{K}$ to be the space of finitely supported real-valued
functions on $K^{-}$.

For every countable ordinal $\theta$, put

$$
K^{\theta }:=[0,\omega ^{\theta }].
$$

For this special ordinal interval we abbreviate $D^{K^{\theta }}$, $C^{K^{\theta }}$, $c_{0}^{K^{\theta }}$, $\Delta _{\delta }^{K^{\theta }}$,
and $\mathcal{S}^{K^{\theta }}$ as $D^{\theta }$, $C^{\theta }$, $c_{0}^{\theta }$, $\Delta _{\delta }^{\theta }$, and $\mathcal{S}^{\theta }$, respectively, where $\delta$ ranges over the ordinals at most $\theta$
together with the symbol $\infty$. In particular, the summation space of
order $1+\beta$ is $\mathcal{S}^{1+\beta }=c_{0}^{1+\beta }/\Delta _{\infty
}^{1+\beta }$.
:::

The following correction is made in the ambient increment norm. It is
not a density assertion in the intrinsic primitive norm, in which the
endpoint functional is continuous.

:::{prf:lemma}
:label: lem-afs-zero-correction

Let $K$ be as in {prf:ref}`def-afs-summation-spaces`.
For $d\in\Delta_\infty^K$ and $\epsilon>0$, there exists
$e\in\hat\Delta_\infty^K$ such that

$$
\|e-d\|_{\Delta_0^K}<\epsilon,
\qquad \|e\|_{\Delta_\infty^K}\leq\|d\|_{\Delta_\infty^K}.
$$

Moreover, the normalised primitive of $e$ takes its values in the closed
interval spanned by the values of the normalised primitive of $d$.
:::

:::{prf:proof}
Identify $K$ increasingly with $[0,\omega^\theta]$, and write $d=D^KF$
with $F(0)=0$. Choose $a<\omega^\theta$ such that
$\operatorname{osc}(F|_{[a,\omega^\theta]})<\epsilon/2$.
Choose an integer $M\geq1$ with $|F(a)|/M<\epsilon/2$; the points
$a,a+1,\ldots,a+M$ all lie below $\omega^\theta$. Define $\widetilde F=F$
on $[0,a]$, set $\widetilde F(a+j)=(1-j/M)F(a)$ for $0\leq j\leq M$,
and set $\widetilde F=0$ thereafter. This function is continuous: its
new jumps occur only at successor points, and it is eventually zero.
Its values lie in the original range interval, since $F(0)=0$.
Thus $e=D^K\widetilde F$ has the required endpoint and norm properties.
On the changed tail, each original increment has absolute value less
than $\epsilon/2$, while each new increment has absolute value less than
$\epsilon/2$. Before that tail the increments agree, proving the estimate.
:::

(sec-afs-first-phantom)=
### First phantom subspace recognition

If $N$ is a separable Banach space continuously and densely included
as a linear subspace of a separable Fréchet space $X$, we
write

$$
\mathrm{Ph}^{\alpha }\left( X/N\right) =s_{\alpha }^{N}\left( X\right) /N\text{,}
$$

where $s_{\alpha }^{N}\left( X\right)$ is the *Solecki subspace* of $X$
relative to $N$ of index $\alpha$. Then one has that

$$
s_{0}^{N}(X)=X,\qquad s_{1}^{N}(X)=\bigcap_{r>0}\left( N+r\overline{\mathrm{Ball}(N)}^{\,X}\right) ,
$$ (eq-afs-first-Solecki-step)

where $\mathrm{Ball}(N)$ is the closed unit ball of the given Banach
norm of $N$. The use of a norm here is essential; an arbitrary compatible
bounded metric would not give this formula.
Recursively, a successor stage is obtained by applying the same operation to
$N$ inside the preceding stage. At a limit ordinal $\lambda$, one takes the
intersection of the preceding stages and equips it with the *projective
Polish topology*, namely the coarsest topology making the inclusion maps
into all the earlier stages continuous.

We will repeatedly use the following quantitative form of the first-stage
recognition criterion. It is an immediate consequence of {prf:ref}`lem-cc-characterize-solecki`.

:::{prf:lemma}
:label: lem-afs-quantitative-solecki-recognition

Let $X$ be a separable Fréchet space and let $N\subseteq H\subseteq X$ be Banach linear subspaces.
Assume that:

1. $N$ is dense in $H$;
2. $H\in \boldsymbol{\Pi }_{3}^{0}(X)$;
3. there exists $\varepsilon >0$ such that

   $$
   \varepsilon \mathrm{Ball}(H)\subseteq \overline{\mathrm{Ball}(N)}^{\,X}\text{.}
   $$ (eq-afs-quantitative-Solecki-recognition)

Then $s_{1}^{N}(X)=H$.
:::

:::{prf:proof}
Condition (3), together with the density and complexity assumptions, is
exactly the neighbourhood condition in {prf:ref}`lem-cc-characterize-solecki`; hence that
lemma gives $s_{1}^{N}(X)=H$.
:::

We also record the elementary ball-closure calculation for a $c_0$-sum.
No identification of the corresponding quotient with a product quotient
is implicit in this calculation.

:::{prf:lemma}
:label: lem-afs-c0-ball-closure

For $i\in\omega$, let $N_i\subseteq X_i$ be Banach linear subspaces,
and assume that the norms of the inclusions $N_i\to X_i$ are uniformly
bounded. Put $N=(\bigoplus_iN_i)_{c_0}$ and
$X=(\bigoplus_iX_i)_{c_0}$. Then

$$
\overline{\mathrm{Ball}(N)}^{\,X}
 =X\cap\prod_i\overline{\mathrm{Ball}(N_i)}^{\,X_i}.
$$ (eq-afs-c0-sum-ball-closure)
:::

:::{prf:proof}
One inclusion follows by applying each coordinate projection.
For the other, first truncate an element of the right-hand side to
finitely many coordinates, with arbitrarily small error in $X$.
Approximate each retained coordinate by a member of $\mathrm{Ball}(N_i)$
and put zero elsewhere. The resulting element belongs to
$\mathrm{Ball}(N)$ and approximates the original element in $X$.
:::

The next lemma separates the formal ordinal bookkeeping from the analytic
peeling calculations.

:::{prf:lemma} Delayed towers
:label: lem-afs-delayed-tower-bookkeeping

Fix a countable ordinal $\alpha$, and
let $G/N$ be a phantom Polish group. Suppose that $(H_{\delta })_{\delta
\leq \alpha }$ is a decreasing family of Polish subgroups such that $H_{0}=G$
and $H_{\alpha }=N$. For every nonzero limit $\lambda \leq \alpha$, put

$$
H_{<\lambda }:=\bigcap_{\delta <\lambda }H_{\delta }\text{.}
$$

Assume that:

1. for $\delta <\alpha$, $s_{1}^{N}\left( H_{\delta }\right) =H_{\delta
   +1}$;
2. for $\lambda \leq \alpha$ limit, $s_{1}^{N}\left( H_{<\lambda
   }\right) =H_{\lambda }$.

For $0<\delta <\omega _{1}$ define

$$
-1+\delta =\begin{cases}
\delta -1\text{,} & 0<\delta <\omega , \\
\delta \text{,} & \omega \leq \delta <\omega _{1},\end{cases}
$$

and

$$
Q_{\gamma }=\bigcap_{\substack{ 0<\delta \leq \alpha  \\ -1+\delta +1\leq
\gamma }}H_{\delta }
$$

where an empty intersection is by convention equal to $G$. Then

$$
s_{\gamma }^{N}(G)=Q_{\gamma }\qquad (\gamma <\omega _{1})\text{.}
$$
:::

:::{prf:proof}
It follows by induction on $\gamma <\omega _{1}$ from the recursive
description of $s_{\gamma }^{N}$.
:::

(sec-afs-first-derivative)=
### First derivative

:::{prf:definition} Rank-one gaps
:label: def-afs-rank-one-gaps

Let $K$ be as in {prf:ref}`def-afs-summation-spaces`, with exponent $\theta>0$. Recall the definition of $a+_{0}^{K}1$ as the least
element of $K$ that is larger than $a$ for $a\in K^{-}$. By recursion one
can define $a+_{0}^{K}\beta$ for every ordinal $\beta$ whenever $a+_{0}^{K}\delta \in K^{-}$ for $\delta <\beta$. For ordinals $a<b$ we set $[a,b]_{K}=[a,b]\cap K$.

Consider the Cantor–Bendixson derivative $K^{\prime }\subseteq K$, which is
also a compact subspace of $\omega _{1}$. Define the *level-one skeleton* of $K$ to be

$$
K_{1}:=\{K_{\min }\}\cup K^{\prime }\text{.}
$$

If $a<b$ are consecutive points of $K_{1}$, we call $[a,b]_{K}$ a *rank-one gap*. Notice that we must have

$$
b=a+_{1}^{K}1=a+_{0}^{K}\omega \text{.}
$$

We denote the collection of rank-one gaps by $\mathcal{G}_{1}^{K}$. For $J=[a,a+_{1}^{K}1]_{K}\in \mathcal{G}_{1}^{K}$ according to the notation
above we have

$$
J^{-}=[a,a+_{0}^{K}\omega )_{K}\text{.}
$$

For such a $J$ and $d\in c_{0}^{K}$ define:

-

  $$
  P_{d}^{J}(a+_{0}^{K}m)=\sum_{k<m}d(a+_{0}^{K}k)
  $$
-

  $$
  \operatorname{osc}\nolimits^{J}\left( d\right) :=\sup_{k,m<\omega
  }|P_{d}^{J}(a+_{0}^{K}m)-P_{d}^{J}(a+_{0}^{K}k)|\text{.}
  $$

Let $\Delta _{\infty }^{J}$ be the space of $d\in c_{0}^{J}$ for which $(P_{d}^{J}(a+_{0}^{K}m))_{m<\omega }$ converges. Equivalently, $\Delta
_{\infty }^{J}=D^{J}(C^{J})$, consistently with the notation introduced in
{prf:ref}`def-afs-summation-spaces`. For $d\in \Delta _{\infty
}^{J}$, define the *limit value*

$$
P_{d}^{J}(a+_{1}^{K}1)=P_{d}^{J}(a+_{0}^{K}\omega ):=\lim_{m\rightarrow
\infty }P_{d}^{J}(a+_{0}^{K}m)\text{.}
$$ (eq-afs-gap-endpoint-value)

The corresponding normalised primitive $P_{d}^{J}\in C^{J}$ is the function
just defined. Put

$$
\Vert d\Vert _{\Delta _{\infty }^{J}}:=\inf_{c\in \mathbb{R}}\Vert
P_{d}^{J}+c\Vert _{\infty }=\tfrac{1}{2}\operatorname{osc}P_{d}^{J}.
$$

Define $\Delta _{1}^{K}$ to be the $c_{0}$-sum of the Banach spaces $\Delta
_{\infty }^{J}$ for $J\in \mathcal{G}_{1}^{K}$, which we can regard as a
Banach subspace of $\Delta _{0}^{K}$. Define the *rank-one collapse*
map by

$$
\Sigma _{1}^{K}:\Delta _{1}^{K}\longrightarrow \Delta _{0}^{K_{1}}\text{,}\qquad (\Sigma _{1}^{K}d)(a)=P_{d}^{[a,a+_{1}^{K}1]_{K}}(a+_{1}^{K}1).
$$ (eq-afs-gap-collapse-map)
:::

:::{prf:lemma}
:label: lem-afs-one-level-peeling

Let $K$ be as in {prf:ref}`def-afs-summation-spaces`, with the notation of
{prf:ref}`def-afs-rank-one-gaps`. Then

$$
\begin{aligned}
s_{1}^{\Delta _{\infty }^{K}}(\Delta _{0}^{K})& =\Delta _{1}^{K}
\end{aligned}
$$ (eq-afs-one-level-Solecki)

$$
\begin{aligned}
\Delta _{\infty }^{K}& =(\Sigma _{1}^{K})^{-1}(\Delta _{\infty }^{K_{1}}).
\end{aligned}
$$ (eq-afs-one-level-pullback)

The map

$$
\Sigma _{1}^{K}:\Delta _{1}^{K}\rightarrow \Delta _{0}^{K_{1}}
$$

is a split epimorphism in the category of Banach spaces. Hence it induces an
iso-airomorphism

$$
\Delta _{1}^{K}/\Delta _{\infty }^{K}\cong \Delta _{0}^{K_{1}}/\Delta
_{\infty }^{K_{1}}=\mathcal{S}^{K_{1}}\text{.}
$$ (eq-afs-one-level-quotient)
:::

:::{prf:proof}
Identify $K$ increasingly with $[0,\omega^\theta]$.
For $J=[a,b]\in\mathcal G_1^K$, write
$\nu_J(d)=\frac12\operatorname{osc}P_d^J$. The endpoint bound
$|P_d^J(b)|\leq2\nu_J(d)$ proves that $\Sigma_1^K$ maps
$\Delta_1^K$ boundedly to $c_0(K_1^-)$ with norm at most $2$.
For $c\in c_0(K_1^-)$, define $L_1c$ to have value $c(a)$ at the first
increment coordinate $a$ of each gap $[a,b]$, and zero at all other
coordinates. Its normalised primitive is zero at $a$ and equal to $c(a)$
on $(a,b]$. Hence

$$
\Sigma_1^KL_1c=c,\qquad
\|L_1c\|_{\Delta_1^K}=\tfrac12\|c\|_\infty.
$$

This proves the splitting assertion.

We next prove the pullback identity, including continuity at skeleton
accumulation points. If $d=D^KF$, restriction gives a primitive on each
gap, and their oscillations form a $c_0$-family. Indeed, infinitely many
distinct ordered gaps with oscillation bounded below would have points
from those gaps converging to the same accumulation point of $K$, contrary
to continuity of $F$. The function $F|_{K_1}$ is a primitive of
$\Sigma_1^Kd$.
Conversely, let $d\in\Delta_1^K$ and let $G\in C(K_1,\mathbb R)$ satisfy
$D^{K_1}G=\Sigma_1^Kd$. Define

$$
F(\xi)=G(a)+P_d^{[a,b]}(\xi)\quad(\xi\in[a,b]),
\qquad F|_{K_1}=G.
$$

The endpoint identities make these definitions agree. At an accumulation
of distinct gaps, their normalised primitives have supremum norm at most
$2\nu_J(d)\to0$, while the corresponding values of $G$ converge.
At a point approached within one gap, use continuity of that gap's
primitive. Thus $F$ is continuous everywhere and $D^KF=d$.
This proves {eq}`eq-afs-one-level-pullback`. The bounded section and the
pullback identity give the asserted iso-airomorphism of quotients.

It remains to recognise the first Solecki subspace. We verify the three
conditions of {prf:ref}`lem-afs-quantitative-solecki-recognition`.
First, finitely many gaps can be retained with arbitrarily small error
in the $c_0$-sum norm. The collapsed data of this truncation have finite
support and hence a continuous primitive on the skeleton. By the
pullback identity the truncation belongs to $\Delta_\infty^K$.
Thus $\Delta_\infty^K$ is dense in $\Delta_1^K$.
Second, convergence of the partial sums on each rank-one gap is a
$\boldsymbol\Pi_3^0$ condition in $c_0(K^-)$, as is the requirement that
the gap oscillations form a $c_0$-family. For the latter, each oscillation
is the supremum of countably many continuous functions, so its closed
sublevel sets give an $\forall\exists\forall$ test. Therefore
$\Delta_1^K\in\boldsymbol\Pi_3^0(\Delta_0^K)$.

Finally, we prove

$$
\tfrac12\mathrm{Ball}(\Delta_1^K)
 \subseteq\overline{\mathrm{Ball}(\Delta_\infty^K)}^{\,\Delta_0^K}.
$$ (eq-afs-bounded-primitive-closure-estimate)

Fix $d$ in the left-hand side and $\epsilon>0$. Retain finitely many
gaps so that all omitted increments have absolute value less than
$\epsilon$. On each retained gap, apply {prf:ref}`lem-afs-zero-correction`
to approximate its increments within $\epsilon$ by a primitive vanishing
at both endpoints. Each original normalised primitive has oscillation at
most $1$ and takes values in $[-1,1]$; the corrected primitive retains
this range bound. Paste these finitely many corrected primitives and put
zero on all other gaps. The result is a continuous function on $K$ with
values in $[-1,1]$, so its increments belong to
$\mathrm{Ball}(\Delta_\infty^K)$ and are within $\epsilon$ of $d$ in
$\Delta_0^K$. The recognition lemma now gives
{eq}`eq-afs-one-level-Solecki`.
:::

(sec-afs-higher-derivatives)=
### Higher derivatives

:::{prf:definition} Outer blocks
:label: def-afs-outer-blocks

Fix a countable ordinal $\beta$ and specialize the
preceding notation to the standard interval

$$
K:=K^{1+\beta }=[0,\omega ^{1+\beta }].
$$

Thus $\Delta _{0}^{K}=\Delta _{0}^{1+\beta }$ and $\Delta _{\infty
}^{K}=\Delta _{\infty }^{1+\beta }$. Choose ordinals $\left( 1+\beta \right)
[n]<1+\beta$ as follows. If $1+\beta$ is a successor ordinal, set $\left(
1+\beta \right) [n]=1+\beta -1$ for every $n\in \omega$. If $1+\beta$ is a
limit ordinal, let $(\left( 1+\beta \right) [n])_{n\in \omega }$ be a
strictly increasing sequence converging to $1+\beta$. When $\beta =0$, the
notation from {prf:ref}`def-afs-summation-spaces` gives $K^{0}=[0,1]$ and $\Delta _{0}^{0}=\mathbb{R}$. In every case,

$$
\omega ^{1+\beta }=\sum_{n<\omega }\omega ^{\left( 1+\beta \right) [n]}.
$$ (eq-afs-ordinal-block-decomposition)

Define the sequence $\left( \kappa _{n}\right)$ by setting:

- $\kappa _{0}=0$, and
- $\kappa _{n+1}=\kappa _{n}+\omega ^{\left( 1+\beta \right) [n]}$ for $n\in \omega$.

Then $\sup_{n}\kappa _{n}=\omega ^{1+\beta }$. We call

$$
B_{n}=[\kappa _{n},\kappa _{n+1}]
$$

the $n$-th *outer block*. Its increment-coordinate set is

$$
B_{n}^{-}=[\kappa _{n},\kappa _{n+1})\text{.}
$$

Translation by $\kappa _{n}$ identifies $B_{n}$ with $K^{\left( 1+\beta
\right) [n]}$ and $B_{n}^{-}$ with $(K^{\left( 1+\beta \right) [n]})^{-}$.

For $d\in \Delta _{0}^{K}$ such that $d|_{B_{n}^{-}}\in \Delta _{\infty
}^{\left( 1+\beta \right) [n]}$, let $P_{d}^{B_{n}}\in C^{B_{n}}$ be the
unique primitive of $d|_{B_{n}^{-}}$ satisfying $P_{d}^{B_{n}}(\kappa
_{n})=0$, and let

$$
t_{n}(d):=P_{d}^{B_{n}}(\kappa _{n+1})
$$

be its endpoint value. We also put

$$
S_{0}(d)=0,\qquad S_{n}(d)=\sum_{j<n}t_{j}(d).
$$
:::

:::{prf:lemma}
:label: lem-afs-primitive-gluing-criterion

Let $\beta$ be a countable ordinal, with the notation of
{prf:ref}`def-afs-outer-blocks`. For $d\in
\Delta _{0}^{1+\beta }$, the following assertions are equivalent:

1. $d\in \Delta _{\infty }^{K}$;
2. $d|_{B_{n}^{-}}\in \Delta _{\infty }^{B_{n}}$ for every $n\in \mathbb{N}$, $\sum_{n}t_{n}(d)$ converges, and $\lim_{n}\lVert P_{d}^{B_{n}}\rVert
   _{\infty }=0$.
:::

:::{prf:proof}
For $\beta =0$, the local conditions are automatic and $t_{n}(d)=d(n)$. Thus
the criterion reduces to the statement

$$
d\in \Delta _{\infty }^{[0,\omega ]}\quad \Longleftrightarrow \quad
\sum_{n<\omega }d(n)\text{ converges}.
$$

In general, the two implications follow by gluing the normalised block
primitives.

(1)$\Rightarrow$(2). If $d=D^{K}F$, replace $F$ by $F-F(0)$. On $B_{n}$ one
then has

$$
P_{d}^{B_{n}}(\xi )=F(\xi )-F(\kappa _{n}),\qquad t_{n}(d)=F(\kappa
_{n+1})-F(\kappa _{n}).
$$

Thus the local condition holds, and telescoping gives

$$
\sum_{j<n}t_{j}(d)=F(\kappa _{n})-F(0).
$$

Continuity of $F$ at $\omega ^{1+\beta }$ implies that these partial sums
converge. It also implies $\Vert P_{d}^{B_{n}}\Vert _{\infty }\rightarrow 0$: for sufficiently large $n$, the whole block $B_{n}$ lies in a neighbourhood
of the top point on which the oscillation of $F$ is arbitrarily small.

(2)$\Rightarrow$(1). Suppose that the three conditions hold, put

$$
S_{\infty }(d):=\sum_{j=0}^{\infty }t_{j}(d),
$$

and define

$$
F(\xi )=S_{n}(d)+P_{d}^{B_{n}}(\xi )\quad (\xi \in B_{n}),\qquad F(\omega
^{1+\beta })=S_{\infty }(d).
$$

The definitions agree at common block endpoints because $P_{d}^{B_{n}}(\kappa _{n+1})=t_{n}(d)$. Hence $F$ is continuous on $[0,\omega ^{1+\beta })$. Moreover,

$$
\sup_{\xi \in B_{n}}\Vert F(\xi )-S_{\infty }(d)\Vert \leq
|S_{n}(d)-S_{\infty }(d)|+\Vert P_{d}^{B_{n}}\Vert _{\infty }\longrightarrow
0,
$$

so $F$ is continuous at $\omega ^{1+\beta }$ as well. By construction $D^{K}F=d$, proving (1).
:::

We also record the elementary density observation used below. If $d$ has
finite support, put

$$
F(\eta)=\sum_{\xi<\eta}d(\xi)
       =\sum_{\xi\in\operatorname{supp}(d)}
          d(\xi)\,1_{(\xi,K_{\max}]}(\eta).
$$

Each interval $(\xi,K_{\max}]$ is clopen in $K$, so this finite sum is
continuous and $D^KF=d$. Thus every finitely supported increment function
belongs to $\Delta_\infty^K$, and these functions are dense in $c_0^K$.

We now interpolate between the ambient $c_{0}^{K}=\Delta _{0}^{K}$ space and
the global summation space $\Delta _{\infty }^{K}$. At level $\delta$, we
demand continuous primitives only on the gaps cut out by the $\delta$-th
Cantor–Bendixson derivative. Small $\delta$ imposes local conditions on
many short gaps; increasing $\delta$ merges these gaps and therefore
imposes progressively stronger compatibility on the partial sums. At the top
level there is one gap, so the condition is exactly the existence of a
global continuous primitive.

:::{prf:definition} Partial-primitive spaces
:label: def-afs-partial-primitive-spaces

Let $\beta$ be a countable ordinal and $K=K^{1+\beta}$. For $0<\delta \leq 1+\beta$, put

$$
K_{\delta }:=\{0\}\cup K^{(\delta )}
$$

where $K^{\left( \delta \right) }$ is the Cantor–Bendixson derivative of
order $\delta$ of $K$. Thus, $K^{\left( \delta \right) }$ contains
precisely the ordinals up to $\omega ^{1+\beta }$ of Cantor–Bendixson rank
at least $\delta$. Notice that $K_{1}$ agrees with the level-one skeleton
defined above.

Let $\mathcal{G}_{\delta }^{K}$ be the family of intervals $J=[a,b]$ whose
endpoints are consecutive points of $K_{\delta }$. Notice that in this case
we must have $b=a+\omega ^{\delta }$. The coordinate sets $J^{-}$ partition $K^{-}$. For $J\in \mathcal{G}_{\delta }^{K}$, retain the notation $\Delta
_{\infty }^{J}$ and $P_{d}^{J}$ introduced at level one. Define $\Delta
_{\delta }^{K}$ to be the $c_{0}$-sum of $\Delta _{\infty }^{J}$ for $J\in
\mathcal{G}_{\delta }^{K}$. Exactly as at level one, this can be seen as a
separable Banach subspace of $\Delta _{0}^{K}$.
:::

For $0<\gamma\leq\delta\leq1+\beta$, restriction of a continuous
primitive on a $\delta$-gap to its $\gamma$-gaps gives

$$
\|d\|_{\Delta_\gamma^K}\leq\|d\|_{\Delta_\delta^K},
\qquad \|d\|_\infty\leq2\|d\|_{\Delta_\delta^K}.
$$ (eq-afs-nested-gap-norms)

The smaller-gap oscillations form a $c_0$-family: outside finitely many
large gaps this follows from their norm decay, and within each retained
gap it follows from continuity of its primitive, as in the proof of
{prf:ref}`lem-afs-one-level-peeling`. Thus these are continuous inclusions,
and the spaces $\Delta_\delta^K$ form a decreasing chain. By definition,
$\Delta _{1+\beta }^{K}=\Delta _{\infty }^{K}$, since $K^{\left(
1+\beta \right) }=\{\omega ^{1+\beta }\}$, $K_{1+\beta }=\{0,\omega
^{1+\beta }\}$, and $\mathcal{G}_{1+\beta }^{K}=\left\{ K\right\}$.

:::{prf:definition} Collapse maps
:label: def-afs-collapse-maps

With the notation of {prf:ref}`def-afs-partial-primitive-spaces`, fix
$0<\delta \leq 1+\beta$. For $a\in K_{\delta }^{-}$ we let $a+_{\delta }^{K}1$ be the immediate successor of $a$ in $K_{\delta }$. Thus,

$$
a+_{\delta }^{K}1=a+\omega ^{\delta }\text{.}
$$

Define the level-$\delta$ *collapse map*

$$
\Sigma _{\delta }^{K}:\Delta _{\delta }^{K}\longrightarrow \Delta
_{0}^{K_{\delta }}\text{,}\qquad (\Sigma _{\delta
}^{K}d)(a)=P_{d}^{[a,a+_{\delta }^{K}1]_{K}}(a+_{\delta }^{K}1)\quad (a\in
K_{\delta }^{-}).
$$ (eq-afs-level-delta-collapse)
:::

The endpoint estimate and the one-coordinate section from the proof of {prf:ref}`lem-afs-one-level-peeling` give

$$
\Vert \Sigma _{\delta }^{K}(d)\Vert _{\Delta _{0}^{K_{\delta }}}\leq 2\Vert
d\Vert _{\Delta _{\delta }^{K}}.
$$ (eq-afs-level-delta-collapse-bound)

More explicitly, its bounded linear right inverse $L_\delta$ puts
$c(a)$ at the first increment coordinate of each $\delta$-gap $[a,b]$
and zero elsewhere; then $\|L_\delta c\|_{\Delta_\delta^K}
=\frac12\|c\|_\infty$. The same gluing argument as at level one gives

$$
\Delta_\infty^K=(\Sigma_\delta^K)^{-1}(\Delta_\infty^{K_\delta}).
$$ (eq-afs-level-delta-pullback)

Indeed, a global primitive restricts to the skeleton, and its gap
oscillations form a $c_0$-family. Conversely, if $G$ is a primitive of the
collapsed data, put $F(\xi)=G(a)+P_d^{[a,b]}(\xi)$ on each gap.
Endpoint matching gives consistency, and $c_0$-decay of the gap
oscillations together with continuity of $G$ gives continuity at every
accumulation point. These observations also show that retaining only
finitely many $\delta$-gaps gives an element of $\Delta_\infty^K$ and
approximates any element of $\Delta_\delta^K$ in its intrinsic norm.

We need a stronger form of zero-endpoint correction for the projective
topology at a limit stage.

:::{prf:lemma}
:label: lem-afs-lower-norm-zero-correction

Let $J$ be increasingly order-isomorphic to $[0,\omega^\theta]$, where
$\theta>0$, with the spaces of {prf:ref}`def-afs-summation-spaces`
and {prf:ref}`def-afs-partial-primitive-spaces` transported to $J$ along this
isomorphism, and let $0\leq\gamma<\theta$. For $d\in\Delta_\infty^J$ and
$\epsilon>0$, there is $e\in\hat\Delta_\infty^J$ such that

$$
\|e-d\|_{\Delta_\gamma^J}<\epsilon,
\qquad \|e\|_{\Delta_\infty^J}\leq\|d\|_{\Delta_\infty^J}.
$$

The normalised primitive of $e$ takes its values in the range interval
of the normalised primitive of $d$.
:::

:::{prf:proof}
The case $\gamma=0$ is {prf:ref}`lem-afs-zero-correction`. Suppose
$\gamma>0$, identify $J$ with $[0,\omega^\theta]$, and write $d=D^JF$
with $F(0)=0$. Since $\gamma<\theta$, the $\gamma$-skeleton has arbitrarily
many consecutive gaps in every tail. Choose $a$ in this skeleton so that
$\operatorname{osc}(F|_{[a,\omega^\theta]})<\epsilon$, and an integer
$M\geq1$ with $|F(a)|/M<\epsilon$. Put $a_j=a+\omega^\gamma j$ for
$0\leq j\leq M$; these points lie below $\omega^\theta$.
Keep $\widetilde F=F$ on $[0,a]$, and set

$$
\widetilde F(\xi)=(1-(j+1)/M)F(a)
\quad\text{for }\xi\in(a_j,a_{j+1}],\ 0\leq j<M.
$$

Set $\widetilde F=0$ on $[a_M,\omega^\theta]$. Its new jumps occur at
the first successor point of each selected gap, so it is continuous.
Its values lie in the original range interval, and it vanishes at the
two endpoints. On each changed $\gamma$-gap,

$$
\operatorname{osc}(\widetilde F-F)
\leq \operatorname{osc}\widetilde F+\operatorname{osc}F<2\epsilon.
$$

On every preceding gap the difference vanishes. Taking half the
supremum of these oscillations proves the required $\Delta_\gamma^J$
estimate for $e=D^J\widetilde F$. Membership in that space also follows
from {eq}`eq-afs-nested-gap-norms`. The range bound proves the intrinsic
norm estimate. Notice that no small error in the top primitive norm is
claimed.
:::

:::{prf:definition} Activation of the levels
:label: def-afs-activation

With the notation of {prf:ref}`def-afs-partial-primitive-spaces`, the delay at a
nonzero limit is encoded by the ordinal

$$
-1+\delta +1:=\begin{cases}
\delta , & 0<\delta <\omega , \\
\delta +1, & \omega \leq \delta <\omega _{1}.\end{cases}
$$ (eq-afs-activation-ordinal)

For $\gamma <\omega _{1}$, define

$$
P_{\gamma }^{K}:=\bigcap_{\substack{ 0<\delta \leq 1+\beta  \\ -1+\delta
+1\leq \gamma }}\Delta _{\delta }^{K}.
$$ (eq-afs-formal-P-beta-gamma)

where by convention we let this be $\Delta _{0}^{K}$ when the index set is
empty. We endow $P_{\gamma }^{K}$ with the projective topology generated by $\Vert \cdot \Vert _{\infty }$ and the norms $\Vert \cdot \Vert _{\Delta
_{\delta }^{K}}$ for $0<\delta \leq 1+\beta$ with $-1+\delta +1\leq \gamma$. This makes it a separable Fréchet space. If there is a largest ordinal
$0<\delta \leq 1+\beta$ satisfying $-1+\delta +1\leq \gamma$, this
topology is simply the Banach topology of $\Delta _{\delta }^{K}$ by the
nesting established above. If $\lambda\leq1+\beta$ is a nonzero limit ordinal, the
definition gives

$$
P_{\lambda }^{K}=\bigcap_{\gamma <\lambda }P_{\gamma }^{K}=\bigcap_{\delta
<\lambda }\Delta _{\delta }^{K}=:\Delta _{<\lambda }^{K}.
$$ (eq-afs-partial-primitive-limit)
:::

:::{prf:lemma}
:label: lem-afs-derived-skeleton-one-level

Let $\beta$ be a countable ordinal and $K=K^{1+\beta}$, with the notation of
{prf:ref}`def-afs-summation-spaces`–{prf:ref}`def-afs-activation`. Let $0<\eta <1+\beta$. Then

$$
\left\{ 0\right\} \cup K_{\eta }^{\prime }=K_{\eta +1}\text{.}
$$

For $J\in \mathcal{G}_{\eta +1}^{K}$, define $J^{\eta }:=J\cap K_{\eta }$.
Then $\{J^{\eta }:J\in \mathcal{G}_{\eta +1}^{K}\}$ can be seen as the set $\mathcal{G}_{1}^{K_{\eta }}$ of rank-one gaps of $K_{\eta }$. Define $\Delta
_{1}^{K_{\eta }}$ to be the $c_{0}$-sum of $\Delta _{\infty }^{J^{\eta }}$
for $J\in \mathcal{G}_{\eta +1}^{K}$. Then

$$
s_{1}^{\Delta _{\infty }^{K_{\eta }}}(\Delta _{0}^{K_{\eta }})=\Delta
_{1}^{K_{\eta }}\text{.}
$$ (eq-afs-derived-skeleton-one-level)
:::

:::{prf:proof}
This is a particular case of {prf:ref}`lem-afs-one-level-peeling`.
:::

The canonical tower is determined by two analytic calculations: ordinary
successor peeling and the extra recognition step at a nonzero limit. The
successor calculation is formal after collapsing the current skeleton: it is
the one-level lemma on the collapsed ordinal.

:::{prf:lemma}
:label: lem-afs-successor-peeling

Let $\beta$ be a countable ordinal and $K=K^{1+\beta}$, with the notation of
{prf:ref}`def-afs-summation-spaces`–{prf:ref}`def-afs-activation`. For every $\eta <1+\beta$,

$$
s_{1}^{\Delta _{\infty }^{K}}(\Delta _{\eta }^{K})=\Delta _{\eta +1}^{K}.
$$ (eq-afs-ordinary-gap-peeling)
:::

:::{prf:proof}
For $\eta=0$ this is {prf:ref}`lem-afs-one-level-peeling`.
Suppose $\eta>0$. The collapse map and its section give an
iso-airomorphism

$$
\Delta_\eta^K/\Delta_\infty^K
 \cong \Delta_0^{K_\eta}/\Delta_\infty^{K_\eta}.
$$

Under this identification the first phantom subspace corresponds, by
{prf:ref}`lem-afs-derived-skeleton-one-level`, to the preimage of
$\Delta_1^{K_\eta}$. We verify that this preimage is exactly
$\Delta_{\eta+1}^K$. Each $(\eta+1)$-gap is partitioned into its
$\eta$-gaps, whose skeleton is order-isomorphic to $[0,\omega]$.
The gluing argument proves that the primitive exists on the larger gap
if and only if its collapsed increments have a continuous primitive on
that skeleton. In the reverse direction, the oscillation of the glued
primitive is at most the skeleton oscillation plus four times the
largest $\eta$-gap norm in that larger gap. The latter quantities form a
$c_0$-family because $d\in\Delta_\eta^K$. Thus decay of the larger-gap
norms is equivalent to decay of the skeleton-gap norms. This establishes
the required preimage identity, and hence the stated Solecki equality.
The canonical Polish topology is the displayed Banach topology by
uniqueness of a Polish group topology continuously included in the
ambient group.
:::

:::{prf:lemma}
:label: lem-afs-limit-peeling

Let $\beta$ be a countable ordinal and $K=K^{1+\beta}$, with the notation of
{prf:ref}`def-afs-summation-spaces`–{prf:ref}`def-afs-activation`. Fix a limit ordinal $\lambda \leq 1+\beta$. Then

$$
s_{1}^{\Delta _{\infty }^{K}}(\Delta _{<\lambda }^{K}) =\Delta _{\lambda
}^{K}
$$

with the Banach topology defined above on $\Delta _{\lambda }^{K}$.
:::

:::{prf:proof}
We verify the hypotheses of {prf:ref}`lem-afs-quantitative-solecki-recognition`
for the inclusions $\Delta _{\infty }^{K}\subseteq \Delta _{\lambda
}^{K}\subseteq \Delta _{<\lambda }^{K}$. Throughout the proof, for a gap $J$
and $d\in \Delta _{\infty }^{J}$, we abbreviate

$$
\nu _{J}(d):=\Vert d|_{J^{-}}\Vert _{\Delta _{\infty }^{J}}=\frac{1}{2}\operatorname{osc}\left( P_{d}^{J}\right) \text{.}
$$

We apply the definitions above to the standard interval $K^{\lambda
}=[0,\omega ^{\lambda }]$, writing $\Delta _{\delta }^{\lambda }=\Delta
_{\delta }^{K^{\lambda }}$ and $P_{\gamma }^{\lambda }=P_{\gamma
}^{K^{\lambda }}$ for its level spaces and projective stages, as in
{prf:ref}`def-afs-summation-spaces`. On a $\lambda$-gap $J$ these
objects are transported along the increasing order isomorphism $K^{\lambda
}\rightarrow J$. In particular,

$$
P_{\lambda }^{\lambda }=\bigcap_{0<\delta <\lambda }\Delta _{\delta
}^{\lambda }=\Delta _{<\lambda }^{\lambda }
$$

with its projective topology.

*Step 1: the local complexity test.* We first record the
local descriptive-set-theoretic input. In $P_{\lambda }^{\lambda }$ every
outer block already has a normalised primitive $P_{d}^{B_{n}}$ and endpoint $t_{n}(d)$. Put

$$
\widehat{\nu }(d):=\frac{1}{2}\operatorname{diam}\bigcup_{n<\omega
}(S_{n}(d)+P_{d}^{B_{n}}(B_{n}))\in \lbrack 0,+\infty ].
$$

Each map $d\mapsto S_{n}(d)+P_{d}^{B_{n}}(\xi )$ is continuous for the
projective topology, because it uses finitely many endpoint functionals and
one primitive evaluation introduced below $\lambda$. Consequently every
sublevel set $\{d:\widehat{\nu }(d)\leq r\}$ is closed. If $d\in \Delta
_{\infty }^{\lambda }$, then $\widehat{\nu }(d)=\Vert d\Vert _{\Delta
_{\infty }^{\lambda }}$.

By the block criterion of {prf:ref}`lem-afs-primitive-gluing-criterion`,

$$
d\in \Delta _{\infty }^{\lambda }\quad \Longleftrightarrow \quad
(S_{n}(d))_{n}\text{ is Cauchy and }\Vert P_{d}^{B_{n}}\Vert _{\infty
}\longrightarrow 0\qquad (d\in P_{\lambda }^{K^{\lambda }}).
$$ (eq-afs-local-limit-Cauchy-test)

Both conditions on the right are easily seen to be $\boldsymbol{\Pi }_{3}^{0}$, and hence $\Delta _{\infty }^{\lambda }$ is $\boldsymbol{\Pi }_{3}^{0}$ in $P_{\lambda }^{\lambda }=\Delta _{<\lambda }^{\lambda }$.

*Step 2: globalization over the $\lambda$-gaps.*
Every $J\in \mathcal{G}_{\lambda }^{K}$ is order-isomorphic to $K^{\lambda }$, and restriction is continuous:

$$
R_{J}:\Delta _{<\lambda }^{K}\longrightarrow P_{\lambda }^{K^{\lambda }}.
$$

Extend the local norm to $\Delta _{<\lambda }^{K}$ by $\widehat{\nu }_{J}(d):=\widehat{\nu }(R_{J}d)$. In view of the preceding paragraph,
membership in $\Delta _{\lambda }^{K}$ is equivalent to:

1. $R_{J}d\in \Delta _{\infty }^{J}$ for every $J$, and
2. $\left( \widehat{\nu }_{J}(d)\right) _{J\in \mathcal{G}_{\lambda
   }^{K}}\in c_{0}(\mathcal{G}_{\lambda }^{K})$,

which is easily seen to be a $\boldsymbol{\Pi }_{3}^{0}$ condition on $\Delta _{<\lambda }^{K}$ by lower semi-continuity of $\widehat{\nu }_{J}$
for $J\in \mathcal{G}_{\lambda }^{K}$. Hence

$$
\Delta _{\lambda }^{K}\in \boldsymbol{\Pi }_{3}^{0}(\Delta _{<\lambda }^{K}).
$$ (eq-afs-global-limit-Pi-three)

The subspace $\Delta _{\infty }^{K}$ is dense in $\Delta _{\lambda }^{K}$
for the intrinsic norm. Indeed, if $d\in \Delta _{\lambda }^{K}$ and $\mathcal{F}\subseteq \mathcal{G}_{\lambda }^{K}$ is finite, let $d_{\mathcal{F}}$ agree with $d$ on the gaps in $\mathcal{F}$ and vanish on all other $\lambda$-gaps. Its collapsed increment function on $K_{\lambda }$ has
finite support, so {eq}`eq-afs-level-delta-pullback` gives $d_{\mathcal{F}}\in
\Delta _{\infty }^{K}$, and

$$
\Vert d-d_{\mathcal{F}}\Vert _{\Delta _{\lambda }^{K}}=\sup_{J\notin
\mathcal{F}}\nu _{J}(d)\longrightarrow 0.
$$

*Step 3: the uniform ball-closure estimate.* We
claim that

$$
\frac{1}{2}\mathrm{Ball}(\Delta _{\lambda }^{K})\subseteq \overline{\mathrm{Ball}(\Delta _{\infty }^{K})}^{\,\Delta _{<\lambda }^{K}}.
$$ (eq-afs-global-limit-ball-closure)

It suffices to prove that for every successor ordinal $\gamma <\lambda$,

$$
\frac{1}{2}\mathrm{Ball}(\Delta _{\lambda }^{K})\subseteq \overline{\mathrm{Ball}(\Delta _{\infty }^{K})}^{\,\Delta _{\gamma }^{K}}\text{.}
$$

Fix such a $\gamma$, an element
$d\in\frac12\mathrm{Ball}(\Delta_\lambda^K)$, and $\epsilon>0$.
Choose a finite family $\mathcal F$ of $\lambda$-gaps such that

$$
\|d-d_{\mathcal F}\|_{\Delta_\lambda^K}<\epsilon/2.
$$

By {eq}`eq-afs-nested-gap-norms`, this truncation has error less than
$\epsilon/2$ also in $\Delta_\gamma^K$. On every retained gap $J$ apply
{prf:ref}`lem-afs-lower-norm-zero-correction`, with exponent $\theta=\lambda$,
to obtain $e_J$ within $\epsilon/2$ of $d|_{J^-}$ in
$\Delta_\gamma^J$. Its primitive vanishes at both endpoints and has its
values in $[-1,1]$, since the original normalised primitive has
oscillation at most $1$. Paste these finitely many corrected primitives
and put zero on all other $\lambda$-gaps. The resulting global continuous
primitive has oscillation at most $2$, so its increment function $e$
belongs to $\mathrm{Ball}(\Delta_\infty^K)$.
The $\gamma$-gaps refine the $\lambda$-gaps, so the correction error in
$\Delta_\gamma^K$ is the maximum of the retained local errors, and

$$
\|e-d\|_{\Delta_\gamma^K}<\epsilon.
$$

Finally, each neighbourhood for the projective topology involves finitely
many lower norms. A successor $\gamma<\lambda$ dominates all their
indices, and {eq}`eq-afs-nested-gap-norms` also controls the ambient norm.
The preceding estimate therefore proves
{eq}`eq-afs-global-limit-ball-closure` in the full projective topology.

All hypotheses of {prf:ref}`lem-afs-quantitative-solecki-recognition` now hold
for $\Delta _{\infty }^{K}\subseteq \Delta _{\lambda }^{K}\subseteq \Delta
_{<\lambda }^{K}$, by {eq}`eq-afs-global-limit-Pi-three` and {eq}`eq-afs-global-limit-ball-closure`. Therefore

$$
s_{1}^{\Delta _{\infty }^{K}}\left( \Delta _{<\lambda }^{K}\right)
=s_{1}^{\Delta _{\infty }^{K}}(P_{\lambda }^{K})=\Delta _{\lambda }^{K}\text{.}
$$ (eq-afs-global-limit-gap-peeling)
:::

:::{prf:lemma}
:label: lem-afs-terminal-complexity

Let $\beta$ be a countable ordinal and $K=K^{1+\beta}$, with the notation of
{prf:ref}`def-afs-summation-spaces`–{prf:ref}`def-afs-activation`. The subspace $\Delta _{\infty }^{K}$ is $\boldsymbol{\Pi }_{3}^{0}$ and not $\boldsymbol{\Sigma }_{3}^{0}$ in $P_{\beta }^{K}$.
:::

:::{prf:proof}
We adopt the notation from {prf:ref}`lem-afs-primitive-gluing-criterion`. By
that lemma, $\Delta _{\infty }^{K}$ is $\boldsymbol{\Pi }_{3}^{0}$ in $P_{\beta }^{K}$. We now prove that it is not $\boldsymbol{\Sigma }_{3}^{0}$.
For each outer block $B_{n}$, its first coordinate point is $\kappa _{n}$.
Notice that

$$
\mathcal{S}^{[0,\omega ]}=\Delta _{0}^{[0,\omega ]}/\Delta _{\infty
}^{[0,\omega ]}
$$

where $\Delta _{0}^{[0,\omega ]}=c_{0}\left( \omega \right)$ and $\Delta
_{\infty }^{[0,\omega ]}$ is the space of sequences whose associated series
converges. Define a linear map

$$
J^{K}:\Delta _{0}^{[0,\omega ]}\longrightarrow P_{\beta }^{K},\qquad
J^{K}(a)(\kappa _{n})=a_{n},
$$

with all other coordinates equal to zero. In the $n$-th block, the
normalised primitive of $J^{K}(a)$ is zero at the initial point and equal to
$a_{n}$ at every later point. Consequently

$$
t_{n}(J^{K}(a))=a_{n},\qquad \Vert P_{J^{K}(a)}^{B_{n}}\Vert _{\infty
}=|a_{n}|.
$$ (eq-afs-terminal-section-coordinates)

For every level $\delta$ activated in $P_\beta^K$, all sufficiently
late outer blocks have rank at least $\delta$. Their first coordinates
then lie in distinct $\delta$-gaps, each with norm $|a_n|/2$.
The finitely many earlier outer blocks contribute only finitely many
jumps, bounded by a constant (depending on $\delta$) times
$\|a\|_\infty$. It follows that $J^K(a)\in P_\beta^K$ and that $J^K$ is
continuous for every defining seminorm. For $\beta=0$ this is simply the
identity on $c_0(\omega)$. From {prf:ref}`lem-afs-primitive-gluing-criterion` and {eq}`eq-afs-terminal-section-coordinates`
we obtain the exact reduction

$$
J^{K}(a)\in \Delta _{\infty }^{K}\quad \Longleftrightarrow \quad
\sum_{n=0}^{\infty }a_{n}\text{ converges}.
$$ (eq-afs-Cauchy-reduction-terminal)

We give the standard completeness argument for the space on the left. Let

$$
\mathcal{B}_{3}:=\{x\in 2^{\omega \times \omega }:(\forall i)(\exists
j)(\forall k\geq j)\ x(i,k)=1\}.
$$

This is a $\boldsymbol{\Pi }_{3}^{0}$-complete set, a fact used here without proof. For
$k\in \omega$ and $i\leq k$, associate to $x(i,k)$ a finite block $b_{i,k}(x)$ as follows. If
$x(i,k)=1$, the block consists of $2^{k-i+1}$ zeros. If $x(i,k)=0$, it consists of $2^{k-i}$
copies of $2^{-k}$ followed by $2^{k-i}$ copies of $-2^{-k}$. Let $T(x)$ be the sequence
obtained by concatenating the blocks $b_{i,k}(x)$ first by $k$ and then by $i$. Every term
occurring at stage $k$ has absolute value at most $2^{-k}$, so $T(x)\in c_{0}(\omega )$, and the
map

$$
T:2^{\omega \times \omega }\longrightarrow c_{0}(\omega )
$$

is continuous. Each nonzero block has total sum zero but contains a partial
sum excursion of height $2^{-i}$. Therefore the series associated to $T(x)$
is Cauchy if and only if every row of $x$ contains only finitely many zeros,
that is,

$$
x\in \mathcal{B}_{3}\quad \Longleftrightarrow \quad T(x)\in \Delta _{\infty
}^{[0,\omega ]}.
$$

Thus $\Delta _{\infty }^{[0,\omega ]}$ is $\boldsymbol{\Pi }_{3}^{0}$-complete in $\Delta _{0}^{[0,\omega ]}$ and in particular is not $\boldsymbol{\Sigma }_{3}^{0}$. The continuous reduction {eq}`eq-afs-Cauchy-reduction-terminal` now shows that $\Delta _{\infty }^{K}$
is not $\boldsymbol{\Sigma }_{3}^{0}$ in $P_{\beta }^{K}$.
:::

We can now assemble the calculation. The peeling lemmas identify every
Solecki stage, and the terminal lemma supplies the local complexity needed
by the general rank–complexity theorem. Thus the remaining proof is
principally ordinal bookkeeping: finite ranks require one step per skeleton
level, whereas an infinite rank carries the single delay introduced at its
first limit stage.

:::{prf:theorem} Transfinite summation
:label: thm-afs-transfinite-summation

Let $\beta$ be a countable ordinal, with the notation of
{prf:ref}`def-afs-summation-spaces`. Then:

1. the linear subspace $\Delta _{\infty }^{1+\beta }$ is dense in $\Delta
   _{0}^{1+\beta }=c_{0}^{1+\beta }$;
2. $\Delta _{\infty }^{1+\beta }$ is $\boldsymbol{\Pi }_{1+\beta +2}^{0}$
   and not $\boldsymbol{\Sigma }_{1+\beta +2}^{0}$ in $c_{0}^{1+\beta }$;
3. $\mathcal{S}^{1+\beta }=c_{0}^{1+\beta }/\Delta _{\infty }^{1+\beta }$
   is a phantom Banach space of phantom length $\beta +1$.
:::

:::{prf:proof}
Apply {prf:ref}`lem-afs-delayed-tower-bookkeeping` with
$H_\delta=\Delta_\delta^K$, using
{prf:ref}`lem-afs-successor-peeling` and {prf:ref}`lem-afs-limit-peeling`.
It identifies the Solecki stages with $P_\gamma^K$ and, in particular,

$$
s_\beta^{\Delta_\infty^K}(\Delta_0^K)=P_\beta^K,
\qquad
s_{\beta+1}^{\Delta_\infty^K}(\Delta_0^K)=\Delta_\infty^K.
$$

{prf:ref}`lem-afs-terminal-complexity` shows that the denominator is
$\boldsymbol\Pi_3^0$ and not $\boldsymbol\Sigma_3^0$ in $P_\beta^K$.
In particular $P_\beta^K\ne\Delta_\infty^K$, so termination cannot have
occurred earlier and the Solecki rank is exactly $\beta+1$.
The same local test excludes $D(\boldsymbol\Pi_2^0)$, which is contained
in $\boldsymbol\Sigma_3^0$. The rank–complexity theorem
(case (2a) of {prf:ref}`thm-dal-lupini-complexity`)
therefore gives the exact ambient class
$\boldsymbol\Pi_{1+\beta+2}^0$ and not
$\boldsymbol\Sigma_{1+\beta+2}^0$. By the definition of phantom length ({prf:ref}`def-la-phantom-length`), the
phantom length is $\beta+1$.
Density follows from the finite-support observation after
{prf:ref}`lem-afs-primitive-gluing-criterion`.
:::

(sec-afs-the-ordinal-incidence-boundary)=
### The ordinal incidence boundary

The summation quotient is still an abstract linear object. We next realise
it as the boundary obstruction in the $2$-subhomogeneous construction. The
diagonal point $a_{\xi }=(\xi ,\xi )$ records the value at $\xi$, while the
nearby off-diagonal point $b_{\xi }=(\xi +1,\xi )$ records the corresponding
successor increment. Accordingly, the map $\delta ^{1+\beta }$ below
extracts exactly the same point-indexed difference data as $D^{1+\beta }$.
The key identity will be that a boundary function splits through the two
coordinate projections if and only if this difference data has a continuous
primitive. Consequently the boundary-range quotient is isomorphic to the
summation quotient already computed.

:::{prf:definition} The ordinal incidence boundary
:label: def-afs-ordinal-incidence

Let $\beta$ be a countable ordinal. Inside $K^{1+\beta }\times
K^{1+\beta }$, define

$$
\begin{aligned}
a_{\xi }& :=(\xi ,\xi ) & & (\xi \in K^{1+\beta }), \\
b_{\xi }& :=(\xi +1,\xi ) & & (\xi <\omega ^{1+\beta }),
\end{aligned}
$$

and define

$$
S^{1+\beta }=\{a_{\xi }:\xi \in K^{1+\beta }\}\cup \{b_{\xi }:\xi <\omega
^{1+\beta }\}\subseteq K^{1+\beta }\times K^{1+\beta }\text{.}
$$ (eq-afs-S-beta-definition)

The closure points of the second family lie on the diagonal, so $S^{1+\beta
}$ is a *closed* subspace of $K^{1+\beta }\times K^{1+\beta }$. Let $p_{0},p_{1}:S^{1+\beta }\rightarrow K^{1+\beta }$ be the coordinate
projections and put

$$
\mathcal{H}^{1+\beta }=\left\{ f_{0}\circ p_{0}+f_{1}\circ
p_{1}:f_{0},f_{1}\in C^{1+\beta }\right\} \subseteq C(S^{1+\beta },\mathbb{R}).
$$ (eq-afs-H-beta-definition)

Define also

$$
\mathcal{H}_{\mathbb{T}}^{1+\beta }=\{(u_{0}\circ p_{0})\overline{(u_{1}\circ p_{1})}:u_{0},u_{1}\in C(K^{1+\beta },\mathbb{T})\}\subseteq
C(S^{1+\beta },\mathbb{T}).
$$

Here $c_{0}^{1+\beta }=c_{0}(\omega ^{1+\beta },\mathbb{R})$. Set $C_{S}^{1+\beta }:=C\left( S^{1+\beta },\mathbb{R}\right)$. Define the
linear map

$$
\delta ^{1+\beta }:C_{S}^{1+\beta }\rightarrow c_{0}^{1+\beta }\text{,}\qquad h\mapsto \delta ^{1+\beta }h
$$

defined by

$$
(\delta ^{1+\beta }h)(\xi )=h(b_{\xi })-h(a_{\xi })\text{.}
$$ (eq-afs-Delta-beta-definition)

Define also the linear map

$$
\theta ^{1+\beta }:c_{0}^{1+\beta }\longrightarrow C_{S}^{1+\beta }\text{,}\qquad d\mapsto \theta ^{1+\beta }d
$$

by setting, for $d\in c_{0}^{1+\beta }$, $\xi \in K^{1+\beta }$, and $\eta
<\omega ^{1+\beta }$:

$$
(\theta ^{1+\beta }d)(a_{\xi })=0\text{,}\quad (\theta ^{1+\beta }d)(b_{\eta
})=d(\eta )\text{.}
$$
:::

To see that $\theta ^{1+\beta }d$ is a continuous function, consider a
convergent net of off-diagonal points. Its indices eventually leave every
finite subset of $\omega ^{1+\beta }$, and hence the corresponding values of
$d$ tend to zero. The limiting point is diagonal, where $\theta ^{1+\beta }d$
is zero. Moreover,

$$
\Vert \theta ^{1+\beta }d\Vert _{\infty }=\Vert d\Vert _{\infty },\qquad
\delta ^{1+\beta }\theta ^{1+\beta }=\mathrm{id}.
$$

This shows that $\delta ^{1+\beta }:C_{S}^{1+\beta }\rightarrow
c_{0}^{1+\beta }$ is a split epimorphism.

:::{prf:proposition}
:label: prop-afs-ordinal-incidence-range

Let $\beta$ be a countable ordinal, with the notation of
{prf:ref}`def-afs-ordinal-incidence`. Then:

1. $\mathcal{H}^{1+\beta }=(\delta ^{1+\beta })^{-1}\left( \Delta
   _{\infty }^{1+\beta }\right)$;
2. every finitely supported continuous real-valued function on $S^{1+\beta }$ belongs to $\mathcal{H}^{1+\beta }$;
3. $\mathcal{H}^{1+\beta }$ is dense in $C_{S}^{1+\beta }$;
4. $\mathcal{H}^{1+\beta }$ is $\boldsymbol{\Pi }_{1+\beta +2}^{0}$ and
   not $\boldsymbol{\Sigma }_{1+\beta +2}^{0}$ in $C(S^{1+\beta },\mathbb{R})$;
5. the quotient $C_{S}^{1+\beta }/\mathcal{H}^{1+\beta }$ is a phantom
   Banach space of phantom length (and Borel length) $\beta +1$.
:::

:::{prf:proof}
(1) We need to prove

$$
h\in \mathcal{H}^{1+\beta }\quad \Longleftrightarrow \quad \delta ^{1+\beta
}h\in \Delta _{\infty }^{1+\beta }.
$$ (eq-afs-H-beta-primitive-equivalence)

If $h=F\circ p_{0}+G\circ p_{1}$, cancellation of the two values of $G$ at
the right vertex $\xi$ gives

$$
\begin{aligned}
\delta ^{1+\beta }h(\xi )& =F(\xi +1)+G(\xi )-F(\xi )-G(\xi ) \\
& =D^{1+\beta }F(\xi ),
\end{aligned}
$$

which proves the forward implication. Conversely, suppose $\delta ^{1+\beta
}h=D^{1+\beta }F$, and define

$$
G(\xi )=h(a_{\xi })-F(\xi ).
$$

The diagonal map $\xi \mapsto a_{\xi }$ is continuous, so $G$ belongs to $C^{1+\beta }$. At a diagonal point $a_{\xi }$ one has $h(a_{\xi })=F(\xi
)+G(\xi )$ by definition. At an off-diagonal point,

$$
\begin{aligned}
F(p_{0}(b_{\xi }))+G(p_{1}(b_{\xi }))& =F(\xi +1)+h(a_{\xi })-F(\xi ) \\
& =h(a_{\xi })+\delta ^{1+\beta }h(\xi )=h(b_{\xi }).
\end{aligned}
$$

Thus $h=F\circ p_{0}+G\circ p_{1}$ on all of $S^{1+\beta }$, proving the
reverse implication.

(2) If $h$ is a finitely supported continuous function, then $\delta
^{1+\beta }h$ is finitely supported and hence belongs to $\Delta _{\infty
}^{1+\beta }$. The conclusion follows from (1).

(3) Let $h\in C_{S}^{1+\beta }$ and $\varepsilon >0$, and put $d=\delta
^{1+\beta }h$. By {prf:ref}`thm-afs-transfinite-summation`, choose $e\in
\Delta _{\infty }^{1+\beta }$ such that $\lVert e-d\rVert _{\infty
}<\varepsilon$. Then

$$
h_{\varepsilon }:=h-\theta ^{1+\beta }(d)+\theta ^{1+\beta }(e)
$$

belongs to $\mathcal{H}^{1+\beta }$ by (1), and $\lVert h_{\varepsilon
}-h\rVert _{\infty }<\varepsilon$.

(4) The map

$$
h\longmapsto \left( h-\theta ^{1+\beta }\delta ^{1+\beta }h,\delta ^{1+\beta
}h\right)
$$

is a Banach-space isomorphism from $C_{S}^{1+\beta }$ onto $\ker (\delta
^{1+\beta })\oplus c_{0}^{1+\beta }$, with inverse $(k,d)\mapsto k+\theta
^{1+\beta }d$. By (1), it maps $\mathcal{H}^{1+\beta }$ onto $\ker (\delta
^{1+\beta })\oplus \Delta _{\infty }^{1+\beta }$. Hence (4) follows from
{prf:ref}`thm-afs-transfinite-summation`.

(5) The same isomorphism induces an iso-airomorphism of spaces with a Banach
cover

$$
C_{S}^{1+\beta }/\mathcal{H}^{1+\beta }\cong c_{0}^{1+\beta }/\Delta
_{\infty }^{1+\beta }.
$$

The conclusion follows from {prf:ref}`thm-afs-transfinite-summation`.
:::

:::{prf:lemma}
:label: lem-afs-ordinal-incidence-circle

Let $\beta$ be a countable ordinal, with the notation of
{prf:ref}`def-afs-ordinal-incidence`. Then $\mathcal{H}_{\mathbb{T}}^{1+\beta }$ is $\boldsymbol{\Pi }_{1+\beta +2}^{0}$ and not $\boldsymbol{\Sigma }_{1+\beta +2}^{0}$ in $C(S^{1+\beta },\mathbb{T})$.
:::

:::{prf:proof}
The ordinal compactum $K^{1+\beta }$ is zero-dimensional. Hence its square,
and therefore the closed subspace $S^{1+\beta }$, is zero-dimensional as
well. In particular, its first Čech cohomology vanishes:

$$
\mathrm{H}^{1}(S^{1+\beta },\mathbb{Z})=0.
$$

Consequently, every continuous circle-valued function on $S^{1+\beta }$ has
a continuous logarithm, and we have a short exact sequence

$$
0\rightarrow C(S^{1+\beta },\mathbb{Z})\rightarrow C(S^{1+\beta },\mathbb{R})\overset{\exp }{\rightarrow }C(S^{1+\beta },\mathbb{T})\rightarrow 0
$$

induced by the exponential map. It suffices to prove that

$$
\exp ^{-1}(\mathcal{H}_{\mathbb{T}}^{1+\beta })=\mathcal{H}^{1+\beta }\text{.}
$$

The same applies to the ordinal interval $K^{1+\beta }$ itself, so every
continuous circle-valued function on it has a continuous logarithm. Therefore

$$
\exp (\mathcal{H}^{1+\beta })=\mathcal{H}_{\mathbb{T}}^{1+\beta }\text{.}
$$

Thus, it suffices to prove that

$$
C(S^{1+\beta },\mathbb{Z})\subseteq \mathcal{H}^{1+\beta }\text{.}
$$

If $q\in C(S^{1+\beta },\mathbb{Z})$, then

$$
\delta ^{1+\beta }q\in c_{0}(\omega ^{1+\beta },\mathbb{Z}).
$$

Such an integer-valued $c_{0}$-function has finite support. Finitely
supported increments belong to $c_{00}(\omega ^{1+\beta },\mathbb{R})\subseteq \Delta _{\infty }^{1+\beta }$, so {eq}`eq-afs-H-beta-primitive-equivalence` gives

$$
C(S^{1+\beta },\mathbb{Z})\subseteq \mathcal{H}^{1+\beta }.
$$

The exponential map is an open quotient homomorphism, and its kernel is the
subgroup just shown to lie in $\mathcal{H}^{1+\beta }$. Moreover, it has
local continuous logarithm sections: every $u\in C(S^{1+\beta },\mathbb{T})$
has an open neighbourhood $U$ and a continuous map

$$
\sigma _{U}:U\longrightarrow C(S^{1+\beta },\mathbb{R})
$$

such that $\exp \circ \sigma _{U}=\mathrm{id}_{U}$. Since the function
spaces are separable, choose a countable open cover $(U_{n})_{n}$ with such
sections $\sigma _{n}$. The preimage identity above gives

$$
\mathcal{H}_{\mathbb{T}}^{1+\beta }\cap U_{n}=\{u\in U_{n}:\sigma _{n}(u)\in
\mathcal{H}^{1+\beta }\}.
$$

{prf:ref}`prop-afs-ordinal-incidence-range` therefore shows locally, and hence
globally, that $\mathcal{H}_{\mathbb{T}}^{1+\beta }$ is $\boldsymbol{\Pi }_{1+\beta +2}^{0}$. Here we use that multiplicative Borel classes of level
at least two are local with respect to countable open covers. Finally, if $\mathcal{H}_{\mathbb{T}}^{1+\beta }$ were $\boldsymbol{\Sigma }_{1+\beta
+2}^{0}$, its continuous preimage under $\exp$ would give the same bound
for $\mathcal{H}^{1+\beta }$, contradicting {prf:ref}`prop-afs-ordinal-incidence-range`. This proves the asserted exact Borel class.
:::

(sec-afs-the-algebras)=
### The algebras

The analytic and topological parts of the construction are now complete. We
take two copies of the ordinal compactum as the spectrum of the
one-dimensional quotient and use the two coordinate projections of the
incidence space as the attaching maps. The diagonal boundary-extension
algebra then has the incidence range $\mathcal{H}^{1+\beta }$ as its
derivation and automorphism obstruction. Tail density of the chosen sequence
ensures that the primitive spectrum is exactly the intended boundary space,
while the general results of [](#sec-afs-diagonal-boundary) provide the
structural properties of the algebra.

:::{prf:definition} The ordinal incidence algebras
:label: def-afs-ordinal-fell-algebras

Let $\beta$ be a countable ordinal and retain the notation $K^{1+\beta
}=[0,\omega ^{1+\beta }]$. Let $(K^{1+\beta })^{(0)}$ and $(K^{1+\beta
})^{(1)}$ be two disjoint copies of $K^{1+\beta }$. For $x\in K^{1+\beta }$,
let $x^{(0)}$ and $x^{(1)}$ denote its corresponding points in these two
copies. Set

$$
Y^{1+\beta }:=(K^{1+\beta })^{(0)}\sqcup (K^{1+\beta })^{(1)}.
$$

Define $r_{0},r_{1}:S^{1+\beta }\rightarrow Y^{1+\beta }$ by

$$
r_{0}(s)=p_{0}(s)^{(0)}\in (K^{1+\beta })^{(0)},\qquad
r_{1}(s)=p_{1}(s)^{(1)}\in (K^{1+\beta })^{(1)}.
$$

Choose a sequence $(s_{m})$ in $S^{1+\beta }$ every tail of which is dense
in $S^{1+\beta }$, and set

$$
A_{1+\beta }=A(Y^{1+\beta },S^{1+\beta },r_{0},r_{1}).
$$ (eq-afs-A-alpha-definition)

Equivalently,

$$
A_{1+\beta }=\pi ^{1+\beta }(C(K^{1+\beta })\oplus C(K^{1+\beta }))+c_{0}(\mathbb{N},M_{2})\subseteq \ell ^{\infty }\left( \mathbb{N},M_{2}\right)
$$

where

$$
\pi ^{1+\beta }(F,G)_{m}=\begin{pmatrix}
F(p_{0}(s_{m})) & 0 \\
0 & G(p_{1}(s_{m}))\end{pmatrix}.
$$
:::

:::{prf:proposition} The ordinal incidence algebras
:label: prop-afs-ordinal-fell-algebras

Let $\beta$ be a countable ordinal.
Consider the separable unital C*-algebra $A_{1+\beta }$ of
{prf:ref}`def-afs-ordinal-fell-algebras`. Then:

1. $A_{1+\beta }$ satisfies Fell's condition;
2. $A_{1+\beta }$ is $2$-subhomogeneous;
3. $A_{1+\beta }$ is scattered.
:::

:::{prf:proof}
By definition, we have a *split* extension

$$
0\longrightarrow c_{0}\left( \mathbb{N},M_{2}\right) \rightarrow A_{1+\beta
}\rightarrow C(Y^{1+\beta })\rightarrow 0
$$

with splitting map $\pi ^{1+\beta }$, where

$$
C(Y^{1+\beta })\cong C((K^{1+\beta })^{(0)})\oplus C((K^{1+\beta })^{(1)}).
$$

Since $c_{0}\left( \mathbb{N},M_{2}\right)$ is $2$-homogeneous and $C(Y^{1+\beta })$ is $1$-homogeneous, it follows that $A_{1+\beta }$ is $2$-subhomogeneous.

Moreover, $Y^{1+\beta }$ is countable and compact. Since $c_{0}(\mathbb{N},M_{2})$ is scattered, the general observation following {eq}`eq-afs-general-algebra` shows that $A_{1+\beta }$ is scattered.

The ideal $c_{0}\left( \mathbb{N},M_{2}\right)$ corresponds to an open
discrete subspace of $\mathrm{Prim}\left( A_{1+\beta }\right)$. Thus, it
suffices to prove that Fell's condition holds at every point in the complement. Let
$\chi _{0}\in C\left( Y^{1+\beta }\right)$ be the characteristic
function of $(K^{1+\beta })^{(0)}$, and $e_{0}:=\pi ^{1+\beta }\left( \chi
_{0}\right) \in A_{1+\beta }$. Then $e_{0}\in A_{1+\beta }$ is a projection
whose image has rank one in every coordinate representation and value
one at every character in $(K^{1+\beta})^{(0)}$. The other copy
$(K^{1+\beta})^{(1)}$ is closed in the primitive spectrum, and its
complement is therefore an open neighbourhood on which $e_0$ has rank
one everywhere. The analogous projection $e_1$ treats the other copy.
This proves Fell's condition at all remaining points.
:::

(sec-afs-automorphism-length)=
### Automorphism length

For the ordinal-incidence algebras, the real boundary quotient
identifies the first outer-derivation phantom space with the summation
quotient. Its nontriviality justifies the initial shift in the derivation
length. The unital comparison theorem then determines the automorphism
length. The circle-valued boundary calculation gives the corresponding
complexity description independently.

:::{prf:theorem} Lengths of the ordinal incidence algebras
:label: thm-afs-ordinal-fell-lengths

For every countable ordinal $\beta$, the algebra $A_{1+\beta }$ of {prf:ref}`def-afs-ordinal-fell-algebras` satisfies

$$
\ell _{\operatorname{aut}}(A_{1+\beta })=\ell _{\operatorname{Aut}}(A_{1+\beta })=1+\beta +1.
$$
:::

:::{prf:proof}
{prf:ref}`prop-afs-ordinal-incidence-range` identifies the dense boundary
quotient with the summation quotient by an iso-airomorphism. Together
with {prf:ref}`prop-afs-boundary-derivations`, this gives

$$
\mathrm{Ph}^1\mathrm{out}(A_{1+\beta})
 \cong C(S^{1+\beta},\mathbb R)/\mathcal H^{1+\beta}
 \cong\mathcal S^{1+\beta}.
$$

{prf:ref}`thm-afs-transfinite-summation` gives this quotient phantom
length $\beta+1$. In particular it is nonzero, so
$\mathrm{out}(A_{1+\beta})\ne0$. The defining shift formula for
derivation length therefore applies and yields

$$
\ell_{\mathrm{aut}}(A_{1+\beta})=1+(\beta+1)=1+\beta+1.
$$

This length is positive; hence
{prf:ref}`thm-la-der-equality` gives the same value for
$\ell_{\mathrm{Aut}}(A_{1+\beta})$.
Alternatively, {prf:ref}`lem-afs-ordinal-incidence-circle` and
{prf:ref}`prop-afs-boundary-automorphisms` give the circle-valued
description of the first outer-automorphism phantom quotient. Its exact
integer complexity agrees with the preceding calculation; the shift
is legitimate by the already established nonvanishing of
$\mathrm{out}(A_{1+\beta})$.
:::

(sec-afs-direct-cartan)=
### Cartan lengths of the ordinal incidence algebras

The cohomological and relative automorphism lengths of the canonical Cartan pairs of
{prf:ref}`prop-afs-boundary-cartan-model` are computed directly from their
two-point-orbit groupoids, with the continuous cocycle cohomology and the lengths
of {prf:ref}`def-la-cohomological-length`,
{prf:ref}`def-la-bounded-cohomological-length`, and {prf:ref}`def-la-dlc-relative-lengths`.

:::{prf:lemma} Cocycles as sequences
:label: lem-afs-boundary-cocycle-sequences

Let $(Y,S,r_0,r_1,(s_m))$ be boundary data, and let $R$ be the Weyl groupoid of the
canonical Cartan pair $(A(Y,S,r_0,r_1),D(Y,S,r_0,r_1))$, realised in
{prf:ref}`prop-afs-boundary-cartan-model` as an equivalence relation on
$X=(\mathbb N\times\{0,1\})\sqcup Y$. Orient the nonunit arrow in the $m$th orbit
from $(m,1)$ to $(m,0)$, and identify a cocycle with its values on these arrows. Then

$$
Z^1(R;F)=F^{\mathbb N},\qquad
Z^1_{\mathrm b}(R;\mathbb R)=\ell^\infty(\mathbb N,\mathbb R)
$$ (eq-afs-cartan-cocycle-sequences)

for $F\in\{\mathbb R,\mathbb T\}$, with the product topology on the first space.
Let $E_F:C(S,F)\to F^{\mathbb N}$ be evaluation along $(s_m)$, and put
$c_0(\mathbb N,\mathbb T)=\{z:z_m\to1\}$. Then

$$
\begin{split}
B_{\mathbb R}:=B^1(R;\mathbb R)
 &=E_{\mathbb R}(\mathcal H_{\mathbb R})+c_0(\mathbb N,\mathbb R),\\
B_{\mathbb T}:=B^1(R;\mathbb T)
 &=E_{\mathbb T}(\mathcal H_{\mathbb T})c_0(\mathbb N,\mathbb T).
\end{split}
$$ (eq-afs-cartan-sequence-coboundaries)
:::

:::{prf:proof}
Let $0_F$ be the identity of $F$, so that $0_{\mathbb R}=0$ and $0_{\mathbb T}=1$. By the construction
of $R$ in the proof of {prf:ref}`prop-afs-boundary-cartan-model`, the space $X$ of units is clopen in $R$ and its complement is
discrete. This complement consists of the arrows $\gamma_m$ from $(m,1)$ to $(m,0)$ and their inverses.

*Cocycles.* The products of composable nonunit arrows are the units
$\gamma_m\gamma_m^{-1}=(m,0)$ and $\gamma_m^{-1}\gamma_m=(m,1)$. So a function $c\colon R\to F$ is a
homomorphism if and only if it is $0_F$ on $X$ and $c(\gamma_m^{-1})$ is the inverse of $c(\gamma_m)$ in $F$ for
every $m$, and the values $c(\gamma_m)$ can be prescribed arbitrarily. Every such $c$ is continuous,
since it is constant on the clopen set $X$ and the complement of $X$ is open and discrete. Hence
$c\mapsto(c(\gamma_m))_m$ is an isomorphism of $Z^1(R;F)$ onto $F^{\mathbb N}$, and for $F=\mathbb R$ the
bounded cocycles correspond to the bounded sequences. A compact subset of $R$ contains only
finitely many nonunit arrows, because they form a closed discrete set, and all cocycles agree on $X$;
moreover every $\{\gamma_m\}$ is compact. So uniform convergence on compact sets is convergence at
every $\gamma_m$, and the compact-open topology becomes the product topology.

*Continuous functions on $X$.* For $h\in C(Y,F)$ let $\widetilde h$ be the function on $X$ that is $h$ on
$Y$ and $h(r_i(s_m))$ at $(m,i)$. It is continuous: if $h$ maps a neighbourhood $U$ of $y\in Y$ into an open
set $V$, then $\widetilde h$ maps the neighbourhood $U\cup\{(m,i):r_i(s_m)\in U\}$ of $y$ in $X$ into $V$. Let
$f\in C(X,F)$, let $h$ be its restriction to $Y$, and let $e=f-\widetilde h$ if $F=\mathbb R$ and
$e=f\,\widetilde h^{-1}$ if $F=\mathbb T$. Then $e$ is continuous and equal to $0_F$ on $Y$. For every open
neighbourhood $V$ of $0_F$ the set $\{x\in X:e(x)\notin V\}$ is compact and consists of isolated points of
$X$, so it is finite. Hence $e(m,i)\to0_F$ as $m\to\infty$, for $i=0,1$.

*Coboundaries.* The value at $\gamma_m$ of the coboundary of $f$ is

$$
\begin{aligned}
f(m,0)-f(m,1)&=h(r_0(s_m))-h(r_1(s_m))+\bigl(e(m,0)-e(m,1)\bigr)&&\text{if }F=\mathbb R,\\
f(m,0)f(m,1)^{-1}&=h(r_0(s_m))\,h(r_1(s_m))^{-1}\cdot e(m,0)e(m,1)^{-1}&&\text{if }F=\mathbb T.
\end{aligned}
$$

The first part is the value at $s_m$ of the element $h\circ r_0-h\circ r_1$ of $\mathcal H_{\mathbb R}$, or
$(h\circ r_0)(h\circ r_1)^{-1}$ of $\mathcal H_{\mathbb T}$, and the second part tends to $0_F$. This gives the
inclusions from left to right in {eq}`eq-afs-cartan-sequence-coboundaries`. Conversely, let $h\in C(Y,F)$ and
$c\in c_0(\mathbb N,F)$. The function $k$ on $X$ with $k(m,0)=c_m$, $k(m,1)=0_F$, and $k=0_F$ on $Y$ is
continuous, since $c_m\to0_F$. By the same formulas, with $\widetilde h+k$, or $\widetilde h\,k$, in place of $f$,
the coboundary of this function is $E_{\mathbb R}(h\circ r_0-h\circ r_1)+c$, or
$E_{\mathbb T}((h\circ r_0)(h\circ r_1)^{-1})\,c$. This gives the other two inclusions.
:::

:::{prf:remark} Two topologies on the coboundaries
:label: rem-afs-coboundary-topologies

The equalities {eq}`eq-afs-cartan-sequence-coboundaries` are equalities of subgroups of
$F^{\mathbb N}$. The Polish topology of $B_F$ is the quotient topology of the coboundary map
$C(X,F)\to B_F$ ({prf:ref}`def-la-cohomological-length`), where $C(X,F)$ has the uniform topology. It
is strictly finer than the topology that $B_F$ inherits from the product $F^{\mathbb N}$. It is finer
because the coboundary map is continuous into $F^{\mathbb N}$. If the two agreed, $B_F$ would be closed
in $F^{\mathbb N}$ ({prf:ref}`prop-closed-subgroups`), hence equal to $F^{\mathbb N}$, since it
contains the dense subgroup $c_0(\mathbb N,F)$. But if $(s_{m_k})$ is a convergent subsequence of
$(s_m)$, then $(z_{m_k})$ converges for every $z\in B_F$, by {eq}`eq-afs-cartan-sequence-coboundaries`,
so $B_F\neq F^{\mathbb N}$.
:::

:::{prf:lemma}
:label: lem-afs-boundary-cocycle-first-stage

With the notation of {prf:ref}`lem-afs-boundary-cocycle-sequences`, for either $F=\mathbb R$ or $F=\mathbb T$, let $W_F$ be the uniform closure
of $B_F$, taken in $\ell^\infty(\mathbb N,\mathbb R)$ in the real case
and in $\mathbb T^{\mathbb N}$ in the circle case. Then

$$
s_1^{B_F}(F^{\mathbb N})=W_F,
$$

with the uniform Polish topology on the right, and

$$
W_F/B_F\cong\overline{\mathcal H_F}/\mathcal H_F
$$

by iso-airomorphisms. For $F=\mathbb R$, the full algebraic bounded
cohomology $\ell^\infty(\mathbb N,\mathbb R)/B_{\mathbb R}$ is nonzero.
:::

:::{prf:proof}
Use the usual distance on $\mathbb R$ and the chordal distance on
$\mathbb T$, and let $d_\infty$ denote the uniform distance on sequences.
Tail density gives

$$
\mathrm{dist}_{d_\infty}(E_F(h),c_0(\mathbb N,F))
=\sup_{s\in S}d_F(h(s),0_F),
$$

where $0_{\mathbb T}=1$. Thus
$E_F(C(S,F))c_0(\mathbb N,F)$, written additively in the real case, is a
closed separable group in the uniform metric. Every element has a unique
boundary value $h$, and the map taking this boundary value is a continuous
homomorphism with continuous section $E_F$ and kernel $c_0(\mathbb N,F)$.
Consequently

$$
W_F=E_F(\overline{\mathcal H_F})c_0(\mathbb N,F).
$$

The same boundary map and section give the asserted iso-airomorphisms.
Equivalently, they identify this covered pair with the product of
$(\overline{\mathcal H_F},\mathcal H_F)$ and
$(c_0(\mathbb N,F),c_0(\mathbb N,F))$.

We verify the first-stage assertion using {prf:ref}`lem-cc-characterize-solecki`.
Choose a countable uniformly dense set $(w_j)$ in $W_F$. As a subset of
the product group, $W_F$ has the description

$$
W_F=\bigcap_{k\geq1}\bigcup_j\bigcap_m
\{z:d_F(z_m,(w_j)_m)\leq1/k\}.
$$

Completeness in the uniform metric justifies the reverse inclusion, so
$W_F$ is $\boldsymbol\Pi^0_3$ in $F^{\mathbb N}$.
Also $B_F$ is uniformly dense in $W_F$.

Let $V$ be an identity neighbourhood in the quotient Polish topology of
$B_F$. Its preimage under the coboundary map from $C(X,F)$ contains a
sufficiently small uniform identity neighbourhood. Every sufficiently
small finitely supported real sequence is the coboundary of a function
with values $a_m/2$ and $-a_m/2$ on the two points of the $m$th orbit and
zero elsewhere. For circle coefficients use small arguments and the
values $e^{it_m/2}$ and $e^{-it_m/2}$. The norms of these implementing
functions are bounded independently of the finite support.
Truncation therefore shows that the product closure of $V$ contains a
uniform identity neighbourhood of $W_F$. All hypotheses of
{prf:ref}`lem-cc-characterize-solecki` hold.

Finally, $B_{\mathbb R}$ is the continuous image of the separable Banach
space $C(X,\mathbb R)$ in the uniform norm, whereas
$\ell^\infty(\mathbb N,\mathbb R)$ is not separable. They cannot be equal.
:::

:::{prf:corollary} Cartan refinement
:label: cor-afs-ordinal-fell-cartan

Let $\beta$ be a countable ordinal. Let $A_\beta$ be the algebra $A_0$ of
{prf:ref}`prop-afs-length-one-fell` if $\beta=0$, and the algebra $A_{1+\gamma}$
of {prf:ref}`def-afs-ordinal-fell-algebras` if $\beta=1+\gamma$ with $\gamma$
countable. Let $D_\beta=A_\beta\cap\ell^\infty(\mathbb N,D_2)$ be its canonical Cartan
subalgebra, with Weyl groupoid $R_\beta$. Then

$$
\ell(A_\beta,D_\beta)=\Delta_5(\beta+1)\qquad\text{and}\qquad
\ell^1(R_\beta;\mathbb R)=\beta+1.
$$
:::

:::{prf:proof}
{prf:ref}`prop-afs-boundary-cartan-model` supplies the Cartan pair and its
groupoid. Write $\ell(A_\beta,D_\beta)=(\rho,\tau,d,p,q)$.
For the base example $A_0$, formula {eq}`eq-afs-cartan-sequence-coboundaries`
identifies $B_F=W_F$ with the convergent sequences in $F$. This set is
$\boldsymbol\Pi^0_3$-complete in $F^{\mathbb N}$. For completeness, take
the $\boldsymbol\Pi^0_3$-complete set of binary matrices all of whose rows
are eventually zero (equivalently, use the set $\mathcal B_3$ in the proof
of {prf:ref}`lem-afs-terminal-complexity`). Enumerate the pairs $(i,j)$,
and interleave zeros with the sequence $2^{-i}x(i,j)$, where $i\geq1$.
The resulting real sequence converges exactly when every row is
eventually zero. Exponentiating it by $t\mapsto e^{it}$ gives the same
reduction for circle-valued convergence. Thus neither convergence set is
$\boldsymbol\Sigma^0_3$. {prf:ref}`lem-afs-boundary-cocycle-first-stage` and the
definition of phantom length ({prf:ref}`def-la-phantom-length`) give

$$
\ell^1(R_0;\mathbb R)=\ell^1(R_0;\mathbb T)
=\ell^1_{\mathrm b}(R_0;\mathbb R)=1.
$$ (eq-afs-cartan-base-cohomology)

Now use the ordinal-incidence example $A_{1+\gamma}$, with $\gamma$
countable. {prf:ref}`prop-afs-ordinal-incidence-range` and
{prf:ref}`thm-afs-transfinite-summation` identify the real boundary quotient
with $\mathcal S^{1+\gamma}$, of phantom length $\gamma+1$.
More precisely, in its Solecki subgroup of index $\gamma$ the denominator
is $\boldsymbol\Pi^0_3$ and not $\boldsymbol\Sigma^0_3$, and the next
Solecki subgroup is the denominator itself. These assertions transfer
through the split product descriptions in the proof of
{prf:ref}`prop-afs-ordinal-incidence-range` and
{prf:ref}`lem-afs-boundary-cocycle-first-stage`: for a covered pair $(V,N)$ and a
Polish group $L$, the Solecki subgroups of $(V\times L,N\times L)$ are
$s_\eta^N(V)\times L$. This follows at successors from
{prf:ref}`lem-cc-characterize-solecki` and at limits by intersection. Projection and
the section $v\mapsto(v,1)$ also preserve the stated sharp pointclass.

The circle boundary has the same terminal description. Here is the
needed justification, including the topology. The proof of
{prf:ref}`lem-afs-ordinal-incidence-circle` gives the surjective covering homomorphism

$$
\exp:C(S^{1+\gamma},\mathbb R)\longrightarrow
C(S^{1+\gamma},\mathbb T),\qquad \exp(h)=e^{2\pi i h},
$$

with discrete kernel $C(S^{1+\gamma},\mathbb Z)$ contained in
$\mathcal H^{1+\gamma}$ and with
$\exp^{-1}(\mathcal H_{\mathbb T}^{1+\gamma})=\mathcal H^{1+\gamma}$.
For every $\eta$, minimality of the Solecki subgroups gives

$$
\exp^{-1}\bigl(s_\eta^{\mathcal H_{\mathbb T}^{1+\gamma}}
 (C(S^{1+\gamma},\mathbb T))\bigr)
=s_\eta^{\mathcal H^{1+\gamma}}(C(S^{1+\gamma},\mathbb R)).
$$ (eq-afs-cartan-exponential-tower)

Indeed, continuous preimages preserve the defining multiplicative
pointclass. In the other direction, every real Solecki subgroup contains
the kernel, and its image has the same pointclass, as can be checked on
a countable cover by continuous logarithm sections. Its image is Polishable
with the quotient topology, so it is an admissible subgroup in the same
minimality characterisation. This proves both inclusions.
The restricted maps between the intrinsic Polish groups are continuous
open surjections by automatic continuity and the open mapping theorem;
their kernels remain discrete. They therefore have local continuous
sections. In particular, at the terminal stage a
$\boldsymbol\Sigma^0_3$ bound on either side would give one on the other,
and the $\boldsymbol\Pi^0_3$ upper bound transfers as well.
This proves the circle terminal assertion.

For both coefficients, the first-stage computation and the recursive
definition of the Solecki filtration give

$$
s_{1+\eta}^{B_F}(F^{\mathbb N})=s_\eta^{B_F}(W_F).
$$

At limit indices this identity follows by taking the cofinal intersections;
all groups carry their intrinsic Polish topologies. It follows that $B_F$
is $\boldsymbol\Pi^0_3$ and not $\boldsymbol\Sigma^0_3$ in
$s_{1+\gamma}^{B_F}(F^{\mathbb N})$, and
$s_{1+\gamma+1}^{B_F}(F^{\mathbb N})=B_F$.
The multiplicative case (2a) of the rank–complexity theorem
({prf:ref}`thm-dal-lupini-complexity`)
therefore yields

$$
\ell^1(R_{1+\gamma};\mathbb R)
=\ell^1(R_{1+\gamma};\mathbb T)=1+\gamma+1.
$$

The bounded normalisation, {prf:ref}`lem-afs-boundary-cocycle-first-stage`, and the real
boundary quotient calculation give
$\ell^1_{\mathrm b}(R_{1+\gamma};\mathbb R)=1+\gamma+1$ as well.
Thus all three
cohomological lengths of $R_\beta$ equal $\beta+1$.

For $z\in\mathbb T^{\mathbb N}$ define $\alpha_z$ on $A$ by conjugating
the $m$th matrix by $\mathrm{diag}(z_m,1)$. This fixes $D$ pointwise and
preserves $A$, since its off-diagonal entries belong to $c_0$.
The homomorphism $z\mapsto\alpha_z$ is continuous from the product topology
to the point-norm topology: finitely many coordinates control a finite
part of an off-diagonal null sequence, and the remaining tail is uniformly
small. If $\alpha_z=\mathrm{Ad}(u)$ for a unitary $u\in A$, then pointwise
fixation of $D$ gives $u\in D'\cap A=D$. Formula
{eq}`eq-afs-cartan-sequence-coboundaries` consequently gives

$$
\alpha_z\in\mathrm{Inn}(A|D)\quad\Longleftrightarrow\quad z\in B_{\mathbb T}.
$$

There are therefore injective Borel-definable homomorphisms

$$
\mathbb T^{\mathbb N}/B_{\mathbb T}
\longrightarrow\mathrm{Aut}(A|D)/\mathrm{Inn}(A|D)
\longrightarrow\mathrm{Aut}(A)/\mathrm{Inn}(A).
$$

The second is induced by inclusion and is injective by the definition of
$\mathrm{Inn}(A|D)$. {prf:ref}`lem-dal-compare-phantom`(2), applied to Borel lifts of these
homomorphisms, gives

$$
\ell^1(R;\mathbb T)\leq\ell_{\mathrm{Aut}}(A|D)
\leq\ell_{\mathrm{Aut}}(A).
$$

For our examples both outer terms are $\beta+1$, so the middle term is
$\beta+1$ as well.

This gives $\rho=\tau=\ell^1(R_\beta;\mathbb R)=\beta+1$ and $p=\beta+1$.
Finally, {prf:ref}`prop-afs-length-one-fell` and
{prf:ref}`thm-afs-ordinal-fell-lengths` give $d=q=\beta+1$.
:::

(sec-afs-realizations)=
## Realisations and the spectrum formulas

We next connect the incidence constructions to AF algebras. The
boundary algebra associated with a zero-dimensional vertex space is
AF, and its Cartan pair retains the real residual quotient. This
allows the realisation and comparison results to be stated as spectra
of algebras and pairs.

(sec-afs-why-the-incidence-models-are-af)=
### Why the incidence models are AF

A *compact incidence system* $(K,E,s,t)$ consists of compact
metrizable spaces $K,E$ and continuous endpoint maps $s,t:E\to K$.
For the boundary dictionary we assume $s(E)\cup t(E)=K$. Choose
a sequence $(e_n)$ with $\{e_n:n\geq m\}$ dense in $E$ for every $m$.
The corresponding diagonal boundary algebra is

$$
 A_{s,t}=\left\{(f,(a_n))\in C(K)\oplus\prod_nM_2:
 \left\|a_n-
 \begin{pmatrix}f(s(e_n))&0\\0&f(t(e_n))\end{pmatrix}
 \right\|\longrightarrow0\right\}.
$$ (eq-afs-boundaryalgebra)

It is separable and unital. The finite matrix coordinates need
not be diagonal; only their limiting boundary values are.
Let $D_2\subseteq M_2$ be the diagonal algebra and set

$$
 D_{s,t}=A_{s,t}\cap\left(C(K)\oplus\prod_nD_2\right).
$$

The map $(f,(a_n))\mapsto(a_n)$ identifies $A_{s,t}$ with the diagonal boundary
extension $A(K,E,s,t)$ of {prf:ref}`def-afs-diagonal-boundary-extension`, and
$D_{s,t}$ with $D(K,E,s,t)$; it is injective because $\|f\|_\infty=\limsup_n\|a_n\|$
by tail density. By {prf:ref}`prop-afs-boundary-cartan-model`,
$(A_{s,t},D_{s,t})$ is a Cartan pair with principal amenable equivalence-relation
groupoid. Its first bounded-real residual is canonically isomorphic to
$\overline{N}/N$, where $N=\partial C(K,\mathbb R)$ and the closure is uniform on $E$,
by {prf:ref}`lem-afs-boundary-cocycle-sequences`
and {prf:ref}`lem-afs-boundary-cocycle-first-stage`. The first outer-derivation residual
is identified with this quotient by {prf:ref}`prop-afs-boundary-derivations`. These identifications have continuous
linear lifts respecting the intrinsic quotient topologies and the
uniform completions.

:::{prf:lemma}
:label: lem-afs-boundaryaf

If $K$ is compact metrizable and zero-dimensional, then
$A_{s,t}$ is AF and $2$-subhomogeneous.
:::

:::{prf:proof}
Fix a finite clopen partition $\mathcal P$ of $K$ and $m\in\mathbb N$.
Take $f$ constant on each member of $\mathcal P$, allow the
first $m$ matrix coordinates to be arbitrary, and require all
later coordinates to equal the prescribed diagonal boundary
values. This is a finite-dimensional unital subalgebra,
isomorphic to $\mathbb C^{|\mathcal P|}\oplus\bigoplus_{n\le m}M_2$.
This family is directed by refinement of $\mathcal P$ and by
increasing $m$. More explicitly, given $(f,(a_n))\in A_{s,t}$ and
$\varepsilon>0$, choose a locally constant $g$ with
$\|f-g\|_\infty<\varepsilon/2$, and then choose $m$ so that the
matrix error in {eq}`eq-afs-boundaryalgebra` is below
$\varepsilon/2$ for $n>m$. Keep $a_n$ for $n\leq m$ and use the
exact diagonal boundary values of $g$ for $n>m$. The resulting
element belongs to the displayed finite-dimensional algebra and is
within $\varepsilon$ of $(f,(a_n))$. Nested clopen partitions from a
countable clopen base, together with $m\nearrow\infty$, therefore give
an AF decomposition. At each stage the intersection with $D_{s,t}$
is the usual finite-dimensional diagonal. The connecting maps are
regular: existing matrix units remain in their matrix coordinates,
while each newly freed matrix coordinate receives only diagonal
boundary projections. These matrix units and projections normalise
the later diagonal. Thus the same approximants give a standard AF
pair, including the required regularity.

For completeness, projection onto the first coordinate gives an exact
sequence

$$
  0\longrightarrow c_0(\mathbb N,M_2)\longrightarrow A_{s,t}
    \longrightarrow C(K)\longrightarrow0.
$$

Surjectivity follows by taking the exact diagonal boundary sequence,
and the kernel assertion is precisely the convergence condition with
$f=0$. For each $n$, the element supported at the $n$-th coordinate
with value $1_{M_2}$ is a central projection $z_n\in A_{s,t}$. In an
irreducible representation every $z_n$ is therefore represented by
$0$ or $1$. If one is represented by $1$, the representation factors
through $z_nA_{s,t}\cong M_2$; if all are represented by $0$, it
annihilates the dense finite-support subalgebra of the ideal and hence
factors through $C(K)$. Thus every irreducible representation has
dimension at most two.
:::

(sec-afs-universal-transfer)=
### Every positive absolute length has an AF realisation

The scalar presentation of a separable unital C*-algebra allows
the boundary construction to realise every positive absolute length
in the AF class.

:::{prf:lemma} Compactifying a scalar incidence presentation
:label: lem-afs-scalarcompact

Let $A$ be a nonzero separable unital C*-algebra. There are a compact
metrizable zero-dimensional space $K$ and a compact reflexive symmetric
relation $F\subseteq K^2$ such that, for

$$
 T_Ff(x,y)=f(x)-f(y),\qquad
 N_F=T_FC(K,\mathbb R),\qquad P_F=\overline{N_F}^{\,C(F,\mathbb R)},
$$

the quotient $P_F/N_F$, with its intrinsic Banachable denominator,
has the same canonical phantom lengths and denominator complexities as
$\mathrm{Ph}^1\operatorname{out}(A)$.
:::

:::{prf:proof}
We use {prf:ref}`prop-dal-scalar-presentations` and
{prf:ref}`lem-dal-scalar-coboundary` in the following form.
Put $X=\operatorname{Prim}(A)$, let $\mathcal B$ be the Boolean algebra
generated by a countable base of $X$, and let $K$ be its Stone space.
Then $K$ is compact metrizable and zero-dimensional. Evaluation gives
a map $j:X\to K$ with dense image. This map need not be continuous
for the original topology on $X$. Set

$$
 K_x=\bigcap_{U\ni x}\overline{j(U)}^{\,K},\qquad
 E=\bigcup_{x\in X}K_x\times K_x.
$$

The scalar presentation identifies the first phantom quotient
with $P_E/N_E$, where $N_E=T_EC(K,\mathbb R)$, $P_E$ is its uniform
completion, and $N_E$ carries the quotient norm from $C(K,\mathbb R)$.
It preserves canonical stages and the exact additive, multiplicative,
and difference-class tests. At the level of seminorms, the identity is

$$
 \|T_E f\|_\infty
 =\sup_{x\in X}\left(\max_{K_x}f-\min_{K_x}f\right)
 =2o_X(f),
$$

where the oscillation seminorm is given explicitly by
$2o_X(f)=\sup_{x\in X}\sup_{u,v\in K_x}|f(u)-f(v)|$.

Take $F=\overline{E}^{\,K^2}$. For every $f\in C(K,\mathbb R)$,

$$
 \|T_Ff\|_\infty=\|T_Ef\|_\infty,
 \qquad \ker T_F=\ker T_E.
$$

Thus restriction identifies both intrinsic denominators isometrically
and extends to an isometry between their ambient completions.
Indeed, a uniformly Cauchy sequence of gradients on $E$ is uniformly
Cauchy on $F$ by the same norm equality.
The relation $E$ is symmetric and contains $(j(x),j(x))$ for every
$x$, because $j(x)\in K_x$. Consequently $F$ is symmetric and
contains the whole diagonal of $K$. The claimed identification now
follows from the scalar presentation.
:::

:::{prf:proposition} AF transfer of positive absolute lengths
:label: prop-afs-universalaf

Let $A$ be a separable unital C*-algebra with $d(A)>0$. There are a
separable unital $2$-subhomogeneous AF algebra $B$ and a standard AF
diagonal $D_B$ such that

$$
 d(B)=q(B)=d(A)=q(A),\qquad
 \ell(B,D_B)=\Delta_5(d(A)).
$$

The equalities hold on the scale.
:::

:::{prf:proof}
Apply {prf:ref}`lem-afs-scalarcompact`. Both coordinate projections of
$F$ onto $K$ are surjective, since $\Delta_K\subseteq F$.
Choose $(e_n)$ dense in every tail of $F$ and form the boundary
algebra $B=A_{s,t}$ in {eq}`eq-afs-boundaryalgebra`. The boundary
derivation calculation of {prf:ref}`prop-afs-boundary-derivations` gives

$$
 \mathrm{Ph}^1\operatorname{out}(B)\cong P_F/N_F.
$$

In the traceless matrix model, the ambient space and intrinsic
denominator are respectively

$$
 R(P_F)+c_0(\mathbb N,(M_2)_{\mathrm{sa}}^{0}),\qquad
 R(N_F)+c_0(\mathbb N,(M_2)_{\mathrm{sa}}^{0}),
$$

where $R(g)_n=\operatorname{diag}(g(e_n),-g(e_n))$ and the
superscript $0$ denotes trace zero. Tail density gives

$$
 \operatorname{dist}\bigl(R(g),c_0(\mathbb N,(M_2)_{\mathrm{sa}}^{0})\bigr)=\|g\|_\infty.
$$

Indeed, the left side is $\limsup_n|g(e_n)|$, and every tail of
$(e_n)$ is dense in $F$. If $C=c_0(\mathbb N,(M_2)_{\mathrm{sa}}^{0})$, the formula

$$
 \pi\bigl(R(g)+c\bigr)=g
$$

is therefore a well-defined continuous projection
$R(P_F)+C\to P_F$, with continuous section $R$; it carries
$R(N_F)+C$ onto $N_F$. The induced maps of the two quotient covers
are inverse and have continuous linear lifts. Canonical Solecki
iteration, and hence the exact phantom length, is consequently
unchanged after canceling the common closed summand $C$. The
factor $1/2$ in traceless reduction leaves both real vector-space
ranges unchanged.

The algebra $B$ is AF and $2$-subhomogeneous by
{prf:ref}`lem-afs-boundaryaf`; the same finite-dimensional approximation
gives its standard diagonal.
It remains to check that the positive branch of {eq}`eq-afs-ddef`
applies to $B$, including when $P_F=N_F$.
For each $a=(a_n)\in\ell^\infty(\mathbb N,\mathbb R)$, the formula

$$
 \delta_a(b)_n=
 [i\operatorname{diag}(a_n,-a_n),b_n]
$$

defines a bounded derivation of $B$: it vanishes on the diagonal
boundary copy and preserves the $c_0$ ideal. Testing matrix units
in each coordinate ideal gives $\|\delta_a\|=2\|a\|_\infty$.
Thus $\operatorname{Der}(B)$ is nonseparable in norm, whereas $\operatorname{inn}(B)$ is
separable in norm as a continuous image of $B_{\mathrm{sa}}$. In particular $d(B)>0$.
The defining shift therefore gives

$$
 d(B)=1+\ell_{\mathrm{Ph}}(P_F/N_F)=d(A).
$$

These are the same prescribed left shifts, including at lower
fractional values. Positive absolute equality and the standard AF
comparison give the remaining assertions.
:::

:::{prf:corollary} Universality of the absolute AF spectrum
:label: cor-afs-absolutespectrumuniversal

The absolute dynamical spectrum of all separable unital C*-algebras
equals $\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF})$.
:::

:::{prf:proof}
{prf:ref}`prop-afs-universalaf` treats every positive derivation
length. The only zero-derivation pairs are $(0,0)$ and $(0,\tfrac12)$,
and both already have AF realisations in {prf:ref}`ex-afs-car`.
The reverse inclusion is immediate.
:::

(sec-afs-structural-realizations)=
### Polarization and Fell realisations

An algebra is *$n$-homogeneous* if all its irreducible
representations have dimension $n$.
Fell's condition means that each irreducible representation has a
neighbourhood on which one fixed positive element is represented as
a rank-one projection.

The compact incidence models admit a separation of their source and
target spaces without changing the residual cover. This gives Fell
realisations as well as AF realisations.

:::{prf:lemma} Polarizing a symmetric incidence relation
:label: lem-afs-polarized-incidence

Let $K$ be a compact metrizable space and let $F\subseteq K^2$ be
a compact symmetric relation containing the diagonal. Write

$$
 \partial f(x,y)=f(x)-f(y),\qquad
 N=\partial C(K,\mathbb R),\qquad
 P=\overline N^{\,C(F,\mathbb R)}.
$$

On $\widetilde K=K\times\{0,1\}$, use the edge space $F$ and the
endpoint maps $s(x,y)=(x,0)$ and $t(x,y)=(y,1)$. Its gradient is

$$
 \widetilde\partial(a,b)(x,y)=a(x)-b(y)
 \qquad(a,b\in C(K,\mathbb R)).
$$

Let $\widetilde N$ and $\widetilde P$ be its intrinsic range and
uniform closure. Then there is an isomorphism of Banachable pairs

$$
 (\widetilde P,\widetilde N)
 \cong (P\oplus C(K,\mathbb R),\,N\oplus C(K,\mathbb R)).
$$

Consequently the two residual covers have the same canonical Solecki
stages, phantom length, and ambient additive, multiplicative, and
difference-class tests after cancellation of the common closed factor.
:::

:::{prf:proof}
For $a,b\in C(K,\mathbb R)$ set $f=(a+b)/2$ and $h=(a-b)/2$.
Define $Jh(x,y)=h(x)+h(y)$. Then

$$
 \widetilde\partial(a,b)=\partial f+Jh.
$$

The first summand is antisymmetric and the second symmetric. On
$C(F,\mathbb R)$ the flip $z^\top(x,y)=z(y,x)$ is an isometric
involution. The inverse coordinates on the displayed range are

$$
 g=\frac{z-z^\top}{2},\qquad h(x)=\frac12z(x,x).
$$

They are bounded for the uniform norms, and $J$ is bounded with
$\|Jh\|_\infty=2\|h\|_\infty$. Passing to uniform closures proves
$\widetilde P=P\oplus JC(K,\mathbb R)$ and identifies the denominator
with $N\oplus JC(K,\mathbb R)$.

For the intrinsic topologies put $I=\ker\partial$. The diagonal
condition gives

$$
 \ker\widetilde\partial=\{(i,i):i\in I\}.
$$

The bounded linear change of variables $(a,b)\leftrightarrow(f,h)$
takes this kernel onto $I\oplus\{0\}$. It therefore induces a Banach
space isomorphism

$$
 C(\widetilde K,\mathbb R)/\ker\widetilde\partial
 \cong (C(K,\mathbb R)/I)\oplus C(K,\mathbb R),
$$

which is the asserted identification on the denominator.
The projection onto $P$ and its zero section are continuous linear
lifts of inverse isomorphisms of the quotient covers. Equivalently,
canonical iteration gives the product of each original stage with
the common closed factor. Projection and the zero section also
preserve and reflect every stated ambient pointclass.
:::

:::{prf:proposition} Fell boundary realisations
:label: prop-afs-polarized-fell-boundary

If $K$ is nonempty and zero-dimensional in
{prf:ref}`lem-afs-polarized-incidence`,
the boundary algebra associated with the polarized system is a
separable unital $2$-subhomogeneous Fell AF algebra, with its standard
AF diagonal. Its first outer-derivation residual has the same
length as $P/N$, and its absolute derivation length is

$$
 1+\ell_{\mathrm{Ph}}(P/N).
$$

Its irreducible representations have dimensions exactly $1$ and $2$.
In particular it is preliminary and liminary.
:::

:::{prf:proof}
Choose $(e_n)$ in $F$ dense in every tail and form the boundary algebra
{eq}`eq-afs-boundaryalgebra` for $\widetilde K$ and the polarized endpoint
maps. {prf:ref}`lem-afs-boundaryaf` proves the AF assertion. The construction
has ideal $c_0(\mathbb N,M_2)$ and quotient $C(\widetilde K)$.
Every irreducible representation is either one of the coordinate
$M_2$ representations or a character of the quotient. Both kinds occur.
Thus the algebra is $2$-subhomogeneous, preliminary, and liminary.

Let $p$ be the boundary projection defined by the function which is
one on $K\times\{0\}$ and zero on $K\times\{1\}$. At every matrix
coordinate its value is $\operatorname{diag}(1,0)$. At a boundary
character its value is one or zero according to the copy of $K$.
Consequently every nonzero irreducible image of $p$ is a rank-one
projection, and the same holds for $1-p$. Their open primitive supports
cover the primitive ideal space. Thus every irreducible representation
has a neighbourhood on which one fixed positive element is represented
as a rank-one projection. This is Fell's condition.

The boundary residual calculation of {prf:ref}`prop-afs-boundary-derivations`,
together with {prf:ref}`lem-afs-polarized-incidence`, identifies the first
outer-derivation residual with $P/N$ by continuous linear lifts. To
apply the shifted definition, observe that for each $t\in\ell^\infty$
the matrix sequence $h_t=(\operatorname{diag}(t_n,-t_n))_n$ defines a
bounded derivation $\operatorname{ad}(ih_t)$ of the boundary algebra:
it commutes with every boundary diagonal and preserves the $c_0$ ideal.
Testing coordinate matrix units gives

$$
 \|\operatorname{ad}(ih_t)\|=2\|t\|_\infty.
$$

Its derivation space is therefore nonseparable, whereas its inner
derivations are a continuous image of its separable self-adjoint part.
It has outer derivations, even when $P/N=0$. The shifted definition
now gives the asserted value. The standard AF diagonal is obtained
from the finite-dimensional approximants in {prf:ref}`lem-afs-boundaryaf`.
:::

:::{prf:corollary} Direct Fell realisation of a compact incidence pair
:label: cor-afs-direct-incidence-fell

Let $(K,E,s,t)$ be a compact incidence system with $K$ nonempty and
zero-dimensional. Put $N=\partial C(K,\mathbb R)$ and let $P$ be its
uniform closure in $C(E,\mathbb R)$. There is a separable unital
$2$-subhomogeneous Fell AF algebra with a standard AF diagonal and
absolute derivation length $1+\ell_{\mathrm{Ph}}(P/N)$.
:::

:::{prf:proof}
Let $F_0=\{(s(e),t(e)):e\in E\}$ and put
$F=F_0\cup F_0^\top\cup\{(x,x):x\in K\}$. This is a compact
symmetric relation containing the diagonal. Pullback from $F_0$ to
$E$ preserves the gradient sup norm and its kernel. Adding reversed
and diagonal edges also changes neither norm nor kernel, so it
preserves the intrinsic quotient norm and the uniform completion.
Apply {prf:ref}`prop-afs-polarized-fell-boundary` to this pair.
:::

:::{prf:corollary} Structural form of every positive realisation
:label: cor-afs-universal-fell-structure

Every positive derivation length occurring for a separable unital
C*-algebra occurs for a separable unital $2$-subhomogeneous Fell AF
algebra with a standard AF diagonal, whose five lengths all have
that value. Hence this strengthening applies to all the positive
values realised on this page and in [](#sec-fractional-dynamical-lengths-af).
The lower fractional values are excluded
by {prf:ref}`thm-afs-lowerexclusion`.

For each fixed integer $n\geq2$, the realising algebra may instead
be required to have largest irreducible representation dimension
exactly $n$, while retaining the Fell and AF properties. In contrast,
a separable unital $n$-homogeneous algebra, for any $n\geq1$, has
absolute length pair $(0,0)$.
:::

:::{prf:proof}
Apply the scalar presentation of {prf:ref}`lem-afs-scalarcompact` and
the direct transfer in {prf:ref}`cor-afs-direct-incidence-fell`.
Positive absolute equality and the standard-diagonal comparison give the common quintuple.

For $n>2$, take the direct sum with $M_n$. A finite-dimensional
summand has both absolute lengths zero and does not change a positive
derivation length. It preserves the Fell and AF properties and gives
largest irreducible dimension $n$. Equip it with its coordinate
diagonal. The same argument applies when $n=2$ without adding a summand.
Finally an $n$-homogeneous algebra has continuous trace, so its absolute
automorphism length is zero and every derivation is inner.
:::

:::{prf:remark} The zero–half point and the structural spectrum
:label: rem-afs-the-zero-half-point-and-the-structural-spectrum

The exceptional absolute value $\ell(A)=(0,\tfrac12)$ has no preliminary realisation.
Indeed, the zero-derivation classification writes its ambient algebra as a finite direct
sum of homogeneous algebras and simple unital algebras. When the algebra is preliminary, every simple summand is a matrix algebra, so the
whole algebra has continuous trace, so its automorphism length is
zero, a contradiction. In particular the CAR realisation of this pair is
neither preliminary nor Fell. Combining this observation with
{prf:ref}`cor-afs-universal-fell-structure`, the positive absolute
spectrum is unchanged on restricting to $2$-subhomogeneous Fell AF
algebras; the absolute value $(0,0)$ is retained and $(0,\tfrac12)$ is
removed. This assertion is about $\ell(A)$; excluding a Cartan
quintuple with $d=1$ requires a separate relative argument.
:::

:::{prf:proposition} Relative vanishing for preliminary Cartan pairs
:label: prop-afs-preliminary-relative-zero

Let $(A,D)$ be a separable unital Cartan pair, and suppose every
irreducible representation of $A$ is finite dimensional. If $G$ is
its Weyl groupoid, then every $G$-orbit is finite and

$$
 \rho(G)=0\quad\Longleftrightarrow\quad G\text{ is compact}
 \quad\Longleftrightarrow\quad\tau(G)=0.
$$

In particular neither $\mathbf H$ nor $\mathbf J$ has a preliminary Cartan
realisation.
:::

:::{prf:proof}
Fix $x\in\widehat D$. The pure state $\operatorname{ev}_x$ has a pure
state extension to $A$: the state extensions form a nonempty compact
face of the state space, and an extreme point of this face is pure.
Let $(\pi,H,\xi)$ be its GNS representation. It is irreducible, hence
$H$ is finite dimensional, and

$$
 \pi(d)\xi=d(x)\xi\qquad(d\in D).
$$

For each $y$ in the orbit of $x$, choose a normaliser $n_y$ supported
on a sufficiently small trivialising bisection of the twist and
nonzero on an arrow from $x$ to $y$. Then

$$
 \|\pi(n_y)\xi\|^2=(n_y^*n_y)(x)>0,
 \qquad
 \pi(d)\pi(n_y)\xi=d(y)\pi(n_y)\xi\quad(d\in D).
$$

Distinct characters of the abelian algebra $D$ have orthogonal
eigenspaces. Thus these vectors are nonzero and mutually orthogonal,
and the orbit of $x$ has cardinality at most $\dim H$.

Every orbit is consequently closed and minimal. Assume $\rho=0$.
The Weyl groupoid is effective, so gives a finite invariant
clopen decomposition of its unit space into minimal pieces
$M_1,\ldots,M_k$ and a remainder $P$ such that $G|_P$ is compact.
Each $M_j$ is now a finite orbit. Since $M_j$ is open and finite,
its points are open in the whole unit space, and the étale
reduction $G|_{M_j}$ is discrete. Effectiveness passes to open
reductions; in a discrete groupoid it forces all isotropy to be
trivial. Hence $G|_{M_j}$ is a finite principal groupoid, with at
most $|M_j|^2$ arrows. It follows that $G$ is compact.

The compact-groupoid criterion gives $\tau=0$, and the universal
comparison $\rho\leq\tau$ gives the converse. The argument uses the
given twist throughout and assumes no residual principality.
:::

(sec-afs-scattered-algebras)=
### Scattered algebras

For scattered algebras the dynamical spectra are those of the scattered row of
{prf:ref}`thm-afs-structural-spectra`. The real rigidity of groupoids with compact scattered
unit space ({prf:ref}`thm-gcl-scattered-real-rigidity`) leaves only ordinal derivation lengths,
and the compact Weyl groupoids give the bottom of the Cartan spectrum.

:::{prf:lemma}
:label: lem-afs-scattered-basics

Let $A$ be a separable unital scattered C*-algebra.

1. $A$ is AF and of type I.
2. Every C*-subalgebra of $A$ containing its unit is scattered.
3. If $D$ is an abelian C*-subalgebra of $A$ containing its unit, in particular a
   Cartan subalgebra, then $D\cong C(X)$ for a compact metrizable space $X$ that is
   scattered, countable, and zero-dimensional.
:::

:::{prf:proof}
(1) Every scattered C*-algebra is AF in the local sense: for every
$\varepsilon>0$ and $a_1,\ldots,a_n\in A$ there is a finite-dimensional
C*-subalgebra $B$ of $A$ with $\operatorname{dist}(a_i,B)<\varepsilon$ for all $i$. As $A$ is separable, it is AF by
{prf:ref}`thm-af-local`. It is of type I by {prf:ref}`thm-scattered-cstar`.

(2) A C*-algebra is scattered if and only if every self-adjoint element has
countable spectrum. If $B$ is a C*-subalgebra
of $A$ containing its unit, the spectrum of a self-adjoint element of $B$ is the
same in $B$ and in $A$ ({prf:ref}`cor-spectral-permanence`), so it is
countable, and $B$ is scattered.

(3) By the Gelfand–Naimark theorem ({prf:ref}`thm-commutative-gelfand-naimark`),
$D\cong C(X)$ with $X$ compact Hausdorff, and $X$ is metrizable because $D$ is
separable. By (2) $D$ is scattered, hence so is $X$
({prf:ref}`thm-scattered-cstar`). By
{prf:ref}`thm-cantor-bendixson-second-countable`, $X=V\cup D_0$ with $V$
countable and $D_0$ perfect; since every nonempty closed subset of $X$ has an
isolated point, $D_0=\varnothing$ and $X$ is countable. Finally $X$ is
zero-dimensional: if $x\in W$ with $W$ open, choose a continuous
$f\colon X\to[0,1]$ with $f(x)=0$ and $f=1$ off $W$, and $c\in(0,1)\setminus f(X)$;
then $\{f<c\}$ is a clopen neighbourhood of $x$ contained in $W$.
:::

:::{prf:corollary}
:label: cor-afs-scattered-derivation-length

If $A$ is a separable unital scattered C*-algebra, then $d(A)$ is $0$ or a
countable successor ordinal.
:::

:::{prf:proof}
By {prf:ref}`lem-afs-scattered-basics`(1), $A$ is a unital AF algebra, so it has a
standard AF diagonal $D$ ({prf:ref}`def-standard-af-diagonal`), which is a
C*-diagonal ({prf:ref}`prop-standard-af-diagonal`). Let $G$ be the Weyl
groupoid of $(A,D)$. {prf:ref}`cor-afs-rt-cor-comparison` gives
$d(A)=\rho(G)$, and $\rho(G)$ is the bounded-real cohomological length
$\ell^1_{\mathrm b}(G;\mathbb R)$ of
{prf:ref}`def-la-bounded-cohomological-length`. The groupoid $G$ is
second-countable, locally compact, Hausdorff, and étale, so it is a locally
compact Polish groupoid, and its unit space, the spectrum of $D$, is compact and
scattered by {prf:ref}`lem-afs-scattered-basics`(3). By
{prf:ref}`thm-gcl-scattered-real-rigidity`, $\rho(G)$ is $0$ or a countable
successor ordinal.
:::

:::{prf:proposition} The compact endpoint
:label: prop-afs-scattered-compact-endpoint

Let $(A,D)$ be a separable unital Cartan pair with $A$ scattered, with Weyl groupoid
$G$, and put $r(G)=\ell^1(G;\mathbb R)$. The following are equivalent:

1. $G$ is compact;
2. $r(G)=0$;
3. $\tau(G)=0$;
4. $\rho(G)=0$.

When they hold, $\ell(A,D)=\Delta_5(0)$ if $G$ is principal and
$\ell(A,D)=\mathbf S$ otherwise.
:::

:::{prf:proof}
By {prf:ref}`lem-afs-scattered-basics`(3), the unit space $X$ of $G$ is compact,
countable, and zero-dimensional; $G$ is effective
([](#sec-afs-the-five-cartan-coordinates)). {prf:ref}`lem-afs-compact`
gives the equivalence of (1) and (2), and {prf:ref}`prop-afs-inputs`(iv) that
of (2) and (3). By {prf:ref}`prop-afs-inputs`(iii), $\rho(G)\leq\tau(G)$, so
(3) implies (4). Conversely, if $\rho(G)=0$, then $\tau(G)\in\{0,\tfrac12\}$ by
{prf:ref}`thm-la-gcl-value-pairs`, since the source map of an étale groupoid
is open; and $\tau(G)=r(G)$ by {prf:ref}`thm-la-gcl-coefficients`, which is $0$
or a successor ordinal by {prf:ref}`thm-gcl-scattered-real-rigidity`. Hence
$\tau(G)=0$.

Suppose now that these conditions hold. By {prf:ref}`prop-afs-inputs`(ii),
$\rho=d$ or $(\rho,d)=(0,1)$, so $d(A)\in\{0,1\}$. If $d(A)=0$, then $q(A)=0$ by
{prf:ref}`cor-dal-type-i-zero`, since $A$ is of type I
({prf:ref}`lem-afs-scattered-basics`(1)); if $d(A)=1$, then $q(A)=1$ by
{prf:ref}`prop-afs-inputs`(i). As $\rho\leq\tau\leq p\leq q$, every coordinate is
at most $1$, so by {prf:ref}`prop-afs-inputs`(iv) the tuple is one of
$\Delta_5(0)$, $\mathbf H$, $\mathbf S$, $\mathbf J$, $\Delta_5(1)$, and $\mathbf T$;
since $\rho=\tau=0$, it is $\Delta_5(0)$, $\mathbf S$, or $\mathbf T$, and $\mathbf T$
is excluded by {prf:ref}`prop-afs-lowexclude`, $A$ being AF. If $G$ is
principal, $D$ is a C*-diagonal ({prf:ref}`prop-cstar-diagonal`), and
{prf:ref}`cor-afs-rt-cor-comparison` leaves only $\Delta_5(0)$. If $G$ is not
principal, {prf:ref}`lem-afs-normalizers`, applied to the compact effective étale
groupoid $G$ with zero-dimensional unit space and the twist of $(A,D)$, gives
$p(A;D)>0$, so the tuple is $\mathbf S$.
:::

(sec-afs-the-structural-spectra)=
### The structural spectra

:::{prf:theorem} Structural spectra
:label: thm-afs-structural-spectra

Throughout this statement all algebras are separable and unital.
Put $V=V_{\mathsf{AF}}$ and write $\Delta_k(V)=\{\Delta_k(v):v\in V\}$.
The following are the absolute, Cartan, and C*-diagonal spectra of
the indicated classes:

$$
\begin{array}{c|c|c|c}
\text{class of }A & (d,q) & \text{Cartan}
                         & \text{Kumjian}\\ \hline
\text{preliminary}
 & \{(0,0)\}\cup\Delta_2(V)
 & \{\Delta_5(0),\mathbf S,\mathbf T\}\cup\Delta_5(V)
 & \{\Delta_5(0)\}\cup\Delta_5(V)\\
\text{preliminary AF}
 & \{(0,0)\}\cup\Delta_2(V)
 & \{\Delta_5(0),\mathbf S\}\cup\Delta_5(V)
 & \{\Delta_5(0)\}\cup\Delta_5(V)\\
\text{scattered}
 & \{(0,0)\}\cup\Delta_2(O)
 & \{\Delta_5(0),\mathbf S\}\cup\Delta_5(O)
 & \{\Delta_5(0)\}\cup\Delta_5(O)\\
\text{simple}
 & \{(0,0),(0,\tfrac12)\}
 & \{\Delta_5(0),\mathbf H\} & \{\Delta_5(0),\mathbf H\}\\
\text{continuous trace}
 & \{(0,0)\} & \{\Delta_5(0)\} & \{\Delta_5(0)\}
\end{array}
$$

The first two rows remain valid with preliminary replaced by liminary
(CCR), Fell, $n$-subhomogeneous, or $n$-subhomogeneous
Fell, for any fixed integer $n\geq2$. The largest occurring
irreducible representation dimension may also be required to equal $n$.
The last row applies in particular to $n$-homogeneous algebras,
for every fixed $n\geq1$.

An algebra with a fractional common length is nonscattered. Every realised positive value has a Fell AF
realisation; these realisations are liminary and hence postliminary
(type I), and they do not have continuous trace. Their primitive
ideal spaces are non-Hausdorff.
:::

:::{prf:proof}
For unital algebras, liminarity is equivalent to being preliminary: in a liminary
irreducible representation the identity operator is compact, so the
representation is finite dimensional, and conversely an irreducible
finite-dimensional image is the full matrix algebra.
Fell algebras are liminary, and $n$-subhomogeneous algebras are preliminary.

The comparisons in {prf:ref}`prop-afs-inputs`, the zero–half
exclusion above, and
{prf:ref}`prop-afs-preliminary-relative-zero` give the upper bounds in the
first row. These preliminary algebras are liminary, hence type I and nuclear,
so {prf:ref}`prop-afs-inputs`(ii) gives $\rho=d$ for C*-diagonals.
This excludes $\mathbf S$ and $\mathbf T$ from that column. For AF algebras, {prf:ref}`prop-afs-lowexclude` also excludes
$\mathbf T$. {prf:ref}`cor-afs-universal-fell-structure`
supplies every positive diagonal value in the smaller class of
$2$-subhomogeneous Fell AF algebras, with standard AF diagonals.
The point $\Delta_5(0)$ is realised by a matrix algebra with its coordinate
diagonal.

The reflection realisations of $\mathbf S$ and $\mathbf T$ are also
$2$-subhomogeneous and Fell. Indeed, write them as
$C(X)\rtimes\mathbb Z/2\mathbb Z$, with canonical order-two unitary
$u$, using respectively the countable reflection space of
{prf:ref}`ex-afs-reflection` and the interval reflection space.
At every two-dimensional irreducible representation the projections
$(1+u)/2$ and $(1-u)/2$ both have rank one. At each one-dimensional
irreducible representation, one is represented by $1$ and the
other by $0$. Their
open primitive supports cover the spectrum, proving Fell's
condition. The countable reflection model is AF. Adding a matrix
summand with its coordinate diagonal gives any prescribed largest
dimension $n\geq2$ without changing a listed value.

The scattered row is obtained as follows. Let $A$ be a separable unital scattered C*-algebra. By
{prf:ref}`cor-afs-scattered-derivation-length`, $d(A)$ is $0$ or a successor
ordinal. If $d(A)=0$, then $q(A)=0$ by {prf:ref}`cor-dal-type-i-zero`, as $A$
is of type I ({prf:ref}`lem-afs-scattered-basics`); if $d(A)>0$, then
$q(A)=d(A)$ by {prf:ref}`prop-afs-inputs`(i). For a Cartan subalgebra $D$ of
$A$, {prf:ref}`cor-afs-scattered-trichotomy` gives
$\ell(A,D)\in\{\Delta_5(0),\mathbf S\}\cup\Delta_5(O)$, where $\mathbf S$ occurs only
when the Weyl groupoid is not principal, that is, when $D$ is not a C*-diagonal
({prf:ref}`prop-cstar-diagonal`). A matrix algebra with its diagonal realises
$(0,0)$ and $\Delta_5(0)$ ({prf:ref}`ex-afs-car`); {prf:ref}`ex-afs-reflection`
realises $\mathbf S$ with a scattered algebra; and {prf:ref}`prop-afs-realize`
and {prf:ref}`cor-afs-scattered-successor-pairs` realise $\Delta_2(O)$ and
$\Delta_5(O)$ by scattered $2$-subhomogeneous Fell AF algebras, with standard AF
diagonals, which are C*-diagonals.
For simple unital algebras, Sakai's theorem ({prf:ref}`thm-simple-derivations`) gives $d=0$.
By {prf:ref}`thm-la-der-continuous-trace` and {prf:ref}`thm-la-der-unital`, $q=0$ exactly in the
continuous-trace case, and $q=\tfrac12$ otherwise. A simple unital
continuous-trace algebra is a matrix algebra: its faithful
irreducible image is an algebra of compact operators containing
the identity, so the representation is finite dimensional.
The low list in {prf:ref}`prop-afs-inputs` therefore forces
$\Delta_5(0)$ for every Cartan pair in finite dimension and $\mathbf H$
for every such pair in infinite dimension.
Matrix algebras and the CAR algebra with their standard diagonals
realise the two cases, also within the simple AF class.
For continuous-trace algebras $q=0$ by {prf:ref}`thm-la-der-continuous-trace`, and
the comparison inequalities force every other coordinate to vanish.
An $n$-homogeneous algebra has continuous trace. The scattered row
also excludes every fractional value from every scattered algebra.
Finally positive $d=q$ excludes continuous trace. A Fell algebra has
Hausdorff spectrum if and only if it has continuous trace; Fell algebras are liminary, so the
representation spectrum and the primitive ideal space agree. This gives the last
assertion.
:::

:::{prf:corollary} Completely determined structural subclasses
:label: cor-afs-resolved-structural

The scattered row of {prf:ref}`thm-afs-structural-spectra` remains
valid after imposing any combination of AF, preliminary, liminary,
Fell, and $n$-subhomogeneous hypotheses, for a fixed $n\geq2$.
The largest irreducible dimension may be required to equal $n$.
For standard AF diagonals in these scattered classes the spectrum
is $\{\Delta_5(0)\}\cup\Delta_5(O)$.
The simple row remains valid in the simple AF class, including
standard AF diagonal pairs. In the simple preliminary, liminary,
Fell, and subhomogeneous classes, only matrix algebras occur, so
their three spectra contain only the corresponding zero tuple.
The spectra of the continuous-trace, $n$-homogeneous ($n\geq1$),
commutative, and finite-dimensional classes are respectively
$\{(0,0)\}$ for algebras and $\{\Delta_5(0)\}$ for both Cartan and
Kumjian diagonal pairs. The same conclusion holds for their AF
subclasses.
:::

:::{prf:proof}
All the witnesses in the scattered row can be chosen scattered,
$2$-subhomogeneous, Fell, and AF, as proved above; the witnesses
for the Kumjian column have standard AF diagonals. A matrix
summand supplies any prescribed largest dimension $n\geq2$.
The simple assertions follow from the preceding proof and the
fact that a simple preliminary unital algebra is a matrix algebra.
The remaining classes have continuous trace. Matrix algebras with
their coordinate diagonals supply the required homogeneous and
finite-dimensional witnesses, and $\mathbb C$ supplies the commutative
witness.
:::

:::{prf:corollary} Geometric trichotomy
:label: cor-afs-scattered-trichotomy

Let $(A,D)$ be a separable unital Cartan pair with $A$ scattered, and let $G$ be its
Weyl groupoid. Exactly one of the following holds:

1. $G$ is compact and principal, and $\ell(A,D)=\Delta_5(0)$;
2. $G$ is compact and not principal, and $\ell(A,D)=\mathbf S$;
3. $G$ is not compact, and $\ell(A,D)=\Delta_5(\alpha)$ for a countable successor
   ordinal $\alpha$.
:::

:::{prf:proof}
The three cases are mutually exclusive. If $G$ is compact,
{prf:ref}`prop-afs-scattered-compact-endpoint` gives (1) or (2). If $G$ is not
compact, the same proposition gives $\tau(G)\neq0$. The unit space of $G$ is compact
and scattered ({prf:ref}`lem-afs-scattered-basics`(3)), so
$\tau(G)=\ell^1(G;\mathbb R)$ ({prf:ref}`thm-la-gcl-coefficients`) is a countable
successor ordinal $\alpha$ by {prf:ref}`thm-gcl-scattered-real-rigidity`. As
$\tau(G)\geq1$, {prf:ref}`prop-afs-inputs`(iii) gives
$\rho=\tau=d=p=q=\alpha$.
:::

:::{prf:remark} The low tuples of scattered algebras
:label: rem-afs-scattered-low-tuples

Of the six tuples of {prf:ref}`prop-afs-inputs`(iv), exactly $\Delta_5(0)$,
$\mathbf S$, and $\Delta_5(1)$ are dynamical lengths of Cartan pairs with scattered
ambient algebra. By {prf:ref}`cor-afs-scattered-trichotomy`, the circle
coordinate of such a pair is $0$ or a successor ordinal, and the tuples with circle
coordinate $0$ are $\Delta_5(0)$ and $\mathbf S$; this excludes $\mathbf H$ and
$\mathbf J$, whose circle coordinate is $\tfrac12$, and $\mathbf T$. Matrix
algebras with their diagonals, {prf:ref}`ex-afs-reflection` and
{prf:ref}`cor-afs-scattered-successor-pairs` realise the other three.
:::

:::{prf:corollary} Two Cartan subalgebras of one algebra
:label: cor-afs-scattered-two-cartan

The algebra $A_0$ of {prf:ref}`ex-afs-reflection` has a Cartan subalgebra $D$ and a
standard AF diagonal $D'$ with

$$
 \ell(A_0,D)=\mathbf S,\qquad \ell(A_0,D')=\Delta_5(1).
$$

In particular, the Cartan pairs $(A_0,D)$ and $(A_0,D')$ are not isomorphic.
:::

:::{prf:proof}
{prf:ref}`ex-afs-reflection` gives $\ell(A_0,C(X))=\mathbf S$; take $D=C(X)$. In
particular $d(A_0)=1$. As $A_0$ is unital and AF, it has a standard AF diagonal
$D'$, which is a C*-diagonal ({prf:ref}`prop-standard-af-diagonal`), so
{prf:ref}`cor-afs-rt-cor-comparison` makes all five coordinates of
$\ell(A_0,D')$ equal to $d(A_0)=1$. An isomorphism of Cartan pairs carries the
derivations, automorphisms, and Weyl twist of one pair onto those of the other, so it
preserves the five coordinates; the two pairs are therefore not isomorphic.
:::

:::{prf:proposition} Ordinal realisations
:label: prop-afs-realize

For every countable ordinal $\beta$ there is a separable unital
scattered $2$-subhomogeneous AF Fell algebra with $d=q=\beta+1$.
:::

:::{prf:proof}
For $\beta =0$,
the algebra $A_{0}$ of {prf:ref}`prop-afs-length-one-fell` is separable,
unital, $2$-subhomogeneous, scattered, and a Fell algebra, with
$d(A_0)=q(A_0)=1$. Now let $\beta >0$ be countable, and choose a countable ordinal
$\gamma$ such that $\beta =1+\gamma$: if $\beta$ is finite, take its
predecessor, while if $\beta$ is infinite, take $\gamma =\beta$. The algebra
$A_{1+\gamma }$ of {prf:ref}`def-afs-ordinal-fell-algebras` is separable,
unital, $2$-subhomogeneous, scattered, and satisfies Fell's condition by
{prf:ref}`prop-afs-ordinal-fell-algebras`, and
{prf:ref}`thm-afs-ordinal-fell-lengths` gives

$$
d(A_{1+\gamma })=\ell _{\mathrm{aut}}(A_{1+\gamma })=\ell _{\mathrm{Aut}}(A_{1+\gamma
})=q(A_{1+\gamma })=1+\gamma +1=\beta +1.
$$

In both cases the algebra is a diagonal boundary extension
$A(Y,S,r_0,r_1)$ with $Y$ countable and compact, hence zero-dimensional. By
{prf:ref}`def-afs-diagonal-boundary-extension` it is the algebra $A_{s,t}$
of the compact incidence system $(Y,S,r_0,r_1)$, which is AF by
{prf:ref}`lem-afs-boundaryaf`.
:::

:::{prf:corollary} Successor Cartan realisations
:label: cor-afs-scattered-successor-pairs

For every countable successor ordinal $\alpha$ there are a separable unital scattered
$2$-subhomogeneous Fell AF algebra $A$ and a standard AF diagonal $D$ of $A$ with
$\ell(A,D)=\Delta_5(\alpha)$.
:::

:::{prf:proof}
{prf:ref}`prop-afs-realize` gives such an algebra $A$ with $d(A)=q(A)=\alpha$.
Let $D$ be a standard AF diagonal of $A$. It is a C*-diagonal
({prf:ref}`prop-standard-af-diagonal`), and since $d(A)>0$,
{prf:ref}`cor-afs-rt-cor-comparison` makes all five coordinates of $\ell(A,D)$
equal to $\alpha$.
:::

:::{prf:theorem}
:label: thm-la-afs-spectrum

1. If $A$ is a separable unital AF algebra with $\ell_{\operatorname{aut}}(A)=0$,
   then $\ell(A)$ is $(0,0)$ or $(0,\tfrac12)$. If $\ell_{\operatorname{aut}}(A)>0$,
   then $\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)\in V_{\mathsf{AF}}$.
   Every value in $O$ is realised by a scattered $2$-subhomogeneous AF Fell algebra.
2. At or below the first level, the dynamical lengths of standard AF pairs and
   of C*-diagonals in AF algebras are $\Delta_5(0)$, $\mathbf H$, and $\Delta_5(1)$,
   and those of Cartan subalgebras of AF algebras are $\Delta_5(0)$, $\mathbf H$,
   $\mathbf S$, $\mathbf J$, and $\Delta_5(1)$.
3. Every positive value of $\ell_{\operatorname{aut}}$ on $\mathsf{AF}$ is
   realised by a standard AF pair, all of whose five coordinates are equal.
4. Consequently

   $$
   \begin{aligned}
   \operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF})&=\{(0,0),(0,\tfrac12)\}\cup
    \{\Delta_2(v):v\in V_{\mathsf{AF}}\},
   \end{aligned}
   $$ (eq-afs-specabs)

   $$
   \begin{aligned}
   \operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{std}})
    &=\{\Delta_5(0),\mathbf H\}\cup\{\Delta_5(v):v\in V_{\mathsf{AF}}\},
   \end{aligned}
   $$ (eq-afs-specstd)

   $$
   \begin{aligned}
   \operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{diag}})
    &=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{std}}),
   \end{aligned}
   $$ (eq-afs-specdiag)

   $$
   \begin{aligned}
   \operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{Cart}})&=
    \{\Delta_5(0),\mathbf H,\mathbf S,\mathbf J\}\cup
    \{\Delta_5(v):v\in V_{\mathsf{AF}}\}
   \end{aligned}
   $$ (eq-afs-speccart)

:::

:::{prf:proof}
{prf:ref}`prop-afs-inputs`(i) gives the two zero-derivation pairs
and positive diagonal pairs. Its exclusions, together with
{prf:ref}`thm-afs-lowerexclusion`, restrict the positive values to
$V_{\mathsf{AF}}$.
The ordinal part $O$ is realised by {prf:ref}`prop-afs-realize`,
and the fractional part $\mathcal F$ by
{prf:ref}`thm-la-afs-realizations`. {prf:ref}`ex-afs-car` supplies the two
low endpoints. This proves {eq}`eq-afs-specabs`.

For standard AF pairs and arbitrary C*-diagonals in AF algebras, nuclearity and
{prf:ref}`prop-afs-inputs`(ii) give $\rho=d$. The low list reduces to
$\Delta_5(0),\mathbf H,\Delta_5(1)$, and the high tuples are constant by
{prf:ref}`thm-la-afs-rigidity`. Every separable unital AF algebra admits a standard AF diagonal:
choose coordinate diagonals along a finite-dimensional inductive system with regular connecting
embeddings and take their inductive limit. The resulting masa is a C*-diagonal by
{prf:ref}`prop-standard-af-diagonal`. Thus every realised positive absolute value has a standard
realisation. This proves {eq}`eq-afs-specstd` and {eq}`eq-afs-specdiag`.

For arbitrary Cartan pairs with AF ambient algebra the high tuples
are likewise constant. The low list reduces to
$\Delta_5(0),\mathbf H,\mathbf S,\mathbf J,\Delta_5(1)$ by
{prf:ref}`prop-afs-lowexclude`, and
the examples in [](#sec-afs-low) realise all of them. This
proves {eq}`eq-afs-speccart`.
:::

*Proof summary.* The comparison of derivation and automorphism lengths gives
the two zero-derivation values and the equality of positive values; the exclusions
on the scale and the exclusion of the lower fractional values over successor bases
({prf:ref}`thm-la-dlc-successor-exclusion`) leave $V_{\mathsf{AF}}$. The successor
ordinals are realised by the scattered $2$-subhomogeneous Fell AF algebras of
{prf:ref}`prop-afs-realize` and {prf:ref}`cor-afs-ordinal-fell-cartan`, the fractional values by
{prf:ref}`thm-la-afs-realizations`, and the low values by matrix algebras, the
CAR algebra, and the unitisation of $c_0(\mathbb{N},M_2)$ with their standard
diagonals. For C*-diagonals of the nuclear algebra $A$ one has $\rho=d$, which
removes $\mathbf S$, $\mathbf J$, and $\mathbf T$ from the low list of
{prf:ref}`thm-la-dlc-comparison`(4); every AF algebra has a standard AF diagonal,
which is a C*-diagonal ({prf:ref}`prop-standard-af-diagonal`). For arbitrary
Cartan subalgebras, {prf:ref}`prop-la-afs-low-exclusion` removes $\mathbf T$,
and $\mathbf S$ and $\mathbf J$ are realised by a reflection crossed product of a
countable compact space, alone and added to the CAR algebra.

:::{prf:theorem}
:label: thm-la-afs-transfer

For every separable unital C*-algebra $A$ with $\ell_{\operatorname{aut}}(A)>0$ there
are a separable unital $2$-subhomogeneous AF Fell algebra $B$ and a standard AF
diagonal $D_B$ of $B$ with

$$
\ell_{\operatorname{aut}}(B)=\ell_{\operatorname{Aut}}(B)=\ell_{\operatorname{aut}}(A)
=\ell_{\operatorname{Aut}}(A),\qquad \ell(B,D_B)=\Delta_5(\ell_{\operatorname{aut}}(A)).
$$

Consequently $\operatorname{Spec}_{\mathrm{dyn}}(\mathcal A)
=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF})$.
:::

:::{prf:proof}
{prf:ref}`prop-afs-universalaf` gives a $2$-subhomogeneous AF algebra with
a standard AF diagonal and the asserted lengths, and
{prf:ref}`cor-afs-universal-fell-structure` gives one that is moreover a
Fell algebra. The equality of spectra is
{prf:ref}`cor-afs-absolutespectrumuniversal`.
:::

*Proof summary.* The first derivation residual of $A$ has a scalar
presentation
over the Stone space $K$ of the Boolean algebra generated by a countable base of
$\operatorname{Prim}(A)$: it is the quotient of the uniform closure of the gradients
$f(u)-f(v)$, for pairs $(u,v)$ in a symmetric relation $E\subseteq K^2$ determined
by $\operatorname{Prim}(A)$, by the gradients themselves, with the oscillation norm.
Replacing $E$ by its closure $F$ changes neither the norms nor the kernel, so $A$
has the same residual as the compact incidence system given by the compact
zero-dimensional space $K$ and the compact reflexive symmetric relation $F$. The boundary algebra of
{prf:ref}`thm-la-afs-realizations` built on $(K,F)$ is AF and
$2$-subhomogeneous; its outer derivations include the commutators with bounded
sequences of traceless diagonal matrices, so its derivation length is positive,
and canceling the common summand of null sequences of traceless matrices shows that
its residual is that of $A$. Polarising the relation gives a Fell algebra with the
same residual. Both zero-derivation values already occur in $\mathsf{AF}$.

(sec-afs-residual-vanishing)=
## Residual comparison and the general spectra

The geometric input is {prf:ref}`thm-dlc-geo-thm-main`: for a residually
topologically principal groupoid with compact unit space and
$H_b^1(G;\mathbb R)=0$, the unit space has a finite invariant clopen
partition into a compact principal part and finitely many minimal
parts. Every twist then has exact invariant-open restriction sequences,
and every associated reduced algebra has only inner bounded derivations.
The compact-remainder argument for effective groupoids used in
{prf:ref}`prop-afs-preliminary-relative-zero` is
{prf:ref}`prop-dlc-geo-prop-compact-remainder`.

:::{prf:corollary} Residual comparison and C*-diagonals
:label: cor-afs-rt-cor-comparison

Let $(A,D)$ be a separable unital Cartan pair whose Weyl groupoid $G$
is residually topologically principal. Then

$$
 \rho(G)=d(A),\qquad \tau(G)=p(A;D)=q(A).
$$

If $d(A)>0$, all five coordinates are equal. If all coordinates are
at most $1$, the tuple is one of

$$
 \Delta_5(0),\qquad \mathbf H,\qquad \Delta_5(1).
$$

These conclusions hold for every separable unital C*-diagonal pair,
and all three displayed values occur for standard AF diagonals.
:::

:::{prf:proof}
The equalities and the low list are {prf:ref}`cor-dlc-five-length-principal-inner-exact`.
A C*-diagonal has principal Weyl groupoid by
{prf:ref}`prop-cstar-diagonal`, and a principal groupoid is residually
topologically principal. {prf:ref}`ex-afs-car` and {prf:ref}`ex-afs-one`
realise the three low values with standard AF diagonals.
:::

The exactness assertion of {prf:ref}`thm-dlc-geo-thm-main` concerns
invariant-open restriction sequences; it is not an assertion of
C*-algebra exactness of the minimal reductions. The comparison itself
requires no exactness hypothesis.

(sec-afs-companion-scope)=
### The scope of the AF spectra

For general locally compact Polish groupoids with compact unit space further pairs of lengths
have to be considered. The groupoid of {prf:ref}`thm-la-dlc-exceptional-pair`, which realises
$(\rho,\tau)=(1,\tfrac12+\varepsilon)$, has a nonopen source map, so it is not étale and cannot
be a Weyl groupoid. It therefore contributes no additional value to the AF or Cartan spectra in
{prf:ref}`thm-la-afs-spectrum` and {prf:ref}`thm-la-afs-general-spectrum`. The pair is
impossible when the fibres of the continuous invariant quotient are countable
({prf:ref}`thm-dlc-op-thm-countable-fibers`), and the pair $(\tfrac32,\tfrac32-\varepsilon)$
never occurs ({prf:ref}`cor-la-dlc-no-lower-pair`).

(sec-afs-the-general-spectra-and-their-common-residual-reduction)=
### The general spectra and their common residual reduction

:::{prf:theorem}
:label: thm-la-afs-general-spectrum

$$
\begin{aligned}
\operatorname{Spec}_{\mathrm{dyn}}(\mathcal A)&=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}),
\end{aligned}
$$ (eq-afs-specallabsolute)

$$
\begin{aligned}
\operatorname{Spec}_{\mathrm{dyn}}(\mathcal K)&=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{std}}),
\end{aligned}
$$ (eq-afs-specallkumjian)

$$
\begin{aligned}
\operatorname{Spec}_{\mathrm{dyn}}(\mathcal C)&=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{Cart}})\cup\{\mathbf T\}.
\end{aligned}
$$ (eq-afs-specallcartan)

Every positive value of the derivation length of a separable unital C*-algebra is
realised by a standard AF pair whose algebra is $2$-subhomogeneous and Fell, and in
each of the three spectra the positive values of constant tuples form
$V_{\mathsf{AF}}$.
:::

:::{prf:proof}
{prf:ref}`cor-afs-absolutespectrumuniversal` proves
{eq}`eq-afs-specallabsolute`, and
{prf:ref}`cor-afs-universal-fell-structure` gives the asserted Fell
realisations. For a general Cartan pair,
{prf:ref}`prop-afs-inputs`(iii) says that every tuple above the first level is constant.
Its third coordinate is a positive absolute length, so
{prf:ref}`prop-afs-universalaf` realises the same constant tuple
with a standard AF diagonal. Conversely a standard AF pair is both
a Kumjian pair and a Cartan pair.

At the low end, {prf:ref}`cor-afs-rt-cor-comparison` gives exactly
$\Delta_5(0),\mathbf H,\Delta_5(1)$ for arbitrary Kumjian pairs, with no
exactness assumption. These are the standard AF low tuples.
This proves {eq}`eq-afs-specallkumjian`.
For arbitrary Cartan pairs the universal low list is

$$
 \Delta_5(0),\mathbf H,\mathbf T,\mathbf S,\mathbf J,\Delta_5(1).
$$

All except $\mathbf T$ already occur in AF algebras by
{prf:ref}`thm-la-afs-spectrum`. The interval reflection pair

$$
 \bigl(C([-1,1])\rtimes_{x\mapsto-x}\mathbb Z/2\mathbb Z,\ C([-1,1])\bigr)
$$

has tuple $\mathbf T$ by {prf:ref}`thm-la-dlc-small-values`,
and {prf:ref}`prop-afs-lowexclude` excludes that tuple from the
AF class. This proves {eq}`eq-afs-specallcartan`.
:::

*Proof summary.* The absolute equality is {prf:ref}`thm-la-afs-transfer`.
Above the first level every Cartan quintuple is constant, with a positive derivation
length as common value, so {prf:ref}`thm-la-afs-transfer` realises it by a
standard AF pair. At or below the first level, a residual comparison for
residually topologically principal Weyl groupoids, which applies to
every C*-diagonal because its Weyl groupoid is principal, leaves only
$\Delta_5(0)$, $\mathbf H$, and $\Delta_5(1)$, the low values of standard AF pairs.
For arbitrary Cartan pairs the low list of {prf:ref}`thm-la-dlc-comparison`(4)
adds $\mathbf S$, $\mathbf J$, and $\mathbf T$; the first two occur in AF algebras,
and $\mathbf T$ occurs for the reflection crossed product of the interval but, by
{prf:ref}`prop-la-afs-low-exclusion`, in no AF algebra.

:::{prf:theorem}
:label: thm-la-afs-structural

All algebras below are separable and unital. Put $V=V_{\mathsf{AF}}$ and
$\Delta_k(V)=\{\Delta_k(v):v\in V\}$, and write $\mathbf Z=\Delta_5(0)$. The
dynamical spectra of the algebras, of their Cartan pairs, and of their C*-diagonal
pairs in the following classes are:

$$
\begin{array}{c|c|c|c}
\text{class} & \ell(A) & \ell(A,D),\ D\text{ Cartan} & \ell(A,D),\ D\text{ C*-diagonal}\\
\hline
\text{preliminary} & \{(0,0)\}\cup\Delta_2(V) & \{\mathbf Z,\mathbf S,\mathbf T\}\cup\Delta_5(V)
  & \{\mathbf Z\}\cup\Delta_5(V)\\
\text{preliminary AF} & \{(0,0)\}\cup\Delta_2(V) & \{\mathbf Z,\mathbf S\}\cup\Delta_5(V)
  & \{\mathbf Z\}\cup\Delta_5(V)\\
\text{scattered} & \{(0,0)\}\cup\Delta_2(O) & \{\mathbf Z,\mathbf S\}\cup\Delta_5(O)
  & \{\mathbf Z\}\cup\Delta_5(O)\\
\text{simple} & \{(0,0),(0,\tfrac12)\} & \{\mathbf Z,\mathbf H\} & \{\mathbf Z,\mathbf H\}\\
\text{continuous trace} & \{(0,0)\} & \{\mathbf Z\} & \{\mathbf Z\}
\end{array}
$$

The first two rows remain valid with preliminary replaced by liminal, Fell,
$n$-subhomogeneous, or $n$-subhomogeneous Fell, for any fixed $n\geq2$, also when
the largest dimension of an irreducible representation is required to equal $n$;
the last row applies to $n$-homogeneous algebras for every $n\geq1$. An algebra
with a fractional common length is not scattered. Every positive value has a Fell
AF realisation, which is liminal, does not have continuous trace, and has a
non-Hausdorff primitive ideal space.
:::

:::{prf:proof}
This is {prf:ref}`thm-afs-structural-spectra`; liminal and liminary are
synonyms.
:::

*Proof summary.* A unital algebra is liminal exactly when it is preliminary, and Fell
algebras are liminal ({prf:ref}`prop-unital-liminal-fdi` and
{prf:ref}`thm-fell-algebras`). For preliminary Cartan pairs the orbits of the Weyl
groupoid are finite, because the vectors obtained from normalisers at a point of the
orbit are orthogonal in a finite-dimensional irreducible representation; then the
compact-remainder decomposition of {prf:ref}`prop-dlc-geo-prop-compact-remainder`
shows that $\rho=0$ only for compact Weyl groupoids, which excludes $\mathbf H$ and
$\mathbf J$. Preliminary algebras are nuclear, so $\rho=d$ for C*-diagonals. The reflection
crossed products realising $\mathbf S$ and $\mathbf T$ are $2$-subhomogeneous and
Fell, the rank-one projections $(1\pm u)/2$ given by the order-two unitary $u$
covering the spectrum. The scattered row is computed from the real rigidity of
[](#sec-afs-scattered-algebras). Simple unital algebras have only
inner derivations; a separable unital algebra has automorphism length $0$ exactly
when it has continuous trace ({prf:ref}`thm-la-der-continuous-trace`), which for
a simple unital algebra means that it is a matrix algebra. A Fell algebra has
Hausdorff spectrum exactly when it has continuous trace.

:::{prf:corollary}
:label: cor-la-afs-structural-subclasses

The scattered row of {prf:ref}`thm-la-afs-structural` remains valid under any
combination of the AF, preliminary, liminal, Fell, and $n$-subhomogeneous conditions, for a
fixed $n\geq2$, and the spectrum of the standard AF diagonals in these scattered
classes is $\{\Delta_5(0)\}\cup\Delta_5(O)$. The simple row remains valid in the
simple AF class, also for standard AF pairs, while simple preliminary, liminal, Fell, and
subhomogeneous algebras are matrix algebras. The continuous-trace, homogeneous,
commutative, and finite-dimensional classes, and their AF subclasses, have spectra
$\{(0,0)\}$ and $\{\Delta_5(0)\}$.
:::

:::{prf:proof}
This is {prf:ref}`cor-afs-resolved-structural`.
:::

*Proof summary.* The witnesses of the scattered row can be chosen scattered,
$2$-subhomogeneous, Fell, and AF, with standard AF diagonals, and a matrix summand
fixes the largest dimension of an irreducible representation. A simple preliminary unital
algebra is a matrix algebra, and the remaining classes have continuous trace.

(sec-afs-corridor)=
## The corridor model

This example tests what a terminal calculation on finite pieces says
about their compact wedge. The first global stage is controlled by
the closure gauge; the oscillation quotient norms of the pieces give
a different answer. We compute the exact first stage and length,
which makes the gauge obstruction explicit in the AF setting.

(sec-afs-one-finite-corridor-block)=
### One finite corridor block

For $m\ge2$, let $K_m$ consist of vertices $v_0,\ldots,v_m$
and $m$ copies of $\mathbb Z$, the $j$th copy denoted $(x_{j,n})_{n\in\mathbb Z}$,
with $x_{j,n}\to v_{j-1}$ as $n\to-\infty$ and
$x_{j,n}\to v_j$ as $n\to+\infty$.
There are nearest-neighbour edges in each corridor, their
limiting endpoint loops, and one hard edge from $v_0$ to $v_m$.
The vertex and edge spaces are compact countable spaces.
Let $D_m$ be the gradient and put

$$
 N_m=D_m C(K_m,\mathbb R),\qquad
 X_m=\overline{N_m}^{\,\|\cdot\|_\infty},\qquad
 \omega_m(D_mf)=\tfrac12\operatorname{osc}(f).
$$

The kernel of $D_m$ consists of constants. Ignoring the
zero coordinates on endpoint loops, the space $X_m$ is
$(c_0(\mathbb Z))^m\oplus\mathbb R$, with its maximum norm. Indeed,
finite-support edge fields can be integrated on a finite
part of each corridor, and their endpoint discrepancies
can be spread over arbitrarily long distant tails with
arbitrarily small gradients. The hard-edge value can be
prescribed independently in this approximation.

Let $p_m$ be the gauge of the uniform closure in $X_m$
of the intrinsic unit ball $\{\omega_m\le1\}$. This gauge
is not the same norm as $\omega_m$ on $N_m$.

:::{prf:lemma}
:label: lem-afs-blockestimate

For every $z\in N_m$,

$$
                         p_m(z)\le\omega_m(z)\le m p_m(z).
$$ (eq-afs-blockequiv)

Consequently $N_m$ is complete in $p_m$ and
$s_1^{N_m}(X_m)=N_m$.
:::

:::{prf:proof}
The first inequality follows by inclusion of the intrinsic
ball in its closure. To prove the second, let $z=D_mf$
be a uniform limit of gradients of potentials of oscillation
at most $2a$. For two fixed points in one corridor, telescope
along the finite interval between them and pass to the limit.
Then pass to either endpoint using continuity of $f$.
The oscillation of $f$ on each compactified corridor is
at most $2a$. Two points in $K_m$ can be joined through
at most $m$ such corridors, so $\operatorname{osc}(f)\le2ma$.
Take the infimum over $a>p_m(z)$.
The norm $\omega_m$ makes $N_m$ Banach, and
{eq}`eq-afs-blockequiv` proves completeness in $p_m$.
{prf:ref}`lem-afs-suc-lem-completion` then gives the Solecki assertion.
:::

:::{prf:lemma} An explicit block discrepancy
:label: lem-afs-triangular

For every even $m\ge4$ there is $y_m\in N_m$ such that

$$
        \|y_m\|_\infty=\frac4m,\qquad
        \omega_m(y_m)=1,\qquad p_m(y_m)=\frac2m.
$$ (eq-afs-trianglevalues)
:::

:::{prf:proof}
Set $a=4/m$ and prescribe the triangular vertex heights
$h(v_j)=a\min(j,m-j)$. Write
$\Delta_j=h(v_j)-h(v_{j-1})\in\{a,-a\}$ and let
$\theta(n)=0$ for $n\le0$, $\theta(n)=1$ for $n\ge1$.
Define

$$
 h(x_{j,n})=h(v_{j-1})+\Delta_j\theta(n).
$$

This is continuous on $K_m$, has oscillation $2$, and is
zero at $v_0,v_m$. Its gradient $y_m$ has just one
nonzero jump, of size $a$, in each corridor and is zero
on the hard edge. The first two identities follow.

Consider the bounded, generally discontinuous potential

$$
 u(v_j)=0,\qquad
 u(x_{j,n})=\Delta_j(\theta(n)-1/2).
$$

It has norm $a/2$ and the same gradient as $h$ on every
edge, including the hard edge and the endpoint loops.
Taper each of its two constant tails linearly to zero,
far from the central jump, over intervals of length $l$.
The resulting potentials $u_l$ are continuous, have norm
at most $a/2$, and satisfy
$\|D_mu_l-y_m\|_\infty\le a/(2l)$.
Thus $p_m(y_m)\le a/2$. The inequality
$\|z\|_\infty\le2p_m(z)$ gives the reverse bound.
:::

The sequence in the last proof has intrinsic norm at most
$2/m$ but its gradient converges to a gradient of intrinsic
norm $1$. Thus the two block norms cannot be identified with
constants uniform in $m$; their discrepancy is unbounded.

(sec-afs-the-wedge-and-its-first-stage)=
### The wedge and its first stage

Form the one-point compactification of the disjoint union
of the $K_m$, indexed by all integers $m\geq2$, and likewise of their edge spaces, with a loop
at the new point. The uniform closure and intrinsic
boundary space are

$$
 X=\bigoplus_m^{c_0}X_m,\qquad
 N=\{(z_m):z_m\in N_m,\ \omega_m(z_m)\longrightarrow0\},
 \qquad \|z\|_N=\sup_m\omega_m(z_m).
$$ (eq-afs-wedge)

To obtain the formula for $N$, subtract the midpoint of the range
of each block potential. These centreed potentials extend continuously
over the wedge precisely when their oscillations tend to zero.
Choose a sequence $(e_n)$ in the compact edge space that is dense in
every tail, and use it in the boundary algebra
{eq}`eq-afs-boundaryalgebra`.

:::{prf:proposition}
:label: prop-afs-wedgestage

The canonical first Solecki stage is

$$
 s_1^N(X)=
 \left\{(z_m):z_m\in N_m,\ p_m(z_m)\longrightarrow0\right\},
 \qquad \|z\|_{s_1}=\sup_m p_m(z_m).
$$ (eq-afs-wedgefirst)

In this space $N$ is $\boldsymbol\Pi^0_3$-complete. Consequently
$s_2^N(X)=N$ and $\ell_{\mathrm{Ph}}(X/N)=2$.
:::

:::{prf:proof}
The uniform closure of the intrinsic radius-$a$ ball
in {eq}`eq-afs-wedge` is

$$
       \{x\in X:p_m(x_m)\le a\text{ for every }m\}.
$$

One containment follows by coordinate projections. For
the other, truncate the $c_0$ tail and approximate the
finitely many remaining coordinates by intrinsic balls;
an arbitrarily small radius enlargement, followed by
scaling, handles their boundaries.
The finite-gauge norm is therefore $\sup_mp_m$.
Each $N_m$ is complete for $p_m$ by
{prf:ref}`lem-afs-blockestimate`. Finite-support vectors in
$\prod_mN_m$ belong to $N$ and are dense in precisely the
space in {eq}`eq-afs-wedgefirst`. {prf:ref}`lem-afs-suc-lem-completion`
proves the asserted first stage and topology.

The coordinate norms $\omega_m$ are continuous on $N_m$
in the $p_m$ topology by {eq}`eq-afs-blockequiv`.
Consequently, in the first stage,

$$
 N=\bigcap_{j\ge1}\ \bigcup_{M\ge1}\ \bigcap_{m\ge M}
              \{z:\omega_m(z_m)\le1/j\}
$$

is $\boldsymbol\Pi^0_3$.
To prove completeness, use the standard
$\boldsymbol\Pi^0_3$-complete null-sequence subset of
$[-1,1]^{\mathbb N}$. Map $(t_k)_{k\ge1}$ to
the vector with coordinate $2k+2$ equal to $t_k y_{2k+2}$
and all other coordinates zero.
By {eq}`eq-afs-trianglevalues` its $p_m$-tails tend to zero
uniformly for all choices of $(t_k)$. Thus the map is
continuous from the product topology into the normed
first stage. Its inverse image of $N$ is exactly
$\{t:t_k\to0\}$, since
$\omega_{2k+2}(t_ky_{2k+2})=|t_k|$.
This proves $\boldsymbol\Pi^0_3$-completeness.

The first Solecki subgroup is the least
$\boldsymbol\Pi^0_3$ Polishable subgroup containing the denominator. Applied inside the first stage,
this gives $s_2^N(X)=N$. The $\boldsymbol\Pi^0_3$-completeness shows that $N$
is neither $F_\sigma$ nor $D(\boldsymbol\Pi^0_2)$ there; in
particular this is an ordinal terminal stage. It also
shows the first stage is larger than $N$. Finally, if $N$ were
$\boldsymbol\Sigma^0_3$ in $X$, its inverse image under the continuous inclusion
$s_1^N(X)\to X$ would be $\boldsymbol\Sigma^0_3$ there, contradicting its
$\boldsymbol\Pi^0_3$-completeness. This excludes the ambient lower alternative.
The thresholds of [](#sec-afs-definitions) therefore give length $2$.
:::

:::{prf:theorem}
:label: thm-la-afs-corridor

For $m\geq2$ let $K_m$ be the compact countable space with vertices
$v_0,\ldots,v_m$ and $m$ copies $(x_{j,n})_{n\in\mathbb{Z}}$ of $\mathbb{Z}$, with
$x_{j,n}\to v_{j-1}$ as $n\to-\infty$ and $x_{j,n}\to v_j$ as $n\to+\infty$, with
nearest-neighbour edges along each copy, their limiting loops at the vertices, and
one edge from $v_0$ to $v_m$. On the one-point compactification of the disjoint
union of the $K_m$, the uniform closure $X$ of the real incidence gradients and the
space $N$ of gradients have $\ell_{\mathrm{Ph}}(X/N)=2$, and the corresponding
standard AF pair $(A,D)$ has $\ell(A)=(3,3)$ and $\ell(A,D)=\Delta_5(3)$.
:::

:::{prf:proof}
{prf:ref}`prop-afs-wedgestage` gives $\ell_{\mathrm{Ph}}(X/N)=2$. For the
pair $(A_{s,t},D_{s,t})$ associated with the tail-dense sequence chosen
above, the residual identification preceding {prf:ref}`lem-afs-boundaryaf`
therefore gives $\rho=1+2=3$. Its vertex space is countable compact and
hence zero-dimensional, so {prf:ref}`lem-afs-boundaryaf` shows that the
ambient algebra is AF. The pair is a C*-diagonal, so
nuclearity and {prf:ref}`prop-afs-inputs`(ii) give $d=\rho=3$.
{prf:ref}`thm-la-afs-rigidity` then gives $q=3$ and
$\ell(A,D)=\Delta_5(3)$.

(Added for the encyclopaedia.) The one-point compactification of the disjoint union of
the spaces $K_m$ of the theorem is the countable compact wedge of finite corridor blocks
of [](#sec-afs-corridor).
:::

*Proof summary.* On each block the oscillation norm of a gradient and the
gauge of the closure of the intrinsic unit ball are inequivalent, with constants
depending on $m$. The first canonical
Solecki stage of the wedge consists of the families of block gradients whose gauges
tend to zero, and in it $N$ is $\boldsymbol\Pi^0_3$-complete, so the phantom length
is $2$, not $1$. The vertex space is countable and compact, hence zero-dimensional,
so the boundary algebra is AF; the shift by $1$ and
{prf:ref}`thm-la-afs-rigidity` give the quintuple.

:::{prf:remark}
:label: rem-afs-the-wedge-and-its-first-stage

The calculation shows that terminal estimates on individual blocks
do not pass to a compact wedge unless their norm-equivalence constants
are controlled uniformly.
:::

(sec-afs-encyclopaedia-proofs)=
## The notation of [](#sec-dynamical-spectra-af)

In the notation of this page, $d(A)=\ell_{\operatorname{aut}}(A)$ and
$q(A)=\ell_{\operatorname{Aut}}(A)$, by {eq}`eq-afs-ddef`, {eq}`eq-afs-qdef`, and
{prf:ref}`def-la-dynamical-length`, and the quintuple
{eq}`eq-afs-elldef` is the dynamical length of
{prf:ref}`def-la-dlc-dynamical-length`. A C*-algebra satisfying Fell's
condition in the sense of [](#sec-afs-structural-realizations) is a Fell
algebra ({prf:ref}`def-fell-algebra`), and standard AF pairs are those of
{prf:ref}`def-standard-af-diagonal`.

% history

The absolute coordinates continue an older study of derivations. Kadison, Lance, and Ringrose
showed in 1967 that the inner derivations of a C*-algebra are norm closed if and only if its
inner automorphisms are so (Theorem 5.3 of {cite}`KadisonLanceRingrose1967`), and in the
following year Sakai proved that every derivation of a simple unital C*-algebra is inner
(Theorem, p. 205 of {cite}`Sakai1968`). Elliott (Theorem 1 of {cite}`Elliott1977`) and Akemann
and Pedersen (Theorem 3.9 and Corollary 3.10 of {cite}`AkemannPedersen1979`) determined the
separable C*-algebras all of whose derivations are inner. Phillips proved in 1987 that, when a
separable C*-algebra does not have continuous trace, the closure of its inner automorphisms
modulo the inner ones is not countably separated (Theorem 3.1 of {cite}`Phillips1987`), and
Somerset proved in 1993 that the inner derivations are closed exactly when the connecting order
of the algebra is finite (Corollary 4.6 of {cite}`Somerset1993`). For the restriction of
derivations to an essential ideal see the book of Ara and Mathieu (Lemmas 4.1.9 and 4.1.10 of
{cite}`AraMathieu2003`).

The scale of lengths rests on the sequence of subgroups that Solecki attached to a Polish
subgroup in 1999 (Theorem 2.1 and Lemma 2.3 of {cite}`Solecki1999`); see also p. 575 of
{cite}`Solecki2009`. The possible Borel classes of such subgroups were studied by Farah and
Solecki in 2006 (p. 501 and Section 2 of {cite}`FarahSolecki2006`). Lupini characterised the
subgroups of the sequence by their Borel class, and compared the Borel classes of a subgroup in
the group and in a term of the sequence (Section 4, Lemmas 4.2 and 4.3, Corollary 5.3, Theorem
5.4, and Proposition 10.1 of {cite}`LupiniJEMS2026`). The classification of the Borel classes
and the criterion for potential classes are used in the form given to them by a corrigendum,
posted on Zenodo and not refereed (Amended Theorems 3.3(2), 3.3(3), and 6.1 of
{cite}`LupiniCorrigendum2026`). For the descriptive set theory of the examples see the books of
Kechris (Section 6.C and Exercise 23.11 of {cite}`Kechris1995`) and Gao (Theorem 8.5.2 of
{cite}`Gao2009`).

The diagonals of AF algebras were constructed by Strătilă and Voiculescu in 1975 (Chapter I,
Sections 1.1.1–1.1.10 of {cite}`StratilaVoiculescu1975`), and Drinen showed in 2000 that they
are C*-diagonals (Theorem 3 of {cite}`Drinen2000`). Kumjian had described the C*-diagonals by
groupoids in 1986 {cite:p}`Kumjian1986`. The Weyl groupoid and the twist of a Cartan pair are
those of Renault (Proposition 3.6(i), Theorem 5.9, and Proposition 5.11 of {cite}`Renault2008`).
The case of a compact principal groupoid uses the theorem of Muhly and Williams on twisted
algebras with continuous trace (Theorem 4.2 of {cite}`MuhlyWilliams1992`) and results of Sims
and Williams on the amenability of Fell bundles (Theorems 1 and 4 of {cite}`SimsWilliams2013`).
The facts on Fell algebras are in the paper of an Huef, Kumjian, and Sims (Introduction and
proof of Theorem 5.14(2) of {cite}`anHuefKumjianSims2011`). The sequences of matrices that
converge to a diagonal matrix are an example in Blackadar's book (Example IV.1.1.9 of
{cite}`Blackadar2006`); for their primitive spectrum see the paper of Lazar and Taylor (Section
2 and Section 3.2 of {cite}`LazarTaylor1980`). Scattered C*-algebras were introduced by Jensen
in 1977, who showed that extensions preserve them (Proposition 2.4 of {cite}`Jensen1977`). For
the fact that they are AF see the paper of Lin of 1989 (Lemma 5.1 of {cite}`Lin1989`), and for
their description by countable spectra that of Hida and Koszmider (Theorem 2.2 of
{cite}`HidaKoszmider2020`).

The dynamical spectra and the results on them are due to LogicArtificialis. They come from three
preprints of 2026, posted on Zenodo, which have not been refereed. The first
{cite:p}`LupiniAFSpectra2026` computes the spectra of the AF algebras and of their Cartan
subalgebras. The second {cite:p}`LupiniScattered2026` treats the scattered algebras of
[](#sec-afs-scattered-algebras). It also contains the facts on the gauges of intrinsic balls
(Lemma 4.1 of {cite}`LupiniScattered2026`), and the discrepancy on finite blocks (Proposition
A.1 of {cite}`LupiniScattered2026`) for which [](#sec-afs-corridor) computes the exact first
stage. The third {cite:p}`LupiniFell2026` constructs the diagonal boundary extensions and the
Fell algebras of [](#sec-afs-boundary-fell).

The comparison of the coordinates is taken from four further preprints of the same year and
author, which have not been refereed either. The first defines the scale and the absolute
lengths, and proves that the two agree when the derivation length is positive (Sections 2.1–2.3,
Theorem 2.3, Section 4.1, Definition 6.3, Section 7.1, Lemma 9.6, and Theorem 9.29 of
{cite}`LupiniDerivationLength2026`). The second compares the relative lengths of a Cartan
subalgebra {cite:p}`LupiniNormalizer2026`, and the third the real and the circle-valued cocycles
(equation (1), Lemma 2.1, and Theorem 4.1 of {cite}`LupiniGroupoidLength2026`). The last defines
the dynamical length (equation (6) of {cite}`LupiniCartanLength2026`) and contains the
correspondence between cocycles and derivations (Propositions 3.1 and 3.2 of
{cite}`LupiniCartanLength2026`), the geometric decomposition (Theorem 4.28, Proposition 4.33, and
Corollary 4.37 of {cite}`LupiniCartanLength2026`), the exclusion of the lower fractions
(Theorems 5.1 and 5.3, Lemma 5.7, and Proposition 5.8 of {cite}`LupiniCartanLength2026`), and the
results on general locally compact Polish groupoids quoted in [](#sec-afs-companion-scope)
(Corollary 7.2 and Theorems 7.12 and 7.14 of {cite}`LupiniCartanLength2026`).
