(sec-dynamical-spectra-af)=
# Dynamical spectra of AF and scattered C*-algebras

The dynamical spectrum of a class of separable unital C*-algebras is the set of
the dynamical lengths $\ell(A)=(\ell_{\operatorname{aut}}(A),\ell_{\operatorname{Aut}}(A))$
of its members ({prf:ref}`def-la-dynamical-length`), and that of a class of
Cartan pairs the set of their dynamical lengths
$\ell(A,D)=(\rho,\tau,d,p,q)$ ({prf:ref}`def-la-dlc-dynamical-length`). The
results of this section, from a preprint of LogicArtificialis posted on Zenodo
{cite}`LupiniAFSpectra2026`, compute the spectra of AF algebras, of their standard
diagonals, of their C*-diagonals and of all their Cartan subalgebras. The positive
derivation lengths of AF algebras are exactly the countable successor ordinals and
the two upper fractional values $\alpha+\tfrac12$ and
$\alpha+\tfrac12+\varepsilon$ of the scale $\omega_1^{\mathrm{Ph}}$ over every
nonzero countable ordinal $\alpha$; each is the common value of the five
coordinates of a standard diagonal of a $2$-subhomogeneous Fell AF algebra
([](#sec-fell-algebras)). AF algebras thus realise every dynamical
length of a separable unital C*-algebra and every dynamical length of a
C*-diagonal; of the Cartan values, they miss only $(0,0,1,0,1)$. The fractional
values come from zero-dimensional incidence systems: suspended along ordinal
intervals over successor bases, and multiplied along cofinal ordinal blocks over
limit bases. The section also computes the spectra of the scattered,
continuous-trace, simple and homogeneous classes, and shows that a calculation on
finite blocks need not determine the length of their compact wedge. The
computation for scattered algebras and the compact endpoint of their Cartan
spectrum ([](#sec-afs-scattered-algebras)) are from a second preprint of
LogicArtificialis posted on Zenodo {cite}`LupiniScattered2026`: for scattered
algebras the five coordinates are a common countable successor ordinal, except at
the zero tuple and at the single tuple $\mathbf S$ of a compact Weyl groupoid with
isotropy. The diagonal boundary extensions and the scattered Fell algebras of every
countable successor derivation and automorphism length
([](#sec-afs-boundary-fell)), on which the realisations of the successor
values rest, are from a third preprint of LogicArtificialis posted on Zenodo
{cite}`LupiniFell2026`. The preprints have not been refereed; their results are
proved below by their arguments.

:::{prf:definition} Dynamical spectra
:label: def-la-afs-spectra

The *dynamical spectrum* $\operatorname{Spec}_{\mathrm{dyn}}(\mathcal X)$ of a
class $\mathcal X$ of separable unital C*-algebras is
$\{\ell(A):A\in\mathcal X\}$, and that of a class $\mathcal X$ of separable unital
Cartan pairs is $\{\ell(A,D):(A,D)\in\mathcal X\}$. Write $\mathsf{AF}$ for the
class of separable unital AF algebras, $\mathsf{AF}_{\mathsf{std}}$ for the
standard AF pairs ({prf:ref}`def-standard-af-diagonal`),
$\mathsf{AF}_{\mathsf{diag}}$ for the C*-diagonals in algebras of $\mathsf{AF}$ and
$\mathsf{AF}_{\mathsf{Cart}}$ for all Cartan pairs $(A,D)$ with $A\in\mathsf{AF}$;
and $\mathcal A$, $\mathcal K$ and $\mathcal C$ for the separable unital
C*-algebras, their C*-diagonal pairs and their Cartan pairs. For $v$ in the scale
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

Section 1 and equation (2) of {cite}`LupiniAFSpectra2026`.
:::

(sec-afs-notation-and-main-results)=
## Notation and the lower fractional exclusion

Standard AF pairs, C*-diagonals (also called Kumjian diagonals) and Cartan
pairs are as in [](#sec-fell-algebras) and [](#sec-cartan-pairs);
the lengths $d$, $q$ and $\ell(A,D)=(\rho,\tau,d,p,q)$ are defined in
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

:::{prf:theorem} Lower fractional exclusion, Theorem 1.2 of {cite}`LupiniAFSpectra2026`
:label: thm-afs-lowerexclusion

Let $A$ be a separable unital C*-algebra and let $\sigma$ be a countable
successor ordinal. Then

$$
 d(A)\neq\sigma+\tfrac12-\varepsilon,\qquad q(A)\neq\sigma+\tfrac12-\varepsilon.
$$ (eq-afs-lowerexclusion)

For any separable unital Cartan pair $(A,D)$, no coordinate of
$\ell(A,D)$ takes such a value
(Theorem 5.1 of {cite}`LupiniCartanLength2026`).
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
stages, beginning with $H_0=\overline{N}^P$.
The canonical subgroup construction originates in
Theorem 2.1 and Lemma 2.3 of {cite}`Solecki1999`; see also
p. 501 of {cite}`FarahSolecki2006` and p. 575 of {cite}`Solecki2009`.
The possible Borel subgroup classes are studied in Section 2 of {cite}`FarahSolecki2006`.
When it exists, the least ordinal $\alpha$ such that $H_\alpha=N$ is
the *Solecki rank* of the cover $P/N$.

We use the scale of Sections 2.1–2.3 of {cite}`LupiniDerivationLength2026`, based on
Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`. At a zero or limit base $\lambda$,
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
(Theorem 2.3 of {cite}`LupiniDerivationLength2026`); the notation $\theta$ is as in
equation (1) and Lemma 2.1 of {cite}`LupiniGroupoidLength2026`.

In the additive cases used below the first operation has the formula

$$
 s_1^N(H)=\bigcap_{U\ni0}(N+\overline{U}^{\,H}),
$$ (eq-afs-solecki)

where $U$ ranges over neighbourhoods in the Polish topology of $N$.
Successor stages carry the canonical neighbourhood topology; limit
stages are projective intersections. For Banach denominators the successor
stages are Banachable, while the limit stages are Fréchet.
For arbitrary Polish groups we use the canonical stages of
Section 4 and Theorem 5.4 of {cite}`LupiniJEMS2026`; the explicit
multiplicative construction for TSI covers is in Section 4.1 of {cite}`LupiniDerivationLength2026`.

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
For the absolute automorphism cover, Lemma 9.6 of {cite}`LupiniDerivationLength2026` gives
an exact shift identity.

For a Polishable subgroup, potential $\boldsymbol\Sigma^0_2$ complexity of its coset
relation is equivalent to $\boldsymbol\Sigma^0_2$ membership of the subgroup in its
original ambient topology (Amended Theorem 3.3(2) of {cite}`LupiniCorrigendum2026`), and
the same equivalence holds at every level of the scale
(Amended Theorem 3.3(3) of {cite}`LupiniCorrigendum2026`).

:::{prf:lemma} Nesting of the successor thresholds, Lemma 2.1 of {cite}`LupiniAFSpectra2026`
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
Both implications follow from Corollary 5.3 of {cite}`LupiniJEMS2026`.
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
In the conventions of Definition 6.3 and Section 7.1 of {cite}`LupiniDerivationLength2026`,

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

For a separable unital Cartan pair $(A,D)$, Renault's reconstruction
(Theorem 5.9 of {cite}`Renault2008`) gives a second-countable locally compact
Hausdorff topologically principal étale groupoid $G$ and a twist
$\Sigma\to G$. The groupoid is effective by
Proposition 3.6(i) of {cite}`Renault2008`; its unit space $X$ is compact
because $D$ is unital. One has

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
(Proposition 3.2 of {cite}`LupiniCartanLength2026`).

Following the coordinate selection in equation (6) of {cite}`LupiniCartanLength2026`, and retaining the
phantom length at every entry, define the *dynamical length* of a
Cartan pair and the *absolute dynamical length* of an algebra by

$$
 \ell(A,D)=(\rho(G),\tau(G),d(A),p(A;D),q(A)),
 \qquad
 \ell(A)=(d(A),q(A)).
$$ (eq-afs-elldef)

The dynamical spectrum of a class of pairs is the range of the
quintuple, and the dynamical spectrum of a class of algebras is the
range of the pair $\ell(A)$. The ordinary real length $r$ is auxiliary and equals
$\tau$ on the scale by the coefficient-stability theorem
(Theorem 4.1 of {cite}`LupiniGroupoidLength2026`). No coordinate is projected in the displayed
quintuple.

(sec-afs-comparison-theorems)=
### Comparison theorems

:::{prf:proposition} Comparison inputs on the scale, Proposition 2.2 of {cite}`LupiniAFSpectra2026`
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

*Sources and conventions.* Part (i) is Theorem 9.29 (equality of derivation and automorphism lengths) and Corollary 8.5 of {cite}`LupiniDerivationLength2026` together
with the shifted derivation definition. The bounded-real dictionary
is an isomorphism of Banach covers
(Proposition 3.1 of {cite}`LupiniCartanLength2026`); it therefore identifies the
length $\rho$ with the relative derivation length. Part (ii) follows
from {prf:ref}`thm-dlc-main-derivation` for general Cartan pairs;
metric normality is supplied by {prf:ref}`cor-cp-cartan-nc`(1).
For the
nuclear C*-diagonal clause, the Weyl groupoid is principal
(Proposition 5.11 of {cite}`Renault2008`), hence residually topologically
principal, and nuclearity makes its twist exact, as recorded in
{prf:ref}`prop-dlc-semiregular-diagonal-ideal-generation`. Thus
{prf:ref}`thm-dlc-inner-exact-diagonal-derivation-zero` applies.

The circle dictionary is an isomorphism of Polish covers, so it
identifies $\tau$ with the pointwise relative
automorphism length. Apply Theorems 5.25 and 5.26 and Corollary 5.27 of {cite}`LupiniNormalizer2026`:
parts (1) and (3) of Theorem 5.26 identify the first
residuals and the global lengths above the first level; the Cartan
clause is Corollary 5.27. The inequalities $\rho\leq\tau\leq p$ and the initial exclusions are
in {prf:ref}`thm-dlc-cartan-refined-half-exclusion`; $p\leq q$ is
{prf:ref}`prop-dlc-relative-basic-comparisons`(1).
Together with part (ii) and the relative first dichotomy
{prf:ref}`thm-dlc-relative-first-dichotomy`, these give both the high equality
and the assertion that if one coordinate exceeds $1$, all five do.
These statements use the scale, including its ambient tests.

The six low quintuples are the list in
Theorem 4.2 of {cite}`LupiniCartanLength2026`, stated there on the same scale.
The initial relative fractional exclusions are also proved
directly in {prf:ref}`thm-dlc-cartan-refined-half-exclusion`. The assertion about $r=0$
follows from Theorem 3.6 of {cite}`LupiniGroupoidLength2026`.
:::

The low list in part (iv) is an additional theorem, not a consequence
of the inequalities in parts (i)–(iii). The dependencies used below
can be summarised as follows.

- Positive absolute equality: Theorem 9.29 of {cite}`LupiniDerivationLength2026`;
  {prf:ref}`prop-afs-inputs`(i).
- Real and circle dictionaries: Propositions 3.1 and 3.2 of {cite}`LupiniCartanLength2026`;
  coefficient stability: Theorem 4.1 of {cite}`LupiniGroupoidLength2026`.
- High comparison and independent low list: {prf:ref}`thm-dlc-relative-first-dichotomy`,
  {prf:ref}`thm-dlc-high-relative-collapse` and {prf:ref}`thm-dlc-cartan-refined-half-exclusion`,
  {prf:ref}`prop-dlc-relative-basic-comparisons`(1) and
  {prf:ref}`cor-dlc-automorphism-main`;
  Theorem 4.2 of {cite}`LupiniCartanLength2026`.
- Relative cocycle dichotomy: {prf:ref}`prop-dlc-relative-outer-diagonal-ape` and {prf:ref}`cor-dlc-relative-elliott-dichotomy`.
- Boundary lifts and scalar terminal hardness: {prf:ref}`prop-afs-boundary-cartan-model` and {prf:ref}`prop-afs-boundary-derivations`,
  {prf:ref}`lem-afs-boundary-cocycle-sequences` and {prf:ref}`lem-afs-boundary-cocycle-first-stage`
  and {prf:ref}`thm-afs-transfinite-summation`.
- General lower-fraction exclusion: Theorem 5.1 of {cite}`LupiniCartanLength2026`; compact
  incidence separation and tower transport.
- Limit incidence gauges and towers: Lemma 5.7 and
  Proposition 5.8 of {cite}`LupiniCartanLength2026`; {prf:ref}`lem-dlc-inc-lem-path-gauge` and
  {prf:ref}`prop-afs-lim-prop-relation-tower`.
- Finite products: Lemma 6.11 of {cite}`LupiniCartanLength2026`;
  {prf:ref}`lem-afs-directsum`.
- Scattered rigidity and ordinal witnesses:
  {prf:ref}`thm-gcl-scattered-real-rigidity`,
  {prf:ref}`prop-afs-scattered-compact-endpoint` and
  Theorems 1.1 and 1.2 of {cite}`LupiniScattered2026`;
  {prf:ref}`prop-afs-realize` and {prf:ref}`cor-afs-ordinal-fell-cartan`.
- Geometric decomposition and residual comparison: Theorem 4.28,
  Proposition 4.33 and Corollary 4.37 of {cite}`LupiniCartanLength2026`;
  [](#sec-afs-residual-vanishing) and the preliminary rows of
  {prf:ref}`thm-afs-structural-spectra`.

In particular, the high comparison excludes unequal positive successor
coordinates.
The classical papers (Theorem 3.9 and Corollary 3.10 of {cite}`AkemannPedersen1979`), Theorem 1 of {cite}`Elliott1977`, Theorem 3.1 of {cite}`Phillips1987`, Theorem 5.3 of {cite}`KadisonLanceRingrose1967` and Corollary 4.6 of {cite}`Somerset1993` supply the innerness and
closed-range background; the conclusions on the scale here
use the stated comparison results.

(sec-afs-periodic)=
## Intrinsic-ball gauges and terminal tests

We collect the completion and terminal tests used throughout the
incidence constructions. At a successor base the terminal pointclass
must be accompanied by its ambient additive test.

:::{prf:lemma} Intrinsic-ball completion, Lemma 3.1 of {cite}`LupiniAFSpectra2026`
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

By the canonical first-stage formula {eq}`eq-afs-solecki`, in the
additive form of Section 4 and Proposition 10.1 of {cite}`LupiniJEMS2026`,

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

:::{prf:corollary} Sandwich criterion, Corollary 3.2 of {cite}`LupiniAFSpectra2026`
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
the gauge of the intrinsic ball closed in $H_0=P$. These facts are also
Lemma 4.1 of {cite}`LupiniScattered2026`.

(sec-afs-an-exact-test-for-a-limit-half-step)=
### An exact test for a limit half-step

Let $N$ be a Banachable linear subspace of a separable
Fréchet space $Y$, continuously included, and let
$B_N$ denote its closed intrinsic unit ball.

:::{prf:lemma} The closed-ball test, Lemma 3.3 of {cite}`LupiniAFSpectra2026`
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

:::{prf:proposition} Limit-stage characterization, Proposition 3.4 of {cite}`LupiniAFSpectra2026`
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

:::{prf:proposition} Separating the two successor half-values, Proposition 3.6 of {cite}`LupiniAFSpectra2026`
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
threshold in the definition. Amended Theorem 6.1(2d) of {cite}`LupiniCorrigendum2026` gives the two alternatives. The last assertion
is amended case (2b) and the phantom definition;
{prf:ref}`lem-afs-threshold-nesting` excludes a lower ambient value.
:::

For derivation lengths this proposition is applied to the
Banach residual $P_A/N_A$, and then the defining shift
{eq}`eq-afs-ddef` is applied. For automorphism lengths it can be
applied in the point-norm cover; alternatively the special
shift lemma of Lemma 9.6 of {cite}`LupiniDerivationLength2026` applies to the first uniform
residual. At a nonzero limit base the additional lower symbol
does not exist, so {prf:ref}`prop-afs-limittest` needs no
ambient additive split. Thus successor bases require an additional
ambient test, while the
two limit tests suffice at limit bases.

:::{prf:theorem} LogicArtificialis, Corollary 1.1 of {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-rigidity

Let $A$ be a separable unital AF algebra with $\ell_{\operatorname{aut}}(A)>0$.
Then $\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)$. If $D$ is a
C*-diagonal of $A$, in particular a standard AF diagonal, then
$\ell(A,D)=\Delta_5(\ell_{\operatorname{aut}}(A))$; for an arbitrary Cartan
subalgebra $D$ of $A$ the same holds when $\ell_{\operatorname{aut}}(A)>1$.
For every separable unital Cartan pair, $\tau\geq1$ implies
$\rho=\tau=d=p=q$ (Corollary 1.1 of {cite}`LupiniAFSpectra2026`).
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
{cite}`LupiniNormalizer2026` gives $\rho=d$. If $d=1$, the list of low quintuples
in {prf:ref}`thm-la-dlc-comparison`(4) leaves only $\Delta_5(1)$; if $d>1$, all
five coordinates exceed $1$ and agree, by {prf:ref}`thm-la-dlc-comparison`, for
every Cartan subalgebra. The last assertion is
{prf:ref}`thm-la-dlc-comparison`(5).

(sec-afs-low)=
## The low spectrum for arbitrary AF Cartan pairs

The positive rigidity theorem leaves a small number of low tuples to
consider. Among them, $\mathbf T=(0,0,1,0,1)$ occurs for a compact
groupoid with non-zero-dimensional unit space (Theorem 4.2, Table 2 of {cite}`LupiniCartanLength2026`). We show
that it is excluded for every Cartan subalgebra of an AF algebra.

:::{prf:lemma} Closed real coboundaries force compactness, Lemma 4.1 of {cite}`LupiniAFSpectra2026`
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
same argument, with clopen sets in place of the functions $f_j$, is
Proposition 6.1 of {cite}`LupiniScattered2026`.
:::

:::{prf:lemma} Compact groupoids with AF twisted algebras, Lemma 4.2 of {cite}`LupiniAFSpectra2026`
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

:::{prf:lemma} Free clopen matrix corners, Lemma 4.3 of {cite}`LupiniAFSpectra2026`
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

:::{prf:lemma} Isotropy produces nonclosed inner normalisers, Lemma 4.4 of {cite}`LupiniAFSpectra2026`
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
or equivalently $p>0$. For scattered unit spaces the argument is
Proposition 6.2 of {cite}`LupiniScattered2026`, where the free units $y_n$ can be
chosen isolated, with pairwise distinct finite orbits.
:::

:::{prf:proposition} The additional low tuple is excluded in AF algebras, Proposition 4.5 of {cite}`LupiniAFSpectra2026`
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
If it is principal, its isotropy is trivial, so it is measurewise
amenable by Theorem 4 of {cite}`SimsWilliams2013`.
The twist defines a Fell line bundle, and
Theorem 1 of {cite}`SimsWilliams2013` identifies its full and
reduced twisted algebras. Its full twisted algebra, hence also the
reduced one, has continuous trace
(Theorem 4.2 of {cite}`MuhlyWilliams1992`). Every bounded derivation of a
separable unital continuous-trace algebra is inner
(Theorem 3.9, (C) implies (B) of {cite}`AkemannPedersen1979`), so $d=0$,
a contradiction.
Otherwise {prf:ref}`lem-afs-normalizers` gives $p>0$, again a
contradiction.
:::

:::{prf:proposition} LogicArtificialis, Proposition 4.5 of {cite}`LupiniAFSpectra2026`
:label: prop-la-afs-low-exclusion

No Cartan pair whose ambient algebra is a separable unital AF algebra has dynamical
length $\mathbf T=(0,0,1,0,1)$, although $\mathbf T$ is the dynamical length of the
reflection crossed product $(C([-1,1])\rtimes\mathbb{Z}/2\mathbb{Z},C([-1,1]))$
({prf:ref}`thm-la-dlc-small-values`)
(Proposition 4.5 of {cite}`LupiniAFSpectra2026`).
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
measurewise amenable (Theorem 4 of {cite}`SimsWilliams2013`); the reduced algebra of its
twist then has continuous trace (Theorem 1 of {cite}`SimsWilliams2013`),
Theorem 4.2 of {cite}`MuhlyWilliams1992`, so every derivation is inner and $d=0$. If
the groupoid is not principal, a nonclosed set of inner normalisers coming from the
isotropy over the zero-dimensional unit space gives $p>0$. Either conclusion is
incompatible with $\mathbf T$.

(sec-afs-explicit-realisations-at-the-first-level)=
### Explicit realisations at the first level

:::{prf:example} The tuples $\Delta_5(0)$ and $\mathbf H$, Example 4.6 of {cite}`LupiniAFSpectra2026`
:label: ex-afs-car

A finite-dimensional matrix algebra with its diagonal realises
$\Delta_5(0)$. The CAR algebra with a standard diagonal realises $\mathbf H$.
For a simple unital AF algebra every bounded derivation is
inner by Theorem 8.1, (3) implies (1) of {cite}`LupiniDerivationLength2026`;
for the infinite-dimensional CAR algebra its inner automorphism
group is a nonclosed $F_\sigma$ subgroup, giving $q=\tfrac12$.
The exact tuple follows from the principal comparison and the
low list. The endpoint computations are also recorded in Theorem 4.2 and Table 2 of {cite}`LupiniCartanLength2026`. In particular, the assertion $d=q$ must
exclude $d=0$.
:::

:::{prf:example} The diagonal tuple at $1$, Example 4.7 of {cite}`LupiniAFSpectra2026`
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

:::{prf:lemma} Finite direct sums, Lemma 4.9 of {cite}`LupiniAFSpectra2026`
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
Lemma 6.11 of {cite}`LupiniCartanLength2026`. Its proof uses the product formula for
canonical stages and the corrected ambient pointclasses; in particular,
it includes the exceptional mixture of an ordinal and a lower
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

:::{prf:example} The countable reflection model, Example 4.8 of {cite}`LupiniAFSpectra2026`
:label: ex-afs-reflection

This is the scattered Cartan-pair realisation from
Example 7.2 of {cite}`LupiniScattered2026`, recalled here because it also supplies
one of the AF low-spectrum points.
Let $X=\{a_n,b_n:n\ge1\}\cup\{\infty\}$ be the one-point
compactification of the displayed discrete set. The involution
exchanges $a_n,b_n$ and fixes $\infty$. Its transformation
groupoid is compact and effective, and its reduced crossed
product has the concrete form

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
algebra by $c_0(\mathbb N,M_2)$. Their Cartan subalgebras, derivations and
automorphisms are computed from the boundary data. The results of this
subsubsection and of [](#sec-afs-ordinal-fell) are from a preprint of
LogicArtificialis posted on Zenodo {cite}`LupiniFell2026`.

:::{prf:definition} Diagonal boundary extensions, Section 6.1 of {cite}`LupiniFell2026`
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

with splitting $\pi$. Since $C\left( Y\right)$ is $1$-homogeneous
(commutative) and $J$ is $2$-homogeneous, it follows that $A$ is $2$-subhomogeneous. Furthermore, by Proposition 2.4 of {cite}`Jensen1977`,
since $J$ is scattered, $A\left(
Y,S,r_{0},r_{1}\right)$ is scattered if and only if $C\left( Y\right)$ is,
which happens precisely when $Y$ is a countable compact Polish space.

:::{prf:proposition} Canonical Cartan model, Proposition 6.1 of {cite}`LupiniFell2026`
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
and its Weyl twist with the trivial twist; compare {cite}`Renault2008`.
:::

(sec-afs-boundary-ranges)=
### Boundary ranges

:::{prf:definition} Boundary ranges, Section 6.2 of {cite}`LupiniFell2026`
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

:::{prf:proposition} Derivations of boundary extensions, Proposition 6.2 of {cite}`LupiniFell2026`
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

see Lemmas 4.1.9 and 4.1.10 of {cite}`AraMathieu2003`. By the
traceless-reduction formula above, this embedding maps $\mathrm{inn}\left(
A\right)$ onto $\mathcal{N}_{\mathbb{R}}$; the factor $1/2$ does not change
the range because $\mathcal{H}_{\mathbb{R}}$ is a real vector space. Using
tail density of $\left( s_{m}\right)$, we have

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

:::{prf:proposition} Automorphisms of boundary extensions, Proposition 6.3 of {cite}`LupiniFell2026`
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

The algebra of sequences of $2\times2$ matrices that converge to a diagonal matrix
(Example IV.1.1.9 of {cite}`Blackadar2006`) has as primitive spectrum the two-point $T_{1}$
compactification of the discrete space $\mathbb{N}$
(Section 2 and Section 3.2 of {cite}`LazarTaylor1980`).

:::{prf:proposition} A Fell algebra of length one, Proposition 6.4 of {cite}`LupiniFell2026`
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

:::{prf:definition} Summation spaces, Section 7.2 of {cite}`LupiniFell2026`
:label: def-afs-summation-spaces

Throughout the summation and peeling arguments, $K$ is a compact ordered
subset of $\omega_1$ increasingly order-isomorphic to $[0,\omega^\theta]$
for a nonzero countable ordinal $\theta$. All assertions are transported
along this increasing order isomorphism. This ordered hypothesis is
stronger than merely specifying the homeomorphism type of $K$; it ensures
that the gaps used below have the required ordinal order types.
We also use the elementary interval $[0,1]$ separately.
For Cantor–Bendixson derivatives see Section 6.C of {cite}`Kechris1995`.
For a
subset $J$ of $K$ with a largest element $J_{\max }$, define $J^{-}=J\setminus \left\{ J_{\max }\right\}$. In particular, $K^{-}=K\setminus \left\{ K_{\max }\right\}$. Define then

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

:::{prf:lemma} Lemma 7.1 of {cite}`LupiniFell2026`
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
as a linear subspace of a separable Fr'{e}chet space $X$, we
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
recognition criterion. It is an immediate consequence of {prf:ref}`lem-cc-characterize-solecki`; compare Lemma 4.2 of {cite}`LupiniJEMS2026` and Lemma 2.3 of {cite}`Solecki1999`.

:::{prf:lemma} Lemma 7.2 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Lemma 7.3 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Delayed towers, Lemma 7.4 of {cite}`LupiniFell2026`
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

:::{prf:definition} Rank-one gaps, Section 7.4 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Lemma 7.5 of {cite}`LupiniFell2026`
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

:::{prf:definition} Outer blocks, Section 7.5 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Lemma 7.6 of {cite}`LupiniFell2026`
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

:::{prf:definition} Partial-primitive spaces, Section 7.5 of {cite}`LupiniFell2026`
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

:::{prf:definition} Collapse maps, Section 7.5 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Lemma 7.7 of {cite}`LupiniFell2026`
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

:::{prf:definition} Activation of the levels, Section 7.5 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Lemma 7.8 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Lemma 7.9 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Lemma 7.10 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Lemma 7.11 of {cite}`LupiniFell2026`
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

This is a $\boldsymbol{\Pi }_{3}^{0}$-complete set; see the proof of Theorem 8.5.2 of {cite}`Gao2009`. For $k\in \omega$ and $i\leq k$,
associate to $x(i,k)$ a finite block $b_{i,k}(x)$ as follows. If $x(i,k)=1$,
the block consists of $2^{k-i+1}$ zeros. If $x(i,k)=0$, it consists of $2^{k-i}$ copies of $2^{-k}$ followed by $2^{k-i}$ copies of $-2^{-k}$. Let $T(x)$ be the sequence obtained by concatenating the blocks $b_{i,k}(x)$
first by $k$ and then by $i$. Every term occurring at stage $k$ has absolute
value at most $2^{-k}$, so $T(x)\in c_{0}(\omega )$, and the map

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

:::{prf:theorem} Transfinite summation, Theorem 7.12 of {cite}`LupiniFell2026`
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

:::{prf:definition} The ordinal incidence boundary, Section 7.6 of {cite}`LupiniFell2026`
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

:::{prf:proposition} Proposition 7.13 of {cite}`LupiniFell2026`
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

:::{prf:lemma} Lemma 7.14 of {cite}`LupiniFell2026`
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

:::{prf:definition} The ordinal incidence algebras, Section 7.7 of {cite}`LupiniFell2026`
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

:::{prf:proposition} The ordinal incidence algebras, Proposition 7.15 of {cite}`LupiniFell2026`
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
suffices to prove that every point in the complement is a Fell point. Define
$\chi _{0}\in C\left( Y^{1+\beta }\right)$ to be the characteristic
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

:::{prf:theorem} Lengths of the ordinal incidence algebras, Theorem 7.16 of {cite}`LupiniFell2026`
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
{prf:ref}`def-la-bounded-cohomological-length` and {prf:ref}`def-la-dlc-relative-lengths`.

:::{prf:lemma} Cocycles as sequences, Section 8.1 of {cite}`LupiniFell2026`
:label: lem-afs-boundary-cocycle-sequences

Let $(Y,S,r_0,r_1,(s_m))$ be boundary data, and let $R$ be the Weyl groupoid of the
canonical Cartan pair $(A(Y,S,r_0,r_1),D(Y,S,r_0,r_1))$, realised in
{prf:ref}`prop-afs-boundary-cartan-model` as an equivalence relation on
$X=(\mathbb N\times\{0,1\})\sqcup Y$. Orient the nonunit arrow in the $m$th orbit
from $(m,1)$ to $(m,0)$, and identify a cocycle with its values on these arrows. Then

$$
Z^1(R;F)=F^{\mathbb N},\qquad
Z^1_{\mathrm b}(R;\mathbb R)=\ell^\infty(\mathbb N,\mathbb R).
$$ (eq-afs-cartan-cocycle-sequences)

for $F\in\{\mathbb R,\mathbb T\}$, with the product topology on the first space.
Let $E_F:C(S,F)\to F^{\mathbb N}$ be evaluation along $(s_m)$, and put
$c_0(\mathbb N,\mathbb T)=\{z:z_m\to1\}$.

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
Here the first space has the product topology. Indeed, a compact subset
of $R$ meets only finitely many nonunit arrows, and every cocycle is zero
(respectively one) on units and is determined on inverse arrows by its
value on the chosen orientation.
Restricting a function on $X$
to $Y$ and subtracting, or dividing by, its diagonal extension gives
This gives the inclusions from right to left. Conversely every null sequence in these formulas is a coboundary: assign
its values to $(m,0)$ and zero, or one, to $(m,1)$ and to $Y$.
:::

:::{prf:lemma} Lemma 8.1 of {cite}`LupiniFell2026`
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

:::{prf:corollary} Cartan refinement, Corollary 8.2 of {cite}`LupiniFell2026`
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
are eventually zero (equivalently, use the eventual-one test in the proof
of Theorem 8.5.2 of {cite}`Gao2009`). Enumerate the pairs $(i,j)$,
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
## Known realisations and the spectrum formulas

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

:::{prf:lemma} Lemma 5.1 of {cite}`LupiniAFSpectra2026`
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

:::{prf:lemma} Compactifying a scalar incidence presentation, Lemma 5.2 of {cite}`LupiniAFSpectra2026`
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
We recall the scalar-presentation and scalar-coboundary results of
Proposition 9.20 and Lemma 9.21 of {cite}`LupiniDerivationLength2026`.
Put $X=\operatorname{Prim}(A)$, let $\mathcal B$ be the Boolean algebra
generated by a countable base of $X$, and let $K$ be its Stone space.
Then $K$ is compact metrizable and zero-dimensional. Evaluation gives
a map $j:X\to K$ with dense image. This map need not be continuous
for the original topology on $X$. Set

$$
 K_x=\bigcap_{U\ni x}\overline{j(U)}^{\,K},\qquad
 E=\bigcup_{x\in X}K_x\times K_x.
$$

The cited scalar presentation identifies the first phantom quotient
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

:::{prf:proposition} AF transfer of positive absolute lengths, Proposition 5.3 of {cite}`LupiniAFSpectra2026`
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

:::{prf:corollary} Universality of the absolute AF spectrum, Corollary 5.4 of {cite}`LupiniAFSpectra2026`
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

:::{prf:lemma} Polarizing a symmetric incidence relation, Lemma 5.5 of {cite}`LupiniAFSpectra2026`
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

:::{prf:proposition} Fell boundary realisations, Proposition 5.6 of {cite}`LupiniAFSpectra2026`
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

:::{prf:corollary} Direct Fell realisation of a compact incidence pair, Corollary 5.7 of {cite}`LupiniAFSpectra2026`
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

:::{prf:corollary} Structural form of every positive realisation, Corollary 5.8 of {cite}`LupiniAFSpectra2026`
:label: cor-afs-universal-fell-structure

Every positive derivation length occurring for a separable unital
C*-algebra occurs for a separable unital $2$-subhomogeneous Fell AF
algebra with a standard AF diagonal, whose five lengths all have
that value. Hence this strengthening applies to all the positive
values realised in this paper. The lower fractional values are excluded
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
automorphism length is zero and every derivation is inner
(Theorems 8.1 and 8.3 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:remark} The zero–half point and the structural spectrum
:label: rem-afs-the-zero-half-point-and-the-structural-spectrum

The exceptional absolute value $\ell(A)=(0,\tfrac12)$ has no preliminary realisation.
Indeed, the zero-derivation classification
(Corollary 3.10 of {cite}`AkemannPedersen1979`) writes its ambient algebra as a finite direct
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

:::{prf:proposition} Relative vanishing for preliminary Cartan pairs, Proposition 5.10 of {cite}`LupiniAFSpectra2026`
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
The Weyl groupoid is effective, so
(Proposition 4.33 of {cite}`LupiniCartanLength2026`) gives a finite invariant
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
{prf:ref}`thm-afs-structural-spectra`. The results of this subsection are from a
preprint of LogicArtificialis on scattered C*-algebras {cite}`LupiniScattered2026`:
the real rigidity of groupoids with compact scattered unit space
({prf:ref}`thm-gcl-scattered-real-rigidity`) leaves only ordinal derivation
lengths, and the compact Weyl groupoids give the bottom of the Cartan spectrum.

:::{prf:lemma} Lemma 5.1 of {cite}`Lin1989` and Theorem 2.2 of {cite}`HidaKoszmider2020`
:label: lem-afs-scattered-basics

Let $A$ be a separable unital scattered C*-algebra.

1. $A$ is AF and of type I.
2. Every C*-subalgebra of $A$ containing its unit is scattered.
3. If $D$ is an abelian C*-subalgebra of $A$ containing its unit, in particular a
   Cartan subalgebra, then $D\cong C(X)$ for a compact metrizable space $X$ that is
   scattered, countable and zero-dimensional.
:::

:::{prf:proof}
(1) Every scattered C*-algebra is AF in the local sense: for every
$\varepsilon>0$ and $a_1,\ldots,a_n\in A$ there is a finite-dimensional
C*-subalgebra $B$ of $A$ with $\operatorname{dist}(a_i,B)<\varepsilon$ for all $i$
(Lemma 5.1 of {cite}`Lin1989`). As $A$ is separable, it is AF by
{prf:ref}`thm-af-local`. It is of type I by {prf:ref}`thm-scattered-cstar`.

(2) A C*-algebra is scattered if and only if every self-adjoint element has
countable spectrum (Theorem 2.2 of {cite}`HidaKoszmider2020`). If $B$ is a C*-subalgebra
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

:::{prf:corollary} Corollary 3.4 of {cite}`LupiniScattered2026`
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
second-countable, locally compact, Hausdorff and étale, so it is a locally
compact Polish groupoid, and its unit space, the spectrum of $D$, is compact and
scattered by {prf:ref}`lem-afs-scattered-basics`(3). By
{prf:ref}`thm-gcl-scattered-real-rigidity`, $\rho(G)$ is $0$ or a countable
successor ordinal.
:::

:::{prf:proposition} The compact endpoint, Proposition 6.3 of {cite}`LupiniScattered2026`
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
countable and zero-dimensional; $G$ is effective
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
$\Delta_5(0)$, $\mathbf H$, $\mathbf S$, $\mathbf J$, $\Delta_5(1)$ and $\mathbf T$;
since $\rho=\tau=0$, it is $\Delta_5(0)$, $\mathbf S$ or $\mathbf T$, and $\mathbf T$
is excluded by {prf:ref}`prop-afs-lowexclude`, $A$ being AF. If $G$ is
principal, $D$ is a C*-diagonal ({prf:ref}`prop-cstar-diagonal`), and
{prf:ref}`cor-afs-rt-cor-comparison` leaves only $\Delta_5(0)$. If $G$ is not
principal, {prf:ref}`lem-afs-normalizers`, applied to the compact effective étale
groupoid $G$ with zero-dimensional unit space and the twist of $(A,D)$, gives
$p(A;D)>0$, so the tuple is $\mathbf S$.
:::

(sec-afs-the-structural-spectra)=
### The structural spectra

:::{prf:theorem} Structural spectra, Theorem 5.11 of {cite}`LupiniAFSpectra2026`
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
Fell algebras are liminary
(proof of Theorem 5.14(2) of {cite}`anHuefKumjianSims2011`), and $n$-subhomogeneous algebras are preliminary.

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

The scattered row is Theorems 1.1 and 1.2 of {cite}`LupiniScattered2026`, by the
following argument. Let $A$ be a separable unital scattered C*-algebra. By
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
For simple unital algebras, Sakai's theorem gives $d=0$ (Theorem, p. 205 of {cite}`Sakai1968`); see also Theorem 8.1 of {cite}`LupiniDerivationLength2026`.
By Theorems 8.3 and 8.4 of {cite}`LupiniDerivationLength2026`, $q=0$ exactly in the
continuous-trace case, and $q=\tfrac12$ otherwise. A simple unital
continuous-trace algebra is a matrix algebra: its faithful
irreducible image is an algebra of compact operators containing
the identity, so the representation is finite dimensional.
The low list in {prf:ref}`prop-afs-inputs` therefore forces
$\Delta_5(0)$ for every Cartan pair in finite dimension and $\mathbf H$
for every such pair in infinite dimension.
Matrix algebras and the CAR algebra with their standard diagonals
realise the two cases, also within the simple AF class.
For continuous-trace algebras $q=0$ by Theorem 8.3 of {cite}`LupiniDerivationLength2026`, and
the comparison inequalities force every other coordinate to vanish.
An $n$-homogeneous algebra has continuous trace. The scattered row
also excludes every fractional value from every scattered algebra.
Finally positive $d=q$ excludes continuous trace. A Fell algebra has
Hausdorff spectrum if and only if it has continuous trace
(Introduction of {cite}`anHuefKumjianSims2011`); Fell algebras are liminary
(proof of Theorem 5.14(2) of {cite}`anHuefKumjianSims2011`), so the
representation spectrum and the primitive ideal space agree. This gives the last
assertion.
:::

:::{prf:corollary} Completely determined structural subclasses, Corollary 5.12 of {cite}`LupiniAFSpectra2026`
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

:::{prf:corollary} Geometric trichotomy, Corollary 7.4 of {cite}`LupiniScattered2026`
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

:::{prf:remark} The low tuples of scattered algebras, Remark 7.5 of {cite}`LupiniScattered2026`
:label: rem-afs-scattered-low-tuples

Of the six tuples of {prf:ref}`prop-afs-inputs`(iv), exactly $\Delta_5(0)$,
$\mathbf S$ and $\Delta_5(1)$ are dynamical lengths of Cartan pairs with scattered
ambient algebra. By {prf:ref}`cor-afs-scattered-trichotomy`, the circle
coordinate of such a pair is $0$ or a successor ordinal, and the tuples with circle
coordinate $0$ are $\Delta_5(0)$ and $\mathbf S$; this excludes $\mathbf H$ and
$\mathbf J$, whose circle coordinate is $\tfrac12$, and $\mathbf T$. Matrix
algebras with their diagonals, {prf:ref}`ex-afs-reflection` and
{prf:ref}`cor-afs-scattered-successor-pairs` realise the other three.
:::

:::{prf:corollary} Two Cartan subalgebras of one algebra, Corollary 7.3 of {cite}`LupiniScattered2026`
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
derivations, automorphisms and Weyl twist of one pair onto those of the other, so it
preserves the five coordinates; the two pairs are therefore not isomorphic.
:::

:::{prf:proposition} Ordinal realisations, Proposition 5.13 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-realize

For every countable ordinal $\beta$ there is a separable unital
scattered $2$-subhomogeneous AF Fell algebra with $d=q=\beta+1$.
:::

:::{prf:proof}
The following argument is from Theorem 1.1 of {cite}`LupiniFell2026`. For $\beta =0$,
the algebra $A_{0}$ of {prf:ref}`prop-afs-length-one-fell` is separable,
unital, $2$-subhomogeneous, scattered and a Fell algebra, with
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

:::{prf:corollary} Successor Cartan realisations, Proposition 7.1 of {cite}`LupiniScattered2026`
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

:::{prf:theorem} LogicArtificialis, Theorem 1.4 of {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-spectrum

1. If $A$ is a separable unital AF algebra with $\ell_{\operatorname{aut}}(A)=0$,
   then $\ell(A)$ is $(0,0)$ or $(0,\tfrac12)$. If $\ell_{\operatorname{aut}}(A)>0$,
   then $\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)\in V_{\mathsf{AF}}$.
   Every value in $O$ is realised by a scattered $2$-subhomogeneous AF Fell algebra.
2. At or below the first level, the dynamical lengths of standard AF pairs and
   of C*-diagonals in AF algebras are $\Delta_5(0)$, $\mathbf H$ and $\Delta_5(1)$,
   and those of Cartan subalgebras of AF algebras are $\Delta_5(0)$, $\mathbf H$,
   $\mathbf S$, $\mathbf J$ and $\Delta_5(1)$.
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

   Theorem 1.4 of {cite}`LupiniAFSpectra2026`.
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

For standard AF pairs and arbitrary C*-diagonals in AF algebras,
nuclearity and {prf:ref}`prop-afs-inputs`(ii) give $\rho=d$. The low list reduces to $\Delta_5(0),\mathbf H,\Delta_5(1)$, and the
high tuples are constant by {prf:ref}`thm-la-afs-rigidity`. Every
separable unital AF algebra admits a standard AF diagonal
(Chapter I, Sections 1.1.1–1.1.10 of {cite}`StratilaVoiculescu1975`): choose coordinate diagonals along a finite-dimensional
inductive system with regular connecting embeddings and take their
inductive limit. The resulting masa is a C*-diagonal by
Theorem 3 of {cite}`Drinen2000`. Thus every realised positive absolute value has a
standard realisation.
This proves {eq}`eq-afs-specstd` and {eq}`eq-afs-specdiag`.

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
CAR algebra and the unitisation of $c_0(\mathbb{N},M_2)$ with their standard
diagonals. For C*-diagonals of the nuclear algebra $A$ one has $\rho=d$, which
removes $\mathbf S$, $\mathbf J$ and $\mathbf T$ from the low list of
{prf:ref}`thm-la-dlc-comparison`(4); every AF algebra has a standard AF diagonal,
which is a C*-diagonal ({prf:ref}`prop-standard-af-diagonal`). For arbitrary
Cartan subalgebras, {prf:ref}`prop-la-afs-low-exclusion` removes $\mathbf T$,
and $\mathbf S$ and $\mathbf J$ are realised by a reflection crossed product of a
countable compact space, alone and added to the CAR algebra.

:::{prf:theorem} LogicArtificialis, Proposition 5.3 and Corollary 5.4 of {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-transfer

For every separable unital C*-algebra $A$ with $\ell_{\operatorname{aut}}(A)>0$ there
are a separable unital $2$-subhomogeneous AF Fell algebra $B$ and a standard AF
diagonal $D_B$ of $B$ with

$$
\ell_{\operatorname{aut}}(B)=\ell_{\operatorname{Aut}}(B)=\ell_{\operatorname{aut}}(A)
=\ell_{\operatorname{Aut}}(A),\qquad \ell(B,D_B)=\Delta_5(\ell_{\operatorname{aut}}(A)).
$$

Consequently $\operatorname{Spec}_{\mathrm{dyn}}(\mathcal A)
=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF})$
(Proposition 5.3 and Corollaries 5.4 and 5.8 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
{prf:ref}`prop-afs-universalaf` gives a $2$-subhomogeneous AF algebra with
a standard AF diagonal and the asserted lengths, and
{prf:ref}`cor-afs-universal-fell-structure` gives one that is moreover a
Fell algebra. The equality of spectra is
{prf:ref}`cor-afs-absolutespectrumuniversal`.
:::

*Proof summary.* The first derivation residual of $A$ has a scalar
presentation (Proposition 9.20 and Lemma 9.21 of {cite}`LupiniDerivationLength2026`)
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

The geometric input is proved in
Theorem 4.28 of {cite}`LupiniCartanLength2026`: for a residually
topologically principal groupoid with compact unit space and
$H_b^1(G;\mathbb R)=0$, the unit space has a finite invariant clopen
partition into a compact principal part and finitely many minimal
parts. Every twist then has exact invariant-open restriction sequences,
and every associated reduced algebra has only inner bounded derivations.
The effective-groupoid compact-remainder argument used in
{prf:ref}`prop-afs-preliminary-relative-zero` is
Proposition 4.33 of {cite}`LupiniCartanLength2026`.
The localised slow-function proof and its geometric lemmas are contained
there; we use the resulting comparison here.

:::{prf:corollary} Residual comparison and C*-diagonals, Corollary 6.1 of {cite}`LupiniAFSpectra2026`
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
and all three displayed values occur for standard AF diagonals
(Corollary 4.37 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
The equalities and the low list are the cited residual comparison
({prf:ref}`cor-dlc-five-length-principal-inner-exact`).
A C*-diagonal has principal Weyl groupoid by
Proposition 5.11 of {cite}`Renault2008`, and a principal groupoid is residually
topologically principal. {prf:ref}`ex-afs-car` and {prf:ref}`ex-afs-one`
realise the three low values with standard AF diagonals.
:::

The exactness assertion of the cited geometric theorem concerns
invariant-open restriction sequences; it is not an assertion of
C*-algebra exactness of the minimal reductions. The comparison itself
requires no exactness hypothesis.

(sec-afs-companion-scope)=
### The scope of the AF spectra

For general locally compact Polish groupoids with compact unit space,
the companion proves further cohomological results
(Corollary 7.2 and Theorems 7.12 and 7.14 of {cite}`LupiniCartanLength2026`).
Its split-point realisation of $(\rho,\tau)=(1,\tfrac12+\varepsilon)$ has a
nonopen source map, so it is not étale and cannot be a Weyl groupoid.
It therefore contributes no additional value to the AF or Cartan
spectra in {prf:ref}`thm-la-afs-spectrum` and {prf:ref}`thm-la-afs-general-spectrum`.
The full statements and proofs of these general-groupoid results are
contained in that companion.

(sec-afs-the-general-spectra-and-their-common-residual-reduction)=
### The general spectra and their common residual reduction

:::{prf:theorem} LogicArtificialis, Theorem 1.5 of {cite}`LupiniAFSpectra2026`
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
$V_{\mathsf{AF}}$ (Theorem 1.5 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
{prf:ref}`cor-afs-absolutespectrumuniversal` proves
{eq}`eq-afs-specallabsolute`, and
{prf:ref}`cor-afs-universal-fell-structure` gives the asserted Fell
realisations. For a general Cartan pair, the imported universal
comparison says that every tuple above the first level is constant.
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

has tuple $\mathbf T$ by Theorem 4.2, Table 2 of {cite}`LupiniCartanLength2026`,
and {prf:ref}`prop-afs-lowexclude` excludes that tuple from the
AF class. This proves {eq}`eq-afs-specallcartan`.
:::

*Proof summary.* The absolute equality is {prf:ref}`thm-la-afs-transfer`.
Above the first level every Cartan quintuple is constant, with a positive derivation
length as common value, so {prf:ref}`thm-la-afs-transfer` realises it by a
standard AF pair. At or below the first level, a residual comparison for
residually topologically principal Weyl groupoids
(Theorem 4.28 and Corollary 4.37 of {cite}`LupiniCartanLength2026`), which applies to
every C*-diagonal because its Weyl groupoid is principal, leaves only
$\Delta_5(0)$, $\mathbf H$ and $\Delta_5(1)$, the low values of standard AF pairs.
For arbitrary Cartan pairs the low list of {prf:ref}`thm-la-dlc-comparison`(4)
adds $\mathbf S$, $\mathbf J$ and $\mathbf T$; the first two occur in AF algebras,
and $\mathbf T$ occurs for the reflection crossed product of the interval but, by
{prf:ref}`prop-la-afs-low-exclusion`, in no AF algebra.

:::{prf:theorem} LogicArtificialis, Theorem 5.11 of {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-structural

All algebras below are separable and unital. Put $V=V_{\mathsf{AF}}$ and
$\Delta_k(V)=\{\Delta_k(v):v\in V\}$, and write $\mathbf Z=\Delta_5(0)$. The
dynamical spectra of the algebras, of their Cartan pairs and of their C*-diagonal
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
AF realisation, which is liminal, does not have continuous trace and has a
non-Hausdorff primitive ideal space (Theorem 5.11 of {cite}`LupiniAFSpectra2026`).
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
compact-remainder decomposition of Proposition 4.33 of {cite}`LupiniCartanLength2026`
shows that $\rho=0$ only for compact Weyl groupoids, which excludes $\mathbf H$ and
$\mathbf J$. preliminary algebras are nuclear, so $\rho=d$ for C*-diagonals. The reflection
crossed products realising $\mathbf S$ and $\mathbf T$ are $2$-subhomogeneous and
Fell, the rank-one projections $(1\pm u)/2$ given by the order-two unitary $u$
covering the spectrum. The scattered row is the scattered spectrum of
Theorems 1.1 and 1.2 of {cite}`LupiniScattered2026`. Simple unital algebras have only
inner derivations; a separable unital algebra has automorphism length $0$ exactly
when it has continuous trace ({prf:ref}`thm-la-der-continuous-trace`), which for
a simple unital algebra means that it is a matrix algebra. A Fell algebra has
Hausdorff spectrum exactly when it has continuous trace.

:::{prf:corollary} LogicArtificialis, Corollary 5.12 of {cite}`LupiniAFSpectra2026`
:label: cor-la-afs-structural-subclasses

The scattered row of {prf:ref}`thm-la-afs-structural` remains valid under any
combination of the AF, preliminary, liminal, Fell and $n$-subhomogeneous conditions, for a
fixed $n\geq2$, and the spectrum of the standard AF diagonals in these scattered
classes is $\{\Delta_5(0)\}\cup\Delta_5(O)$. The simple row remains valid in the
simple AF class, also for standard AF pairs, while simple preliminary, liminal, Fell and
subhomogeneous algebras are matrix algebras. The continuous-trace, homogeneous,
commutative and finite-dimensional classes, and their AF subclasses, have spectra
$\{(0,0)\}$ and $\{\Delta_5(0)\}$ (Corollary 5.12 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-afs-resolved-structural`.
:::

*Proof summary.* The witnesses of the scattered row can be chosen scattered,
$2$-subhomogeneous, Fell and AF, with standard AF diagonals, and a matrix summand
fixes the largest dimension of an irreducible representation. A simple preliminary unital
algebra is a matrix algebra, and the remaining classes have continuous trace.

(sec-afs-corridor)=
## The corridor model

This example tests what a terminal calculation on finite pieces says
about their compact wedge. The first global stage is controlled by
the closure gauge; the oscillation quotient norms of the pieces give
a different answer. The block discrepancy is
Proposition A.1 of {cite}`LupiniScattered2026`, where non-termination of the first
stage is also noted. Here we compute the exact first stage and length,
making the gauge obstruction explicit in the AF setting.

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

:::{prf:lemma} Lemma 7.1 of {cite}`LupiniAFSpectra2026`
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

:::{prf:lemma} An explicit block discrepancy, Lemma 7.2 of {cite}`LupiniAFSpectra2026`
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

:::{prf:proposition} Proposition 7.3 of {cite}`LupiniAFSpectra2026`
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
$[-1,1]^{\mathbb N}$ (Exercise 23.11 of {cite}`Kechris1995`). Map $(t_k)_{k\ge1}$ to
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
$\boldsymbol\Pi^0_3$ Polishable subgroup containing the denominator
(Section 4 and Theorem 5.4 of {cite}`LupiniJEMS2026`). Applied inside the first stage,
this gives $s_2^N(X)=N$. The $\boldsymbol\Pi^0_3$-completeness shows that $N$
is neither $F_\sigma$ nor $D(\boldsymbol\Pi^0_2)$ there; in
particular this is an ordinal terminal stage. It also
shows the first stage is larger than $N$. Finally, if $N$ were
$\boldsymbol\Sigma^0_3$ in $X$, its inverse image under the continuous inclusion
$s_1^N(X)\to X$ would be $\boldsymbol\Sigma^0_3$ there, contradicting its
$\boldsymbol\Pi^0_3$-completeness. This excludes the ambient lower alternative.
The thresholds of [](#sec-afs-definitions) therefore give length $2$.
:::

:::{prf:theorem} LogicArtificialis, Theorem 1.7 of {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-corridor

For $m\geq2$ let $K_m$ be the compact countable space with vertices
$v_0,\ldots,v_m$ and $m$ copies $(x_{j,n})_{n\in\mathbb{Z}}$ of $\mathbb{Z}$, with
$x_{j,n}\to v_{j-1}$ as $n\to-\infty$ and $x_{j,n}\to v_j$ as $n\to+\infty$, with
nearest-neighbour edges along each copy, their limiting loops at the vertices, and
one edge from $v_0$ to $v_m$. On the one-point compactification of the disjoint
union of the $K_m$, the uniform closure $X$ of the real incidence gradients and the
space $N$ of gradients have $\ell_{\mathrm{Ph}}(X/N)=2$, and the corresponding
standard AF pair $(A,D)$ has $\ell(A)=(3,3)$ and $\ell(A,D)=\Delta_5(3)$
(Theorem 1.7 of {cite}`LupiniAFSpectra2026`).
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
depending on $m$ (Proposition A.1 of {cite}`LupiniScattered2026`). The first canonical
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

(sec-afs-successorfrac)=
## Successor fractional realisations

We now construct both upper fractional values over each nonzero
countable successor base. The starting point is a compact
zero-dimensional incidence system; we suspend it along
$[0,\omega^\beta]$ and compute the canonical stages of the suspended
cover. An ambient scalar test then singles out the exact value,
excluding the lower alternative allowed by
{prf:ref}`prop-afs-successortest`. Throughout,
$\partial f=f\circ s-f\circ t$ denotes the incidence gradient of
[](#sec-afs-periodic).

The resulting standard diagonal models have separable unital
$2$-subhomogeneous AF ambient algebras.
{prf:ref}`cor-afs-direct-incidence-fell` gives Fell AF
models directly from these compact incidence systems.

(sec-afs-suc-subsec-gaps)=
### Ordinal suspensions and their gap spaces

Fix a separable Banach space $Y$, a closed linear subspace
$X\subseteq Y$ with the inherited norm, and a proper dense Banachable
linear subspace $B\subseteq X$ with its own norm
$\|\cdot\|_B$. No definability hypothesis on $B$ is imposed yet.
Fix a countable ordinal $\beta>0$ and put

$$
 L=[0,\omega^{\beta}],\qquad \Omega=\omega^{\beta},\qquad
 Z=c_0(\Omega,Y),
$$

where $c_0(\Omega,Y)$ is the space of families $d=(d_\xi)_{\xi<\Omega}$
in $Y$ such that $\{\xi:\|d_\xi\|>\epsilon\}$ is finite for every
$\epsilon>0$, with the supremum norm. For $F\in C(L,Y)$ let
$\Delta F=(F(\xi+1)-F(\xi))_{\xi<\Omega}$, and set

$$
 N=N_\beta(B)=\{\Delta F: F\in C(L,Y),\ F(0)=0,\ F(\Omega)\in B\}.
$$ (eq-afs-suc-eq-range)

:::{prf:lemma} Lemma 8.1 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-suc-lem-primitive

For $F\in C(L,Y)$ one has $\Delta F\in Z$. A field $d\in Z$ admits at
most one *normalised primitive*, that is, at most one continuous
$F:L\to Y$ with $F(0)=0$ and $\Delta F=d$. With the norm

$$
 \|\Delta F\|_N=\max\bigl(\|F\|_\infty,\|F(\Omega)\|_B\bigr)
$$

the space $N$ is a separable Banach space whose inclusion into $Z$ is
continuous, with $\|n\|_\infty\le2\|n\|_N$.
:::

:::{prf:proof}
If infinitely many increments had norm at least $\epsilon>0$, their
indices would contain a strictly increasing sequence $\xi_i\nearrow
\zeta$; then $\xi_i+1\nearrow\zeta$ as well, and continuity of $F$ at
$\zeta$ would force $\|F(\xi_i+1)-F(\xi_i)\|\to0$. Hence
$\Delta F\in Z$. Uniqueness of the normalised primitive follows by
transfinite induction. The map $F\mapsto(F,F(\Omega))$ identifies
$N$ with the subspace
of pairs $(F,b)\in C(L,Y)\oplus B$ satisfying $F(0)=0$ and
$F(\Omega)=b$. These conditions are closed because the inclusion
$B\to Y$ is continuous. Thus $N$ is Banach for the displayed norm.
It is separable because $L$ is a countable compact metrizable space
and $Y$ and $B$ are separable. Finally,
$\|\Delta F\|_\infty\le2\|F\|_\infty\le2\|\Delta F\|_N$.
:::

We write $\mathsf H_\delta$ for the gap spaces in this section,
reserving $H_\alpha=s_\alpha^N(P)$ for canonically indexed stages
elsewhere. {prf:ref}`prop-afs-suc-prop-stages` identifies their indices.
We now stratify $Z$ by ordinal skeletons. For $0<\delta\le\beta$ put

$$
 D_\delta=\{0\}\cup L^{(\delta)},
$$

where $L^{(\delta)}$ is the $\delta$-th Cantor–Bendixson derivative of
$L$. Since $\xi>0$ lies in $L^{(\delta)}$ exactly when $\omega^\delta$
divides $\xi$, we have
$D_\delta=\{\omega^\delta\cdot\nu:\omega^\delta\cdot\nu\le\Omega\}$,
and $D_\delta\subseteq D_\eta$ whenever $\eta\le\delta$.

:::{prf:definition} Definition 8.2 of {cite}`LupiniAFSpectra2026`
:label: def-afs-suc-def-gap

A *$\delta$-gap* is a closed order interval
$J=[a,b]$ with $a,b\in D_\delta$ consecutive. It has order type
$[0,\omega^{\delta}]$. The increment coordinates *carried* by
$J$ are those $\xi$ with $a\le\xi<b$; thus every $\xi<\Omega$ is
carried by exactly one $\delta$-gap, and two adjacent gaps share only
the value of a potential at their common endpoint. For $\delta=\beta$
there is exactly one $\beta$-gap, namely $L$ itself. For $\delta=0$ we
use the atomic gaps $[\xi,\xi+1]$.
:::

Because ordinal points are isolated on the right, the closure of a
component of the complement of $D_\delta$ omits its left endpoint;
{prf:ref}`def-afs-suc-def-gap` uses the closed order interval between
consecutive skeleton points instead.

Put $\mathsf H_0=Z$ with $\|\cdot\|_0=\|\cdot\|_\infty$. For
$0<\delta<\beta$ let $\mathsf H_\delta$ be the set of $d\in Z$ such that for
every $\delta$-gap $J=[a,b]$ the field carried by $J$ has a normalised
continuous primitive $P^d_J:J\to Y$, with $P^d_J(a)=0$, and such that
$(\|P^d_J\|_\infty)_J$ is a $c_0$ family, that is,
$\{J:\|P^d_J\|_\infty>\epsilon\}$ is finite for every $\epsilon>0$. Set

$$
 \|d\|_\delta=\max\Bigl(\|d\|_\infty,\ \sup_J\|P^d_J\|_\infty\Bigr).
$$

At the top define

$$
 \mathsf H_\beta=\{\Delta F:F\in C(L,Y),\ F(0)=0,\ F(\Omega)\in X\},
 \qquad \|\Delta F\|_\beta=\|F\|_\infty ,
$$

which is the same as the previous prescription for the unique
$\beta$-gap $L$, up to the factor $2$ coming from
$\|\Delta F\|_\infty\le2\|F\|_\infty$, together with the extra
requirement $F(\Omega)\in X$. We write $P^d_L=F$ in this case.

:::{prf:lemma} Lemma 8.3 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-suc-lem-tower

Each $\mathsf H_\delta$, $0\le\delta\le\beta$, is a separable Banach space
continuously included in $Z$, and $N\subseteq \mathsf H_\delta$ with
$\|n\|_\delta\le2\|n\|_N$. If $0\le\eta<\delta\le\beta$ then
$\mathsf H_\delta\subseteq \mathsf H_\eta$ and

$$
 \|d\|_\eta\le2\|d\|_\delta\qquad(d\in \mathsf H_\delta).
$$ (eq-afs-suc-eq-nesting)
:::

:::{prf:proof}
For $0<\delta<\beta$ the map $d\mapsto(d,(P^d_J)_J)$ identifies
$\mathsf H_\delta$ isometrically with the subspace of
$Z\oplus c_0\text{-}\bigoplus_JC(J,Y)$, normed by the maximum, cut out
by the closed linear conditions $P_J(a)=0$ and
$P_J(\xi+1)-P_J(\xi)=d_\xi$. That subspace is closed, and the ambient
space is separable Banach because each $J$ is a countable compact
metrizable space and there are countably many gaps. At the top,
$\mathsf H_\beta$ is identified with the closed subspace of $C(L,Y)$
consisting of the $F$ with $F(0)=0$ and $F(\Omega)\in X$, using that
$X$ is closed in $Y$. Continuity of the inclusions into $Z$ is the
inequality $\|d\|_\infty\le\|d\|_\delta$, respectively
$\|\Delta F\|_\infty\le2\|F\|_\infty$.

Let $\eta<\delta$. Since $D_\delta\subseteq D_\eta$, the
$\eta$-gap decomposition refines the $\delta$-gap decomposition:
every $\eta$-gap $J'=[a',b']$ is contained in a unique $\delta$-gap
$J=[a,b]$, and then

$$
 P^d_{J'}(\xi)=P^d_J(\xi)-P^d_J(a')\qquad(\xi\in J'),
$$ (eq-afs-suc-eq-restrict)

by uniqueness of normalised primitives. Hence
$\|P^d_{J'}\|_\infty\le\operatorname{osc}(P^d_J|_{J'})\le2\|P^d_J\|_\infty$, which
gives {eq}`eq-afs-suc-eq-nesting` once the $c_0$ condition is checked.
Fix $\epsilon>0$. Only finitely many $\delta$-gaps $J$ satisfy
$\|P^d_J\|_\infty>\epsilon/2$; inside each remaining one, all $\eta$-gaps
$J'$ satisfy $\|P^d_{J'}\|_\infty\le\epsilon$. Inside one of the finitely
many exceptional gaps $J$, suppose infinitely many $\eta$-gaps $J'_k$
satisfy $\operatorname{osc}(P^d_J|_{J'_k})>\epsilon$. Passing to a subsequence we may
assume that the left endpoints $a'_k$ increase to some
$\zeta\in J$; then the right endpoints also increase to $\zeta$, and
$P^d_J$ takes two values differing by more than $\epsilon$ at points
converging to $\zeta$, contradicting continuity at $\zeta$. The same
argument applies verbatim inside the single gap $L$ at the top.

Finally, if $n=\Delta F\in N$, then $P^n_J(\xi)=F(\xi)-F(a)$ for every
$\delta$-gap $J=[a,b]$, so $\|P^n_J\|_\infty\le2\|F\|_\infty$; the
$c_0$ property follows from continuity of $F$ by the oscillation
argument just given, and $\|n\|_\delta\le2\|n\|_N$.
:::

:::{prf:definition} Definition 8.4 of {cite}`LupiniAFSpectra2026`
:label: def-afs-suc-def-pred

For $0<\delta\le\beta$ put

$$
 E_\delta=\begin{cases}
 \mathsf H_{\delta-1},&\delta\text{ a successor},\\
 \bigcap_{0<\eta<\delta}\mathsf H_\eta,&\delta\text{ a nonzero limit},
 \end{cases}
$$

with the projective Fréchet topology given by the seminorms
$\|\cdot\|_\eta$, $\eta<\delta$, in the second case.
:::

In the limit case $E_\delta$ is the diagonal of a countable product of
separable Banach spaces, hence a separable Fréchet space; in the
successor case it is a separable Banach space. In both cases
$N\subseteq \mathsf H_\delta\subseteq E_\delta$ with continuous inclusions.
The aim of the next three subsections is the identity

$$
 s_1^N(E_\delta)=\mathsf H_\delta\qquad(0<\delta\le\beta).
$$ (eq-afs-suc-eq-stagestep)

(sec-afs-density)=
### Density

:::{prf:lemma} Lemma 8.5 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-suc-lem-dense

For every $\delta$ with $0\le\delta\le\beta$ the subspace $N$ is dense
in $\mathsf H_\delta$ for $\|\cdot\|_\delta$.
:::

:::{prf:proof}
First suppose $0\le\delta<\beta$ and let $d\in \mathsf H_\delta$; for $\delta=0$ all
gaps are atomic, $\|P^d_J\|_\infty=\|d_\xi\|$ for $J=[\xi,\xi+1]$, and
the truncation below is a truncation of a $c_0$ family. Given $\epsilon>0$, let $J_1,\dots,J_m$ be the finitely many
$\delta$-gaps with $\|P^d_{J_i}\|_\infty>\epsilon$ and let $d'$ be the
field agreeing with $d$ on the coordinates carried by
$J_1\cup\dots\cup J_m$ and vanishing elsewhere. Then
$\|d-d'\|_\delta\le2\epsilon$. Concatenating the finitely many local
primitives in their ordinal order, and leaving the potential constant
on the coordinates not carried by the $J_i$, produces a continuous
$G:L\to Y$ with $G(0)=0$ and $\Delta G=d'$; put $u=G(\Omega)$.

Because $\delta<\beta$ there are infinitely many $\delta$-gaps, so we
may choose $M$ of them disjoint from $J_1,\dots,J_m$ and put the
increment $-u/M$ on one atomic edge of each. The resulting correction
$c$ satisfies $\|c\|_\delta=\|u\|/M$, and $d'+c$ has a continuous
normalised primitive with endpoint $0\in B$, so $d'+c\in N$. Letting
$\epsilon\to0$ and $M\to\infty$ proves density.

At the top let $d=\Delta F\in \mathsf H_\beta$ with $x=F(\Omega)\in X$, and let
$b\in B$ with $\|b-x\|<\epsilon$. Since $\{0\}$ is clopen in $L$, the
function equal to $0$ at $0$ and to $b-x$ on $(0,\Omega]$ is
continuous; adding it to $F$ gives $F'\in C(L,Y)$ with $F'(0)=0$,
$F'(\Omega)=b\in B$ and $\|F'-F\|_\infty=\|b-x\|<\epsilon$. Hence
$\Delta F'\in N$ and $\|\Delta F'-d\|_\beta<\epsilon$.
:::

(sec-afs-the-two-intrinsic-ball-estimates)=
### The two intrinsic-ball estimates

Write

$$
 C_\delta=\overline{B_N}^{\,E_\delta},\qquad
 V_\delta=\bigcup_{t>0}tC_\delta,\qquad
 p_\delta=\text{the gauge of }C_\delta,
$$

as in {prf:ref}`lem-afs-suc-lem-completion` applied to $E=E_\delta$.
Here the subscript $\delta$ is the gap rank of $E_\delta$; the
canonical stage indices are assigned below by $\operatorname{ind}$.

:::{prf:lemma} Predecessor continuity of partial primitives, Lemma 8.6 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-suc-lem-partial

Let $0<\delta\le\beta$, let $J=[a,b]$ be a $\delta$-gap and let
$a\le\xi<b$. Then there are $\eta<\delta$ and $c<\infty$ such that

$$
 \|P^d_J(\xi)\|\le c\,\|d\|_\eta\qquad(d\in \mathsf H_\delta).
$$
:::

:::{prf:proof}
Suppose first that $\delta=\eta+1$. The $\eta$-gaps contained in $J$
are $J_k=[a+\omega^\eta k,a+\omega^\eta(k+1)]$, $k<\omega$; choose $k$
with $\xi\in J_k$. By {eq}`eq-afs-suc-eq-restrict`,

$$
 P^d_J(\xi)=\sum_{j<k}P^d_{J_j}(a+\omega^\eta(j+1))+P^d_{J_k}(\xi),
$$

and each of the $k+1$ summands has norm at most
$\sup_{J'}\|P^d_{J'}\|_\infty\le\|d\|_\eta$. Take $c=k+1$.

If $\delta$ is a limit, write $\xi=a+\zeta$ with $\zeta<\omega^\delta$.
Then $\zeta<\omega^\eta$ for some $\eta<\delta$, so $\xi$ belongs to
the $\eta$-gap $J'=[a,a+\omega^\eta]\subseteq J$, and
$P^d_J(\xi)=P^d_{J'}(\xi)$ by {eq}`eq-afs-suc-eq-restrict`. Hence
$\|P^d_J(\xi)\|\le\|d\|_\eta$ and $c=1$ works. The case $J=L$,
$a=0$, $b=\Omega$ at the top is covered by the same two computations.
:::

:::{prf:proposition} Gauge estimates, Proposition 8.7 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-suc-prop-gauge

Let $0<\delta\le\beta$. Then $\mathsf H_\delta\subseteq V_\delta$, and

$$
 \tfrac12\|d\|_\delta\le p_\delta(d)\le\|d\|_\delta
 \qquad(d\in \mathsf H_\delta).
$$ (eq-afs-suc-eq-gauge)
:::

:::{prf:proof}
*Upper estimate.* Fix $d\in \mathsf H_\delta$ with $\|d\|_\delta=1$ and a
basic neighbourhood of $0$ in $E_\delta$. If $\delta$ is a successor
this neighbourhood is controlled by $\|\cdot\|_{\delta-1}$; if $\delta$
is a limit, choose $\eta<\delta$ at least as large as the finitely many
ranks occurring in it, which by {eq}`eq-afs-suc-eq-nesting` controls those
ranks up to the factor $2$. So it suffices to produce, for every
$\eta<\delta$ and $\rho>0$, an element $e\in N$ with
$\|e\|_N\le1$ and $\|d-e\|_\eta<\rho$.

If $\delta<\beta$, let $J_1,\dots,J_m$ be the finitely many
$\delta$-gaps with $\|P^d_{J_i}\|_\infty>\rho/4$ and discard the
coordinates carried by the other $\delta$-gaps; by
{eq}`eq-afs-suc-eq-restrict` and {eq}`eq-afs-suc-eq-nesting` the discarded part
has $\|\cdot\|_\eta$-norm at most $\rho/2$. If $\delta=\beta$ there is
only the gap $L$ and nothing is discarded.

Fix a retained gap $J=[a,b]$. Since $P^d_J$ is continuous at $b$ there
is $c_0<b$ with $\operatorname{osc}(P^d_J|_{[c_0,b]})<\rho/4$; since $\eta<\delta$,
the set $D_\eta\cap J$ is cofinal in $b$, so we may choose
$c\in D_\eta\cap(c_0,b)$. Put $u_J=P^d_J(c)$. Keep the increments of
$d$ carried by $[a,c)$, delete those carried by $[c,b)$, and instead
choose $M$ distinct $\eta$-gaps contained in $[c,b)$ — there are
infinitely many, since $D_\eta\cap J$ is cofinal in $b$ — and place
the increment $-u_J/M$ on one atomic edge of each. For $\eta=0$ this
just means choosing $M$ distinct atomic edges.

Call the resulting field $e_J$. Its normalised primitive on $J$ agrees
with $P^d_J$ on $[a,c]$, then decreases through the points
$(1-k/M)u_J$ and equals $0$ from the last correction onwards; it is
continuous, vanishes at $a$ and at $b$, and has supremum norm at most
$\|P^d_J\|_\infty\le1$. The deleted tail contributes at most
$\rho/4$ to $\|\cdot\|_\eta$, because every $\eta$-gap contained in
$[c,b)$ has normalised primitive a difference of two values of $P^d_J$
on $[c,b]$, and the corresponding increments are also bounded by the
same oscillation; the correction contributes at most
$\|u_J\|/M\le1/M$. Choosing $M>4/\rho$ we get
$\|(d-e_J)|_J\|_\eta\le\rho/4+1/M<\rho/2$ for every retained gap.

Let $e$ be the field which equals $e_{J_i}$ on the coordinates carried
by $J_i$, $i\le m$, and vanishes elsewhere. Since every $\eta$-gap is
contained in a single $\delta$-gap, $\|d-e\|_\eta<\rho$. The local
primitives vanish at both endpoints of the retained gaps, and there
are finitely many of them, so setting the potential equal to $0$
outside them yields a continuous $G:L\to Y$ with $G(0)=0$,
$G(\Omega)=0\in B$ and $\Delta G=e$. Hence $e\in N$ and

$$
 \|e\|_N=\max\bigl(\|G\|_\infty,0\bigr)
 \le\sup_i\|P^d_{J_i}\|_\infty\le\|d\|_\delta=1 ,
$$

as required by {eq}`eq-afs-suc-eq-gauge`. Letting $\rho\to0$ shows $d\in C_\delta$, so
$d\in V_\delta$ and $p_\delta(d)\le\|d\|_\delta$. Note that only
finitely many seminorms are controlled at a time, as required by
the projective topology.

*Lower estimate.* Let $d\in \mathsf H_\delta$ and $t>p_\delta(d)$, and
choose $e_i\in tB_N$ with $e_i\to d$ in $E_\delta$. Let $F_i$ be the
normalised primitive of $e_i$, so $\|F_i\|_\infty\le t$. Fix a
$\delta$-gap $J=[a,b]$ and $a\le\xi<b$. By
{prf:ref}`lem-afs-suc-lem-partial`, applied to $d-e_i\in \mathsf H_\delta$, the map
$d'\mapsto P^{d'}_J(\xi)$ is $\|\cdot\|_\eta$-continuous on $\mathsf H_\delta$
for a suitable $\eta<\delta$; since $\|d-e_i\|_\eta\to0$ and
$P^{e_i}_J(\xi)=F_i(\xi)-F_i(a)$, we get

$$
 P^d_J(\xi)=\lim_i\bigl(F_i(\xi)-F_i(a)\bigr),\qquad
 \|P^d_J(\xi)\|\le2t .
$$

Continuity of $P^d_J$ extends the bound to $\xi=b$. Also
$\|d_\xi\|=\lim_i\|(e_i)_\xi\|\le2t$ since convergence in $E_\delta$
implies coordinatewise convergence. Hence $\|d\|_\delta\le2t$. At the
top one may use $F_i(0)=0$ to get the better bound $t$; the bound $2t$
suffices. Taking the infimum over $t$ gives the lower estimate.
:::

:::{prf:proposition} Canonical stages of the suspension, Proposition 8.8 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-suc-prop-canonical

For every $\delta$ with $0<\delta\le\beta$,

$$
 s_1^N(E_\delta)=\mathsf H_\delta ,
$$

with canonical topology the Banach topology of $\mathsf H_\delta$.
:::

:::{prf:proof}
Apply {prf:ref}`cor-afs-suc-cor-sandwich` with $E=E_\delta$ and
$H=\mathsf H_\delta$. Hypothesis (a) is {prf:ref}`lem-afs-suc-lem-dense`, and
hypothesis (b) is {prf:ref}`prop-afs-suc-prop-gauge`.
:::

(sec-afs-strictness-and-the-transfinite-bookkeeping)=
### Strictness and the transfinite bookkeeping

:::{prf:proposition} Strictness, Proposition 8.9 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-suc-prop-strict

Assume $Y\ne0$. Then $\mathsf H_\delta\subsetneq E_\delta$ for every
$\delta$ with $0<\delta\le\beta$.
:::

:::{prf:proof}
Fix $v\in Y$, $v\ne0$, and a $\delta$-gap $J=[a,b]$; at the top,
$J=L$.

First suppose $\delta=\eta+1$, and let $J_n$, $n<\omega$, be the
$\eta$-gaps contained in $J$, in their ordinal order. Let $d$ carry
the increment $v/(n+1)$ on the first atomic edge of $J_n$ and $0$
elsewhere. If $\eta'\le\eta$, every $\eta'$-gap carries at most one
nonzero increment of $d$, so its normalised primitive has norm at most
$\|v\|/(n+1)$ for the relevant $n$; these form a $c_0$ family, so
$d\in \mathsf H_{\eta'}$ and in particular $d\in E_\delta=\mathsf H_\eta$. On the
other hand, a normalised primitive of $d$ on $J$ would take the value
$v\sum_{m<n}(m+1)^{-1}$ at the left endpoint of $J_n$, which is
unbounded. So $d\notin \mathsf H_\delta$.

Now suppose $\delta$ is a nonzero limit. Choose a strictly increasing
cofinal sequence $0=\eta_0<\eta_1<\cdots<\delta$. Since
$J=[a,a+\omega^\delta]$, put

$$
 a_0=a,\qquad a_n=a+\omega^{\eta_n}\quad(n\ge1).
$$

Then $a_n\in D_{\eta_n}$ and $a_n\nearrow b$. Moreover
$[a_n,a_{n+1})$ contains infinitely many consecutive
$\eta_n$-gaps, namely those with endpoints
$a_n+\omega^{\eta_n}k$ and $a_n+\omega^{\eta_n}(k+1)$ for $k<\omega$;
they lie below $a_{n+1}$ because
$\eta_n+1\leq\eta_{n+1}$.
Choose an integer $K_n\ge2^n\|v\|$ and select $2K_n$ of those gaps. In
$[a_n,a_{n+1})$ place the increment $v/K_n$ on one atomic edge of each
of the first $K_n$ selected $\eta_n$-gaps, and $-v/K_n$ on one atomic
edge of each of the last $K_n$. Let $d$ be the resulting field, the
$n$-th *pulse* being the part carried by $[a_n,a_{n+1})$.

Fix $\eta<\delta$ and choose $n_0$ with $\eta\le\eta_n$ for
$n\ge n_0$. For $n\ge n_0$ every $\eta$-gap is contained in an
$\eta_n$-gap, and each $\eta_n$-gap used carries a single increment of
norm $\|v\|/K_n\le2^{-n}$; so the $n$-th pulse produces at most $2K_n$
$\eta$-gaps with nonzero primitive, all of norm at most $2^{-n}$. The
finitely many pulses with $n<n_0$ have finite support and hence affect
finitely many $\eta$-gaps, with primitives of norm at most $\|v\|$.
Therefore $(\|P^d_{J'}\|_\infty)_{J'}$ is a bounded $c_0$ family and
$d\in \mathsf H_\eta$. As $\eta<\delta$ was arbitrary, $d\in E_\delta$.

Finally, the partial sums of $d$ define a function on $[a,b)$ which
vanishes at every $a_n$ and attains $v$ at a point of every
$[a_n,a_{n+1})$. Any normalised primitive of $d$ on $J$ restricts to
this function, hence has no limit at $b$ and is not continuous. So
$d\notin \mathsf H_\delta$.
:::

Define

$$
 \operatorname{ind}(\delta)=\begin{cases}\delta,&\delta<\omega,\\
 \delta+1,&\delta\ge\omega,\end{cases}
$$

and for $0\le\gamma\le \operatorname{ind}(\beta)$ put

$$
 Q_\gamma=\bigcap\{\mathsf H_\delta:0<\delta\le\beta,\ \operatorname{ind}(\delta)\le\gamma\},
$$

with the projective topology; the empty intersection is $Z$. Note that
$\operatorname{ind}$ is a bijection from $\{\delta:0<\delta\le\beta\}$ onto an initial
segment of the nonzero countable successor ordinals, and that
$\operatorname{ind}$ never
takes a limit value.

:::{prf:proposition} Transfinite bookkeeping, Proposition 8.10 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-suc-prop-stages

For every $\gamma\le \operatorname{ind}(\beta)$ one has $s_\gamma^N(Z)=Q_\gamma$, as
canonically topologized spaces. In particular

$$
 s^N_{\operatorname{ind}(\beta)}(Z)=\mathsf H_\beta .
$$ (eq-afs-suc-eq-terminal)
:::

:::{prf:proof}
We argue by transfinite induction on $\gamma$. For $\gamma=0$ we
must show that
$N$ is dense in $Z$, which is {prf:ref}`lem-afs-suc-lem-dense` with
$\delta=0$; thus $s_0^N(Z)=\overline{N}^Z=Z=Q_0$.

Let $\gamma$ be a nonzero limit. No $\delta$ has
$\operatorname{ind}(\delta)=\gamma$, so
$Q_\gamma=\bigcap_{\xi<\gamma}Q_\xi$ with the projective topology,
which is the definition of the limit Solecki stage.

Let $\gamma+1\le \operatorname{ind}(\beta)$. There is exactly one $\delta$ with
$0<\delta\le\beta$ and $\operatorname{ind}(\delta)=\gamma+1$: namely $\delta=\gamma+1$
if $\gamma+1<\omega$, and $\delta=\gamma$ if $\gamma+1\ge\omega$ (then
$\gamma\ge\omega$, and $\gamma\le\beta$ because
$\gamma+1\le \operatorname{ind}(\beta)=\beta+1$). In the first case
$Q_\gamma=\mathsf H_{\delta-1}=E_\delta$ if $\delta>1$ and $Q_0=Z=\mathsf H_0=E_1$ if
$\delta=1$. In the second case, if $\delta$ is a successor then
$Q_\gamma=\mathsf H_{\delta-1}=E_\delta$, since
$\operatorname{ind}(\delta-1)=\gamma$ when
$\delta-1\ge\omega$ and $\operatorname{ind}(\eta)<\omega\le\gamma$ for finite $\eta$;
if $\delta$ is a limit then $\operatorname{ind}(\eta)\le\gamma=\delta$ exactly for
$0<\eta<\delta$, so $Q_\gamma=\bigcap_{0<\eta<\delta}\mathsf H_\eta=E_\delta$.
In all cases, by the inductive hypothesis and
{prf:ref}`prop-afs-suc-prop-canonical`,

$$
 s^N_{\gamma+1}(Z)=s_1^N\bigl(s^N_\gamma(Z)\bigr)
 =s_1^N(E_\delta)=\mathsf H_\delta=Q_\gamma\cap \mathsf H_\delta=Q_{\gamma+1}.
$$

For $\gamma=\operatorname{ind}(\beta)$ all ranks $0<\delta\le\beta$ are activated, and
$\mathsf H_\beta\subseteq \mathsf H_\delta$ for every such $\delta$ by
{prf:ref}`lem-afs-suc-lem-tower`, so $Q_{\operatorname{ind}(\beta)}=\mathsf H_\beta$.
:::

:::{prf:lemma} Endpoint product decomposition, Lemma 8.11 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-suc-lem-endpoint

The endpoint map $q:\mathsf H_\beta\to X$, $q(\Delta F)=F(\Omega)$, is a
surjective bounded linear map with a bounded linear section, and
$q^{-1}(B)=N$. Consequently

$$
 (\mathsf H_\beta,N)\ \cong\ (\ker q\times X,\ \ker q\times B)
$$

as pairs consisting of a separable Banach space and a Banachable
subspace with its intrinsic topology.
:::

:::{prf:proof}
For $x\in X$ let $F_x$ be $0$ at $0$ and $x$ on $(0,\Omega]$; this is
continuous because $\{0\}$ is clopen in $L$, and
$\|\Delta F_x\|_\beta=\|x\|$. Then $x\mapsto\Delta F_x$ is a bounded
linear section of $q$, and $\mathsf H_\beta=\ker q\oplus\{\Delta F_x:x\in X\}$
topologically. By {eq}`eq-afs-suc-eq-range`, $q^{-1}(B)=N$; the intrinsic
norm on $N$ is equivalent to the product norm under this decomposition.
Indeed, let $C_B$ be the norm of the continuous inclusion $B\to X$,
put $x=F(\Omega)$, and write $F=(F-F_x)+F_x$. Then

$$
 \|F-F_x\|_\infty\leq \|F\|_\infty+C_B\|x\|_B,
 \qquad
 \|F\|_\infty\leq \|F-F_x\|_\infty+C_B\|x\|_B.
$$

Together with the common coordinate $\|x\|_B$, these inequalities show
that $\max(\|F\|_\infty,\|x\|_B)$ and
$\max(\|F-F_x\|_\infty,\|x\|_B)$ define the same Banach topology.
:::

(sec-afs-the-ambient-scalar-test-and-the-exact-value)=
### The ambient scalar test and the exact value

Let $\Delta_\infty(L)\subseteq c_0(\Omega,\mathbb R)$ denote the scalar
continuous-primitive range

$$
 \Delta_\infty(L)=\{\Delta g:g\in C(L,\mathbb R),\ g(0)=0\},
$$

with unrestricted endpoint.

:::{prf:lemma} Scalar section, Lemma 8.12 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-suc-lem-scalar

Let $u\in B$, $u\ne0$, and let
$J_u:c_0(\Omega,\mathbb R)\to Z$ be the continuous linear map
$(J_ua)_\xi=a_\xi u$. Then

$$
 J_u^{-1}\bigl(N_\beta(B)\bigr)=\Delta_\infty(L).
$$ (eq-afs-suc-eq-scalar)
:::

:::{prf:proof}
If $a=\Delta g$ with $g\in C(L,\mathbb R)$ and $g(0)=0$, then
$F=gu\in C(L,Y)$ satisfies $F(0)=0$, $\Delta F=J_ua$ and
$F(\Omega)=g(\Omega)u\in B$, because $B$ is a linear subspace
containing $u$. Conversely suppose $J_ua=\Delta F$ with
$F\in C(L,Y)$, $F(0)=0$, $F(\Omega)\in B$. Choose a continuous linear
functional $\varphi$ on $Y$ with $\varphi(u)=1$ and put
$g=\varphi\circ F$. Then $g\in C(L,\mathbb R)$, $g(0)=0$ and
$\Delta g=\varphi(J_ua)=a$.
:::

:::{prf:proposition} The exact phantom length, Proposition 8.13 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-suc-prop-length

Write $\beta=1+\gamma$, so that $\gamma=\beta-1$ for finite $\beta>0$
and $\gamma=\beta$ for infinite $\beta$, and set
$\sigma=\operatorname{ind}(\beta)$, a
countable successor ordinal with $1+\sigma=\beta+1$. Note that
$B\ne0$, since $B$ is dense and proper in $X$.

- (i) If $B$ is $F_\sigma$ in $X$, then
  $\ell_{\mathrm{Ph}}\bigl(Z/N_\beta(B)\bigr)=\sigma+\tfrac12$.
- (ii) If $B$ is $D(\boldsymbol\Pi^0_2)$ but not $F_\sigma$ in $X$, then
  $\ell_{\mathrm{Ph}}\bigl(Z/N_\beta(B)\bigr)=\sigma+\tfrac12+\varepsilon$.
:::

:::{prf:proof}
By {prf:ref}`lem-afs-suc-lem-dense`, $N$ is dense in $Z$, so $Z$ is the
uniform closure $P$ of $N$ and $\mathsf H_0=Z$; all Solecki stages below are
computed in this ambient space. By
{prf:ref}`prop-afs-suc-prop-stages`, $s^N_\sigma(Z)=\mathsf H_\beta$, and by
{prf:ref}`lem-afs-suc-lem-endpoint` the pair $(\mathsf H_\beta,N)$ is a product of
$(X,B)$ with the identical pair $(\ker q,\ker q)$. Hence $N$ has in
$\mathsf H_\beta$ exactly the complexity that $B$ has in $X$, and
$N\ne \mathsf H_\beta$ because $B\ne X$.

(i) Since $B$ is $F_\sigma$ and proper in $X$, the subspace $N$ is
$F_\sigma$ and proper in $\mathsf H_\beta$. By {prf:ref}`lem-afs-fsigmatest`,
$\overline{B_N}^{\mathsf H_\beta}\subseteq N$, so $s^N_{\sigma+1}(Z)=N$ by
{prf:ref}`lem-afs-suc-lem-completion`, while $s^N_\sigma(Z)=\mathsf H_\beta\ne N$. Thus the
cover $Z/N$ has Solecki rank exactly $\sigma+1$, and
{prf:ref}`prop-afs-successortest` applies: the value is
$\sigma+\tfrac12-\varepsilon$ if $N\in\boldsymbol\Sigma^0_{1+\sigma+1}(Z)$ and
$\sigma+\tfrac12$ otherwise.

We exclude the first alternative. Pick $u\in B$, $u\ne0$. By
{prf:ref}`thm-afs-transfinite-summation`(2) the scalar range $\Delta_\infty(L)$ is
$\boldsymbol\Pi^0_{1+\gamma+2}$ and not $\boldsymbol\Sigma^0_{1+\gamma+2}$ in
$c_0(\Omega,\mathbb R)$. This conclusion uses the companion's separate
terminal hardness argument: a continuous convergent-series reduction
shows that the terminal denominator is $\boldsymbol\Pi^0_3$-hard, hence not
$D(\boldsymbol\Pi^0_2)$, before Amended Theorem 6.1(2a) is applied.
Ordinal arithmetic gives

$$
 1+\gamma+2=1+\operatorname{ind}(\beta)+1=1+\sigma+1
$$

both for finite and for infinite $\beta$. If $N$ were
$\boldsymbol\Sigma^0_{1+\sigma+1}$ in $Z$, then by {prf:ref}`lem-afs-suc-lem-scalar` and
continuity of $J_u$ the set $\Delta_\infty(L)=J_u^{-1}(N)$ would be
$\boldsymbol\Sigma^0_{1+\gamma+2}$, a contradiction. Hence
$\ell_{\mathrm{Ph}}(Z/N)=\sigma+\tfrac12$.

(ii) Here $N$ is $D(\boldsymbol\Pi^0_2)$ but not $F_\sigma$ in
$\mathsf H_\beta=s^N_\sigma(Z)$. That complexity makes the next Solecki stage
equal to $N$, as in the proof of {prf:ref}`prop-afs-limittest`,
while $N\ne \mathsf H_\beta$; so again $Z/N$ has Solecki rank exactly
$\sigma+1$. The last assertion of {prf:ref}`prop-afs-successortest`
now gives $\ell_{\mathrm{Ph}}(Z/N)=\sigma+\tfrac12+\varepsilon$.
:::

:::{prf:remark}
:label: rem-afs-suc-rem-lower

The proof of (i) is also an obstruction. For every nonzero $B$ the
suspension $N_\beta(B)$ contains the scalar section
{eq}`eq-afs-suc-eq-scalar`, so it can never realise the lower fractional
value $\sigma+\tfrac12-\varepsilon$ at its terminal stage.
:::

(sec-afs-realization-by-compact-zero-dimensional-incidence-systems)=
### Realization by compact zero-dimensional incidence systems

Let $(K,\mathcal E,s,t)$ be a compact incidence system with $K$ and
$\mathcal E$ compact metrizable and zero-dimensional, and set

$$
 Y=C(\mathcal E,\mathbb R),\qquad B=\partial C(K,\mathbb R),\qquad X=\overline{B}^{\,Y},
$$

where $B$ carries its intrinsic quotient norm
$\|\partial f\|_B=\operatorname{dist}(f,\ker\partial)$. Fix $\beta>0$ countable and define the
compact quotient

$$
 K_\beta=\bigl(K\sqcup(\mathcal E\times L)\bigr)/{\sim},\qquad
 (e,0)\sim s(e),\quad (e,\Omega)\sim t(e),
$$

together with

$$
 S_\beta=\{(\xi,\xi):\xi\le\Omega\}\cup\{(\xi,\xi+1):\xi<\Omega\}
 \subseteq L\times L,\qquad
 \mathcal E_\beta=\mathcal E\times S_\beta ,
$$

and the incidence maps
$s_\beta(e,(\xi,\xi'))=[e,\xi]$, $t_\beta(e,(\xi,\xi'))=[e,\xi']$.
Thus loop edges $(e,(\xi,\xi))$ have both endpoints equal to
$[e,\xi]$, and the edge $(e,(\xi,\xi+1))$ joins $[e,\xi]$ to
$[e,\xi+1]$.

:::{prf:lemma} Lemma 8.15 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-suc-lem-zerodim

$K_\beta$ and $\mathcal E_\beta$ are compact metrizable and
zero-dimensional, and $(K_\beta,\mathcal E_\beta,s_\beta,t_\beta)$ is a
compact incidence system.
:::

:::{prf:proof}
The relation $\sim$ is the equivalence relation induced on the compact
metrizable space $M=K\sqcup(\mathcal E\times L)$ by the continuous map
$\phi$ defined on the compact subset
$A=K\sqcup(\mathcal E\times\{0,\Omega\})$ by $\phi=\mathrm{id}$ on $K$,
$\phi(e,0)=s(e)$ and $\phi(e,\Omega)=t(e)$; explicitly it is
$\{(x,x):x\in M\}\cup\{(x,y)\in A\times A:\phi(x)=\phi(y)\}$, a closed
subset
of $M\times M$. Hence $K_\beta$ is compact metrizable.

For zero-dimensionality we exhibit a separating family of clopen sets.
If $0<\xi<\Omega$ and $\zeta<\xi$, the interval $(\zeta,\xi]$ is
clopen in $L$ and disjoint from $\{0\}$ and from $\{\Omega\}$; so for
$U\subseteq\mathcal E$ clopen the set $U\times(\zeta,\xi]$ is a
saturated clopen subset of $M$ and its image in $K_\beta$ is clopen.
These sets separate any two distinct points $[e,\xi]$, $[e',\xi']$
with $0<\xi,\xi'<\Omega$, and separate any such point from any point
of $K$. If $U\subseteq K$ is clopen, then

$$
 U\ \sqcup\ \bigl(s^{-1}(U)\times\{0\}\bigr)
 \ \cup\ \bigl(t^{-1}(U)\times(0,\Omega]\bigr)
$$

is clopen in $M$ ($\{0\}$ is clopen in $L$) and saturated, so its image
is clopen in $K_\beta$; since $K$ is zero-dimensional, these images
separate distinct points of $K$. So $K_\beta$ is zero-dimensional.

$S_\beta$ is closed in $L\times L$: if $(\xi_i,\xi_i+1)\to(a,b)$ with
the $\xi_i$ not eventually equal to $a$, then $\xi_i\nearrow a$, hence
$\xi_i+1\nearrow a$ and $b=a$. Every point $(\xi,\xi+1)$ is isolated in
$S_\beta$, as one sees by intersecting $S_\beta$ with
$(\zeta,\xi]\times(\xi,\xi+1]$ for $\xi>0$ and $\zeta<\xi$;
for $\xi=0$ use $\{0\}\times\{1\}$. Hence $S_\beta$ is
a compact zero-dimensional metrizable space, and so is
$\mathcal E_\beta$. Finally $s_\beta$ and $t_\beta$ are continuous.
:::

:::{prf:lemma} Transport of the pair, Lemma 8.16 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-suc-lem-range

Write $N_\beta=\partial C(K_\beta,\mathbb R)\subseteq C(\mathcal E_\beta,\mathbb R)$.
Then the restriction map
$g\mapsto\bigl(g(\cdot,(\xi,\xi+1))\bigr)_{\xi<\Omega}$ is an isometric
isomorphism from the space of continuous fields on $\mathcal E_\beta$
vanishing on all loop edges onto $Z=c_0(\Omega,Y)$, and it carries
$N_\beta$ onto $N_\beta(B)$. Moreover it carries the intrinsic norm
$\|\partial F\|_{N_\beta}=\operatorname{dist}(F,\ker\partial)$ to a norm equivalent to
$\|\cdot\|_N$, within the factor $2$ in both directions. In
particular $(C(\mathcal E_\beta,\mathbb R),N_\beta)$ and $(Z,N_\beta(B))$ have
the same canonical stages, intrinsic topologies and ambient
pointclasses.
:::

:::{prf:proof}
Let $g$ be continuous on $\mathcal E_\beta$ and vanish on the loops.
If infinitely many $\xi$ had $\|g(\cdot,(\xi,\xi+1))\|_\infty>\epsilon$,
compactness would provide a cluster point of the corresponding edges;
by the proof of {prf:ref}`lem-afs-suc-lem-zerodim` any cluster point of
infinitely many distinct successor pairs is diagonal, so $g$ would
have absolute value at least $\epsilon$ at a loop edge. Hence the
restriction map lands in $Z$, and it is isometric and onto because
successor pairs are isolated in $S_\beta$ and a $c_0$ family extends
by $0$ to a continuous field.

Let $F\in C(K_\beta,\mathbb R)$ and $f=F|_K$. Put

$$
 P(e,\xi)=f(s(e))-F([e,\xi])\qquad(e\in\mathcal E,\ \xi\in L).
$$

Then $P$ is continuous on $\mathcal E\times L$, hence defines a
continuous map $L\to Y$; moreover, $P(\cdot,0)=0$ and
$P(\cdot,\Omega)=f\circ s-f\circ t=\partial f\in B$. Since $\partial F$ vanishes
on loops and

$$
 \partial F\bigl(e,(\xi,\xi+1)\bigr)=F([e,\xi])-F([e,\xi+1])
 =P(e,\xi+1)-P(e,\xi),
$$

the field $\partial F$ corresponds to $\Delta P\in N_\beta(B)$. Conversely,
given $P\in C(L,Y)$ with $P(\cdot,0)=0$ and $P(\cdot,\Omega)=\partial f$
for some $f\in C(K,\mathbb R)$, the formula
$F([e,\xi])=f(s(e))-P(e,\xi)$ is compatible with both endpoint
identifications and descends to a continuous $F$ on $K_\beta$ with
$\partial F$ corresponding to $\Delta P$. Hence $N_\beta$ corresponds to
$N_\beta(B)$.

For the norms, note that $\ker\partial$ on $C(K_\beta,\mathbb R)$ consists exactly
of the functions induced by some $i\in\ker\partial\subseteq C(K,\mathbb R)$ and
constant along each ordinal fibre; so $P$ depends only on $\partial F$.
Given $F$ we get
$\|P\|_\infty\le\|f\|_\infty+\|F\|_\infty\le2\|F\|_\infty$ and
$\|P(\cdot,\Omega)\|_B=\operatorname{dist}(f,\ker\partial)\le\|F\|_\infty$, whence
$\|\Delta P\|_N\le2\operatorname{dist}(F,\ker\partial)$ after minimising over
representatives. Conversely, given $\epsilon>0$ choose $f$ representing
its class modulo $\ker\partial$ with
$\|f\|_\infty\le\|P(\cdot,\Omega)\|_B+\epsilon$; the associated $F$
satisfies $\|F\|_\infty\le\|f\|_\infty+\|P\|_\infty$, so
$\operatorname{dist}(F,\ker\partial)\le\|P\|_\infty+\|P(\cdot,\Omega)\|_B+\epsilon
\le2\|\Delta P\|_N+\epsilon$. Thus the identification is an
isomorphism of Banach covers.
:::

We now specify the two base systems. Their only external dynamical input
is the bounded-cocycle form of Gottschalk–Hedlund
(Theorem 1.1 of {cite}`Renault2012`); the descriptive-set-theoretic
calculations are included below.

:::{prf:proposition} The two bases, Proposition 8.17 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-suc-prop-bases

There are compact metrizable zero-dimensional incidence systems
$(K,\mathcal E,s,t)$ with $Y=C(\mathcal E,\mathbb R)$,
$B=\partial C(K,\mathbb R)$ and $X=\overline{B}^{\,Y}$ such that, respectively,

- (i) $B$ is a proper dense $F_\sigma$ subspace of $X$;
- (ii) $B$ is a proper dense subspace of $X$ which is $D(\boldsymbol\Pi^0_2)$ but
  not $F_\sigma$ in $X$.
:::

:::{prf:proof}
For (i), let $K=\mathcal E$ be the $2$-adic integers, set
$s=\mathrm{id}$, and let $t=T$ be translation by a topological
generator.
Fix $x_0\in K$. By Gottschalk–Hedlund
(Theorem 1.1 of {cite}`Renault2012`),

$$
 B=\bigcup_{M\in\mathbb N}\bigcap_{n\geq1}
 \left\{g\in Y:\left|\sum_{j=0}^{n-1}g(T^jx_0)\right|\leq M\right\}.
$$

Each set in braces is closed in $Y$, so $B$ is $F_\sigma$. It is not closed: the real parts $f_m$ of the characters of order $2^m$
have $\operatorname{dist}(f_m,\ker\partial)=1$ while $\|\partial f_m\|_\infty\to0$, so the
bounded inverse theorem rules out closedness.

We prove (ii) in detail. First introduce the Banachable test space

$$
 \mathcal H=\left\{x=(x_n)\in c_0:
 y_n:=nx_n\longrightarrow0,\quad
 \sum_{n\geq1}|\delta_n|<\infty\right\},
 \qquad \delta_n=y_n-y_{n-1},\quad y_0=0.
$$ (eq-afs-suc-eq-base-test)

It is a Banach space for the norm

$$
 \|x\|_{\mathcal H}=\|x\|_\infty+\sup_n|y_n|
                         +\sum_n|\delta_n|.
$$

Indeed, a Cauchy sequence converges respectively in $c_0$, $c_0$, and
$\ell^1$ in the three displayed coordinates, and coordinatewise
passage to the limit preserves their defining identities. The
finite-variation condition is $F_\sigma$ in $c_0$, while the condition
that zero is a cluster point of $(y_n)$ is $G_\delta$; on the
finite-variation set the sequence $(y_n)$ converges. Hence
$\mathcal H\in D(\boldsymbol\Pi^0_2)(c_0)$.

The space $\mathcal H$ is not $F_\sigma$ in $c_0$. Otherwise write it
as a union of closed subsets of $c_0$. Baire category in the displayed
Banach norm would give a closed set $F\subseteq c_0$, with
$F\subseteq\mathcal H$, and $h\in\mathcal H$, $r>0$, such that
$h+B_{\mathcal H}(r)\subseteq F$. The truncated sequences

$$
 x_n^{(N)}=\begin{cases}1/n,&n\leq N,\\0,&n>N,
             \end{cases}
$$

have $\|x^{(N)}\|_{\mathcal H}\leq4$ and converge in $c_0$ to
$(1/n)_n\notin\mathcal H$. Thus $(r/8)x^{(N)}\in F-h$ for every $N$,
whereas their $c_0$-limit is outside $\mathcal H$, contradicting the
closedness of $F-h\subseteq\mathcal H$.

Choose distinct odd primes $q_n\geq7$ recursively so that

$$
 \frac{(2n-1)|1-e^{2\pi i/q_n}|}{1+\cos(\pi/q_n)}\leq2^{-n}.
$$ (eq-afs-suc-eq-prime-growth)

This is possible because the left side tends to zero as $q_n\to\infty$.
Put

$$
 \widetilde K=\left(\prod_{n\geq1}\mathbb Z/q_n\mathbb Z\right)\times\mathbb Z/2\mathbb Z,
 \qquad a=((1,1,\ldots),1),\qquad \theta(w)=w+a.
$$

On the quotient formed from the first $N$ prime coordinates and the
last coordinate, $a$ has order $2\prod_{n\leq N}q_n$, the cardinality
of that quotient. Thus every finite-coordinate projection of every
orbit is transitive, and $\theta$ is minimal.

Let

$$
 \xi^+=((0)_n,0),\qquad
 \xi^-=\left(((q_n-1)/2)_n,0\right),
$$

and let $q:\widetilde K\to K$ identify precisely $\xi^+$ and $\xi^-$.
The defining equivalence relation is closed, so $K$ is compact and
metrizable. It is zero-dimensional: a neighbourhood of the identified
class contains the image of a union of clopen neighbourhoods of
$\xi^+$ and $\xi^-$, while away from that class one uses a clopen
neighbourhood disjoint from both points. Put

$$
 \mathcal E=\widetilde K,\qquad s=q,\qquad t=q\circ\theta .
$$

This is a compact zero-dimensional incidence system. Pullback along
$q$ identifies $C(K,\mathbb R)$ with

$$
 X_0=\{F\in C(\widetilde K,\mathbb R):F(\xi^+)=F(\xi^-)\},
$$

and its incidence gradient with

$$
 DF=F-F\circ\theta .
$$

Write $X=\overline{D(X_0)}^{\,\|\cdot\|_\infty}$ inside the ambient space
$Y=C(\mathcal E,\mathbb R)$ of the proposition, and for $g\in X$ put

$$
 Q(g)=\sup_{w\in\widetilde K,\ m\geq1}
       \left|\sum_{j=0}^{m-1}g(\theta^jw)\right|.
$$ (eq-afs-suc-eq-base-birkhoff)

Let $P_N$ be Haar conditional expectation onto the functions depending
only on the first $N$ prime coordinates and the last coordinate. It
commutes with $D$. Translation by $a$ is transitive on this finite
quotient, so $D$ is invertible, modulo the constants, on its mean-zero
functions. Let $L_N$ denote its mean-zero inverse and define the
continuous linear functional

$$
 b_N(g)=(L_NP_Ng)(\xi^+)-(L_NP_Ng)(\xi^-).
$$ (eq-afs-suc-eq-base-descent-functional)

Every member of $X$ has mean zero, so this is well defined.

We claim that

$$
 D(X_0)=\{g\in X:Q(g)<\infty\text{ and }b_N(g)\longrightarrow0\}.
$$ (eq-afs-suc-eq-base-range)

If $g=DF$ with $F\in X_0$, the orbit sums telescope and
$Q(g)<\infty$. Moreover $L_NP_Ng$ differs from $P_NF$ by a constant,
and $P_NF\to F$ uniformly; hence

$$
 b_N(g)=(P_NF)(\xi^+)-(P_NF)(\xi^-)\longrightarrow0.
$$

Conversely, if $Q(g)<\infty$, Gottschalk–Hedlund supplies
$F\in C(\widetilde K,\mathbb R)$ with $g=DF$. The same calculation gives
$b_N(g)\to F(\xi^+)-F(\xi^-)$; the assumed zero limit therefore puts
$F$ in $X_0$, proving {eq}`eq-afs-suc-eq-base-range`.

For each $m$, the condition $Q(g)\leq m$ is closed in $X$, so
$\{Q<\infty\}$ is $F_\sigma$. On this set the preceding argument shows
that $(b_N(g))$ converges. Consequently its limit is zero exactly when
zero is a cluster point, a $G_\delta$ condition in $X$. Formula
{eq}`eq-afs-suc-eq-base-range` therefore gives

$$
 D(X_0)\in D(\boldsymbol\Pi^0_2)(X).
$$ (eq-afs-suc-eq-base-difference-upper)

It remains to exclude $F_\sigma$. Define

$$
 \varphi_n(z,i)=\cos(2\pi z_n/q_n),\qquad
 \rho_n=\varphi_n(\xi^+)-\varphi_n(\xi^-)
       =1+\cos(\pi/q_n).
$$

For $x\in c_0$, using the notation of {eq}`eq-afs-suc-eq-base-test`, put

$$
 R(x)=\sum_{n\geq1}\frac{\delta_n}{\rho_n}D\varphi_n.
$$ (eq-afs-suc-eq-base-reduction)

Since $\|D\varphi_n\|_\infty\leq|1-e^{2\pi i/q_n}|$ and
$|\delta_n|\leq(2n-1)\|x\|_\infty$, condition
{eq}`eq-afs-suc-eq-prime-growth` makes this series uniformly convergent and
$R:c_0\to X$ continuous. For finitely supported $x$ one has
$\sum_n\delta_n=0$; hence the corresponding finite transfer function
$\sum_n\delta_n\varphi_n/\rho_n$ belongs to $X_0$. Density of the
finitely supported sequences then gives $R(c_0)\subseteq X$.

Conditional expectation annihilates $\varphi_n$ for $n>N$, and thus

$$
 b_N(Rx)=\sum_{n\leq N}\delta_n=Nx_N.
$$ (eq-afs-suc-eq-base-coding)

Furthermore

$$
 Q(Rx)=\sum_{n\geq1}|\delta_n|,
$$ (eq-afs-suc-eq-base-variation)

with both sides allowed to be infinite. If the series on the right is
finite, the transfer function
$F_x=\sum_n\delta_n\varphi_n/\rho_n$ converges uniformly. Independence
of the product coordinates and
$\operatorname{osc}(\varphi_n)=\rho_n$ give
$\operatorname{osc}(F_x)=\sum_n|\delta_n|$, while minimality gives
$Q(DF_x)=\operatorname{osc}(F_x)$. Conversely, if $Q(Rx)<\infty$, write $Rx=DF$ by
Gottschalk–Hedlund. The function $P_NF$ differs by a constant from
$\sum_{n\leq N}\delta_n\varphi_n/\rho_n$, and hence

$$
 \sum_{n\leq N}|\delta_n|=\operatorname{osc}(P_NF)\leq\operatorname{osc}(F).
$$

This proves {eq}`eq-afs-suc-eq-base-variation` in the remaining case.

Combining {eq}`eq-afs-suc-eq-base-range`, {eq}`eq-afs-suc-eq-base-coding`, and
{eq}`eq-afs-suc-eq-base-variation` yields the exact continuous reduction

$$
 R^{-1}(D(X_0))=\mathcal H.
$$

Since $\mathcal H$ is not $F_\sigma$ in $c_0$, the range $D(X_0)$ is
not $F_\sigma$ in $X$. Together with
{eq}`eq-afs-suc-eq-base-difference-upper`, this proves (ii). In both cases
the range is Banachable for its intrinsic quotient norm, dense in its
closure by definition, and proper because it is not closed in (i) and
not $F_\sigma$ in (ii).
:::

:::{prf:theorem} Theorem 8.18 of {cite}`LupiniAFSpectra2026`
:label: thm-afs-suc-thm-successor-halves

Let $\alpha$ be a nonzero countable successor ordinal. Then there are
compact incidence systems $(K',\mathcal E',s',t')$ with $K'$ and
$\mathcal E'$ compact metrizable and zero-dimensional such that,
writing $N'=\partial C(K',\mathbb R)$ and $P'=\overline{N'}^{\,\|\cdot\|_\infty}$ inside
$C(\mathcal E',\mathbb R)$,

$$
 \ell_{\mathrm{Ph}}(P'/N')=\alpha+\tfrac12,\qquad\text{respectively}\qquad
 \ell_{\mathrm{Ph}}(P'/N')=\alpha+\tfrac12+\varepsilon .
$$
:::

:::{prf:proof}
Let $\beta$ be the unique ordinal with $0<\beta$ and
$\operatorname{ind}(\beta)=\alpha$,
namely $\beta=\alpha$ if $\alpha<\omega$ and $\beta=\alpha-1$ if
$\alpha\ge\omega$. Choose the base system of
{prf:ref}`prop-afs-suc-prop-bases`(i), respectively (ii), and let
$(K',\mathcal E',s',t')=(K_\beta,\mathcal E_\beta,s_\beta,t_\beta)$;
it has the stated properties by {prf:ref}`lem-afs-suc-lem-zerodim`. By
{prf:ref}`lem-afs-suc-lem-range` the pair $(P',N')$ is isomorphic, as a
Banach cover of a separable Banach space, to $(Z,N_\beta(B))$ — here
$P'=Z$ because $N_\beta(B)$ is dense in $Z$ by
{prf:ref}`lem-afs-suc-lem-dense`. Now apply
{prf:ref}`prop-afs-suc-prop-length`, with
$\sigma=\operatorname{ind}(\beta)=\alpha$.
:::

(sec-afs-af-algebras-and-the-constant-quintuple)=
### AF algebras and the constant quintuple

:::{prf:corollary} Corollary 8.19 of {cite}`LupiniAFSpectra2026`
:label: cor-afs-suc-cor-af

Let $\mu$ be a nonzero countable successor ordinal. Then there are
separable unital $2$-subhomogeneous AF algebras $A$ with standard AF
diagonals $D\subseteq A$ such that

$$
 \ell(A,D)=\Delta_5\bigl(\mu+\tfrac12\bigr),\qquad\text{respectively}
 \qquad\ell(A,D)=\Delta_5\bigl(\mu+\tfrac12+\varepsilon\bigr).
$$

In particular $d(A)=q(A)=\mu+\tfrac12$, respectively
$\mu+\tfrac12+\varepsilon$.
:::

:::{prf:proof}
Choose a compact metrizable zero-dimensional incidence system
$(K',\mathcal E',s',t')$, with $N'=\partial C(K',\mathbb R)$ and
$P'=\overline{N'}^{\,\|\cdot\|_\infty}$, as follows. If $\mu=1$, take one
of the two base systems of {prf:ref}`prop-afs-suc-prop-bases`. There
$N'$ is a proper dense subspace of $P'$ which is $F_\sigma$,
respectively $D(\boldsymbol\Pi^0_2)$ and not $F_\sigma$; since the
scale carries no lower fractional symbol at the base $0$, the
specification of the phantom length recalled in
[](#sec-afs-definitions) gives
$\ell_{\mathrm{Ph}}(P'/N')=\tfrac12$, respectively $\tfrac12+\varepsilon$. If $\mu\ge2$,
write $\mu=1+\alpha$ with $\alpha$ a nonzero countable successor
ordinal — take $\alpha=\mu-1$ if $\mu<\omega$ and $\alpha=\mu$
otherwise — and take for $(K',\mathcal E',s',t')$ the corresponding
system of {prf:ref}`thm-afs-suc-thm-successor-halves`, so that
$\ell_{\mathrm{Ph}}(P'/N')=\alpha+\tfrac12$, respectively
$\alpha+\tfrac12+\varepsilon$. In both cases write $x$ for this residual
value, so that

$$
 1+x=\mu+\tfrac12,\qquad\text{respectively}\qquad 1+x=\mu+\tfrac12+\varepsilon,
$$

by the left-addition convention $1+(\alpha+i)=(1+\alpha)+i$ of the
scale.

Now let $(e_n)$ be a sequence in
$\mathcal E'$ which is dense in every tail — such a sequence exists
because $\mathcal E'$ is compact metrizable — and let
$A=A_{s',t'}$, $D=D_{s',t'}$ be as in {eq}`eq-afs-boundaryalgebra`.
Then $A$ is separable and unital, and it is $2$-subhomogeneous because
it is a subalgebra of $C(K')\oplus\prod_nM_2$. Since $K'$ is compact
metrizable and zero-dimensional, $A$ is AF by
{prf:ref}`lem-afs-boundaryaf`, and the finite-dimensional subalgebras
constructed there may be taken with the coordinate diagonals, so
$(A,D)$ is a standard AF pair; by {prf:ref}`prop-afs-boundary-cartan-model` it is a Cartan pair with principal
amenable equivalence-relation groupoid $G$, hence a C*-diagonal.
Its first bounded-real residual is canonically isomorphic to $P'/N'$
as a Polish cover by {prf:ref}`lem-afs-boundary-cocycle-sequences`
and {prf:ref}`lem-afs-boundary-cocycle-first-stage`.

In either case $\ell_{\mathrm{Ph}}(P'/N')=x>0$, so
$N'\ne P'$ and hence $Z^1_b(G,\mathbb R)\ne B^1(G,\mathbb R)$; by the
definition of $\rho$ in [](#sec-afs-definitions) and the
identification just recalled,

$$
 \rho(G)=1+\ell_{\mathrm{Ph}}(P'/N')=1+x,
$$

which is $\mu+\tfrac12$, respectively $\mu+\tfrac12+\varepsilon$.

Since $D$ is a C*-diagonal and $A$ is nuclear,
{prf:ref}`prop-afs-inputs`(ii) gives $d=\rho=1+x>1$;
part (iii) gives the displayed constant quintuples.
{prf:ref}`cor-afs-direct-incidence-fell`, applied to the same compact
incidence system, gives Fell AF realisations with the same value.
:::

:::{prf:remark}
:label: rem-afs-suc-rem-scope

For $\mu=1$ the suspension is not needed: the two base systems of
{prf:ref}`prop-afs-suc-prop-bases` themselves have residual lengths
$\tfrac12$ and $\tfrac12+\varepsilon$, giving the values $\tfrac32$ and
$\tfrac32+\varepsilon$. At the base $0$ the scale carries no lower
fractional symbol, so no ambient additive test is required there.
Thus {prf:ref}`cor-afs-suc-cor-af` realises
$\Delta_5(v)$ for $v=\mu+\tfrac12$ and $v=\mu+\tfrac12+\varepsilon$ at every
nonzero countable successor base $\mu$. Nonzero limit bases require
the construction in
[](#sec-afs-limitfrac). The lower fractional values are ruled
out by {prf:ref}`thm-afs-lowerexclusion`;
{prf:ref}`rem-afs-suc-rem-lower` explains the obstruction within this
suspension construction.
{prf:ref}`cor-afs-direct-incidence-fell` supplies Fell AF
realisations directly from these incidence systems.
:::

(sec-afs-limitfrac)=
## Fractional realisations at limit bases

At a limit base the two upper half-step values require a different
construction. For each nonzero countable limit ordinal $\lambda$ we
build a compact zero-dimensional incidence system of phantom length
$\lambda+\tfrac12$. Identifying two points of its vertex space gives a
second system of length $\lambda+\tfrac12+\varepsilon$. The diagonal boundary
algebras of [](#sec-afs-realizations) are separable unital
$2$-subhomogeneous AF algebras, and the comparisons of
{prf:ref}`prop-afs-inputs` make all five Cartan coordinates equal.

We work over the real scalars and use the notation of
[](#sec-afs-periodic). For continuous maps $s,t:E\to K$, with
$K$ compact metrizable, put

$$
 \partial f=f\circ s-f\circ t,\qquad I=\ker\partial,\qquad
 N=\partial C(K,\mathbb R),\qquad \|\partial f\|_N=\operatorname{dist}(f,I).
$$

Let $P$ be the uniform closure of $N$, and write
$H_\alpha=s_\alpha^N(P)$ for its canonically topologized Solecki
stages. We repeatedly use {prf:ref}`lem-afs-suc-lem-completion`: the successor
stage $H_{\alpha+1}$ is the closure of $N$ in the Banach space
$(V_\alpha,p_{\alpha+1})$ obtained from the gauge of the closure of an
intrinsic ball in $H_\alpha$. We also use the Solecki formula
{eq}`eq-afs-solecki` and the ambient classes of [](#sec-afs-definitions), with the corrections in Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`.

(sec-afs-lim-sec-gauges)=
### Compact incidence relations and their canonical gauges

Let $K$ be a compact metrizable space and let $F\subseteq K^2$ be a
compact reflexive symmetric relation. We apply the setup of
[](#sec-afs-periodic) with $E=F$ and with $s,t:F\to K$ the two
coordinate projections, so that the boundary operator is

$$
 T_Ff(x,y)=f(x)-f(y).
$$

To keep the dependence on $F$ visible we write

$$
 I_F=\ker T_F,\qquad
 N_F=T_FC(K,\mathbb R),\qquad
 P_F=\overline{N_F}^{\,C(F,\mathbb R)},\qquad
 \|T_Ff\|_{N_F}=\operatorname{dist}(f,I_F),
$$

and $H_\alpha=s_\alpha^{N_F}(P_F)$, with $H_0=P_F$. Thus $N_F$ is a
separable Banachable dense subspace of the separable Banach space $P_F$,
every successor stage carries its canonical Polish vector-space topology,
and every limit stage carries the projective topology.

An arbitrary compact incidence system can be reduced to this notation when
computing a gradient pair. First pass to the compact image of its endpoint
map in $K^2$; gradients and their uniform limits descend through this
compact quotient. Adding the transpose relation and the diagonal changes
neither the intrinsic pair nor its uniform norm.

Lemma 9.1 of {cite}`LupiniAFSpectra2026` is {prf:ref}`lem-dlc-inc-lem-path-gauge`, which
applies here because $K$ is compact metrizable and $F$ is compact, reflexive and
symmetric: the gauge $p_1$ of $\overline{B_{N_F}}^{\,P_F}$ is half the supremum
of the path sums of $c\in P_F$ along $F$, both sides possibly infinite.

:::{prf:remark}
:label: rem-afs-lim-rem-discontinuous-potential

The bounded Borel primitive used in the proof of
Lemma 5.7 of {cite}`LupiniCartanLength2026` determines the gauge of the closed intrinsic
ball through uniform approximation. This gauge can differ from the
quotient norm of a continuous primitive.
:::

(sec-afs-lim-sec-relations)=
### The relation iteration at successor and limit stages

Define increasing compact reflexive symmetric relations on $K$ by

$$
 Q_0=\overline{\operatorname{Eq}(F)},\qquad
 Q_{\beta+1}=\overline{\operatorname{Eq}(Q_\beta)},\qquad
 Q_\lambda=\overline{\textstyle\bigcup_{\beta<\lambda}Q_\beta}
 \quad(\lambda\text{ a nonzero limit}).
$$ (eq-afs-lim-eq-relation-recursion)

All closures here are in $K^2$. A continuous function invariant
under $F$ is invariant under every $Q_\beta$, and conversely,
so their kernels $I_F$ agree. We can consequently identify the
abstract intrinsic space $C(K,\mathbb R)/I_F$ in all these pairs.

:::{prf:proposition} The tower represented by compact relations, Proposition 9.3 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-lim-prop-relation-tower

For every countable $\beta$, the canonical norm on
$H_{\beta+1}$, restricted to $N_F$, is

$$
 p_{\beta+1}(T_Ff)
   =\frac12\sup_{(x,y)\in Q_\beta}|f(x)-f(y)|.
$$ (eq-afs-lim-eq-relation-norm)

The identification on continuous gradients extends to an isomorphism

$$
 H_{\beta+1}\ \cong\
 P_{Q_\beta}
 :=\overline{T_{Q_\beta}C(K,\mathbb R)}^{\,C(Q_\beta,\mathbb R)},
$$ (eq-afs-lim-eq-relation-tower)

where the norm on the right is one half of its uniform norm.
For $\beta<\gamma$, the inclusion of canonical stages corresponds
to restriction from $Q_\gamma$ to $Q_\beta$.
:::

:::{prf:proof}
Apply Proposition 5.8 of {cite}`LupiniCartanLength2026` to the same compact relation $F$.
The recursion {eq}`eq-afs-lim-eq-relation-recursion`, invariant kernel,
and intrinsic quotient norm agree with those in that proposition,
which proves {eq}`eq-afs-lim-eq-relation-norm` and
{eq}`eq-afs-lim-eq-relation-tower`, including the restriction maps.

We record the limit-stage identities from its proof because they are
used in the constructions below. Let $B$ be the intrinsic closed unit
ball of $N_F$ and put $C_\alpha=\overline{B}^{\,H_\alpha}$. For a nonzero
countable limit $\lambda$ and $h\in H_\lambda$,

$$
 h\in C_\lambda
 \ \Longleftrightarrow\
 h\in C_\alpha\ \text{for all }\alpha<\lambda
 \ \Longleftrightarrow\
 \sup_{\alpha<\lambda}p_{\alpha+1}(h)\leq1.
$$ (eq-afs-lim-eq-limit-ball)

Here the first equivalence uses the projective topology and the
second uses the closed unit balls of the successor gauges. Scaling
gives the extended gauge

$$
 p_{\lambda+1}(h)=\sup_{\alpha<\lambda}p_{\alpha+1}(h),
 \qquad h\in H_\lambda,
$$ (eq-afs-lim-eq-limit-gauge)

allowing $+\infty$.
:::

:::{prf:corollary} Corollary 9.4 of {cite}`LupiniAFSpectra2026`
:label: cor-afs-lim-cor-compatible

Let $\lambda$ be a nonzero countable limit. Every $h\in H_\lambda$
determines compatible functions $c_\beta\in P_{Q_\beta}$,
$\beta<\lambda$. On the equivalence relation

$$
 Q_{<\lambda}=\bigcup_{\beta<\lambda}Q_\beta
$$

they define a real cocycle $c$, continuous on each $Q_\beta$,
and

$$
 \sup_{\beta<\lambda}p_{\beta+1}(h)
       =\tfrac12\sup_{Q_{<\lambda}}|c|.
$$ (eq-afs-lim-eq-compatible-bound)
:::

:::{prf:proof}
Compatibility follows from the last assertion of
{prf:ref}`prop-afs-lim-prop-relation-tower`. The union is transitive:
two composable pairs belong to some common $Q_\beta$, and their
composite belongs to $Q_{\beta+1}$, still below $\lambda$.
Given a composable triple of pairs in the union, choose one stage
containing all three. The cocycle identity follows there by
uniform approximation by continuous gradients. The displayed
identity is {eq}`eq-afs-lim-eq-relation-norm` and
{eq}`eq-afs-lim-eq-limit-gauge`.
:::

(sec-afs-lim-sec-ordinal)=
### Ordinal blocks as explicit factors

For a nonzero countable ordinal $a$, put $K_a=[0,\omega^a]$
with its order topology. For $0\leq\eta\leq a$, let
$B_\eta^{a}$ be the union of the squares of the closed intervals

$$
 [\omega^\eta\rho,\omega^\eta(\rho+1)]\cap K_a,
 \qquad \omega^\eta\rho\leq\omega^a.
$$ (eq-afs-lim-eq-ordinal-blocks)

We include the final interval when it is a singleton.
In particular $B_0^a$ consists of the diagonal together with
the adjacent ordinal pairs and their reverses.

:::{prf:lemma} Block identities, Lemma 9.5 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-lim-lem-blocks

Each $B_\eta^a$ is a compact reflexive symmetric relation.
For $\eta<a$,

$$
 \overline{\operatorname{Eq}(B_\eta^a)}
       =B_{\eta+1}^a,
$$ (eq-afs-lim-eq-block-successor)

and for nonzero limit $\eta\leq a$,

$$
 \overline{\textstyle\bigcup_{\xi<\eta}B_\xi^a}=B_\eta^a.
$$ (eq-afs-lim-eq-block-limit)

Moreover $B_a^a=K_a^2$.
Consequently the forced relations for $F=B_0^a$ are

$$
 Q_\beta=B_{\min\{a,\,1+\beta\}}^a.
$$ (eq-afs-lim-eq-block-q)
:::

:::{prf:proof}
All intervals in {eq}`eq-afs-lim-eq-ordinal-blocks` are closed.
To check closedness of their union of squares, consider a convergent
sequence of pairs in these squares and their block indices $\rho_j$.
A subsequence either has constant block index or has strictly
increasing block indices. Such a subsequence exists because the
ordinals admit no infinite strictly decreasing sequence.
The first case has its limit in the same closed square.
In the second case, both endpoints of the indexed blocks converge
to the same ordinal, namely the supremum of their left endpoints.
Both entries of the limit pair are that ordinal, so the pair lies
on the diagonal. Metrizability now gives closedness. Reflexivity
and symmetry are immediate.

To compute the generated equivalence relation, consecutive
$\omega^\eta$-blocks meet at one endpoint. A finite chain of
these blocks moves through only finitely many successive block
indices. The maximal such chains of indices have order type
$\omega$, beginning at indices $\omega\kappa$.
Their corresponding components are

$$
 [\omega^{\eta+1}\kappa,\omega^{\eta+1}(\kappa+1)),
$$

intersected with $K_a$, with a final endpoint treated as a singleton.
More explicitly, every two points strictly below the right endpoint
belong to finitely many consecutive $\omega^\eta$-blocks, and
are therefore equivalent. No finite chain crosses the missing
limit endpoint into the next such half-open interval.
The closure of each component square is its closed
$\omega^{\eta+1}$-block square. The same compactness argument
as above shows that taking their union adds no off-diagonal
pairs beyond $B_{\eta+1}^a$. This proves
{eq}`eq-afs-lim-eq-block-successor`.

For the limit identity, the finer block relations are contained
in $B_\eta^a$. Inside a fixed $\omega^\eta$-block, any two
points strictly below its right endpoint have offsets less than
$\omega^\xi$ for some $\xi<\eta$, since
$\omega^\eta=\sup_{\xi<\eta}\omega^\xi$.
The block's left endpoint is a multiple of $\omega^\xi$, so
the two points belong to a common $\omega^\xi$-block.
The right endpoint is a limit of points below it.
Thus the union of the finer relations is dense in every
closed $\omega^\eta$-block square, proving
{eq}`eq-afs-lim-eq-block-limit`.
Finally $B_a^a$ contains the square of the entire interval.
Induction using {eq}`eq-afs-lim-eq-block-successor` and
{eq}`eq-afs-lim-eq-block-limit` gives {eq}`eq-afs-lim-eq-block-q`;
at a nonzero limit $\beta$, $1+\beta=\beta$.
:::

:::{prf:lemma} Continuous staircase functions, Lemma 9.6 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-lim-lem-staircase

Let $\gamma$ be a countable ordinal, and put $\eta=1+\gamma$ and
$a=\eta+1$.
For every positive integer $k$, there is a continuous
$f:K_a\to[0,1]$ such that

$$
 f(0)=0,\qquad f(\omega^a)=1,\qquad
 \operatorname{osc}_{B_\eta^a}f\leq k^{-1}.
$$ (eq-afs-lim-eq-staircase)
:::

:::{prf:proof}
Set

$$
 f(x)=\frac1k\sum_{j=0}^{k-1}
              \mathbf 1_{(\omega^\eta j,\,\omega^a]}(x).
$$

Each indicated final segment is clopen: its first possible point
is the successor of $\omega^\eta j$, and its complementary
initial segment is also open in the ordinal topology.
Thus $f$ is continuous and has the asserted endpoint values.
A closed $\omega^\eta$-block contains at most one of the
displayed jumps. The jump at its left endpoint occurs immediately
after that endpoint; the jump associated to its right endpoint
occurs outside the block. Hence its oscillation is at most $1/k$.
:::

(sec-afs-lim-sec-products)=
### Products of compact incidence systems

:::{prf:lemma} Product relations, Lemma 9.7 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-lim-lem-product-relations

Let $Z_n$ be compact metrizable spaces and $F_n\subseteq Z_n^2$
compact reflexive symmetric relations. Put $K=\prod_{n\geq1}Z_n$.
Let $F\subseteq K^2$ consist of the diagonal and all pairs that
agree outside one coordinate $n$, with that coordinate pair in $F_n$.
Then $F$ is compact. If $Q_\beta$ and $Q_\beta^{(n)}$
are their respective forced iterations, then

$$
 Q_\beta=\prod_{n\geq1}Q_\beta^{(n)}
 \quad\text{for every countable }\beta.
$$ (eq-afs-lim-eq-product-relations)
:::

:::{prf:proof}
Choose bounded compatible metrics on $Z_n$ and the usual product
metric with weights $2^{-n}$. Each single-coordinate relation
is closed. For a sequence of pairs with changing coordinate tending
to infinity, the distance between its entries tends to zero, so
every limit belongs to the diagonal. This proves compactness.

Finite paths in $F$ change finitely many coordinates, in each of
which their endpoints are $F_n$-equivalent. Conversely any such
finite-coordinate collection of paths can be concatenated.
Taking closures in the product topology gives

$$
 \overline{\operatorname{Eq}(F)}
       =\prod_n\overline{\operatorname{Eq}(F_n)}.
$$

For arbitrary compact reflexive symmetric $R_n\subseteq Z_n^2$,
one likewise has

$$
 \overline{\operatorname{Eq}(\textstyle\prod_nR_n)}
       =\prod_n\overline{\operatorname{Eq}(R_n)}.
$$

One inclusion follows by coordinate projection. For the reverse
inclusion, approximate only finitely many coordinates of a desired
pair by endpoints of finite $R_n$-paths, leave all other
coordinates unchanged, and pad the finitely many paths by diagonal
steps to a common length. This gives a path in $\prod_nR_n$.
Finally, for increasing coordinate relations indexed below a limit,
closure of their union commutes with this product: a basic product
neighbourhood imposes only finitely many coordinate requirements,
which can all be met at one sufficiently late stage.
Transfinite induction proves {eq}`eq-afs-lim-eq-product-relations`.
:::

:::{prf:lemma} A bounded cocycle on a minimal action, Lemma 9.8 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-lim-lem-gh

Let a countable group $\Gamma$ act minimally by homeomorphisms
on a compact metrizable space $X$. Every bounded continuous
real cocycle for this action is a continuous coboundary.
:::

:::{prf:proof}
This is a special case of
Theorem 1.2 of {cite}`Renault2012`; the transformation groupoid
has open range and source maps. A scalar proof is short.
For a cocycle $b(g,x)$, form the skew action

$$
 g\cdot(x,u)=(gx,u+b(g,x))
$$

on $X\times\mathbb R$. A bounded orbit has compact closure,
which contains a nonempty minimal compact invariant subset $Z$.
The projection of $Z$ is all of $X$ by minimality of the
base action. If a fibre of $Z$ contains two distinct heights
with difference $e$, then $Z$ intersects its vertical
translate $Z+e$. Both are minimal invariant compact sets,
so they are equal. Repeated translation contradicts compactness
when $e\ne0$. Thus every fibre is a singleton. The compact
projection $Z\to X$ is a homeomorphism; its continuous graph
function $f$ satisfies $b(g,x)=f(gx)-f(x)$.
:::

:::{prf:theorem} The product realisation criterion, Theorem 9.9 of {cite}`LupiniAFSpectra2026`
:label: thm-afs-lim-thm-product-criterion

Let $\lambda$ be a nonzero countable limit ordinal. Suppose
the $Z_n$ in {prf:ref}`lem-afs-lim-lem-product-relations` are Cantor
spaces and satisfy the following conditions.

- (1) For each $n$, $Q_{\beta_n}^{(n)}=Z_n^2$ at some
  $\beta_n<\lambda$.
- (2) There are ordinals $\gamma_n<\lambda$ increasing cofinally
  to $\lambda$, and continuous functions
  $f_n:Z_n\to[0,1]$ attaining both endpoints, such that
  $\operatorname{osc}_{Q_{\gamma_n}^{(n)}}f_n\leq2^{-n}$.

For the resulting compact product incidence relation $F$,

$$
 \ell_{\mathrm{Ph}}(P_F/N_F)=\lambda+\tfrac12.
$$ (eq-afs-lim-eq-product-half)

More precisely, $N_F\ne H_\lambda$, and its intrinsic closed
unit ball is closed in $H_\lambda$. Its intrinsic norm is
exactly the supremum of the earlier canonical gauges.
:::

:::{prf:proof}
Write $N=N_F$. The first assumption and the product formula
imply $Q_\lambda=K^2$. Consequently $I_F$ consists of the
constants, and

$$
 \|T_Ff\|_N=\tfrac12\operatorname{osc}_K f.
$$ (eq-afs-lim-eq-intrinsic-oscillation)

For $m\geq1$, let $T_m$ be the compact relation consisting
of pairs agreeing after coordinate $m$.
By the first assumption $T_m\subseteq Q_{\kappa_m}$
for some $\kappa_m<\lambda$.

First suppose $h\in H_\lambda$ and its earlier gauges are
uniformly bounded. By {prf:ref}`cor-afs-lim-cor-compatible`, it
determines a bounded cocycle $c$ on $Q_{<\lambda}$.
Choose a minimal odometer homeomorphism of each Cantor space
$Z_n$. Independent powers in finitely many coordinates give
a minimal action of $\Gamma=\bigoplus_{n\geq1}\mathbb Z$ on $K$.
The graph of every group element lies in some $T_m$, so

$$
 b(g,x)=c(gx,x)
$$

is a bounded continuous action cocycle. Continuity is checked
separately for each $g$, using continuity of $c$ on a
single $Q_{\kappa_m}$. {prf:ref}`lem-afs-lim-lem-gh` supplies
a continuous $f$ with $c(gx,x)=f(gx)-f(x)$.

We must verify equality beyond these action arrows.
For each fixed $m$ and $x$, the finite-prefix subgroup orbit
is dense in the fibre $T_mx$. Continuity on
$T_m\subseteq Q_{\kappa_m}$ therefore gives
$c(y,x)=f(y)-f(x)$ for every $(y,x)\in T_m$.
For an arbitrary $(x,y)\in Q_\beta=\prod_nQ_\beta^{(n)}$,
let $y^{(m)}$ agree with $y$ in the first $m$ coordinates
and with $x$ afterwards. Then

$$
 (x,y^{(m)})\in T_m\cap Q_\beta,\qquad
 (x,y^{(m)})\longrightarrow(x,y).
$$

These approximations remain in the *same* compact relation
$Q_\beta$. Continuity there yields
$c(x,y)=f(x)-f(y)$. Therefore $h\in N$.

In particular, if every earlier gauge of $h$ is at most $1$,
then $|c|\leq2$. Since $Q_{<\lambda}$ is dense in
$Q_\lambda=K^2$, the continuous primitive satisfies
$\operatorname{osc} f\leq2$. Thus $h\in B_N$.
Conversely each element of $B_N$ has all earlier gauges at
most $1$. Formula {eq}`eq-afs-lim-eq-limit-ball` proves that
$B_N$ itself is closed in $H_\lambda$. It also proves
the exact supremum formula for its norm.

It remains to produce an element of $H_\lambda\setminus N$.
Let $u_n=T_F(f_n\circ\pi_n)$, where $\pi_n:K\to Z_n$
is the coordinate projection. For every fixed $\beta<\lambda$,
eventually $\beta\leq\gamma_n$, and then the product relation
formula gives

$$
 p_{\beta+1}(u_n)
  =\tfrac12\operatorname{osc}_{Q_\beta^{(n)}}f_n
  \leq2^{-n-1}.
$$

Hence $\sum_nu_n$ converges in every earlier successor stage
and therefore in the complete projective space $H_\lambda$.
Call its sum $h$.
Choose $x_n,y_n\in Z_n$ with $f_n(x_n)=1$ and $f_n(y_n)=0$.
Put $x=(x_n)_n$, and let $y^{(m)}$ have coordinates $y_n$
for $n\leq m$ and $x_n$ afterwards.
Evaluation on the pair $(x,y^{(m)})\in T_m$ is continuous at
one earlier stage. Evaluating the convergent series there gives

$$
 c(x,y^{(m)})=\sum_{n\le m}\bigl(f_n(x_n)-f_n(y_n)\bigr)=m.
$$

Thus its cocycle is unbounded and cannot have a continuous
primitive on compact $K$. In particular $h\notin N$.

We have proved that $\overline{B_N}^{\,H_\lambda}=B_N\subseteq N$ and
that $N\neq H_\lambda$. By {prf:ref}`lem-afs-fsigmatest` the former
says exactly that $N$ is $F_\sigma$, hence
$N\in\boldsymbol\Sigma^0_2(H_\lambda)$; so $N$ is a proper dense $F_\sigma$
subspace of $H_\lambda$. Since $H_\beta\supseteq H_\lambda\neq N$
for every $\beta<\lambda$, no earlier stage terminates. The
phantom-length specification of [](#sec-afs-definitions),
in the form recorded in {prf:ref}`prop-afs-limittest`,
therefore gives {eq}`eq-afs-lim-eq-product-half`.
:::

(sec-afs-lim-sec-all-limits)=
### Every nonzero countable limit admits an incidence half-step

:::{prf:theorem} Half-step values at all countable limits, Theorem 9.10 of {cite}`LupiniAFSpectra2026`
:label: thm-afs-lim-thm-all-limit-halves

For every nonzero countable limit ordinal $\lambda$, there
exist a Cantor space $K$ and a compact reflexive symmetric
incidence relation $F\subseteq K^2$ such that

$$
 \ell_{\mathrm{Ph}}(P_F/N_F)=\lambda+\tfrac12.
$$

In these examples $I_F=\mathbb R1$, $H_{\lambda+1}=N_F$,
and the intrinsic closed unit ball of $N_F$ is already closed
in $H_\lambda$.
:::

:::{prf:proof}
Choose an increasing cofinal sequence $\gamma_n<\lambda$
and put

$$
 \eta_n=1+\gamma_n,\qquad a_n=\eta_n+1,\qquad
 Z_n=[0,\omega^{a_n}]\times2^{\mathbb N}.
$$ (eq-afs-lim-eq-factors)

Every $a_n<\lambda$, since $\lambda$ is a nonzero limit;
the same is true of $\gamma_n+1$.
Each $Z_n$ is compact metrizable, zero-dimensional, and has
no isolated points, hence is a Cantor space.
Define its compact relation by

$$
 F_n=\{((x,u),(y,v)):(x,y)\in B_0^{a_n}\}.
$$ (eq-afs-lim-eq-factor-relation)

The Cantor coordinates are unrestricted, including when $x=y$.
Taking generated equivalence relations, closures, and increasing
limit unions therefore commutes with this unrestricted factor.
By {prf:ref}`lem-afs-lim-lem-blocks`,

$$
 Q_\beta^{(n)}
   =B_{\min\{a_n,\,1+\beta\}}^{a_n}
       \times(2^{\mathbb N})^2.
$$ (eq-afs-lim-eq-factor-q)

In particular $Q_{\gamma_n+1}^{(n)}=Z_n^2$.
Apply {prf:ref}`lem-afs-lim-lem-staircase` with $k=2^n$, and
pull the resulting function back to $Z_n$. It takes values
in $[0,1]$, attains both endpoints, and its oscillation on
$Q_{\gamma_n}^{(n)}$ is at most $2^{-n}$.
All hypotheses of {prf:ref}`thm-afs-lim-thm-product-criterion`
hold. Its conclusion proves the theorem, including the
assertions about the terminal ball and the next stage.
:::

:::{prf:remark} Product geometry
:label: rem-afs-lim-rem-scope

The product construction couples the coordinates through a minimal
action at the limit. Its terminal directions have $\ell_1$ geometry,
as shown in {prf:ref}`prop-afs-terminal-ellone`; the contrasting
$c_0$-wedge calculation is {prf:ref}`prop-afs-cofinal-c0`.
The boundary construction of [](#sec-afs-realizations)
transports the incidence value to an AF algebra with the initial
shift $1+\lambda=\lambda$. We next refine the terminal class to
realise $\lambda+\tfrac12+\varepsilon$.
:::

(sec-afs-limref-section)=
### A hyperplane refinement at a nonzero limit

The product construction has a useful additional feature: a uniformly
bounded sequence of genuine coboundaries converges to zero in the limit
topology while retaining a fixed difference between the values of its
potentials at two distinguished points. Identifying those two points
converts the
terminal additive class into the proper difference class. The
identification is made in the vertex space, so the resulting range is
again an incidence range.

We first isolate the functional-analytic argument. Throughout this
subsection a Banachable subspace carries its specified separable Banach
topology, rather than the generally weaker topology induced from its
ambient space. All vector spaces and linear maps are real. The letter
$M$ denotes the ambient intrinsic range, which in the application is the
coboundary space $N_F$ of the product system, and $N$ denotes the
hyperplane cut out inside it.

:::{prf:lemma} Refinement by a hyperplane, Lemma 9.12 of {cite}`LupiniAFSpectra2026`
:label: lem-afs-limref-hyperplane

Let $M$ be a dense Banachable subspace of a separable Banach space $P$,
and write

$$
 H_\beta=s_\beta^M(P).
$$

Let $\lambda$ be a nonzero countable limit ordinal. Assume that

- (1) $M\ne H_\lambda$, and the closed intrinsic unit ball $B_M$
  is closed in $H_\lambda$;
- (2) $L:M\to\mathbb R$ is a continuous linear functional, and there
  are $u_n\in M$ with

  $$
        L(u_n)=1,\qquad
        C:=\sup_n\|u_n\|_M<\infty,\qquad
        u_n\longrightarrow0\quad\text{in }H_\lambda;
  $$
- (3) there are continuous linear maps
  $L_j:H_\lambda\to\mathbb R$ such that
  $L_j(m)\to L(m)$ for every $m\in M$.

Put $N=\ker L$, with the norm inherited from $M$. Then $N$ is
dense in $P$, and, with equality of their canonical Polish topologies,

$$
 s_\beta^N(P)=H_\beta\qquad(0\leq\beta\leq\lambda).
$$ (eq-afs-limref-towers)

In $H_\lambda$, the subspace $N$ belongs to
$D(\boldsymbol\Pi^0_2)$ and does not belong to
$\boldsymbol\Sigma^0_2$. Moreover

$$
 s_{\lambda+1}^N(P)=N,\qquad
 \ell_{\mathrm{Ph}}(P/N)=\lambda+\tfrac12+\varepsilon .
$$ (eq-afs-limref-length)
:::

:::{prf:proof}
The space $N$ is a closed hyperplane in $M$, hence is a separable
Banach space. Set $a=1+\|L\|C$. For $m\in M$, define

$$
 n_{m,k}=m-L(m)u_k\in N.
$$ (eq-afs-limref-correction)

Then

$$
 \|n_{m,k}\|_M\leq a\|m\|_M,\qquad
 n_{m,k}\longrightarrow m\quad\text{in }H_\lambda.
$$ (eq-afs-limref-correction-bounds)

In particular, $N$ is dense in $M$ for the topology induced from
$P$, and therefore dense in $P$.

For the common intrinsic-ball construction of
{prf:ref}`lem-afs-suc-lem-completion`, write

$$
 C_B(V)=\overline{B_B}^{\,V},\qquad
 {\mathcal V}_B(V)=\bigcup_{r>0}rC_B(V).
$$ (eq-afs-limref-finite-hull)

The closure of $B$ in the gauge norm is $s_1^B(V)$ with its
canonical topology.

We prove {eq}`eq-afs-limref-towers` by transfinite induction. The zero
stage was just established. Suppose that $\beta<\lambda$ and that
the two $\beta$-th stages agree as topological vector spaces.
Take their common space to be $H_\beta$, and abbreviate

$$
 C_M=\overline{B_M}^{\,H_\beta},\qquad
 C_N=\overline{B_N}^{\,H_\beta}.
$$

The inclusion $B_N\subseteq B_M$ and
{eq}`eq-afs-limref-correction-bounds` give

$$
 C_N\subseteq C_M\subseteq aC_N.
$$ (eq-afs-limref-ball-comparison)

Indeed, each $m\in B_M$ is an $H_\beta$-limit of elements of
$aB_N$, and we can then take its closure. Consequently the two
finite-gauge spaces in {eq}`eq-afs-limref-finite-hull` coincide, and their
gauges $p_M,p_N$ satisfy

$$
 p_M\leq p_N\leq a p_M.
$$ (eq-afs-limref-gauge-comparison)

It remains to compare the closures of the two intrinsic spaces in
this common finite-gauge space.

Since $\lambda$ is a limit and $\beta<\lambda$, we have
$\beta+1<\lambda$. The convergence $u_k\to0$ in $H_\lambda$
therefore implies convergence to zero in $H_{\beta+1}$.
The latter space is precisely the $p_M$-closure of $M$.
Thus, for every $m\in M$, the corrections
{eq}`eq-afs-limref-correction` converge to $m$ in the $p_M$-norm.
It follows that $N$ is dense in $M$ for this norm. Using
{eq}`eq-afs-limref-gauge-comparison`, the $p_N$-closure of $N$
is the $p_M$-closure of $M$, with equivalent norms. This proves
the successor step, including the canonical topologies.
At a limit stage, the two intersections and their projective
topologies agree. The induction proves {eq}`eq-afs-limref-towers`.

We now work in the common limit space $H_\lambda$.
By the first hypothesis,

$$
 C_M(H_\lambda)=B_M,\qquad
 {\mathcal V}_M(H_\lambda)=M,
$$ (eq-afs-limref-old-terminal-hull)

with its intrinsic norm. The same correction argument still yields

$$
 C_N(H_\lambda)\subseteq B_M\subseteq
 aC_N(H_\lambda).
$$ (eq-afs-limref-terminal-balls)

Hence ${\mathcal V}_N(H_\lambda)=M$, and its canonical norm is
equivalent to $\|\cdot\|_M$. In this norm $N=\ker L$ is closed,
so the successor description gives
$s_{\lambda+1}^N(P)=N$.

The first hypothesis also gives the explicit $F_\sigma$ presentation
$M=\bigcup_{r=1}^{\infty}rB_M$ in $H_\lambda$. Define

$$
 G=\bigcap_{r=1}^{\infty}\ \bigcap_{j=1}^{\infty}\
     \bigcup_{k\geq j}
     \{h\in H_\lambda:|L_k(h)|<1/r\}.
$$ (eq-afs-limref-cluster-test)

This is a $G_\delta$ set. On $M$, the sequence $L_k(m)$
converges to $L(m)$, so it has zero as a cluster value exactly
when $L(m)=0$. Therefore

$$
 N=M\cap G\in D(\boldsymbol\Pi^0_2)(H_\lambda).
$$ (eq-afs-limref-difference-class)

To show that $N$ is not $F_\sigma$, recall the closed-ball test
of {prf:ref}`lem-afs-fsigmatest`: a Banachable subspace $B$
of a Fréchet space $V$ is $F_\sigma$ in $V$ if and only if
$\overline{B_B}^{\,V}\subseteq B$.
Choose $m\in M$ with $L(m)=1$. The sequence $m-u_k$
belongs to $N$, is bounded in its intrinsic norm, and converges
to $m$ in $H_\lambda$. Since $m\notin N$, the closed-ball test
excludes an $F_\sigma$ representation of $N$.
Finally $H_\lambda\ne M$ implies $H_\lambda\ne N$, and by
{eq}`eq-afs-limref-towers` no stage below $\lambda$ terminates either.
Together with {eq}`eq-afs-limref-difference-class`, the phantom-length
specification of [](#sec-afs-definitions), in the form recorded
in {prf:ref}`prop-afs-limittest`, gives
exactly the value in {eq}`eq-afs-limref-length`.
:::

:::{prf:remark}
:label: rem-afs-limref-limit-essential

The proof uses the convergence of the correcting sequence in every
successor stage below $\lambda$. At the terminal successor this
convergence is no longer available: the finite-gauge space is $M$
with its intrinsic norm, on which $L(u_k)=1$ precludes convergence
to zero. This is precisely why the towers agree through the limit
but separate at the following successor.
:::

(sec-afs-limref-product)=
### The two distinguished points in the product construction

We apply {prf:ref}`lem-afs-limref-hyperplane` to the product incidence
construction of {prf:ref}`thm-afs-lim-thm-all-limit-halves`. We record all data
needed for this application. Keep the notation of
{eq}`eq-afs-lim-eq-factors` and {eq}`eq-afs-lim-eq-factor-relation`: a strictly
increasing sequence $(\gamma_n)$ cofinal in the nonzero countable limit
$\lambda$, the ordinals $a_n=(1+\gamma_n)+1<\lambda$, the Cantor factors

$$
 Z_n=[0,\omega^{a_n}]\times2^{\mathbb N},\qquad
 K=\prod_{n\geq1}Z_n,
$$ (eq-afs-limref-product-space)

and the compact reflexive symmetric relation $F\subseteq K^2$
consisting of the single-coordinate moves of
{eq}`eq-afs-lim-eq-factor-relation` together with the diagonal. In
accordance with [](#sec-afs-periodic) we write

$$
 \partial f(x,y)=f(x)-f(y),\quad
 M=\partial C(K,\mathbb R)=N_F,\quad
 P=\overline{M}^{\,C(F,\mathbb R)}=P_F.
$$ (eq-afs-limref-old-pair)

The invariant continuous functions are constant, and by
{eq}`eq-afs-lim-eq-intrinsic-oscillation` the intrinsic
norm of $\partial f$ is

$$
 \|\partial f\|_M
   =\operatorname{dist}(f,\mathbb R1)
   =\tfrac12\operatorname{osc}_K(f).
$$ (eq-afs-limref-oscillation)

The product calculation represents each element of the limit stage
$H_\lambda$ by a compatible family of continuous functions on the
increasing compact relations $Q_\beta$, $\beta<\lambda$;
this is {prf:ref}`cor-afs-lim-cor-compatible`.
The field on each $Q_\beta$ belongs to the uniform closure of the
continuous gradients. These fields satisfy the cocycle identities
wherever these are defined. The topology is exactly projective
uniform convergence on these relations, and by
{eq}`eq-afs-lim-eq-limit-gauge` and {eq}`eq-afs-lim-eq-compatible-bound`
the finite gauge is

$$
 p(h)=\tfrac12\sup_{\beta<\lambda}
                  \|h|_{Q_\beta}\|_\infty .
$$ (eq-afs-limref-limit-gauge)

The bounded-cocycle argument of
{prf:ref}`thm-afs-lim-thm-product-criterion` proves

$$
 \{h\in H_\lambda:p(h)<\infty\}=M,\qquad
 p(\partial f)=\tfrac12\operatorname{osc}(f).
$$ (eq-afs-limref-bounded-equality)

In particular the intrinsic balls of $M$ are closed in
$H_\lambda$, and $H_\lambda\ne M$.

Fix $w_n\in2^{\mathbb N}$, and choose the points

$$
 v_0=((0,w_n))_{n\geq1},\qquad
 v_1=((\omega^{a_n},w_n))_{n\geq1}.
$$ (eq-afs-limref-points)

For $j\geq1$, let $v_1^{(j)}$ agree with $v_1$ in the first
$j$ coordinates and with $v_0$ in all other coordinates.
Then $v_1^{(j)}\to v_1$. Define

$$
 L(\partial f)=f(v_1)-f(v_0)
        =(\partial f)(v_1,v_0).
$$ (eq-afs-limref-endpoint-functional)

This is well defined by {eq}`eq-afs-limref-oscillation`, and
$|L(m)|\leq2\|m\|_M$.
The pair $(v_1^{(j)},v_0)$ belongs to some $Q_{\kappa_j}$ with
$\kappa_j<\lambda$: only finitely many coordinates change, and
the closure tower of each of these factors becomes the full square
before $\lambda$. Consequently

$$
 L_j(h)=h(v_1^{(j)},v_0)\qquad(h\in H_\lambda)
$$ (eq-afs-limref-finite-evaluations)

is a continuous linear functional on $H_\lambda$. For $m=\partial f$,
continuity of $f$ gives
$L_j(m)=f(v_1^{(j)})-f(v_0)\to L(m)$.

We now give the correcting sequence explicitly, using the staircase of
{prf:ref}`lem-afs-lim-lem-staircase` for the parameters $\gamma_n$ and
$k=2^n$, transported to $Z_n$: on the ordinal factor put

$$
 f_n(\xi,w)=\frac1{2^n}\sum_{r=0}^{2^n-1}
      {\mathbf 1}_{[\omega^{1+\gamma_n}r+1,\,
                       \omega^{a_n}]}(\xi).
$$ (eq-afs-limref-steps)

Each interval in {eq}`eq-afs-limref-steps` is clopen in
$[0,\omega^{a_n}]$, since its left endpoint is a successor.
Thus $f_n$ is continuous, takes values in $[0,1]$, and has
values zero and one at the two endpoints. Regard $f_n$ as a
function on $K$ through the $n$-th coordinate, and set

$$
 u_n=\partial f_n.
$$ (eq-afs-limref-small-sequence)

Then

$$
 \|u_n\|_M=\tfrac12,\qquad L(u_n)=f_n(v_1)-f_n(v_0)=1.
$$ (eq-afs-limref-sequence-norm)

At level $\gamma_n$, a factor block has ordinal length
$\omega^{1+\gamma_n}$; the oscillation of $f_n$ on any such
closed block is at most $2^{-n}$. Hence, for each fixed
$\beta<\lambda$, once $\beta\leq\gamma_n$,

$$
 \|u_n|_{Q_\beta}\|_\infty\leq2^{-n}.
$$ (eq-afs-limref-smallness)

This proves $u_n\to0$ in $H_\lambda$. All three hypotheses of
{prf:ref}`lem-afs-limref-hyperplane` have now been verified. Notice that the
functional $L$ is not continuous on $H_\lambda$: the sequence
{eq}`eq-afs-limref-small-sequence` witnesses this directly. Its continuous
finite-prefix approximations {eq}`eq-afs-limref-finite-evaluations` are
essential in the $G_\delta$ test.

(sec-afs-limref-af)=
### Identifying the points and passing to an AF algebra

Let $q:K\to K^\sharp$ be the quotient identifying precisely $v_0$
and $v_1$, and leaving every other point unchanged. The equivalence
relation is closed, so $K^\sharp$ is compact and metrizable. It is
also zero-dimensional. Indeed, a saturated open neighbourhood of
the class $\{v_0,v_1\}$ contains the union of two clopen
neighbourhoods of $v_0,v_1$, chosen inside that open set; the union
is saturated. At any other point one chooses a clopen neighbourhood
disjoint from $\{v_0,v_1\}$. Their quotient images form a clopen
base. Pullback identifies

$$
 C(K^\sharp,\mathbb R)
   \cong\{f\in C(K,\mathbb R):f(v_0)=f(v_1)\}.
$$ (eq-afs-limref-quotient-functions)

Keep the old compact edge space $E=F$, but replace the endpoint
maps by

$$
 s^\sharp(x,y)=q(x),\qquad t^\sharp(x,y)=q(y).
$$ (eq-afs-limref-new-incidence)

Equations {eq}`eq-afs-limref-endpoint-functional` and
{eq}`eq-afs-limref-quotient-functions` give

$$
 \partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)
       =\ker L=N
       \quad\text{inside }C(F,\mathbb R),
$$ (eq-afs-limref-exact-range)

where $\partial_{s^\sharp,t^\sharp}g(x,y)=g(q(x))-g(q(y))$.
The correction argument shows that its uniform closure is still
$P$. Its intrinsic norm is the inherited oscillation norm:
the quotient incidence has only constant invariant continuous
functions, and pullback preserves suprema and infima.
Thus the identification preserves the Banachable pairs and their
intrinsic topologies.

:::{prf:corollary} Corollary 9.14 of {cite}`LupiniAFSpectra2026`
:label: cor-afs-limref-incidence-refined

For every nonzero countable limit ordinal $\lambda$, the compact
zero-dimensional incidence system
$(K^\sharp,F,s^\sharp,t^\sharp)$ above satisfies

$$
 \ell_{\mathrm{Ph}}\left(
 \frac{\overline{\partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)}}
 {\partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)}
 \right)=\lambda+\tfrac12+\varepsilon.
$$ (eq-afs-limref-incidence-value)
:::

:::{prf:proof}
Apply {prf:ref}`lem-afs-limref-hyperplane`, using
{eq}`eq-afs-limref-bounded-equality`,
{eq}`eq-afs-limref-finite-evaluations`, and
{eq}`eq-afs-limref-sequence-norm`–{eq}`eq-afs-limref-smallness`, and then
use {eq}`eq-afs-limref-exact-range`.
:::

We now pass to the diagonal boundary algebras of
[](#sec-afs-realizations). Choose a sequence $(e_j)$ in $F$
every tail of which is dense, and let

$$
 A^\sharp=A_{s^\sharp,t^\sharp},\qquad
 D^\sharp=D_{s^\sharp,t^\sharp}
$$

be the algebra {eq}`eq-afs-boundaryalgebra` and its diagonal, formed for
the incidence system $(K^\sharp,F,s^\sharp,t^\sharp)$ and this sequence.
Write $A_\lambda$ and $D_\lambda$ for the corresponding algebra and
diagonal formed from the system $(K,F,s,t)$ of
{prf:ref}`thm-afs-lim-thm-all-limit-halves`, before the two vertices are identified.
Both are separable and unital.

Projection onto the $C(K^\sharp)$ coordinate is onto: for
$f\in C(K^\sharp)$ take the exact diagonal boundary sequence. Its
kernel consists precisely of the matrix sequences converging to zero.
Thus

$$
 0\longrightarrow c_0(\mathbb N,M_2)
 \longrightarrow A^\sharp
 \longrightarrow C(K^\sharp)\longrightarrow0
$$ (eq-afs-limref-boundary-extension)

is exact. To justify the asserted representation list, let $z_n$ be the
central projection supported at the $n$-th matrix coordinate. In an
irreducible representation each $z_n$ acts as $0$ or $1$. If some
$z_n$ acts as $1$, the representation factors through
$z_nA^\sharp\cong M_2$ and is the $n$-th coordinate representation.
If every $z_n$ acts as $0$, the representation annihilates the
finite-support matrices, hence all of $c_0(\mathbb N,M_2)$, and factors through
$C(K^\sharp)$ as a character. Therefore $A^\sharp$ is
$2$-subhomogeneous. The same argument applies to $A_\lambda$.

Since $K^\sharp$ and $K$ are compact metrizable and zero-dimensional,
{prf:ref}`lem-afs-boundaryaf` shows that $A^\sharp$ and $A_\lambda$ are
AF. The finite-dimensional presentations in
{prf:ref}`lem-afs-boundaryaf` also show that $D^\sharp$ and $D_\lambda$
are standard AF diagonals. By {prf:ref}`prop-afs-boundary-cartan-model`, each pair
has principal amenable equivalence-relation groupoid. The Cartan and
standard-diagonal properties can also be checked directly.
Entrywise diagonal expectation is a faithful conditional expectation
onto the diagonal;
coordinate matrix units normalise it and, together with its diagonal
elements, generate the algebra; maximal abelianness follows
coordinatewise; and the finite-dimensional presentation used in
{prf:ref}`lem-afs-boundaryaf` restricts to the standard diagonals at each
stage.

By {prf:ref}`lem-afs-boundary-cocycle-sequences`
and {prf:ref}`lem-afs-boundary-cocycle-first-stage`, the first bounded-real residual of
the Weyl groupoid $G^\sharp$ of $(A^\sharp,D^\sharp)$ is canonically
isomorphic to
$\overline{\partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)}/
\partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)=P/N$,
as a Banach cover; this dictionary is used at fractional values in
[](#sec-afs-successorfrac). It is nonzero by
{prf:ref}`cor-afs-limref-incidence-refined`, so
$Z^1_b(G^\sharp,\mathbb R)\neq B^1(G^\sharp,\mathbb R)$ and the definition of $\rho$
in [](#sec-afs-definitions) and {eq}`eq-afs-limref-incidence-value`
give

$$
 \rho(G^\sharp)=1+\ell_{\mathrm{Ph}}(P/N)=\lambda+\tfrac12+\varepsilon,
$$ (eq-afs-limref-rho-value)

because left addition of $1$ fixes a nonzero limit ordinal and its
formal fractional refinements. Since $D^\sharp$ is a C*-diagonal,
nuclearity and {prf:ref}`prop-afs-inputs`(ii) give
$d(A^\sharp)=\rho(G^\sharp)$. The same computation with
{prf:ref}`thm-afs-lim-thm-all-limit-halves` in place of
{prf:ref}`cor-afs-limref-incidence-refined` gives
$d(A_\lambda)=\rho(G_\lambda)=\lambda+\tfrac12$. Thus the refinement
imposes no additional ordinal shift.

Both values exceed $1$, so {prf:ref}`prop-afs-inputs`(iii)
gives the constant quintuples and $q=d$. The unpolarized algebras
$A_\lambda$ and $A_\lambda^\sharp$ are the boundary models just
computed. {prf:ref}`cor-afs-direct-incidence-fell` gives Fell AF
models directly from the same incidence systems, preserving these values.

:::{prf:corollary} Both fractional limit values in the AF class, Corollary 9.15 of {cite}`LupiniAFSpectra2026`
:label: cor-afs-limref-af-realization

For every nonzero countable limit ordinal $\lambda$, there are
separable unital $2$-subhomogeneous AF algebras $A_\lambda$ and
$A_\lambda^\sharp$, with standard AF diagonals $D_\lambda$ and
$D_\lambda^\sharp$, such that

$$
 \ell(A_\lambda,D_\lambda)=\Delta_5\!\left(\lambda+\tfrac12\right),
 \qquad
 \ell(A_\lambda^\sharp,D_\lambda^\sharp)
     =\Delta_5\!\left(\lambda+\tfrac12+\varepsilon\right).
$$

In particular, $d(A_\lambda)=q(A_\lambda)=\lambda+\tfrac12$ and
$d(A_\lambda^\sharp)=q(A_\lambda^\sharp)=\lambda+\tfrac12+\varepsilon$.
:::

:::{prf:proof}
For the first pair use {prf:ref}`thm-afs-lim-thm-all-limit-halves` and
the boundary construction {eq}`eq-afs-boundaryalgebra` before
identifying the two points; for the second use
{prf:ref}`cor-afs-limref-incidence-refined` and the same construction
after the identification. The AF, unital and $2$-subhomogeneous
assertions and the standard AF diagonals were proved above, as were
the two absolute values $d(A_\lambda)=\lambda+\tfrac12$ and
$d(A_\lambda^\sharp)=\lambda+\tfrac12+\varepsilon$ and the constancy of the
quintuples. {prf:ref}`thm-la-afs-rigidity` gives $q=d$ in both cases.
:::

:::{prf:theorem} LogicArtificialis, Theorem 1.3 of {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-realizations

For every $v\in\mathcal F$ there are a separable unital $2$-subhomogeneous AF Fell
algebra $A$ and a standard AF diagonal $D$ of $A$ with
$\ell(A,D)=\Delta_5(v)$; in particular
$\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)=v$
(Theorem 1.3 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
Let $v\in\mathcal F$, say $v=\alpha+\tfrac12$ or
$v=\alpha+\tfrac12+\varepsilon$ with $0<\alpha<\omega_1$. If $\alpha$ is a
successor, apply {prf:ref}`cor-afs-suc-cor-af` with $\mu=\alpha$; if
$\alpha$ is a limit, apply {prf:ref}`cor-afs-limref-af-realization` with
$\lambda=\alpha$. In both cases the resulting algebra is separable,
unital and $2$-subhomogeneous, the diagonal is a standard AF diagonal,
and $\ell(A,D)=\Delta_5(v)$; in particular $d(A)=q(A)=v$. Apply
{prf:ref}`cor-afs-direct-incidence-fell` to the compact incidence
system used in that construction. This directly gives a
$2$-subhomogeneous Fell AF algebra with the same standard-diagonal
quintuple, without a new scalar presentation of the resulting algebra.
:::

*Proof summary.* A compact incidence system consists of compact metrizable
spaces $K$ and $E$ with continuous maps $s,t\colon E\to K$. Its incidence gradients
$\partial f=f\circ s-f\circ t$, for $f\in C(K,\mathbb{R})$, form a separable Banach
space $N$ with the quotient norm of $C(K,\mathbb{R})/\ker\partial$, inside its
uniform closure $P$ in $C(E,\mathbb{R})$. Choosing a sequence $(e_n)$ that is
dense in every tail of $E$, one forms the boundary algebra of the pairs
$(f,(a_n))\in C(K)\oplus\prod_nM_2$ for which $a_n$ is asymptotically the diagonal
matrix with entries $f(s(e_n))$ and $f(t(e_n))$; with its diagonal it is a Cartan
pair whose first derivation residual is $P/N$ ({prf:ref}`prop-afs-boundary-cartan-model`
and {prf:ref}`prop-afs-boundary-derivations`). When $K$ is zero-dimensional the algebra is AF and
$2$-subhomogeneous, and its diagonal is a standard AF diagonal. Over a nonzero
successor base the preprint suspends a zero-dimensional incidence system along an
ordinal interval $[0,\omega^\beta]$ and computes every canonical Solecki stage of
the suspended cover through the gauges of the closures of intrinsic balls; two base
systems, one built from the translation of the $2$-adic integers by a topological
generator, whose coboundaries form an $F_\sigma$ subspace by the Gottschalk–Hedlund
theorem, give the two upper fractional values, and an ambient scalar test rules out
the lower one. Over a nonzero limit base $\lambda$, a product of ordinal blocks
cofinal in $\lambda$ has phantom length $\lambda+\tfrac12$, and identifying two of
its vertices gives $\lambda+\tfrac12+\varepsilon$. Separating the sources from the
targets of the incidence relation yields Fell algebras with the same residual. Since
the values exceed $1$, {prf:ref}`thm-la-afs-rigidity` makes the quintuple
constant.

(sec-afs-limits)=
## Incidence obstructions and the lower fractional values

We now examine how the geometry of incidence operators interacts
with the terminal tests of [](#sec-afs-periodic). Terminally
small sequences provide an obstruction, while abstract operator ranges
show the role of the incidence structure in the lower exclusion.

(sec-afs-terminal-c0)=
### Terminally small sequences and additive exclusion

The following obstruction distinguishes the geometry of
directions that become small in a canonical stage from the Banach
space structure of the whole denominator. Its descriptive-set-theoretic
input is
proof of Proposition 12 and Section 2.5 of {cite}`LupiniCorrigendum2026`.

{prf:ref}`thm-afs-terminal-c0` is also proved by a category argument in
Theorem 5.3 of {cite}`LupiniCartanLength2026`. We retain the alternative Banach-space
proof below to explain its relation to the geometry of operator ranges.

:::{prf:definition} Definition 10.1 of {cite}`LupiniAFSpectra2026`
:label: def-afs-terminal-c0

Let $N$ be a separable Banach space continuously and injectively
included in a separable Fréchet space $Y$. A
*terminally small $c_0$-sequence in $Y$* is a sequence
$(u_n)$ in $N$ such that $\|u_n\|_N=1$,

$$
 \sum_n p(u_n)<\infty
 \quad\text{for every continuous seminorm }p\text{ on }Y,
$$

and, for some $C<\infty$ and every finitely supported real sequence $a$,

$$
 \left\|\sum_n a_nu_n\right\|_N\leq C\sup_n|a_n|.
$$ (eq-afs-terminal-c0-upper)

For a dense Banachable pair $(P,N)$ and $H_\alpha=s_\alpha^N(P)$,
“at stage $\alpha$” means that $Y=H_\alpha$ with its canonical
topology.
:::

:::{prf:theorem} The terminal $c_0$-obstruction, Definition 10.1 of {cite}`LupiniAFSpectra2026`
:label: thm-afs-terminal-c0

Under the hypotheses of {prf:ref}`def-afs-terminal-c0`, the
existence of a terminally small $c_0$-sequence implies
$N\notin\boldsymbol\Sigma^0_3(Y)$. In particular, $N$ is neither $F_\sigma$
nor $D(\boldsymbol\Pi^0_2)$ in $Y$.
:::

:::{prf:proof}
For $a\in\ell^\infty$, define

$$
 \Phi(a)=\sum_n a_nu_n\quad\text{in }Y.
$$

The seminorm summability and completeness of $Y$ make this a
continuous linear map $\ell^\infty\to Y$. On each cube
$G_r=[-r,r]^{\mathbb N}$ it is continuous for the product topology:
the finite partial sums converge uniformly for every seminorm.
Estimate {eq}`eq-afs-terminal-c0-upper` also shows that
$\Phi(c_0)\subseteq N$ and that $\Phi:c_0\to N$ is bounded.

Suppose $N\in\boldsymbol\Sigma^0_3(Y)$. The additive Vaught-transform
regularization (Lemma 5.2 of {cite}`LupiniCartanLength2026`), whose proof uses Baire
category in the intrinsic topology of $N$, gives a
$G_\delta$ set $F\subseteq Y$ and $\rho>0$ such that

$$
 B_N(\rho)\subseteq F\subseteq N.
$$

Put $r=\rho/(2C)$, $G=G_r$, and $D=(\Phi|_G)^{-1}(F)$.
This is a $G_\delta$ subset of $G$ containing every finitely
supported point of $G$. For $b\in G$, the compact box

$$
 G_b=G\cap(b+G)
   =\prod_n[\max(-r,b_n-r),\min(r,b_n+r)]
$$

has nondegenerate factors containing zero. Its finitely supported
points belong to $D$ and are dense, so $D\cap G_b$ is comeager
in $G_b$. The same argument in $G_b-b$ shows that
$(b+D)\cap G_b$ is comeager in $G_b$. Choose a point in their
intersection. Since $\Phi$ is linear and $F\subseteq N$, this
gives $\Phi(b)\in N$. Scaling proves
$\Phi(\ell^\infty)\subseteq N$.

Viewed as a map $\ell^\infty\to N$, $\Phi$ has closed graph:
both a limit in $N$ and the image of a limit in $\ell^\infty$
give the same limit in $Y$. Thus it is bounded. Grothendieck's
theorem makes every bounded operator from $\ell^\infty$ into a
separable Banach space weakly compact (Théorème 9 and Corollaire 1, p. 168 of {cite}`Grothendieck1953`).
For completeness, $\ell^\infty$ is a Grothendieck space, so the
adjoint of such an operator takes weak-star convergent sequences
to weakly convergent sequences. The dual unit ball of the
separable target is weak-star compact metrizable; its adjoint
image is therefore relatively weakly sequentially compact.
Eberlein–Šmulian and Gantmacher give weak compactness of the
operator. Hence $\Phi|_{c_0}:c_0\to N$ is weakly compact.
The Dunford–Pettis property of $c_0$ then implies
$\|\Phi(e_n)\|_N\to0$, since $(e_n)$ is weakly null
(Chapter VII, Exercises 1(i), 1(iii), and 2(i), with Schur's theorem on p. 85 of {cite}`Diestel1984`). This contradicts $\Phi(e_n)=u_n$ and
$\|u_n\|_N=1$.
:::

:::{prf:corollary} Tests at the terminal and preceding stages, Corollary 10.3 of {cite}`LupiniAFSpectra2026`
:label: cor-afs-terminal-c0-tests

Let $(P,N)$ be a dense Banachable pair. A terminally small
$c_0$-sequence at stage $\alpha$ excludes the residual values
$\alpha+\tfrac12$ and $\alpha+\tfrac12+\varepsilon$, and also
$\alpha+\tfrac12-\varepsilon$ when this symbol is defined.
More specifically, if $\sigma=\beta+1$ is a countable successor,
then

$$
 \ell_{\mathrm{Ph}}(P/N)=\sigma+\tfrac12-\varepsilon
 \quad\Longrightarrow\quad N\in\boldsymbol\Sigma^0_3(H_\beta).
$$ (eq-afs-lower-predecessor-sigma3)

Thus a terminally small $c_0$-sequence at the preceding stage
$\beta$ already excludes this lower fractional candidate.
:::

:::{prf:proof}
Every listed fractional value requires $N$ to be $F_\sigma$ or
$D(\boldsymbol\Pi^0_2)$ in $H_\alpha$, contrary to
{prf:ref}`thm-afs-terminal-c0`. For
{eq}`eq-afs-lower-predecessor-sigma3`, the exact lower fractional
value gives $N\in\boldsymbol\Sigma^0_{1+\sigma+1}(P)$.
Corollary 5.3 of {cite}`LupiniJEMS2026`, applied at stage $\beta$, gives
$N\in\boldsymbol\Sigma^0_3(H_\beta)$, since
$1+\sigma+1=1+\beta+2$. This is the same preceding-stage
relativization used in proof of Amended Theorem 6.1(2d) of {cite}`LupiniCorrigendum2026`. Apply {prf:ref}`thm-afs-terminal-c0` once more.
:::

For absolute derivation lengths, apply the defining left shift
{eq}`eq-afs-ddef`. Positive equality
(Theorem 9.29 of {cite}`LupiniDerivationLength2026`) gives the corresponding automorphism
exclusion. {prf:ref}`thm-afs-lowerexclusion` obtains the required
terminally small sequences from the geometry of the incidence
completion.

:::{prf:remark} Ambient smallness and weak convergence
:label: rem-afs-terminal-weak

Ambient summability is compatible with intrinsic weak Cauchy
behaviour, as the following example shows. Let $T:c_0\to c_0$ be
given by $T(x)_k=x_k-x_{k+1}$. It is injective with dense range,
and $T^{**}$ annihilates the constant sequence in $\ell^\infty$. Set

$$
 x^{(m)}=\sum_{k=1}^m e_k+
       \sum_{j=1}^{m-1}(1-j/m)e_{m+j}.
$$

Then $\|x^{(m)}\|_\infty=1$ and
$\|Tx^{(m)}\|_\infty=1/m$, while $(x^{(m)})$ is weakly Cauchy
and has weak-star limit the constant sequence $1$ in $c_0^{**}$.
In $N=T(c_0)$ with transported norm, the sequence
$Tx^{(2^n)}$ is normalised and summable in the ambient norm,
but is not intrinsically weakly null. Differences of a weakly
Cauchy sequence are weakly null; the sequence itself need not be.
:::

(sec-afs-cofinal-c0)=
### The cofinal-sum obstruction

The preceding criterion makes precise why a compact wedge of
independent components cannot replace the product constructions.

:::{prf:proposition} Cofinal $c_0$-sums, Proposition 10.5 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-cofinal-c0

Let $(P_n,N_n)$ be dense Banachable pairs such that

$$
 P=c_0\text{-}\bigoplus_nP_n,\qquad
 N=c_0\text{-}\bigoplus_n(N_n,\|\cdot\|_{N_n})
$$

is a continuously included dense Banachable pair, with the
supremum norms. Let $\lambda$ be a nonzero countable limit.
Suppose there are ordinals $\gamma_n<\lambda$ increasing
cofinally to $\lambda$ such that
$N_n\ne s_{\gamma_n+1}^{N_n}(P_n)$ for every $n$.
Then $N$ has a terminally small $c_0$-sequence at stage
$\lambda$, and in particular neither limit fractional value
$\lambda+\tfrac12$ nor $\lambda+\tfrac12+\varepsilon$ occurs.
If additionally each coordinate tower terminates at some
$\theta_n<\lambda$, then $\ell_{\mathrm{Ph}}(P/N)=\lambda+1$.
:::

:::{prf:proof}
The inclusion of $N_n$ in the Banach space
$s_{\gamma_n+1}^{N_n}(P_n)$ has proper dense range, so it is
not bounded below. Choose $u_n\in N_n$ with
$\|u_n\|_{N_n}=1$ and canonical gauge
$p_{\gamma_n+1}^{(n)}(u_n)\leq2^{-n}$.
Write $\iota_n$ for coordinate inclusion. Splitting off one
coordinate is a finite product of pairs; canonical Solecki
stages commute with this product
(Lemma 4.3 of {cite}`LupiniJEMS2026`). The intrinsic unit ball is a
product of the two balls, and the gauge of its closure is
the maximum of the two gauges. Thus

$$
 p_{\eta+1}(\iota_nu_n)=p_{\eta+1}^{(n)}(u_n).
$$

For fixed $\eta<\lambda$ and all sufficiently large $n$,
monotonicity of the gauges gives
$p_{\eta+1}(\iota_nu_n)\leq2^{-n}$.
Every continuous seminorm of the projective space $H_\lambda$
is bounded by a multiple of one earlier successor gauge.
Consequently $(\iota_nu_n)$ is summable for every such seminorm.
Its intrinsic norm is one, and the intrinsic norm of a finite
linear combination is $\sup_n|a_n|$. This proves the first
assertion by {prf:ref}`thm-afs-terminal-c0`.

Under the additional termination hypothesis, every coordinate
of an element of $H_\lambda$ belongs to $N_n$, and its intrinsic
norm is continuous on $H_\lambda$: project to the coordinate
stage $\theta_n$. Membership in $N$ is therefore precisely

$$
 \bigcap_{j\geq1}\bigcup_M\bigcap_{n\geq M}
       \{z\in H_\lambda:\|z_n\|_{N_n}\leq1/j\}.
$$

This is $\boldsymbol\Pi^0_3$, whereas {prf:ref}`thm-afs-terminal-c0`
shows that it is not $\boldsymbol\Sigma^0_3$. In particular $H_\lambda\ne N$,
the next Solecki stage is $N$, and its terminal class is neither
$F_\sigma$ nor $D(\boldsymbol\Pi^0_2)$. Hence the residual length is
$\lambda+1$.
:::

(sec-afs-terminal-ellone)=
### The terminal directions in the product realisations

:::{prf:proposition} Explicit $\ell_1$ directions, Proposition 10.6 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-terminal-ellone

In {prf:ref}`thm-afs-lim-thm-product-criterion`, let
$u_n=T_F(f_n\circ\pi_n)$ be the coordinate gradients used in
the proof. For every finitely supported real sequence $a$,

$$
 \left\|\sum_n a_nu_n\right\|_{N_F}
       =\frac12\sum_n|a_n|.
$$ (eq-afs-terminal-ellone)

Thus $(2u_n)$ is a normalised $\ell_1$-basis. Its vectors are summable
in every continuous seminorm of $H_\lambda$. In the hyperplane
construction of
[](#sec-afs-limref-af), use the correcting sequence
{eq}`eq-afs-limref-small-sequence` and put $v_j=u_{2j}-u_{2j-1}$.
Then $v_j\in N=\ker L$, and

$$
 \left\|\sum_j a_jv_j\right\|_N=\sum_j|a_j|.
$$

This sequence is likewise summable in every continuous
seminorm of the common stage $H_\lambda$.
:::

:::{prf:proof}
The kernel consists of the constants, so the intrinsic norm
is half the oscillation on $K$. The coordinates are independent,
and each $f_n$ takes values in $[0,1]$ and attains both endpoints.
For a finite sum, choosing the maximising and minimising endpoint
in each coordinate gives oscillation exactly $\sum_n|a_n|$.
This proves {eq}`eq-afs-terminal-ellone`. The estimates in the
product proof are summable at each earlier successor stage,
and hence for every seminorm of $H_\lambda$.
For the correcting sequence the same calculation applies,
and {eq}`eq-afs-limref-smallness` gives the same summability.
Since $L(u_n)=1$, each difference $v_j$ belongs to $\ker L$.
Its norm is inherited from $M=N_F$; applying
{eq}`eq-afs-terminal-ellone` to the disjoint pairs of coefficients
$a_j,-a_j$ gives the asserted norm. The two towers agree through
$\lambda$ by {prf:ref}`lem-afs-limref-hyperplane`.
:::

Thus both limit fractional constructions have explicit terminal
directions of $\ell_1$ type. They satisfy no uniform upper
$c_0$-estimate. This is compatible with the complemented $c_0$
in {prf:ref}`prop-afs-incidencebidual` below: on that common
summand the ambient and intrinsic norms are equivalent, so a
normalised sequence there cannot even converge to zero in $P$,
and consequently cannot be terminally small in a later stage.

(sec-afs-incidence-gradients-and-their-common-complemented-summands)=
### Incidence gradients and their common complemented summands

The constructions above use incidence gradients. We first record a
restriction on their intrinsic Banach spaces and then show why this
restriction does not exclude the remaining additive Borel classes.
Recall that a Banach space has Pełczyński's property (V) if every
operator defined on it which does not fix a copy of $c_0$ is weakly
compact.

:::{prf:proposition} Geometry of incidence ranges, Proposition 10.7 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-incidencebidual

Let $K$ be compact metrizable, let $s,t:E\to K$ be continuous maps
from a topological space, and put

$$
 T f=f\circ s-f\circ t,\qquad
 N=T(C(K,\mathbb R)),\qquad P=\overline{N}^{\,\|\cdot\|_\infty}.
$$

Give $N$ its intrinsic quotient norm. Then:

- (i) $N$ has property (V), and $N^*$ is weakly sequentially complete.
- (ii) $T:C(K,\mathbb R)\to P$ is weakly compact if and only if $N$ is
  finite-dimensional. In particular, an infinite-dimensional incidence
  range is not reflexive, contains $c_0$, and has nonseparable bidual.
- (iii) If $N$ is infinite-dimensional, there are a closed subspace
  $W\subseteq N$ isomorphic to $c_0$ and a bounded projection
  $R:P\to W$ whose restriction to $N$ is intrinsically bounded. With
  $P_0=\ker R$ and $N_0=N\cap\ker R$, one has

  $$
   (P,N)\cong(W\oplus P_0,W\oplus N_0),
  $$

  where $N_0$ is Banachable and dense in $P_0$. The two norms on $W$
  are equivalent.
:::

:::{prf:proof}
The space $N$ is isometrically $C(K,\mathbb R)/\ker T$. Hence $N^*$ embeds
isometrically as a closed subspace of $M(K,\mathbb R)$. This measure space
is an abstract $L$-space and is weakly sequentially complete; the
property passes to closed subspaces. Property (V) holds for $C(K,\mathbb R)$
by Pełczyński's theorem, in the formulation recalled in Section 2.1.3, p. 351 of {cite}`Pfitzner1994`. For quotient inheritance, let $q:X\to X/Y$ be a
Banach quotient and let $S:X/Y\to Z$ be unconditionally converging.
Then $Sq$ is unconditionally converging, hence weakly compact when
$X$ has property (V). Every element of the unit ball of $X/Y$ has
a lift of norm less than $2$, so $S$ is weakly compact as well.
Thus $X/Y$ has property (V), proving (i).

For each $e\in E$, evaluation at $e$ is a functional of norm at most
one on $P$, and

$$
 T^*\delta_e=\delta_{s(e)}-\delta_{t(e)}.
$$

Suppose that $N$ is infinite-dimensional. There must be infinitely
many distinct nonzero measures of this form: otherwise finitely many
coordinate functionals determine $Tf$, forcing finite rank. Choose
distinct such measures $\mu_n$. Their supports lie in a countable
subset $A\subseteq K$, so they belong to the closed isometric
subspace $\ell^1(A)$ of $M(K,\mathbb R)$. Any two distinct measures of this
form have variation distance at least two. If a subsequence converged
weakly in $M(K,\mathbb R)$, its limit would lie in the weakly closed subspace
$\ell^1(A)$, and Hahn–Banach would give weak convergence in that
subspace. The Schur property would then force norm convergence,
contradicting the separation. By Gantmacher's theorem and
Eberlein–Šmulian, $T$ cannot be weakly compact; see
Chapter III, p. 18 and Exercise 3(iii), p. 21 of {cite}`Diestel1984`.
The converse for finite-dimensional $N$ is immediate.

Property (V) now supplies a closed subspace $U\subseteq C(K,\mathbb R)$
isomorphic to $c_0$ and a constant $a>0$ such that

$$
 \|Tu\|_\infty\geq a\|u\|_\infty\qquad(u\in U).
$$

Put $W=T(U)$. This is closed in $P$, and for $w=Tu$ with $u\in U$,

$$
 \tfrac12\|w\|_\infty\leq\|w\|_N
 \leq\|u\|_\infty\leq a^{-1}\|w\|_\infty.
$$

The space $P$ is separable, since it is the closure of the continuous
image of $C(K,\mathbb R)$. Sobczyk's theorem (p. 946 of {cite}`Sobczyk1941`),
in its isomorphic form (Chapter VII, Theorem 4 of {cite}`Diestel1984`),
therefore gives a bounded projection $R:P\to W$. For $n\in N$,

$$
 \|Rn\|_N\leq a^{-1}\|R\|\|n\|_\infty
 \leq2a^{-1}\|R\|\|n\|_N.
$$

Thus $N_0$ is intrinsically closed and Banachable. Applying $1-R$ to
approximants from $N$ proves its density in $P_0$, and gives the
asserted decompositions. Since $W$ is also intrinsically closed in
$N$, its bidual embeds in $N^{**}$. Now $W^{**}\cong\ell^\infty$,
proving nonseparability and the remaining assertions of (ii).
:::

In particular, no infinite-rank compact operator is an incidence
gradient, and no infinite-dimensional reflexive Banach space is an
intrinsic incidence range. The complemented $c_0$ in part (iii),
however, occurs in both the numerator and denominator. Projection
onto $P_0$ and its inclusion induce inverse continuous linear lifts
between $P/N$ and $P_0/N_0$. Consequently this common summand supplies
no lower bound for the residual length.

:::{prf:corollary} The restriction for Cartan and Kumjian pairs, Corollary 10.8 of {cite}`LupiniAFSpectra2026`
:label: cor-afs-cartanbidual

Let $(A,D)$ be a separable unital Cartan pair, with Weyl groupoid $G$,
unit space $X$, boundary space $N=B^1(G,\mathbb R)$ and uniform closure
$P=P_G$. If $N$ is infinite-dimensional, all conclusions of
{prf:ref}`prop-afs-incidencebidual` apply to this pair. In particular
they apply when $s_1^N(P)\ne N$, equivalently when $\rho(G)>2$.
They would therefore apply at every value
$\rho(G)=\sigma+\tfrac12-\varepsilon$ with $\sigma\geq2$; by
{prf:ref}`thm-afs-lowerexclusion`, no such Cartan coordinate occurs.
:::

:::{prf:proof}
The unit space $X$ is compact metrizable. Apply the proposition with
$K=X$, $E=G$ and the range and source maps: its incidence gradient is
exactly the real coboundary map, with the same intrinsic norm. If $N$
were finite-dimensional, it would be closed in $P$, so $P=N$ and
$s_1^N(P)=N$.

If $Z^1_b(G,\mathbb R)=N$, then $P=N$ and $\rho(G)=0$. Otherwise the
definition gives $\rho(G)=1+\ell_{\mathrm{Ph}}(P/N)$, and
$\ell_{\mathrm{Ph}}(P/N)\leq1$ is equivalent to $s_1^N(P)=N$.
This proves the asserted equivalence and the last statement.
:::

:::{prf:remark}
:label: rem-afs-absolutebidual

The original intrinsic restrictions also apply to the absolute length $\ell(A)$
of every separable unital C*-algebra. Indeed
$N_A=\operatorname{inn}(A)$ is isometrically $A_\mathrm{sa}/Z(A)_\mathrm{sa}$, so $N_A^*$ embeds
as a closed subspace of the hermitian part of $A^*$. The latter is
weakly sequentially complete: $A^*$ is the predual of the von
Neumann algebra $A^{**}$ by Theorem 1.17.2, p. 43 of {cite}`Sakai1971`,
and preduals are weakly sequentially complete by
concluding remark 1 to Section 1.8, p. 21 of {cite}`Sakai1971`.
Moreover $A$ has property (V) by
Corollary 6, p. 369 of {cite}`Pfitzner1994`.

If $s_1^{N_A}(P_A)\ne N_A$, then $N_A$ is not reflexive. Otherwise
its intrinsic unit ball would have weakly compact, hence closed,
image in $P_A$; {prf:ref}`lem-afs-fsigmatest` would make $N_A$ an
$F_\sigma$ subspace of $P_A$ and force $s_1^{N_A}(P_A)=N_A$.
Thus $A/Z(A)$ is not reflexive, and the quotient map from $A$ is
not weakly compact. Property (V) makes this map fix a copy of $c_0$.
Equivalently, there is a weakly unconditionally Cauchy series in
$A/Z(A)=N_A\oplus iN_A$ which is not unconditionally convergent.
At least one real coordinate has the same property. The
Bessaga–Pełczyński characterization (Chapter V, Theorem 8, p. 45 of {cite}`Diestel1984`)
then gives a copy of $c_0$ in $N_A$, so $N_A^{**}$ is nonseparable.
:::

(sec-afs-additive-ranges-on-a-continuous-function-domain)=
### Additive ranges on a continuous-function domain

The preceding restrictions do not exclude the lower additive Borel
classes. Our construction is a variant of
Propositions 6.1 and 6.5(1) of {cite}`Banakh2000`, where the operator
image is shown to be homeomorphic to a product. The isomorphism of
ambient pairs and preservation of ambient Borel classes are proved
below; the resulting domain is $C(2^{\mathbb N},\mathbb R)$.

:::{prf:proposition} Extension of an operator range, Proposition 10.10 of {cite}`LupiniAFSpectra2026`
:label: prop-afs-lr-prop-pushout

Let $T:X\to Y$ be an injective bounded operator between separable
real Banach spaces, and suppose that $X$ is a closed linear subspace
of a separable Banach space $C$. There are a separable Banach space
$Z$ and an injective bounded operator $S:C\to Z$ such that

$$
 (Z,S(C))\cong
 \bigl(Y\times(C/X),T(X)\times(C/X)\bigr)
$$

as ambient topological pairs. If $T(X)$ is dense in $Y$, then $S(C)$
is dense in $Z$. For every nonzero countable ordinal $\eta$, the two
ranges have the same membership in $\boldsymbol\Sigma^0_\eta$, $\boldsymbol\Pi^0_\eta$, and
$D(\boldsymbol\Pi^0_\eta)$ in their respective ambient spaces.
:::

:::{prf:proof}
Put

$$
 L=\{(Tx,-x):x\in X\},\qquad Z=(Y\oplus_1 C)/L,
$$

and define $j(y)=[y,0]$ and $S(c)=[0,c]$. The graph $L$ is closed:
convergence of its second coordinates forces convergence in the
closed subspace $X$, and continuity of $T$ determines the first
coordinate. Thus $Z$ is Banach and separable. For every $x\in X$,

$$
 \|y\|\leq\|y-Tx\|+\|T\|\|x\|
 \leq\max(1,\|T\|)(\|y-Tx\|+\|x\|).
$$

Taking the infimum over $x$ proves that $j$ has closed range and a
bounded inverse on that range. If $S(c)=0$, then
$(0,c)=(Tx,-x)$ for some $x$, and injectivity of $T$ gives $c=0$.
Also $j(Tx)=S(x)$.

Write $Q=C/X$, with quotient map $q:C\to Q$. The map

$$
 \pi:Z\to Q,\qquad \pi([y,c])=q(c)
$$

is a bounded surjection with kernel $j(Y)$, since
$[y,c]=[y+Tc,0]$ when $c\in X$. By the Bartle–Graves theorem
(Theorem 4, p. 404, and Corollary, p. 407 of {cite}`BartleGraves1952`), choose a continuous right inverse $b:Q\to C$
of $q$, with $b(0)=0$. Define

$$
 F:Y\times Q\to Z,\qquad F(y,u)=j(y)+S(b(u)).
$$

This is a homeomorphism with inverse

$$
 z\longmapsto
 \left(j^{-1}\bigl(z-S(b(\pi z))\bigr),\pi z\right).
$$

The first coordinate is defined because its argument lies in
$\ker\pi=j(Y)$; the displayed inverse is continuous.

If $F(y,u)=S(c)$, applying $\pi$ gives $c-b(u)=x\in X$, and then
$j(y)=S(x)=j(Tx)$. Conversely $F(Tx,u)=S(x+b(u))$. Thus

$$
 F^{-1}(S(C))=T(X)\times Q.
$$

This also proves the density assertion. Each stated Borel class is
preserved by taking the product with $Q$, by inverse image under
projection, and the converse follows by restriction to
$Y\times\{0\}$. Transporting by $F$ proves the last assertion.
:::

:::{prf:corollary} Lower additive classes on the Cantor domain, Corollary 10.11 of {cite}`LupiniAFSpectra2026`
:label: cor-afs-lr-cor-cantor

For every nonzero countable successor ordinal $\beta$ there are a
separable real Banach space $Z_\beta$ and an injective bounded operator
$S_\beta:C(2^{\mathbb N},\mathbb R)\to Z_\beta$ with dense range $N_\beta$ satisfying

$$
 N_\beta\in\boldsymbol\Sigma^0_{1+\beta+1}(Z_\beta)
             \setminus\boldsymbol\Pi^0_{1+\beta+1}(Z_\beta).
$$

The pair has Solecki rank $\beta+1$,
$N_\beta\in\boldsymbol\Sigma^0_2(s_\beta^{N_\beta}(Z_\beta))$, and

$$
 \ell_{\mathrm{Ph}}(Z_\beta/N_\beta)=\beta+\tfrac12-\varepsilon.
$$
:::

:::{prf:proof}
The additive-range theorem (Theorem 21 of {cite}`LupiniCorrigendum2026`) supplies an injective
Banach operator with exact class
$\boldsymbol\Sigma^0_{1+\beta+1}\setminus\boldsymbol\Pi^0_{1+\beta+1}$. Replace its target
by the closure of its range. This preserves the exact class: passage
to a closed subspace preserves membership, while membership in the
smaller multiplicative class in that closed subspace would imply
the same membership in the original target.

By Banach–Mazur, its separable domain embeds as a closed subspace of
$C([0,1],\mathbb R)$. Pullback along a continuous surjection
$2^{\mathbb N}\to[0,1]$ embeds this space isometrically in $C(2^{\mathbb N},\mathbb R)$.
Apply {prf:ref}`prop-afs-lr-prop-pushout`. The resulting range has
the same exact ambient additive class. Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026` then determines its Solecki rank as $\beta+1$ and
its terminal class as $\boldsymbol\Sigma^0_2$ in the $\beta$-th stage.
{prf:ref}`prop-afs-successortest` gives the displayed phantom
length. Thus the rank and length are recovered from the exact Borel
class, without assuming that the nonlinear homeomorphism $F$
identifies canonical vector-space stages.
:::

:::{prf:proposition} LogicArtificialis, Corollary 10.11 of {cite}`LupiniAFSpectra2026`
:label: prop-la-afs-cantor

For every nonzero countable successor ordinal $\beta$ there are a separable real
Banach space $Z_\beta$ and an injective bounded operator
$S_\beta\colon C(2^{\mathbb{N}},\mathbb{R})\to Z_\beta$ with dense range $N_\beta$
such that $N_\beta\in\boldsymbol\Sigma^0_{1+\beta+1}(Z_\beta)\setminus
\boldsymbol\Pi^0_{1+\beta+1}(Z_\beta)$ and
$\ell_{\mathrm{Ph}}(Z_\beta/N_\beta)=\beta+\tfrac12-\varepsilon$
(Corollary 10.11 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-afs-lr-cor-cantor`.
:::

*Proof summary.* An injective operator between separable Banach spaces whose
range has exactly the additive class $\boldsymbol\Sigma^0_{1+\beta+1}$
(Theorem 21 of {cite}`LupiniCorrigendum2026`) is extended to the domain
$C(2^{\mathbb{N}},\mathbb{R})$ in the manner of the product decompositions of
operator images of Propositions 6.1 and 6.5(1) of {cite}`Banakh2000`, preserving its
ambient Borel class; the amended classification
(Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`) then gives the Solecki rank and the
length.

:::{prf:remark}
:label: rem-la-afs-lower-values

The lower fractional values $\sigma+\tfrac12-\varepsilon$ over countable successor
ordinals $\sigma$ are excluded for every separable unital C*-algebra and every
coordinate of every Cartan pair by {prf:ref}`thm-la-dlc-successor-exclusion`.
{prf:ref}`prop-la-afs-cantor` shows that this exclusion cannot follow from
the Banach space geometry of the incidence residuals alone, since operator ranges
on the domain $C(2^{\mathbb{N}},\mathbb{R})$ of incidence gradients take these
values; it rests on the two-point form of the incidence operator and its ambient
norm (Section 1 and Corollary 10.15 of {cite}`LupiniAFSpectra2026`). At a zero or limit
base there is no lower symbol, and the two upper values are told apart by terminal
$F_\sigma$ and terminal $D(\boldsymbol\Pi^0_2)\setminus\boldsymbol\Sigma^0_2$
membership.
:::

The intrinsic space in {prf:ref}`cor-afs-lr-cor-cantor` has property (V),
weakly sequentially complete dual, a copy of $c_0$, and nonseparable
bidual. Hence the conjunction of these four conditions is compatible
with every lower fractional residual value realised in
{prf:ref}`cor-afs-lr-cor-cantor`. Its Banach isomorphism type also occurs
as an incidence range: on $K=2^{\mathbb N}\sqcup\{p\}$ the star gradient

$$
 f\longmapsto(f(x)-f(p))_{x\in2^{\mathbb N}}
$$

maps onto $C(2^{\mathbb N},\mathbb R)$ and has a bounded right inverse. This
particular incidence range is closed. It is therefore the operator
and its ambient norm, rather than the intrinsic isomorphism type
alone, that distinguish incidence ranges from the abstract models and
permit the companion exclusion.

The available realisation tools have complementary roles. The
additive-range theorem (Theorem 21 of {cite}`LupiniCorrigendum2026`) establishes the exact
additive alternative and its terminal $F_\sigma$ condition.
Theorem 4.15 of {cite}`LupiniOperatorImages2026` additionally realises these
classes on a fixed $\ell^1$ domain in every infinite-dimensional
separable Banach target, with simultaneous compact tests of range
and ball membership. The operators may be chosen $r$-nuclear for
every $0<r\leq1$, with approximation numbers below any prescribed
positive sequence decreasing to zero. The ball tests use an
equivalent norm on $\ell^1$ fixed independently of the target;
the approximation numbers use its usual norm. These flexibility
properties do not impose the two-point incidence form.
The inverse-class and nuclear realisation
results of Section 7 of {cite}`LupiniOperatorImages2026`, based on Saint Raymond's criterion as stated in Theorem 2.9 of {cite}`LupiniOperatorImages2026`, prescribe ranks and multiplicative bounds but
do not choose the terminal additive or difference class.
{prf:ref}`prop-afs-lr-prop-pushout` supplies the independent change
of domain to $C(2^{\mathbb N},\mathbb R)$.

(sec-afs-incidence-structure-and-preceding-stage-tests)=
### Incidence structure and preceding-stage tests

For an operator from $C(K)$ into a continuous-function space, its
adjoint coordinate functionals are general measures. An incidence
presentation requires the special identity

$$
 T^*\delta_e=\delta_{s(e)}-\delta_{t(e)}.
$$ (eq-afs-lr-eq-two-dirac)

This identity expresses each coordinate functional as the difference
of two point evaluations. It is the incidence structure used by the
companion exclusion in {prf:ref}`thm-afs-lowerexclusion`.

:::{prf:remark} First-level and preceding-stage obstructions
:label: rem-afs-apelevel

For absolute derivation length, $1+\tfrac12-\varepsilon$ is excluded by the
shifted definition {eq}`eq-afs-ddef`, since there is no lower symbol
at residual base $0$. The absolute automorphism conclusion follows
from positive equality in {prf:ref}`prop-afs-inputs`(i). The
relative derivation dichotomy is {prf:ref}`thm-dlc-main-derivation`;
the cocycle argument is {prf:ref}`prop-dlc-relative-outer-diagonal-ape` and {prf:ref}`cor-dlc-relative-elliott-dichotomy`,
and the initial fractional exclusions are {prf:ref}`thm-dlc-cartan-refined-half-exclusion`.

For a residual pair with a putative lower value
$\sigma+\tfrac12-\varepsilon$, where $\sigma=\beta+1$, the relevant
preceding-stage test is $N\in\boldsymbol\Sigma^0_3(H_\beta)$, by
{eq}`eq-afs-lower-predecessor-sigma3`. A terminally small $c_0$-sequence
at that stage therefore excludes the lower value by
{prf:ref}`thm-afs-terminal-c0`. A witness at an arbitrary earlier
stage has no such consequence without an additional transport
argument.

The forced relations in {prf:ref}`prop-afs-lim-prop-relation-tower`
are compact symmetric relations, and need not themselves be groupoids.
Consequently a bounded field on a forced relation need not have
bounded path sums on its generated equivalence relation. This limits
a direct reuse of a groupoid bounded-primitive argument. The compact
graph separation and tower transport in Theorem 5.1 of {cite}`LupiniCartanLength2026`
supply the additional incidence argument needed for the exclusion.
:::

:::{prf:remark} Bounded variation is not enough
:label: rem-afs-bvcube

Suppose that $s_1^N(P)\ne N$. By
{prf:ref}`lem-afs-fsigmatest`, choose
$g\in\overline{B_N}^{\,P}\setminus N$ and approximants $f_k\in B_N$
with $f_k\to g$ in $P$. They have no intrinsically Cauchy
subsequence: completeness of $N$ and continuity of its inclusion
would otherwise place $g$ in $N$. Thus $\{f_k:k\geq1\}$ is not
intrinsically totally bounded. It has a uniformly separated
subsequence, from which we can select a further subsequence such that

$$
 \inf_k\|f_{k+1}-f_k\|_N>0,\qquad
 \sum_k\|f_{k+1}-f_k\|_P<\infty.
$$

For the second condition it suffices to arrange
$\|f_k-g\|_P\leq2^{-k}$ along the separated subsequence.

Put $u_k=f_{k+1}-f_k$. The partial sums
$S_m=\sum_{k\leq m}u_k=f_{m+1}-f_1$ satisfy $\|S_m\|_N\leq2$.
For finitely supported scalars $a=(a_k)$, Abel summation gives

$$
 \left\|\sum_k a_ku_k\right\|_N
 \leq2\left(|a_1|+\sum_{k\geq1}|a_{k+1}-a_k|\right)
 =2\|a\|_{\mathrm{bv}},
$$

where $a_k=0$ beyond its support. This is a bounded-variation
estimate, and does not give an estimate in $\|a\|_\infty$.
Bounded-variation constructions also occur in the additive operator
ranges of Theorem 4.15 of {cite}`LupiniOperatorImages2026`.
:::

(sec-afs-transfer-and-exclusion-across-the-classes)=
### Transfer and exclusion across the classes

:::{prf:remark} Transfer of positive values
:label: rem-afs-residual

{prf:ref}`prop-afs-universalaf` and
{prf:ref}`cor-afs-universal-fell-structure` give every realised positive
absolute value $v$ a standard AF realisation with quintuple
$\Delta_5(v)$ and $2$-subhomogeneous Fell ambient algebra. Such a
pair is both a Kumjian pair and a Cartan pair. Conversely, a constant
Cartan quintuple $\Delta_5(v)$ has absolute derivation length $v$
as its third coordinate. Thus the positive constant realisation
problem is the same in all these classes. For a countable successor
$\sigma\geq2$, {prf:ref}`thm-afs-lowerexclusion` excludes
$v=\sigma+\tfrac12-\varepsilon$ from every one of them.
:::

(sec-afs-the-final-excluded-values)=
### The final excluded values

We restate the companion exclusion in terms of the residual pairs
and ambient tests used in this section.

:::{prf:corollary} Exclusion of the remaining lower values, Corollary 10.15 of {cite}`LupiniAFSpectra2026`
:label: cor-afs-remaining

Let $\sigma\geq2$ be a countable successor ordinal and let
$v=\sigma+\tfrac12-\varepsilon$. No separable unital AF algebra has $d(A)=v$:
whenever the inner derivation pair of such an algebra has Solecki rank
$\beta+1$, where $\sigma=1+\beta$, with terminal denominator in
$\boldsymbol\Sigma^0_2(H_\beta)$, that denominator fails the ambient additive test,
and $d(A)=\sigma+\tfrac12$. Equivalently, no standard AF pair,
no C*-diagonal in
a separable unital AF algebra and no Cartan subalgebra of one has
dynamical quintuple $\Delta_5(v)$; and no standard AF groupoid has a
real boundary pair $(P,N)$ of Solecki rank $\beta+1$ with
$N\in\boldsymbol\Sigma^0_2(H_\beta)$ and $N\in\boldsymbol\Sigma^0_{\sigma+1}(P)$.
:::

:::{prf:proof}
{prf:ref}`thm-afs-lowerexclusion` excludes $v$ from $d(A)$ for every
separable unital C*-algebra. The terminal and ambient reformulations
follow from {prf:ref}`prop-afs-successortest`; the consequences
for the diagonal classes also follow from {prf:ref}`rem-afs-residual`.
:::

(sec-afs-encyclopaedia-proofs)=
## The notation of [](#sec-dynamical-spectra-af)

In the notation of this section, $d(A)=\ell_{\operatorname{aut}}(A)$ and
$q(A)=\ell_{\operatorname{Aut}}(A)$, by {eq}`eq-afs-ddef`, {eq}`eq-afs-qdef` and
{prf:ref}`def-la-dynamical-length`, and the quintuple
{eq}`eq-afs-elldef` is the dynamical length of
{prf:ref}`def-la-dlc-dynamical-length`. A C*-algebra satisfying Fell's
condition in the sense of [](#sec-afs-structural-realizations) is a Fell
algebra ({prf:ref}`def-fell-algebra`), and standard AF pairs are those of
{prf:ref}`def-standard-af-diagonal`.
