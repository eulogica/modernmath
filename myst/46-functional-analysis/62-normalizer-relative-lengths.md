(sec-normalizer-relative-lengths)=
# Normaliser correction and relative lengths

The derivation and automorphism lengths of [](#sec-derivation-automorphism-length)
measure how far the inner derivations and automorphisms of a separable unital
C*-algebra $A$ are from being closed. When $A$ comes with a maximal abelian
subalgebra $B$ ({prf:ref}`def-masa`), the same can be asked of the
derivations and automorphisms that respect $B$. LogicArtificialis introduces the
$B$-invariant derivation length and the $B$-fixed and $B$-invariant automorphism
lengths ({prf:ref}`def-nrl-relative-derivation-length`
and {prf:ref}`def-nrl-relative`), for a Cartan subalgebra the relative lengths of
{prf:ref}`def-la-dlc-relative-lengths`, and compares them with the absolute
ones. The main analytic tool is *normaliser correction*
({prf:ref}`def-nrl-normalizer-correction`): a unitary whose inner automorphism
is uniformly close to an automorphism preserving $B$ is close to a unitary
normaliser of $B$. The results of this section, from a preprint of
LogicArtificialis posted on Zenodo {cite}`LupiniNormalizer2026`, give a uniform gap
for the normalisers of every masa; characterise normaliser correction by a closedness
condition and establish it, together with metric normality, for every Cartan
subalgebra; show that the relative and absolute lengths of a Cartan pair agree from
the first level on and exclude the values $1/2+\varepsilon$ and $3/2-\varepsilon$
below it; and prove a dichotomy for a Cartan pair: either every relative derivation
is inner, or the pair has the diagonal APE property
({prf:ref}`def-nrl-diagonal-ape`), which follows in particular from a
non-Hausdorff primitive spectrum and from primeness without simplicity. The preprint
has not been refereed; its proofs are reproduced in
[](#sec-proofs-normalizer-relative-lengths).

The notions used below are defined in the reproduced part: the quotient groups and
their topologies in [](#sec-nrl-notation), the unique extension property,
local closure, metric normality, regular masas, Cartan subalgebras and normaliser
correction in [](#sec-nrl-normalizer-sheets)–[](#sec-nrl-normalizer-correction),
the relative lengths in [](#sec-nrl-relative-derivation-length), and exact
twists and diagonal APE in [](#sec-nrl-exact-twists-and-inner-exact-groupoids)
and [](#sec-nrl-diagonal-ape-and-outer-derivations). A Cartan subalgebra in the sense
of {prf:ref}`def-nrl-Cartan` is one in the sense of
{prf:ref}`def-cartan-subalgebra`.

:::{prf:theorem} LogicArtificialis {(Theorem 3.2 of {cite}`LupiniNormalizer2026`)}
:label: thm-nrl-normalizer-gap

With the notation of [](#sec-nrl-notation), let $A$ be a separable unital C*-algebra, let $D\subseteq A$ be a masa, and let $u\in U(A|D)\setminus U(D)$. There is a
character $\chi $ of $D$ such that

$$
\Vert u-d\Vert ^{2}\geq 1+|\chi (d)|^{2}\qquad (d\in D).
$$ (eq-nrl-normalizer-gap)

Consequently

$$
\mathrm{dist}(u,D)\geq 1,\qquad \mathrm{dist}(u,ZA)\geq 1,\qquad \Vert
u-\lambda 1\Vert \geq \sqrt{1+|\lambda |^{2}},
$$

for $\lambda \in \mathbb{C}$, and in particular $\Vert u-1\Vert \geq \sqrt{2}
$.
:::

*Proof summary.* Evaluation at a point that the homeomorphism induced by $u$ on the spectrum of $D$ moves extends to a state of $A$, which vanishes on $u$ ({prf:ref}`lem-nrl-normalizer-state`). The gap makes the Weyl group $U(A|D)/U(D)$ discrete, and countable when $A$ is separable. The proof is in [](#sec-nrl-normalizer-sheets).

:::{prf:theorem} LogicArtificialis {(Theorem 3.12 of {cite}`LupiniNormalizer2026`)}
:label: thm-nrl-local-closure-characterization

With the notation of [](#sec-nrl-notation), suppose that $A$ is a separable
unital C*-algebra and that $D\subseteq A$ is a masa with the unique
extension property in $A$. The following are equivalent:

1. $D$ satisfies (LC);
2. there is $\eta >0$ such that the closure

   $$
   \overline{\{\mathrm{Ad}(v):v\in U(A),\ \Vert v-1\Vert\leq\eta\}}^{\mathrm{Ph}^{1}\mathrm{Aut}(A)}
   $$

   in $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ is contained in $\mathrm{Inn}(A) $;
3. $\mathrm{Inn}\left( A\right) $ is $\boldsymbol{\Sigma }_{2}^{0}$ in $\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right) $, with respect to the uniform
   topology;
4. $A$ has automorphism length at most $3/2$.

Moreover, if $\varepsilon $ witnesses (LC), then one may take $\eta
=\varepsilon /3$ in (2).
:::

*Proof summary.* The proof is in [](#sec-nrl-local-closure).

:::{prf:theorem} Unitisations of dual C*-algebras; LogicArtificialis {(Theorem 4.7 of {cite}`LupiniNormalizer2026`)}
:label: thm-nrl-compact-sum-uep

Let $\Lambda$ be a nonempty set and, for every $\alpha\in\Lambda$, let $H_{\alpha}$ be a nonzero Hilbert space. Put

$$
J=\bigoplus_{\alpha\in\Lambda}K(H_{\alpha}),\qquad A=\widetilde{J},
$$

where $K(H_{\alpha})$ denotes the algebra of compact operators on $H_{\alpha} $, the direct sum is the $c_{0}$-direct sum, and $\widetilde{J}$
denotes the unitisation. Then every masa $B\subseteq A$ has the unique
extension property. Consequently, every masa in $A$ satisfies metric
normality with constant $1$.
:::

*Proof summary.* The proof is in [](#sec-nrl-dixmier).

:::{prf:theorem} LogicArtificialis {(Theorem 4.18 of {cite}`LupiniNormalizer2026`)}
:label: thm-nrl-nc-characterization

With the notation of [](#sec-nrl-notation), let $A$ be a separable unital C*-algebra and
let $B\subseteq A$ be a unital C*-subalgebra. Then the following are
equivalent:

1. $B$ satisfies the normaliser-correction property (NC);
2. $\mathrm{Aut}(A\Vert B)=\langle \mathrm{Inn}(A),\mathrm{Aut}(A|B)\rangle $ is closed in $\mathrm{Aut}(A)$ for the uniform topology.
:::

*Proof summary.* The proof is in [](#sec-nrl-normalizer-correction).

:::{prf:corollary} LogicArtificialis {(Corollary 4.24 of {cite}`LupiniNormalizer2026`)}
:label: cor-nrl-cartan-nc

Suppose that $A$ is a separable unital C*-algebra and
that $B\subseteq A$ is a Cartan subalgebra. Then:

1. $B$ satisfies metric normality with constant $1$;
2. $B$ has the normaliser-correction property.
:::

*Proof summary.* By Renault's reconstruction theorem ({prf:ref}`thm-renault-cartan`) the pair is a reduced twisted groupoid C*-algebra of an effective étale groupoid with its diagonal, and in that model an inner automorphism within $\delta<1$ of an automorphism preserving the diagonal is implemented by a unitary within $2\delta$ of a unitary normaliser ({prf:ref}`thm-nrl-effective-twist-nc`). The same groupoid analysis gives metric normality with constant $1$. The proof is in [](#sec-nrl-normalizer-correction-for-cartan-subalgebras).

:::{prf:theorem} LogicArtificialis {(Theorem 5.10 of {cite}`LupiniNormalizer2026`)}
:label: thm-nrl-main-derivation

Let $A$ be a separable unital C*-algebra and let
$B\subseteq A$ be a regular masa satisfying metric normality and such that
there exists a conditional expectation $E:A\rightarrow B$. Then exactly one
of the following holds:

1. $\ell _{\mathrm{aut}}\left( A|B\right) =\ell _{\mathrm{aut}}\left(
   A\right) $;
2. $\ell _{\mathrm{aut}}\left( A|B\right) =0$ and $\ell _{\mathrm{aut}}\left( A\right) =1$.

The second alternative occurs precisely when $A$ has an outer bounded $\ast $-derivation while every bounded $\ast $-derivation of $A$ mapping $B$ into $B $ is of the form $\mathrm{ad}(b)$ for some $b\in iB_{\mathrm{sa}}$.
:::

*Proof summary.* The proof is in [](#sec-nrl-relative-derivation-length).

:::{prf:corollary} LogicArtificialis {(Corollary 5.27 of {cite}`LupiniNormalizer2026`)}
:label: cor-nrl-automorphism-main

Let $A$ be a separable unital C*-algebra and let $D\subseteq A$ be
a Cartan subalgebra. Then all conclusions of
{prf:ref}`prop-nrl-relative-basic-comparisons` and
{prf:ref}`thm-nrl-automorphism-main` and
{prf:ref}`thm-nrl-high-relative-collapse` apply to $(A,D)$.
In particular,

$$
\ell_{\mathrm{Aut}}^{D}(A)\leq\ell_{\mathrm{Aut}}(A|D)
\leq\ell_{\mathrm{Aut}}(A).
$$

At and above $1$ the two relative automorphism lengths agree.
All five global lengths agree there by
{eq}`eq-nrl-cartan-high-five-lengths`, and all five canonical stagewise
lengths agree at every positive stage.
:::

*Proof summary.* The relative comparison maps combine with the stagewise equality of the absolute lengths in the companion preprint (Proposition 9.28 and Theorem 9.29 of {cite}`LupiniDerivationLength2026v3`). The proof is in [](#sec-nrl-fixed-and-invariant-automorphism-lengths).

:::{prf:corollary} Relative separability and the additive collapse; LogicArtificialis {(Corollary 6.14 of {cite}`LupiniNormalizer2026`)}
:label: cor-nrl-relative-elliott-dichotomy

With the notation of [](#sec-nrl-notation), let $(A,D)$ be a separable unital Cartan pair. The following are equivalent:

1. $\mathrm{out}(A|D)=0$;
2. $\mathrm{aut}(A|D)$ is separable for the operator norm;
3. $(A,D)$ does not have the diagonal APE property;
4. $\mathrm{Inn}^D(A)$ is $\boldsymbol{\Sigma}^0_3$ in
   $\mathrm{Aut}^D(A)$;
5. $\mathrm{Inn}^D(A)$ is $\boldsymbol{\Sigma}^0_2$ in
   $\mathrm{Aut}^D(A)$;
6. $\mathrm{Inn}(A|D)$ is $\boldsymbol{\Sigma}^0_3$ in
   $\mathrm{Aut}(A|D)$;
7. $\mathrm{Inn}(A|D)$ is $\boldsymbol{\Sigma}^0_2$ in
   $\mathrm{Aut}(A|D)$.

In particular, neither relative automorphism length is $3/2-\varepsilon$.
:::

*Proof summary.* A relative outer derivation gives a bounded cocycle at positive distance from the image of the unit ball under the real coboundary map; monotone continuous approximants of a lower semicontinuous primitive and Rosenthal's disjointness lemma then select positive increments that separate an $\ell^\infty$-cube, which yields a diagonal APE sequence. No exactness or residual topological principality is used. The proof is in [](#sec-nrl-diagonal-ape-and-outer-derivations).

:::{prf:theorem} Non-Hausdorff spectra under diagonal ideal generation; LogicArtificialis {(Theorem 6.19 of {cite}`LupiniNormalizer2026`)}
:label: thm-nrl-diagonal-generation-nonhausdorff-ape

Let $(A,D)$ be a separable
unital Cartan pair satisfying

$$
I=\langle I\cap D\rangle_A\qquad(I\triangleleft A).
$$ (eq-nrl-all-ideals-diagonal-generated)

If $\mathrm{Prim}(A)$ is non-Hausdorff, then $(A,D)$ has the diagonal APE
property.
:::

*Proof summary.* The proof is a diagonal form of the central-sequence argument of Akemann and Pedersen {cite}`AkemannPedersen1979`, and is in [](#sec-nrl-diagonal-ape-and-outer-derivations).

:::{prf:corollary} Inner exact groupoids and arbitrary twists; LogicArtificialis {(Corollary 6.24 of {cite}`LupiniNormalizer2026`)}
:label: cor-nrl-inner-exact-reference-twist

With the notation of [](#sec-nrl-exact-twists-and-inner-exact-groupoids), let $(A,D)$ be a separable unital
Cartan pair whose Weyl groupoid $G$ is residually topologically principal
and inner exact. Then all conclusions of {prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero` hold for $(A,D)$, without
requiring exactness of its chosen Weyl twist.
:::

*Proof summary.* The trivial twist of an inner exact groupoid is an exact reference twist; the proof treats such a twist first, for which every proper quotient pair is Cartan, and then transfers the diagonal APE property and the vanishing of absolute derivations between twists. The proof is in [](#sec-nrl-transfer-between-twists-and-the-main-theorem).

:::{prf:theorem} Exclusion of the initial relative fractional values; LogicArtificialis {(Theorem 7.8 of {cite}`LupiniNormalizer2026`)}
:label: thm-nrl-no-relative-refined-half

Let $(A,D)$ be a separable unital
Cartan pair. Then

$$
\ell_{\mathrm{Aut}}(A|D),\ \ell_{\mathrm{Aut}}^D(A)
\notin\{\tfrac12+\varepsilon,\tfrac32-\varepsilon\}.
$$

Consequently, the relative forward comparisons

$$
\ell_{\mathrm{aut}}(A|D) \leq\ell_{\mathrm{Aut}}^D(A) \leq\ell_{\mathrm{Aut}}(A|D)
$$ (eq-nrl-cartan-forward-comparison)

hold without exception.
:::

*Proof summary.* The proof combines the diagonal dichotomy with the corrected classification of the complexity of cosets, and is in [](#sec-nrl-the-initial-fractional-values).

:::{prf:theorem} Prime nonsimple Cartan pairs; LogicArtificialis {(Theorem 7.9 of {cite}`LupiniNormalizer2026`)}
:label: thm-nrl-prime-nonsimple-diagonal-ape

Let $A$ be a separable unital prime
nonsimple C*-algebra, and let $D\subseteq A$ be a Cartan subalgebra. Then $(A,D)$ has the diagonal APE property. In particular,

$$
\ell_{\mathrm{Aut}}^{D}(A)\geq1, \qquad \ell_{\mathrm{Aut}}(A|D)\geq1.
$$
:::

*Proof summary.* A primitive-quotient visibility theorem gives the diagonal APE property whenever some nonsimple primitive quotient has a proper ideal meeting the image of $D$. The proof is in [](#sec-nrl-the-initial-fractional-values).

(sec-proofs-normalizer-relative-lengths)=
## Proofs: normaliser correction and relative lengths

This subsection and the six that follow reproduce, from the preprint of
LogicArtificialis {cite}`LupiniNormalizer2026` in its version of 10 September 2026, the
proofs of the results stated above. The text is that of the preprint, with British
spelling: its sections appear as subsections, its macros are expanded, its labels
renamed, and its tables are ruled with plain lines; its introduction, whose results
are summarised above, is left out, with the acknowledgments it contains. The preprint
has not been refereed. Its Theorems 3.2, 3.12, 4.7, 4.18, 5.10, 6.19, 7.8 and 7.9 and
its Corollaries 4.24, 5.27, 6.14 and 6.24 are the results stated above; they are not
stated again, and the proofs that the preprint gives of them are their proofs.
The later sections use throughout the notation of [](#sec-nrl-notation) for
the groups of automorphisms and derivations relative to a subalgebra. As the
encyclopaedia requires a statement to name the place that fixes its notation,
{prf:ref}`lem-nrl-phantom-vs-delta` and {prf:ref}`lem-nrl-borel-vs-phantom` and
{prf:ref}`cor-nrl-delta-transfer` open with “With the notation of
Section …”, the second with the hypothesis on $K$ and $G$ that its section fixes;
the deduction of {prf:ref}`cor-nrl-delta-transfer` from
{prf:ref}`lem-nrl-phantom-vs-delta`, which the preprint leaves out, is written as its
proof; and the reference in the proof of {prf:ref}`lem-nrl-inner-exact-diagonal-ideals`
to the paragraph that recalls the order-lifting property (AP1), before the proof of
{prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero`, says that it only points
there.

(sec-nrl-phantom-groups)=
## Phantom spaces and complexity

We recall the terminology and notation for homogeneous spaces with a Polish
cover used in {cite}`LupiniDerivationLength2026v3`. The classification statements
below use Amended Theorem 6.1 of {cite}`LupiniErratum2026`, including
the successor additive alternatives. The construction of the canonical
Solecki subgroups and the equality of the Solecki and Saint-Raymond ranks
are as in {cite}`LupiniJEMS2026`.

(sec-nrl-ordinal-notation)=
### Ordinal notation

We use $\mathbb N=\{0,1,2,\ldots\}$ for sequence indices. For a normed
space $E$, $\mathrm{Ball}(E)$ is its closed unit ball, while
$\mathrm{Ball}_r(E)=\{x\in E:\|x\|<r\}$ is an open ball.

Let $\omega$ and $\omega_1$ be the first infinite and first uncountable
ordinals. The set $\omega_1[1/2]$ contains $\alpha$ and $\alpha+1/2$ for
every countable ordinal $\alpha$, ordered by

$$
\alpha<\alpha+\frac12<\alpha+1.
$$

The set $\omega_1^{\mathrm{Ph}}$ additionally contains
$\alpha+1/2+\varepsilon$ for every countable ordinal $\alpha$ and
$\sigma+1/2-\varepsilon$ for every countable successor ordinal $\sigma$.
For $\lambda$ zero or limit and $\sigma$ a successor, the ordering is

$$
\lambda<\lambda+\frac12<\lambda+\frac12+\varepsilon<\lambda+1,
$$

$$
\sigma<\sigma+\frac12-\varepsilon<\sigma+\frac12
       <\sigma+\frac12+\varepsilon<\sigma+1.
$$

Addition on the left by a countable ordinal is extended by

$$
\beta+(\alpha+1/2)=(\beta+\alpha)+1/2,\qquad
\beta+(\alpha+1/2\pm\varepsilon)
   =(\beta+\alpha)+1/2\pm\varepsilon
$$

whenever the displayed symbols are defined. We abbreviate
$\alpha+3/2-\varepsilon=(\alpha+1)+1/2-\varepsilon$.
These are formal arithmetic conventions; they do not assert an exact
length formula for passing to a phantom subspace.

The subset $\omega_1^{\boldsymbol{\Delta}}$ consists of all elements of
$\omega_1^{\mathrm{Ph}}$ except $\sigma+1/2+\varepsilon$ for successor
ordinals $\sigma$.

(sec-nrl-complexity-classes-and-borel-length)=
### Complexity classes and Borel length

For a countable ordinal $\xi$, write
$D(\boldsymbol{\Pi}^0_\xi)$ for the pointclass consisting of intersections
of a $\boldsymbol{\Pi}^0_\xi$ set and a
$\boldsymbol{\Sigma}^0_\xi$ set. For $\lambda$ zero or limit, $n<\omega$,
and an offset for which the index is defined, assign the pointclass

$$
\Gamma_{\lambda+n+i}:=
\begin{cases}
\boldsymbol{\Pi}^0_{1+\lambda},&n=0,\ i=0,\\
\boldsymbol{\Sigma}^0_{1+\lambda+1},&n=0,\ i=1/2,\\
D(\boldsymbol{\Pi}^0_{1+\lambda+1}),&n=0,\ i=1/2+\varepsilon,\\
\boldsymbol{\Pi}^0_{1+\lambda+n+1},&n\geq1,\ i=0,\\
\boldsymbol{\Pi}^0_{1+\lambda+n+1}\cup
 \boldsymbol{\Sigma}^0_{1+\lambda+n+1},&n\geq1,\ i=1/2-\varepsilon,\\
D(\boldsymbol{\Pi}^0_{1+\lambda+n+1}),
 &n\geq1,\ i\in\{1/2,1/2+\varepsilon\}.
\end{cases}
$$

The lower fractional row assigns the union of the multiplicative class
already assigned at the preceding integer index and the successor additive
class; with this convention the family $(\Gamma_\xi)_\xi$ is increasing.
Unlike the other assigned classes, $\Gamma_{\sigma+1/2-\varepsilon}$ is
self-dual at a successor $\sigma$; accordingly the convention below for the
complexity class of a set applies only to the non-self-dual classes, and an
exact Borel class $\sigma+1/2-\varepsilon$ means membership in
$\Gamma_{\sigma+1/2-\varepsilon}$ together with failure of membership in
$\Gamma_\sigma$, that is, membership in
$\boldsymbol{\Sigma}^0_{1+\sigma+1}\setminus\boldsymbol{\Pi}^0_{1+\sigma+1}$.

The *Borel class* of a Borel subset $A$ of a Polish space $X$ is the
least $\xi\in\omega_1^{\mathrm{Ph}}$ such that $A\in\Gamma_\xi(X)$.
Since $\Gamma_{\sigma+1/2}=\Gamma_{\sigma+1/2+\varepsilon}$ at a successor
$\sigma$, every Borel class belongs to
$\omega_1^{\boldsymbol{\Delta}}$. When we say that the *complexity
class* of $A$ is a nonselfdual pointclass $\Gamma$, we mean that
$A\in\Gamma(X)$ and $A\notin\check\Gamma(X)$, where
$\check\Gamma$ is the class of complements of elements of $\Gamma$.

(sec-nrl-polish-cover)=
### Homogeneous spaces with a Polish cover

A *Polish subgroup* of a Polish group $G$ is a subgroup $N$ that
admits a Polish group topology making the inclusion into $G$ continuous.
This topology is unique and need not be the subspace topology. Such
subgroups are traditionally called *Polishable*; in particular,
they are Borel subsets of $G$.

A *homogeneous space with a Polish cover* is the pointed coset space
$G/N$, with distinguished point $\ast=N$. A homogeneous subspace with
a Polish cover is $H/N$, where $H$ is a Polish subgroup of $G$ containing
$N$. Its Borel class in $G/N$ is the Borel class of $H$ in $G$.
The *Borel length*
$\ell_{\boldsymbol{\Delta}}(G/N)$ is the Borel class of $N$ in $G$,
equivalently the Borel class of $\{\ast\}$ in $G/N$.
When $N$ is normal, $G/N$ is a *group with a Polish cover*.
It is a *phantom Polish group* when $N$ is dense in $G$.

A function $\varphi:G/N\to H/M$ is *Borel-definable* if it admits
a Borel lift $f:G\to H$, that is,
$f(x)M=\varphi(xN)$ for every $x\in G$.
A Borel-definable bijection has a Borel-definable inverse
{cite}`LupiniErratum2026`.
Groups with a Polish cover and Borel-definable homomorphisms form a
category, identified with the exact completion of the category of
Polish groups and continuous homomorphisms {cite}`LupiniExactCompletion2026`.

A *Banach space with a Polish cover* is a quotient $V/L$ of a
separable Banach space by a linear subspace which is itself separable
Banach for a possibly finer topology making the inclusion continuous.
It is a *phantom Banach space* when $L$ is dense in $V$.
The analogous terminology for Fréchet spaces is used at limit stages.
The additive groups of these spaces are groups with a Polish cover, and
bounded linear lifts are continuous homomorphic lifts. Consequently
the comparisons below apply to these spaces.

:::{prf:definition}
:label: def-nrl-airomorphism

A function between homogeneous spaces with a Polish cover is an
*airomorphism* if it admits a lift which is a continuous group
homomorphism. It is an *iso-airomorphism* if it is a bijective
airomorphism whose inverse is also an airomorphism.
:::

(sec-nrl-phantom-subgroups)=
### Phantom subspaces

For every $\alpha<\omega_1$ there is a least homogeneous subspace with
a Polish cover of $G/N$ of Borel class at most $\alpha$:

$$
\mathrm{Ph}^{\alpha}(G/N)=G_\alpha/N,
\qquad G_\alpha=s_\alpha^N(G).
$$

Here $G_\alpha$ is the canonical *Solecki subgroup*.
One has $G_0=\overline N^{\,G}$; at successor indices it is the least
$\boldsymbol{\Pi}^0_{1+\alpha+1}$ Polish subgroup containing $N$, while
at a limit index its complexity is
$\boldsymbol{\Pi}^0_{1+\alpha}$. The least-subgroup description with
$\boldsymbol{\Pi}^0_{1+\alpha+1}$ also holds at zero and limit indices
(Theorem 5.4 of {cite}`LupiniJEMS2026`).
The subgroup $N$ is dense in every $G_\alpha$ for its canonical Polish
topology. Canonical iteration gives

$$
s_\eta^N(G_\beta)=G_{\beta+\eta}
$$

with the canonical topologies.

For the first stage one has

$$
s_1^N(G)=\bigcap_V\ \bigcup_{z_0,z_1\in N}
 \left(z_0\overline V^{\,G}\cap\overline V^{\,G}z_1\right),
$$ (eq-nrl-first-solecki-description)

where $V$ ranges over the identity neighbourhoods in the intrinsic
Polish topology of $N$
(Section 4 of {cite}`LupiniJEMS2026`).

:::{prf:lemma}
:label: lem-nrl-neighborhood-criterion

Let $N$ be a Polish subgroup of a Polish group $G$, and let $x\in G$.
If for every identity neighbourhood $V$ of $N$ there are $z_1,z_2\in N$
such that $z_1x\in\overline V^{\,G}$ and
$xz_2\in\overline V^{\,G}$, then $x\in s_1^N(G)$.
:::

:::{prf:proof}
The two assumptions place $x$ in
$z_1^{-1}\overline V^{\,G}\cap\overline V^{\,G}z_2^{-1}$.
Apply {eq}`eq-nrl-first-solecki-description`.
:::

The *Solecki rank* is

$$
\mathrm{rk}_{\mathrm S}(G/N)=\min\{\alpha:G_\alpha=N\}.
$$

It equals the *Saint-Raymond rank*, the least $\alpha$ such that
every open subset of the Polish group $N$ is $N\cap A$ for some
$A\in\boldsymbol{\Sigma}^0_{1+\alpha}(G)$
(Theorem 7.2 of {cite}`LupiniJEMS2026`).

Following {cite}`LupiniDerivationLength2026v3`, the *phantom length*
$\ell_{\mathrm{Ph}}(G/N)\in\omega_1^{\mathrm{Ph}}$ is characterised by

$$
\begin{aligned}
\ell_{\mathrm{Ph}}(G/N)\leq\alpha
 &\ \Longleftrightarrow\ G_\alpha=N,\\
\ell_{\mathrm{Ph}}(G/N)\leq\alpha+1/2
 &\ \Longleftrightarrow\ N\in\boldsymbol{\Sigma}^0_2(G_\alpha),\\
\ell_{\mathrm{Ph}}(G/N)\leq\alpha+1/2+\varepsilon
 &\ \Longleftrightarrow\ N\in D(\boldsymbol{\Pi}^0_2)(G_\alpha),\\
\ell_{\mathrm{Ph}}(G/N)\leq\sigma+1/2-\varepsilon
 &\ \Longleftrightarrow\
 \ell_{\boldsymbol{\Delta}}(G/N)\leq\sigma+1/2-\varepsilon,
\end{aligned}
$$

where the last line is imposed only for successor ordinals $\sigma$.
These conditions are compatible by the amended classification theorem.

:::{prf:lemma}
:label: lem-nrl-phantom-vs-delta

With the notation of [](#sec-nrl-phantom-subgroups), let $p=\ell_{\mathrm{Ph}}(G/N)$, $d=\ell_{\boldsymbol{\Delta}}(G/N)$,
and $r=\mathrm{rk}_{\mathrm S}(G/N)$. Then:

1. The rank $r$ is the least ordinal greater than or equal to $p$.
   If $p$ is an ordinal $\alpha$, then $r=d=\alpha$.
   If $r$ is zero or limit, then $p=d=r$.
   If $r=\alpha+1$, then $p=\alpha+1$ precisely when
   $N\notin D(\boldsymbol{\Pi}^0_2)(G_\alpha)$.
2. Suppose $r=\alpha+1$. If
   $N\in D(\boldsymbol{\Pi}^0_2)(G_\alpha)
   \setminus\boldsymbol{\Sigma}^0_2(G_\alpha)$, then
   $p=\alpha+1/2+\varepsilon$.
   If $N\in\boldsymbol{\Sigma}^0_2(G_\alpha)$, then
   $p=\alpha+1/2$ when $\alpha$ is zero or limit. At a successor
   $\alpha$, the two possibilities are

   $$
   p=\begin{cases}
   \alpha+1/2-\varepsilon,&
    N\in\boldsymbol{\Sigma}^0_{1+\alpha+1}(G),\\
   \alpha+1/2,&
    N\notin\boldsymbol{\Sigma}^0_{1+\alpha+1}(G).
   \end{cases}
   $$
3. One has $d=p$, except that $d=\sigma+1/2$ when
   $p=\sigma+1/2+\varepsilon$ for a successor ordinal $\sigma$.
:::

:::{prf:proof}
If $N$ is open, both lengths and the rank are zero. Otherwise apply
Amended Theorem 6.1 of {cite}`LupiniErratum2026`.
At rank $\lambda+n$, its cases (2a), (2b), and (2c) give respectively
the terminal multiplicative, difference, and zero-or-limit additive
alternatives. In case (2d), the ambient additive alternative gives
the lower fractional value, while the ambient difference alternative
with a terminal $\boldsymbol{\Sigma}^0_2$ subgroup gives the ordinary
half. Comparing the displayed pointclasses $\Gamma_\xi$ proves (3).
:::

:::{prf:corollary}
:label: cor-nrl-delta-transfer

With the notation of [](#sec-nrl-phantom-subgroups), define $\tau:\omega_1^{\mathrm{Ph}}\to\omega_1^{\boldsymbol{\Delta}}$ by

$$
\tau(p)=
\begin{cases}
\sigma+1/2,&p=\sigma+1/2+\varepsilon,
              \quad\sigma\text{ a successor ordinal},\\
p,&\text{otherwise}.
\end{cases}
$$ (eq-nrl-delta-transfer)

Then $\ell_{\boldsymbol{\Delta}}(G/N)=\tau(\ell_{\mathrm{Ph}}(G/N))$.
Moreover:

1. $\tau$ is monotone;
2. $\tau$ maps each interval $[\alpha,\alpha+1)$ into itself;
3. $\tau$ fixes every ordinal and every lower fractional value,
   and is the identity on $[\lambda,\lambda+1)$ for $\lambda$ zero or limit,
   and on $[0,1]$;
4. On a successor interval it identifies exactly the two values
   $\alpha+1/2$ and $\alpha+1/2+\varepsilon$; on a zero-or-limit interval
   it is injective.
:::

:::{prf:proof}
(Added for the encyclopaedia.) The equality $\ell_{\boldsymbol{\Delta}}(G/N)=\tau(\ell_{\mathrm{Ph}}(G/N))$ is {prf:ref}`lem-nrl-phantom-vs-delta`(3). By definition, $\tau$ moves only the values $\sigma+1/2+\varepsilon$ with $\sigma$ a successor ordinal, and sends each of them to $\sigma+1/2$, its immediate predecessor in $\omega_1^{\mathrm{Ph}}$ ([](#sec-nrl-ordinal-notation)); both lie in $[\sigma,\sigma+1)$. Hence $\tau$ is monotone and maps each interval $[\alpha,\alpha+1)$ into itself, which are (1) and (2). It fixes every other value, in particular every ordinal, every lower fractional value $\sigma+1/2-\varepsilon$, and every value in $[\lambda,\lambda+1)$ for $\lambda$ zero or limit; since $0$ is not a successor and $1$ is an ordinal, it is the identity on $[0,1]$, which is (3). On a successor interval it identifies exactly $\sigma+1/2$ and $\sigma+1/2+\varepsilon$, and on a zero-or-limit interval it is the identity, hence injective, which is (4).
:::

If $r=\mathrm{rk}_{\mathrm S}(G/N)$, canonical iteration gives

$$
\mathrm{rk}_{\mathrm S}(\mathrm{Ph}^\beta(G/N))
=\min\{\eta:\beta+\eta\geq r\}.
$$ (eq-nrl-phantom-rank-iteration)

It also gives the threshold equivalence

$$
\ell_{\mathrm{Ph}}(\mathrm{Ph}^\beta(G/N))\leq\eta+i
\quad\Longleftrightarrow\quad
\ell_{\mathrm{Ph}}(G/N)\leq\beta+\eta+i,
$$ (eq-nrl-phantom-threshold-iteration)

for ordinals $\beta,\eta$ and $i\in\{0,1/2,1/2+\varepsilon\}$.
For $i=0$ this is termination at the indicated stage, and for the
other offsets it is the same relative pointclass condition in
$G_{\beta+\eta}$. There is no analogous automatic equivalence for
the lower fractional offset: its definition involves the original
ambient Borel class. In particular, the identity
$\ell_{\mathrm{Ph}}(G/N)=\beta+
\ell_{\mathrm{Ph}}(\mathrm{Ph}^\beta(G/N))$ requires a separate argument.

(sec-nrl-comparison)=
### Comparison

:::{prf:lemma}
:label: lem-nrl-airo2

Let $G/N$ and $H/M$ be homogeneous spaces with a Polish cover, and let
$\varphi:G/N\to H/M$ be an injective Borel-definable pointed function.
Then

$$
\ell_{\boldsymbol{\Delta}}(G/N)
\leq\ell_{\boldsymbol{\Delta}}(H/M),
$$

with equality if $\varphi$ is bijective.
If a Borel lift $f:G\to H$ additionally satisfies

$$
f(xy)M=f(x)f(y)M\qquad(x,y\in G),
$$

then

$$
\ell_{\mathrm{Ph}}(G/N)\leq\ell_{\mathrm{Ph}}(H/M).
$$

In particular, this phantom-length inequality holds for injective
Borel-definable homomorphisms between groups with a Polish cover, and
it is an equality for bijective Borel-definable group homomorphisms.
:::

:::{prf:proof}
The Borel-length assertion is
Amended Theorem 3.3 of {cite}`LupiniErratum2026`; for a
bijection apply it also to the Borel-definable inverse.
Under the multiplicativity assumption, the corollary on nonnormal
subgroups and compatible lifts in that erratum maps each canonical
stage into the corresponding stage. Its restrictions induce coset
injections. Applying the Borel-length assertion at each stage transfers
the relative $\boldsymbol{\Sigma}^0_2$ and
$D(\boldsymbol{\Pi}^0_2)$ conditions. Stage inclusion transfers ordinal
termination, and the original ambient Borel-length inequality transfers
the lower fractional conditions. These are precisely the defining
conditions for phantom length. A bijective Borel-definable group
homomorphism has a Borel-definable inverse homomorphism, so applying
the inequality in both directions gives equality.
:::

:::{prf:lemma}
:label: lem-nrl-phantom-closed-subgroup

If $G/N$ is a group with a Polish cover and $H$ is a closed subgroup
of $G$, then

$$
\ell_{\mathrm{Ph}}(H/(N\cap H))\leq\ell_{\mathrm{Ph}}(G/N).
$$
:::

:::{prf:proof}
The inclusion $H\to G$ lifts an injective homomorphism of the quotient
groups, so {prf:ref}`lem-nrl-airo2` applies.
:::

:::{prf:lemma}
:label: lem-nrl-closed-ambient-solecki-invariance

Let $H$ be a closed subgroup of a Polish group $G$, and let $N$ be a
Polish subgroup of $H$. For every countable ordinal $\alpha$,

$$
s_\alpha^N(G)=s_\alpha^N(H)
$$

with the same canonical Polish topology. Consequently

$$
\ell_{\mathrm{Ph}}(G/N)=\ell_{\mathrm{Ph}}(H/N),\qquad
\ell_{\boldsymbol{\Delta}}(G/N)=\ell_{\boldsymbol{\Delta}}(H/N).
$$

Normality of $N$ is not required.
:::

:::{prf:proof}
The least-subgroup characterisation shows that $s_\alpha^N(G)$ is
contained in $H$. A $\boldsymbol{\Pi}^0_{1+\alpha+1}$ subset of the
closed subspace $H$ has the same pointclass in $G$, and restriction
also preserves this pointclass. Minimality in the two ambient groups
therefore gives equality of the subgroups. Uniqueness of the Polish
group topology making inclusion continuous identifies their topologies.
For a closed ambient subspace, additive pointclasses of level at least
two, multiplicative pointclasses of level at least one, and the
difference classes used here are preserved and reflected. Thus both the terminal relative conditions and
the ambient lower fractional conditions agree, proving both length
equalities.
:::

For a Polish subgroup $K$ of a Polish group $G$, put

$$
a(G/K)=\min\{\gamma:K\in\boldsymbol{\Sigma}^0_{1+\gamma}(G)\}.
$$

This is zero exactly when $K$ is open in $G$, equivalently when
$G/K$ is countable.

:::{prf:lemma}
:label: lem-nrl-borel-vs-phantom

With the notation of [](#sec-nrl-comparison), let $K$ be a Polish subgroup of a Polish group $G$. Suppose that $K$ is not open in $G$, and put
$p=\ell_{\mathrm{Ph}}(G/K)$. For $\lambda$ zero or limit and
$1\leq n<\omega$, one has

1. $a(G/K)=\lambda+1$ if and only if
   $p\in\{\lambda,\lambda+1/2\}$;
2. $a(G/K)=\lambda+2$ if and only if
   $p\in\{\lambda+1/2+\varepsilon,\lambda+3/2-\varepsilon\}$;
3. $a(G/K)=\lambda+n+2$ if and only if

   $$
   p\in\{\lambda+n,\lambda+n+1/2,\lambda+n+1/2+\varepsilon,
             \lambda+n+3/2-\varepsilon\}.
   $$
:::

:::{prf:proof}
Use {prf:ref}`lem-nrl-phantom-vs-delta` and the displayed definition of
$\Gamma_\xi$. An exact multiplicative or difference class at Borel
level $\zeta$ first belongs to the additive hierarchy at level
$\zeta+1$, while an exact additive class first belongs at level
$\zeta$. The zero-or-limit multiplicative classes, together with the
two additive alternatives and the difference alternatives of the
amended classification, give exactly the three displayed lists.
:::

:::{prf:lemma}
:label: lem-nrl-relative-open

Let $G/N$ be a group with a Polish cover, and suppose that $L$ is open
in the intrinsic Polish topology of $N$ and normal in $G$.
Write $p_L=\ell_{\mathrm{Ph}}(G/L)$, $p_N=\ell_{\mathrm{Ph}}(G/N)$,
and $d_L=\ell_{\boldsymbol{\Delta}}(G/L)$,
$d_N=\ell_{\boldsymbol{\Delta}}(G/N)$. Then:

1. $a(G/L)=a(G/N)$ and $p_L\leq p_N$.
2. If $p_N$ is an ordinal, then $p_L=p_N$. If neither denominator
   is open in $G$, the two phantom lengths belong to the same one of the
   sets in {prf:ref}`lem-nrl-borel-vs-phantom`, and satisfy $p_L\leq p_N$.
3. One has $d_L\leq d_N$, with equality if $d_N$ is an ordinal.
   More precisely, when the denominators are not open in $G$, $d_L$ and
   $d_N$ belong to the same one of the following sets, and $d_L\leq d_N$:

   $$
   \begin{gathered}
   \{\lambda,\lambda+1/2\},\\
   \{\lambda+1/2+\varepsilon,\lambda+3/2-\varepsilon\},\\
   \{\lambda+n,\lambda+n+1/2,\lambda+n+3/2-\varepsilon\}
   \quad(1\leq n<\omega),
   \end{gathered}
   $$

   where $\lambda$ is zero or limit. The relevant set is determined by
   the common additive index as in {prf:ref}`lem-nrl-borel-vs-phantom`.
:::

:::{prf:proof}
The subgroup $L$ is open in $G$ exactly when $N$ is open in $G$;
in that case every asserted length and additive index is zero.
Otherwise, choose countably many left coset representatives $x_m$ for
$L$ in $N$. For every $\gamma<\omega_1$ we claim

$$
L\in\boldsymbol{\Sigma}^0_{1+\gamma}(G)
\quad\Longleftrightarrow\quad
N\in\boldsymbol{\Sigma}^0_{1+\gamma}(G).
$$ (eq-nrl-relative-open-additive)

The forward implication follows from $N=\bigcup_m x_mL$.
Conversely, the assumed additive bound on $N$ gives Solecki rank at
most $\gamma$. Equality with the Saint-Raymond rank supplies
$A\in\boldsymbol{\Sigma}^0_{1+\gamma}(G)$ with $L=N\cap A$.
Finite intersections preserve this additive class, proving the claim.

For each $\alpha$, minimality gives a continuous inclusion
$s_\alpha^L(G)\subseteq s_\alpha^N(G)$. If $p_N\leq\alpha$, then
$s_\alpha^L(G)\subseteq N$. In its intrinsic topology $L$ is both open
and dense, hence equals $s_\alpha^L(G)$. Thus $p_L\leq\alpha$.
If $p_N\leq\alpha+1/2$ or $p_N\leq\alpha+1/2+\varepsilon$, then
$N$ belongs, respectively, to $\boldsymbol{\Sigma}^0_2$ or
$D(\boldsymbol{\Pi}^0_2)$ in $s_\alpha^N(G)$.
In either case its rank there is at most one. The Saint-Raymond
description therefore writes $L=N\cap A$ for an
$A\in\boldsymbol{\Sigma}^0_2(s_\alpha^N(G))$.
Intersecting with $A$ and restricting to $s_\alpha^L(G)$ preserves
each of these two relative pointclasses. This proves the corresponding
upper bound for $p_L$.
Finally, if $p_N=\sigma+1/2-\varepsilon$, then
$N\in\boldsymbol{\Sigma}^0_{1+\sigma+1}(G)$; by
{eq}`eq-nrl-relative-open-additive` the same holds for $L$, so
$p_L\leq\sigma+1/2-\varepsilon$ by the lower fractional definition.
All possible exact values of $p_N$ have now been considered, proving (1).

The common additive index and {prf:ref}`lem-nrl-borel-vs-phantom` put the
two phantom lengths in the same displayed set. In each such set an
ordinal, if present, is its least element. Thus $p_N$ ordinal and
$p_L\leq p_N$ force equality, proving (2).
Apply the monotone transfer rule $\tau$ to those sets to obtain (3).
:::

The lists in {prf:ref}`lem-nrl-relative-open` include lower fractional
alternatives in a different interval $[\alpha,\alpha+1)$ from their
predecessors. Thus this comparison does not establish invariance of
these intervals or an exact ordinal shift of phantom lengths.

:::{prf:proposition}
:label: prop-nrl-closed-product-comparison

Let $G/N$ be a group with a Polish cover, let $H$ be a closed subgroup
of $G$, and suppose that $HN$ is closed in $G$. Then

$$
\vartheta:H/(N\cap H)\longrightarrow HN/N,
\qquad h(N\cap H)\longmapsto hN
$$

is a bijective airomorphism, and it preserves both phantom length and
Borel length.
:::

:::{prf:proof}
The inclusion $H\to HN$ is a continuous homomorphic lift.
Apply {prf:ref}`lem-nrl-airo2` to the induced bijective group homomorphism.
:::

(sec-nrl-normalizer-gap)=
## Normaliser sheets and local closure

In this section, we fix the notation for the absolute and relative
derivation and automorphism spaces used throughout the paper. We then study
the unitary normaliser and its sheets, introduce the local-closure property,
and establish its connection with the automorphism length.

(sec-nrl-notation)=
### Notation

Throughout the paper, $B$ and $D$ denote unital C*-subalgebras of the
ambient algebra. We generally use $B$ in relative statements and use $D$
when emphasizing a distinguished diagonal, notably in the normaliser-sheet
and Cartan arguments. No additional property is encoded by the choice of
letter: commutativity, maximal abelianness, regularity, and the Cartan or
C*-diagonal hypotheses are always stated explicitly. All notation introduced
below for $B$ applies equally with $D$ in place of $B$.

Suppose that $A$ is a separable unital C*-algebra and that $B\subseteq A$ is
a unital abelian C*-subalgebra. We denote the centre of a C*-algebra $C$ by $ZC$; in particular, the centre of $A$ is $ZA$. Let $\mathrm{Aut}(A)$ be the group of
automorphisms of $A$, and let $\mathrm{aut}(A)$ be the real Banach space of
bounded $\ast $-derivations of $A$. For a skew-adjoint element $k\in iA_{\mathrm{sa}}$ put

$$
\mathrm{ad}(k):=[k,\mathord\cdot ],\qquad \mathrm{inn}(A):=\{\mathrm{ad}(k):k\in iA_{\mathrm{sa}}\}.
$$

The space $\mathrm{inn}(A)$ carries the quotient Polish topology induced by $iA_{\mathrm{sa}}/iZA_{\mathrm{sa}}$; it need not be norm closed in $\mathrm{aut}(A)$. Let $\mathrm{Ph}^{1}\mathrm{aut}(A)$ be its norm closure
in $\mathrm{aut}(A)$. Put

$$
\mathrm{out}(A):=\frac{\mathrm{aut}(A)}{\mathrm{inn}(A)}.
$$

One then lets

$$
\mathrm{Ph}^{1}\mathrm{out}\left( A\right) :=\frac{\mathrm{Ph}^{1}\mathrm{aut}\left( A\right) }{\mathrm{inn}\left( A\right) }
$$

which is a phantom Banach space with a Polish cover. The derivation length $\ell _{\mathrm{aut}}\left( A\right) $ of $A$ is defined to be $0$ if $\mathrm{out}\left(
A\right) =0$, and equal to $1+\ell _{\mathrm{Ph}}(\mathrm{Ph}^{1}\mathrm{out}\left( A\right) )$ otherwise; see Section 6 of {cite}`LupiniDerivationLength2026v3`.

Define now

$$
\mathrm{inn}\left( A|B\right) :=\mathrm{inn}\left( A\right) \cap \mathrm{aut}\left( A|B\right)
$$

and

$$
\mathrm{aut}\left( A|B\right) :=\left\{ \delta \in \mathrm{aut}\left(
A\right) :\delta \left( B\right) \subseteq B\right\} =\left\{ \delta \in
\mathrm{aut}\left( A\right) :\delta |_{B}=0\right\} \text{.}
$$

(Notice that the abelian C*-algebra $B$ has only trivial derivations {cite}`SingerWermer1955,Thomas1988`.) The space $\mathrm{aut}(A|B)$
is a norm-closed real subspace of $\mathrm{aut}(A)$, hence a Banach space,
and $\mathrm{inn}(A|B)$ carries the quotient Polish topology induced by

$$
i(B^{\prime }\cap A)_{\mathrm{sa}}/iZA_{\mathrm{sa}}\text{;}
$$

when $B$ is a masa, this reduces to $iB_{\mathrm{sa}}/iZA_{\mathrm{sa}}$.
In analogy with the absolute case, let $\mathrm{Ph}^{1}\mathrm{aut}(A|B)$ be
the norm closure of $\mathrm{inn}(A|B)$ in $\mathrm{aut}(A|B)$, with the
norm topology, and put

$$
\mathrm{Ph}^{1}\mathrm{out}(A|B):=\frac{\mathrm{Ph}^{1}\mathrm{aut}(A|B)}{\mathrm{inn}(A|B)}\text{,}
$$

which is a phantom Banach space with a Polish cover. {prf:ref}`lem-nrl-relative-derivation-first-stage` characterises $\mathrm{Ph}^{1}\mathrm{aut}(A|B)$ by point-norm approximation when $B$ is a regular masa that is
the range of a conditional expectation. Define also

$$
\mathrm{aut}\left( A\Vert B\right) :=\mathrm{inn}(A)+\mathrm{aut}(A|B)\text{.}
$$

Analogously, we define $U\left( A\right) $ to be the unitary group of $A$,
and $U\left( A|B\right) $ to be the closed subgroup consisting of those $u\in U\left( A\right) $ such that $uBu^{\ast }=B$. For $u\in U\left(
A\right) $, define the corresponding inner automorphism $\mathrm{Ad}\left(
u\right) :=u\left( \cdot \right) u^{\ast }$ of $A$. Define thus

$$
\mathrm{Inn}\left( A\right) :=\left\{ \mathrm{Ad}\left( u\right) :u\in
U\left( A\right) \right\} \text{.}
$$

Then $\mathrm{Aut}\left( A\right) $ is a Polish group with respect to the
point-norm topology, and $\mathrm{Inn}\left( A\right) $ is a normal Polish
subgroup of $\mathrm{Aut}\left( A\right) $ with respect to the quotient
topology induced from $U\left( A\right) $. We record once and for all that $\mathrm{Aut}\left( A|B\right) $ is a *closed* subgroup of $\mathrm{Aut}\left( A\right) $ for the point-norm topology, and hence is itself a Polish
group: convergence in $\mathrm{Aut}\left( A\right) $ entails pointwise
convergence of the automorphisms together with their inverses, and both $\alpha \left( B\right) \subseteq B$ and $\alpha ^{-1}\left( B\right)
\subseteq B$ pass to such limits. Likewise $U\left( A|B\right) $ is a closed
subgroup of $U\left( A\right) $, the kernel of $\mathrm{Ad}:U(A|B)\rightarrow \mathrm{Aut}(A|B)$ is the closed subgroup $U\left(
ZA \right) $, and therefore

$$
\mathrm{Inn}\left( A|B\right) \cong U\left( A|B\right) /U\left( ZA \right)
$$

is a Polish subgroup of $\mathrm{Aut}\left( A|B\right) $, with continuous
inclusion. Define also $\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right) $ to be
the uniform closure of $\mathrm{Inn}\left( A\right) $ in $\mathrm{Aut}\left(
A\right) $, which is a Polish subgroup of $\mathrm{Aut}\left( A\right) $
with respect to the uniform topology.

Then

$$
\mathrm{Out}\left( A\right) :=\frac{\mathrm{Aut}\left( A\right) }{\mathrm{Inn}\left( A\right) }
$$

is a group with a Polish cover. The automorphism length $\ell _{\mathrm{Aut}}\left( A\right) $ of $A$ is by definition the phantom length of $\mathrm{Out}\left( A\right) $; see Section 7 of {cite}`LupiniDerivationLength2026v3`. Then the
phantom subgroup $\mathrm{Ph}^{1}\mathrm{Out}\left( A\right) $ is equal to

$$
\frac{\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right) }{\mathrm{Inn}\left(
A\right) }\text{.}
$$

Furthermore, $\ell _{\mathrm{Aut}}\left( A\right) \geq 1$ if and only if $A$
has an outer derivation, in which case

$$
\ell _{\mathrm{Aut}}\left( A\right) =1+\ell _{\mathrm{Ph}}(\mathrm{Ph}^{1}\mathrm{Out}\left( A\right) )\text{;}
$$

the equivalence is Theorem 8.4 and Corollary 8.5 of {cite}`LupiniDerivationLength2026v3`,
and the exact shift identity is Lemma 9.6 of {cite}`LupiniDerivationLength2026v3`.
The latter is specific to the automorphism presentation: canonical iteration
alone does not give an exact shift at lower fractional values.
Here Lemma 7.2 of {cite}`LupiniDerivationLength2026v3` identifies $\mathrm{Ph}^{1}\mathrm{Aut}\left(
A\right) $ with the uniform closure of $\mathrm{Inn}\left( A\right) $.

We use the revised absolute comparison theorem throughout:

$$
\ell_{\mathrm{aut}}(A)>0
\quad\Longrightarrow\quad
\ell_{\mathrm{Aut}}(A)=\ell_{\mathrm{aut}}(A).
$$ (eq-nrl-absolute-positive-equality)

If $\ell_{\mathrm{aut}}(A)=0$, then
$\ell_{\mathrm{Aut}}(A)\in\{0,1/2\}$; neither absolute length is a nonzero
limit ordinal (Theorem 9.29 of {cite}`LupiniDerivationLength2026v3`).
Moreover, the canonical quotients
$\mathrm{Ph}^{1+\beta}\mathrm{aut}(A)/\mathrm{inn}(A)$ and
$\mathrm{Ph}^{1+\beta}\mathrm{Aut}(A)/\mathrm{Inn}(A)$ have equal phantom
lengths and equal denominator memberships in every additive,
multiplicative, and difference Borel class, for every countable $\beta$
(Proposition 9.28 of {cite}`LupiniDerivationLength2026v3`).

Define then:

- $\mathrm{Aut}^{B}\left( A\right) :=\left\{ \alpha \in \mathrm{Aut}\left( A\right) :\alpha |_{B}=\mathrm{id}_{B}\right\} $;
- $\mathrm{Aut}\left( A|B\right) :=\left\{ \alpha \in \mathrm{Aut}\left(
  A\right) :\alpha \left( B\right) =B\right\} $;
- $\mathrm{Aut}(A\Vert B):=\langle \mathrm{Inn}(A),\mathrm{Aut}(A|B)\rangle \subseteq \mathrm{Aut}\left( A\right) $.

Since $\mathrm{Inn}\left( A\right) $ is normal in $\mathrm{Aut}\left(
A\right) $, we have

$$
\mathrm{Aut}\left( A\Vert B\right) =\mathrm{Inn}(A)\mathrm{Aut}(A|B)\text{.}
$$

Define also:

- $\mathrm{Inn}^{B}\left( A\right) :=\left\{ \mathrm{Ad}\left( u\right)
  \in \mathrm{Inn}\left( A\right) :u\in U\left( B\right) \right\} $;
- $\mathrm{Inn}\left( A|B\right) :=\left\{ \mathrm{Ad}\left( u\right)
  \in \mathrm{Inn}\left( A\right) :u\in U\left( A|B\right) \right\} =\mathrm{Inn}\left( A\right) \cap \mathrm{Aut}\left( A|B\right) $.

For any unital C*-subalgebra $B\subseteq A$, the definitions of $U(A|B)$, $\mathrm{Aut}(A|B)$, $\mathrm{Aut}(A\Vert B)$, and $\mathrm{Inn}(A|B)$
require no commutativity assumption. In this generality, put

$$
\mathrm{Out}(A|B):=\frac{\mathrm{Aut}(A|B)}{\mathrm{Inn}(A|B)}
$$

and define its first phantom numerator by

$$
\mathrm{Ph}^{1}\mathrm{Aut}(A|B):= s_{1}^{\mathrm{Inn}(A|B)}\bigl(\mathrm{Aut}(A|B)\bigr).
$$

When $B$ is abelian, define likewise

$$
\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A):= s_{1}^{\mathrm{Inn}^{B}(A)}\bigl(\mathrm{Aut}^{B}(A)\bigr).
$$

Thus these symbols denote the first Solecki subgroups in complete
generality. {prf:ref}`lem-nrl-phantom-restricted` identifies them with the
corresponding uniform closures when $B$ is a regular masa that is the range
of a conditional expectation.

Define also the corresponding first phantom quotients

$$
\mathrm{Ph}^{1}\mathrm{Out}(A|B):= \frac{\mathrm{Ph}^{1}\mathrm{Aut}(A|B)}{\mathrm{Inn}(A|B)},\qquad \mathrm{Ph}^{1}\mathrm{Out}^{B}(A):= \frac{\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A)}{\mathrm{Inn}^{B}(A)}.
$$

When $ZA\subseteq B$ (in particular, when $B$ is a masa), define the *Weyl group *of the inclusion to be

$$
\mathcal{W}(A|B):=\frac{U(A|B)}{U\left( B\right) }=\frac{\mathrm{Inn}\left(
A|B\right) }{\mathrm{Inn}^{B}\left( A\right) }\text{.}
$$

For the reader's convenience we collect the notation in the following table,
which also fixes the three decorations $A|B$, $A\Vert B$, and $A\ddagger B$
used throughout.

:::{list-table}
:header-rows: 1

* - **Symbol**
  - **Meaning**
  - **Quotient / length**
* - $\mathrm{Aut}^{B}(A)$
  - pointwise stabiliser of $B$
  - $\mathrm{Out}^{B}(A)=\mathrm{Aut}^{B}(A)/\mathrm{Inn}^{B}(A)$
* - $\mathrm{Aut}(A|B)$
  - setwise stabiliser of $B$
  - $\mathrm{Out}(A|B)=\mathrm{Aut}(A|B)/\mathrm{Inn}(A|B)$
* - $\mathrm{Aut}(A\Vert B)$
  - $\langle \mathrm{Inn}(A),\mathrm{Aut}(A|B)\rangle $
  - —
* - $A\ddagger B$
  - $\mathrm{Aut}(A|B)$ modulo $\mathrm{Inn}^{B}(A)$
  - $\mathrm{Out}(A\ddagger B)=\mathrm{Aut}(A|B)/\mathrm{Inn}^{B}(A)$
* - $\mathrm{Inn}^{B}(A)$
  - implemented by unitaries of $B$
  - $\mathcal{W}(A|B)=\mathrm{Inn}(A|B)/\mathrm{Inn}^{B}(A)$
* - $\mathrm{Inn}(A|B)$
  - $\mathrm{Inn}(A)\cap \mathrm{Aut}(A|B)$
  - —
* - $\ell _{\mathrm{Aut}}^{B}(A)$
  - $B$-fixed automorphism length
  - $\ell _{\mathrm{Ph}}(\mathrm{Out}^{B}(A))$
* - $\ell _{\mathrm{Aut}}(A|B)$
  - $B$-invariant automorphism length
  - $\ell _{\mathrm{Ph}}(\mathrm{Out}(A|B))$
* - $\mathrm{aut}(A|B)$
  - derivations with $\delta (B)\subseteq B$
  - $\mathrm{out}(A|B)=\mathrm{aut}(A|B)/\mathrm{inn}(A|B)$
* - $\mathrm{aut}(A\Vert B)$
  - $\mathrm{inn}(A)+\mathrm{aut}(A|B)$
  - —
* - $\mathrm{inn}(A|B)$
  - $\{\mathrm{ad}(k):k\in i(B^{\prime }\cap A)_{\mathrm{sa}}\}$
  - —
* - $\ell _{\mathrm{aut}}(A|B)$
  - $B$-invariant derivation length
  - see {prf:ref}`def-nrl-relative-derivation-length`
* - 
  - 
  - 
:::

(sec-nrl-normalizer-sheets)=
### The unitary normaliser and its sheets

We continue to consider a separable unital C*-algebra $A$ and a unital
abelian C*-subalgebra $D$ of $A$. Throughout this subsection, assume that $D$
is a maximal abelian subalgebra (masa) of $A$.

Write $X=\widehat{D}$, so that $D=C(X)$. Every $u\in U(A|D)$ induces $\beta
_{u}=\mathrm{Ad}(u)|_{D}\in \mathrm{Aut}(D)$ and hence a homeomorphism $\varphi _{u}$ of $X$, determined by

$$
\beta _{u}(d)=d\circ \varphi _{u}^{-1}\qquad (d\in D).
$$

Put

$$
\mathrm{Aut}_{A}(D):=\{\mathrm{Ad}(u)|_D:u\in U(A|D)\}\subseteq \mathrm{Aut}(D).
$$

Since $D$ is a masa, the kernel of the action of $U(A|D)$ on $D$ is $U(D)$.
Thus we have the exact sequence

$$
1\rightarrow U\left( D\right) \rightarrow U\left( A|D\right) \overset{\mathrm{Ad}\left( -\right) |_{D}}{\rightarrow }\mathrm{Aut}_{A}(D)
\rightarrow 1\text{.}
$$

We isolate the following multiplicative-domain observation.

:::{prf:lemma}
:label: lem-nrl-normalizer-state

Let $A$ be a separable unital C*-algebra, let $D\subseteq A$ be a unital C*-subalgebra, let $\chi $ be a character of $D$,
and let $\omega $ be a state of $A$ extending $\chi $. Then

$$
\omega (da)=\omega (ad)=\chi (d)\omega (a)\qquad (d\in D,\ a\in A).
$$
:::

:::{prf:proof}
If $\chi(d)=0$, Cauchy–Schwarz gives

$$
|\omega(da)|^2\leq\omega(dd^{\ast})\omega(a^{\ast}a)
=|\chi(d)|^2\omega(a^{\ast}a)=0,
$$

and similarly $\omega(ad)=0$. Apply this to $d-\chi(d)1$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-nrl-normalizer-gap`.* Since $u\notin U(D)$ and $D$ is a masa, $\beta _{u}\neq \mathrm{id}_{D}$ and
hence $\varphi _{u}\neq \mathrm{id}_{X}$. Choose $x_{0}\in X$ with $y_{0}:=\varphi _{u}(x_{0})\neq x_{0}$, let $\chi $ be evaluation at $y_{0}$,
and extend $\chi $ to a state $\omega $ of $A$. Choose $d_{0}\in C(X)$ with $d_{0}(x_{0})=1$ and $d_{0}(y_{0})=0$. Since $ud_{0}=\beta _{u}(d_{0})u$,
{prf:ref}`lem-nrl-normalizer-state` gives

$$
0=\chi (d_{0})\omega (u)=\omega (ud_{0})=\chi (\beta _{u}(d_{0}))\omega
(u)=\omega (u),
$$

because $\chi (\beta _{u}(d_{0}))=d_{0}(x_{0})=1$. Thus also $\omega
(u^{\ast })=0$, and for $d\in D$,

$$
\begin{aligned}
\omega ((u-d)^{\ast }(u-d))& =1-\chi (d)\omega (u^{\ast })-\overline{\chi (d)}\omega (u)+|\chi (d)|^{2} \\
& =1+|\chi (d)|^{2}.
\end{aligned}
$$

This proves {eq}`eq-nrl-normalizer-gap`. Because $D$ is a masa, $ZA\subseteq
D$, and all the stated consequences follow.
:::

Passing from unitaries to the automorphisms they implement strengthens the
separation to its maximal possible value.

:::{prf:lemma}
:label: lem-nrl-normalizer-zero-two

If $X$ is compact Hausdorff and $\beta \in
\mathrm{Aut}(C(X))$, then $\Vert \beta -\mathrm{id}\Vert \in \{0,2\}$.
:::

:::{prf:proof}
Only the nontrivial case needs proof. Write $\beta (f)=f\circ \varphi ^{-1}$
with $\varphi \neq \mathrm{id}_{X}$, and choose $x_{0}$ with $y_{0}=\varphi
(x_{0})\neq x_{0}$. Urysohn's lemma gives $f\in C(X)$ with $\Vert f\Vert
\leq 1$, $f(x_{0})=1$, and $f(y_{0})=-1$. Then $|\beta
(f)(y_{0})-f(y_{0})|=2 $.
:::

:::{prf:remark}
:label: rem-nrl-zero-two-law-consequence-theorem

The zero–two law is also a consequence of Theorem 7 of {cite}`KadisonRingrose1967`.
:::

We equip $U(A)/U(D)$ with its quotient metric

$$
\delta([u],[v]):=\inf_{d\in U(D)}\Vert u-vd\Vert.
$$

:::{prf:corollary}
:label: cor-nrl-normalizer-sheets

Let $A$ be a separable unital C*-algebra, and
let $D\subseteq A$ be a masa.

- (a) The subgroup $U(D)$ is clopen in $U(A|D)$, and

  $$
  \{u\in U(A|D):\Vert u-1\Vert <\sqrt{2}\}\subseteq U(D).
  $$

  Distinct $U(D)$-cosets have quotient-metric distance at least $\sqrt{2}$.
- (b) The Weyl group $\mathcal{W}(A|D)$ is countable discrete
  and acts faithfully on $X=\widehat{D}$ through $[u]\mapsto \varphi _{u}$.
- (c) If $u,v\in U(A|D)$ lie in distinct $U(D)$-cosets, then

  $$
  \Vert \mathrm{Ad}(u)-\mathrm{Ad}(v)\Vert =2.
  $$

  For $[w]\in \mathcal{W}(A|D)$ define the corresponding sheet

  $$
  \Sigma _{\lbrack w]}:=\{\mathrm{Ad}(wg):g\in U(D)\}.
  $$

  Then $\{\mathrm{Ad}(u):u\in U(A|D)\}$ is the disjoint union of these sheets,
  and distinct sheets are pairwise at distance $2$.
- (d) A subset $S$ of $\{\mathrm{Ad}(u):u\in U(A|D)\}$ is
  uniformly closed if and only if its intersection with every sheet $\Sigma
  _{\lbrack w]}$ is uniformly closed.
- (e) The set $\{\mathrm{Ad}(u):u\in U(A|D)\}$ is uniformly closed if
  and only if $\{\mathrm{Ad}(g):g\in U(D)\}$ is uniformly closed.
- (f) For $0<\varepsilon <1$,

  $$
  \begin{aligned}
  & \{\mathrm{Ad}(u):u\in U(A|D),\ \mathrm{dist}(u,ZA)\leq \varepsilon \} \\
  & \qquad =\{\mathrm{Ad}(u):u\in U(D),\ \mathrm{dist}(u,ZA)\leq \varepsilon
  \}.
  \end{aligned}
  $$
:::

:::{prf:proof}
Part (a) follows by applying {prf:ref}`thm-nrl-normalizer-gap` to $v^{\ast }u$; an open subgroup is also closed. The kernel computation above gives
faithfulness in (b), and discreteness follows from (a). If $A$ is separable,
then $U(A|D)$ is separable, so its discrete quotient is countable.

For (c), two-sided invariance reduces the assertion to $v=1$. If $u\notin
U(D)$, then $\beta _{u}\neq \mathrm{id}_{D}$, and {prf:ref}`lem-nrl-normalizer-zero-two` gives

$$
\Vert \mathrm{Ad}(u)-\mathrm{id}\Vert \geq \Vert \beta _{u}-\mathrm{id}_{D}\Vert =2.
$$

The reverse inequality is automatic. For (d), a convergent sequence is
eventually contained in one sheet because distinct sheets are $2$-separated,
and left translation by $\mathrm{Ad}(w)$ is an isometry from the identity
sheet onto $\Sigma _{\lbrack w]}$. This also proves (e): every sheet is a
translate of the identity sheet and the sheets are uniformly separated.
Finally, if the distance of $u\in U(A|D)$ from $ZA$ is less than $1$, then
its distance from $D$ is less than $1$, so {prf:ref}`thm-nrl-normalizer-gap`
gives $u\in U(D)$.
:::

:::{prf:remark}
:label: rem-nrl-normalizer-relations

The canonical partial homeomorphism
attached to a normaliser has been considered by Kumjian and is recalled in
Proposition 4.7 of {cite}`Renault2008`; Renault identifies the kernel
of this action with $D$ when $D$ is a masa in Proposition 4.12 of {cite}`Renault2008`. These results provide the qualitative background for
the action used above and for part (b), but they do not contain the
norm estimate {eq}`eq-nrl-normalizer-gap` or the sharp separation constants in
parts (a) and (c).
:::

:::{prf:remark}
:label: rem-nrl-there-von-neumann-algebraic-antecedent

There is also a von Neumann-algebraic antecedent to the above results. For a
faithful normal conditional expectation $E\colon M\rightarrow N$,
Argerami–Stojanoff identify the connected components of the normaliser of $E $ and prove that the associated Weyl quotient is discrete (Proposition 2.6 of {cite}`ArgeramiStojanoff1999`).
:::

:::{prf:remark}
:label: rem-nrl-theorem-can-compared-analogous-results

{prf:ref}`thm-nrl-normalizer-gap` can be compared with analogous results in
the context of finite factors, in which case the operator norm is replaced
with the $2$-norm {cite}`SinclairSmith2001,PopaSinclairSmith2004`.
:::

(sec-nrl-local-closure)=
### Local closure

In this subsection we isolate a property for unital inclusions of
C*-algebras that we call *local closure* (LC). We also recall the
unique extension property (UEP) for masas. We then show that, for a
separable unital C*-algebra $A$, the existence of a masa $D\subseteq A$ that
satisfies UEP and LC implies that the *automorphism length* of $A$ is
at most $3/2$.

:::{prf:definition}
:label: def-nrl-local-closure

Let $A$ be a unital C*-algebra, and let $B\subseteq A$ be a unital C*-subalgebra. We say that $B$ satisfies the *local closure property in $A$* if:

- (LC) There is $\varepsilon >0$ such that

  $$
  \overline{\{\mathrm{Ad}(u):u\in U(B),\ \Vert u-1\Vert \leq \varepsilon \}}^{\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right) }\subseteq \mathrm{Inn}(A),
  $$

  where the closure is taken in $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ with respect
  to the uniform topology.
:::

We recall the following standard definition; see {cite}`ArchboldBunceGregson1982,Kumjian1986`.

:::{prf:definition}
:label: def-nrl-uep

Let $A$ be a unital C*-algebra, and let $B\subseteq A$ be a
unital abelian C*-subalgebra; in the present subsection $B$ is a masa. Then $B$ has the *unique extension property in $A$* if:

- (UEP) Every pure state of $B$ has a unique extension to a
  (necessarily pure) state of $A$.
:::

The proof of the following lemma is standard. It can be seen as a
manifestation of definability of the unitary group of $D$ in first-order
logic for C*-algebras (as metric structures); see Example 3.2.7(7) of {cite}`FarahHartLupiniRobertTikuisisVignatiWinter2021`.

:::{prf:lemma}
:label: lem-nrl-rectify

Let $D\subseteq A$ be a C*-subalgebra with $1\in D$, let
$c\in U(A)$ and let $0<t\leq 1/8$. If $\mathrm{dist}(c,D)<t$, then there is $d\in U(D)$ with $\Vert c-d\Vert \leq 4t$.
:::

:::{prf:proof}
Choose $x\in D$ with $\Vert c-x\Vert <t$; then $\Vert x\Vert <1+t$. Hence

$$
\Vert x^{\ast }x-1\Vert =\Vert x^{\ast }x-x^{\ast }c+x^{\ast }c-c^{\ast
}c\Vert \leq \Vert x\Vert \,t+t<(2+t)t=:s,
$$

and symmetrically $\Vert xx^{\ast }-1\Vert <s$. Since $t\leq 1/8$ we have $s\leq \tfrac{17}{64}<1$, so $x^{\ast }x$ and $xx^{\ast }$ are invertible,
hence $x$ is invertible, and $\sigma (x^{\ast }x)\subseteq \lbrack 1-s,1+s]$. By spectral permanence, $x$ is invertible in $D$ and $d:=x(x^{\ast
}x)^{-1/2}\in D$; one checks $d^{\ast }d=1$ and, using invertibility of $x$,
$dd^{\ast }=x(x^{\ast }x)^{-1}x^{\ast }=1$, so $d\in U(D)$. Writing $x=d\,(x^{\ast }x)^{1/2}$,

$$
\Vert x-d\Vert =\bigl\Vert(x^{\ast }x)^{1/2}-1\bigr\Vert\leq \max \Bigl(1-\sqrt{1-s},\ \sqrt{1+s}-1\Bigr)\leq s,
$$

using $1-\sqrt{1-s}\leq s$ and $\sqrt{1+s}-1\leq s/2$ for $s\in \lbrack 0,1]$. Therefore $\Vert c-d\Vert \leq t+s=(3+t)t\leq 4t$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-nrl-local-closure-characterization`.* (1)$\Rightarrow $(2). This is the only inclusion-specific implication. Its
UEP input is the Archbold–Bunce–Gregson averaging theorem (Corollary 2.7 of {cite}`ArchboldBunceGregson1982`), used through the constant-one
metric-normality estimate of {prf:ref}`lem-nrl-uep-estimate` below, which is
stated and proved in [](#sec-nrl-dixmier) and is independent
of the present subsection; compare the terminology of {cite}`HadwinShen2014`.

Let $\varepsilon $ witness (LC), put $\eta :=\varepsilon /3$, and
let $v_{j}\in U(A)$ satisfy $\Vert v_{j}-1\Vert \leq \eta $ and $\mathrm{Ad}(v_{j})\rightarrow \beta $ in norm; in particular $(\mathrm{Ad}(v_{j}))_{j}$
is Cauchy. Write $c_{jk}:=v_{j}^{\ast }v_{k}\in U(A) $ and

$$
s_{jk}:=\Vert \mathrm{Ad}(v_{j})-\mathrm{Ad}(v_{k})\Vert =\Vert \mathrm{Ad}(c_{jk})-\mathrm{id}\Vert =\sup_{\Vert a\Vert \leq 1}\Vert
c_{jk}\,a\,c_{jk}^{\ast }-a\Vert =\sup_{\Vert a\Vert \leq 1}\Vert \lbrack
c_{jk},a]\Vert ,
$$

using bi-invariance of the uniform metric and right multiplication by the
unitary $c_{jk}$. Since every $u\in U(D)$ has norm one,

$$
\sup_{u\in U(D)}\Vert \lbrack c_{jk},u]\Vert \;\leq \;s_{jk},
$$

so {prf:ref}`lem-nrl-uep-estimate`(2) gives $\mathrm{dist}(c_{jk},D)\leq s_{jk}$.

Since $s_{jk}\rightarrow 0$, apply {prf:ref}`lem-nrl-rectify` with $t=2s_{jk}$
for all large $j,k$ with $0<s_{jk}\leq1/16$. This gives a unitary $d_{jk}\in
U(D)$ such that $\Vert c_{jk}-d_{jk}\Vert \leq 8s_{jk}$. If $s_{jk}=0$, then
$c_{jk}$ commutes with $A$ and hence belongs to $ZA\subseteq D$, so we
take $d_{jk}=c_{jk}$. Therefore

$$
\delta ([v_{k}],[v_{j}])\;\leq \;\Vert v_{k}-v_{j}d_{jk}\Vert \;=\;\Vert
v_{j}^{\ast }v_{k}-d_{jk}\Vert \;\leq \;8s_{jk}\;\longrightarrow \;0.
$$

The quotient metric on $U\left( A\right) /U\left( D\right) $ is complete,
being the quotient of a complete bi-invariant metric by a closed subgroup
(Section 2.2 of {cite}`Gao2009`). Therefore $[v_{k}]\rightarrow
\lbrack v]$ for some $v\in U(A)$; choosing near-optimal coset
representatives we obtain $e_{k}\in U(D)$ with

$$
\Vert v_{k}e_{k}-v\Vert \;\longrightarrow \;0.
$$

By continuity of $u\mapsto \mathrm{Ad}(u)$ and of inversion for the uniform
metric, $\mathrm{Ad}(v_{k}e_{k})\rightarrow \mathrm{Ad}(v)$ and $(\mathrm{Ad}(v_{k}))^{-1}\rightarrow \beta ^{-1}$, hence

$$
\mathrm{Ad}(e_{k})\;=\;(\mathrm{Ad}(v_{k}))^{-1}\circ \mathrm{Ad}(v_{k}e_{k})\;\longrightarrow \;\beta ^{-1}\circ \mathrm{Ad}(v)\;=:\;\gamma .
$$

For all $k,l$,

$$
\Vert e_{k}-e_{l}\Vert \;\leq \;\Vert v_{k}e_{k}-v\Vert +\Vert
v_{k}-v_{l}\Vert +\Vert v-v_{l}e_{l}\Vert \;\leq \;\Vert v_{k}e_{k}-v\Vert
+\Vert v_{l}e_{l}-v\Vert +2\eta ,
$$

where we used $\Vert v_{k}^{\ast }v-v_{l}^{\ast }v\Vert =\Vert
v_{k}-v_{l}\Vert \leq \Vert v_{k}-1\Vert +\Vert 1-v_{l}\Vert \leq 2\eta $.
Fix $N$ with $\Vert v_{j}e_{j}-v\Vert \leq \varepsilon /6$ for all $j\geq N$; then for $k\geq N$,

$$
\Vert e_{k}e_{N}^{\ast }-1\Vert \;=\;\Vert e_{k}-e_{N}\Vert \;\leq \;\tfrac{\varepsilon }{6}+\tfrac{\varepsilon }{6}+\tfrac{2\varepsilon }{3}\;=\;\varepsilon .
$$

The unitaries $f_{k}:=e_{k}e_{N}^{\ast }$ ($k\geq N$) lie in $U(D)$ and
satisfy $\Vert f_{k}-1\Vert \leq \varepsilon $, and

$$
\mathrm{Ad}(f_{k})\;=\;\mathrm{Ad}(e_{k})\circ (\mathrm{Ad}(e_{N}))^{-1}\;\longrightarrow \gamma \circ (\mathrm{Ad}(e_{N}))^{-1}.
$$

By (LC), $\gamma \circ (\mathrm{Ad}(e_{N}))^{-1}=\mathrm{Ad}(w)$
for some $w\in U(A)$. Hence $\gamma =\mathrm{Ad}(we_{N})$ and

$$
\beta \;=\;\mathrm{Ad}(v)\circ \gamma ^{-1}\;=\;\mathrm{Ad}(v\,e_{N}^{\ast
}\,w^{\ast })\;\in \;\mathrm{Inn}(A).
$$

(2)$\Rightarrow $(1). If $u\in U(D)$ and $\Vert u-1\Vert\leq\eta$, then $\mathrm{Ad}(u)$ belongs to the set whose closure occurs in (2). Therefore
(2), with $\varepsilon=\eta$, implies (LC).

(2)$\Leftrightarrow $(3). We use the standard Baire-category criterion for a
dense Polish subgroup $N$ of a Polish group $H$: $N$ is $\boldsymbol{\Sigma }_{2}^{0}$ in $H$ if and only if some intrinsic identity neighbourhood has $H$-closure contained in $N$. Indeed, the forward implication follows by
writing $N$ as a countable union of $H$-closed sets and applying the Baire
category theorem, while the converse follows by covering $N$ with countably
many translates of that closure. Apply the criterion to $N=\mathrm{Inn}(A)$
and $H=\mathrm{Ph}^{1}\mathrm{Aut}(A)$. The images of the norm balls about $1 $ in $U(A)$ form an identity-neighbourhood basis for the quotient Polish
topology of $\mathrm{Inn}(A)$, so the criterion is exactly (2).

(3)$\Leftrightarrow $(4). This follows from the fact that

$$
\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right) =s_{1}^{\mathrm{Inn}(A)}(\mathrm{Aut}(A))
$$

and

$$
\mathrm{Ph}^{1}\mathrm{Out}\left( A\right) =\frac{\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right) }{\mathrm{Inn}\left( A\right) }\text{;}
$$

see Lemma 7.2 of {cite}`LupiniDerivationLength2026v3`.
:::

:::{prf:remark}
:label: rem-nrl-conditions-theorem-intrinsic-consequently-among

Conditions (2), (3), and (4) in {prf:ref}`thm-nrl-local-closure-characterization` are intrinsic to $A$. Consequently,
among masas with the unique extension property, the local closure property
does not depend on the choice of the masa.
:::

(sec-nrl-extension-correction)=
## Cartan subalgebras and normaliser correction

In this section we introduce the property of *normaliser correction*
(NC) for maximal abelian subalgebras of C*-algebras. We then verify that
this property holds for *Cartan subalgebras*.

(sec-nrl-dixmier)=
### Dixmier property

If $C$ is a unital C*-algebra and $x\in C$, its *Dixmier set* is

$$
\mathcal{D}_{C}(x):=\overline{\mathrm{co}}^{\Vert \cdot \Vert }\{uxu^{\ast
}:u\in U(C)\},
$$

which is the closed convex hull of the orbit of $x$ with respect to the
action $U\left( C\right) \curvearrowright C$ by conjugation. The algebra $C$
has the *Dixmier property* if, for every $x\in C$,

$$
\mathcal{D}_{C}(x)\cap ZC\neq \varnothing .
$$

Dixmier's approximation theorem asserts that every von Neumann algebra has
this property. For the original theorem and the subsequent C*-algebraic
theory, see {cite}`Dixmier1949,HaagerupZsido1984,ArchboldRobertTikuisis2017`.

For a unital inclusion of C*-algebras $B\subseteq A$, put

$$
\mathcal{D}_{B}(a):=\overline{\mathrm{co}}^{\Vert \cdot \Vert }\{vav^{\ast
}:v\in U(B)\}.
$$

Thus, $\mathcal{D}_{B}\left( a\right) $ is the closed convex hull of the
orbit of $a$ under the canonical action $U(B)\curvearrowright A$ by
conjugation. The inclusion has the *relative Dixmier property* if

$$
\mathcal{D}_{B}(a)\cap (B^{\prime }\cap A)\neq \varnothing \qquad (a\in A).
$$ (eq-nrl-relative-dixmier-standard)

Special cases appeared for discrete crossed products
(Theorems 4.1 and 4.6 of {cite}`HalpernKaftalWeiss1986`) and in matrix-paving form
{cite}`BermanHalpernKaftalWeiss1988`.
Inclusions of C*-algebras and von Neumann algebras were considered in {cite}`Popa1999,Popa2000`.

The property in {eq}`eq-nrl-relative-dixmier-standard` alone does not imply
that $B$ is a masa: for example, it is automatic for $B=\mathbb{C}1$. For a
unital abelian inclusion, consider the stronger *averaging-to-$B$
property*

$$
\mathcal{D}_B(a)\cap B\neq\varnothing\qquad(a\in A).
$$ (eq-nrl-averaging-to-B)

Archbold–Bunce–Gregson (Corollary 2.7 of {cite}`ArchboldBunceGregson1982`)—see also Theorem 3.7 of {cite}`DonsigPitts2008`—show that the
following conditions are equivalent:

1. $B$ has the unique extension property;
2. $B$ has the averaging-to-$B$ property {eq}`eq-nrl-averaging-to-B`.

Here $B$ is only assumed to be a unital abelian C*-subalgebra, the unique
extension property being read as in {prf:ref}`def-nrl-uep`. These
conditions force $B$ to be a masa: if $a\in B^{\prime }\cap A$, then $vav^{\ast }=a$ for every $v\in U(B)$, so $\mathcal{D}_{B}(a)=\{a\}$ and {eq}`eq-nrl-averaging-to-B` gives $a\in B$. Consequently $B^{\prime }\cap A=B$,
and the relative Dixmier property and the averaging-to-$B$ property coincide.
There is then a unique conditional expectation $E$ from $A$ onto $B$, and

$$
\left\{ E\left( a\right) \right\} =\mathcal{D}_{B}\left( a\right) \cap B\text{;}
$$

see Theorem 3.7 of {cite}`DonsigPitts2008`.

We recall some terminology from Hadwin–Shen {cite}`HadwinShen2014`.

:::{prf:definition}
:label: def-nrl-metric-normality

Let $A$ be a unital C*-algebra, let $B\subseteq A$ be a masa, and let $C>0$. We say that $B$ satisfies *metric normality with constant $C$* if

$$
\mathrm{dist}(a,B)\;\leq \;C\;\sup_{u\in U(B)}\Vert ua-au\Vert \qquad (a\in
A).
$$ (eq-nrl-finite-metric-normality)

We say that $B$ satisfies *metric normality* if it satisfies metric
normality with constant $C$ for some $C>0$.
:::

The condition in {prf:ref}`def-nrl-metric-normality` admits an
equivalent formulation as a closed-range condition, which we record for
later use. Recall that, for a Banach $B$-bimodule $X$, a *derivation* $B\rightarrow X$ is a bounded linear map $\delta $ satisfying $\delta \left(
bb^{\prime }\right) =\delta \left( b\right) b^{\prime }+b\delta \left(
b^{\prime }\right) $. We write $\mathcal{Z}^{1}(B,X)$ for the space of such
maps, which is a closed subspace of $\mathcal{B}\left( B,X\right) $; $\mathcal{B}^{1}(B,X)$ for the subspace of *inner* derivations $b\mapsto
xb-bx$ with $x\in X$; and

$$
H^{1}\left( B,X\right) =\mathcal{Z}^{1}(B,X)/\mathcal{B}^{1}(B,X)
$$

for the first Hochschild cohomology, endowed with the quotient seminorm. We
regard $A$ as a Banach $B$-bimodule with respect to multiplication, and we
write $\mathrm{ad}\left( a\right) :=[a,\mathord\cdot ]$ for an arbitrary $a\in A$, extending the notation of [](#sec-nrl-notation).

:::{prf:proposition}
:label: prop-nrl-metric-normality-closed-range

Let $A$ be a unital C*-algebra
and let $B\subseteq A$ be a masa. Then $\mathcal{B}^{1}(B,A)=\{\mathrm{ad}(a)|_{B}:a\in A\}$, and

$$
\Phi :A/B\longrightarrow \mathcal{Z}^{1}(B,A),\qquad \Phi \left( a+B\right) =\mathrm{ad}(a)|_{B}\text{,}
$$

is a well-defined injective bounded linear map of norm at most $2$, with
range $\mathcal{B}^{1}(B,A)$. Moreover, the following assertions are
equivalent:

1. $B$ satisfies metric normality;
2. $\Phi $ is bounded below;
3. $\mathcal{B}^{1}(B,A)$ is norm-closed in $\mathcal{Z}^{1}(B,A)$;
4. $H^{1}\left( B,A\right) $ is Hausdorff;
5. there is no bounded sequence $\left( a_{n}\right) $ in $A$ such that $\sup_{u\in U(B)}\Vert ua_{n}-a_{n}u\Vert \rightarrow 0$ and $\mathrm{dist}(a_{n},B)=1$ for every $n$.

When these hold, the least constant $C$ in {eq}`eq-nrl-finite-metric-normality`
is the norm of the inverse of $\Phi $ on its range; it satisfies $C\geq 1/2$
whenever $B\neq A$, with equality for the diagonal masa in $M_{2}\left(
\mathbb{C}\right) $.
:::

:::{prf:proof}
Since $B$ is abelian, $\mathrm{ad}(a)|_{B}$ depends only on the coset $a+B$,
and it is a derivation of $B$ into $A$ because $\mathrm{ad}(a)$ is a
derivation of $A$. Conversely, an inner derivation of $B$ into $A$ is by
definition of the form $\mathrm{ad}(a)|_{B}$ with $a\in A$. Thus $\Phi $ is
well defined with range $\mathcal{B}^{1}(B,A)$.

Write $n\left( a\right) :=\sup_{u\in U(B)}\Vert ua-au\Vert $. By the
Russo–Dye theorem the closed unit ball of $B$ is the closed convex hull of $U(B)$, and $b\mapsto \Vert ab-ba\Vert $ is convex and continuous, so that

$$
\left\Vert \Phi \left( a+B\right) \right\Vert =\sup_{\Vert b\Vert \leq
1}\Vert ab-ba\Vert =n\left( a\right) \text{.}
$$

For $b\in B$ we have $n\left( a\right) =n\left( a-b\right) \leq 2\Vert
a-b\Vert $, whence $n\left( a\right) \leq 2\,\mathrm{dist}(a,B)=2\Vert
a+B\Vert $ and $\Vert \Phi \Vert \leq 2$. If $n\left( a\right) =0$, then $a$
commutes with every unitary of $B$ and hence with $B$, so that $a\in
B^{\prime }\cap A=B$ by maximal abelianness; thus $\Phi $ is injective.

By definition, {eq}`eq-nrl-finite-metric-normality` holds with constant $C$ if
and only if $\Vert a+B\Vert \leq C\Vert \Phi \left( a+B\right) \Vert $ for
every $a\in A$, which is (2). Since $B$ is closed, $A/B$ is a Banach space,
and $\mathcal{Z}^{1}(B,A)$ is a Banach space; an injective bounded linear
map between Banach spaces is bounded below if and only if it has closed
range, so (2) and (3) are equivalent. Assertion (4) is a restatement of (3),
the quotient seminorm on $H^{1}\left( B,A\right) $ being a norm precisely
when $\mathcal{B}^{1}(B,A)$ is closed.

If (2) fails, choose $a_{n}\in A$ with $\Vert a_{n}+B\Vert =1$ and $n\left(
a_{n}\right) \rightarrow 0$; replacing $a_{n}$ by $a_{n}-b_{n}$ for suitable
$b_{n}\in B$ changes neither quantity and gives $\Vert a_{n}\Vert \leq 2$,
so (5) fails. Conversely, a sequence as in (5) witnesses that $\Phi $ is not
bounded below.

Finally, $n\leq 2\,\mathrm{dist}(\cdot ,B)$ forces $\mathrm{dist}(a,B)\leq
C\,n\left( a\right) \leq 2C\,\mathrm{dist}(a,B)$, so $C\geq 1/2$ as soon as $\mathrm{dist}(a,B)>0$ for some $a\in A$. For the diagonal masa $B$ in $M_{2}\left( \mathbb{C}\right) $ and $a$ with off-diagonal entries $x$ and $y$
one computes $\mathrm{dist}(a,B)=\max \{\left\vert x\right\vert ,\left\vert
y\right\vert \}$ and, taking $u=\mathrm{diag}(1,-1)$, $n\left( a\right)
=2\max \{\left\vert x\right\vert ,\left\vert y\right\vert \}$; hence $C=1/2$.
:::

[](#sec-nrl-derivations) and [](#sec-nrl-relative-length) use
the following skew-adjoint form of {prf:ref}`prop-nrl-metric-normality-closed-range`.

:::{prf:corollary}
:label: cor-nrl-metric-normality-skew

Let $A$ be a unital C*-algebra and let $B\subseteq A$ be a masa satisfying metric normality with constant $C$. Then
the bounded real-linear map

$$
S:iA_{\mathrm{sa}}\longrightarrow \mathcal{B}(B,A),\qquad S\left( k\right) =\mathrm{ad}\left( k\right) |_{B}\text{,}
$$

satisfies $\ker \left( S\right) =iB_{\mathrm{sa}}$ and

$$
\mathrm{dist}(k,iB_{\mathrm{sa}})=\mathrm{dist}(k,B)\leq C\sup_{u\in
U(B)}\Vert ku-uk\Vert =C\Vert S\left( k\right) \Vert \qquad (k\in iA_{\mathrm{sa}})\text{.}
$$ (eq-nrl-metric-normality-skew-estimate)

In particular, $S$ induces a bounded-below map on $iA_{\mathrm{sa}}/iB_{\mathrm{sa}}$, and $\mathrm{ran}\left( S\right) $ is closed in $\mathcal{B}(B,A)$.
:::

:::{prf:proof}
By {prf:ref}`prop-nrl-metric-normality-closed-range`, $\mathrm{ad}\left(
k\right) |_{B}=0$ if and only if $k\in B$, so that $\ker \left( S\right)
=iA_{\mathrm{sa}}\cap B=iB_{\mathrm{sa}}$, and $\Vert S\left( k\right) \Vert
=\sup_{u\in U(B)}\Vert ku-uk\Vert $. If $k\in iA_{\mathrm{sa}}$ and $b\in B$, then $\left( b-b^{\ast }\right) /2\in iB_{\mathrm{sa}}$ and

$$
\left\Vert k-\frac{b-b^{\ast }}{2}\right\Vert =\left\Vert \frac{(k-b)-(k-b)^{\ast }}{2}\right\Vert \leq \Vert k-b\Vert \text{,}
$$

whence $\mathrm{dist}(k,iB_{\mathrm{sa}})=\mathrm{dist}(k,B)$. Now {eq}`eq-nrl-finite-metric-normality` gives {eq}`eq-nrl-metric-normality-skew-estimate`. The induced map on $iA_{\mathrm{sa}}/iB_{\mathrm{sa}}$ is therefore bounded below, and hence has closed range.
:::

:::{prf:remark}
:label: rem-nrl-equivalence-accounts-uniform-way-sources

The equivalence with (4) accounts in a uniform way for the sources of metric
normality used below. As $B$ is abelian, it is amenable, so Johnson's
theorem (Section 8, p. 85 of {cite}`Johnson1972`) gives $H^{1}\left( B,X\right) =0$ for
every *dual* Banach $B$-bimodule $X$. When $A$ is a von Neumann algebra
this applies to $X=A$ and yields $\mathcal{B}^{1}(B,A)=\mathcal{Z}^{1}(B,A)$, so that every masa in a von Neumann algebra satisfies metric normality;
compare Corollary 5 of {cite}`HadwinShen2014`. For a general
C*-algebra $A$, one can instead apply Johnson's theorem to the canonical
dual $B$-bimodule $A^{\ast\ast}$. Thus every derivation $B\rightarrow A$ is
of the form $\mathrm{ad}\left( x\right) |_{B}$ for some $x\in A^{\ast\ast}$,
and

$$
H^{1}\left( B,A\right) \cong \{x\in A^{\ast\ast}:[x,B]\subseteq A\}\bigl/\bigl(A+(B^{\prime }\cap A^{\ast\ast})\bigr)\text{.}
$$

Under this algebraic identification, give the displayed quotient the
quotient seminorm transported from $H^{1}\left( B,A\right) $. Metric
normality is precisely the assertion that this seminorm is a norm,
equivalently that the quotient is Hausdorff.
:::

:::{prf:remark}
:label: rem-nrl-unique-extension-property-cartan-hypothesis

The unique extension property and the Cartan hypothesis both give metric
normality with constant $1$, by {prf:ref}`lem-nrl-uep-estimate` and {prf:ref}`lem-nrl-effective-distance-estimate` respectively. The previous remark gives
metric normality, with no control on the constant, whenever $A$ is a von
Neumann algebra; in that case the constant may be taken to be at most $1$
(Corollary 5, p. 534 of {cite}`HadwinShen2014`).

A general structural characterisation of masas satisfying metric normality
with *some* finite constant appears to be open. In particular,
Hadwin–Shen ask for which unital C*-algebras *every* masa is metric
normal (Question 2, p. 551 of {cite}`HadwinShen2014`). In the general
form of their definition (p. 530 of {cite}`HadwinShen2014`) the supremum
in {eq}`eq-nrl-finite-metric-normality` is taken over the unitaries of the
relative commutant of $B$ in $A$, which is $B$ itself when $B$ is a masa.
Taking instead $B=ZA $, so that the distance is measured to
the centre and the supremum is taken over $U(A)$, one recovers the constant
treated by Somerset, who showed that it is finite if and only if the
primitive spectrum of $A$ has finite connecting order (Theorem 4.4 and
Corollary 4.6 of {cite}`Somerset1993`). {prf:ref}`thm-nrl-compact-sum-uep` below
gives a further infinite-dimensional class in which every masa is metrically
normal.
:::

For a systematic study of unique extension and unique expectation properties
for general C*-inclusions, see {cite}`PittsZarikian2015`.

The following lemma combines the Archbold–Bunce–Gregson characterisation
(Corollary 2.7 of {cite}`ArchboldBunceGregson1982`) with the distance estimate
used later.

:::{prf:lemma}
:label: lem-nrl-uep-estimate

Suppose that $A$ is a unital C*-algebra and $B\subseteq A$ is a masa with the unique extension property. Then:

1. there is a conditional expectation $E:A\rightarrow B$ such that

   $$
   E(a)\in \overline{\mathrm{co}}^{\Vert \cdot \Vert }\{vav^{\ast }:v\in
   U(B)\}\qquad (a\in A),
   $$
2. $B$ satisfies metric normality with constant $1$.
:::

:::{prf:proof}
The averaging formula is Corollary 2.7 of {cite}`ArchboldBunceGregson1982`; see
also Theorem 3.7 of {cite}`DonsigPitts2008`. Hence

$$
\mathrm{dist}(a,B)\leq \Vert a-E(a)\Vert \leq \sup_{v\in U(B)}\Vert
va-av\Vert
$$

where the second inequality follows by approximating $E(a)$ by convex
combinations of $vav^{\ast }$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-nrl-compact-sum-uep`.* If $J$ is unital, then $\Lambda$ is finite and every $H_{\alpha}$ is
finite-dimensional. Thus $A$ is a finite direct sum of matrix algebras
(possibly with an additional scalar summand, according to the unitisation
convention). Every masa in $A$ contains the centre and is consequently a
direct sum of diagonal masas in the matrix summands. The rank-one
compression argument below gives the unique extension property in this case.
We may therefore suppose that $J$ is nonunital.

Identify $K(H_{\alpha})$ with the corresponding summand ideal $J_{\alpha}$
of $J$, and let

$$
D_{\alpha}=B\cap J_{\alpha}.
$$

We claim that

$$
B=\widetilde{\bigoplus_{\alpha\in\Lambda}D_{\alpha}}.
$$ (eq-nrl-compact-sum-masa-decomposition)

Indeed, write $b=\lambda 1+x\in B$, where $x=(x_{\alpha})_{\alpha\in\Lambda}\in J$. Since $x\in B$, for every $\alpha$ the element $x_{\alpha}$, viewed
as an element of the summand $J_{\alpha}$, commutes with $B$. Hence $x_{\alpha}\in B^{\prime}\cap A=B$, and therefore $x_{\alpha}\in D_{\alpha}$.
Since $x$ is the norm limit of its finite-coordinate truncations, {eq}`eq-nrl-compact-sum-masa-decomposition` follows.

Each $D_{\alpha}$ is a masa in $K(H_{\alpha})$. In fact, if $y\in J_{\alpha}$
commutes with $D_{\alpha}$, then {eq}`eq-nrl-compact-sum-masa-decomposition`
shows that $y$ commutes with $B$. Thus $y\in B^{\prime}\cap A=B$, and hence $y\in D_{\alpha}$.

By simultaneous diagonalization of commuting compact normal operators, for
every $\alpha$ there are an orthonormal basis $(\xi_{\alpha,i})_{i\in
I_{\alpha}}$ of $H_{\alpha}$ and corresponding rank-one projections $p_{\alpha,i}$ such that

$$
D_{\alpha} =\overline{\mathrm{span}}\{p_{\alpha,i}:i\in I_{\alpha}\} \cong
c_{0}(I_{\alpha}).
$$

Here maximal abelianness rules out both a nonzero common kernel and joint
eigenspaces of dimension greater than one. Consequently, with

$$
I=\{(\alpha,i):\alpha\in\Lambda,\ i\in I_{\alpha}\},
$$

we have $B\cong\widetilde{c_{0}(I)}$. The pure states of $B$ are therefore
the coordinate characters $\chi_{\alpha,i}$ and the character $\chi_{\infty}$
that annihilates $B\cap J$.

Fix $(\alpha,i)\in I$ and put $p=p_{\alpha,i}$. If a state $\varphi$ of $A$
extends $\chi_{\alpha,i}$, then $\varphi(p)=1$. The Cauchy–Schwarz
inequality gives

$$
\varphi(a)=\varphi(pap)\qquad(a\in A).
$$

Since $pAp=\mathbb{C}p$, this determines $\varphi$ uniquely; it is the
vector state associated with $\xi_{\alpha,i}$.

Finally, let $\varphi$ extend $\chi_{\infty}$. As $F$ ranges over the finite
subsets of $I$, the projections

$$
e_{F}=\sum_{(\alpha,i)\in F}p_{\alpha,i}
$$

form an approximate identity for $J$ and belong to $B\cap J$. Hence $\varphi(e_{F})=0$, and, for $x\in J$,

$$
\left\vert\varphi(e_{F}x)\right\vert^{2}
\leq\varphi(e_{F})\varphi(x^{\ast}x)=0.
$$

Since $e_{F}x\rightarrow x$ in norm, $\varphi$ annihilates $J$. Thus $\varphi $ is the quotient character $A\rightarrow A/J\cong\mathbb{C}$. This
proves the unique extension property. The final assertion follows from {prf:ref}`lem-nrl-uep-estimate`(2).
:::

:::{prf:remark}
:label: rem-nrl-finite-factor-perturbation-literature-conclusion

In the finite-factor perturbation literature the conclusion analogous to
that in {prf:ref}`def-nrl-normalizer-correction`, where the operator norm
is replaced by the $2$-norm, is described by saying that a unitary which
\textquotedblleft almost normalises\textquotedblright a masa is close to a
normalising unitary {cite}`SinclairSmith2001,PopaSinclairSmith2004`.
:::

(sec-nrl-diagonals)=
### Subalgebras

We recall the following definitions from Definition 4.5 of {cite}`Renault2008` and 1.1$^{\circ }$ of {cite}`Kumjian1986`; see also {cite}`Duwenig2025`. For a unital C*-subalgebra $B$
of $A$, define

$$
N\left( A|B\right) =\left\{ n\in A:n^{\ast }Bn\subseteq B\text{ and }nBn^{\ast }\subseteq B\right\}
$$

and

$$
N_{\mathrm{f}}\left( A|B\right) =\{n\in N\left( A|B\right) :n^{2}=0\}\text{.}
$$

Notice that $N\left( A|B\right) \cap U\left( A\right) =U\left( A|B\right) $.
The elements of $N\left( A|B\right) $ are called *normalisers*, and the
elements of $N_{\mathrm{f}}\left( A|B\right) $ are called *free
normalisers*.

We now recall the notion of *regular* masa in a C*-algebra; see Definition 4.5(ii) of {cite}`Renault2008` and Definition 3.8 and
Remark 3.9 of {cite}`BrownFullerPittsReznikoff2024`. (Kumjian's (Section 1 of {cite}`Kumjian1986`) introduces the normaliser and the stronger
condition defining a diagonal, but not regularity as such.)

:::{prf:definition}
:label: def-nrl-regular-masa

Let $A$ be a unital C*-algebra and let $B\subseteq
A $ be a masa. We say that $B$ is *regular* in $A$ if $N\left(
A|B\right) $ has dense linear span in $A$.
:::

Since $N(A|B)$ is a $\ast$-semigroup containing $B$, this is equivalent to
saying that $N(A|B)$ generates $A$ as a C*-algebra.

:::{prf:definition}
:label: def-nrl-invariant-expectation

Let $A$ be a unital C*-algebra and let $B\subseteq A$ be a masa. A conditional expectation $E:A\rightarrow B$ is
said to be *invariant* if

$$
E(xax^{\ast })=xE(a)x^{\ast }\qquad (a\in A,\ x\in N(A|B)).
$$ (eq-nrl-invariant-expectation)
:::

:::{prf:remark}
:label: rem-nrl-invariant-expectation-literature

The terminology follows
Brown–Fuller–Pitts–Reznikoff: if $\mathcal{S}\subseteq N(A|B)$ is a
generating $\ast $-semigroup, a conditional expectation satisfying {eq}`eq-nrl-invariant-expectation` for every $x\in \mathcal{S}$ is called an $\mathcal{S}$-invariant conditional expectation; when $\mathcal{S}=N(A|B)$,
it is called simply an invariant conditional expectation (Definition 3.13 of {cite}`BrownFullerPittsReznikoff2024`). The same terminology is used in their
sequel (Example 3.8 and the discussion following Notation 3.9 of {cite}`BrownFullerPittsReznikoff2025`). The covariance identity itself appeared earlier
under the terminology that the expectation is *normalised by a
normaliser*, or by a family of normalisers (Definition 2.5 and
Theorem 2.7 of {cite}`CrytserNagy2017`). For unitary normalisers, the same
identity also defines the normaliser of a conditional expectation (Definition 2.1 of {cite}`ArgeramiStojanoff1999`).
:::

:::{prf:lemma}
:label: lem-nrl-regular-expected-invariant

Let $A$ be a unital C*-algebra and
let $B\subseteq A$ be a regular masa. If $B$ is the range of a conditional
expectation $E:A\rightarrow B$, then $E$ is the unique conditional
expectation from $A$ onto $B$ and is invariant.
:::

:::{prf:proof}
The uniqueness of $E$ follows from Theorem 3.5 and Remark 3.8 of {cite}`Pitts2017`. The normaliser-covariance identity {eq}`eq-nrl-invariant-expectation` follows from Proposition 3.14 and the
discussion preceding it of {cite}`Pitts2017`: the numbered proposition is
stated for the pseudo-expectation, and the observation recorded just before
it is that, when the pseudo-expectation is an honest conditional expectation
onto $B$, the identity there becomes $E(v^{\ast }xv)=v^{\ast }E(x)v$. Both
conclusions are also stated together in Examples 3.15(ii)(b) of {cite}`BrownFullerPittsReznikoff2024`.
:::

Regularity alone does not imply the existence of a conditional expectation,
and hence does not imply the existence of an invariant one; see Example 1.2 of {cite}`Pitts2017`. {prf:ref}`lem-nrl-regular-expected-invariant` shows, however, that if a conditional
expectation onto a regular masa exists, then it is necessarily unique and
invariant.

:::{prf:definition}
:label: def-nrl-Cartan

Let $A$ be a separable unital C*-algebra and let $B\subseteq A$ be a masa. Then $B$ is a *Cartan subalgebra* of $A$ if it
is regular in $A$ and there exists a faithful conditional expectation $E:A\rightarrow B$.
:::

By {prf:ref}`lem-nrl-regular-expected-invariant`, the expectation $E$ in
{prf:ref}`def-nrl-Cartan` is unique and invariant. Invariance also
follows directly from the Weyl groupoid model: the expectation is
restriction to the unit space, and {eq}`eq-nrl-invariant-expectation` follows
from convolution, using the identification of the open support of $\widehat{n}$ with the bisection attached to a normaliser $n$ (Proposition 4.7 and
Corollary 5.6(ii) of {cite}`Renault2008`) and the groupoid model (Theorem 5.9 of {cite}`Renault2008`); neither of these results states the
covariance identity itself. Examples of regular masas admitting a
nonfaithful conditional expectation can be found in Corollary 2.9,
Theorem 3.1, and Remark 3.2 of {cite}`ExelPittsZarikian2023` and Examples 3.15(ii)(c) of {cite}`BrownFullerPittsReznikoff2024`.

:::{prf:definition}
:label: def-nrl-diagonal

Let $A$ be a unital C*-algebra and $D\subseteq A$ a
unital abelian C*-subalgebra. The subalgebra $D$ is a *C*-diagonal* in $A$ if:

1. it is a masa;
2. there exists a faithful conditional expectation $E:A\rightarrow D$;
3. $D+\mathrm{span}\,N_{\mathrm{f}}(A|D)$ is dense in $A$.
:::

:::{prf:remark}
:label: rem-nrl-terminology-original-definition-due-kumjian

The terminology *C*-diagonal* and the original definition are due to
Kumjian (Definition 3$^{\circ}$ of {cite}`Kumjian1986`).
:::

Renault defines a C*-diagonal to be a Cartan subalgebra with the unique
extension property (the paragraph preceding Proposition 5.11 of {cite}`Renault2008`), and Proposition 5.11 of {cite}`Renault2008`
states that a Cartan subalgebra has the unique extension property if and
only if its Weyl groupoid is principal. Combining the two, for a separable
unital C*-algebra $A$ and a unital C*-subalgebra $B$ of $A$, $B$ is a
C*-diagonal if and only if it is a Cartan subalgebra whose Weyl groupoid is
principal.

The following is a combination of the extension-property characterisation of
Archbold–Bunce–Gregson (Corollary 2.7 of {cite}`ArchboldBunceGregson1982`) and
the Kumjian–Renault groupoid characterisation of diagonals; see Proposition 5.11 of {cite}`Renault2008`.

:::{prf:proposition}
:label: prop-nrl-cstar-diagonal-uep

Let $A$ be a separable unital C*-algebra,
and let $B\subseteq A$ be a Cartan subalgebra. The following assertions are
equivalent:

1. $B$ is a C*-diagonal;
2. $B$ is a Cartan subalgebra with the UEP.
:::

:::{prf:proof}
For a Cartan pair, the unique extension property holds if and only if the
Weyl groupoid is principal (Proposition 5.11 of {cite}`Renault2008`),
and, by the same proposition, principality of the Weyl groupoid is precisely
the condition that the Cartan subalgebra be a C*-diagonal; see also {cite}`Kumjian1986`.
:::

(sec-nrl-normalizer-correction)=
### Normaliser correction

We introduce a further property for unital inclusions of C*-algebras.

:::{prf:definition}
:label: def-nrl-normalizer-correction

Let $A$ be a unital C*-algebra, and let $B\subseteq A$ be a unital C*-subalgebra. We say that $B$ has the *normaliser-correction property in $A$* if:

- (NC) For every $\varepsilon >0$ there is $\delta >0$ such that,
  whenever $u\in U(A)$ and $\beta \in \mathrm{Aut}(A|B)$ satisfy

  $$
  \Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta ,
  $$

  there is $w\in U(A|B)$ such that $\Vert u-w\Vert <\varepsilon $.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-nrl-nc-characterization`.* (1)$\Rightarrow $(2). We first record the local factorisation furnished by
(NC). Given $\varepsilon >0$, choose a corresponding $\delta >0$.
If $\gamma \in \mathrm{Aut}(A\Vert B)$ and $\Vert \gamma -\mathrm{id}_{A}\Vert <\delta $, write $\gamma =\mathrm{Ad}(u)\circ \beta $ with $u\in
U(A)$ and $\beta \in \mathrm{Aut}(A|B)$. Choose $n\in U(A|B)$ with $\Vert
u-n\Vert <\varepsilon $ and put

$$
v:=un^{\ast },\qquad \sigma :=\mathrm{Ad}(n)\circ \beta .
$$

Then $\sigma \in \mathrm{Aut}(A|B)$, $\gamma =\mathrm{Ad}(v)\circ \sigma $,
and $\Vert v-1\Vert =\Vert u-n\Vert <\varepsilon $.

Let $(\alpha _{j})$ be a sequence in $\mathrm{Aut}(A\Vert B)$ such that $\Vert \alpha _{j}-\alpha \Vert \rightarrow 0$ for some $\alpha \in \mathrm{Aut}(A)$. It suffices to prove that $\alpha \in \mathrm{Aut}(A\Vert B)$.

For each $k\geq 1$, apply this factorisation with $\varepsilon _{k}=2^{-k}$,
and let $\delta _{k}>0$ be the resulting tolerance. Pass to a subsequence,
relabeled $(\alpha _{k})$, such that

$$
\Vert \alpha _{k}^{-1}\alpha _{k+1}-\mathrm{id}_{A}\Vert =\Vert \alpha
_{k+1}-\alpha _{k}\Vert <\delta _{k}.
$$ (eq-nrl-fast-subsequence)

This is possible because the original sequence is norm Cauchy. Since $\mathrm{Aut}(A\Vert B)$ is a group, each right increment

$$
\gamma _{k}:=\alpha _{k}^{-1}\alpha _{k+1}
$$

belongs to $\mathrm{Aut}(A\Vert B)$. The factorisation above and {eq}`eq-nrl-fast-subsequence` give

$$
\gamma _{k}=\mathrm{Ad}(v_{k})\circ \sigma _{k},\qquad \sigma _{k}\in
\mathrm{Aut}(A|B),\qquad \Vert v_{k}-1\Vert <2^{-k}.
$$

Write $\alpha _{1}=\mathrm{Ad}(w_{1})\circ \rho _{1}$, where $w_{1}\in U(A)$
and $\rho _{1}\in\mathrm{Aut}(A|B)$. Inductively define

$$
w_{k+1}:=\alpha _{k}(v_{k})w_{k},\qquad \rho _{k+1}:=\rho _{k}\sigma _{k}.
$$

We claim that

$$
\alpha _{k}=\mathrm{Ad}(w_{k})\circ \rho _{k}\qquad (k\geq 1).
$$ (eq-nrl-alpha-factorization)

The assertion is true at $k=1$. If it holds at $k$, then

$$
\begin{aligned}
\alpha _{k+1}& =\alpha _{k}\circ \gamma _{k} \\
& =\alpha _{k}\circ \mathrm{Ad}(v_{k})\circ \sigma _{k} \\
& =\mathrm{Ad}(\alpha _{k}(v_{k}))\circ \alpha _{k}\circ \sigma _{k} \\
& =\mathrm{Ad}(\alpha _{k}(v_{k})w_{k})\circ \rho _{k}\circ \sigma _{k} \\
& =\mathrm{Ad}(w_{k+1})\circ \rho _{k+1},
\end{aligned}
$$

which proves the induction.

Because every $\alpha _{k}$ is isometric,

$$
\begin{aligned}
\Vert w_{k+1}-w_{k}\Vert & =\Vert (\alpha _{k}(v_{k})-1)w_{k}\Vert \\
& =\Vert v_{k}-1\Vert <2^{-k}.
\end{aligned}
$$

Thus $(w_{k})$ is norm Cauchy. Let $w=\lim_{k}w_{k}$. The norm limit of
unitaries is unitary, so $w\in U(A)$.

By {eq}`eq-nrl-alpha-factorization`,

$$
\rho _{k}=\mathrm{Ad}(w_{k}^{\ast })\circ \alpha _{k}.
$$

It follows that

$$
\rho _{k}\longrightarrow \rho :=\mathrm{Ad}(w^{\ast })\circ \alpha
$$

uniformly. We claim that $\mathrm{Aut}(A|B)$ is uniformly closed in $\mathrm{Aut}(A)$. Indeed, suppose that $(\beta _{j})$ is a sequence in $\mathrm{Aut}(A|B)$ converging uniformly to $\beta \in \mathrm{Aut}(A)$. For $b\in B$ one
has $\beta (b)=\lim_{j}\beta _{j}(b)\in B$, so $\beta (B)\subseteq B$; since
$\Vert \beta _{j}^{-1}-\beta ^{-1}\Vert =\Vert \beta _{j}-\beta \Vert
\rightarrow 0$ by bi-invariance of the uniform metric, the same argument
gives $\beta ^{-1}(B)\subseteq B$, whence $\beta (B)=B$. This closedness
shows that $\rho \in \mathrm{Aut}(A|B)$. Therefore

$$
\alpha =\mathrm{Ad}(w)\circ \rho \in \mathrm{Aut}(A\Vert B),
$$

as required.

(2)$\Rightarrow $(1). Assume that $\mathrm{Aut}(A\Vert B)$ is uniformly
closed. Let $X:=\mathrm{Aut}(A\Vert B)/\mathrm{Aut}(A|B)$ be the space of
left cosets $\alpha \mathrm{Aut}(A|B)$. Let $d_{0}$ be the (two-sided
invariant) uniform metric on $\mathrm{Aut}\left( A\right) $. Since $\mathrm{Aut}(A|B)$ is closed,

$$
\bar{d}(\alpha \mathrm{Aut}(A|B),\gamma \mathrm{Aut}(A|B)):=\inf_{\beta \in
\mathrm{Aut}(A|B)}d_{0}(\alpha ,\gamma \beta )
$$

is a compatible complete metric on $X$. The map

$$
p:U(A)\longrightarrow X,\qquad p(u)=\mathrm{Ad}(u)\mathrm{Aut}(A|B),
$$

is continuous and onto by the product description of $\mathrm{Aut}(A\Vert B)$. Since $A$ is separable, $U(A)$ is separable, and hence $X$ is separable.
Thus $X$ is Polish.

The Polish group $U(A)$ acts continuously and transitively on $X$ by

$$
v\cdot (\alpha \mathrm{Aut}(A|B)):=(\mathrm{Ad}(v)\circ \alpha )\mathrm{Aut}(A|B).
$$

The Effros Open Mapping Theorem (Theorem 2.1, the implication (2)$\Rightarrow $(1) of {cite}`Effros1965`) therefore shows that the orbit
map $p$ is open, its hypothesis being automatic here since the single orbit $X$ is Polish. Given $\varepsilon >0$, the set

$$
p(\{v\in U(A):\Vert v-1\Vert <\varepsilon \})
$$

is consequently a neighbourhood of $\mathrm{Aut}(A|B)$ in $X$. By continuity
of the quotient map $\mathrm{Aut}(A\Vert B)\rightarrow X$, there is $\delta
>0$ such that every $\gamma \in \mathrm{Aut}(A\Vert B)$ with $\Vert \gamma -\mathrm{id}_{A}\Vert <\delta $ can be written

$$
\gamma =\mathrm{Ad}(v)\circ \sigma ,\qquad \Vert v-1\Vert <\varepsilon
,\quad \sigma \in \mathrm{Aut}(A|B).
$$

Now suppose that $u\in U(A)$ and $\beta \in \mathrm{Aut}(A|B)$ satisfy $\Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta $. Apply the
preceding factorisation to $\gamma =\mathrm{Ad}(u)\circ \beta $. Then

$$
\mathrm{Ad}(v^{\ast }u)=\sigma \circ \beta ^{-1}\in \mathrm{Aut}(A|B).
$$

Thus $w:=v^{\ast }u$ belongs to $U(A|B)$ and $\Vert u-w\Vert =\Vert
1-v^{\ast }\Vert <\varepsilon $. This concludes the proof that (NC) holds.
:::

(sec-nrl-examples)=
### Examples

In this subsection we record several examples of unital inclusions
satisfying (NC).

:::{prf:proposition} Dimension-free finite-dimensional normaliser correction
:label: prop-nrl-finite-dimensional-nc

Let $A$ be a unital C*-algebra and let $B\subseteq A$ be a unital finite-dimensional abelian C*-subalgebra. Then $B$
satisfies (NC). More precisely, if $0<\delta <1$, $u\in U(A)$ and $\beta \in\mathrm{Aut}(A|B)$ satisfy

$$
\Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta ,
$$

then there is $w\in U(A|B)$ such that $\Vert u-w\Vert <2\delta $.
:::

:::{prf:proof}
Put $\gamma :=\mathrm{Ad}(u)\circ \beta $, let $\mu $ be normalised Haar
measure on the compact group $U(B)$, and set

$$
x:=\int_{U(B)}\gamma (z)z^{\ast }\,d\mu (z).
$$

Since $\Vert \gamma (z)-z\Vert <\delta $ for $z\in U(B)$, one has $\Vert
x-1\Vert <\delta $. Moreover, invariance of Haar measure gives

$$
\gamma (y)xy^{\ast }=x\qquad (y\in U(B)),
$$

and hence $\gamma (b)x=xb$ for every $b\in B$. In particular, $x$ is
invertible, $x^{\ast }x\in B^{\prime }\cap A$, and the polar unitary $v:=x(x^{\ast }x)^{-1/2}$ satisfies

$$
\gamma (b)v=vb\qquad (b\in B).
$$

If $\eta :=\Vert x-1\Vert $, then the spectrum of $|x|$ is contained in $[1-\eta ,1+\eta ]$. Therefore

$$
\Vert v-x\Vert=\Vert 1-|x|\Vert\leq\eta, \qquad \Vert v-1\Vert \leq
2\eta<2\delta .
$$

Thus $vBv^{\ast }=\gamma (B)=uBu^{\ast }$, and $w:=v^{\ast }u$ belongs to $U(A|B)$ with $\Vert u-w\Vert =\Vert v-1\Vert <2\delta $.
:::

:::{prf:proposition}
:label: prop-nrl-split-homogeneous-nc

Let $A$ be a unital C*-algebra and let $B\subseteq A$ be a unital C*-subalgebra. Suppose that there are mutually
orthogonal projections $p_{1},\ldots ,p_{m}\in B$ with sum $1$ such that

$$
B=\bigoplus_{i=1}^{m}ZAp_{i}.
$$

Then $B$ satisfies (NC). In particular, the standard diagonal $C(X)\otimes D_{m}$ in $C(X)\otimes M_{m}$ satisfies (NC).
:::

:::{prf:proof}
Fix $\varepsilon >0$. Choose $0<\eta <1$ so small that the polar unitary of
any $x$ with $\Vert x-1\Vert <\eta $ is within $\varepsilon $ of $1$, and
put $\delta :=\eta /m$. Given $u\in U(A)$ and $\beta \in \mathrm{Aut}(A|B)$,
put $\gamma :=\mathrm{Ad}(u)\circ \beta $ and assume that $\Vert \gamma -\mathrm{id}_{A}\Vert <\delta $. For $q_{i}:=\gamma (p_{i})$, set $x:=\sum_{i}q_{i}p_{i}$. Then $\Vert x-1\Vert <m\delta =\eta $ and $xp_{i}=q_{i}x$. The polar unitary $v$ of $x$ therefore satisfies

$$
\Vert v-1\Vert <\varepsilon ,\qquad vp_{i}v^{\ast }=q_{i}\quad (1\leq i\leq
m).
$$

Every automorphism of $A$ preserves $ZA$. Therefore

$$
\gamma (B)=\bigoplus_{i=1}^{m}ZAq_{i}=vBv^{\ast }.
$$

Since $\gamma (B)=uBu^{\ast }$, the unitary $v^{\ast }u$ normalises $B$ and
is within $\varepsilon $ of $u$.
:::

:::{prf:remark}
:label: rem-nrl-propositions-elementary-not-require-masa

{prf:ref}`prop-nrl-finite-dimensional-nc` and {prf:ref}`prop-nrl-split-homogeneous-nc` are elementary and do not require $B$ to be a
masa or a Cartan subalgebra. For Cartan inclusions, the effective-groupoid
theorem below gives a uniform result without a global labelling of the
sheets, properness, or bounds on orbit size or isotropy.
:::

(sec-nrl-normalizer-correction-for-cartan-subalgebras)=
### Normaliser correction for Cartan subalgebras

We begin with a lemma using groupoid models for Cartan pairs. For background
on topological groupoids, twists, and their C*-algebras, see {cite}`Kumjian1986,Renault2008`.

:::{prf:lemma}
:label: lem-nrl-effective-distance-estimate

Let $G$ be a second-countable
locally compact Hausdorff effective étale groupoid with compact unit
space $X$, let $\Sigma $ be a twist over $G$, and put

$$
A=C_{r}^{\ast }(G;\Sigma ),\qquad D=C(X).
$$

Let $L\rightarrow G$ be the line bundle associated with $\Sigma $. Using the
canonical identification $L|_{X}\cong X\times\mathbb{C}$, the canonical
expectation is the faithful conditional expectation $E:A\rightarrow D$
determined on $C_{c}(G,L)$ by

$$
E(f)=f|_{X}\qquad \bigl(f\in C_{c}(G,L)\bigr).
$$

Then

$$
\Vert a-E(a)\Vert \leq \sup_{z\in U(D)}\Vert az-za\Vert \qquad (a\in A).
$$ (eq-nrl-effective-distance-estimate)

In particular, $D$ satisfies metric normality with constant $1$.
:::

:::{prf:proof}
Let

$$
X_0:=\{x\in X:G_x^x=\{x\}\}.
$$

Effectiveness implies that $X_0$ is dense in $X$; this is also Lemma 3.1 of {cite}`BrownClarkFarthingSims2014`. For completeness, choose a countable
cover of $G\setminus X$ by open bisections $(U_j)_{j\geq 1}$. For each $j$,
the set

$$
F_j:=\{s(\gamma):\gamma\in U_j,\ r(\gamma)=s(\gamma)\}
$$

is relatively closed in the open set $s(U_j)$, and it has empty interior:
otherwise, after restricting $U_j$, one would obtain a nonempty open subset
of $\mathrm{Iso}(G)\setminus X$, contrary to effectiveness. It follows that $F_j$ is nowhere dense in $X$. Since $X$ is a Baire space, the complement of $\bigcup_j F_j$ is dense, and this complement is precisely $X_0 $. The
representation

$$
\pi_0:=\bigoplus_{x\in X_0}\lambda_x
$$

is faithful. Indeed, if $\pi_0(a)=0$, then

$$
E(a^{\ast}a)(x)=\Vert\lambda_x(a)\delta_x\Vert^2=0\qquad(x\in X_0).
$$

Continuity and density give $E(a^{\ast}a)=0$, and faithfulness of the
canonical expectation gives $a=0$. Hence

$$
\Vert a\Vert=\sup_{x\in X_0}\Vert\lambda_x(a)\Vert\qquad(a\in A).
$$ (eq-nrl-free-regular-faithful)

Fix $x\in X_0$. Triviality of $G_x^x$ implies that $r:G_x\to Gx$ is
injective. On $\ell^2(G_x,L)$, let $\mathcal{M}_x$ be the algebra of all
operators diagonal with respect to the one-dimensional fibres indexed by $G_x $, and let

$$
Q_x:\mathcal{B}(\ell^2(G_x,L))\longrightarrow\mathcal{M}_x
$$

be the standard diagonal expectation. Directly from the regular
representation formula,

$$
Q_x(\lambda_x(a))=\lambda_x(E(a))\qquad(a\in A).
$$

The unitary group $\lambda_x(U(D))$ is strong-operator dense in $U(\mathcal{M}_x)$. To see this, prescribe arbitrary phases on finitely many coordinates.
Their ranges are distinct points of $X$, and a continuous circle-valued
function on $X$ with those values is obtained by first extending real
arguments and then exponentiating. On the other hand, $Q_x$ is obtained as
the weak-operator limit of the finite averages over diagonal sign changes on
larger and larger finite sets of coordinates. Thus, for each operator $b$, $Q_x(b)$ belongs to the weak-operator closed convex hull of $\{q
bq^{\ast}:q\in U(\mathcal{M}_x)\}$. Strong density of $\lambda_x(U(D))$
allows the latter diagonal unitaries to be replaced by unitaries in $\lambda_x(U(D))$: on unitaries, strong convergence entails strong$^{\ast}$
convergence, so $q\mapsto qbq^{\ast}$ is continuous from the strong topology
on $U(\mathcal{M}_x)$ to the weak operator topology. Weak lower
semicontinuity of the norm then gives

$$
\begin{aligned}
\Vert\lambda_x(a-E(a))\Vert &\leq\sup_{z\in U(D)}
\Vert\lambda_x(a)-\lambda_x(zaz^{\ast})\Vert \\
&\leq\sup_{z\in U(D)}\Vert az-za\Vert.
\end{aligned}
$$

Taking the supremum over $x\in X_0$ and using {eq}`eq-nrl-free-regular-faithful` proves {eq}`eq-nrl-effective-distance-estimate`.
:::

:::{prf:theorem}
:label: thm-nrl-effective-twist-nc

Let $G$ be a second-countable locally compact
Hausdorff effective étale groupoid with compact unit space $X$, let $\Sigma $ be a twist over $G$, and put

$$
A=C_{r}^{\ast }(G;\Sigma ),\qquad D=C(X).
$$

If $0<\delta <1$, $u\in U(A)$ and $\beta \in \mathrm{Aut}(A|D)$ satisfy

$$
\Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta ,
$$

then there is $n\in U(A|D)$ such that

$$
\Vert u-n\Vert <2\delta .
$$

Consequently, $D$ has the normaliser-correction property.
:::

:::{prf:proof}
Let $L\rightarrow G$ be the line bundle associated with $\Sigma $, and use
the canonical contractive coefficient map

$$
j:C_{r}^{\ast }(G;\Sigma )\longrightarrow C_{0}(G,L),\qquad a\longmapsto
\widehat{a};
$$

see {cite}`Kumjian1986,Renault2008`. Put

$$
\rho :=\Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta .
$$

Multiplication on the right by $u$ gives

$$
\Vert u\beta (f)-fu\Vert \leq \rho \qquad (f\in C(X),\ \Vert f\Vert \leq 1).
$$ (eq-nrl-effective-twist-intertwining-defect)

Let $\varphi :X\rightarrow X$ be the homeomorphism induced by $\beta $, so
that, in the convention of [](#sec-nrl-notation),

$$
\beta (f)=f\circ \varphi ^{-1}\text{,\qquad that is,\qquad }\beta
(f)(x)=f(\varphi ^{-1}(x))\qquad (f\in C(X),\ x\in X).
$$

For $x\in X$, let $\lambda _{x}$ be the regular representation on $\ell
^{2}(G_{x},L)$ and put $\xi _{x}:=\lambda _{x}(u)\delta _{x}$. This is a
unit vector whose $\gamma $-coordinate is $\widehat{u}(\gamma )$. Applying {eq}`eq-nrl-effective-twist-intertwining-defect` to $\delta _{x}$ gives

$$
\biggl(\sum_{\gamma \in G_{x}}|f(\varphi ^{-1}(x))-f(r(\gamma ))|^{2}|\widehat{u}(\gamma )|^{2}\biggr)^{1/2}\leq \rho
$$ (eq-nrl-effective-twist-column-estimate)

for $f$ in the unit ball of $C(X)$.

Let

$$
X_{0}:=\{x\in X:G_{x}^{x}=\{x\}\}.
$$

This set is dense by effectiveness; see {prf:ref}`lem-nrl-effective-distance-estimate`. Fix $x\in X_{0}$. A finite-set
approximation in {eq}`eq-nrl-effective-twist-column-estimate` shows first that
$\varphi ^{-1}(x)\in Gx$. Indeed, if this failed, then for every finite $F\subseteq G_{x}$ one could choose $f$ in the unit ball of $C(X)$ which is $1 $ at $\varphi ^{-1} (x)$ and $-1$ on $r(F)$. Equation {eq}`eq-nrl-effective-twist-column-estimate` would give

$$
4\sum_{\gamma \in F}|\widehat{u}(\gamma )|^{2}\leq \rho ^{2}.
$$

Letting $F$ exhaust the mass of the unit vector $\xi _{x}$ would yield $4\leq \rho ^{2}$, contrary to $\rho <1$. Since $G_{x}^{x}$ is trivial, there
is therefore a unique arrow $\gamma _{x}\in G_{x}$ such that $r(\gamma
_{x})=\varphi ^{-1}(x)$.

Now let $F$ range over the finite subsets of $G_{x}\setminus \{\gamma _{x}\}$. The same choice of $f$, equal to $1$ at $\varphi ^{-1}(x)$ and to $-1$ on $r(F)$, gives

$$
4\sum_{\gamma \in F}|\widehat{u}(\gamma )|^{2}\leq \rho ^{2}.
$$

Since $\Vert \xi _{x}\Vert =1$, passage to the supremum over $F$ gives

$$
|\widehat{u}(\gamma _{x})|\geq q:=\sqrt{1-\frac{\rho ^{2}}{4}}>\frac{\rho }{2}.
$$

The last inequality uses $\rho <1$.

The point at which neither properness nor an isotropy bound is needed is the
passage from $X_{0}$ to all of $X$. The canonical coefficient section $\widehat{u}$ belongs to $C_{0}(G,L)$, so

$$
K_{q}:=\{\gamma \in G:|\widehat{u}(\gamma )|\geq q\}
$$

is compact. Since $G$ is second-countable, this compact space is metrizable.
Fix $x\in X$, choose a sequence $(x_{k})$ in $X_{0}$ converging to $x$, and
consider the arrows $\gamma _{x_{k}}\in K_{q}$. After passing to a
subsequence, compactness gives $\gamma _{x_{k}}\rightarrow \gamma $ for some
$\gamma \in K_{q}$. Continuity of $s$, $r$, $\varphi $, and $|\widehat{u}|$
gives

$$
s(\gamma )=x,\qquad r(\gamma )=\varphi ^{-1}(x),\qquad |\widehat{u}(\gamma
)|\geq q.
$$ (eq-nrl-effective-twist-extension-to-isotropy)

Set

$$
T:=\{\gamma \in G:|\widehat{u}(\gamma )|>\rho /2\}.
$$

If $r(\gamma )\neq \varphi ^{-1}(s(\gamma ))$, choose $f$ in the unit ball
of $C(X)$ which is $1$ at $\varphi ^{-1}(s(\gamma ))$ and $-1$ at $r(\gamma
) $. Taking the $\gamma $-coefficient in {eq}`eq-nrl-effective-twist-intertwining-defect` and using contractivity of
the coefficient map gives

$$
2|\widehat{u}(\gamma )|=|\widehat{u\beta (f)-fu}(\gamma )|\leq \rho .
$$

Hence

$$
T\subseteq \{\gamma \in G:r(\gamma )=\varphi ^{-1}(s(\gamma ))\}.
$$ (eq-nrl-effective-twist-matching-set)

The set $T$ is open, and {eq}`eq-nrl-effective-twist-extension-to-isotropy`
shows that it contains at least one arrow with each source.

Effectiveness shows that it contains at most one. Indeed, if distinct $\gamma ,\eta \in T$ had the same source, then {eq}`eq-nrl-effective-twist-matching-set` would give them the same range.
Choose disjoint open bisections $U,V\subseteq T$ through $\gamma ,\eta $ and
restrict them to have the same source. Corresponding arrows then have the
same range, so

$$
UV^{-1}\subseteq \mathrm{Iso}(G)
$$

would be an open set containing the nonunit isotropy arrow $\gamma \eta
^{-1} $, a contradiction. Thus $T$ contains exactly one arrow with each
source. Since $\varphi $ is a homeomorphism, it also contains exactly one
arrow with each range. It is therefore an open full bisection. The map $s|_{T}:T\rightarrow X$ is a homeomorphism, so $T$ is compact and hence
clopen.

Restrict $\widehat{u}$ to $T$ and extend by zero. The resulting $v\in
C_{c}(G,L)$ is supported on a full bisection and is bounded away from zero
there: the arrow supplied by {eq}`eq-nrl-effective-twist-extension-to-isotropy`
is the unique arrow in $T$ with its source, so $|\widehat{u}|\geq q$
throughout $T$. Thus $v^{\ast }v$ and $vv^{\ast }$ are invertible in $D$,
and

$$
w:=v(v^{\ast }v)^{-1/2}
$$

is a unitary normaliser of $D$. Moreover,

$$
w\beta (f)=fw\qquad (f\in D).
$$ (eq-nrl-effective-twist-exact-intertwiner)

Set $a:=w^{\ast }u$. From the original defect and {eq}`eq-nrl-effective-twist-exact-intertwiner`,

$$
\sup_{z\in U(D)}\Vert az-za\Vert \leq \rho .
$$

{prf:ref}`lem-nrl-effective-distance-estimate` gives

$$
\Vert a-E(a)\Vert \leq \rho <\delta .
$$

Put $d:=E(a)$. Since $a$ is unitary and $\Vert a-d\Vert <1$, $d$ is
invertible. Its polar unitary $z:=d|d|^{-1}$ belongs to $U(D)$. If $\eta
:=\Vert a-d\Vert $, then

$$
1-\eta \leq |d|\leq 1+\eta ,
$$

and hence

$$
\Vert d-z\Vert =\Vert |d|-1\Vert \leq \eta .
$$

Therefore $n:=wz$ belongs to $U(A|D)$ and

$$
\Vert u-n\Vert =\Vert a-z\Vert \leq 2\eta \leq 2\rho <2\delta .
$$

For a prescribed (NC) tolerance $\varepsilon $, choose

$$
\delta <\min \left\{ 1,\frac{\varepsilon }{2}\right\} .
$$
:::

:::{prf:proof}

*Proof of {prf:ref}`cor-nrl-cartan-nc`.* Renault's reconstruction theorem (Theorem 5.9 of {cite}`Renault2008`)
represents every separable unital Cartan pair as the pair associated with a
twist over a second-countable locally compact Hausdorff *topologically
principal* étale groupoid $G$; such a groupoid is effective by Proposition 3.6(i) of {cite}`Renault2008`, and its unit space $G^{(0)}$ is
compact because $C_{0}(G^{(0)})\cong B$ is unital. {prf:ref}`lem-nrl-effective-distance-estimate` gives (1), and {prf:ref}`thm-nrl-effective-twist-nc` gives (2).
:::

The following example shows that the normaliser-correction property does not
require the unique extension property.

:::{prf:example}
:label: ex-nrl-irrational-rotation-define-free-action

Let an irrational rotation define a free action $\mathbb{Z}\curvearrowright
\mathbb{T}$, and let $\mathbb{Z}/2\mathbb{Z}\curvearrowright \mathbb{T}$ act
by reflection $z\mapsto \overline{z}$. Form the product of the two
transformation groupoids:

$$
G:=\bigl(\mathbb{Z}\ltimes \mathbb{T}\bigr)\times \bigl((\mathbb{Z}/2\mathbb{Z})\ltimes \mathbb{T}\bigr).
$$

Then $G$ is second-countable, locally compact, Hausdorff, effective and étale, with compact unit space $\mathbb{T}^{2}$. It is nonproper because its
first factor is nonproper. Its isotropy is trivial away from the two
reflection-fixed circles and has order two on those circles. Thus

$$
\sup_{x\in G^{(0)}}|G_{x}^{x}|=2.
$$

For the trivial twist, $C(\mathbb{T}^{2})\subseteq C_{r}^{\ast }(G)$ is a
maximal abelian subalgebra of $C_{r}^{\ast }(G)$ and has the
normaliser-correction property by {prf:ref}`thm-nrl-effective-twist-nc`, but
it does not satisfy (UEP), since its Weyl groupoid $G$ is not
principal; see Proposition 5.11 of {cite}`Renault2008` and {prf:ref}`prop-nrl-cstar-diagonal-uep`.
:::

:::{prf:remark}
:label: rem-nrl-KK

For C*-subalgebras $C_{1},C_{2}$ of a fixed C*-algebra,
their *Kadison–Kastler distance *$d_{\mathrm{KK}}$ is the Hausdorff
distance between their closed unit balls. This metric was introduced by
Kadison–Kastler (Definition A, p. 39 of {cite}`KadisonKastler1972`). In the context of
{prf:ref}`thm-nrl-effective-twist-nc`, put $\gamma =\mathrm{Ad}(u)\circ \beta
$ and $\rho =\Vert \gamma -\mathrm{id}_{A}\Vert $ as in the theorem. Since $\gamma (D)=uDu^{\ast }$ and $\Vert \gamma ^{-1}-\mathrm{id}_{A}\Vert =\rho $, the hypothesis implies the two-sided estimate

$$
d_{\mathrm{KK}}(D,uDu^{\ast })\leq \rho .
$$

Thus {prf:ref}`thm-nrl-effective-twist-nc` lies naturally beside the uniform
perturbation theory of operator algebras initiated in {cite}`KadisonKastler1972,Christensen1977Perturbation`. For foundational
near-inclusion and continuous-trace results, see {cite}`Christensen1980,PhillipsRaeburn1981`; for the stability of
C*-algebraic invariants and the spatial isomorphism theorem for close
separable nuclear C*-algebras, see {cite}`ChristensenSinclairSmithWhite2010,ChristensenSinclairSmithWhiteWinter2012`; and for
perturbations of type $\mathrm{II}_{1}$ factors and their Cartan masas, see
{cite}`CameronChristensenSinclairSmithWhiteWiggins2017`. The conclusion here retains substantially
more of the Cartan structure.
:::

:::{prf:remark}
:label: rem-nrl-exact-normalizers-cartan-subalgebra-renault

For exact normalisers of a Cartan subalgebra, Renault's support theorem
identifies the associated partial homeomorphisms with open bisections (Propositions 4.8 and 4.13 of {cite}`Renault2008`). The converse direction was
established in Theorem 3.1 of {cite}`ArmstrongBrownClarkCourtneyLinMcCormickRamagge2023`: for Hausdorff étale groupoids, the property that normalisers in every reduced twisted
groupoid C*-algebra have open-bisection support is equivalent to
effectiveness.
:::

:::{prf:remark}
:label: rem-nrl-theorem-perturbative-extracts-full-bisection

{prf:ref}`thm-nrl-effective-twist-nc` is perturbative: it extracts a full
bisection and a unitary normaliser from a uniform approximate intertwining
relation. The relevant finite-dimensional near-inclusion result is
Christensen's partial-isometry theorem (Theorem 5.3, pp. 259–260 of {cite}`Christensen1980`); its AF finite-subspace extension is Proposition 6.6, p. 264 of {cite}`Christensen1980`, whose implementer is a
partial isometry. The closest quantitative predecessor for general masas
located in the literature is the type $\mathrm{II}_{1}$ work of
Sinclair–Smith and Popa–Sinclair–Smith {cite}`SinclairSmith2001,PopaSinclairSmith2004`, which controls $2$-norm
distance to the normaliser from uniform closeness of masas in $2$-norm.

There are two closer operator-norm comparisons. First, the continuous-trace
theorem of Phillips–Raeburn and the separable nuclear theorem of
Christensen–Sinclair–Smith–White–Winter implement spatial conjugacy in
the generated von Neumann algebra (Theorem 4.22, p. 69 of {cite}`PhillipsRaeburn1981`) and {cite}`ChristensenSinclairSmithWhiteWinter2012`.
They do not place a uniformly small implementing unitary in the original
C*-algebra. Second, Christensen's injective von Neumann near-inclusion
theorem does give a small unitary in the generated von Neumann algebra (Theorem 4.3, p. 256 of {cite}`Christensen1980`), and it has been used to
transport Cartan masas between close type $\mathrm{II}_{1}$ factors (Theorem 2.1 of {cite}`CameronChristensenSinclairSmithWhiteWiggins2017`). Passing to a von Neumann envelope,
however, loses the conclusion that the correction belongs to $C_{r}^{\ast
}(G;\Sigma )$ and has full-bisection support. A third operator-norm
comparison comes from uniform Roe algebras, which are the reduced
C*-algebras of the principal, hence effective, coarse groupoids of
bounded-geometry metric spaces. For an infinite such space $X$, the unit
space is the compact space $\beta X$, but the groupoid is not second
countable. White–Willett established uniqueness theorems for Roe Cartan
subalgebras of uniform Roe algebras, up to an automorphism, and up to a
unitary under stronger geometric hypotheses on the underlying space {cite}`WhiteWillett2020`; see also the rigidity theorem of {cite}`BaudierBragaFarahKhukhroVignatiWillett2022`. Those arguments pass through von Neumann techniques
and truncations of exact normalisers, and do not contain a uniform estimate
turning an approximate relative intertwiner into an exact normaliser. Since
second countability fails in this infinite coarse setting, {prf:ref}`thm-nrl-effective-twist-nc` does not apply to them; conversely, the geometric
hypotheses of {cite}`WhiteWillett2020` are not available for arbitrary
Cartan pairs.
:::

:::{prf:remark}
:label: rem-nrl-results-ino-watatani-dickson-give

Results of Ino–Watatani and Dickson give small unitary conjugacy inside a
fixed ambient C*-algebra for close intermediate subalgebras of certain
finite-index inclusions {cite}`InoWatatani2014,Dickson2014`.
Those finite-index hypotheses are not available for arbitrary Cartan pairs.
There is also a linear-space analogue in the hyperreflexivity theory of
ternary masa-bimodules: one controls distance to a weak-* closed bimodule in
$\mathcal{B}(H)$ {cite}`EleftherakisLeveneTodorov2016`. Such a result neither
produces a unitary nor keeps the correcting operator in the original reduced
C*-algebra.
:::

(sec-nrl-derivations)=
### The derivation subspace

The derivation result needs only the standing masa assumption and metric
normality. Both the unique extension property (UEP) and the Cartan
hypothesis supply metric normality with constant $1$, respectively by {prf:ref}`lem-nrl-uep-estimate` and, through Renault's reconstruction theorem, {prf:ref}`lem-nrl-effective-distance-estimate`. It should be regarded as the
following elementary closed-range consequence of metric normality in the
sense of Hadwin–Shen (p. 530 of {cite}`HadwinShen2014`); see {prf:ref}`def-nrl-metric-normality`.

:::{prf:theorem}
:label: thm-nrl-derivation-closed

Suppose $A$ is a separable unital C*-algebra,
and that $B$ is a masa in $A$ that satisfies metric normality. Then

$$
\mathrm{inn}(A)+\mathrm{aut}(A|B)
$$

is a norm-closed real linear subspace of $\mathrm{aut}(A)$.
:::

:::{prf:proof}
Suppose that $B$ satisfies metric normality with constant $C>0$, and let

$$
S:iA_{\mathrm{sa}}\longrightarrow \mathcal{B}(B,A),\qquad S(k)=\mathrm{ad}(k)|_{B}
$$

be as in {prf:ref}`cor-nrl-metric-normality-skew`, so that $\ker (S)=iB_{\mathrm{sa}}$ and $\mathrm{ran}(S)$ is closed in $\mathcal{B}(B,A)$.

Let

$$
R:\mathrm{aut}(A)\longrightarrow\mathcal{B}(B,A), \qquad R(\delta)=\delta|_B.
$$

This is a bounded real-linear map of norm at most one. A bounded derivation
from the abelian C*-algebra $B$ into itself is zero, so

$$
\mathrm{aut}(A|B)=\ker(R).
$$

Furthermore,

$$
R(\mathrm{inn}(A))=\{\mathrm{ad}(k)|_B:k\in iA_{\mathrm{sa}}\}=\mathrm{ran}(S)
$$

is closed in $\mathcal{B}(B,A)$.

Finally,

$$
\mathrm{inn}(A)+\mathrm{aut}(A|B)=R^{-1}(\mathrm{ran}(S)).
$$

Indeed, if $R(\delta)=S(k)$, then $\delta-\mathrm{ad}(k)$ vanishes on $B$
and belongs to $\mathrm{aut}(A|B)$. The displayed space is therefore the
inverse image of a closed subspace under the continuous map $R$.
:::

:::{prf:corollary}
:label: cor-nrl-suppose-separable-unital-algebra-either

Suppose that $A$ is a separable unital C*-algebra and that $B\subseteq A$ is
either a Cartan subalgebra or a masa with the unique extension property.
Then

$$
\mathrm{aut}(A\Vert B)=\mathrm{inn}(A)+\mathrm{aut}(A|B)
$$

is norm closed in $\mathrm{aut}(A)$.
:::

:::{prf:proof}
In either case $B$ satisfies metric normality with constant one, by
{prf:ref}`cor-nrl-cartan-nc`(1) or {prf:ref}`lem-nrl-uep-estimate`(2). The
conclusion thus follows from {prf:ref}`thm-nrl-derivation-closed`.
:::

(sec-nrl-relative-length)=
## Relative length

We now define the derivation and automorphism lengths relative to an abelian
unital C*-subalgebra $B$ and compare them with the absolute lengths of $A$.

(sec-nrl-relative-derivation-length)=
### Relative derivation length

Let $A$ be a separable unital C*-algebra, and let $B\subseteq A$ be a
unital abelian C*-subalgebra. Retain the notation of [](#sec-nrl-notation). Define

$$
\mathrm{out}(A|B):=\frac{\mathrm{aut}(A|B)}{\mathrm{inn}(A|B)}\text{.}
$$

:::{prf:definition}
:label: def-nrl-relative-derivation-length

Let $A$ be a separable unital
C*-algebra, and let $B\subseteq A$ be a unital abelian C*-subalgebra. Then
the $B$-invariant derivation length $\ell _{\mathrm{aut}}\left( A|B\right) $
is $0$ if $\mathrm{out}(A|B)=0$, and $1+\ell _{\mathrm{Ph}}(\mathrm{Ph}^{1}\mathrm{out}(A|B))$ otherwise.
:::

:::{prf:lemma}
:label: lem-nrl-inner-implies-relative-vanishing

Let $A$ be a separable unital
C*-algebra and let $B\subseteq A$ be a masa. If every $\ast$-derivation of $A $ is inner, then $\mathrm{out}\left( A|B\right) =0$. More precisely, if $\delta $ is a $\ast$-derivation of $A$ with $\delta \left( B\right)
\subseteq B$ and $\delta =\mathrm{ad}\left( x\right) $ for some $x\in iA_{\mathrm{sa}}$, then $x\in iB_{\mathrm{sa}}$, so that $\delta \in \mathrm{inn}\left( A|B\right) $.
:::

:::{prf:proof}
By hypothesis, $\delta =\mathrm{ad}\left( x\right) $ for some $x\in iA_{\mathrm{sa}}$. For every $b\in B$ we have $\left[ x,b\right] =\delta \left(
b\right) =0$, so $x\in B^{\prime }\cap A$. Since $B$ is a masa, $B^{\prime
}\cap A=B$, and hence $x\in iB_{\mathrm{sa}}$.
:::

:::{prf:lemma}
:label: lem-nrl-bounded-inner-derivation-approximation

Let $A$ be a separable
unital C*-algebra and let $\delta$ be a bounded $\ast$-derivation of $A$.
Then there are skew-adjoint elements $h_n\in iA_{\mathrm{sa}}$ such that

$$
\Vert h_n\Vert\leq\Vert\delta\Vert\quad\text{for every }n, \qquad \mathrm{ad}(h_n)\longrightarrow\delta\quad\text{pointwise on }A.
$$
:::

:::{prf:proof}
By Theorem 8.6.5 of {cite}`Pedersen1979`, there is a positive element
$k\in A^{\ast\ast}$ such that $\delta=\mathrm{ad}(ik)$ on $A$ and $\Vert
k\Vert\leq\Vert\delta\Vert$. Kaplansky's density theorem gives a net $(a_\lambda)$ in $A_+$, with $\Vert a_\lambda\Vert\leq\Vert k\Vert$,
converging ultraweakly to $k$.

Fix $x_1,\ldots,x_m\in A$. The tuples

$$
\bigl(\lbrack ia_\lambda,x_1],\ldots,[ia_\lambda,x_m]\bigr)
$$

converge weakly in $A^m$ to $\bigl(\delta(x_1),\ldots,\delta(x_m)\bigr)$.
Indeed, every functional in $A^\ast$ is the restriction of a normal
functional on $A^{\ast\ast}$, and multiplication by a fixed element is
ultraweakly continuous. By the Hahn–Banach theorem, the weak and norm
closures of a convex subset of $A^m$ agree. Hence, for every $\varepsilon>0$, a finite convex combination $b$ of the $a_\lambda$ satisfies

$$
b\geq0,\qquad \Vert b\Vert\leq\Vert\delta\Vert,\qquad \max_{1\leq j\leq m}\Vert[ib,x_j]-\delta(x_j)\Vert<\varepsilon.
$$

Choose a dense sequence $(x_j)$ in $A$ and apply this observation with $m=n$
and $\varepsilon=1/n$ to obtain $b_n\in A_+$. Set $h_n:=ib_n$. Then $\Vert
h_n\Vert\leq\Vert\delta\Vert$, and $\mathrm{ad}(h_n)(x_j)\to\delta(x_j)$ for
every $j$. Since $\Vert\mathrm{ad}(h_n)\Vert\leq2\Vert\delta\Vert$ uniformly
in $n$, convergence extends by density to every element of $A$.
:::

:::{prf:lemma}
:label: lem-nrl-expected-derivation-approximation

Let $A$ be a unital C*-algebra
and suppose that $B\subseteq A$ is a regular masa that is the range of a
conditional expectation $E:A\rightarrow B$. Let $\delta $ be a bounded $\ast
$-derivation of $A$ that vanishes on $B$, and suppose that $h_{n}\in iA_{\mathrm{sa}}$ satisfy

$$
\sup_{n}\Vert h_{n}\Vert <\infty ,\qquad \mathrm{ad}(h_{n})\longrightarrow
\delta \quad \text{pointwise on }A.
$$

Then

$$
\mathrm{ad}(E(h_{n}))\longrightarrow \delta \quad \text{pointwise on }A.
$$
:::

:::{prf:proof}
By {prf:ref}`lem-nrl-regular-expected-invariant`, $E$ is invariant. Put $b_n:=E(h_n)$. Fix $x\in N(A|B)$. We claim that $\mathrm{exp}(t\delta
)(x)x^{\ast }\in B$ for every $t\in \mathbb{R}$. Put $\alpha :=\mathrm{exp}(t\delta )$, which is an automorphism of $A$ fixing $B$ pointwise, and $y:=\alpha (x)x^{\ast }$. For every $b\in B$, since $xbx^{\ast }$ and $x^{\ast }bx$ belong to $B$ and are fixed by $\alpha $,

$$
\alpha (x)b\alpha (x)^{\ast }=\alpha (xbx^{\ast })=xbx^{\ast },\qquad \alpha
(x)^{\ast }b\alpha (x)=\alpha (x^{\ast }bx)=x^{\ast }bx.
$$

In particular, $y^{\ast }y=x\alpha (x)^{\ast }\alpha (x)x^{\ast }=x(x^{\ast
}x)x^{\ast }=(xx^{\ast })^{2}$ and, for $b\in B$,

$$
y^{\ast }by=x\bigl(\alpha (x)^{\ast }b\alpha (x)\bigr)x^{\ast }=x(x^{\ast
}bx)x^{\ast }=(xx^{\ast })b(xx^{\ast })=b\,y^{\ast }y,
$$

using that $B$ is abelian. For $b=b^{\ast }\in B$ we then compute

$$
(yb-by)^{\ast }(yb-by)=by^{\ast }yb-by^{\ast }by-y^{\ast }byb+y^{\ast
}b^{2}y=b^{2}y^{\ast }y-b^{2}y^{\ast }y-b^{2}y^{\ast }y+b^{2}y^{\ast }y=0.
$$

Hence $y$ commutes with $B$, and maximal abelianness gives $y\in B$, proving
the claim. Differentiation at zero now gives $\delta (x)x^{\ast }\in B$. By
the $B$-bimodularity and invariance of $E$,

$$
\mathrm{ad}(b_n)(x)x^{\ast}=E\bigl(\mathrm{ad}(h_n)(x)x^{\ast}\bigr).
$$

Consequently, if $y_n:=\mathrm{ad}(b_n)(x)-\delta(x)$, then

$$
y_nx^{\ast}\longrightarrow0.
$$ (eq-nrl-normalizer-corner-convergence)

Choose continuous functions $r_j$ on $[0,\Vert x\Vert^2]$ such that

$$
q_j:=(x^{\ast}x)r_j(x^{\ast}x)\in B,\qquad0\leq q_j\leq1,\qquad \Vert
x(1-q_j)\Vert\longrightarrow0.
$$

For fixed $j$, {eq}`eq-nrl-normalizer-corner-convergence` gives

$$
y_nq_j=(y_nx^{\ast})xr_j(x^{\ast}x)\longrightarrow0.
$$

The derivations $\mathrm{ad}(b_n)-\delta$ vanish on $B$ and are uniformly
bounded. Hence, for a constant $C$ independent of $n$ and $j$,

$$
\Vert y_n(1-q_j)\Vert =\Vert(\mathrm{ad}(b_n)-\delta)(x(1-q_j))\Vert \leq
C\Vert x(1-q_j)\Vert.
$$

First let $n\rightarrow\infty$ and then $j\rightarrow\infty$. This proves
the desired convergence on $N(A|B)$, and regularity together with uniform
boundedness extends it to all of $A$.
:::

:::{prf:remark}
:label: rem-nrl-expected-derivation-literature

Together with {prf:ref}`lem-nrl-bounded-inner-derivation-approximation`, {prf:ref}`lem-nrl-expected-derivation-approximation` shows that every bounded $\ast $-derivation $\delta $ of $A$ that vanishes on a regular masa $B$ in the
range of a conditional expectation is the pointwise limit of a sequence of
inner derivations $\mathrm{ad}(b_{n})$ with $b_{n}\in iB_{\mathrm{sa}}$ and $\Vert b_{n}\Vert \leq \Vert \delta \Vert $. For Cartan pairs this conclusion
can be compared with Renault's scalar-cocycle construction. For a locally
compact groupoid $G$ with Haar system, a continuous real-valued cocycle $c:G\rightarrow\mathbb{R}$ gives on $C_{c}(G)$ the derivation

$$
\delta _{c}(f)(\gamma ):=ic(\gamma )f(\gamma );
$$

Renault shows that it is closable and recalls that it is bounded exactly
when $c$ is bounded (Introduction and Propositions 4.2–4.3 of {cite}`Renault2012Derivations`). If $q:\Sigma\rightarrow G$ is a twist, the same
formula, with $c$ replaced by $c\circ q$, applies to the equivariant
convolution algebra $C_{c}(G;\Sigma)$ and vanishes on $C_{c}(G^{(0)})$,
hence on the canonical diagonal $C_{0}(G^{(0)})$. If $G^{(0)}$ is compact
and $c=b\circ r-b\circ s$ for $b\in C(G^{(0)},\mathbb{R})$, put $k:=ib\in
iC(G^{(0)})_{\mathrm{sa}}$; then $\delta _{c}=\mathrm{ad}(k)$. For the étale groupoids considered here, if $G$ is minimal and $G^{(0)}$ is compact,
Renault's groupoid Gottschalk–Hedlund theorem implies that every bounded
continuous real-valued cocycle is a continuous coboundary (Theorem 1.2 of {cite}`Renault2012`); hence the corresponding derivation is inner. Thus
the preceding lemma supplies an approximate diagonal implementation without
the minimality assumption. A related averaging of a spatial implementer over
the diagonal unitary group occurs in Lorentz–Willett's proof for uniform
Roe algebras (Proof of Theorem 1.1 of {cite}`LorentzWillett2020`).
:::

The next lemma characterises the norm closure $\mathrm{Ph}^{1}\mathrm{aut}(A|B)$ of $\mathrm{inn}(A|B)$ by point-norm approximation with small
witnesses. It is the relative analogue of the approximation property (Lemma 6.2 of {cite}`LupiniDerivationLength2026v3`) that motivates the definition of $\mathrm{Ph}^{1}\mathrm{aut}(A)$ in Section 6 of {cite}`LupiniDerivationLength2026v3`; the
arguments below use only the norm closure itself. Here $q_N$ denotes the
quotient norm on $N:=\mathrm{inn}(A|B)$ induced by $iB_{\mathrm{sa}}/iZA_{\mathrm{sa}}$; since $\mathrm{ad}(ib)=\mathrm{ad}(i(b-c))$ for $c\in ZA_{\mathrm{sa}}$, one has $\Vert z\Vert \leq 2q_N(z)$ for every $z\in N$.

:::{prf:lemma}
:label: lem-nrl-relative-derivation-first-stage

Suppose that $B\subseteq A$ is a
regular masa that is the range of a conditional expectation, and let $x\in
\mathrm{aut}(A|B)$. The following assertions are equivalent:

1. $x\in \mathrm{Ph}^{1}\mathrm{aut}(A|B)$, that is, $x$ belongs to the
   norm closure of $\mathrm{inn}(A|B)$;
2. for every $r>0$ there are $z,z_{n}\in \mathrm{inn}(A|B)$ with

   $$
   q_N(z_n)\leq r,\qquad z_n\longrightarrow z+x \quad\hbox{pointwise on }A.
   $$
:::

:::{prf:proof}
(2)$\Rightarrow$(1). Fix $r>0$ and choose $z,z_{n}$ as in (2). Since $\Vert
z_n\Vert\leq2r$, pointwise lower semicontinuity of the operator norm gives $\Vert z+x\Vert\leq2r$. Hence $\mathrm{dist}(x,N)\leq 2r$ for every $r>0$,
and $x$ lies in the norm closure of $N$.

(1)$\Rightarrow$(2). Let $x\in\overline{N}^{\Vert\cdot\Vert}$ and fix $r>0$.
Choose $z\in N$ such that $\eta:=x+z$ satisfies $\Vert\eta\Vert<r$. {prf:ref}`lem-nrl-bounded-inner-derivation-approximation` supplies $h_n\in iA_{\mathrm{sa}}$ with

$$
\Vert h_n\Vert\leq\Vert\eta\Vert,\qquad \mathrm{ad}(h_n)\longrightarrow\eta
\quad\hbox{pointwise on }A.
$$

If $E:A\rightarrow B$ is the expectation, {prf:ref}`lem-nrl-expected-derivation-approximation` gives, for $b_n:=E(h_n)\in iB_{\mathrm{sa}}$,

$$
\mathrm{ad}(b_n)\longrightarrow\eta,\qquad q_N\bigl(\mathrm{ad}(b_n)\bigr)\leq\Vert b_n\Vert \leq\Vert h_n\Vert<r.
$$

Thus $z$ and $z_{n}:=\mathrm{ad}(b_n)$ are as required in (2).
:::

:::{prf:lemma}
:label: lem-nrl-phout

Assume that $A$ is a separable unital C*-algebra, and $B\subseteq A$ is a masa that satisfies metric normality. Then:

1. $\mathrm{aut}\left( A\Vert B\right) $ is norm closed in $\mathrm{aut}\left( A\right) $;
2. $\mathrm{inn}(A)+\overline{\mathrm{inn}(A|B)}^{\Vert\cdot\Vert} =\mathrm{Ph}^{1}\mathrm{aut}\left( A\Vert B\right) =\mathrm{Ph}^{1}\mathrm{aut}\left( A\right) $, where $\mathrm{Ph}^{1}\mathrm{aut}\left( A\Vert B\right)
   $ denotes the norm closure of $\mathrm{inn}\left( A\right) $ in $\mathrm{aut}\left( A\Vert B\right) $;
3. $\mathrm{inn}(A|B)=\mathrm{inn}(A)\cap \mathrm{aut}(A|B)$.
:::

:::{prf:proof}
Suppose that $B$ satisfies metric normality with constant $C$.

(1): This is {prf:ref}`thm-nrl-derivation-closed`. We shall use below the
notation and the two facts established in its proof: the bounded real-linear
maps

$$
S:iA_{\mathrm{sa}}\longrightarrow \mathcal{B}(B,A),\qquad S(h)=\mathrm{ad}\left( h\right) |_{B},\qquad \mathrm{ad}\left( h\right) =[h,\mathord\cdot ],
$$

$$
R:\mathrm{aut}(A)\longrightarrow \mathcal{B}(B,A),\qquad R(\delta )=\delta
|_{B},
$$

satisfy $\ker (S)=iB_{\mathrm{sa}}$, $\ker (R)=\mathrm{aut}(A|B)$, $R(\mathrm{inn}(A))=\mathrm{ran}(S)$, and

$$
\mathrm{aut}(A\Vert B)=\mathrm{inn}(A)+\mathrm{aut}(A|B)=R^{-1}(\mathrm{ran}(S)),
$$

while {prf:ref}`cor-nrl-metric-normality-skew` gives the closed-range
estimate {eq}`eq-nrl-metric-normality-skew-estimate`.

(2): Put $X:=\mathrm{aut}(A\Vert B)$. Since $\mathrm{inn}(A|B)\subseteq
\mathrm{inn}(A)$, the norm closure of $\mathrm{inn}(A)$ in $X$ contains both
$\mathrm{inn}(A)$ and $\overline{\mathrm{inn}(A|B)}^{\Vert\cdot\Vert}$. As
this closure is a real linear subspace, we have

$$
\mathrm{inn}(A)+\overline{\mathrm{inn}(A|B)}^{\Vert\cdot\Vert} \subseteq
\mathrm{Ph}^{1}\mathrm{aut}(A\Vert B).
$$

For the reverse inclusion, let $\delta \in \mathrm{Ph}^{1}\mathrm{aut}(A\Vert B)$. Choose $h_{n}\in iA_{\mathrm{sa}}$ such that $\mathrm{ad}(h_{n})\rightarrow \delta $ in norm. Since

$$
X=\mathrm{inn}(A)+\mathrm{aut}(A|B),
$$

we may write $\delta =\mathrm{ad}\left( h\right) +\eta $, where $h\in iA_{\mathrm{sa}}$ and $\eta \in \mathrm{aut}(A|B)$. In particular, $\eta |_{B}=0$. Set $k_{n}:=h_{n}-h$. Then

$$
\mathrm{ad}\left( k_{n}\right) \longrightarrow \eta \quad \text{and}\quad
\Vert \mathrm{ad}(k_{n})|_{B}\Vert \longrightarrow 0.
$$

{prf:ref}`cor-nrl-metric-normality-skew` gives

$$
\mathrm{dist}(k_{n},iB_{\mathrm{sa}})=\mathrm{dist}(k_{n},B)\leq C\Vert
\mathrm{ad}\left( k_{n}\right) |_{B}\Vert .
$$

Choose $b_{n}\in iB_{\mathrm{sa}}$ such that

$$
\Vert k_{n}-b_{n}\Vert \leq C\Vert \mathrm{ad}\left( k_{n}\right) |_{B}\Vert
+\frac{1}{n}.
$$

Since $B$ is abelian, $\mathrm{ad}\left( b_{n}\right) $ vanishes on $B$, and
hence $\mathrm{ad}\left( b_{n}\right) \in \mathrm{inn}(A|B)$. Moreover,

$$
\Vert \mathrm{ad}(k_{n})-\mathrm{ad}(b_{n})\Vert \leq 2\Vert
k_{n}-b_{n}\Vert \longrightarrow 0.
$$

It follows that $\mathrm{ad}\left( b_{n}\right) \rightarrow \eta $, so $\eta\in\overline{\mathrm{inn}(A|B)}^{\Vert\cdot\Vert}$. Therefore

$$
\delta =\mathrm{ad}\left( h\right) +\eta \in \mathrm{inn}(A)+\overline{\mathrm{inn}(A|B)}^{\Vert\cdot\Vert},
$$

which proves the reverse inclusion and hence the first equality in (2).

For the second equality, part (1) shows that $X=\mathrm{aut}(A\Vert B)$ is
norm closed in $\mathrm{aut}(A)$, and clearly $\mathrm{inn}(A)\subseteq X$.
Therefore the norm closure of $\mathrm{inn}(A)$ in $\mathrm{aut}(A)$ is
contained in $X$, and closure in the ambient space agrees with closure in
the closed subspace $X$. Thus

$$
\mathrm{Ph}^{1}\mathrm{aut}(A)=\overline{\mathrm{inn}(A)}^{\,\mathrm{aut}(A)}=\overline{\mathrm{inn}(A)}^{\,X}=\mathrm{Ph}^{1}\mathrm{aut}(A\Vert B),
$$

as required.

(3) Let $h\in iA_{\mathrm{sa}}$. The inner derivation $\mathrm{ad}\left(
h\right) $ belongs to $\mathrm{aut}(A|B)$ if and only if it vanishes on $B$,
equivalently $h\in B^{\prime }\cap A$. Since $B$ is a masa, $B^{\prime }\cap
A=B$, and hence $\mathrm{ad}\left( h\right) \in \mathrm{inn}(A|B)$. The
reverse inclusion is immediate.
:::

:::{prf:lemma}
:label: lem-nrl-phout-complemented

Assume that $A$ is a separable unital
C*-algebra and that $B\subseteq A$ is a regular masa that satisfies metric
normality with constant $C>0$ and that there is a conditional expectation $E:A\rightarrow B$. Then $\mathrm{Ph}^{1}\mathrm{aut}(A|B)$ is a complemented
real Banach subspace of $\mathrm{Ph}^{1}\mathrm{aut}(A)$. More precisely,
there is a bounded real-linear projection

$$
P_{E}:\mathrm{Ph}^{1}\mathrm{aut}(A)\longrightarrow \mathrm{Ph}^{1}\mathrm{aut}(A|B)
$$

satisfying

$$
P_{E}(\mathrm{ad}(h)+\eta )=\mathrm{ad}(E(h))+\eta \qquad (h\in iA_{\mathrm{sa}},\ \eta \in\mathrm{Ph}^{1}\mathrm{aut}(A|B)),
$$ (eq-nrl-phout-complemented-projection)

and $\Vert P_{E}\Vert \leq 1+4C$. Moreover,

$$
P_{E}(\mathrm{inn}(A))=\mathrm{inn}(A|B),
$$

and $P_{E}$ restricts to the identity on $\mathrm{inn}(A|B)$. Equivalently,

$$
\mathrm{inn}(A)=\mathrm{inn}(A|B)\oplus \{\mathrm{ad}(h-E(h)):h\in iA_{\mathrm{sa}}\}.
$$
:::

:::{prf:proof}
Put

$$
V:=\mathrm{Ph}^{1}\mathrm{aut}(A|B),\qquad W:=\mathrm{Ph}^{1}\mathrm{aut}(A),
$$

and consider the restriction map

$$
R:W\longrightarrow \mathcal{B}(B,A),\qquad R(\delta )=\delta |_{B}.
$$

Since $V$ is the norm closure of $\mathrm{inn}(A|B)$, {prf:ref}`lem-nrl-phout`(2) gives $W=\mathrm{inn}(A)+V$. We claim that

$$
\ker (R)=V,\qquad R(W)=R(\mathrm{inn}(A)).
$$ (eq-nrl-phout-restriction-sequence)

The inclusion $V\subseteq \ker \left( R\right) $ holds because $V\subseteq
\mathrm{aut}(A|B)$. Conversely, let $\delta \in W$ satisfy $R\left( \delta
\right) =0$, and write $\delta =\mathrm{ad}\left( h\right) +\eta $ with $h\in iA_{\mathrm{sa}}$ and $\eta \in V$. Since $\eta $ vanishes on $B$, so
does $\mathrm{ad}\left( h\right) $; hence $h\in B^{\prime }\cap A=B$, so
that

$$
\mathrm{ad}\left( h\right) \in \mathrm{inn}(A)\cap \mathrm{aut}(A|B)=\mathrm{inn}(A|B)\subseteq V
$$

and $\delta \in V$. The second identity in {eq}`eq-nrl-phout-restriction-sequence` follows from $W=\mathrm{inn}(A)+V$ and
$R\left( V\right) =0$.

For $h\in iA_{\mathrm{sa}}$, write

$$
S(h):=\mathrm{ad}(h)|_{B}.
$$

Define a map on $\mathrm{ran}(S)$ by

$$
J(S(h)):=\mathrm{ad}(h-E(h)).
$$

This is well defined. Indeed, if $S(h-k)=0$, then $h-k$ commutes with $B$,
so maximal abelianness gives $h-k\in iB_{\mathrm{sa}}$ (this is the identity
$\ker \left( S\right) =iB_{\mathrm{sa}}$ of {prf:ref}`cor-nrl-metric-normality-skew`), and hence

$$
(h-k)-E(h-k)=0.
$$

For $b\in iB_{\mathrm{sa}}$, using $E(b)=b$ and $\Vert E\Vert =1$, we obtain

$$
\Vert h-E(h)\Vert =\Vert (h-b)-E(h-b)\Vert \leq 2\Vert h-b\Vert .
$$

Taking the infimum over $b\in iB_{\mathrm{sa}}$ and applying metric
normality therefore gives

$$
\Vert J(S(h))\Vert \leq 2\Vert h-E(h)\Vert \leq 4\,\mathrm{dist}(h,iB_{\mathrm{sa}})\leq 4C\Vert S(h)\Vert .
$$

Thus $J:\mathrm{ran}(S)\rightarrow W$ is bounded. Since $E(h)\in B$ and $B$
is abelian,

$$
R(J(S(h)))=S(h-E(h))=S(h),
$$

so $RJ$ is the identity on $\mathrm{ran}(S)=R(W)$.

We may consequently define

$$
P_{E}:=\mathrm{id}_{W}-JR.
$$

Equation {eq}`eq-nrl-phout-restriction-sequence` shows that $P_{E}$ has range $V$ and restricts to the identity on $V$. Hence it is a bounded projection
onto $V$, and

$$
\Vert P_{E}\Vert \leq 1+\Vert J\Vert \Vert R\Vert \leq 1+4C.
$$

The definition of $J$ gives {eq}`eq-nrl-phout-complemented-projection`. Taking
$\eta =0$ there shows that

$$
P_{E}(\mathrm{ad}(h))=\mathrm{ad}(E(h))\in \mathrm{inn}(A|B)\qquad (h\in iA_{\mathrm{sa}}).
$$

Conversely, if $b\in iB_{\mathrm{sa}}$, then $E(b)=b$ and hence $P_{E}(\mathrm{ad}(b))=\mathrm{ad}(b)$. It follows that

$$
P_{E}(\mathrm{inn}(A))=\mathrm{inn}(A|B)
$$

and that the restriction of $P_{E}$ to $\mathrm{inn}(A|B)$ is the identity.
Finally,

$$
\mathrm{ad}(h)=\mathrm{ad}(E(h))+\mathrm{ad}(h-E(h)),
$$

while $P_{E}(\mathrm{ad}(h-E(h)))=0$. This proves the asserted direct-sum
decomposition of $\mathrm{inn}(A)$.
:::

Recall the definitions of airomorphism and iso-airomorphism from {prf:ref}`def-nrl-airomorphism`.

:::{prf:corollary}
:label: cor-nrl-Cartan-relative-length

Assume that $A$ is a separable
unital C*-algebra and that $B\subseteq A$ is a regular masa that satisfies
metric normality and is the range of a conditional expectation $E:A\rightarrow B$. Then the inclusion $\mathrm{Ph}^{1}\mathrm{aut}(A|B)\rightarrow \mathrm{Ph}^{1}\mathrm{aut}(A\Vert B)$ induces an
iso-airomorphism of phantom Banach spaces with a Polish cover

$$
\mathrm{Ph}^{1}\mathrm{out}(A|B)\cong \mathrm{Ph}^{1}\mathrm{out}(A).
$$

For every countable $\beta$, it restricts to an iso-airomorphism between
the $\beta$th canonical phantom stages of these two quotients. The
denominators in the corresponding canonical numerators belong to exactly
the same additive, multiplicative, and difference Borel classes.
:::

:::{prf:proof}
The hypotheses of {prf:ref}`lem-nrl-phout` and {prf:ref}`lem-nrl-phout-complemented` hold. The inclusion induces a bijection because $\mathrm{Ph}^{1}\mathrm{aut}(A\Vert B)=\mathrm{inn}(A)+\mathrm{Ph}^{1}\mathrm{aut}(A|B)=\mathrm{Ph}^{1}\mathrm{aut}(A)$ and $\mathrm{inn}(A)\cap \mathrm{aut}(A|B)=\mathrm{inn}(A|B)$, by {prf:ref}`lem-nrl-phout`. The projection $P_{E}$ of {prf:ref}`lem-nrl-phout-complemented` maps $\mathrm{inn}(A)$ onto $\mathrm{inn}(A|B)$ and therefore supplies a continuous linear lift of the
inverse.
Functoriality of the canonical stages applies to both the inclusion and
$P_E$. Their composites induce the identity on the quotient, so the
restrictions still give inverse airomorphisms at every stage. The preimage
of either denominator under the corresponding lift is the other
denominator. Taking continuous preimages in both directions proves the
pointclass assertion.
:::

As a consequence of the above results, we can obtain the following estimates:

:::{prf:proof}

*Proof of {prf:ref}`thm-nrl-main-derivation`.* By {prf:ref}`cor-nrl-Cartan-relative-length` and {prf:ref}`lem-nrl-airo2`, which applies to Banach spaces with a Polish cover by the
observation in [](#sec-nrl-polish-cover),

$$
\ell _{\mathrm{Ph}}\bigl(\mathrm{Ph}^{1}\mathrm{out}(A|B)\bigr)=\ell _{\mathrm{Ph}}\bigl(\mathrm{Ph}^{1}\mathrm{out}(A)\bigr).
$$ (eq-nrl-main-derivation-equal-phantom)

Suppose first that $\mathrm{out}(A)=0$. By {prf:ref}`lem-nrl-inner-implies-relative-vanishing`, $\mathrm{out}(A|B)=0$ as well, so
both lengths vanish and (1) holds.

Suppose next that $\mathrm{out}(A)\neq 0$ and $\mathrm{out}(A|B)\neq 0$.
Then, by definition and {eq}`eq-nrl-main-derivation-equal-phantom`,

$$
\ell _{\mathrm{aut}}(A)=1+\ell _{\mathrm{Ph}}\bigl(\mathrm{Ph}^{1}\mathrm{out}(A)\bigr)=1+\ell _{\mathrm{Ph}}\bigl(\mathrm{Ph}^{1}\mathrm{out}(A|B)\bigr)=\ell _{\mathrm{aut}}(A|B),
$$

giving (1) again.

Suppose finally that $\mathrm{out}(A)\neq 0$ and $\mathrm{out}(A|B)=0$. Then
$\ell _{\mathrm{aut}}(A|B)=0$, while $\mathrm{Ph}^{1}\mathrm{out}(A|B)=0 $
and the isomorphism of {prf:ref}`cor-nrl-Cartan-relative-length` give
$\mathrm{Ph}^{1}\mathrm{out}(A)=0$, whence $\ell _{\mathrm{aut}}(A)=1+0=1$.
This is (2), and the description of when it occurs is immediate from the
definitions.
:::

:::{prf:remark}
:label: rem-nrl-main-derivation

The projection $P_E$ gives continuous
linear lifts in both directions at every canonical stage. A bijective
Borel-definable group homomorphism already suffices for equality of
phantom lengths, by {prf:ref}`lem-nrl-airo2`; the projection provides the
stronger conclusion about the lifts and the denominator pointclasses.
By {prf:ref}`thm-nrl-main-derivation` and
Theorem 9.29 of {cite}`LupiniDerivationLength2026v3`, the relative derivation length
under these hypotheses is never a nonzero limit ordinal.
:::

(sec-nrl-history-derivations)=
### Some historical antecedents for derivations

The spaces $\mathrm{aut}(A|B)$, $\mathrm{inn}(A|B)$, and $\mathrm{out}(A|B)$
considered above have a number of antecedents in the literature, which we
briefly recall. Throughout this subsection, $A$ is a separable unital
C*-algebra, $B\subseteq A$ is a masa, and a *derivation* is an
everywhere-defined derivation of $A$. The elements of $\mathrm{aut}\left(
A|B\right) $ are precisely the elements of $\mathrm{aut}\left( A\right) $
that are also $B$-module maps, i.e., satisfy $\delta (bx)=b\delta (x)$ and $\delta (xb)=\delta (x)b$ for $b\in B$ and $x\in A$.

Kadison proved that a derivation of a C*-algebra $A\subseteq B(H)$ is
spatial, $\delta =\mathrm{ad}(T)|_{A}$ for some $T\in B(H)$, and that $T$
can be chosen to commute with any prescribed masa of the commutant $A^{\prime }$ (Theorem 4 of {cite}`Kadison1966`). Kadison's argument
gives an ultraweakly continuous extension of $\delta $ to the weak closure $M$ in any faithful representation, and Sakai then showed
that every derivation of a von Neumann algebra is inner, so that this
extension is $\mathrm{ad}(T)$ for some $T\in M$ {cite}`Sakai1966`; see also {cite}`KadisonRingrose1967,KadisonLanceRingrose1967`. If $\delta $
vanishes on $B$, then $T$ can be
taken in $B^{\prime }\cap M$. Since $B$ is in general not maximal abelian in
$M$, this does not force $T$ to lie in $B^{\prime \prime }$, let alone in $B$. The relative derivation length $\ell _{\mathrm{aut}}(A|B)$ quantifies the
failure of such an implementing element to be found in $B$ itself. The same
argument as in the von Neumann case shows that $\mathrm{out}(A|B)=0$ for
every masa $B$ whenever every derivation of $A$ is inner; see {prf:ref}`lem-nrl-inner-implies-relative-vanishing`.

By a theorem of Johnson, every bounded derivation from an abelian C*-algebra
into a dual Banach bimodule is inner (Section 8, p. 85 of {cite}`Johnson1972`). Applied
to $B\subseteq A\subseteq A^{\ast\ast}$, this shows that, for every
derivation $\delta$ of $A$, there is $k\in A^{\ast\ast}$ such that $\delta|_B=\mathrm{ad}(k)|_B$. Thus $\delta-\mathrm{ad}(k)$ vanishes on $B$
as an $A^{\ast\ast}$-valued derivation. In general, $\mathrm{ad}(k)$ need
not map $A$ into $A$.

Derivations vanishing on a masa have also been studied for non-selfadjoint
operator algebras. For certain algebras generated by a masa together with a
semigroup of unitaries normalising it, related to the triangular algebras of
Kadison and Singer (Definition 2.1.1 of {cite}`KadisonSinger1960`), Solel showed that a
skew-adjoint derivation vanishing on the masa is implemented by a
self-adjoint operator affiliated with the masa if and only if it satisfies
his local uniform-boundedness condition; under the standing amenability
hypothesis, bounded such derivations are inner (Theorem 2.2,
pp. 265–266, and Theorem 4.7, p. 272 of {cite}`Solel1983`). Example 4.9
shows that the affiliated implementer need not exist without that condition
(pp. 272–273 of {cite}`Solel1983`). Every derivation of a nest
algebra into itself is inner (Corollary 3.11, p. 161 of {cite}`Christensen1977Nest`), and such derivations are automatically
continuous (Corollary 2.3, p. 157 of {cite}`Christensen1977Nest`), while Gilfeather and Smith showed that every
bounded derivation of the joins of CSL algebras they study may, after
subtracting an inner derivation, be chosen to vanish on the distinguished
masa, and is then a bimodule map over it (pp. 441–442; see also
pp. 449–451 of {cite}`GilfeatherSmith1999`). Finally, a purely algebraic
counterpart of the space $\mathrm{aut}(A\Vert B)=\mathrm{inn}(A)+\mathrm{aut}(A|B)$ appears in Baclawski's theorem that every derivation of an incidence
algebra is the sum of an inner derivation and of an \textquotedblleft
additive\textquotedblright derivation, namely one that vanishes on the
diagonal idempotents and acts on the matrix units by multiplication by a $1$-cocycle {cite}`Baclawski1972`.

(sec-nrl-fixed-and-invariant-automorphism-lengths)=
### $B$-fixed and $B$-invariant automorphism lengths

Let $A$ be a separable unital C*-algebra, and let $B\subseteq A$ be a unital
abelian C*-subalgebra. With the pointwise and setwise stabilisers and their
inner subgroups as fixed in [](#sec-nrl-notation), define

$$
\mathrm{Out}^{B}\left( A\right) :=\frac{\mathrm{Aut}^{B}\left( A\right) }{\mathrm{Inn}^{B}\left( A\right) }
$$

and

$$
\mathrm{Out}\left( A\ddagger B\right) :=\frac{\mathrm{Aut}\left( A|B\right)
}{\mathrm{Inn}^{B}\left( A\right) }\text{.}
$$

:::{prf:corollary} Equivalent presentations of the $B$-fixed length
:label: cor-nrl-fixed-quotient-presentations

Let $A$ be a separable unital
C*-algebra and let $B\subseteq A$ be a unital abelian C*-subalgebra. For
every countable ordinal $\alpha$, inclusion identifies the relative Solecki
stages

$$
s_{\alpha}^{\mathrm{Inn}^{B}(A)}\bigl(\mathrm{Aut}^{B}(A)\bigr) =s_{\alpha}^{\mathrm{Inn}^{B}(A)}\bigl(\mathrm{Aut}(A|B)\bigr)
$$

with their canonical Polish topologies. Consequently

$$
\ell_{\mathrm{Ph}}\bigl(\mathrm{Out}^{B}(A)\bigr) =\ell_{\mathrm{Ph}}\bigl(\mathrm{Out}(A\ddagger B)\bigr),
$$

and

$$
\ell_{\boldsymbol{\Delta}}\bigl(\mathrm{Out}^{B}(A)\bigr) =\ell_{\boldsymbol{\Delta}}\bigl(\mathrm{Out}(A\ddagger B)\bigr).
$$ (eq-nrl-fixed-quotient-borel-length)

These identities require neither regularity nor a conditional expectation.
:::

:::{prf:proof}
The pointwise stabiliser $\mathrm{Aut}^{B}(A)$ is a closed subgroup of the
setwise stabiliser $\mathrm{Aut}(A|B)$. Since $B$ is abelian, $\mathrm{Inn}^{B}(A)$ is contained in $\mathrm{Aut}^{B}(A)$; it is a Polish group with
the quotient topology induced by $U(B)/U(B\cap ZA)$, and it is normal in $\mathrm{Aut}(A|B)$. Apply {prf:ref}`lem-nrl-closed-ambient-solecki-invariance`
with

$$
G=\mathrm{Aut}(A|B),\qquad H=\mathrm{Aut}^{B}(A),\qquad N=\mathrm{Inn}^{B}(A).
$$
:::

:::{prf:definition}
:label: def-nrl-relative

Let $A$ be a separable unital C*-algebra, and
let $B\subseteq A$ be a unital abelian C*-subalgebra. Define:

1. the $B$-*fixed* automorphism length $\ell _{\mathrm{Aut}}^{B}(A)$
   to be the phantom length of $\mathrm{Out}^{B}(A)$;
2. the $B$-*invariant* automorphism length $\ell _{\mathrm{Aut}}\left( A|B\right) $ to be the phantom length of $\mathrm{Out}\left(
   A|B\right) $.
:::

The definition in item (2) applies verbatim to an arbitrary unital
C*-subalgebra $B\subseteq A$; we use $\ell_{\mathrm{Aut}}(A|B)$ in this
generality below. The abelian hypothesis is needed only for item (1), so
that $\mathrm{Inn}^{B}(A)\subseteq\mathrm{Aut}^{B}(A)$.

By {prf:ref}`cor-nrl-fixed-quotient-presentations`, the $B$-fixed length
can equivalently be computed using the setwise stabiliser modulo the
pointwise inner subgroup:

$$
\ell_{\mathrm{Aut}}^{B}(A) =\ell_{\mathrm{Ph}}\bigl(\mathrm{Out}(A\ddagger B)\bigr).
$$ (eq-nrl-fixed-length-ddagger-formula)

:::{prf:lemma}
:label: lem-nrl-relative-kernels

Suppose that $A$ is a separable unital
C*-algebra and that $B\subseteq A$ is a masa. The following assertions hold.

1. $\mathrm{Aut}^{B}(A)\cap \mathrm{Inn}(A)=\mathrm{Inn}^{B}(A)$;
2. $\mathrm{Inn}^{B}(A)$ is an open normal subgroup of $\mathrm{Inn}\left( A|B\right) $, such that

   $$
   \mathrm{Inn}(A|B)/\mathrm{Inn}^{B}(A)
   $$

   is canonically isomorphic to the Weyl group $\mathcal{W}(A|B)=U(A|B)/U(B)$.
:::

:::{prf:proof}
(1) If $\mathrm{Ad}(u)$ fixes $B$ pointwise, then $u$ commutes with $B$ and
maximal abelianness gives $u\in U(B)$. For (2), the kernel of the action of $U(A|B)$ on $B$ is $U(B)$, while the kernel of $\mathrm{Ad}$ is $U(ZA)\subseteq U(B)$. The assertion now follows from {prf:ref}`cor-nrl-normalizer-sheets`.
:::

:::{prf:lemma}
:label: lem-nrl-pointwise-setwise-first-sheet

Let $G$ be a Polish group, let $Z$
be a closed normal subgroup of $G$, and let $P$ be a normal Polish subgroup
of $G$. Suppose that $M:=P\cap Z$ is open in $P$, with its inherited Polish
group topology. Then

$$
s_{1}^{P}(G)\cap Z=s_{1}^{M}(Z),\qquad s_{1}^{P}(G)=P s_{1}^{M}(Z).
$$ (eq-nrl-pointwise-setwise-first-sheet)

In particular, inclusion induces a bijective airomorphism

$$
\frac{s_{1}^{M}(Z)}{M}\longrightarrow\frac{s_{1}^{P}(G)}{P}.
$$ (eq-nrl-pointwise-setwise-first-sheet-airo)
:::

:::{prf:proof}
Let $\pi:G\rightarrow G/Z$ be the quotient homomorphism. The group $\pi(P)=P/M$ is discrete in its intrinsic quotient topology because $M$ is
open in $P$. Taking the singleton identity neighbourhood in the explicit
first-Solecki formula {eq}`eq-nrl-first-solecki-description` gives

$$
s_{1}^{P/M}(G/Z)=P/M.
$$

Functoriality of the Solecki subgroups under $\pi$ therefore gives $s_{1}^{P}(G)\subseteq PZ$.

The inclusion $Z\rightarrow G$ maps $M$ into $P$, and functoriality gives $s_{1}^{M}(Z)\subseteq s_{1}^{P}(G)\cap Z$. Conversely, fix $x\in
s_{1}^{P}(G)\cap Z$ and an identity neighbourhood $V$ in $M$. Since $M$ is
open in $P$, the set $V$ is also an identity neighbourhood in $P$. Formula {eq}`eq-nrl-first-solecki-description` provides $p_{0},p_{1}\in P$ such that

$$
x\in p_{0}\overline{V}^{G}\cap\overline{V}^{G}p_{1}.
$$

The subgroup $Z$ is closed and $V\subseteq Z$, so $\overline{V}^{G}\subseteq
Z$. Since $x\in Z$, the displayed inclusions force $p_{0},p_{1}\in P\cap Z=M$. They are therefore first-Solecki witnesses inside $Z$, and $x\in
s_{1}^{M}(Z)$. This proves the first identity in {eq}`eq-nrl-pointwise-setwise-first-sheet`. Finally, $P\subseteq s_{1}^{P}(G)$
and $s_{1}^{P}(G)\subseteq PZ$ imply

$$
s_{1}^{P}(G)=P\bigl(s_{1}^{P}(G)\cap Z\bigr)=P s_{1}^{M}(Z).
$$

The induced map in {eq}`eq-nrl-pointwise-setwise-first-sheet-airo` is
injective because $s_{1}^{M}(Z)\cap P=M$, surjective by the second identity
in {eq}`eq-nrl-pointwise-setwise-first-sheet`, and an airomorphism because its
lift is the continuous inclusion between the canonical first-stage Polish
groups.
:::

:::{prf:corollary}
:label: cor-nrl-pointwise-setwise-first-sheet

Suppose that $A$ is a separable
unital C*-algebra and that $B\subseteq A$ is a masa. Inclusion induces
a bijective airomorphism

$$
\mathrm{Ph}^{1}\mathrm{Out}^{B}(A)\longrightarrow
\mathrm{Ph}^{1}\mathrm{Out}(A|B).
$$ (eq-nrl-relative-first-sheet-airo)

The two groups with a Polish cover have equal phantom lengths and equal
Borel lengths, as do their corresponding canonical phantom stages.
Moreover,

$$
\ell_{\mathrm{Aut}}^{B}(A)\leq1
\quad\Longleftrightarrow\quad
\ell_{\mathrm{Aut}}(A|B)\leq1.
$$ (eq-nrl-pointwise-setwise-low-bound)
:::

:::{prf:proof}
Apply {prf:ref}`lem-nrl-pointwise-setwise-first-sheet` with

$$
G=\mathrm{Aut}(A|B),\quad Z=\mathrm{Aut}^{B}(A),\quad
P=\mathrm{Inn}(A|B),\quad M=\mathrm{Inn}^{B}(A).
$$

Here $Z$ is closed and normal in $G$, while $M=P\cap Z$ is open in
$P$ by {prf:ref}`lem-nrl-relative-kernels`. This proves the displayed
airomorphism. It is a Borel-definable group isomorphism, whose inverse
is Borel-definable; {prf:ref}`lem-nrl-airo2`, applied in both directions
and at every canonical stage, gives the length equalities.
Finally, a homogeneous space has phantom length at most $1$ exactly
when its first phantom space is trivial. This gives
{eq}`eq-nrl-pointwise-setwise-low-bound`.
:::

:::{prf:lemma}
:label: lem-nrl-phantom-restricted

Let $A$ be a separable unital C*-algebra
and let $B\subseteq A$ be a regular masa that is the range of a conditional
expectation $E:A\rightarrow B$. The following assertions hold.

1. The group $\mathrm{Ph}^{1}\mathrm{Aut}(A|B)$ is the uniform closure of
   $\mathrm{Inn}(A|B)$ in $\mathrm{Aut}(A|B)$, and its intrinsic Polish
   topology is the uniform topology. If, in addition, $B$ satisfies the
   normaliser-correction property, then

   $$
   \mathrm{Ph}^{1}\mathrm{Aut}(A|B)=\mathrm{Ph}^{1}\mathrm{Aut}(A)\cap \mathrm{Aut}(A|B).
   $$ (eq-nrl-relative-uniform-first-stage)

   In that case inclusion induces a bijective airomorphism

   $$
   \mathrm{Ph}^{1}\mathrm{Out}(A|B)\longrightarrow \mathrm{Ph}^{1}\mathrm{Out}(A).
   $$ (eq-nrl-relative-first-stage-bijection)
2. The group $\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A)$ is the uniform closure
   of $\mathrm{Inn}^{B}(A)$ in $\mathrm{Aut}^{B}(A)$, and its intrinsic Polish
   topology is the uniform topology. If, in addition, $B$ satisfies the
   normaliser-correction property, then

   $$
   \mathrm{Ph}^{1}\mathrm{Aut}^{B}(A)=\mathrm{Ph}^{1}\mathrm{Aut}(A)\cap
   \mathrm{Aut}^{B}(A).
   $$ (eq-nrl-fixed-uniform-first-stage)

   In that case inclusion induces a bijective airomorphism

   $$
   \mathrm{Ph}^{1}\mathrm{Out}^{B}(A)\longrightarrow \mathrm{Ph}^{1}\mathrm{Out}(A).
   $$ (eq-nrl-fixed-first-stage-bijection)
:::

:::{prf:proof}
(1) We adapt the neighbourhood proof of Lemma 7.2 of {cite}`LupiniDerivationLength2026v3`. For $k\geq1$, let $V_k$ consist of the
automorphisms $\mathrm{Ad}(u)$ with $u\in U(A|B)$ and $\Vert
u-1\Vert\leq2^{-k}$. These sets form an identity-neighbourhood basis for the
quotient Polish topology of $\mathrm{Inn}(A|B)$. A countable dense subset of
$\mathrm{Inn}(A|B)$ shows that its uniform closure is $\boldsymbol{\Pi}_3^0$
in $\mathrm{Aut}(A|B)$; hence the minimality of the first Solecki numerator
gives

$$
\mathrm{Ph}^{1}\mathrm{Aut}(A|B) \subseteq\overline{\mathrm{Inn}(A|B)}^{\Vert\cdot\Vert}.
$$

For the reverse inclusion, fix $\alpha\in\overline{\mathrm{Inn}(A|B)}^{\Vert\cdot\Vert}$ and $\varepsilon>0$. Choose $\xi>0$ such that $|\mathrm{exp}(i\lambda)-1|<\varepsilon $ whenever $\lambda\in\mathbb{R}$ and $|\lambda|\leq\xi$, and choose $0<\eta<1$ such that $-\log(1-\eta)<\xi$.
Choose $u\in U(A|B)$ so that

$$
\gamma:=\mathrm{Ad}(u)\circ\alpha, \qquad \Vert\gamma-\mathrm{id}_A\Vert<\eta.
$$

Since $\gamma$ preserves $B$ and its restriction to $B$ is at distance less
than $2$ from the identity, {prf:ref}`lem-nrl-normalizer-zero-two` gives

$$
\gamma|_{B}=\mathrm{id}_{B}.
$$

The logarithm

$$
\delta:=\mathrm{Log}(\gamma)
$$

is therefore a bounded $\ast$-derivation which vanishes on $B$ (Theorem 8.7.7 of {cite}`Pedersen1979`), and

$$
\gamma=\mathrm{exp}(\delta),\qquad \Vert\delta\Vert\leq-\log(1-\Vert\gamma-\mathrm{id}_{A}\Vert)<\xi.
$$

By {prf:ref}`lem-nrl-bounded-inner-derivation-approximation`, there are $h_n\in
iA_{\mathrm{sa}}$ such that

$$
\Vert h_n\Vert\leq\Vert\delta\Vert \quad\text{and}\quad \mathrm{ad}(h_n)\longrightarrow\delta \quad\text{pointwise on }A.
$$

Set $b_n:=E(h_n)\in iB_{\mathrm{sa}}$. {prf:ref}`lem-nrl-expected-derivation-approximation` gives

$$
\mathrm{ad}(b_n)\longrightarrow\delta \quad\text{pointwise on }A.
$$

By the exponential series and the uniform bound $\sup_n\Vert\mathrm{ad}(b_n)\Vert\leq2\Vert\delta\Vert$, it follows that

$$
\mathrm{Ad}(\mathrm{exp}(b_n))=\mathrm{exp}(\mathrm{ad}(b_n))\longrightarrow
\mathrm{exp}(\delta)=\gamma
$$

pointwise on $A$. Moreover, $\mathrm{exp}(b_{n})\in U(B)\subseteq U(A|B)$
and

$$
\Vert b_n\Vert\leq\Vert h_n\Vert<\xi, \qquad\Vert \mathrm{exp}(b_n)-1\Vert<\varepsilon,
$$

so that each $\mathrm{Ad}(\mathrm{exp}(b_{n}))$ lies in the intrinsic
identity neighbourhood

$$
V_{\varepsilon }:=\left\{ \mathrm{Ad}(w):w\in U(A|B),\ \Vert w-1\Vert
<\varepsilon \right\}
$$

of $\mathrm{Inn}(A|B)$.

We now verify the hypothesis of {prf:ref}`lem-nrl-neighborhood-criterion` for $\alpha $, with $z:=\mathrm{Ad}(u)\in \mathrm{Inn}(A|B)$. On the one hand,

$$
z\alpha =\gamma =\lim_{n}\mathrm{Ad}(\mathrm{exp}(b_{n}))\in \overline{V_{\varepsilon }}^{\,\mathrm{Aut}(A|B)}\text{.}
$$

On the other hand, $u^{\ast }\mathrm{exp}(b_{n})u\in U(A|B)$ and $\Vert
u^{\ast }\mathrm{exp}(b_{n})u-1\Vert =\Vert \mathrm{exp}(b_{n})-1\Vert
<\varepsilon $, so $\mathrm{Ad}(u^{\ast }\mathrm{exp}(b_{n})u)\in
V_{\varepsilon }$ as well, while

$$
\mathrm{Ad}(u^{\ast }\mathrm{exp}(b_{n})u)=\mathrm{Ad}(u^{\ast })\circ
\mathrm{Ad}(\mathrm{exp}(b_{n}))\circ \mathrm{Ad}(u)\longrightarrow \mathrm{Ad}(u^{\ast })\circ \gamma \circ \mathrm{Ad}(u)=\alpha z
$$

pointwise on $A$, because composition on either side with a fixed
automorphism is continuous for the point-norm topology. Hence $\alpha z\in
\overline{V_{\varepsilon }}^{\,\mathrm{Aut}(A|B)}$ as well. Since $\varepsilon >0$ was arbitrary and the sets $V_{\varepsilon }$ form an
identity-neighbourhood basis for the quotient Polish topology of $\mathrm{Inn}(A|B)$, {prf:ref}`lem-nrl-neighborhood-criterion` gives

$$
\alpha \in \mathrm{Ph}^{1}\mathrm{Aut}(A|B)\text{.}
$$

The uniform topology on $\mathrm{Ph}^{1}\mathrm{Aut}(A|B)$ is complete
because this group is uniformly closed, and it is separable because $\mathrm{Inn}(A|B)$ is separable and uniformly dense in it. It is therefore Polish
and makes the inclusion continuous, so the uniqueness of the Polish topology
making the inclusion continuous gives the topology assertion.

Assume now that $B$ satisfies the normaliser-correction property. The
inclusion

$$
\mathrm{Ph}^{1}\mathrm{Aut}(A|B)\subseteq \mathrm{Ph}^{1}\mathrm{Aut}(A)\cap\mathrm{Aut}(A|B)
$$

is immediate. Conversely, fix $\alpha\in\mathrm{Ph}^{1}\mathrm{Aut}(A)\cap\mathrm{Aut}(A|B)$. For each $m\geq1$, apply (NC) with tolerance $2^{-m}$ and choose the corresponding $\delta_m\leq2^{-m}$. Choose $u_m\in
U(A)$ with

$$
\Vert\mathrm{Ad}(u_m)-\alpha\Vert<\delta_m.
$$

Bi-invariance gives

$$
\Vert\mathrm{Ad}(u_m)\circ\alpha^{-1}-\mathrm{id}_{A}\Vert<\delta_m.
$$

Normaliser correction gives $w_m\in U(A|B)$ with $\Vert u_m-w_m\Vert<2^{-m}$. Consequently,

$$
\Vert\mathrm{Ad}(w_m)-\alpha\Vert<2^{1-m}+\delta_m,
$$

so $\alpha\in\mathrm{Ph}^{1}\mathrm{Aut}(A|B)$. This proves {eq}`eq-nrl-relative-uniform-first-stage`.

The induced map in {eq}`eq-nrl-relative-first-stage-bijection` is injective
because $\mathrm{Inn}(A)\cap \mathrm{Aut}(A|B)=\mathrm{Inn}(A|B)$. It is
surjective as well. {prf:ref}`thm-nrl-nc-characterization` shows that $\mathrm{Aut}(A\Vert B)$ is uniformly closed and contains $\mathrm{Inn}(A)$,
hence it contains $\mathrm{Ph}^{1}\mathrm{Aut}(A)$. If $\alpha \in \mathrm{Ph}^{1}\mathrm{Aut}(A)$, write $\alpha =\theta \beta $ with $\theta \in
\mathrm{Inn}(A)$ and $\beta \in \mathrm{Aut}(A|B)$. Then $\beta =\theta
^{-1}\alpha \in \mathrm{Ph}^{1}\mathrm{Aut}(A)$, so {eq}`eq-nrl-relative-uniform-first-stage` gives $\beta \in \mathrm{Ph}^{1}\mathrm{Aut}(A|B)$. Finally, inclusion of $\mathrm{Ph}^{1}\mathrm{Aut}(A|B)$
into $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ is a continuous homomorphic lift,
proving that the bijection is an airomorphism. This proves (1).

(2) Put

$$
G:=\mathrm{Aut}(A|B),\qquad Z:=\mathrm{Aut}^{B}(A),\qquad P:=\mathrm{Inn}(A|B),\qquad M:=\mathrm{Inn}^{B}(A).
$$

{prf:ref}`lem-nrl-pointwise-setwise-first-sheet` and part (1) give

$$
\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A) =\mathrm{Ph}^{1}\mathrm{Aut}(A|B)\cap\mathrm{Aut}^{B}(A).
$$ (eq-nrl-fixed-first-stage-intersection)

We claim that this group is the uniform closure of $M$. The inclusion of the
uniform closure of $M$ into the right-hand side is immediate from $M\subseteq P\cap Z$. Conversely, suppose that $\alpha\in\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A)$. By {eq}`eq-nrl-fixed-first-stage-intersection` and part
(1), $\alpha\in\overline{P}^{\Vert\cdot\Vert}\cap Z$, so we may choose $u_n\in U(A|B)$ such that

$$
\mathrm{Ad}(u_n)\longrightarrow\alpha\quad\text{uniformly}.
$$

Since $\alpha$ fixes $B$ pointwise,

$$
\bigl\Vert\mathrm{Ad}(u_n)|_{B}-\mathrm{id}_{B}\bigr\Vert \leq\Vert\mathrm{Ad}(u_n)-\alpha\Vert\longrightarrow0.
$$

For all sufficiently large $n$, {prf:ref}`lem-nrl-normalizer-zero-two` gives $\mathrm{Ad}(u_n)|_{B}=\mathrm{id}_{B}$. Maximal abelianness then gives $u_n\in U(B)$, and hence $\mathrm{Ad}(u_n)\in M$. Thus

$$
\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A) =\overline{\mathrm{Inn}^{B}(A)}^{\Vert\cdot\Vert}.
$$

As in (1), the uniform topology on this uniform closure is Polish and makes
its inclusion into $\mathrm{Aut}^{B}(A)$ continuous; uniqueness of the
canonical first-stage Polish topology proves the topology assertion.

Finally, assume normaliser correction. Intersecting {eq}`eq-nrl-relative-uniform-first-stage` with $\mathrm{Aut}^{B}(A)$ and using {eq}`eq-nrl-fixed-first-stage-intersection` gives {eq}`eq-nrl-fixed-uniform-first-stage`. By {prf:ref}`cor-nrl-pointwise-setwise-first-sheet`, inclusion induces a bijective
airomorphism from $\mathrm{Ph}^{1}\mathrm{Out}^{B}(A)$ onto $\mathrm{Ph}^{1}\mathrm{Out}(A|B)$. Composing it with the bijective airomorphism in {eq}`eq-nrl-relative-first-stage-bijection` proves {eq}`eq-nrl-fixed-first-stage-bijection`.
:::

:::{prf:proposition}
:label: prop-nrl-relative-basic-comparisons

Suppose that $A$ is a separable
unital C*-algebra and that $B\subseteq A$ is a masa. Then:

1.

   $$
   \ell_{\mathrm{Aut}}^{B}(A)\leq
   \ell_{\mathrm{Aut}}(A|B)\leq\ell_{\mathrm{Aut}}(A),
   $$

   and the same inequalities hold for the Borel lengths of the
   corresponding outer automorphism groups.
2. For every $2\leq\eta<\omega_1$,

   $$
   \mathrm{Inn}^{B}(A)\in\boldsymbol{\Sigma}^0_\eta
     (\mathrm{Aut}^{B}(A))
   \quad\Longleftrightarrow\quad
   \mathrm{Inn}(A|B)\in\boldsymbol{\Sigma}^0_\eta
     (\mathrm{Aut}(A|B)).
   $$
3. If either relative automorphism length is at least $1$, then

   $$
   \ell_{\mathrm{Aut}}^{B}(A)=\ell_{\mathrm{Aut}}(A|B).
   $$

   If both lengths are below $1$, their only possible unequal pair is
   $(0,1/2)$. In particular, the upper fractional value
   $1/2+\varepsilon$ occurs for one if and only if it occurs for the other.
:::

:::{prf:proof}
The inclusions of the pointwise stabiliser into the setwise stabiliser
and of the latter into $\mathrm{Aut}(A)$ induce injective airomorphisms
of the outer groups, by {prf:ref}`lem-nrl-relative-kernels`.
{prf:ref}`lem-nrl-airo2` gives (1).

For (2), apply the additive part of {prf:ref}`lem-nrl-relative-open` to

$$
G=\mathrm{Aut}(A|B),\quad N=\mathrm{Inn}(A|B),\quad
L=\mathrm{Inn}^{B}(A).
$$

The subgroup $L$ is open in $N$ by {prf:ref}`lem-nrl-relative-kernels` and
normal in $G$. Since $\mathrm{Aut}^{B}(A)$ is closed in $G$ and contains
$L$, membership in each displayed additive class is unchanged on
passing to this closed ambient subgroup.

For (3), {prf:ref}`cor-nrl-pointwise-setwise-first-sheet` identifies
the first phantom quotients by a Borel-definable group isomorphism.
Its inverse is Borel-definable, so it preserves all subsequent
canonical stages and their relative terminal classes. Thus the ordinal
thresholds at $\alpha\geq1$, and the relative
$\boldsymbol{\Sigma}^0_2$ and $D(\boldsymbol{\Pi}^0_2)$ thresholds
there, agree. All lower fractional thresholds agree as well: the
multiplicative half of
$\Gamma_{\sigma+1/2-\varepsilon}$ is the ordinal threshold at $\sigma$,
just seen to agree, while (2) supplies the required ambient additive
membership for the other half. The amended
classification therefore gives equality whenever both lengths exceed
$1$. It also excludes an unequal pair with one length equal to $1$:
a length below $1$ has a $\boldsymbol{\Sigma}^0_3$ denominator,
whereas exact length $1$ has exact multiplicative complexity
$\boldsymbol{\Pi}^0_3$ and is not
$\boldsymbol{\Sigma}^0_3$.
Below $1$, the possible values are $0$, $1/2$, and
$1/2+\varepsilon$. The first two have additive complexity at most
$\boldsymbol{\Sigma}^0_2$, whereas the third does not.
Together with (1) and (2), this leaves only $(0,1/2)$ as an unequal pair.
No formal shift formula for general phantom lengths is used here.
:::

:::{prf:lemma}
:label: lem-nrl-relative-exponential-identities

Suppose that $A$ is a separable
unital C*-algebra, $B\subseteq A$ is a masa, $\delta\in\mathrm{aut}(A|B)$,
and $b=b^{*}\in B$. Then

1. $\mathrm{exp}(t\delta)\in\mathrm{Aut}^{B}(A)$ for every $t\in\mathbb{R}
   $;
2.

   $$
   \mathrm{exp}\bigl(\mathrm{ad}(ib)\bigr)=\mathrm{Ad}(e^{ib}) \in\mathrm{Inn}^{B}(A);
   $$
3. $[\delta,\mathrm{ad}(ib)]=0$, and hence

   $$
   \mathrm{exp}\bigl(\delta+\mathrm{ad}(ib)\bigr) =\mathrm{Ad}(e^{ib})\circ\mathrm{exp}(\delta).
   $$ (eq-nrl-relative-exponential-correction)

If $\mathrm{exp}(t\delta)\in\mathrm{Inn}(A)$ for uncountably many $t\in\mathbb{R}$, then $\delta\in\mathrm{inn}(A|B)$.
:::

:::{prf:proof}
Since $\delta|_{B}=0$, the exponential series fixes $B$ pointwise. The
second assertion is the usual identity between the exponential of an inner
derivation and the corresponding inner automorphism. Moreover,

$$
[\delta,\mathrm{ad}(ib)]=\mathrm{ad}\bigl(i\delta(b)\bigr)=0,
$$

so the exponential identity for commuting bounded operators gives {eq}`eq-nrl-relative-exponential-correction`.

For the last assertion, the Kadison–Lance–Ringrose inner–inner theorem
(Theorem 4.3 of {cite}`KadisonLanceRingrose1967`) gives $\delta=\mathrm{ad}(ih)$
for some $h=h^{*}\in A$. The equality $\delta|_{B}=0$ implies that $h$
commutes with $B$; maximal abelianness gives $h\in B$, and therefore $\delta\in\mathrm{inn}(A|B)$.
:::

We next compare the first phantom stages on the derivation and on the
automorphism side. The quotient norms on $\mathrm{inn}(A|B)$ and $\mathrm{Inn}^{B}(A)$ may be taken to be

$$
\begin{aligned}
q_{\mathrm{inn}(A|B)}\bigl(\mathrm{ad}(ib)\bigr) &:=\inf_{c\in ZA_{\mathrm{sa}}}\Vert b-c\Vert, \\
q_{\mathrm{Inn}^{B}(A)}\bigl(\mathrm{Ad}(v)\bigr) &:=\inf_{w\in
U(ZA)}\Vert v-w\Vert.
\end{aligned}
$$

:::{prf:theorem}
:label: thm-nrl-relative-canonical-first-stage-comparison

Suppose that $B\subseteq A$ is a regular masa that is the range of a conditional
expectation. Then exponentiation induces an airomorphism, and hence a
Borel-definable homomorphism,

$$
\mathrm{Ph}^{1}\mathrm{out}(A|B) \longrightarrow \mathrm{Ph}^{1}\mathrm{Out}^{B}(A)
$$ (eq-nrl-relative-canonical-exponential-morphism)

whose continuous homomorphic lift is $\delta\mapsto\mathrm{exp}(\delta)$,
from the Banach space $\mathrm{Ph}^{1}\mathrm{aut}(A|B)$ to the uniform
Polish group $\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A)$. No injectivity is
asserted; its kernel is

$$
\frac{\left\{\delta\in \mathrm{Ph}^{1}\mathrm{aut}(A|B): \mathrm{exp}(\delta)\in\mathrm{Inn}^{B}(A)\right\}} {\mathrm{inn}(A|B)}.
$$

Moreover,

$$
\ell_{\mathrm{Ph}}\bigl(\mathrm{Ph}^{1}\mathrm{out}(A|B)\bigr)\leq \ell_{\mathrm{Ph}}\bigl(\mathrm{Ph}^{1}\mathrm{Out}^{B}(A)\bigr).
$$ (eq-nrl-relative-canonical-first-stage-inequality)
:::

:::{prf:proof}
By {prf:ref}`lem-nrl-phantom-restricted`(2), $\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A)$ is the uniform closure of $\mathrm{Inn}^{B}(A)$ in $\mathrm{Aut}^{B}(A)$, and its canonical Polish topology is the uniform topology.

{prf:ref}`lem-nrl-relative-exponential-identities`(3) shows that $\mathrm{inn}(A|B)$ is central in $\mathrm{aut}(A|B)$; since commutators are
norm-continuous, the norm closure $\mathrm{Ph}^{1}\mathrm{aut}(A|B)$ is
central in $\mathrm{aut}(A|B)$ as well. The exponential identity for
commuting bounded operators therefore gives $\mathrm{exp}(x+y)=\mathrm{exp}(x)\mathrm{exp}(y)$ for $x,y\in \mathrm{Ph}^{1}\mathrm{aut}(A|B)$. Likewise,
$\mathrm{Inn}^{B}(A)$ is central in $\mathrm{Aut}^{B}(A)$, since an
automorphism fixing $B$ pointwise commutes with every $\mathrm{Ad}(v)$ for $v\in U(B)$, and hence so is its uniform closure $\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A)$.

By {prf:ref}`lem-nrl-relative-exponential-identities`(1) and (2), $\mathrm{exp}(\delta )\in \mathrm{Aut}^{B}(A)$ for every $\delta \in \mathrm{aut}(A|B)$,
and $\mathrm{exp}(\mathrm{ad}(ib))=\mathrm{Ad}(e^{ib})\in \mathrm{Inn}^{B}(A) $ for $b\in B_{\mathrm{sa}}$. The exponential map is norm-continuous
on the bounded operators on $A$, because $\Vert \mathrm{exp}(x)-\mathrm{exp}(y)\Vert \leq \Vert x-y\Vert \,e^{\max \{\Vert x\Vert ,\Vert y\Vert \}}$.
Hence $\mathrm{exp}$ maps the norm closure $\mathrm{Ph}^{1}\mathrm{aut}(A|B)$
of $\mathrm{inn}(A|B)$ into the uniform closure $\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A)$ of $\mathrm{Inn}^{B}(A)$, and it maps $\mathrm{inn}(A|B)$ into $\mathrm{Inn}^{B}(A)$. Thus $\delta \mapsto \mathrm{exp}(\delta )$ is a
continuous homomorphism from the Banach space $\mathrm{Ph}^{1}\mathrm{aut}(A|B)$ to the uniform Polish group $\mathrm{Ph}^{1}\mathrm{Aut}^{B}(A)$
which carries $\mathrm{inn}(A|B)$ into $\mathrm{Inn}^{B}(A)$; it is the
required continuous homomorphic lift, and exponentiation induces the
airomorphism {eq}`eq-nrl-relative-canonical-exponential-morphism`, with the
displayed kernel.

We also record that the lift is continuous on the kernels for their
intrinsic topologies. Functional calculus in the abelian algebra $B$ gives

$$
q_{\mathrm{Inn}^{B}(A)}(\mathrm{exp}(z)) \leq q_{\mathrm{inn}(A|B)}(z)\qquad(z\in\mathrm{inn}(A|B)).
$$ (eq-nrl-relative-kernel-exponential-lipschitz)

Indeed, for $z=\mathrm{ad}(ib)$ and $c\in ZA_{\mathrm{sa}}$, $\Vert
e^{ib}-e^{ic}\Vert\leq\Vert b-c\Vert$.

Functoriality of the Solecki subgroups gives, if

$$
\mathrm{Ph}^{\beta}\left( \mathrm{Ph}^{1}\mathrm{out}(A|B)\right)=\frac{D_{\beta}}{\mathrm{inn}(A|B)}, \qquad \mathrm{Ph}^{\beta}\left( \mathrm{Ph}^{1}\mathrm{Out}^{B}(A)\right)=\frac{K_{\beta}}{\mathrm{Inn}^{B}(A)},
$$

that

$$
\mathrm{exp}(D_{\beta})\subseteq K_{\beta} \qquad(\beta<\omega _1),
$$ (eq-nrl-relative-exponential-stagewise)

with continuous restrictions for the canonical stage topologies.

We verify pointclass reflection directly, including the additional
additive classes of the amended classification. Put
$N=\mathrm{inn}(A|B)$ and $M=\mathrm{Inn}^{B}(A)$.
The canonical topology makes $D_\beta$ a Fréchet space.
The map

$$
F:D_\beta\times(0,1)\longrightarrow K_\beta,\qquad
F(\delta,t)=\mathrm{exp}(t\delta),
$$

is continuous, by {eq}`eq-nrl-relative-exponential-stagewise` and
continuity of scalar multiplication. For
$S=F^{-1}(M)$, the section $S_\delta$ is all of $(0,1)$ when
$\delta\in N$, and countable otherwise, by
{prf:ref}`lem-nrl-relative-exponential-identities`.

For a Borel set in this product, write $S^\Delta$ and $S^*$
for its nonmeager-section and comeager-section transforms.
The category-quantifier theorem preserves
$\boldsymbol{\Sigma}^0_\eta$ under the first operation and
$\boldsymbol{\Pi}^0_\eta$ under the second. Our section dichotomy gives
$N=S^\Delta=S^*$. If $S=P\setminus Q$ with
$P,Q\in\boldsymbol{\Pi}^0_\eta$, it gives

$$
N=P^*\setminus Q^*.
$$

Indeed, for $\delta\in N$ the section $P_\delta$ is the whole interval
and $Q_\delta$ is empty. If $\delta\notin N$ and $P_\delta$ is
comeager, countability of $P_\delta\setminus Q_\delta$ forces
$Q_\delta$ to be comeager too. Consequently, for

$$
\Gamma\in\{\boldsymbol{\Sigma}^0_\eta,
\boldsymbol{\Pi}^0_\eta,
\boldsymbol{\Pi}^0_\eta\cup\boldsymbol{\Sigma}^0_\eta,
D(\boldsymbol{\Pi}^0_\eta)\},
$$

membership $M\in\Gamma(K_\beta)$ implies $N\in\Gamma(D_\beta)$.
This is the relative form of the pointclass-reflection argument in
Lemma 9.4 of {cite}`LupiniDerivationLength2026v3`; in particular it does not
infer $D(\boldsymbol{\Pi}^0_2)$ merely from
$\boldsymbol{\Sigma}^0_3$.

If $K_\beta=M$, then for $\delta\in D_\beta$ all
$\mathrm{exp}(t\delta)$ are inner. {prf:ref}`lem-nrl-relative-exponential-identities` gives $\delta\in N$,
so $D_\beta=N$. This transfers the ordinal thresholds.
The preceding pointclass reflection transfers the relative
$\boldsymbol{\Sigma}^0_2$ and $D(\boldsymbol{\Pi}^0_2)$
thresholds at each stage. At a lower fractional threshold
$\sigma+1/2-\varepsilon$, use the ordinal case if the target
length is at most $\sigma$; otherwise apply the additive
reflection at $\beta=0$ to
$\boldsymbol{\Sigma}^0_{1+\sigma+1}$.
These are all four types of threshold in the amended definition,
and prove {eq}`eq-nrl-relative-canonical-first-stage-inequality`.
:::

:::{prf:theorem}
:label: thm-nrl-relative-first-dichotomy

Let $A$ be a separable unital
C*-algebra and let $B\subseteq A$ be a regular masa that is the range of a
conditional expectation. The following conditions are equivalent:

1. $\mathrm{out}(A|B)=0$, equivalently $\ell_{\mathrm{aut}}(A|B)=0$;
2. $\mathrm{Inn}^{B}(A)$ is $\boldsymbol{\Sigma}_{2}^{0}$ in $\mathrm{Aut}^{B}(A)$ for the point-norm topology;
3. $\mathrm{Inn}(A|B)$ is $\boldsymbol{\Sigma}_{2}^{0}$ in $\mathrm{Aut}(A|B)$ for the point-norm topology;
4. $\ell_{\mathrm{Aut}}^{B}(A)\leq\frac12$;
5. $\ell_{\mathrm{Aut}}(A|B)\leq\frac12$.
:::

:::{prf:proof}
The equivalence of (2) with (4), and of (3) with (5), follows from the
definition of the phantom length and the classification of the first Borel
classes; equivalently, it is the relative instance of Theorem 2.3 of {cite}`LupiniDerivationLength2026v3`.

Assume (1). If $\alpha\in\mathrm{Aut}(A|B)$ and $\Vert\alpha-\mathrm{id}_{A}\Vert<1$, then the restriction of $\alpha$ to $B$ is the identity by
{prf:ref}`lem-nrl-normalizer-zero-two`. Its principal logarithm is a bounded $\ast$-derivation vanishing on $B$, by Theorem 8.7.7 of {cite}`Pedersen1979`; hence it is $\mathrm{ad}(b)$ for some $b\in iB_{\mathrm{sa}}$, and $\alpha=\mathrm{Ad}(e^{b})\in\mathrm{Inn}^{B}(A)$. The
same conclusion holds, a fortiori, when $\alpha\in\mathrm{Aut}^{B}(A)$.

For either pair

$$
(G,P)=\bigl(\mathrm{Aut}^{B}(A),\mathrm{Inn}^{B}(A)\bigr) \quad\hbox{or}\quad (G,P)=\bigl(\mathrm{Aut}(A|B),\mathrm{Inn}(A|B)\bigr),
$$

fix $0<r<1$ and put

$$
C_r:=\{\alpha\in G:\Vert\alpha-\mathrm{id}_{A}\Vert\leq r\}.
$$

The preceding paragraph gives $C_r\subseteq P$, and $C_r$ is point-norm
closed because its defining inequality can be tested on a countable dense
subset of the unit ball of $A$. It contains an intrinsic identity
neighbourhood of $P$. A countable intrinsic dense subset of $P$ therefore
shows that countably many translates of $C_r$ cover $P$. Thus $P$ is $\boldsymbol{\Sigma}_{2}^{0}$ in $G$, proving both (2) and (3).

Conversely, suppose that either (2) or (3) holds, and let $(G,P)$ denote the
corresponding pair above. Write $P=\bigcup_kF_k$ with each $F_k$ closed in $G $. Baire category in the intrinsic Polish topology of $P$, followed by a
translation, gives $\varepsilon>0$ such that

$$
\overline{V_{\varepsilon}}^{\,G}\subseteq P,
$$ (eq-nrl-joint-relative-dichotomy-baire)

where

$$
V_{\varepsilon}:=\{\mathrm{Ad}(u):u\in U_0, \ \Vert
u-1\Vert\leq\varepsilon\},
$$

and $U_0=U(B)$ in the pointwise case and $U_0=U(A|B)$ in the setwise case.

Let $\delta\in\mathrm{aut}(A|B)$ be nonzero. By {prf:ref}`lem-nrl-bounded-inner-derivation-approximation` and {prf:ref}`lem-nrl-expected-derivation-approximation`, there are $b_n\in iB_{\mathrm{sa}}$
such that

$$
\Vert b_n\Vert\leq\Vert\delta\Vert,\qquad \mathrm{ad}(b_n)\longrightarrow\delta \quad\hbox{pointwise on }A.
$$

Uniform boundedness and the exponential series give

$$
\mathrm{Ad}(e^{tb_n})=\mathrm{exp}\bigl(t\,\mathrm{ad}(b_n)\bigr) \longrightarrow\mathrm{exp}(t\delta) \quad\hbox{pointwise on }A.
$$

For

$$
|t|\leq t_0:=\Vert\delta\Vert^{-1}\log(1+\varepsilon),
$$

one has $e^{tb_n}\in U(B)\subseteq U_0$ and $\Vert
e^{tb_n}-1\Vert\leq\varepsilon$. Since $\mathrm{exp}(t\delta)\in\mathrm{Aut}^{B}(A)\subseteq G$, {eq}`eq-nrl-joint-relative-dichotomy-baire` gives $\mathrm{exp}(t\delta)\in P\subseteq\mathrm{Inn}(A)$ for every $|t|\leq t_0$.
This is an uncountable set of return times, so {prf:ref}`lem-nrl-relative-exponential-identities` gives $\delta\in\mathrm{inn}(A|B)$.
Thus (1) holds.
:::

:::{prf:lemma} Relative change of topology
:label: lem-nrl-relative-automorphism-shift

Under the hypotheses of {prf:ref}`thm-nrl-relative-first-dichotomy`,
let $r_B$ denote either relative automorphism length and let $b_B$
be the phantom length of its first phantom quotient. If $r_B\geq1$,
then

$$
r_B=1+b_B,
\qquad\hbox{except possibly when }\quad
(r_B,b_B)=(3/2-\varepsilon,1/2).
$$ (eq-nrl-relative-shift-identity)

In the exceptional case the displayed first equality fails.
If $B$ is a Cartan subalgebra, the exceptional case does not occur,
so $r_B=1+b_B$ whenever $r_B\geq1$.
:::

:::{prf:proof}
Write $(G,M)$ for either
$(\mathrm{Aut}^{B}(A),\mathrm{Inn}^{B}(A))$ or
$(\mathrm{Aut}(A|B),\mathrm{Inn}(A|B))$,
and put $Y=s_1^M(G)$. By {prf:ref}`lem-nrl-phantom-restricted`,
$Y$ is the uniform closure of $M$, with the uniform topology.
Every uniform-open ball in $Y$ is the intersection of $Y$ with
an $F_\sigma$ subset of the point-norm Polish group $G$:
closed uniform balls are point-norm closed. Separability of $Y$
and induction on the Borel hierarchy give

$$
M\in\boldsymbol{\Sigma}^0_\eta(Y)
\quad\Longrightarrow\quad
M\in\boldsymbol{\Sigma}^0_{1+\eta}(G)
\qquad(3\leq\eta<\omega_1).
$$

Here $Y\in\boldsymbol{\Pi}^0_3(G)$, so intersecting the ambient
set with $Y$ does not increase the displayed additive bound.

Canonical iteration preserves all ordinal thresholds and the
relative $\boldsymbol{\Sigma}^0_2$ and
$D(\boldsymbol{\Pi}^0_2)$ thresholds after the first stage.
For a successor $\sigma$, put $\alpha=1+\sigma$.
The restriction theorem for canonical stages
(Corollary 5.3 of {cite}`LupiniJEMS2026`) takes the
ambient additive bound $\boldsymbol{\Sigma}^0_{1+\alpha+1}$
to $\boldsymbol{\Sigma}^0_{1+\sigma+1}$ in $Y$.
The preceding change-of-topology bound gives the converse.
This handles the additive half of
$\Gamma_{\sigma+1/2-\varepsilon}$; its multiplicative half is the
ordinal threshold at $\alpha$, already preserved by canonical
iteration. Thus the lower fractional values at these indices also shift
exactly. The only remaining initial distinction is between
$3/2-\varepsilon$ and $3/2$ when $b_B=1/2$.
This proves the assertion, following the change-of-topology
argument for the absolute automorphism group in
{cite}`LupiniDerivationLength2026v3`.
The absolute proof additionally excludes $3/2-\varepsilon$;
that exclusion is not an automatic property of a relative cover.
For a Cartan subalgebra, however, $r_B\geq1$ implies
$\mathrm{out}(A|B)\neq0$ by {prf:ref}`thm-nrl-relative-first-dichotomy`.
{prf:ref}`prop-nrl-relative-outer-diagonal-ape` then gives diagonal
APE, and {prf:ref}`prop-nrl-diagonal-ape-complexity` excludes
$r_B=3/2-\varepsilon$, since an exact value $3/2-\varepsilon$ would place
the corresponding inner automorphism subgroup in
$\Gamma_{3/2-\varepsilon}\setminus\Gamma_1
=\boldsymbol{\Sigma}^0_3\setminus\boldsymbol{\Pi}^0_3$.
:::

:::{prf:theorem}
:label: thm-nrl-relative-forward-comparison

Under the hypotheses of {prf:ref}`thm-nrl-relative-first-dichotomy`,
let $r_B$ be either $\ell_{\mathrm{Aut}}^{B}(A)$ or
$\ell_{\mathrm{Aut}}(A|B)$. Then

$$
\ell_{\mathrm{aut}}(A|B)\leq r_B,
$$ (eq-nrl-relative-forward-comparison)

except possibly for the two configurations

$$
\bigl(\ell_{\mathrm{aut}}(A|B),r_B\bigr)
\in\{(1,1/2+\varepsilon),(3/2,3/2-\varepsilon)\}.
$$ (eq-nrl-relative-forward-low-exception)

If $r_B=1/2+\varepsilon$, the first configuration necessarily holds.
:::

:::{prf:proof}
If $r_B\leq1/2$, {prf:ref}`thm-nrl-relative-first-dichotomy`
gives $\ell_{\mathrm{aut}}(A|B)=0$.
If $r_B=1/2+\varepsilon$, the same theorem gives a nonzero
relative outer derivation space, while the first relative
automorphism quotient is trivial.
{prf:ref}`cor-nrl-pointwise-setwise-first-sheet` and
{prf:ref}`thm-nrl-relative-canonical-first-stage-comparison`
then make the first relative outer derivation space trivial.
By definition the relative derivation length is $1$.

For $r_B\geq1$, put
$a_B=\ell_{\mathrm{Ph}}(\mathrm{Ph}^1\mathrm{out}(A|B))$.
The same two results give $a_B\leq b_B$.
When the relative derivation length is nonzero it is $1+a_B$
by definition. {prf:ref}`lem-nrl-relative-automorphism-shift`
therefore gives {eq}`eq-nrl-relative-forward-comparison`
unless $r_B=3/2-\varepsilon$ and $b_B=1/2$.
In that case $a_B\leq1/2$, so $a_B$ is $0$ or $1/2$;
the corresponding positive derivation lengths are $1$ and $3/2$.
Only the latter violates the desired inequality.
:::

For a Cartan subalgebra, {prf:ref}`thm-nrl-no-relative-refined-half`
excludes both configurations in
{eq}`eq-nrl-relative-forward-low-exception`, so the forward comparison
holds without exception.

:::{prf:lemma}
:label: lem-nrl-upper-bound-automorphism

Let $A$ be a separable unital C*-algebra and let $B\subseteq A$ be a
regular masa that is the range of a conditional expectation and
satisfies normaliser correction. Then:

1. $\ell_{\mathrm{Aut}}(A|B)\leq\ell_{\mathrm{Aut}}(A)$;
2. $\ell_{\mathrm{Aut}}(A|B)\leq1$ if and only if
   $\ell_{\mathrm{Aut}}(A)\leq1$;
3. if $\ell_{\mathrm{Aut}}(A|B)=1/2$, then
   $\ell_{\mathrm{Aut}}(A)\in\{1/2,1\}$;
4. $\ell_{\boldsymbol{\Delta}}(\mathrm{Out}(A|B))
   \leq\ell_{\boldsymbol{\Delta}}(\mathrm{Out}(A))$;
5. the two Borel lengths in (4) satisfy the bound $1$
   simultaneously;
6. if the relative Borel length is $1/2$, the absolute Borel
   length is $1/2$ or $1$.
:::

:::{prf:proof}
Part (1) follows from the injective airomorphism induced by inclusion.
For every homogeneous space with a Polish cover,

$$
\ell_{\mathrm{Ph}}(G/N)\leq1
\quad\Longleftrightarrow\quad s_1^N(G)=N
\quad\Longleftrightarrow\quad
\mathrm{Ph}^1(G/N)=\{\ast\}.
$$ (eq-nrl-phantom-at-most-one)

The bijection in {prf:ref}`lem-nrl-phantom-restricted`(1)
therefore proves (2). The absolute automorphism length is
never $1/2+\varepsilon$ (Corollary 8.5 of {cite}`LupiniDerivationLength2026v3`);
together with (1) and (2), this gives (3).
For (4)–(6), apply the transfer rule

$$
\ell_{\boldsymbol{\Delta}}(\mathrm{Out}(A|B))
=\tau(\ell_{\mathrm{Aut}}(A|B)),\qquad
\ell_{\boldsymbol{\Delta}}(\mathrm{Out}(A))
=\tau(\ell_{\mathrm{Aut}}(A)).
$$ (eq-nrl-automorphism-transfer)

The map $\tau$ is monotone, is the identity on $[0,1]$, and
satisfies $\tau^{-1}([0,1])=[0,1]$.
:::

:::{prf:theorem}
:label: thm-nrl-automorphism-main

Let $A$ be a separable unital C*-algebra and let $B\subseteq A$ be a
regular masa that is the range of a conditional expectation and
has normaliser correction.

1. Inclusion induces a bijective airomorphism

   $$
   \mathrm{Ph}^1\mathrm{Out}(A|B)
   \longrightarrow \mathrm{Ph}^1\mathrm{Out}(A).
   $$
2. The first phantom quotients of the $B$-fixed, $B$-invariant,
   and absolute outer automorphism groups have equal phantom
   lengths and equal Borel lengths.
   The same is true at every pair of subsequent canonical stages.
3. If $\ell_{\mathrm{Aut}}(A|B)\geq1$, then
   $\ell_{\mathrm{Aut}}^{B}(A)=\ell_{\mathrm{Aut}}(A|B)$ and either

   $$
   \ell_{\mathrm{Aut}}(A|B)=\ell_{\mathrm{Aut}}(A),
   $$

   or

   $$
   \bigl(\ell_{\mathrm{Aut}}^{B}(A),
   \ell_{\mathrm{Aut}}(A|B),\ell_{\mathrm{Aut}}(A)\bigr)
   =(3/2-\varepsilon,3/2-\varepsilon,3/2).
   $$ (eq-nrl-pointwise-setwise-high-exception)
4. The relative and absolute Borel lengths are ordered in the
   same direction. Under the hypothesis in (3) they agree unless
   {eq}`eq-nrl-pointwise-setwise-high-exception` holds; in that case
   they are respectively $3/2-\varepsilon$ and $3/2$.

If $B$ is a Cartan subalgebra, the exceptional configuration
{eq}`eq-nrl-pointwise-setwise-high-exception` does not occur. Thus all
three automorphism lengths, and all three Borel lengths, agree whenever
either relative automorphism length is at least $1$.
:::

:::{prf:proof}
Put
$G_1=\mathrm{Ph}^1\mathrm{Aut}(A)$,
$N=\mathrm{Inn}(A)$, and
$H=\mathrm{Ph}^1\mathrm{Aut}(A|B)$.
{prf:ref}`lem-nrl-phantom-restricted` gives
$H\cap N=\mathrm{Inn}(A|B)$ and $HN=G_1$.
The group $G_1$ is Polish in its uniform topology and $H$ is
closed in it. Thus (1) follows, and
{prf:ref}`prop-nrl-closed-product-comparison` gives equality
of the two first-quotient phantom lengths.
{prf:ref}`cor-nrl-pointwise-setwise-first-sheet` includes
the fixed quotient. Each map is a Borel-definable group
isomorphism, so its inverse is Borel-definable and preserves
the subsequent canonical stages. This proves (2).

Write $b$ for the common first-quotient phantom length.
If the invariant length is at least $1$, so is the absolute
length. The special absolute shift formula in
Lemma 9.6 of {cite}`LupiniDerivationLength2026v3` gives
$\ell_{\mathrm{Aut}}(A)=1+b$.
{prf:ref}`lem-nrl-relative-automorphism-shift` gives the same
formula on the relative side, apart from its stated
initial lower fractional possibility.
{prf:ref}`prop-nrl-relative-basic-comparisons`(3)
identifies the fixed and invariant lengths, proving (3).
Finally, apply the transfer rule $\tau$ to obtain (4);
it fixes both $3/2-\varepsilon$ and $3/2$.
The Cartan assertion follows from the final assertion of
{prf:ref}`lem-nrl-relative-automorphism-shift` and
{prf:ref}`prop-nrl-relative-basic-comparisons`(3).
:::

For higher relative derivation stages we use the convention

$$
\mathrm{Ph}^{1+\beta}\mathrm{out}(A|B)
:=\mathrm{Ph}^{\beta}\bigl(\mathrm{Ph}^{1}\mathrm{out}(A|B)\bigr)
\qquad(\beta<\omega_1).
$$

Thus these symbols refer to canonical stages of the first quotient
as a Banach space with a Polish cover; no Polish topology on the entire relative
derivation space is being asserted. The analogous convention for
outer automorphism groups agrees with canonical iteration.

:::{prf:theorem}
:label: thm-nrl-high-relative-collapse

Suppose that $A$ is a separable unital C*-algebra and that
$B\subseteq A$ is a regular masa that is the range of a conditional
expectation, satisfies metric normality, and has normaliser correction.

1. The five canonical quotients

   $$
   \mathrm{Ph}^{1+\beta}\mathrm{out}(A|B),\quad
   \mathrm{Ph}^{1+\beta}\mathrm{out}(A),\quad
   \mathrm{Ph}^{1+\beta}\mathrm{Out}^{B}(A),\quad
   \mathrm{Ph}^{1+\beta}\mathrm{Out}(A|B),\quad
   \mathrm{Ph}^{1+\beta}\mathrm{Out}(A)
   $$

   have the same phantom length and the same Borel length for every
   countable ordinal $\beta$. The denominators in their canonical
   Polish numerators belong to the same additive, multiplicative,
   and difference Borel classes.
   In particular,

   $$
   \ell_{\mathrm{Ph}}(\mathrm{Ph}^1\mathrm{Out}^{B}(A))
   =\ell_{\mathrm{Ph}}(\mathrm{Ph}^1\mathrm{Out}(A|B))
   =\ell_{\mathrm{Ph}}(\mathrm{Ph}^1\mathrm{Out}(A)).
   $$ (eq-nrl-three-first-numerator-lengths)
2. If $\ell_{\mathrm{Aut}}(A|B)\geq1$, then

   $$
   \ell_{\mathrm{aut}}(A|B)=\ell_{\mathrm{aut}}(A)
   =\ell_{\mathrm{Aut}}(A),\qquad
   \ell_{\mathrm{Aut}}^{B}(A)=\ell_{\mathrm{Aut}}(A|B).
   $$ (eq-nrl-high-setwise-collapse)

   Either all five global lengths agree, or

   $$
   \bigl(\ell_{\mathrm{aut}}(A|B),\ell_{\mathrm{aut}}(A),
   \ell_{\mathrm{Aut}}^{B}(A),\ell_{\mathrm{Aut}}(A|B),
   \ell_{\mathrm{Aut}}(A)\bigr)
   =(3/2,3/2,3/2-\varepsilon,3/2-\varepsilon,3/2).
   $$ (eq-nrl-high-pointwise-collapse)
3. If $B$ is a Cartan subalgebra and either relative automorphism
   length is at least $1$, then

   $$
   \ell_{\mathrm{aut}}(A|B)=\ell_{\mathrm{aut}}(A)
   =\ell_{\mathrm{Aut}}^{B}(A)=\ell_{\mathrm{Aut}}(A|B)
   =\ell_{\mathrm{Aut}}(A).
   $$ (eq-nrl-cartan-high-five-lengths)

   In particular, the corresponding three outer automorphism groups
   have equal Borel lengths.

Neither relative automorphism length is a nonzero limit ordinal.
:::

:::{prf:proof}
{prf:ref}`cor-nrl-Cartan-relative-length` identifies the relative and absolute first
outer derivation spaces by an iso-airomorphism; this identifies
their subsequent canonical stages as well.
{prf:ref}`thm-nrl-automorphism-main`(2) does the same for the
three automorphism quotients by Borel-definable group isomorphisms.
The revised absolute stagewise comparison
(Proposition 9.28 of {cite}`LupiniDerivationLength2026v3`) identifies the phantom lengths and
all denominator pointclass memberships on the absolute derivation
and automorphism sides. For the isomorphic relative presentations,
the corresponding pointclass memberships follow from the
coset-complexity comparison in
{cite}`LupiniErratum2026`, applied in both directions
at each stage. This proves (1), including the Borel-length equality.

Suppose that $\ell_{\mathrm{Aut}}(A|B)\geq1$.
{prf:ref}`thm-nrl-relative-first-dichotomy` gives
$\mathrm{out}(A|B)\neq0$.
The derivation dichotomy in {prf:ref}`thm-nrl-main-derivation`
therefore gives
$\ell_{\mathrm{aut}}(A|B)=\ell_{\mathrm{aut}}(A)>0$.
The revised absolute equality theorem
(Theorem 9.29 of {cite}`LupiniDerivationLength2026v3`) identifies these with
$\ell_{\mathrm{Aut}}(A)$.
{prf:ref}`thm-nrl-automorphism-main`(3) now proves all the alternatives
in (2). The absolute length is never a nonzero limit ordinal
(Theorem 9.29 of {cite}`LupiniDerivationLength2026v3`);
the only permitted discrepancy has the displayed finite lower
fractional value. Lengths below $1$ cannot be nonzero limit ordinals,
and {prf:ref}`prop-nrl-relative-basic-comparisons`(3) identifies
the two relative lengths whenever either is at least $1$.
This proves the final assertion without a lower bound on the lengths.
For a Cartan subalgebra, the Cartan assertion of
{prf:ref}`thm-nrl-automorphism-main` excludes the second alternative
in (2), proving (3); equality of Borel lengths follows by applying
the transfer rule $\tau$.
:::

:::{prf:proof}

*Proof of {prf:ref}`cor-nrl-automorphism-main`.* The subalgebra $D$ is regular and is the range of its canonical
conditional expectation. {prf:ref}`cor-nrl-cartan-nc` gives
metric normality and normaliser correction.
:::

The Borel-definable group isomorphisms used here need not be
iso-airomorphisms: their inverses need not admit continuous
homomorphic lifts. Equality of the first phantom lengths also
does not by itself establish equality of the global lengths.
The lower fractional possibility in
{eq}`eq-nrl-high-pointwise-collapse` is retained for the general masa
hypotheses because the amended complexity classification makes that
distinction necessary. For Cartan subalgebras, the diagonal APE
argument supplies the additional exclusion and hence global equality.

(sec-nrl-history-automorphisms)=
### Some historical antecedents for automorphisms

The groups $\mathrm{Aut}^{B}(A)$, $\mathrm{Aut}(A|B)$, $\mathrm{Inn}^{B}(A)$, and $\mathrm{Inn}(A|B)$, and the Weyl group $\mathcal{W}(A|B)$ of the
previous subsection, have a long history, which we briefly recall.
Throughout this subsection, $A$ is a separable unital C*-algebra and $B\subseteq A$ is a masa.

For a free ergodic probability-measure-preserving action of a countable
group $\Lambda$ on a standard probability space $X$, Singer showed that every automorphism of the
associated group-measure-space factor that preserves the canonical masa
restricts to a measure-preserving transformation of $X$ preserving the orbit
relation. The kernel of this restriction is described by measurable $\mathbb{T}$-valued $1$-cocycles, with coboundaries corresponding to inner
automorphisms implemented by unitaries in the masa (Theorems 3.1–3.3
and 5.1 of {cite}`Singer1955`). Dye introduced the corresponding full
group (Definition 3.1, pp. 126–127 of {cite}`Dye1959`) and proved that
every abstract isomorphism between full groups of type II is implemented by
a weak equivalence (Theorem 2, p. 569 of {cite}`Dye1963`). These results
were systematized by Feldman and Moore (Theorem 1 of {cite}`FeldmanMoore1977II`); see also {cite}`Krieger1976`. If $M$ is a von Neumann algebra with
separable predual and a Cartan subalgebra $D$, $\mathrm{Out}^{D}(M)$ is the first cohomology group
$H^{1}(R,\mathbb{T})$ where $R$ is the equivalence relation associated with $D\subseteq M$. The outer automorphism groups of ergodic equivalence
relations have been computed in a number of cases; see for instance {cite}`Furman2005`. The Polish topologies of full groups and of their
normalisers are discussed in {cite}`Kechris2010,KittrellTsankov2010`.

The C*-algebraic counterpart of the Feldman–Moore description is provided
by Kumjian's theory of C*-diagonals and Renault's reconstruction theorem.
Kumjian showed that the automorphisms of a C*-algebra with a C*-diagonal
that commute with the diagonal conditional expectation, and in particular
those fixing the diagonal pointwise, are induced by automorphisms of the
associated twist (Corollary 3.4 of {cite}`Kumjian1986`). Taylor
obtained the corresponding twist description for essential Cartan
subalgebras (Theorem 5.10 of {cite}`Taylor2025`). For the reduced
C*-algebra of an effective étale groupoid $G$, building on Proposition 5.7 of {cite}`Matui2012`, Komura identified the group of
automorphisms preserving $C_{0}(G^{(0)})$ setwise with the semidirect
product $\mathrm{Aut}(G)\ltimes Z^1(G;\mathbb{T})$ of the groupoid
automorphisms and the continuous circle-valued $1$-cocycles, the cocycles
corresponding to the automorphisms fixing $C_{0}(G^{(0)})$ pointwise (Corollaries 2.2.2 and 2.2.6 of {cite}`Komura2026Homomorphisms`), Theorem 1.5.7 of {cite}`Komura2025`. These descriptions provide a groupoid interpretation of
the pointwise and setwise groups above; the comparison proofs in this paper
are operator-algebraic and do not require a splitting of either group.

The setwise stabiliser $\mathrm{Aut}(A|B)$ is also the natural home of the
rigidity theorems that express isomorphisms carrying a distinguished masa
onto another in dynamical terms. Arveson encoded conjugacy of ergodic measure-preserving
automorphisms of the unit interval by unitary equivalence of associated
non-selfadjoint operator algebras (Theorem 1.8 of {cite}`Arveson1967`).
Giordano, Putnam, and Skau characterised strong orbit equivalence of Cantor
minimal systems by crossed-product isomorphism
(Theorem 2.1 of {cite}`GiordanoPutnamSkau1995`); this is the contrasting
diagonal-free statement, in which no preservation of the canonical masa is
required. Boyle
and Tomiyama characterised the existence of an isomorphism $C(X)\rtimes
_{\varphi }\mathbb{Z}\cong C(Y)\rtimes _{\psi }\mathbb{Z}$ carrying $C(X)$
onto $C(Y)$, for topologically free homeomorphisms of compact Hausdorff
spaces, by decompositions of $X$ and $Y$ into invariant clopen pieces
on which the homeomorphisms are conjugate or conjugate to each other's
inverse. For Cantor minimal systems this reduces to flip conjugacy
(Theorem 3.6 of {cite}`BoyleTomiyama1998`). Matsumoto characterised topological
orbit equivalence of one-sided topological Markov shifts, for $\{0,1\}$-matrices $A$ and $B$ such that $A$, $B$, $A^{\mathrm{t}}$ and $B^{\mathrm{t}}$ satisfy condition (I), by the existence of an isomorphism of
Cuntz–Krieger algebras carrying the canonical masa onto the canonical masa
(Theorem 1.1 of {cite}`Matsumoto2010`); Matsumoto and Matui obtained the
corresponding characterisation of *continuous* orbit equivalence for
irreducible non-permutation matrices (Theorem 2.3 of {cite}`MatsumotoMatui2014`).
Li obtained the analogous
characterisation for topologically free actions of countable groups, as the
topological analogue of the theorems of Singer and Feldman–Moore {cite}`Li2018`, Brownlowe, Carlsen, and Whittaker treated graph
C*-algebras {cite}`BrownloweCarlsenWhittaker2017`, and Carlsen, Ruiz, Sims, and
Tomforde proved that if $(G_i,c_i)$ are $\Lambda$-graded second-countable
locally compact Hausdorff étale groupoids, where $\Lambda$ is discrete
and $e$ is its identity, and $\mathrm{Iso}(c_i^{-1}(e))^{\circ}$ is
torsion-free and abelian, then an equivariant diagonal-preserving
isomorphism between their reduced groupoid C*-algebras induces a graded
groupoid isomorphism (Theorem 6.2 of {cite}`CarlsenRuizSimsTomforde2021`). The
proof of the supporting isotropy lemma (Lemma 5.2 of {cite}`CarlsenRuizSimsTomforde2021`) was corrected in {cite}`CarlsenDuwenigRuizSims2025`. For uniform Roe algebras, whose diagonal $\ell
^{\infty }(X)$ is a Cartan subalgebra {cite}`WhiteWillett2020`, isomorphisms
carrying the diagonal onto the diagonal are implemented by bijective coarse
equivalences; see {cite}`SpakulaWillett2013,WhiteWillett2020`, and {cite}`BragaFarah2021,BaudierBragaFarahKhukhroVignatiWillett2022` for rigidity without any
assumption on the diagonal.

(sec-nrl-inner-exactness)=
## Outer derivations and exact reference twists

We now show that the exceptional second alternative in {prf:ref}`thm-nrl-main-derivation` cannot occur when the Weyl groupoid is residually
topologically principal and admits an *exact reference twist*. We first
develop the ideal and quotient arguments for the exact reference twist, then
transfer the conclusion to every twist over the same groupoid. A principal
groupoid is residually topologically principal, whereas the residual
condition still allows isotropy. For the chosen twist itself, {prf:ref}`prop-nrl-residually-cartan-characterization` below identifies residual
topological principality together with exactness with the residual-Cartan
property: every proper quotient pair is again Cartan. The transfer argument
does not assert this quotient property for an arbitrary twist. The
construction yields the diagonal APE property when outer derivations exist
and characterises the first two small-value conditions for the $D$-invariant
automorphism length.

(sec-nrl-exact-twists-and-inner-exact-groupoids)=
### Exact twists and inner exact groupoids

Let us recall the definition of inner exactness for groupoids; see Section 2 of {cite}`BrixCarlsenSims2024`.

:::{prf:definition}
:label: def-nrl-exact-twist

Let $G$ be a locally compact Hausdorff étale
groupoid and let $\Sigma\to G$ be a twist. We call $\Sigma$ (or the twisted
groupoid $(G,\Sigma)$) *exact* if, for every open invariant subset $U\subseteq G^{(0)}$, with $F:=G^{(0)}\setminus U$, the restriction maps give
an exact sequence

$$
0\longrightarrow C_{r}^{\ast }(G|_{U};\Sigma |_{U})\longrightarrow
C_{r}^{\ast }(G;\Sigma )\longrightarrow C_{r}^{\ast }(G|_{F};\Sigma
|_{F})\longrightarrow 0.
$$

We say that $G$ is *inner exact* when its trivial twist is exact.
:::

Recall that $G$ is *residually topologically principal* if $G|_F$ is
topologically principal for every closed invariant subset $F\subseteq
G^{(0)} $. For second-countable locally compact Hausdorff étale
groupoids this is equivalent to *strong effectiveness*, namely
effectiveness of every such reduction (Proposition 3.6 of {cite}`Renault2008`). Principality implies residual topological
principality. Residual topological principality is the exact freeness
hypothesis needed below to retain the ideal-intersection property in every
quotient.

There is also an intrinsic formulation of the joint groupoid hypothesis.
Recall that, if $I\triangleleft A$ and $q_I:A\rightarrow A/I$ is the
quotient map, then $q_I(D)$ is canonically isomorphic to $D/(I\cap D)$.

:::{prf:proposition} Cartan-pair characterisation
:label: prop-nrl-residually-cartan-characterization

Let $(A,D)$ be a separable
Cartan pair, and let $\Sigma\to G$ be its Weyl twist. The following are
equivalent.

1. The groupoid $G$ is residually topologically principal and the fixed
   Weyl twist $\Sigma$ is exact.
2. For every proper closed two-sided ideal $I\triangleleft A$, the
   quotient image $q_I(D)$ is a Cartan subalgebra of $A/I$.

When these conditions hold, $D$ separates the ideals of $A$: for every ideal
$I\triangleleft A$,

$$
I=\langle I\cap D\rangle_A =\overline{\mathrm{span}}\,A(I\cap D)A.
$$ (eq-nrl-residually-cartan-ideal-generation)

Thus every quotient pair is the Cartan pair of the corresponding closed
invariant reduction of the Weyl twist.
:::

:::{prf:proof}
Suppose first that $G$ is residually topologically principal and that $\Sigma $ is exact. Let $I\triangleleft A$ be proper and identify

$$
(A,D)=\bigl(C_r^{\ast}(G;\Sigma),C_0(G^{(0)})\bigr).
$$

Write $I\cap D=C_0(U)$, where $U\subseteq G^{(0)}$ is open and invariant,
the invariance following because the normalisers preserve $I\cap D$. Put $F:=G^{(0)}\setminus U$, and let $I_U:=\langle C_0(U)\rangle_A$. Exactness
gives

$$
A/I_U\cong C_r^{\ast}(G|_F;\Sigma|_F).
$$

The image $I/I_U$ has zero intersection with $C_0(F)$: if an element of $(I/I_U)\cap C_0(F)$ is represented both by $a\in I$ and by $e\in D$, then $a-e\in I_U\subseteq I$, so $e\in I\cap D=C_0(U)$ and the image of $e$ in $C_0(F)$ is zero. Since $G|_F$ is topologically principal, the twisted
ideal-intersection theorem (Theorem 6.3 of {cite}`Armstrong2022`) gives $I/I_U=0$. (Armstrong's theorem is
stated in terms of the reduced algebra of the interior of the isotropy;
topological principality of $G|_F$ makes that interior the unit space $F$,
which yields exactly the ideal-intersection statement used here.)
Consequently $I=I_U$, proving {eq}`eq-nrl-residually-cartan-ideal-generation`.
Moreover,

$$
\bigl(A/I,q_I(D)\bigr) \cong\bigl(C_r^{\ast}(G|_F;\Sigma|_F),C_0(F)\bigr),
$$

which is a Cartan pair by residual topological principality and the standard
twisted-groupoid construction (Proposition 3.6 and Theorem 4.2 of {cite}`Renault2008`).

Conversely, suppose that every proper quotient pair is Cartan. Given a
proper ideal $I\triangleleft A$, set $K:=\langle I\cap D\rangle_A\subseteq I$. The ideal $I/K$ of $A/K$ has zero intersection with $q_K(D)$. Every Cartan
inclusion has the ideal-intersection property (Remark 4.5 of {cite}`BrownFullerPittsReznikoff2024`); hence $I/K=0$, and {eq}`eq-nrl-residually-cartan-ideal-generation` follows.

Now let $U\subseteq G^{(0)}$ be open and invariant. The cases $U=\varnothing$
and $U=G^{(0)}$ are immediate, so assume otherwise, let $F:=G^{(0)}\setminus
U$, and let $\rho_F$ be the restriction homomorphism from $C_r^{\ast}(G;\Sigma)$ onto $C_r^{\ast}(G|_F;\Sigma|_F)$. Its kernel has
intersection $C_0(U)$ with $D$. The ideal-generation formula therefore
identifies this kernel with $\langle C_0(U)\rangle_A$, which is the image of
$C_r^{\ast}(G|_U;\Sigma|_U)$. This proves exactness of the fixed twist $\Sigma$. It also identifies the quotient pair with the pair of the reduction
to $F$. By hypothesis its diagonal is a masa, so $G|_F$ is effective by
Renault's masa criterion (Theorem 4.2 of {cite}`Renault2008`), and
hence topologically principal in the present second-countable Hausdorff étale setting (Proposition 3.6 of {cite}`Renault2008`). Since $F$ was
arbitrary, $G$ is residually topologically principal.
:::

In the terminology of Kwaśniewski–Meyer, the equivalent conditions say
that the commutative inclusion $(A,D)$ is *residually Cartan*. Their
inverse-semigroup formulation gives the same characterisation through
exactness, residual aperiodicity, and separation of ideals; see Example 4.18, Theorems 5.8–5.9, Proposition 5.12, and Corollary 5.14 of {cite}`KwasniewskiMeyer2023`. For comparison, quotients by regular ideals of an
arbitrary Cartan inclusion are again Cartan (Theorem 4.8 of {cite}`BrownFullerPittsReznikoff2024`); the proposition above promotes this to all ideals
under the residual hypothesis. The quotient-masa clause is essential: ideal
separation alone does not force the closed invariant reductions of $G$ to be
effective.

Inner exactness was introduced by Anantharaman–Delaroche in connection with
the weak-containment problem (Definition 2.6 of {cite}`AnantharamanDelaroche2021`). It is weaker than
Kirchberg–Wassermann exactness: every exact groupoid is inner exact, and
the class also contains all amenable and all minimal groupoids (Examples 2.8 of {cite}`AnantharamanDelaroche2021`); partial transformation
groupoids of exact discrete groups provide further examples (Section 2 of {cite}`BrixCarlsenSims2024`). The condition is now a standard hypothesis in results
on ideal structure and pure infiniteness (Theorem 3.10 and Section 4 of {cite}`BonickeLi2020`), as well as in ideal-sandwiching and parametrisation
results (Lemma 3.4 and Theorem 3.7 of {cite}`BrixCarlsenSims2024`).

Exactness of a chosen twist is the condition isolated in Examples 4.18–4.19 of {cite}`KwasniewskiMeyer2023`. We deliberately do not
identify it with inner exactness of the underlying groupoid. What is known
uniformly is that Kirchberg–Wassermann exactness makes every separable Fell
bundle, and hence every twist in the present second-countable setting, exact
(Theorem 4.14 and Corollary 4.15 of {cite}`LaLonde2019`). The same
is true for separable Fell bundles over amenable groupoids, and hence for
the twists considered here, since amenability passes to invariant reductions
and makes full and reduced Fell-bundle algebras agree (Example 4.32 of {cite}`KwasniewskiMeyer2023`). Thus the ideal-theoretic statements below may be
read either for one fixed exact twist or, uniformly over all twists, under
Kirchberg–Wassermann exactness or amenability. In statements that also
assume residual topological principality, that hypothesis is retained in
either reading. This distinction is essential: the cited Fell-bundle theorem
does not promote bare untwisted inner exactness to exactness of an arbitrary
twist. The main length theorem uses a different route: after proving its
conclusion for one exact reference twist, we transfer the diagonal APE
property and absolute derivation vanishing to every twist. In particular,
{prf:ref}`cor-nrl-inner-exact-reference-twist` will use untwisted inner
exactness without asserting exactness of the chosen twist.

(sec-nrl-summable-central)=
### Summable and central sequences

Throughout this subsection, a *central sequence* in a unital C*-algebra
$C$ is a bounded sequence $(x_{n})$ such that $\Vert \lbrack x_{n},c]\Vert
\longrightarrow 0$ for every $c\in C$. A sequence $(x_{n})$ in $C_{+}$ is
*summable* if its partial sums are bounded, or, equivalently, if $\sum_{n}x_{n}$ converges strongly in $C^{\ast\ast}$. A central sequence is
*trivial* if $\lim_{n}\mathrm{dist}(x_{n},ZC)=0$.

We first collect the ideal-theoretic consequences that will allow the
central-sequence arguments of Akemann–Pedersen {cite}`AkemannPedersen1979`
and Elliott {cite}`Elliott1977` to be performed inside the diagonal.

:::{prf:lemma}
:label: lem-nrl-inner-exact-diagonal-ideals

Let

$$
(C,D_C)=\bigl(C_r^{\ast}(G;\Sigma),C_0(G^{(0)})\bigr),
$$

where $G$ is a second-countable locally compact Hausdorff residually
topologically principal étale groupoid with compact unit space and $\Sigma$ is an exact twist over $G$. Then the following assertions hold.

1. Every ideal $I\triangleleft C$ is generated by its intersection with $D_C$.
2. If $I\cap D_C=C_0(U)$ and $F=G^{(0)}\setminus U$, then

   $$
   \bigl(C/I,q_I(D_C)\bigr)\cong \bigl(C_r^{\ast}(G|_F;\Sigma|_F),C_0(F)\bigr).
   $$

   In particular, every quotient pair is again a Cartan pair associated with a
   topologically principal reduction.
3. Every ideal $I$ has a sequential quasicentral approximate identity
   contained in $I\cap D_C$.
4. Let $q:C\rightarrow C/I$ be a quotient map, let $(b_n)\subseteq q(D_C)_+$
   satisfy

   $$
   \sum_{n=1}^N b_n\leq 1\qquad(N\in\mathbb{N}),
   $$

   and let $(c_j)$ be a dense sequence in the unit ball of $C$. Given positive
   numbers $\varepsilon_n$, there are $d_n\in (D_C)_+$ such that

   $$
   \begin{aligned}
   q(d_n)&=b_n, \\
   \sum_{n=1}^N d_n&\leq 1\qquad(N\in\mathbb{N}), \\
   \Vert[d_n,c_j]\Vert &\leq \Vert[b_n,q(c_j)]\Vert+\varepsilon_n\qquad(j\leq
   n).
   \end{aligned}
   $$

   Thus, after passage to a subsequence, every summable central sequence in $q(D_C)_+$ has a summable central lift in $(D_C)_+$, with summable commutator
   errors on a prescribed dense sequence.
5. All of the assertions (1)–(4) remain valid when the pair $(C,D_C)$ is
   replaced by any one of its quotient pairs $(C/I,q_I(D_C))$.
:::

:::{prf:proof}
Assertions (1) and (2) follow from {prf:ref}`prop-nrl-residually-cartan-characterization`. For (3), let $I\triangleleft C$
and write $I\cap D_C=C_0(U)$. By (1) and exactness,

$$
I=\langle C_0(U)\rangle_C=C_r^{\ast}(G|_U;\Sigma|_U).
$$

Thus an approximate identity of $C_0(U)$ is an approximate identity of $I$.
The usual convexification proof of the quasicentral approximate-identity
theorem replaces the terms of a given approximate identity of $I$ by convex
combinations of elements of a tail of it. Starting from an approximate
identity contained in the closed convex subset $C_{0}(U)_{+}$ of $I$, all
such convex combinations again lie in $C_{0}(U)$, so the resulting
quasicentral approximate identity stays inside $I\cap D_C=C_{0}(U)$.
Separability allows a sequence to be chosen. This is the same
Day–Akemann–Pedersen argument used in Lemma 1.1 of {cite}`AkemannPedersen1979`.

For (4), apply the order-lifting property (AP1) (see also the paragraph before
the proof of {prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero` below, which recalls it)
to the commutative quotient $D_C\rightarrow q(D_C)$ to choose $c_n^{\prime }\in
(D_C)_+$ such that

$$
q(c_n^{\prime })=b_n,\qquad \sum_{n=1}^N c_n^{\prime }\leq1
$$

for every $N$. Let $(u_m)$ be a quasicentral approximate identity for $I$
contained in $I\cap D_C$. For fixed $n$ and $j\leq n$, the standard quotient
norm formula gives

$$
\lim_m\Vert(1-u_m)[c_n^{\prime },c_j]\Vert =\Vert[b_n,q(c_j)]\Vert,
$$

whereas $\Vert[u_m,c_j]\Vert\longrightarrow0$. Choose $m(n)$ large enough
that the finitely many conditions indexed by $j\leq n$ are satisfied
simultaneously, and put

$$
d_n=(1-u_{m(n)})^{1/2}c_n^{\prime }(1-u_{m(n)})^{1/2}\in (D_C)_+.
$$

All three factors lie in the abelian algebra $D_C$, so $d_n\leq c_n^{\prime }$
and $q(d_n)=b_n$. Moreover,

$$
[d_n,c_j]=(1-u_{m(n)})[c_n^{\prime },c_j] -[u_{m(n)},c_j]c_n^{\prime },
$$

and increasing $m(n)$ if necessary gives the asserted estimates. This proves
(4).

For (5), put $C_I=C/I$ and $D_I=q_I(D_C)$. If $J\triangleleft C_I$ and $\widetilde
J=q_I^{-1}(J)$, then (1) gives

$$
J=q_I(\widetilde J) =\langle q_I(\widetilde J\cap D_C)\rangle_{C_I} =\langle J\cap
D_I\rangle_{C_I}.
$$

The last equality follows because, if $q_I(e)\in J$ for $e\in D_C$, then $e\in\widetilde J$. By (2), for a closed invariant $F$ we have

$$
(C_I,D_I)\cong \bigl(C_r^{\ast}(G|_F;\Sigma|_F),C(F)\bigr).
$$

Write $J\cap D_I=C_0(W)$ for the corresponding open invariant subset $W\subseteq F$. The standard open-reduction inclusion identifies the ideal
generated by $C_0(W)$ with $C_r^{\ast}((G|_F)|_W;\Sigma|_W)$; since $J$ is
generated by $J\cap D_I$, this ideal is $J$. Thus an approximate identity of
$C_0(W)$ approximates the compactly supported sections of this reduction and
hence is an approximate identity of $J$. The convexification argument
proving (3) now stays in $J\cap D_I$. Applying (2) to $\widetilde J$
identifies $C_I/J$ and its quotient diagonal with the corresponding
topologically principal reduction. Finally, the proof of (4), using this
diagonal quasicentral approximate identity, applies verbatim to every
quotient of $C_I$. This proves (5).
:::

We shall also use the following elementary source of diagonal central
sequences, which are nontrivial when the canonical unit-space algebra is a
masa. Its proof includes the case where every orbit is finite; this point
will be important below.

:::{prf:lemma}
:label: lem-nrl-diagonal-slow-functions

Let $G$ be a second-countable locally
compact Hausdorff étale groupoid with compact unit space $X=G^{(0)}$.
Assume one of the following:

1. $G$ is topologically principal and noncompact;
2. some $x\in X$ has trivial isotropy and an infinite $G$-orbit.

Then there are $f_n\in C(X,[0,1])$ and $\gamma_n\in G$ such that

$$
f_n(s(\gamma_n))=1,\qquad f_n(r(\gamma_n))=0,
$$ (eq-nrl-diagonal-slow-functions-values)

and

$$
\sup_{\gamma\in K}|f_n(r(\gamma))-f_n(s(\gamma))|\longrightarrow0
$$ (eq-nrl-diagonal-slow-functions-variation)

for every compact $K\subseteq G$.

For every twist $\Sigma$ over $G$, the sequence $(f_n)$ is central in $C_r^{\ast}(G;\Sigma)$. If $C(X)$ is a masa in $C_r^{\ast}(G;\Sigma)$, then

$$
\mathrm{dist}\bigl(f_n,Z(C_r^{\ast}(G;\Sigma))\bigr)\geq\frac12.
$$ (eq-nrl-slow-functions-nontrivial)
:::

:::{prf:proof}
Let $(K_n)$ be an increasing sequence of symmetric compact sets containing $X $ whose interiors exhaust $G$.

Assume first that (1) holds. Fix a symmetric compact set $K\supseteq X$ and $N\geq1$, and put

$$
H_N:=\bigcup_{j=0}^{N}K^j.
$$

This is compact, so $G\setminus H_N$ is a nonempty open set. Since the
source map is open and the units with trivial isotropy are dense, there are $\gamma\in G\setminus H_N$ and a free unit $x$ such that $s(\gamma)=x$. Put $y=r(\gamma)$. Every unit in the orbit $Gx$ is free, so there is at most one
arrow between two prescribed points of this orbit. Let $F_x$ be the $K$-component of $x$. If $\mathrm{diam}_K(F_x)>N$, choose $x_0,y_0\in F_x$ at $K $-graph distance greater than $N$ and use the first tower alternative in
the construction below. If $\mathrm{diam}_K(F_x)\leq N$, then $F_x$ is
finite, since the $K$-graph has uniformly finite degree. Moreover $y\notin
F_x$: otherwise a shortest $K$-path from $x$ to $y$ would have length at
most $N$ and give $\eta\in H_N$ with the same source and range as $\gamma$,
and freeness would force $\eta=\gamma$. Use the second tower alternative
with $x_0=x$, $F=F_x$, constant weight $c\equiv1$, and the already chosen $y$. In either case the construction produces an arrow $\gamma^{\prime }$ and $f $ with

$$
f(s(\gamma^{\prime }))=1,\qquad f(r(\gamma^{\prime }))=0,\qquad
\sup_{\eta\in K}|f(r(\eta))-f(s(\eta))|\leq\frac1N.
$$

Applying this with $K=K_n$ and $N=n$ proves {eq}`eq-nrl-diagonal-slow-functions-values` and {eq}`eq-nrl-diagonal-slow-functions-variation` under (1).

Assume now that (2) holds, and fix a unit $x$ with trivial isotropy and
infinite orbit $\mathcal{O}:=Gx$. Fix a symmetric compact $K\supseteq X$ and
$N\geq1$. The undirected $K$-graph on $\mathcal{O} $ has uniformly finite
degree, because $K$ is covered by finitely many open bisections. Every point
of $\mathcal{O}$ has trivial isotropy, and hence there is at most one arrow
between two prescribed points of $\mathcal{O}$.

If a $K$-component contains points $x_0$ and $y$ at graph distance greater
than $N$, put

$$
F:=\{v\in\mathcal{O}:d_K(x_0,v)\leq N\},\qquad c(v):=\left(1-\frac{d_K(x_0,v)}{N}\right)_+.
$$

Then $F$ is finite, and if $c(v)>0$ and $\eta\in K$ has source $v$, then $r(\eta)\in F$ and

$$
|c(r(\eta))-c(v)|\leq\frac1N.
$$ (eq-nrl-free-orbit-tower-weights)

If instead every $K$-component has diameter at most $N$, let $F$ be the $K$-component of $x$. It is finite, so choose $y\in\mathcal{O}\setminus F$, put
$x_0:=x$, and set $c(v):=1$ for $v\in F$. Every $K$-arrow with source in $F$
then has range in $F$, and the analogue of {eq}`eq-nrl-free-orbit-tower-weights` holds with right-hand side zero.

For $v\in F$, let $\alpha_v$ be the unique arrow from $x_0$ to $v$, and
choose an open bisection $S_v$ containing $\alpha_v$. After restriction over
a common neighbourhood $U$ of $x_0$, these bisections induce partial
homeomorphisms

$$
\theta_v:U\longrightarrow X
$$

whose images are pairwise disjoint and avoid $y$. We may shrink $U$ so that
this tower is compatible with the relevant arrows in $K$. Indeed, for $v\in
F $ with $c(v)>0$, the set $K\cap s^{-1}(v)$ is finite. If $\eta\in K\cap
s^{-1}(v)$ and $w=r(\eta)$, uniqueness gives $\eta=\alpha_w\alpha_v^{-1}$.
Choose an open bisection

$$
\eta\in T_\eta\subseteq S_wS_v^{-1}.
$$

The compact set

$$
K\setminus\bigcup_{\eta\in K\cap s^{-1}(v)}T_\eta
$$

has source disjoint from $v$. Hence there is a neighbourhood $V_v$ of $v$
such that every $K$-arrow with source in $V_v$ belongs to one of the $T_\eta$. Shrinking $U$ for the finitely many positive-weight levels, we may assume $\theta_v(U)\subseteq V_v$. Thus a $K$-arrow with source $\theta_v(t)$ at a
positive-weight level has range $\theta_w(t)$ with

$$
|c(w)-c(v)|\leq\frac1N.
$$

By symmetry, the same holds when the range lies at a positive-weight level.

Choose $h\in C_c(U,[0,1])$ with $h(x_0)=1$, define

$$
f(\theta_v(t)):=c(v)h(t)\qquad(v\in F,\ t\in U),
$$

and put $f=0$ off the tower levels. Then $f$ is continuous, $f(x_0)=1$, $f(y)=0$, and

$$
\sup_{\eta\in K}|f(r(\eta))-f(s(\eta))|\leq\frac1N.
$$

There is an arrow $\gamma$ from $x_0$ to $y$. Applying the construction to $K=K_n$ and $N=n$ proves {eq}`eq-nrl-diagonal-slow-functions-values` and {eq}`eq-nrl-diagonal-slow-functions-variation` under (2).

Let $L\rightarrow G$ be the Fell line bundle associated with $\Sigma$. For $a\in C_c(G,L)$,

$$
[f_n,a](\gamma)= \bigl(f_n(r(\gamma))-f_n(s(\gamma))\bigr)a(\gamma).
$$

A finite decomposition into sections supported on open bisections, followed
by density, shows from {eq}`eq-nrl-diagonal-slow-functions-variation` that $\Vert[f_n,a]\Vert\longrightarrow0$ for every $a\in C_r^{\ast}(G;\Sigma)$.

Finally, suppose that $C(X)$ is a masa in $C_r^{\ast}(G;\Sigma)$. Then the
centre is contained in $C(X)$, and a central element of $C(X)$ is constant
along every $G$-orbit: commute it with a section supported on a bisection
containing a prescribed arrow. Thus every central $z$ takes the same value
at $s(\gamma _{n})$ and $r(\gamma _{n})$. In view of {eq}`eq-nrl-diagonal-slow-functions-values`,

$$
\Vert f_{n}-z\Vert \geq \max \{|1-z(s(\gamma _{n}))|,|z(r(\gamma
_{n}))|\}\geq \frac{1}{2},
$$

which proves {eq}`eq-nrl-slow-functions-nontrivial`.
:::

(sec-nrl-diagonal-ape-and-outer-derivations)=
### Diagonal APE and outer derivations

We use a relative form of the Akemann–Pedersen–Elliott (APE) property from
Section 8 of {cite}`LupiniDerivationLength2026v3`. A subset $Y\subseteq (0,1)^{\mathbb{N}}$ is *well-separated* if there is a $\theta >0$ such that

$$
\Vert \boldsymbol{t}-\boldsymbol{s}\Vert _{\infty }\geq \theta
$$

for all distinct $\boldsymbol{t},\boldsymbol{s}\in Y$.

:::{prf:definition}
:label: def-nrl-diagonal-ape

Let $A$ be a separable unital C*-algebra, let $B\subseteq A$ be a masa, and let $\boldsymbol{c}=(c_{j})$ be dense in $\mathrm{Ball}(A)$. A sequence $\boldsymbol{x}=(x_{n})$ in $B_{+}$ is a *diagonal APE sequence for $\boldsymbol{c}$* if

$$
\sum_{n=1}^{N}x_{n}\leq 1\quad (N\in \mathbb{N}),\qquad \sum_{n}\Vert
\lbrack x_{n},c_{j}]\Vert <\infty \quad (j\in \mathbb{N}),
$$ (eq-nrl-diagonal-ape-summability)

and, upon setting

$$
x_{\boldsymbol{t}}:=\sum_{n}t_{n}x_{n}\in B^{\ast\ast},\qquad \alpha _{\boldsymbol{t}}:=\mathrm{Ad}(\mathrm{exp}(ix_{\boldsymbol{t}}))|_{A}\quad (\boldsymbol{t}\in (0,1)^{\mathbb{N}}),
$$

where the sum converges in the strong operator topology, every uncountable
well-separated $Y\subseteq (0,1)^{\mathbb{N}}$ contains $\boldsymbol{t},\boldsymbol{s}$ such that

$$
\alpha _{\boldsymbol{t}}\alpha _{\boldsymbol{s}}^{-1}\notin \mathrm{Inn}(A|B).
$$

The pair $(A,B)$ has the *diagonal APE property* if for every dense
sequence $\boldsymbol{c}$ in $\mathrm{Ball}(A)$ there is a diagonal APE
sequence for $\boldsymbol{c}$.
:::

The next lemma justifies the definition and records the relative coset
calculation used below.

:::{prf:lemma}
:label: lem-nrl-diagonal-ape-family

Let $A$ be a separable unital C*-algebra,
let $B\subseteq A$ be a masa, let $\boldsymbol{c}=(c_j)$ be dense in $\mathrm{Ball}(A)$, and let $(x_n)\subseteq B_+$ satisfy {eq}`eq-nrl-diagonal-ape-summability`. Then the following assertions hold.

1. For every $\boldsymbol{t}\in(0,1)^{\mathbb{N}}$, the formula in
   {prf:ref}`def-nrl-diagonal-ape` defines an element $\alpha_{\boldsymbol{t}}\in\mathrm{Aut}^{B}(A)$. The map

   $$
   (0,1)^{\mathbb{N}}\longrightarrow\mathrm{Aut}^{B}(A),\qquad \boldsymbol{t}\longmapsto\alpha_{\boldsymbol{t}},
   $$

   is continuous for the product and point-norm topologies.
2. For $\boldsymbol{t},\boldsymbol{s}\in (0,1)^{\mathbb{N}}$,

   $$
   \alpha _{\boldsymbol{t}}\alpha _{\boldsymbol{s}}^{-1}=\mathrm{Ad}(\mathrm{exp} \left( ix_{\boldsymbol{t}-\boldsymbol{s}}\right) )|_{A},\qquad x_{\boldsymbol{t}-\boldsymbol{s}}=\sum_{n}(t_{n}-s_{n})x_{n}\text{,}
   $$ (eq-nrl-diagonal-ape-difference)

   where the sum converges in the strong operator topology. If $\boldsymbol{t}-\boldsymbol{s}\in c_{0}$, then the series on the right converges in norm to
   an element of $B_{\mathrm{sa}}$, and hence the automorphism in {eq}`eq-nrl-diagonal-ape-difference` belongs to $\mathrm{Inn}^{B}(A)\subseteq
   \mathrm{Inn}(A|B)$.
3. The automorphism in {eq}`eq-nrl-diagonal-ape-difference` belongs to $\mathrm{Inn}(A|B)$ if and only if it is implemented by a unitary in $B$.
   Equivalently, this holds if and only if

   $$
   \mathrm{exp}(ix_{\boldsymbol{t}-\boldsymbol{s}})=vz
   $$ (eq-nrl-diagonal-ape-central-coset)

   for some $v\in U(B)$ and $z\in U(Z(A^{\ast\ast}))$.
:::

:::{prf:proof}
The strong sums exist because the $x_n$ are positive and their partial sums
are bounded by $1$. For every $c_j$, the series

$$
\sum_nt_n[x_n,c_j]
$$

converges absolutely in norm, uniformly in $\boldsymbol{t}$. By density and
uniform boundedness, $\mathrm{ad}(ix_{\boldsymbol{t}})$ maps $A$ into $A$
and is a bounded $\ast$-derivation. Its exponential is $\mathrm{Ad}(\mathrm{exp}(ix_{\boldsymbol{t}}))|_A$, and it fixes $B$ pointwise. The same
estimates, first on the dense sequence and then on all of $A$, show
continuity in $\boldsymbol{t}$. Since all the strong sums belong to the
abelian von Neumann algebra $B^{\ast\ast}$, their exponentials commute,
which gives {eq}`eq-nrl-diagonal-ape-difference`. Moreover, since $-1<t_n-s_n<1 $ and $\sum_nx_n\leq1$ strongly in $B^{\ast\ast}$,

$$
-1\leq x_{\boldsymbol{t}-\boldsymbol{s}}\leq1, \qquad \Vert x_{\boldsymbol{t}-\boldsymbol{s}}\Vert\leq1.
$$

If $(r_n)\in c_0$ is real, then, using commutativity and positivity,

$$
\left\Vert\sum_{n=p}^q r_nx_n\right\Vert \leq\sup_{n\geq
p}|r_n|\left\Vert\sum_{n=p}^q x_n\right\Vert \leq\sup_{n\geq p}|r_n|.
$$

Thus $\sum_nr_nx_n$ converges in norm in $B$; this proves (2).

Finally, the automorphism in {eq}`eq-nrl-diagonal-ape-difference` fixes $B$
pointwise. If it is implemented by a unitary $u\in U(A)$, then $u$ commutes
with $B$, and maximal abelianness gives $u\in U(B)$. Two unitaries in $A^{\ast\ast} $ implement the same automorphism of $A$ precisely when their
quotient belongs to $U(A^{\prime}\cap A^{\ast\ast})=U(Z(A^{\ast\ast}))$.
This proves (3).
:::

We shall use two concrete ways of verifying the separation clause in
{prf:ref}`def-nrl-diagonal-ape`.

:::{prf:lemma}
:label: lem-nrl-diagonal-ape-separation

Let $A$ be a separable unital
C*-algebra, let $B\subseteq A$ be a masa, let $\boldsymbol{c}=(c_j)$ be
dense in $\mathrm{Ball}(A)$, and let $(x_n)\subseteq B_+$ satisfy {eq}`eq-nrl-diagonal-ape-summability`.

1. Suppose that the $x_n$ are pairwise orthogonal and that there are an
   irreducible representation $\pi$ of $A$ and an $\varepsilon>0$ such that

   $$
   \Vert\pi(x_n)\Vert\geq\varepsilon\qquad(n\in\mathbb{N}).
   $$ (eq-nrl-diagonal-ape-common-fiber)

   Then $(x_n)$ is a diagonal APE sequence for $\boldsymbol{c}$.
2. Suppose that there are irreducible representations $\pi_n$ of $A$ and
   an $\varepsilon>0$ such that

   $$
   \begin{aligned}
   \pi_n(x_m)&=0 & &(m\neq n),
   \end{aligned}
   $$ (eq-nrl-diagonal-ape-disjoint-fibers)

   $$
   \begin{aligned}
   \inf_{r\in\mathbb{R}}\Vert\pi_n(x_n-r1)\Vert&\geq\varepsilon & &(n\in\mathbb{N}).
   \end{aligned}
   $$ (eq-nrl-diagonal-ape-fiber-separation)

   Then $(x_n)$ is a diagonal APE sequence for $\boldsymbol{c}$.
:::

:::{prf:proof}
Let $Y\subseteq(0,1)^{\mathbb{N}}$ be an uncountable $\theta$-separated set,
and put $\eta:=\theta/2$. Suppose first that {eq}`eq-nrl-diagonal-ape-common-fiber` holds and, towards a contradiction, that
all the automorphisms associated with pairs of points of $Y$ are relatively
inner. Fix $\boldsymbol{s}\in Y$. For every $\boldsymbol{t}\in Y$, {prf:ref}`lem-nrl-diagonal-ape-family`(3) gives

$$
\mathrm{exp}(ix_{\boldsymbol{t}-\boldsymbol{s}})=v_{\boldsymbol{t}}z_{\boldsymbol{t}}
$$

with $v_{\boldsymbol{t}}\in U(B)$ and $z_{\boldsymbol{t}}\in
U(Z(A^{\ast\ast}))$. Let $\widetilde\pi$ be the normal extension of $\pi$.
Irreducibility makes $\widetilde\pi(z_{\boldsymbol{t}})$ scalar. Since $\Vert x_{\boldsymbol{t}-\boldsymbol{s}}\Vert\leq1$, the principal logarithm
therefore gives

$$
\widetilde\pi(x_{\boldsymbol{t}-\boldsymbol{s}}) =-i\mathrm{Log}\bigl(\widetilde\pi(v_{\boldsymbol{t}}z_{\boldsymbol{t}}) \bigr)\in\pi(A).
$$

For distinct $\boldsymbol{t},\boldsymbol{t}^{\prime }\in Y$, choose $m$ with
$|t_m-t^{\prime }_m|>\eta$. Pairwise orthogonality gives

$$
(x_{\boldsymbol{t}-\boldsymbol{t}^{\prime }})x_m =(t_m-t^{\prime }_m)x_m^2,
$$

and hence

$$
\Vert\widetilde\pi(x_{\boldsymbol{t}-\boldsymbol{s}}) -\widetilde\pi(x_{\boldsymbol{t}^{\prime }-\boldsymbol{s}})\Vert
>\eta\Vert\pi(x_m)\Vert\geq\eta\varepsilon.
$$

This gives an uncountable separated subset of the separable algebra $\pi(A)$, a contradiction.

Suppose now that {eq}`eq-nrl-diagonal-ape-disjoint-fibers` and {eq}`eq-nrl-diagonal-ape-fiber-separation` hold. Suppose, towards a
contradiction, that all the automorphisms associated with pairs of points of
$Y$ are relatively inner. Fix $\boldsymbol{s}\in Y$ and choose $v_{\boldsymbol{t}}\in U(B)$ implementing $\alpha_{\boldsymbol{t}}\alpha_{\boldsymbol{s}}^{-1}$ for each $\boldsymbol{t}\in Y$. For distinct $\boldsymbol{t},\boldsymbol{t}^{\prime }\in Y$, choose $m$ with $|t_m-t^{\prime }_m|>\eta$. Equation {eq}`eq-nrl-diagonal-ape-central-coset`,
followed by the normal extension of $\pi_m$, gives a scalar $\mu\in\mathbb{T}
$ such that

$$
\pi_m(v_{\boldsymbol{t}}v_{\boldsymbol{t}^{\prime }}^{\ast}) =\mu\mathrm{exp}\bigl(i(t_m-t^{\prime }_m)\pi_m(x_m)\bigr).
$$

For a self-adjoint operator $T$, $\mathrm{diam}(\mathrm{sp}(T))=2\inf_{r\in\mathbb{R}}\Vert T-r1\Vert$. As $0\leq\pi_m(x_m)\leq1$ and $|t_m-t^{\prime
}_m|<1$, the spectral mapping theorem and the elementary chord estimate on
an arc of length less than $\pi$ give

$$
\inf_{\lambda\in\mathbb{C}} \left\Vert\mathrm{exp}\bigl(i(t_m-t^{\prime
}_m)\pi_m(x_m)\bigr)-\lambda1\right\Vert \geq\sin(\eta\varepsilon).
$$

Consequently,

$$
\Vert v_{\boldsymbol{t}}-v_{\boldsymbol{t}^{\prime }}\Vert
\geq\sin(\eta\varepsilon).
$$

This is an uncountable separated subset of the separable algebra $B$, again
a contradiction.
:::

The following is the diagonal counterpart of the APE lifting argument in
Lemma 8.10 of {cite}`LupiniDerivationLength2026v3`.

:::{prf:lemma}
:label: lem-nrl-diagonal-ape-lifting

Let $(A,B)$ be a Cartan pair satisfying the
conclusions of {prf:ref}`lem-nrl-inner-exact-diagonal-ideals`, let $I\triangleleft A$ be a proper ideal, and let $q:A\rightarrow A/I$ be the
quotient map. If $(A/I,q(B))$ has the diagonal APE property, then so does $(A,B)$.
:::

:::{prf:proof}
Fix a dense sequence $(c_j)$ in $\mathrm{Ball}(A)$. The sequence $(q(c_j))$
is dense in $\mathrm{Ball}(A/I)$ because closed ideals of C*-algebras are
proximinal, so quotient maps send closed unit balls onto closed unit balls.
Let $(b_n)$ be a diagonal APE sequence for $(q(c_j))$ in $q(B)$. Apply {prf:ref}`lem-nrl-inner-exact-diagonal-ideals`(4), with summable positive error
bounds, to obtain $x_n\in B_+$ such that

$$
q(x_n)=b_n,\qquad \sum_{n=1}^Nx_n\leq1,\qquad \sum_n\Vert[x_n,c_j]\Vert<\infty
$$

for every $j$. For $\boldsymbol{t}\in(0,1)^{\mathbb{N}}$ and $N\in\mathbb{N}$, put

$$
u_N(\boldsymbol{t})= \mathrm{exp}\left(i\sum_{n\leq N}t_nx_n\right)\in U(B).
$$

Every $\mathrm{Ad}(u_N(\boldsymbol{t}))$ preserves $I$, and its pointwise
limit is the automorphism $\alpha_{\boldsymbol{t}}$ associated with $(x_n)$.
The same statement for $u_N(\boldsymbol{t})^{\ast}$ shows that $\alpha_{\boldsymbol{t}}(I)=I$. Moreover,

$$
q(u_N(\boldsymbol{t}))= \mathrm{exp}\left(i\sum_{n\leq N}t_nb_n\right),
$$

so applying $q$ before taking pointwise limits shows that the automorphism
induced by $\alpha_{\boldsymbol{t}}$ on $A/I$ is precisely the automorphism $\beta_{\boldsymbol{t}}$ associated with $(b_n)$. If an automorphism
associated with a difference of two parameters were in $\mathrm{Inn}(A|B)$,
{prf:ref}`lem-nrl-diagonal-ape-family`(3) would give an implementing unitary in
$B$; its image under $q$ would implement the corresponding quotient
automorphism. Thus the APE separation property in the quotient implies the
same property upstairs.
:::

The point of the diagonal APE property is the following
descriptive-set-theoretic obstruction. It is the relative version of the APE
argument in Section 8 of {cite}`LupiniDerivationLength2026v3`. Recall that an
equivalence relation $F$ on a Polish space $Y$ is $c_{0}$-*orthogonal*
if for every Borel map

$$
f:(0,1)^{\mathbb{N}}\longrightarrow Y
$$

which sends $c_{0}$-equivalent parameters to $F$-equivalent points, there is
an uncountable well-separated set $S\subseteq \left( 0,1\right) ^{\mathbb{N}} $ such that $f\left( S\right) $ is contained in a single $F$-class; see
Section 3 of {cite}`LupiniDerivationLength2026v3`. We write $E_{0}$ for tail
equivalence on $2^{\mathbb{N}}$ and $E_{0}^{\mathbb{N}}$ for its countable
product. Given a Polish subgroup $N$ of a Polish group $G$, we let $E_{N}^{G} $ be the coset relation of $N$ in $G$. In particular, for
automorphisms $\alpha ,\beta $ of $A$ fixing $B$,

$$
\begin{aligned}
\alpha E_{\mathrm{Inn}\left( A|B\right) }^{\mathrm{Aut}\left( A|B\right)
}\beta \quad &\Longleftrightarrow &\quad \beta ^{-1}\alpha \in \mathrm{Inn}\left( A|B\right) \\
\quad &\Longleftrightarrow &\quad \beta ^{-1}\alpha \in \mathrm{Inn}\left(
A\right) \\
\quad &\Longleftrightarrow &\quad \alpha E_{\mathrm{Inn}\left( A\right) }^{\mathrm{Aut}\left( A\right) }\beta \text{.}
\end{aligned}
$$

:::{prf:proposition}
:label: prop-nrl-diagonal-ape-complexity

Let $A$ be a separable unital
C*-algebra and let $B\subseteq A$ be a masa. If $(A,B)$ has the diagonal APE
property, then

$$
E_{0}^{\mathbb{N}}\leq_{\mathrm{B}}E_{\mathrm{Inn}(A|B)}^{\mathrm{Aut}(A|B)}\qquad\hbox{and}\qquad E_{0}^{\mathbb{N}}\leq_{\mathrm{B}} E_{\mathrm{Inn}^{B}(A)}^{\mathrm{Aut}^{B}(A)}.
$$

where $\leq_{\mathrm{B}}$ denotes Borel reducibility. Moreover, on the
Polish space

$$
2\mathrm{Ball}\bigl(\mathrm{aut}(A|B)\bigr) =\{\delta\in\mathrm{aut}(A|B):\Vert\delta\Vert\leq2\}
$$

with the point-norm topology, let

$$
\delta\mathrel{E_{\mathrm{inn}(A|B)}}\eta \quad\Longleftrightarrow\quad
\delta-\eta\in\mathrm{inn}(A|B).
$$

Then

$$
E_0^{\mathbb{N}}\leq_{\mathrm{B}}E_{\mathrm{inn}(A|B)}.
$$

Consequently, neither $\mathrm{Inn}^{B}(A)$ nor $\mathrm{Inn}(A|B)$ is $\boldsymbol{\Sigma }_{3}^{0}$ in its corresponding point-norm automorphism
group, and

$$
\ell _{\mathrm{Aut}}^{B}(A)\geq1,\qquad \ell _{\mathrm{Aut}}(A|B)\geq 1.
$$ (eq-nrl-diagonal-ape-length-lower-bound)
:::

:::{prf:proof}
Choose a diagonal APE sequence and consider the continuous map $\boldsymbol{t}\mapsto\alpha_{\boldsymbol{t}}$ from {prf:ref}`lem-nrl-diagonal-ape-family`.
Part (2) of that lemma shows that $\boldsymbol{t}-\boldsymbol{s}\in c_0$
implies

$$
\alpha_{\boldsymbol{t}}\alpha_{\boldsymbol{s}}^{-1}\in \mathrm{Inn}^{B}(A)\subseteq\mathrm{Inn}(A|B),
$$

whereas the defining separation property supplies, in every uncountable
well-separated set of parameters, a pair whose difference is not even in $\mathrm{Inn}(A|B)$. Thus the map witnesses failure of $c_0$-orthogonality
for both coset relations. The consequence of Shani's Dichotomy Theorem
recorded in Corollary 3.3 of {cite}`LupiniDerivationLength2026v3` gives both
displayed automorphism reductions.

For the derivation assertion, put

$$
\delta_{\boldsymbol{t}}:=\mathrm{ad}(ix_{\boldsymbol{t}})|_A.
$$

The estimates in the proof of {prf:ref}`lem-nrl-diagonal-ape-family` show that $\Vert\delta_{\boldsymbol{t}}\Vert\leq2$ and that $\boldsymbol{t}\mapsto\delta_{\boldsymbol{t}}$ is point-norm continuous. If $\boldsymbol{t}-\boldsymbol{s}\in c_0$, then $x_{\boldsymbol{t}-\boldsymbol{s}}\in B_{\mathrm{sa}}$ and hence $\delta_{\boldsymbol{t}}-\delta_{\boldsymbol{s}}\in\mathrm{inn}(A|B)$. Conversely, suppose

$$
\delta_{\boldsymbol{t}}-\delta_{\boldsymbol{s}}=\mathrm{ad}(ib) \qquad(b\in
B_{\mathrm{sa}}).
$$

Then $x_{\boldsymbol{t}-\boldsymbol{s}}-b$ is central in $A^{\ast\ast}$, and
so

$$
\mathrm{Ad}\bigl(e^{ix_{\boldsymbol{t}-\boldsymbol{s}}}\bigr)|_A =\mathrm{Ad}(e^{ib})\in\mathrm{Inn}^{B}(A),
$$

contrary to the APE separation clause for a suitable pair in every
uncountable well-separated set. Thus the derivation relation is not $c_0$-orthogonal, and the same dichotomy gives the third reduction.

Finally, $E_0^{\mathbb{N}}$ has exact potential complexity $\boldsymbol{\Pi}_3^0$ (Proposition 4.14 of {cite}`Lupini2024Heart`); see also Lemma 5.7 of {cite}`LupiniJEMS2026`. The coset relation of a $\boldsymbol{\Sigma}_3^0$ Polish subgroup of an arbitrary Polish group is
potentially $\boldsymbol{\Sigma}_3^0$
(Amended Theorem 3.3 of {cite}`LupiniErratum2026`).
The two automorphism kernels are therefore not
$\boldsymbol{\Sigma}_3^0$. Since every phantom length below $1$ has
denominator in $\boldsymbol{\Sigma}_3^0$, this proves
{eq}`eq-nrl-diagonal-ape-length-lower-bound`. The same obstruction also
excludes the lower fractional value $3/2-\varepsilon$ for both relative
automorphism lengths: an exact value $3/2-\varepsilon$ puts the denominator
in $\Gamma_{3/2-\varepsilon}\setminus\Gamma_1
=\boldsymbol{\Sigma}_3^0\setminus\boldsymbol{\Pi}_3^0$, in particular in
$\boldsymbol{\Sigma}_3^0$.
:::

:::{prf:lemma} The bounded real-cocycle dictionary
:label: lem-nrl-bounded-real-cocycle-dictionary

Let $(A,D)=(C_r^*(G;\Sigma),C(X)) $ be the Weyl realisation of a separable unital Cartan pair.
Write

$$
Z_b^1(G;\mathbb{R})=\{c\in C_b(G,\mathbb{R}):
c(\gamma\eta)=c(\gamma)+c(\eta)\},\qquad \partial b=b\circ r-b\circ s.
$$

Multiplication by $ic$ on the equivariant convolution algebra defines a
bounded $*$-derivation $\delta_c$ of $A$, and

$$
\|c\|_\infty\leq\|\delta_c\|\leq2\|c\|_\infty.
$$

The map $c\mapsto\delta_c$ is a real-linear bijection from $Z_b^1(G;\mathbb{R})$ onto $\mathrm{aut}(A|D)$, and it sends $\partial C(X,\mathbb{R})$ onto $\mathrm{inn}(A|D)$. Consequently, $\mathrm{inn}(A|D)$ is norm closed if and
only if $\partial C(X,\mathbb{R})$ is uniformly closed in $Z_b^1(G;\mathbb{R})$.
:::

:::{prf:proof}
In the regular representation associated with $x\in X$, the diagonal
operator whose value at $\gamma\in G_x$ is $c(\gamma)$ has norm at most $\|c\|_\infty$. Its commutator with a convolution operator has coefficient $c(\gamma)-c(\eta)=c(\gamma\eta^{-1})$. This proves the upper estimate and
the existence of $\delta_c$ on the reduced algebra. For the lower estimate,
choose a norm-one section supported in a trivializing open bisection and
having coefficient of modulus one at a prescribed arrow. The coefficient map
on the reduced algebra is contractive, so evaluating $\delta_c$ on this
section proves the lower estimate. The formula on the convolution algebra
proves the derivation identity and shows that $\delta_c$ vanishes on $D$.

For surjectivity, let $\delta\in\mathrm{aut}(A|D)$. {prf:ref}`lem-nrl-bounded-inner-derivation-approximation` and {prf:ref}`lem-nrl-expected-derivation-approximation` give real functions $b_n\in C(X,\mathbb{R})$, uniformly bounded in norm, such that $\mathrm{ad}(ib_n)\to\delta$ pointwise on $A$. Put $c_n=\partial b_n$. On every compact
set $K\subseteq G$, the functions $c_n$ are uniformly Cauchy. Indeed, cover $K$ by finitely many trivializing bisections, and choose compactly supported
sections on these bisections whose coefficient moduli are bounded below on
the corresponding parts of $K$. The coefficient of $\mathrm{ad}(ib_n)(f)-\mathrm{ad}(ib_m)(f)$ is $i(c_n-c_m)f$; contractivity of the coefficient map
and pointwise norm convergence on each of these finitely many sections give
the claim. Thus $c_n$ converges uniformly on compact sets to a bounded
continuous real cocycle $c$. The coefficient formula now gives $\delta=\delta_c$ on compactly supported bisection sections, hence on $A$.
Finally, $\delta_{\partial b}=\mathrm{ad}(ib)$. If a bounded inner
derivation vanishes on the masa $D$, its self-adjoint implementer commutes
with $D$ and therefore lies in $D$. The norm comparison proves the last
assertion.
:::

:::{prf:lemma} Monotone approximation of a bounded cocycle
:label: lem-nrl-monotone-bounded-cocycle-approximation

Let $G$ be a
second-countable locally compact Hausdorff étale groupoid with compact
unit space $X$, and let $c\in Z_b^1(G;\mathbb{R})$ satisfy $\|c\|_\infty\leq1 $. There are $q_n\in C(X,[0,1])$ such that $q_n\leq
q_{n+1} $ and, for an increasing compact exhaustion $(K_n)$ of $G$,

$$
\|\partial q_n-c\|_{K_n}<2^{-n}.
$$

In particular,

$$
\sum_n\|\partial(q_{n+1}-q_n)\|_K<\infty \qquad\text{for every compact }K\subseteq G.
$$
:::

:::{prf:proof}
Define

$$
p(x)=\sup\{c(\gamma):r(\gamma)=x\}.
$$

The unit arrows give $p\geq0$, and $\|c\|_\infty\leq1$ gives $p\leq1$. The
range map is open, so $p$ is lower semicontinuous. Left multiplication by an
arrow $\eta$ is a bijection from the range fibre over $s(\eta)$ onto the
range fibre over $r(\eta)$. The cocycle identity therefore gives

$$
p(r(\eta))=c(\eta)+p(s(\eta)).
$$

Because $X$ is compact metrizable, there are continuous functions $h_j:X\to[0,1]$ increasing pointwise to $p$. For each compact $K\subseteq G$, the
functions $\partial h_j|_K$ converge pointwise to $c|_K$ and are uniformly
bounded. The Riesz representation theorem and dominated convergence show
that this convergence is weak convergence in $C(K,\mathbb{R})$.

Choose $(K_n)$ increasing with interiors covering $G$. Applying Mazur's
lemma successively in $C(K_n,\mathbb{R})$, choose $q_n$ to be a finite
convex combination of the $h_j$, with all indices in the $n$th combination
larger than every index used previously, such that $\|\partial
q_n-c\|_{K_n}<2^{-n}$. Successive supports and monotonicity of $h_j$ imply $q_n\leq q_{n+1}$; they also imply $q_n\to p$ pointwise. For fixed $K\subseteq K_N$ and $n\geq N$, we have

$$
\|\partial(q_{n+1}-q_n)\|_K \leq2^{-n-1}+2^{-n},
$$

which proves summability.
:::

:::{prf:lemma} Separation from a bounded image
:label: lem-nrl-bounded-image-separation

Let $T:E\to F$ be a bounded linear map between real Banach spaces.
If $T$ is not surjective, there is $c\in\mathrm{Ball}(F)$ such that

$$
\mathrm{dist}\bigl(c,T(\mathrm{Ball}(E))\bigr)>0.
$$
:::

:::{prf:proof}
Suppose instead that
$\mathrm{Ball}(F)\subseteq\overline{T(\mathrm{Ball}(E))}$.
Given $f\in F$, put $r_0=f$. Inductively, if $r_n\ne0$, choose
$e_n\in E$ with

$$
\|e_n\|\leq\|r_n\|,\qquad
\|r_n-T(e_n)\|\leq\tfrac12\|r_n\|,
$$

and set $r_{n+1}=r_n-T(e_n)$. If a residual is zero, take all subsequent
$e_n$ and residuals to be zero. Then
$\|r_n\|\leq2^{-n}\|f\|$ and $\sum_n\|e_n\|\leq2\|f\|$.
Completeness of $E$ and continuity of $T$ give
$T(\sum_n e_n)=f$. Thus $T$ is surjective, a contradiction.
:::

:::{prf:proposition} Relative outer derivations give diagonal APE
:label: prop-nrl-relative-outer-diagonal-ape

Let $(A,D)$ be a separable
unital Cartan pair. If $\mathrm{out}(A|D)\ne0$, then $(A,D)$ has the
diagonal APE property. Moreover, $\mathrm{aut}(A|D)$ contains an
isomorphic real Banach-space copy of $\ell^\infty(\mathbb{N},\mathbb{R})$.
No exactness or residual topological principality hypothesis is required.
:::

:::{prf:proof}
Put $X=G^{(0)}$. The space $Z_b^1(G;\mathbb{R})$ is a real Banach
space for the supremum norm: a uniform limit of bounded continuous
cocycles is again a bounded continuous cocycle. By {prf:ref}`lem-nrl-bounded-real-cocycle-dictionary`, the bounded linear map

$$
\partial:C(X,\mathbb{R})\longrightarrow Z_b^1(G;\mathbb{R})
$$

is not surjective. {prf:ref}`lem-nrl-bounded-image-separation` supplies
$c\in Z_b^1(G;\mathbb{R})$ with $\|c\|_\infty\leq1$ and

$$
d=\mathrm{dist}_{\|\cdot\|_\infty}
\bigl(c,\partial(\mathrm{Ball}(C(X,\mathbb{R})))\bigr)>0.
$$

Let $(q_n)$ be supplied by {prf:ref}`lem-nrl-monotone-bounded-cocycle-approximation`. Since $0\leq q_n\leq1$,
every $q_n$ belongs to this unit ball, and hence
$\|c-\partial q_n\|_\infty\geq d$. For every $n$, choose $\gamma\in G$ with $|c(\gamma)-\partial q_n(\gamma)|>3d/4$. Pointwise
convergence $\partial q_m(\gamma)\to c(\gamma)$ then gives some $m>n$ such
that $|\partial(q_m-q_n)(\gamma)|>d/2$. Repeating this choice recursively,
we obtain

$$
n_1<m_1<n_2<m_2<\cdots, \qquad y_k=q_{m_k}-q_{n_k}\in D_+,
$$

and arrows $\gamma_k$ such that

$$
|\partial y_k(\gamma_k)|>d/2.
$$

These are disjoint blocks of the positive increments of $(q_n)$, so every
finite partial sum of the $y_k$ is at most $1$. Moreover,

$$
\sum_k\|\partial y_k\|_K<\infty \qquad(K\subseteq G\text{ compact}).
$$ (eq-nrl-uniform-cocycle-compact-summability)

Fix an arbitrary dense sequence $(a_j)$ in $\mathrm{Ball}(A)$. For a section
$f$ supported in a compact subset of an open bisection,

$$
\|[y_k,f]\|\leq\|\partial y_k\|_{\mathrm{supp}(f)}\|f\|.
$$

It follows from {eq}`eq-nrl-uniform-cocycle-compact-summability` that these
commutators tend to zero. Finite sums of such sections are dense in $A$, and
$\|y_k\|\leq1$, so $\|[y_k,a]\|\to0$ for every $a\in A$. Pass to a
subsequence so that

$$
\|[y_k,a_j]\|\leq2^{-k}\qquad(j\leq k).
$$

Relabel this subsequence and the corresponding arrows. This gives the
required commutator summability for every $a_j$.

We use the following elementary form of Rosenthal's disjointness lemma: for
a bounded sequence $(f_k)$ in $\ell^1_+(\mathbb{N})$ and $\eta>0$, there is
an infinite $M\subseteq\mathbb{N}$ such that

$$
\sum_{j\in M\setminus\{k\}}f_k(j)<\eta\qquad(k\in M).
$$

This is a special case of Lemma 1.1, p. 16 of {cite}`Rosenthal1970`. Here
one can see the selection directly. Partition an infinite set $S$ into
infinitely many infinite pieces. If each piece contains an index $k$ for
which the $f_k$-mass of its complement in $S$ is less than $\eta$, select
one such index from each piece. Otherwise restrict to a piece $S^{\prime }$
for which $f_k(S\setminus S^{\prime })\geq\eta$ for every $k\in S^{\prime }$
and repeat. Failure at $L$ successive stages would give an index in the last
piece with $\ell^1$-norm at least $L\eta$, contradicting the uniform bound
when $L$ is sufficiently large.

Apply this lemma to

$$
f_k(j)=|\partial y_j(\gamma_k)|.
$$

Positivity and bounded partial sums give

$$
\sum_j f_k(j) \leq\sum_j y_j(r(\gamma_k))+\sum_j y_j(s(\gamma_k))\leq2.
$$

Taking $\eta=d/4$ and restricting to the resulting infinite set, we obtain a
sequence, again denoted $(y_k)$, satisfying

$$
|\partial y_k(\gamma_k)|>d/2, \qquad \sum_{j\ne k}|\partial
y_j(\gamma_k)|<d/4.
$$ (eq-nrl-uniform-cocycle-offdiagonal)

All positivity and summability properties survive this restriction.

For $a=(a_k)\in\ell^\infty(\mathbb{N},\mathbb{R})$, define

$$
T(a)(\gamma)=\sum_k a_k\partial y_k(\gamma).
$$

The series is absolutely convergent at every arrow and uniformly convergent
on every compact set by {eq}`eq-nrl-uniform-cocycle-compact-summability`. Thus
$T(a)$ is a bounded continuous real cocycle. The same positivity estimate
gives $\|T(a)\|_\infty\leq2\|a\|_\infty$, while {eq}`eq-nrl-uniform-cocycle-offdiagonal` gives

$$
|T(a)(\gamma_k)| \geq\frac d2|a_k|-\frac d4\|a\|_\infty.
$$

Taking the supremum over $k$ proves

$$
\frac d4\|a\|_\infty\leq\|T(a)\|_\infty \leq2\|a\|_\infty.
$$ (eq-nrl-uniform-cocycle-cube-norm)

Composing $T$ with the bounded real-cocycle dictionary gives the asserted
isomorphic copy of $\ell^\infty(\mathbb{N},\mathbb{R})$ inside
$\mathrm{aut}(A|D)$.

The sequence $(y_k)$ satisfies {eq}`eq-nrl-diagonal-ape-summability`, so {prf:ref}`lem-nrl-diagonal-ape-family` defines its automorphisms $\alpha_t$ for $t\in(0,1)^{\mathbb{N}}$. On compactly supported sections, the finite sums
show that $\alpha_t\alpha_s^{-1}$ is multiplication by $\exp(iT(t-s))$. This
remains true in the limit, by {eq}`eq-nrl-uniform-cocycle-compact-summability`
and the point-norm convergence in that lemma. Since $\|t-s\|_\infty\leq1$, {eq}`eq-nrl-uniform-cocycle-cube-norm` gives $\|T(t-s)\|_\infty\leq2<\pi$. The
elementary scalar estimate $|e^{iu}-1|\geq2|u|/\pi$ for $|u|\leq\pi$ yields

$$
\|\exp(iT(t-s))-1\|_\infty \geq\frac{d}{2\pi}\|t-s\|_\infty.
$$ (eq-nrl-uniform-cocycle-phase-separation)

Let $Y\subseteq(0,1)^{\mathbb{N}}$ be uncountable and uniformly separated
for the supremum norm, say $\|t-s\|_\infty\geq\theta>0$ for distinct $t,s\in
Y$. Suppose, towards a contradiction, that every $\alpha_t\alpha_s^{-1}$ is
relatively inner. Fix $s_0\in Y$. By {prf:ref}`lem-nrl-diagonal-ape-family`(3),
for each $t\in Y$ there is $u_t\in U(D)$ implementing $\alpha_t\alpha_{s_0}^{-1}$. Its multiplier is the circle coboundary

$$
(\partial_{\mathbb{T}}u_t)(\gamma)=u_t(r(\gamma))\overline{u_t(s(\gamma))}
=\exp(iT(t-s_0)(\gamma)).
$$

Equality follows by evaluating on bisection sections at each arrow. For
distinct $t,s\in Y$, {eq}`eq-nrl-uniform-cocycle-phase-separation` now gives

$$
\frac{d\theta}{2\pi} \leq\|\partial_{\mathbb{T}}u_t-\partial_{\mathbb{T}}u_s\|_\infty
\leq2\|u_t-u_s\|_\infty.
$$

This would be an uncountable uniformly separated subset of the separable
metric space $U(C(X))$, a contradiction. Thus the separation clause of the
diagonal APE property holds. Since the dense sequence $(a_j)$ was arbitrary,
the proposition follows.
:::

:::{prf:proof}

*Proof of {prf:ref}`cor-nrl-relative-elliott-dichotomy`.* If (1) holds, $\mathrm{aut}(A|D)$ is the image of the separable real
Banach space $D_{\mathrm{sa}}$ under $d\mapsto\mathrm{ad}(id)$, so (2)
holds. {prf:ref}`prop-nrl-relative-outer-diagonal-ape` gives
(2)$\Rightarrow$(1), since $\ell^\infty$ is not separable, and
(3)$\Rightarrow$(1). {prf:ref}`thm-nrl-relative-first-dichotomy` gives
(1)$\Leftrightarrow$(5)$\Leftrightarrow$(7). The implications
(5)$\Rightarrow$(4) and (7)$\Rightarrow$(6) follow from inclusion of
pointclasses, while {prf:ref}`prop-nrl-diagonal-ape-complexity` gives
(4)$\Rightarrow$(3) and (6)$\Rightarrow$(3). This proves all the
equivalences. The lower fractional value would give a denominator in
$\Gamma_{3/2-\varepsilon}\setminus\Gamma_1
=\boldsymbol{\Sigma}^0_3\setminus\boldsymbol{\Pi}^0_3$, whereas (5) or (7)
bounds the corresponding length by $1/2$.
:::

The equivalence of (1) and (2) is a relative form of Elliott's
norm-separability theorem for derivations (Section 3 of {cite}`Elliott1977`).
The proof above also covers outer relative derivations that are norm
limits of inner derivations: separation is taken from the image of a
fixed unit ball, not from the whole space of coboundaries.

:::{prf:lemma} Nested diagonal quasicentral approximate identities
:label: lem-nrl-nested-diagonal-quasicentral-ai

Let $(A,D)$ be a separable
Cartan pair, let $L\triangleleft A$, and put

$$
J:=\langle L\cap D\rangle_A.
$$

If $h\in (L\cap D)_+$ is strictly positive for $L\cap D$, then $J$ has an
increasing quasicentral approximate identity $(e_m)$ such that

$$
e_m\in C^*(h)\subseteq J\cap D,\qquad 0\leq e_m\leq1,\qquad e_{m+1}e_m=e_m.
$$ (eq-nrl-nested-diagonal-quasicentral-ai)
:::

:::{prf:proof}
Write $L\cap D=C_0(V)$, where $V$ is an open invariant subset of the unit
space of the Weyl groupoid of $(A,D)$. The ideal $J$ is the canonical ideal
of the open reduction to $V$. Hence a functional-calculus approximate
identity of the strictly positive element $h$ is an approximate identity of $J$. Choose it in nested form, say $(u_k)\subseteq C^*(h)_+$ with $u_{k+1}u_k=u_k$.

The usual Day convexification proof of the quasicentral approximate-identity
theorem may be applied to arbitrarily far tails of $(u_k)$. At stage $m+1$
choose the finite convex combination only from indices larger than every
index used at stage $m$. Every such $u_k$ acts as the identity on $e_m$;
therefore the resulting convex combinations satisfy $e_{m+1}e_m=e_m$. They
remain in $C^*(h)\subseteq D$, and the standard diagonal selection over a
dense sequence in $A$ makes them quasicentral. This proves {eq}`eq-nrl-nested-diagonal-quasicentral-ai`.
:::

:::{prf:proposition} Visible primitive-quotient ideals force diagonal APE
:label: prop-nrl-primitive-quotient-visibility

Let $(A,D)$ be a separable unital
Cartan pair. Suppose that $P\in\mathrm{Prim}(A)$ and that $A/P$ has a
nonzero proper ideal $K$ such that

$$
K\cap q_P(D)\neq0.
$$

Then $(A,D)$ has the diagonal APE property. In particular,

$$
\ell_{\mathrm{Aut}}^D(A)\geq1, \qquad \ell_{\mathrm{Aut}}(A|D)\geq1.
$$
:::

:::{prf:proof}
Set $C=A/P$ and $q=q_P$. Choose $0\neq b\in(K\cap q(D))_+$ and a positive
lift $d\in D_+$ of $b$. If $L=q^{-1}(K)$, then $d\in L\cap D$. Write $L\cap
D=C_0(V)$ and choose a strictly positive element $h\in C_0(V)_+$. Put

$$
J:=\langle C_0(V)\rangle_A,\qquad I:=q(J).
$$

We have $J\subseteq L$, and hence $I\subseteq K$. Moreover, $I\neq0$:
otherwise $h\in P\cap D$, and strict positivity of $h$ in $C_0(V)$ would
give $C_0(V)\subseteq P$, contrary to $d\in C_0(V)$ and $q(d)=b\neq0$. Thus $I$ is a nonzero proper ideal of the primitive algebra $C$.

Apply {prf:ref}`lem-nrl-nested-diagonal-quasicentral-ai` to obtain $(e_m)$ as
in {eq}`eq-nrl-nested-diagonal-quasicentral-ai`. Its image $(q(e_m))$ is an
approximate identity of $I$. Let $\pi$ be a faithful irreducible
representation of $C$. Since $I\neq0$, irreducibility gives

$$
\pi(q(e_m))\longrightarrow1
$$

strongly. For every $a$ there is therefore a $b>a$ such that

$$
\|q(e_b-e_a)\|\geq\frac12.
$$ (eq-nrl-primitive-quotient-ai-gap)

Indeed, if this failed for some $a$, strong convergence would give $\|1-\pi(q(e_a))\|\leq1/2$. Faithfulness of $\pi$ would make $q(e_a)$
invertible in $C$, which is impossible because $q(e_a)\in I\neq C$.

Fix a dense sequence $(c_j)$ in $\mathrm{Ball}(A)$. Quasicentrality and {eq}`eq-nrl-primitive-quotient-ai-gap` allow us to choose recursively

$$
a_1<b_1<a_2<b_2<\cdots
$$

so that, for

$$
x_n:=e_{b_n}-e_{a_n}\in D_+,
$$

we have

$$
\|q(x_n)\|\geq\frac12,\qquad \|[x_n,c_j]\|\leq2^{-n}\quad(j\leq n).
$$

The nesting relation makes the $x_n$ pairwise orthogonal, and their partial
sums are bounded by $1$. The representation $\pi\circ q$ is irreducible and
satisfies

$$
\|(\pi\circ q)(x_n)\|\geq\frac12.
$$

{prf:ref}`lem-nrl-diagonal-ape-separation`(1) now shows that $(x_n)$ is a
diagonal APE sequence for $(c_j)$. Since the dense sequence was arbitrary, $(A,D)$ has the diagonal APE property. The length bounds follow from
{prf:ref}`prop-nrl-diagonal-ape-complexity`.
:::

:::{prf:lemma}
:label: lem-nrl-no-derivation

Let $A$ be a separable unital C*-algebra and let
$B\subseteq A$ be a unital abelian C*-subalgebra. Then

$$
\mathrm{aut}(A|B)=\mathrm{inn}(A|B)\quad \Longrightarrow \quad \ell _{\mathrm{Aut}}(A|B)\leq \frac{1}{2}.
$$ (eq-nrl-no-relative-derivations-half-bound)
:::

:::{prf:proof}
Put $G:=\mathrm{Aut}(A|B)$ and $N:=\mathrm{Inn}(A|B)$. If $\alpha \in G$ and
$\Vert \alpha -\mathrm{id}_{A}\Vert <1$, then $\delta :=\mathrm{Log}(\alpha
) $ is a bounded $\ast$-derivation and $\alpha =\mathrm{exp}(\delta )$ by
Theorem 8.7.7 of {cite}`Pedersen1979`. The convergent power series
defining the logarithm shows that $\delta (B)\subseteq B$. Since $B$ is
commutative, $\delta |_{B}=0$, so $\delta \in \mathrm{aut}(A|B)$ and the
hypothesis gives $\delta =\mathrm{ad}(k)$ for some $k\in i(B^{\prime }\cap
A)_{\mathrm{sa}}$. Then $\mathrm{exp}(k)$ commutes with $B$, whence $\alpha =\mathrm{Ad}(\mathrm{exp}(k))\in \mathrm{Inn}(A)\cap \mathrm{Aut}(A|B)=N$.
(When $B$ is a masa, $B^{\prime }\cap A=B$ and one may take $k\in iB_{\mathrm{sa}}$.)

Fix $0<r<1$ and put

$$
C_{r}:=\{\alpha \in G:\Vert \alpha -\mathrm{id}_{A}\Vert \leq r\}.
$$

The preceding paragraph gives $C_{r}\subseteq N$, and $C_{r}$ is closed in
the point-norm topology. It contains the quotient-topology identity
neighbourhood

$$
W_{r}:=\{\mathrm{Ad}(u):u\in U(A|B),\ \Vert u-1\Vert <r/2\}
$$

of $N$. Choose a countable dense set $(\theta _{j})$ in $N$ for its quotient
Polish topology. Since $W_{r}$ is symmetric,

$$
N=\bigcup_{j}\theta _{j}W_{r}\subseteq \bigcup_{j}\theta _{j}C_{r}\subseteq
N.
$$

Thus $N$ is $\boldsymbol{\Sigma }_{2}^{0}$ in $G$, and {eq}`eq-nrl-no-relative-derivations-half-bound` follows from Theorem 2.3 of {cite}`LupiniDerivationLength2026v3`.
:::

:::{prf:remark}
:label: rem-nrl-lemma-not-needed-theorem-below

{prf:ref}`lem-nrl-no-derivation` is not needed for {prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero` below, where the implication from
(2) to (4) is obtained by routing through {prf:ref}`thm-nrl-relative-first-dichotomy`; it is used in {prf:ref}`cor-nrl-finite-prime-sum-refined-half-exclusion`. We record it here because it
establishes that implication in far greater generality: $B$ is only assumed
to be a unital commutative C*-subalgebra, with no maximal abelianness,
regularity, or expectation hypothesis.
:::

Before stating the main theorems of this section we isolate the classical
inputs on which their proofs rest.

The proofs of {prf:ref}`thm-nrl-diagonal-generation-nonhausdorff-ape` and {prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero` are diagonal versions of
arguments of Elliott {cite}`Elliott1977` and Akemann–Pedersen {cite}`AkemannPedersen1979`. Since we apply them inside the distinguished
diagonal, rather than in the ambient algebra, we state here exactly what is
imported from those papers; {prf:ref}`lem-nrl-nested-diagonal-quasicentral-ai`
above is the diagonal form of Elliott's convexification argument (Lemma 6 of {cite}`Elliott1977`). In each item, $C$ denotes a separable
C*-algebra.

- (E1) *Best scalar approximants *(Lemma 14 of {cite}`Elliott1977`)*.* Let $C$ be unital with $\mathrm{Prim}(C)$
  homeomorphic to $\omega +1$, and let $x\in C_{\mathrm{sa}}$. Then there is $z\in ZC_{\mathrm{sa}}$ whose value in each primitive fibre is a best
  scalar approximant to the value of $x$ in that fibre; consequently, writing $\pi _{s}$ for an irreducible representation with kernel $s$,

  $$
  \mathrm{dist}\left( x,ZC\right) =\Vert x-z\Vert =\sup_{s\in \mathrm{Prim}(C)}\ \inf_{\lambda \in \mathbb{R}}\Vert \pi _{s}(x)-\lambda 1\Vert \text{.}
  $$

  Elliott states this for a positive $h\in C$ with $h+s\neq 0$ for every $s\in
  \mathrm{Prim}(C)$, the approximation being measured after compression by $h$; we use it with $h=1$, which is legitimate since $C$ is unital. It is
  remarked in Remark 15 of {cite}`Elliott1977` that the lemma extends to
  every $C$ with separated paracompact primitive spectrum, but only the case
  of the spectrum $\omega +1$ is needed below, and that is the case actually
  proved there.
- (E2) *Reduction to the spectrum *$\omega +1$ (Theorem 16 of {cite}`Elliott1977`)*.* If $C$ is unital with Hausdorff
  primitive spectrum and has an outer bounded $\ast $-derivation, then $C$ has
  a quotient $Q$ which has an outer bounded $\ast $-derivation and whose
  primitive spectrum is homeomorphic to $\omega +1$.
- (E3) *Reduction to a convergent sequence of isolated
  points *(Lemma 12 of {cite}`Elliott1977`)*.* Suppose that $\mathrm{Prim}(C)$ is $T_{1}$ but not Hausdorff. Then there are a sequence $\left(
  P_{n}\right) $ of distinct closed separated points of $\mathrm{Prim}(C)$ and
  a set $F\subseteq \mathrm{Prim}(C)$ containing at least two points such that
  the union

  $$
  S:=\{P_{n}:n\in \mathbb{N}\}\cup F
  $$

  is disjoint and *closed* in $\mathrm{Prim}(C)$, each $P_{n}$ is
  isolated in $S$, and $F$ is *precisely* the set of limits of every
  subsequence of $\left( P_{n}\right) $. Elliott's lemma is stated for a
  locally compact space with a countable basis which is not separated but has
  a dense set of closed separated points; $\mathrm{Prim}(C)$ is such a space,
  the density of the separated points being (Proposition 1 of {cite}`Dixmier1961`), a result stated there for the spectrum $\hat{C}$ and
  applied to $\mathrm{Prim}(C)$ in the proof of Lemma 13 of {cite}`Elliott1977`. Only the following consequence is used below: every
  point of $F$ is a limit of every subsequence of $\left( P_{n}\right) $. All
  these properties are inherited by every subsequence of $\left( P_{n}\right) $, and so persist through the further passages to subsequences performed
  below.
- (AP1) *Order lifting *(the proof of Lemma 3.4 of {cite}`AkemannPedersen1979`)*.* Let $q:C\rightarrow C/I$ be a quotient map
  and let $\left( b_{n}\right) $ be a sequence in $\left( C/I\right) _{+}$
  with $\sum_{n\leq N}b_{n}\leq 1$ for every $N$. Then there are $c_{n}\in
  C_{+}$ with $q(c_{n})=b_{n}$ and $\sum_{n\leq N}c_{n}\leq 1$ for every $N$.
  The statement of that lemma concerns the lifting of central sequences; the
  order-lifting property is what is established in the course of its proof, on
  the basis of Pedersen's decomposition theorem {cite}`Pedersen1968Decomposition`.
- (AP2) *Separated points *(the proof of Lemma 3.6 of {cite}`AkemannPedersen1979`)*.* A convergent sequence of distinct separated
  points of $\mathrm{Prim}(C)$ admits a subsequence with pairwise disjoint
  open neighbourhoods in $\mathrm{Prim}(C)$. (Again this is extracted from the
  proof rather than from the statement of the lemma.)
- (AP3) *Non-Hausdorff spectra *(the proof of
  Proposition 3.8 of {cite}`AkemannPedersen1979`)*.* If $\mathrm{Prim}(C)$ is $T_{1}$ but not
  Hausdorff, then there are a closed subset $F\subseteq \mathrm{Prim}(C)$
  containing at least two points and a sequence $\left( P_{n}\right) $ of
  distinct pairwise separated points of $\mathrm{Prim}(C)$ such that every
  subsequence of $\left( P_{n}\right) $ converges to every point of $F$. The
  statement of that proposition is that $\mathrm{Prim}(C)$ is Hausdorff when
  every derivation of $C$ is inner; the assertion above is what its proof
  constructs, taking $F$ to be the set of limit points of
  $\left( P_{n}\right) $, which is the sharper form recorded in (E3);
  either form suffices for the argument below.

The first main theorem of this section needs only the diagonal generation of
ideals, and neither residual topological principality nor an outer
derivation: it isolates the part of the Akemann–Pedersen argument that the
diagonal can carry on its own.

:::{prf:proof}

*Proof of {prf:ref}`thm-nrl-diagonal-generation-nonhausdorff-ape`.* Condition {eq}`eq-nrl-all-ideals-diagonal-generated` and {prf:ref}`lem-nrl-nested-diagonal-quasicentral-ai` show that every ideal of $A$ has a
sequential quasicentral approximate identity contained in its intersection
with $D$.

Suppose first that $\mathrm{Prim}(A)$ is not $T_1$. There are primitive
ideals $P\subsetneq Q$. The ideal $K=Q/P$ is a nonzero proper ideal of $A/P$. If $K\cap q_P(D)=0$, then $Q\cap D=P\cap D$, and {eq}`eq-nrl-all-ideals-diagonal-generated` would give $P=Q$. Thus $K\cap
q_P(D)\neq0$, and {prf:ref}`prop-nrl-primitive-quotient-visibility`
applies.

Assume now that $\mathrm{Prim}(A)$ is $T_1$ but not Hausdorff, and fix a
dense sequence $(c_j)$ in $\mathrm{Ball}(A)$. Apply (E3) and
(AP2) above, passing to a subsequence, to obtain distinct primitive
ideals $(P_k)$, a common limit set $F$ containing distinct points $Q_0,Q_1$,
and pairwise disjoint open neighbourhoods $U_k$ of $P_k$. Let $I_k$ be the
ideal corresponding to $U_k$. Then

$$
I_kI_l=0\quad(k\neq l),\qquad I_k\subseteq P_l\quad(k\neq l).
$$ (eq-nrl-semiregular-disjoint-localization-ideals)

Since the primitive spectrum is $T_1$, the set $\mathrm{Prim}(A)\setminus\{Q_1\}$ is an open neighbourhood of $Q_0$; its corresponding
ideal is $J:=Q_1$ itself. By {eq}`eq-nrl-all-ideals-diagonal-generated`, $J$
has a quasicentral approximate identity $(e_m)$ in $J\cap D$. The primitive
ideals $Q_0$ and $Q_1$ are maximal. Since $J\nsubseteq Q_0$ and $J\subseteq
Q_1$, it follows that

$$
\|e_m+Q_0-1_{A/Q_0}\|\longrightarrow0,\qquad e_m+Q_1=0.
$$

Choose a subsequence, denoted $(e^{(n)})$, such that

$$
\|e^{(n)}+Q_0-1_{A/Q_0}\|<\frac18,\qquad
\|[e^{(n)},c_j]\|<2^{-n-2}\quad(j\leq n).
$$ (eq-nrl-semiregular-separator-estimates)

For each $n$, arbitrarily late indices $k$ satisfy

$$
\inf_{t\in\mathbb{R}}\|e^{(n)}+P_k-t1_{A/P_k}\|\geq\frac14.
$$ (eq-nrl-semiregular-fiber-scalar-separation)

Indeed, otherwise choose, on a tail, bounded real numbers $t_k$ for which
the left-hand side is less than $1/4$, and pass to a subsequence on which $t_k\to t$. For every $\xi>0$, lower semicontinuity of quotient norms and the
fact that every point of $F$ is a limit of this subsequence give

$$
\|e^{(n)}+Q_i-t1_{A/Q_i}\|\leq\frac14+\xi\qquad(i=0,1).
$$

Letting $\xi\searrow0$ and using {eq}`eq-nrl-semiregular-separator-estimates`
gives

$$
|t|\leq\frac14,\qquad |1-t|\leq\frac38,
$$

which is impossible. We may therefore choose recursively distinct indices $k(n)$ satisfying {eq}`eq-nrl-semiregular-fiber-scalar-separation`.

Let $\pi_n$ be an irreducible representation with kernel $P_{k(n)}$. Since $P_{k(n)}$ is maximal and $I_{k(n)}\nsubseteq P_{k(n)}$, the image in $A/P_{k(n)}$ of an approximate identity of $I_{k(n)}$ converges in norm to
the unit. Choose a positive contraction $v_n\in I_{k(n)}\cap D$ from a
diagonal quasicentral approximate identity so far out that

$$
\|\pi_n(v_ne^{(n)}v_n-e^{(n)})\|<\frac1{16},\qquad
\|[v_n,c_j]\|<2^{-n-3}\quad(j\leq n),
$$

and set

$$
y_n=v_ne^{(n)}v_n\in I_{k(n)}\cap D_+.
$$

The ideals in {eq}`eq-nrl-semiregular-disjoint-localization-ideals` are
orthogonal, so the $y_n$ are pairwise orthogonal positive contractions and
their partial sums are bounded by $1$. The estimates above give

$$
\sum_n\|[y_n,c_j]\|<\infty\qquad(j\in\mathbb{N}).
$$

Moreover,

$$
\pi_n(y_m)=0\quad(m\neq n),\qquad \inf_{t\in\mathbb{R}}\|\pi_n(y_n)-t1\|\geq\frac3{16}.
$$

{prf:ref}`lem-nrl-diagonal-ape-separation`(2) shows that $(y_n)$ is a diagonal
APE sequence for $(c_j)$. Since the dense sequence was arbitrary, the proof
is complete.
:::

We shall also use the two theorems of Akemann–Pedersen that every central
sequence of a separable unital continuous-trace C*-algebra is trivial (Theorem 2.4 of {cite}`AkemannPedersen1979`), and that every bounded $\ast $-derivation of such an algebra is determined by a multiplier (Theorem 3.9, (C)$\Rightarrow $(B) of {cite}`AkemannPedersen1979`);
for a *unital* algebra, which is the only case we use, multipliers are
elements and this says that every bounded $\ast $-derivation is inner.

(sec-nrl-transfer-between-twists-and-the-main-theorem)=
### Transfer between twists and the main theorem

The next three lemmas allow us to use an exact reference twist over the Weyl
groupoid, without assuming exactness of the twist defining the given Cartan
pair.

:::{prf:lemma} The fixed covered pair is independent of the twist
:label: lem-nrl-fixed-pair-twist-independent

Let $G$ be a second-countable
locally compact Hausdorff effective étale groupoid with compact unit
space $X$. For a twist $\Sigma\to G$, put $A_\Sigma=C_r^\ast(G;\Sigma)$ and $D=C(X)$. There is a canonical identification of topological covered pairs

$$
\bigl(\mathrm{Aut}^{D}(A_\Sigma),\mathrm{Inn}^{D}(A_\Sigma)\bigr) \cong \bigl(Z^1(G;\mathbb{T}),B^1(G;\mathbb{T})\bigr),
$$

where $Z^1(G;\mathbb{T})$ has the compact-open topology and

$$
B^1(G;\mathbb{T})=\{\partial_{\mathbb{T}}u:u\in C(X,\mathbb{T})\}, \qquad
\partial_{\mathbb{T}}u(\gamma)=u(r(\gamma))\overline{u(s(\gamma))}.
$$

The intrinsic Polish topology on the coboundary subgroup is the quotient
topology from $C(X,\mathbb{T})$ with its uniform topology. In particular,
this covered pair does not depend on $\Sigma$.
:::

:::{prf:proof}
Let $L\to G$ be the Fell line bundle associated with $\Sigma$. A continuous
circle-valued cocycle $c$ defines, on compactly supported sections, the map

$$
\alpha_c(a)(\gamma)=c(\gamma)a(\gamma), \qquad a\in C_c(G,L).
$$

The cocycle law makes this a $\ast$-homomorphism, with inverse $\alpha_{\overline c}$. In each regular representation it is implemented by
the diagonal unitary that multiplies the coordinate at $\gamma$ by $c(\gamma) $. It therefore preserves the reduced norm and extends to an
automorphism of $A_\Sigma$ fixing $D$ pointwise.

Conversely, Weyl reconstruction associates to a $D$-fixed automorphism a
twist automorphism whose induced groupoid automorphism fixes $X$ pointwise;
see Theorem 5.9 of {cite}`Renault2008`. The induced groupoid
automorphism is the identity. Indeed, effectiveness and second countability
make $G$ topologically principal. An arrow with free source is uniquely
determined by its source and range, so such an arrow is fixed. These arrows
are dense because the source map is open, and continuity and the Hausdorff
property give the assertion on all of $G$. On each one-dimensional fibre of $L$, the twist automorphism is thus multiplication by a scalar in $\mathbb{T}$. Local trivialisations show that these scalars form a continuous function $c $ on $G$, and preservation of multiplication is exactly the cocycle
identity. This recovers the original automorphism as $\alpha_c$.

If $a$ is supported on an open bisection, the reduced norm is the supremum
norm, and hence

$$
\|\alpha_c(a)-\alpha_{c^{\prime }}(a)\| =\sup_{\gamma\in
G}|c(\gamma)-c^{\prime }(\gamma)|\,|a(\gamma)|.
$$

A finite bisection decomposition of a compactly supported section, followed
by density, shows that compact-open convergence of cocycles implies
point-norm convergence of their automorphisms. For the converse, cover a
given compact subset of $G$ by finitely many neighbourhoods on which suitable
bisection sections have norms bounded below by positive constants. The
displayed identity then gives uniform convergence on that compact subset
from point-norm convergence. Thus the identification of the ambient groups
is a topological isomorphism.

An inner automorphism fixing the masa $D$ has an implementing unitary in $D$, and conjugation by $u\in C(X,\mathbb{T})$ is $\alpha_{\partial_{\mathbb{T}}u}$.
Furthermore,

$$
ZA_\Sigma=C(X)^G,
$$

since the centre is contained in the masa $D$, and a function in $D$
commutes with all bisection sections precisely when it is constant along $G$-orbits. The intrinsic topology on $\mathrm{Inn}^{D}(A_\Sigma)$ is therefore
the quotient topology on

$$
C(X,\mathbb{T})/C(X,\mathbb{T})^G,
$$

which is exactly the stipulated topology on $B^1(G;\mathbb{T})$ and is
independent of the twist.
:::

:::{prf:lemma} Diagonal APE is independent of the twist
:label: lem-nrl-diagonal-ape-twist-independent

Let $G$ be a second-countable
locally compact Hausdorff effective étale groupoid with compact unit
space $X$. Put $A_\Sigma=C_r^\ast(G;\Sigma)$ and $D=C(X)$ for each twist $\Sigma\to G$. The diagonal APE property of $(A_\Sigma,D)$ does not depend on
$\Sigma$.
:::

:::{prf:proof}
Suppose that $(A_{\Sigma_0},D)$ has the diagonal APE property. Choose
countably many compactly supported bisection sections $v_j$ in the unit ball
of $A_{\Sigma_0}$ whose nonzero sets cover $G$. Such a family exists by
local triviality of the Fell line bundle and second countability. Choose a
dense sequence in $\mathrm{Ball}(A_{\Sigma_0})$ containing every $v_j$, and
let $(x_n)\subseteq D_+$ be a diagonal APE sequence for it. Write

$$
\partial x_n(\gamma)=x_n(r(\gamma))-x_n(s(\gamma)).
$$

For every $j$, the bisection norm formula gives

$$
\|[x_n,v_j]\| =\sup_{\gamma\in G}|\partial x_n(\gamma)|\,|v_j(\gamma)|.
$$

Fix a compact $K\subseteq G$. Choose finitely many neighbourhoods covering $K$, each contained in the nonzero set of a suitable $v_j$ on which $|v_j|$ has
a positive lower bound. The displayed identity and APE summability give

$$
\sum_n\sup_{\gamma\in K}|\partial x_n(\gamma)|<\infty.
$$ (eq-nrl-twist-transfer-compact-summability)

For any twist $\Sigma\to G$, the same bisection calculation and finite
bisection decompositions imply $\|[x_n,a]\|\to0$ for every compactly
supported section $a$ of its Fell line bundle. Since $0\leq x_n\leq1$,
density shows that $(x_n)$ is central in $A_\Sigma$.

Now fix an arbitrary dense sequence $(a_j)$ in $\mathrm{Ball}(A_\Sigma)$.
Choose strictly increasing indices $n(k)$ such that

$$
\|[x_{n(k)},a_j]\|\leq2^{-k}\qquad(j\leq k).
$$

Put $y_k=x_{n(k)}$. Then $y_k\in D_+$, $\sum_{k=1}^N y_k\leq1$ for all $N$,
and $\sum_k\|[y_k,a_j]\|<\infty$ for every $j$. Thus {prf:ref}`lem-nrl-diagonal-ape-family` defines the associated automorphisms in $A_\Sigma$. They have the continuous cocycles

$$
c_{\boldsymbol{t}}(\gamma) =\exp\left(i\sum_k t_k\partial
y_k(\gamma)\right), \qquad \boldsymbol{t}\in(0,1)^{\mathbb{N}}.
$$

Indeed, the series converges uniformly on compact subsets by {eq}`eq-nrl-twist-transfer-compact-summability`; the finite-sum automorphisms
have the corresponding finite-sum cocycles, and passage to the point-norm
limit gives the formula. The same cocycles describe the automorphisms
associated with $(y_k)$ in $A_{\Sigma_0}$.

The APE separation clause for $(x_n)$ in $A_{\Sigma_0}$ passes to the
subsequence $(y_k)$. To see this, embed any uncountable well-separated $Y\subseteq(0,1)^{\mathbb{N}}$ into the original parameter space by placing
its coordinates at the indices $n(k)$ and setting all omitted coordinates
equal to $1/2$. This preserves separation, and differences vanish at the
omitted coordinates. Thus two members of $Y$ give a difference automorphism
for $(y_k)$ in $A_{\Sigma_0}$ which is not relatively inner. By {prf:ref}`lem-nrl-diagonal-ape-family`(3), relative innerness here is the same as
innerness in the pointwise stabiliser, since these automorphisms fix $D$.
{prf:ref}`lem-nrl-fixed-pair-twist-independent` identifies it with

$$
c_{\boldsymbol{t}}c_{\boldsymbol{s}}^{-1}\in B^1(G;\mathbb{T}),
$$

which is independent of the twist. The same two parameters therefore give a
difference automorphism which is not relatively inner in $A_\Sigma$.
Consequently $(y_k)$ is a diagonal APE sequence for the prescribed $(a_j)$.
As that dense sequence was arbitrary, $(A_\Sigma,D)$ has the diagonal APE
property. Interchanging the twists proves the equivalence.
:::

:::{prf:lemma} Absolute derivation vanishing is independent of the twist
:label: lem-nrl-absolute-vanishing-twist-independent

Let $G$ be a
second-countable locally compact Hausdorff residually topologically
principal étale groupoid with compact unit space $X$. For a twist $\Sigma\to G$, put $A_\Sigma=C_r^\ast(G;\Sigma)$. The condition $\mathrm{out}(A_\Sigma)=0$ does not depend on $\Sigma$.
:::

:::{prf:proof}
Suppose that $\mathrm{out}(A_{\Sigma_0})=0$. The Akemann–Elliott–Pedersen
decomposition, in the form of Theorem 8.1 of {cite}`LupiniDerivationLength2026v3`,
gives

$$
A_{\Sigma_0}=C\oplus S_1\oplus\cdots\oplus S_m,
$$

where $C$ has continuous trace and the $S_j$ are simple unital C*-algebras.
There are only finitely many nonzero simple summands because $A_{\Sigma_0}$
is unital. Every nonzero summand in this decomposition is unital, and its
unit is a central projection of $A_{\Sigma_0}$.

Put $D=C(X)$. The central projections belong to $D$ and, by the centre
calculation in {prf:ref}`lem-nrl-fixed-pair-twist-independent`, are
characteristic functions of invariant clopen subsets. Thus they give a
decomposition

$$
X=X_C\sqcup X_1\sqcup\cdots\sqcup X_m
$$

and the corresponding decomposition into twisted reductions for every twist $\Sigma$. The groupoids of these reductions do not depend on the twist.

For each $j$, the groupoid $G|_{X_j}$ is minimal. Otherwise a nonempty
proper invariant open subset would give a nonzero proper ideal of $C_r^\ast(G|_{X_j};\Sigma_0|_{X_j})=S_j$, a contradiction. It is also
topologically principal. Hence, for every twist, the canonical unit-space
subalgebra of its reduced algebra is Cartan and has the ideal-intersection
property; see Remark 4.5 of {cite}`BrownFullerPittsReznikoff2024`. The intersection of an
ideal with $C(X_j)$ is an invariant ideal of $C(X_j)$, since it is preserved
by bisection normalisers. Minimality therefore implies simplicity of $C_r^\ast(G|_{X_j};\Sigma|_{X_j})$ for every $\Sigma$.

If $C\neq0$, put $H=G|_{X_C}$. If $H$ were noncompact, {prf:ref}`lem-nrl-diagonal-slow-functions` would give a central sequence of positive
contractions in $C(X_C)$ whose distance from $ZC$ is at least $1/2$. This
contradicts triviality of central sequences in a separable continuous-trace
algebra (Theorem 2.4 of {cite}`AkemannPedersen1979`). Thus $H$ is compact. Each
source fibre of $H$ is compact and discrete, hence finite, so each orbit is
finite and closed. Residual topological principality, applied to such a
closed invariant orbit, forces its isotropy to be trivial. Hence $H$ is
principal. Compactness also makes it proper, and thus amenable and
measurewise amenable (Corollary 2.1.17 and Proposition 3.3.5 of {cite}`AnantharamanDelarocheRenault2000`). For every twist over $H$, its full and reduced
algebras agree by Theorem 1 of {cite}`SimsWilliams2013`; the
continuous-trace theorem for the full twisted algebra (Theorem 4.2 of {cite}`MuhlyWilliams1992`) therefore shows that its reduced algebra has
continuous trace.

Consequently, $A_\Sigma$ is a finite direct sum of a unital continuous-trace
algebra and simple unital algebras for every twist $\Sigma$. Bounded $\ast$-derivations of the continuous-trace summand are inner by Theorem 3.9 of {cite}`AkemannPedersen1979`, and those of each simple summand are inner by Theorem, p. 205 of {cite}`Sakai1968`. Derivations preserve the central
summands, so the finite sum of the implementing elements implements any
bounded $\ast$-derivation of $A_\Sigma$. This proves $\mathrm{out}(A_\Sigma)=0$. Interchanging the twists proves the assertion.
:::

:::{prf:theorem}
:label: thm-nrl-inner-exact-diagonal-derivation-zero

Let $A$ be a separable
unital C*-algebra, let $D\subseteq A$ be a Cartan subalgebra, and let $\Sigma\rightarrow G$ be the corresponding Weyl twist. Assume that $G$ is
residually topologically principal and admits an exact twist $\Sigma_0\to G$
in the sense of {prf:ref}`def-nrl-exact-twist`. The chosen twist $\Sigma$
need not be exact. Then the following assertions are equivalent:

1. $\mathrm{out}\left( A\right) =0$;
2. $\mathrm{out}\left( A|D\right) =0$;
3. $\ell _{\mathrm{Aut}}(A|D)<1$;
4. $\ell _{\mathrm{Aut}}(A|D)\leq \frac{1}{2}$;
5. $\ell_{\mathrm{Aut}}^{D}(A)<1$;
6. $\ell_{\mathrm{Aut}}^{D}(A)\leq\frac12$;
7. $\mathrm{Inn}^{D}(A)$ is $\boldsymbol{\Sigma}_{2}^{0}$ in $\mathrm{Aut}^{D}(A)$;
8. $\mathrm{Inn}^{D}(A)$ is $\boldsymbol{\Sigma}_{3}^{0}$ in $\mathrm{Aut}^{D}(A)$;
9. $\left( A,D\right) $ does *not* have the diagonal APE property.

Furthermore,

$$
\ell_{\mathrm{aut}}(A|D)=\ell_{\mathrm{aut}}(A).
$$ (eq-nrl-inner-exact-diagonal-equal-derivation-length)
:::

:::{prf:proof}
We first prove the implication (9)$\Rightarrow $(1) in its contrapositive
form,

$$
\mathrm{out}(A)\neq0\quad\Longrightarrow\quad (A,D)\text{ has the diagonal
APE property};
$$ (eq-nrl-inner-exact-diagonal-ape-conclusion)

this is the substantive part of the theorem, and the remaining implications
will be read off from it. First suppose that the chosen twist $\Sigma$ is
exact, and assume that $\mathrm{out}(A)\neq 0$. By Renault's groupoid model
(Theorem 5.9 and Proposition 5.11 of {cite}`Renault2008`), we identify

$$
(A,D)=\bigl(C_{r}^{\ast }(G;\Sigma ),C(X)\bigr),\qquad X=G^{(0)}.
$$

The space $X$ is compact because $A$ is unital. By part (5) of {prf:ref}`lem-nrl-inner-exact-diagonal-ideals`, all conclusions of that lemma apply to
every quotient pair of $(A,D)$.

Suppose first that $\mathrm{Prim}(A)$ is not Hausdorff. By {prf:ref}`prop-nrl-residually-cartan-characterization`, every ideal of $A$ is generated
by its intersection with $D$, that is, {eq}`eq-nrl-all-ideals-diagonal-generated` holds. {prf:ref}`thm-nrl-diagonal-generation-nonhausdorff-ape` therefore gives the diagonal APE
property for $(A,D)$, which proves {eq}`eq-nrl-inner-exact-diagonal-ape-conclusion` in this case. Note that the
outer derivation has not been used: when $\mathrm{Prim}(A)$ is not
Hausdorff, the diagonal APE property holds unconditionally.

Suppose now that $\mathrm{Prim}(A)$ is Hausdorff. Since $A$ has an outer
bounded $\ast$-derivation, (E2) gives a quotient $Q$ of $A$ which
has an outer derivation and

$$
\mathrm{Prim}(Q)=\{t_1,t_2,\ldots\}\cup\{t_\infty\} \cong\omega+1,
$$

where the $t_n$ are isolated and converge to $t_\infty$. Let $D_Q$ be the
quotient diagonal. For each $n$, let $J_n$ be the simple ideal corresponding
to $\{t_n\}$ and let $e_n$ be its unit. Since $\{t_n\}$ is clopen,

$$
e_n\in ZQ\subseteq D_Q, \qquad J_n=e_nQ,
$$

and $D_n=e_nD_Q$ is Cartan in $J_n$.

Recall that a separable C*-algebra is *full*, in Elliott's sense, if
all its central sequences are trivial. Suppose first that infinitely many $J_n$ are not full. The residually topologically principal Weyl groupoid $G_n$
of such a $J_n$ is not compact. Indeed, a compact residually topologically
principal étale groupoid is principal: every orbit is finite and closed,
while topological principality of the reduction to that orbit forces its
isotropy to be trivial. Compactness would therefore make $G_n$ proper and
the twisted algebra $J_n$ continuous trace: a compact groupoid is proper,
hence amenable and therefore measurewise amenable (Corollary 2.1.17 and
Proposition 3.3.5 of {cite}`AnantharamanDelarocheRenault2000`), so the full and reduced
twisted algebras agree by Theorem 1 of {cite}`SimsWilliams2013`, and the
continuous-trace theorem (Theorem 4.2 of {cite}`MuhlyWilliams1992`), which
concerns the full twisted algebra, then applies. Hence $J_n$ would be full
by Theorem 2.4 of {cite}`AkemannPedersen1979`, contrary to the choice of $J_n$. {prf:ref}`lem-nrl-diagonal-slow-functions`, applied in each of infinitely
many such summands, supplies positive diagonal contractions. Choosing one
term in each summand sufficiently far along its central sequence gives $d_n\in D_n$ such that the commutators with the first $n$ members of a fixed
dense sequence in $Q$ are at most $2^{-n}$ and

$$
\inf_{t\in\mathbb{R}}\Vert d_n-te_n\Vert\geq\frac12.
$$

Here we use that $J_{n}$ is simple, so that $ZJ_{n}=\mathbb{C}e_{n}$ and {eq}`eq-nrl-slow-functions-nontrivial`, applied in $J_{n}$, is exactly the
displayed bound. The $d_n$ lie in mutually orthogonal central summands, so
their partial sums are bounded by $1$. Taking faithful irreducible
representations of the simple $J_n$, extended to $Q$, verifies {eq}`eq-nrl-diagonal-ape-disjoint-fibers` and {eq}`eq-nrl-diagonal-ape-fiber-separation`. {prf:ref}`lem-nrl-diagonal-ape-separation`(2) shows that $(d_n)$ is a diagonal APE
sequence in $(Q,D_Q)$.

Suppose instead that only finitely many $J_n$ are not full. Replace $(Q,D_Q)$
by the complementary quotient pair obtained by deleting those finitely many
central summands. Every remaining $J_n$ is then full, and the quotient still
has an outer derivation. Indeed, after relabeling, write

$$
Q=\left(\bigoplus_{n\leq N}J_n\right)\oplus Q_{\mathrm{tail}},
$$

where the original outer derivation restricts to each central summand. Its
restrictions to the simple unital $J_n$ are inner by Theorem, p. 205 of {cite}`Sakai1968`; if its restriction to $Q_{\mathrm{tail}}$ were
inner as well, the finite direct sum of the implementing elements would
implement the original derivation on $Q$, a contradiction. We hence replace $Q$ by $Q_{\mathrm{tail}}$ and $D_Q$ by its quotient diagonal. The residually
topologically principal Weyl groupoid $G_Q$ of the resulting quotient is
noncompact. Otherwise the compactness argument in the preceding paragraph
would make $G_Q$ principal and proper, and $Q$ would be a continuous-trace
algebra: a compact groupoid is topologically amenable and therefore
measurewise amenable (Corollary 2.1.17 and Proposition 3.3.5 of {cite}`AnantharamanDelarocheRenault2000`), so the full and reduced twisted algebras agree
by Theorem 1 of {cite}`SimsWilliams2013`, and Theorem 4.2 of {cite}`MuhlyWilliams1992` applies to the full twisted algebra. All derivations
of $Q$ would then be inner by Theorem 3.9 of {cite}`AkemannPedersen1979`.

Apply {prf:ref}`lem-nrl-diagonal-slow-functions` to $G_Q$. We obtain a
nontrivial central sequence $(f_m)$ in $(D_Q)_+$. To pass from distance to
the centre to a uniform fibrewise distance from scalars, apply (E1)
to each $f_m$: it gives $z_m\in ZQ_{\mathrm{sa}}$ whose value in every
primitive fibre is a best scalar approximant to the value of $f_m$ in that
fibre. Consequently, writing $\pi_s$ for an irreducible representation with
kernel $s$, we have

$$
\mathrm{dist}(f_m,ZQ)=\Vert f_m-z_m\Vert =\sup_{s\in\mathrm{Prim}(Q)}\inf_{\lambda\in\mathbb{R}} \Vert\pi_s(f_m)-\lambda1\Vert.
$$

Equation {eq}`eq-nrl-slow-functions-nontrivial` makes the left-hand side at
least $1/2$. For each $m$, therefore, some primitive fibre has best-scalar
distance greater than $1/3$. If this fibre is $t_\infty$, lower
semicontinuity of $s\mapsto\Vert\pi_s(f_m-z_m)\Vert$ and density of the
isolated points give an isolated fibre with the same strict lower bound. On
the other hand, a fixed isolated index cannot occur for infinitely many $m$,
because the restriction $(e_nf_m)_m$ is a central sequence in the full
algebra $J_n$ and hence has best-scalar distance tending to zero. Here we
use once more that $J_{n}$ is simple, so that $ZJ_{n}=\mathbb{C}e_{n}$ and
$\pi _{n}$ is faithful on $J_{n}$ with $\pi _{n}(e_{n})=1$; consequently

$$
\inf_{t\in \mathbb{R}}\Vert \pi _{n}(f_{m}-t1)\Vert =\mathrm{dist}(e_{n}f_{m},ZJ_{n})\text{.}
$$

Writing

$$
S_{m}:=\Bigl\{n\in \mathbb{N}:\inf_{t\in \mathbb{R}}\Vert \pi
_{n}(f_{m}-t1)\Vert >\tfrac{1}{3}\Bigr\}\text{,}
$$

we have just shown that every $S_{m}$ is nonempty and that every fixed $n$
lies in $S_{m}$ for only finitely many $m$. A greedy recursion therefore
produces $m_{1}<m_{2}<\cdots $ and pairwise distinct indices $n(m_{k})\in
S_{m_{k}}$: having chosen $n(m_{1}),\ldots ,n(m_{k})$, each of these
finitely many indices belongs to only finitely many $S_{m}$, so there is $m_{k+1}>m_{k} $ with $S_{m_{k+1}}\nsubseteq \{n(m_{1}),\ldots ,n(m_{k})\}$.
Relabeling the resulting subsequence, we obtain distinct indices $n(m)$ such
that

$$
\inf_{t\in\mathbb{R}} \Vert\pi_{n(m)}(f_m-t1)\Vert>\frac13.
$$ (eq-nrl-elliott-diagonal-fiber-selection)

Here $\pi_n$ denotes an irreducible representation with kernel $t_n$.

Put

$$
d_m=e_{n(m)}f_m\in D_Q.
$$

These are positive contractions in mutually orthogonal central summands,
their commutators tend to zero, and {eq}`eq-nrl-elliott-diagonal-fiber-selection` is exactly the fibre-separation
estimate {eq}`eq-nrl-diagonal-ape-fiber-separation`. Pass to a further
subsequence to make the commutator errors summable. {prf:ref}`lem-nrl-diagonal-ape-separation`(2) shows that this is again a diagonal APE
sequence in $(Q,D_Q)$.

The dense sequence used in either construction was arbitrary, so $(Q,D_Q)$
has the diagonal APE property. {prf:ref}`lem-nrl-diagonal-ape-lifting`
therefore lifts the diagonal APE property from $(Q,D_Q)$ to $(A,D)$. This
proves {eq}`eq-nrl-inner-exact-diagonal-ape-conclusion` when the chosen twist
is exact.

For an arbitrary chosen twist $\Sigma$, let $\Sigma_0$ be an exact reference
twist over $G$, put $X=G^{(0)}$, and set

$$
A_0=C_r^*(G;\Sigma_0).
$$

If $\mathrm{out}(A)\neq0$, {prf:ref}`lem-nrl-absolute-vanishing-twist-independent` gives $\mathrm{out}(A_0)\neq0$.
The exact case just proved gives the diagonal APE property for $(A_0,C(X))$,
and {prf:ref}`lem-nrl-diagonal-ape-twist-independent` transfers it to $(A,D)$.
Thus {eq}`eq-nrl-inner-exact-diagonal-ape-conclusion`, and hence (9)$\Rightarrow$(1), holds for the chosen twist without an exactness assumption
on it.

We now prove the remaining implications. The implication (1)$\Rightarrow$(2)
is {prf:ref}`lem-nrl-inner-implies-relative-vanishing`, and {prf:ref}`thm-nrl-relative-first-dichotomy` gives the equivalence of (2), (4), (6), and
(7). The implications (4)$\Rightarrow$(3), (6)$\Rightarrow$(5), and (7)$\Rightarrow$(8) are immediate. Finally, if either (3) or (5) holds but (1)
fails, then {eq}`eq-nrl-inner-exact-diagonal-ape-conclusion` and {prf:ref}`prop-nrl-diagonal-ape-complexity` give

$$
\ell_{\mathrm{Aut}}(A|D)\geq1,\qquad \ell_{\mathrm{Aut}}^{D}(A)\geq1,
$$

contrary to the assumed condition. Likewise, if (8) held while (1) failed,
the same proposition would give a contradiction. Thus (3), (5), and (8)
imply (1), and assertions (1)–(8) are equivalent.

It remains to prove (1)$\Rightarrow $(9). Suppose that (1) holds. The
equivalence already proved gives $\ell_{\mathrm{Aut}}(A|D)\leq1/2 $. If $(A,D)$ had the diagonal APE property, {prf:ref}`prop-nrl-diagonal-ape-complexity` would give $\ell_{\mathrm{Aut}}(A|D)\geq1$, a
contradiction. Thus (1) implies (9), and all nine assertions are equivalent.

Finally, a Cartan subalgebra is a regular masa satisfying metric normality
and is the range of a conditional expectation. Hence {prf:ref}`thm-nrl-main-derivation` applies. Its exceptional alternative would give $\mathrm{out}(A)\neq0$ and $\mathrm{out}(A|D)=0$, contradicting the
equivalence of (1) and (2). Therefore only the equality alternative can
occur, which proves {eq}`eq-nrl-inner-exact-diagonal-equal-derivation-length`.
:::

:::{prf:proof}

*Proof of {prf:ref}`cor-nrl-inner-exact-reference-twist`.* The trivial twist is an exact reference twist by inner exactness of $G$.
:::

:::{prf:remark}
:label: rem-nrl-theorem-corollary-not-assert-exactness

The theorem and corollary do not assert exactness of the chosen twist or the
residual-Cartan property for the chosen pair. Their quotient argument is
applied only to the exact reference twist. Residual topological principality
cannot be removed even for compact amenable groupoids: {prf:ref}`prop-nrl-reflection-lengths` below gives a nuclear Cartan pair with an
exact trivial twist for which $\mathrm{out}(A|D)=0\neq\mathrm{out}(A)$.
:::

:::{prf:remark}
:label: rem-nrl-expectation-does-not-diagonalize-ap

The conditional expectation
cannot simply be applied to a sequence witnessing the APE property for $A$
to get a witness for the diagonal APE property for $\left( A,D\right) $.
For example, let

$$
A=\widetilde{\bigoplus_{n}M_{k_{n}}},\qquad D=\widetilde{\bigoplus_{n}D_{k_{n}}},\qquad k_{n}\longrightarrow \infty,
$$

where $D_{k}\subseteq M_{k}$ is the canonical diagonal. This is a
C*-diagonal pair with an amenable principal Weyl groupoid. If $p_{n}$ is the
rank-one projection onto the flat vector in the $n$-th matrix summand, then $(p_{n})$ is a nontrivial positive summable central sequence, whereas the
diagonal expectation satisfies

$$
E(p_{n})=k_{n}^{-1}1_{M_{k_{n}}}\longrightarrow 0.
$$

This is why the proofs of {prf:ref}`thm-nrl-diagonal-generation-nonhausdorff-ape` and {prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero` keep the Akemann–Pedersen
cutdowns in the diagonal and retain their original uniform fibre-separation
estimates.
:::

(sec-nrl-semiregular-primitive-spectra)=
### Semiregular primitive spectra

{prf:ref}`thm-nrl-diagonal-generation-nonhausdorff-ape` requires only the
diagonal generation of ideals {eq}`eq-nrl-all-ideals-diagonal-generated`.
Under residual topological principality of the Weyl groupoid and exactness
of the chosen Weyl twist, this is part of {prf:ref}`prop-nrl-residually-cartan-characterization`. We record a second source of the
same property, which needs exactness of the Weyl twist but no freeness
hypothesis on its closed invariant reductions. Recall that an open subset $U$
of a topological space is *regular* if $U=\mathrm{int}(\overline U)$,
and that a space is *semiregular* if its regular open subsets form a
basis. An ideal $J$ of a C*-algebra is *regular* if $J=J^{\perp\perp}$,
where $J^{\perp}=\{a:aJ=Ja=0\}$; the regular ideals of $A$ correspond
exactly to the regular open subsets of $\mathrm{Prim}(A)$ (Proposition 2.4 of {cite}`BrownFullerPittsReznikoff2024`).

:::{prf:proposition} Diagonal ideal generation
:label: prop-nrl-semiregular-diagonal-ideal-generation

Let $(A,D)$ be a
separable Cartan pair whose Weyl twist $\Sigma\rightarrow G$ is exact in the
sense of {prf:ref}`def-nrl-exact-twist`; this holds, for instance,
whenever $A$ is nuclear, since the Weyl groupoid is then amenable (Theorem 5.4 of {cite}`Takeishi2014`) and every twist over an amenable
groupoid is exact (Example 4.32 of {cite}`KwasniewskiMeyer2023`). Suppose that $\mathrm{Prim}(A)$ is semiregular. Then every ideal $I\triangleleft A$ is
generated by its intersection with the diagonal:

$$
I=\langle I\cap D\rangle_A.
$$ (eq-nrl-semiregular-diagonal-ideal-generation)

Consequently, for every ideal $I\triangleleft A$, the inclusion

$$
q_I(D)\subseteq A/I
$$

has the ideal-intersection property.
:::

:::{prf:proof}
Identify $(A,D)$ with $\bigl(C_r^{\ast}(G;\Sigma),C_0(G^{(0)})\bigr)$. We
first show that every regular ideal $J\triangleleft A$ satisfies

$$
J=\langle J\cap D\rangle_A.
$$ (eq-nrl-regular-ideal-diagonal-generation)

The Cartan inclusion $D\subseteq A$ is regular, has the ideal-intersection
property (Remark 4.5 of {cite}`BrownFullerPittsReznikoff2024`), and its conditional
expectation $E$ is faithful and invariant under every normaliser (Examples 3.15(ii)(b) of {cite}`BrownFullerPittsReznikoff2024`). By Theorem 3.24 of {cite}`BrownFullerPittsReznikoff2024`, $J=J_K$, where $K:=J\cap D$ and

$$
J_K:=\{a\in A:E(a^{\ast}a)\in K\}.
$$

Since $K$ is an ideal of $D$ preserved by every normaliser, $K=C_0(U)$ for
an open invariant subset $U\subseteq G^{(0)}$; put $F:=G^{(0)}\setminus U$.
By Proposition 5.4 of {cite}`BrownFullerPittsReznikoff2024`, $J_K$ is the kernel of the
restriction homomorphism $C_r^{\ast}(G;\Sigma)\rightarrow
C_r^{\ast}(G|_F;\Sigma|_F)$, and exactness of $\Sigma$ identifies this
kernel with $C_r^{\ast}(G|_U;\Sigma|_U)=\langle C_0(U)\rangle_A$. This
proves {eq}`eq-nrl-regular-ideal-diagonal-generation`. When $A$ is nuclear, {eq}`eq-nrl-regular-ideal-diagonal-generation` is
Brown–Fuller–Pitts–Reznikoff's regular-ideal theorem (Proposition 6.3 of {cite}`BrownFullerPittsReznikoff2024`); compare Theorem 5.6 and Remark 5.8 of {cite}`BrownFullerPittsReznikoff2024`.

Now let $I\triangleleft A$ and let $O_I\subseteq\mathrm{Prim}(A)$ be the
open subset corresponding to $I$. By semiregularity, $O_I$ is the union of
the regular open subsets $V$ with $V\subseteq O_I$. The ideal $J_V$
corresponding to such a $V$ is regular, so {eq}`eq-nrl-regular-ideal-diagonal-generation` gives $J_V=\langle J_V\cap
D\rangle_A$. Since the ideal corresponding to a union of open subsets is the
closed sum of the corresponding ideals,

$$
I=\overline{\sum_{V\subseteq O_I}J_V} \subseteq\langle I\cap
D\rangle_A\subseteq I,
$$

which proves {eq}`eq-nrl-semiregular-diagonal-ideal-generation`.

Finally, let $K\triangleleft A/I$ and let $L=q_I^{-1}(K)$. If $K\cap
q_I(D)=0 $, then $L\cap D=I\cap D$. Applying {eq}`eq-nrl-semiregular-diagonal-ideal-generation` to both $I$ and $L$ gives $I=L$, and hence $K=0$. Thus $q_I(D)$ detects ideals in $A/I$.
:::

The last conclusion does not assert that $q_I(D)$ is a masa, or that the
quotient inclusion is Cartan. Indeed, quotient maximal abelianness can fail
for a nonregular ideal even when the original Cartan pair is nuclear (Example 4.6 of {cite}`BrownFullerPittsReznikoff2024`).

:::{prf:corollary} Semiregular non-Hausdorff spectra force the first level
:label: cor-nrl-semiregular-nonhausdorff-refined-half-exclusion

Let $(A,D)$ be a
separable unital Cartan pair whose Weyl twist is exact, for instance with $A$
nuclear. If $\mathrm{Prim}(A)$ is semiregular and non-Hausdorff, then

$$
\ell_{\mathrm{Aut}}^D(A)\geq1, \qquad \ell_{\mathrm{Aut}}(A|D)\geq1.
$$
:::

:::{prf:proof}
Combine {prf:ref}`prop-nrl-semiregular-diagonal-ideal-generation`,
{prf:ref}`thm-nrl-diagonal-generation-nonhausdorff-ape`, and {prf:ref}`prop-nrl-diagonal-ape-complexity`.
:::

(sec-nrl-small-values)=
## Small values

In this section we record some further relations that exist among the
derivation and automorphism lengths of $A$ and of the pair $\left(
A,D\right) $ whenever they are at most $1$.

(sec-nrl-automorphism-length-zero)=
### Automorphism length zero

Throughout this subsection, $A$ is a separable unital C*-algebra and $B\subseteq A$ is a unital C*-subalgebra. We use the central-sequence
terminology of [](#sec-nrl-summable-central). By a theorem of
Phillips (Theorem 3.1 and Remarks 3.3 of {cite}`Phillips1987`), refining a
remark of Elliott {cite}`Elliott1977` and building on the work of
Akemann–Pedersen (Theorem 2.4 of {cite}`AkemannPedersen1979`), $\ell _{\mathrm{Aut}}(A)=0$, i.e., $\mathrm{Inn}(A)$ is closed in $\mathrm{Aut}(A)$ with
respect to the point-norm topology, if and only if every central sequence of
$A$ is trivial, if and only if $A$ has continuous trace; see also Theorem 8.3 of {cite}`LupiniDerivationLength2026v3`. Indeed, this can be seen as a
manifestation of the Open Mapping Theorem for continuous homomorphisms
between Polish groups (§ 9.C of {cite}`Kechris1995`).

In this subsection we record the relative analogue: the role of central
sequences is played by the central sequences of *unitary normalisers*,
and for masas the characterisation decomposes, by way of the normaliser gap
of {prf:ref}`thm-nrl-normalizer-gap`, into a tangential and a transverse
condition.

As recalled in [](#sec-nrl-notation), $\mathrm{Aut}(A|B)$ is
a closed subgroup of the Polish group $\mathrm{Aut}(A)$, and $\mathrm{Inn}(A|B)\cong U(A|B)/U(ZA)$ is a Polish subgroup of $\mathrm{Aut}(A|B)$; here
$U(A|B)$ is a closed subgroup of $U(A)$. Note that, in the notation of
{prf:ref}`def-nrl-relative`, $\mathrm{Inn}(A|B)$ is closed in $\mathrm{Aut}(A|B)$ if and only if $\ell _{\mathrm{Aut}}(A|B)=0$. The
following proof adapts (Theorem 3.1 of {cite}`Phillips1987`) to this
relative setting.

:::{prf:proposition}
:label: prop-nrl-relative-phillips

Let $A$ be a separable unital C*-algebra and
let $B\subseteq A$ be a unital C*-subalgebra. The following assertions are
equivalent:

1. $\ell _{\mathrm{Aut}}(A|B)=0$, i.e., $\mathrm{Inn}(A|B)$ is closed in $\mathrm{Aut}(A|B)$ with respect to the point-norm topology;
2. every central sequence $(u_{n})$ of unitaries in $U(A|B)$ is trivial:
   there are $z_{n}\in U(ZA)$ with $\Vert u_{n}-z_{n}\Vert \rightarrow 0$.
:::

:::{prf:proof}
For $u\in U(A|B)$ and $a\in A$, one has

$$
\Vert(\mathrm{Ad}(u)-\mathrm{id}_{A})(a)\Vert=\Vert[u,a]\Vert.
$$

Thus a sequence $(u_n)$ in $U(A|B)$ is central precisely when $\mathrm{Ad}(u_n)\to\mathrm{id}_{A}$ pointwise. Equip $U(A|B)/U(ZA)$ with its quotient
topology, metrized by

$$
d([u],[v])=\inf_{z\in U(ZA)}\Vert u-vz\Vert.
$$

The induced map

$$
U(A|B)/U(ZA)\longrightarrow\mathrm{Inn}(A|B),\qquad [u]\longmapsto\mathrm{Ad}(u),
$$

is a continuous bijective homomorphism, where the range has the topology
inherited from $\mathrm{Aut}(A|B)$.

Suppose first that $\mathrm{Inn}(A|B)$ is closed. Its inherited topology is
then Polish, so the Open Mapping Theorem for Polish groups (§ 9.C of {cite}`Kechris1995`) makes the displayed homomorphism a homeomorphism.
If $(u_n)$ is central, then $\mathrm{Ad}(u_n)\to\mathrm{id}_{A}$, and hence

$$
\inf_{z\in U(ZA)}\Vert u_n-z\Vert\longrightarrow0.
$$

Choosing $z_n\in U(ZA)$ within $1/n$ of this infimum proves (2).

Conversely, assume (2). Whenever $\mathrm{Ad}(u_n)\to\mathrm{id}_{A}$
pointwise, the sequence $(u_n)$ is central, so (2) gives $[u_n]\to[1]$ in
the quotient topology. Thus the inverse of the displayed homomorphism is
sequentially continuous at the identity, hence continuous. The inherited
topology on $\mathrm{Inn}(A|B)$ is therefore Polish, so this subgroup is $G_{\delta}$ in $\mathrm{Aut}(A|B)$. A $G_{\delta}$ subgroup of a Polish
group is closed: in its closure it is a dense $G_{\delta}$, hence comeager,
and the Pettis theorem makes it open in its closure. This proves (1).
:::

For masas, the normaliser gap separates the two ways a central sequence of
normalisers can be nontrivial.

:::{prf:proposition}
:label: prop-nrl-relative-phillips-masa

Let $A$ be a separable unital C*-algebra
and let $B\subseteq A$ be a masa. The following assertions are equivalent:

1. $\ell _{\mathrm{Aut}}\left( A|B\right) =0$;
2. the following two conditions hold:

   1. every central sequence of unitaries in $U(A|B)$ eventually lies in $U(B)$;
   2. every central sequence of unitaries in $U(B)$ is trivial.
:::

:::{prf:proof}
It suffices to prove that Condition (2) of {prf:ref}`prop-nrl-relative-phillips` is equivalent to the conjunction of (a) and (b).

Suppose that every central sequence in $U(A|B)$ is trivial. Condition (b) is
a special case, since $U(B)\subseteq U(A|B)$. For (a), let $(u_{n})$ be a
central sequence in $U(A|B)$ and choose $z_{n}\in U(ZA)$ with $\Vert
u_{n}-z_{n}\Vert \rightarrow 0$. Since $ZA\subseteq B$, this gives $\mathrm{dist}(u_{n},B)\rightarrow 0$. By {prf:ref}`thm-nrl-normalizer-gap`,
every $u\in U(A|B)\setminus U(B)$ satisfies $\mathrm{dist}(u,B)\geq 1$;
hence $u_{n}\in U(B)$ for all but finitely many $n$.

Conversely, assume (a) and (b), and let $(u_{n})$ be a central sequence in $U(A|B)$. By (a) there is $n_{0}$ such that $u_{n}\in U(B)$ for $n\geq n_{0}$. The tail $(u_{n})_{n\geq n_{0}}$ is a central sequence in $U(B)$, so by
(b) there are $z_{n}\in U(ZA)$, for $n\geq n_{0}$, with $\Vert
u_{n}-z_{n}\Vert \rightarrow 0$; setting $z_{n}:=1$ for $n<n_{0}$ shows that
$(u_{n})$ is trivial.
:::

:::{prf:remark}
:label: rem-nrl-relative-phillips-cartan

Suppose that $B$ is a Cartan subalgebra
of $A$, realised by Renault's reconstruction theorem as the canonical masa $C(X)\subseteq C_{r}^{\ast }(G;\Sigma )$ of a twist over an effective étale groupoid $G$ with compact unit space $X$, and recall that $ZA\subseteq B $ consists of the $G$-invariant functions in $C(X)$. The two
conditions of {prf:ref}`prop-nrl-relative-phillips-masa`(2) then acquire
a dynamical meaning. Condition (b) concerns sequences $(b_{n})$ of unitaries
of $C(X)$: for a *unitary* normaliser $v\in U(A|B)$ one has $\Vert
\lbrack b_{n},v]\Vert =\Vert b_{n}-vb_{n}v^{\ast }\Vert $, the displacement
of $b_{n} $ along the homeomorphism of $X$ associated with $v$, and general
normalisers are controlled similarly on their supports; thus (b) asserts
that every sequence of unitaries of $C(X)$ that is asymptotically invariant
under the Weyl groupoid action is a vanishing perturbation of a sequence of
invariant unitaries. This is a strong-ergodicity–type triviality condition
on $G$. Condition (a) asserts that there are no almost central sequences of
normalisers acting nontrivially on $B$: by {prf:ref}`thm-nrl-normalizer-gap`,
such a sequence would have to stay at distance at least $1$ from $B$ while
asymptotically commuting with every element of $A$.
:::

:::{prf:remark}
:label: rem-nrl-relative-phillips-expectation

For a Cartan subalgebra $B$ (more
generally, for a regular masa in the range of a conditional expectation $E:A\rightarrow B$), the expectation compresses central sequences to central
sequences: if $(x_{n})$ is a central sequence of $A$, then so is $(E(x_{n}))$, which takes values in $B$. Indeed, decomposing into real and imaginary
parts we may assume $x_{n}=x_{n}^{\ast }$, and put $k_{n}:=ix_{n}\in iA_{\mathrm{sa}}$. Centrality of $(x_{n})$ means that $\mathrm{ad}(k_{n})\rightarrow 0$ pointwise on $A$; {prf:ref}`lem-nrl-expected-derivation-approximation`, applied with $\delta =0$, gives $\mathrm{ad}(E(k_{n}))\rightarrow 0$ pointwise, that is, centrality of $(E(x_{n}))$. Thus the closedness of $\mathrm{Inn}(A|B)$ constrains the
diagonal compressions of arbitrary central sequences of $A$, and not merely
the sequences appearing in {prf:ref}`prop-nrl-relative-phillips-masa`.
:::

:::{prf:proposition}
:label: prop-nrl-diagonal-relative-absolute-inner-closedness

Suppose that $A$ is
a separable unital C*-algebra and that $D\subseteq A$ is a C*-diagonal. Then
the following assertions are equivalent:

1. $\ell_{\mathrm{Aut}}(A|D)=0$;
2. $\ell_{\mathrm{Aut}}(A)=0$;
3. $A$ has continuous trace.
:::

:::{prf:proof}
We prove (1)$\Rightarrow $(3)$\Rightarrow $(2)$\Rightarrow $(1). Note that
(2)$\Rightarrow $(1) follows from {prf:ref}`lem-nrl-upper-bound-automorphism`(1), or directly: if $\mathrm{Inn}(A)$ is point-norm closed in $\mathrm{Aut}(A)$, then $\mathrm{Inn}(A|D)=\mathrm{Inn}(A)\cap \mathrm{Aut}(A|D)$ is
point-norm closed in $\mathrm{Aut}(A|D)$.

(1)$\Rightarrow $(3). By {prf:ref}`prop-nrl-cstar-diagonal-uep`, Proposition 5.11 of {cite}`Renault2008`, and Renault's reconstruction
theorem, there are a second-countable locally compact Hausdorff principal
étale groupoid $G$ and a twist $\Sigma $ over $G$ such that, with $X:=G^{(0)}$,

$$
(A,D)\cong \bigl(C_{r}^{\ast }(G;\Sigma ),C(X)\bigr).
$$

The space $X$ is compact because $A$ is unital; see Proposition 5.11
and Theorem 5.9 of {cite}`Renault2008`.

If $G$ is not compact, {prf:ref}`lem-nrl-diagonal-slow-functions` gives $f_{n}\in C(X,[0,1])$ and $\gamma _{n}\in G$ satisfying {eq}`eq-nrl-diagonal-slow-functions-values` and {eq}`eq-nrl-diagonal-slow-functions-variation`. Put

$$
d_{n}:=\mathrm{exp}(i\pi f_{n})\in U(D).
$$

The lemma makes $(f_{n})$ central in $A$, and the estimate

$$
\Vert \lbrack \mathrm{exp}(i\pi f_{n}),a]\Vert \leq \pi \Vert \lbrack
f_{n},a]\Vert
$$

shows that $(d_{n})$ is central. Hence

$$
\mathrm{Ad}(d_{n})\longrightarrow \mathrm{id}_{A}\quad \text{point-norm}.
$$

As observed in the proof of {prf:ref}`lem-nrl-diagonal-slow-functions`, every $z\in U(ZA)$ is constant on $G$-orbits, so

$$
z(s(\gamma _{n}))=z(r(\gamma _{n})).
$$

Equations {eq}`eq-nrl-diagonal-slow-functions-values` and the definition of $d_{n}$ therefore give

$$
\mathrm{dist}\bigl(d_{n},U(ZA)\bigr)\geq \sqrt{2}.
$$ (eq-nrl-diagonal-relative-inner-far-from-center)

By {eq}`eq-nrl-diagonal-relative-inner-far-from-center`, the central sequence $(d_{n})$ is not trivial: there are no $z_{n}\in U(ZA)$ with $\Vert
d_{n}-z_{n}\Vert \rightarrow 0$. Thus condition (2)(b) of {prf:ref}`prop-nrl-relative-phillips-masa` fails, and that proposition gives $\ell _{\mathrm{Aut}}(A|D)\neq 0$, contradicting (1). It follows that $G$ is
compact. Since $X$ is compact, this is equivalent to properness of $G$. The
groupoid $G$ is proper, hence amenable and therefore measurewise amenable
(Corollary 2.1.17 and Proposition 3.3.5 of {cite}`AnantharamanDelarocheRenault2000`).
Hence the full and reduced C*-algebras of the associated Fell line bundle
agree (Theorem 1 of {cite}`SimsWilliams2013`), and the continuous-trace
theorem for twisted principal groupoids, which concerns the full twisted
algebra, now implies that $A$ has continuous trace (Theorem 4.2 of {cite}`MuhlyWilliams1992`). This proves (1)$\Rightarrow $(3).

(3)$\Rightarrow $(2). By the Akemann–Pedersen characterisation, every
central sequence in the separable continuous-trace C*-algebra $A$ is trivial
(Theorem 2.4 of {cite}`AkemannPedersen1979`). In particular, if $(u_{n})$ is a
central sequence of unitaries in $U(A)$, there are $c_{n}\in ZA$ with $\Vert u_{n}-c_{n}\Vert \rightarrow 0$; for all sufficiently large $n$ the
element $c_{n}$ is invertible, and its polar unitary $z_{n}:=c_{n}|c_{n}|^{-1}$ belongs to $U(ZA)$ and satisfies $\Vert
u_{n}-z_{n}\Vert \rightarrow 0$. Thus every central sequence of unitaries in
$U(A)$ is trivial. Applying {prf:ref}`prop-nrl-relative-phillips` with $B:=A$, so that $U(A|B)=U(A)$ and $\mathrm{Aut}(A|B)=\mathrm{Aut}(A)$, we
conclude that $\mathrm{Inn}(A)$ is point-norm closed in $\mathrm{Aut}(A)$,
that is, $\ell _{\mathrm{Aut}}(A)=0$.
:::

:::{prf:remark}
:label: rem-nrl-equivalence-recovers-theorem-lupini-derivation

The equivalence of (2) and (3) recovers (Theorem 8.3 of {cite}`LupiniDerivationLength2026v3`); the proof of (3)$\Rightarrow $(2) via {prf:ref}`prop-nrl-relative-phillips` is a rendering of the argument of Theorem 3.1 of {cite}`Phillips1987`.
:::

(sec-nrl-small-values-bounds)=
### Small value bounds

The previous subsection settled the value $0$. We now turn to the next
value, $1/2$. By {prf:ref}`cor-nrl-automorphism-main` one always has $\ell _{\mathrm{Aut}}(A|D)\leq \ell _{\mathrm{Aut}}(A)$, so the question is
which small values can occur; the result below shows that when the absolute
length equals $1/2$, both the $D$-fixed and $D$-invariant lengths equal $1/2$
as well. In other words, passage from $A$ to the Cartan pair $(A,D)$ cannot
make either automorphism length drop from $1/2$ to $0$.

The mechanism is dynamical. An algebra of automorphism length $1/2$ has only
inner derivations but fails to have continuous trace, so the
Akemann–Elliott–Pedersen decomposition exhibits an infinite-dimensional
simple unital central summand. The groupoid model of that summand is minimal
with infinite unit space, and the slowly varying functions supplied by {prf:ref}`lem-nrl-diagonal-slow-functions` produce a nontrivial central sequence of
unitaries lying inside the diagonal. By {prf:ref}`prop-nrl-relative-phillips` this already forces the $D$-invariant length to be
positive, and the inequality above then pins it to $1/2$.

:::{prf:proposition} $D$-fixed and $D$-invariant Cartan half rigidity
:label: prop-nrl-cartan-half-length-rigidity

Let $A$ be a separable unital
C*-algebra and let $D\subseteq A$ be a Cartan subalgebra. If

$$
\ell _{\mathrm{Aut}}(A)=\frac{1}{2},
$$

then

$$
\ell_{\mathrm{aut}}(A)=0, \qquad \ell _{\mathrm{Aut}}^{D}(A) =\ell _{\mathrm{Aut}}(A|D) =\ell _{\mathrm{Aut}}(A)=\frac12.
$$
:::

:::{prf:proof}
By Theorems 8.3 and 8.4 of {cite}`LupiniDerivationLength2026v3`, every bounded $\ast $-derivation of $A$ is inner, while $A$ does not have continuous trace. The
Akemann–Elliott–Pedersen characterisation (Theorem 8.1 of {cite}`LupiniDerivationLength2026v3`) therefore writes $A$ as the direct sum of a
continuous-trace algebra and a $c_{0}$-direct sum of simple C*-algebras.
Since $A$ is unital, only finitely many nonzero simple summands occur. Thus

$$
A=C\oplus\bigoplus_{j=1}^{m}A_{j},
$$ (eq-nrl-cartan-half-finite-decomposition)

where $C$ has continuous trace and the $A_{j}$ are simple unital
C*-algebras. At least one $A_{j}$ is infinite-dimensional: otherwise all the
$A_{j}$ are matrix algebras and {eq}`eq-nrl-cartan-half-finite-decomposition`
has continuous trace, contrary to the choice of $A$.

Fix an infinite-dimensional simple summand, let $p\in ZA$ be its unit, and
put

$$
A_{0}:=pA,\qquad D_{0}:=pD.
$$

Since $D$ is a masa, $ZA\subseteq D$, so $p\in D$. The subalgebra $D_{0}$
is Cartan in $A_{0}$. Indeed, maximal abelianness passes to a central
summand, a faithful conditional expectation $E:A\rightarrow D$ restricts to
a faithful conditional expectation $A_{0}\rightarrow D_{0}$, and $px\in
N(A_{0}|D_{0})$ whenever $x\in N(A|D)$. Multiplying the dense linear span of
$N(A|D)$ by $p$ proves regularity.

Apply Renault's reconstruction theorem to $(A_{0},D_{0})$. There are a
second-countable locally compact Hausdorff topologically principal étale
groupoid $G$, a twist $\Sigma$ over $G$, and an identification

$$
(A_{0},D_{0})\cong\bigl(C_{r}^{\ast}(G;\Sigma),C(X)\bigr), \qquad X:=G^{(0)}.
$$

The space $X$ is compact because $A_{0}$ is unital; see Proposition 5.11 and Theorem 5.9 of {cite}`Renault2008`. Furthermore, $G$ is
minimal: reduction to a nonempty proper invariant open subset of $X$ would
give a nonzero proper ideal of $C_{r}^{\ast}(G;\Sigma)$, contrary to the
simplicity of $A_{0}$.

The space $X$ is infinite. Otherwise, topological principality would imply
that every unit has trivial isotropy, while minimality would make $G$ a
finite transitive principal groupoid. Its twisted C*-algebra would then be
finite-dimensional, contrary to the choice of $A_{0}$. Choose a unit $x\in X$
with trivial isotropy. Its orbit is dense by minimality and hence is
infinite. {prf:ref}`lem-nrl-diagonal-slow-functions`(2) therefore gives $f_n\in
C(X,[0,1])$ and $\gamma_n\in G$ satisfying {eq}`eq-nrl-diagonal-slow-functions-values` and {eq}`eq-nrl-diagonal-slow-functions-variation`.

Put

$$
d_{n}:=\mathrm{exp}(i\pi f_{n})\in U(D_{0}).
$$

The last part of {prf:ref}`lem-nrl-diagonal-slow-functions` makes $(f_n)$
central in $A_0$. The functional-calculus commutator estimate

$$
\Vert[\mathrm{exp}(i\pi f_n),a]\Vert\leq\pi\Vert[f_n,a]\Vert
$$

therefore shows that $(d_n)$ is central as well. On the other hand, {eq}`eq-nrl-diagonal-slow-functions-values` gives

$$
d_{n}(s(\gamma _{n}))=-1,\qquad d_{n}(r(\gamma _{n}))=1.
$$

Since $A_{0}$ is simple, $ZA_{0}=\mathbb{C}p$, and therefore

$$
\mathrm{dist}(d_{n},\mathbb{T}p)\geq\sqrt{2},
$$ (eq-nrl-cartan-half-far-from-scalars)

because

$$
\max\{|1-\lambda|,|-1-\lambda|\}\geq\sqrt{2} \qquad(\lambda\in\mathbb{T}).
$$

Define

$$
u_{n}:=d_{n}+(1-p)\in U(D).
$$

Then

$$
\mathrm{Ad}(u_{n})\longrightarrow \mathrm{id}_{A}\quad \text{point-norm}.
$$ (eq-nrl-cartan-half-relative-inner-to-identity)

For every $z\in U(ZA)$, the element $pz$ is of the form $\lambda p$ for
some $\lambda \in \mathbb{T}$, because $A_{0}$ is simple. Hence {eq}`eq-nrl-cartan-half-far-from-scalars` gives

$$
\mathrm{dist}(u_{n},U(ZA))\geq \sqrt{2}.
$$ (eq-nrl-cartan-half-relative-far-from-center)

Equations {eq}`eq-nrl-cartan-half-relative-inner-to-identity` and {eq}`eq-nrl-cartan-half-relative-far-from-center` exhibit a nontrivial central
sequence of unitaries in $U(D)$. {prf:ref}`prop-nrl-relative-phillips`
therefore gives

$$
\ell _{\mathrm{Aut}}(A|D)>0.
$$

{prf:ref}`cor-nrl-automorphism-main` gives

$$
0<\ell _{\mathrm{Aut}}(A|D)\leq\ell _{\mathrm{Aut}}(A)=\frac{1}{2}.
$$

Since $1/2$ is the only strictly positive phantom length not exceeding $1/2$, the desired equality follows.

The same witnesses already show that the $D$-fixed length is positive.
Indeed, $u_n\in U(D)$, $\mathrm{Ad}(u_n)\to\mathrm{id}_{A}$, and {eq}`eq-nrl-cartan-half-relative-far-from-center` says that $[u_n]$ does not
converge to $[1]$ in $U(D)/U(ZA)$. If $\mathrm{Inn}^{D}(A)$ were
point-norm closed in $\mathrm{Aut}^{D}(A)$, the continuous bijective
homomorphism

$$
U(D)/U(ZA)\longrightarrow\mathrm{Inn}^{D}(A), \qquad [u]\longmapsto\mathrm{Ad}(u),
$$

would be a homeomorphism by the open mapping theorem for Polish groups, a
contradiction. Therefore

$$
0<\ell_{\mathrm{Aut}}^{D}(A) \leq\ell_{\mathrm{Aut}}(A|D) =\tfrac12,
$$

so both relative automorphism lengths are $1/2$. Finally, Theorems 8.3
and 8.4 of {cite}`LupiniDerivationLength2026v3` gives $\ell_{\mathrm{aut}}(A)=0$.
:::

(sec-nrl-the-initial-fractional-values)=
### The initial fractional values

{prf:ref}`thm-nrl-relative-first-dichotomy` simultaneously treats the $D$-fixed and $D$-invariant automorphism groups. In particular, for every
Cartan pair $(A,D)$,

$$
\ell_{\mathrm{Aut}}^{D}(A)\leq\frac12 \quad\Longleftrightarrow\quad \ell_{\mathrm{Aut}}(A|D)\leq\frac12 \quad\Longleftrightarrow\quad \ell_{\mathrm{aut}}(A|D)=0.
$$ (eq-nrl-relative-first-level-alignment)

This is the fixed and invariant relative analogue of Theorem 8.4 of {cite}`LupiniDerivationLength2026v3`. Its key analytic input is the
uncountable-return-time theorem of Kadison–Lance–Ringrose, used in {prf:ref}`lem-nrl-relative-exponential-identities`.

:::{prf:proof}

*Proof of {prf:ref}`thm-nrl-no-relative-refined-half`.* If either relative automorphism length had one of the displayed values,
{prf:ref}`thm-nrl-relative-first-dichotomy` would give
$\mathrm{out}(A|D)\neq0$.
{prf:ref}`prop-nrl-relative-outer-diagonal-ape` gives the diagonal APE
property, so {prf:ref}`prop-nrl-diagonal-ape-complexity` makes both
relative inner automorphism subgroups non-$\boldsymbol{\Sigma}^0_3$.
Both displayed fractional values place the corresponding denominator in
$\boldsymbol{\Sigma}^0_3$: for $1/2+\varepsilon$ because
$D(\boldsymbol{\Pi}^0_2)\subseteq\boldsymbol{\Sigma}^0_3$, and for
$3/2-\varepsilon$ because an exact value $3/2-\varepsilon$ puts the
denominator in $\Gamma_{3/2-\varepsilon}\setminus\Gamma_1
=\boldsymbol{\Sigma}^0_3\setminus\boldsymbol{\Pi}^0_3$. This is a
contradiction.
{prf:ref}`thm-nrl-relative-forward-comparison` therefore gives the first
inequality in {eq}`eq-nrl-cartan-forward-comparison`; the second is
{prf:ref}`prop-nrl-relative-basic-comparisons`(1).
:::

The bounded lifting argument in
{prf:ref}`prop-nrl-relative-outer-diagonal-ape` applies whenever the
relative outer derivation space is nonzero, without assuming that a
given outer derivation lies outside the norm closure of the inner
derivations. Its separation estimate uses the image of a
fixed bounded ball of continuous transfer functions. This is the
additional input that excludes the lower fractional value and gives the
unconditional Cartan equality in {eq}`eq-nrl-cartan-high-five-lengths`.

:::{prf:proof}

*Proof of {prf:ref}`thm-nrl-prime-nonsimple-diagonal-ape`.* By Dixmier's primitivity theorem, the separable prime algebra $A$ is
primitive (3.9.1(c) of {cite}`Dixmier1977`). Choose a nonzero
proper ideal $K\triangleleft A$. Every Cartan inclusion has the
ideal-intersection property (Remark 4.5 of {cite}`BrownFullerPittsReznikoff2024`), so $K\cap
D\neq0$. {prf:ref}`prop-nrl-primitive-quotient-visibility`, applied with $P=0$, gives the result.
:::

:::{prf:corollary} Lengths for prime Cartan pairs
:label: cor-nrl-prime-refined-half-exclusion

Let $A$ be a separable unital prime
C*-algebra, and let $D\subseteq A$ be a Cartan subalgebra. The two relative
lengths are $0$ when $A$ is finite-dimensional, both are $1/2$ when $A$ is
simple and infinite-dimensional, and both are at least $1$ when $A$ is
nonsimple.
:::

:::{prf:proof}
The nonsimple case is {prf:ref}`thm-nrl-prime-nonsimple-diagonal-ape`.
Suppose that $A$ is simple. The Akemann–Elliott–Pedersen decomposition, in
the form of Theorem 8.1 of {cite}`LupiniDerivationLength2026v3`, shows that every
bounded $\ast$-derivation of $A$ is inner. If $A$ is finite-dimensional,
then its absolute automorphism length is zero and hence so are the two
relative lengths. If $A$ is infinite-dimensional, then it is not continuous
trace, so (Theorems 8.3 and 8.4 of {cite}`LupiniDerivationLength2026v3`) gives

$$
\ell_{\mathrm{Aut}}(A)=\frac12.
$$

{prf:ref}`prop-nrl-cartan-half-length-rigidity` then gives

$$
\ell_{\mathrm{Aut}}^{D}(A)=\ell_{\mathrm{Aut}}(A|D)=\frac12.
$$
:::

:::{prf:corollary} Finite sums of prime Cartan pairs
:label: cor-nrl-finite-prime-sum-refined-half-exclusion

Let $A$ be a finite
direct sum of separable unital prime C*-algebras, and let $D\subseteq A$ be
a Cartan subalgebra. If every prime summand is simple, both relative
automorphism lengths are at most $1/2$. If some prime summand is nonsimple, $(A,D)$ has the diagonal APE property and both relative automorphism lengths
are at least $1$.
:::

:::{prf:proof}
The central summand projections belong to $D$, so $(A,D)$ is the finite
direct sum of the corresponding prime Cartan pairs $(A_r,D_r)$. If some $A_r$
is nonsimple, {prf:ref}`thm-nrl-prime-nonsimple-diagonal-ape` provides
diagonal APE sequences in that summand. Embedding them in $A$ gives the
diagonal APE property for $(A,D)$, and hence both relative lengths are at
least $1$.

If every $A_r$ is simple, every bounded $\ast$-derivation of $A$ is inner by
the Akemann–Elliott–Pedersen decomposition (Theorem 8.1 of {cite}`LupiniDerivationLength2026v3`). A derivation preserving $D$ restricts to a
derivation of the commutative algebra $D$, hence vanishes there; an inner
implementer therefore commutes with $D$ and belongs to $D$. Thus $\mathrm{aut}(A|D)=\mathrm{inn}(A|D)$, and {prf:ref}`lem-nrl-no-derivation` gives $\ell_{\mathrm{Aut}}(A|D)\leq1/2$. The equivalence {eq}`eq-nrl-relative-first-level-alignment` gives the same conclusion for the $D$-fixed length.
:::

:::{prf:corollary} Regular primitive quotients
:label: cor-nrl-regular-primitive-refined-half-exclusion

Let $(A,D)$ be a
separable unital Cartan pair. If $P\in\mathrm{Prim}(A)$ is a regular,
nonmaximal ideal, then $(A,D)$ has the diagonal APE property. In particular,
both relative automorphism lengths are at least $1$.
:::

:::{prf:proof}
Brown–Fuller–Pitts–Reznikoff's quotient theorem says that $q_P(D)\subseteq A/P$ is a Cartan inclusion (Theorem 4.8 of {cite}`BrownFullerPittsReznikoff2024`). Nonmaximality of $P$ makes $A/P$ nonsimple. A nonzero
proper ideal $K\triangleleft A/P$ therefore satisfies $K\cap q_P(D)\neq0$ by
the ideal-intersection property. {prf:ref}`prop-nrl-primitive-quotient-visibility` applies. The last assertion follows
from {prf:ref}`prop-nrl-diagonal-ape-complexity`.
:::

(sec-nrl-small-value-examples)=
### Examples and realisation of the five small-value pairs

We now realise all five small-value pairs in {prf:ref}`cor-nrl-small-values-summary`. The examples also show that residual topological
principality cannot be omitted from {prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero`, even for a compact amenable Weyl
groupoid with trivial exact twist and nuclear C*-algebra.

Let $X=[-1,1]$, let $\varphi(x)=-x$, and put

$$
A_{\varphi}:=C(X)\rtimes_{\varphi}\mathbb{Z}/2\mathbb{Z}, \qquad
D_{\varphi}:=C(X).
$$ (eq-nrl-reflection-pair)

Write $v=v^{\ast}=v^{-1}$ for the canonical implementing unitary, so that $vfv=\varphi(f)$ and $A_{\varphi}=D_{\varphi}+D_{\varphi}v$. There is a concrete
realisation

$$
A_{\varphi}\cong \{F\in C([0,1],M_2):F(0)\in C^{\ast}(J)\}, \qquad J=\begin{pmatrix}
0 & 1 \\
1 & 0\end{pmatrix},
$$ (eq-nrl-reflection-matrix-model)

under which

$$
f+gv\longmapsto \left(t\longmapsto
\begin{pmatrix}
f(t) & g(t) \\
g(-t) & f(-t)\end{pmatrix}\right).
$$

The equalities between the diagonal entries, and between the off-diagonal
entries, at zero are precisely the condition $F(0)\in C^{\ast}(J)$. This
proves surjectivity of the displayed model; faithfulness follows from the
regular representations of the finite-group crossed product.

The subalgebra $D_{\varphi}$ is a masa: a section commuting with it is
diagonal at every $t>0$, hence everywhere, and its value at zero is scalar.
Taking diagonal matrix entries gives a faithful conditional expectation onto
$D_{\varphi}$. Every element of $D_{\varphi}$ or $D_{\varphi}v$ is a
normaliser, so the inclusion is regular. Thus $(A_{\varphi},D_{\varphi})$ is a
Cartan pair. Its Weyl groupoid is $X\rtimes_{\varphi}\mathbb{Z}/2\mathbb{Z}$:
the action is topologically free, since its nonidentity element fixes only $0 $, and its transformation groupoid agrees with its groupoid of germs. This
is also the groupoid obtained from Cartan reconstruction (Section 5 of {cite}`Renault2008`). It is compact and amenable. For every invariant open $U\subseteq X$, the kernel of the restriction to $X\setminus U$ consists
precisely of $f+gv$ with $f,g\in C_0(U)$, so the trivial twist is exact.
Moreover, evaluation at zero in {eq}`eq-nrl-reflection-matrix-model`
gives an extension with ideal $C_0((0,1],M_2)$ and quotient $C^{\ast}(J)$,
both nuclear; hence $A_{\varphi}$ is nuclear. The reduction to the closed
invariant singleton $\{0\}$ is the nontrivial group $\mathbb{Z}/2\mathbb{Z}$, so the groupoid is not residually topologically principal.

:::{prf:proposition}
:label: prop-nrl-reflection-lengths

For the pair {eq}`eq-nrl-reflection-pair`, one has

$$
\mathrm{out}(A_{\varphi}|D_{\varphi})=0, \qquad \mathrm{out}(A_{\varphi})\neq0,
$$

and

$$
\bigl(\ell_{\mathrm{aut}}(A_{\varphi}|D_{\varphi}), \ell_{\mathrm{aut}}(A_{\varphi}), \ell_{\mathrm{Aut}}^{D_{\varphi}}(A_{\varphi}), \ell_{\mathrm{Aut}}(A_{\varphi}|D_{\varphi}), \ell_{\mathrm{Aut}}(A_{\varphi})\bigr) =(0,1,0,0,1).
$$
:::

:::{prf:proof}
Let $\delta$ be a bounded $\ast$-derivation preserving $D_{\varphi}$. Its
restriction to this commutative algebra is zero. Put $c:=\delta(v)v$.
Differentiating $vb=\varphi(b)v$ shows that $c$ commutes with $D_{\varphi}$,
so maximal abelianness gives $c\in D_{\varphi}$. Differentiating $v^2=1$ also
gives

$$
c^{\ast}=-c,\qquad \varphi(c)=-c.
$$

Consequently $[c/2,v]=cv=\delta(v)$, and $\mathrm{ad}(c/2)$ agrees with $\delta$ on $D_{\varphi}$ and $v$. Thus every such derivation is inner.

For an absolute outer derivation, use {eq}`eq-nrl-reflection-matrix-model`
and define

$$
\Delta(F)(t):=[i\sin(1/t)J,F(t)]\quad(t>0), \qquad \Delta(F)(0):=0.
$$

Since $F(0)$ commutes with $J$,

$$
\Vert\Delta(F)(t)\Vert \leq2\Vert F(t)-F(0)\Vert\longrightarrow0.
$$

Hence $\Delta$ is a bounded $\ast$-derivation of $A_{\varphi}$. If $\Delta=\mathrm{ad}(k)$ for $k\in i(A_{\varphi})_{\mathrm{sa}}$, surjectivity of
evaluation onto $M_2$ at each $t>0$ forces $k(t)-i\sin(1/t)J$ to be scalar.
Taking the $(1,2)$ entry gives $k_{12}(t)=i\sin(1/t)$, contradicting
continuity at zero. Thus $\Delta$ is outer. {prf:ref}`thm-nrl-main-derivation`
now gives the derivation-length pair $(0,1)$.

Every unitary normaliser of $D_{\varphi}$ has the form

$$
w=bv^{\epsilon},\qquad b\in U(D_{\varphi}),\quad\epsilon\in\{0,1\}.
$$

Indeed, in each positive fibre it is either diagonal or antidiagonal; this
type is locally constant on the connected interval $(0,1]$. The boundary
condition then gives the displayed form. Suppose that $(w_n)$ is central,
and write $w_n=b_nv^{\epsilon_n}$. Testing on the coordinate function $x\mapsto x$ forces $\epsilon_n=0$ eventually. Testing $b_n$ on $v$ gives $\Vert b_n-\varphi(b_n)\Vert\to0$. The functions

$$
c_n:=\tfrac12\bigl(b_n+\varphi(b_n)\bigr) \in
D_{\varphi}^{\varphi}=ZA_{\varphi}
$$

therefore satisfy $\Vert c_n-b_n\Vert\to0$. For all sufficiently large $n$,
their polar unitaries belong to $U(ZA_{\varphi})$ and approximate $b_n$ in
norm. {prf:ref}`prop-nrl-relative-phillips` gives $\ell_{\mathrm{Aut}}(A_{\varphi}|D_{\varphi})=0$, and the fixed length is zero as well.

{prf:ref}`lem-nrl-upper-bound-automorphism`(2) now gives $\ell_{\mathrm{Aut}}(A_{\varphi})\leq1$. The outer derivation and Theorem 8.4 of {cite}`LupiniDerivationLength2026v3` force this length to be greater than $1/2$, while
(Corollary 8.5 of {cite}`LupiniDerivationLength2026v3`) excludes the value $1/2+\varepsilon$. Thus
$\ell_{\mathrm{Aut}}(A_{\varphi})=1$.
:::

By {prf:ref}`prop-nrl-diagonal-ape-complexity`, the reflection pair has
no diagonal APE property. Thus conditions (2)–(9) of {prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero` hold for this pair, whereas
condition (1) and the concluding derivation-length equality fail. Exactness of
the twist, even together with nuclearity, therefore does not replace
residual topological principality in that theorem.

A countable version of the reflection construction also separates the fixed
and invariant automorphism lengths.

:::{prf:proposition}
:label: prop-nrl-countable-reflection-lengths

Let $X_0=\{0\}\cup\{\pm1/n:n\geq1\}$, let $\varphi(x)=-x$, and put

$$
A_0:=C(X_0)\rtimes_{\varphi}\mathbb{Z}/2\mathbb{Z}, \qquad D_0:=C(X_0).
$$

Then $(A_0,D_0)$ is a nuclear Cartan pair with compact amenable Weyl
groupoid and trivial exact twist, and

$$
\bigl(\ell_{\mathrm{aut}}(A_0|D_0),\ell_{\mathrm{aut}}(A_0), \ell_{\mathrm{Aut}}^{D_0}(A_0), \ell_{\mathrm{Aut}}(A_0|D_0),\ell_{\mathrm{Aut}}(A_0)\bigr) =(0,1,0,\tfrac12,1).
$$
:::

:::{prf:proof}
The action is topologically free, since the fixed-point set of its
nonidentity element is the nonisolated singleton $\{0\}$. The masa,
regularity, expectation and exactness checks are the same as for {eq}`eq-nrl-reflection-pair`. The matrix model is now

$$
A_0\cong\{(F_n):F_n\in M_2,\quad F_n\longrightarrow F_{\infty}\in
C^{\ast}(J)\}.
$$ (eq-nrl-countable-reflection-matrix-model)

Explicitly, $f+gv$ has $n$th coordinate

$$
\begin{pmatrix}
f(1/n) & g(1/n) \\
g(-1/n) & f(-1/n)\end{pmatrix},
$$

and limiting value $f(0)1+g(0)J$. The extension given by the limiting value
has ideal $c_0(\mathbb{N},M_2)$ and quotient $C^{\ast}(J)$, proving
nuclearity. The Weyl groupoid is again the compact amenable transformation
groupoid.

The calculation with $c=\delta(v)v$ in the preceding proof gives $\mathrm{out}(A_0|D_0)=0$. In {eq}`eq-nrl-countable-reflection-matrix-model`, put

$$
\Delta(F)_n:=[i(-1)^nJ,F_n],\qquad \Delta(F)_{\infty}:=0.
$$

The estimate

$$
\Vert\Delta(F)_n\Vert\leq2\Vert F_n-F_{\infty}\Vert\longrightarrow0
$$

shows that this defines a bounded $\ast$-derivation. An inner implementer
would have $(1,2)$ entry $i(-1)^n$ in the $n$th coordinate, which is
incompatible with convergence. Thus $\mathrm{out}(A_0)\neq0$, and {prf:ref}`thm-nrl-main-derivation` gives the derivation-length pair $(0,1)$.

A $D_0$-fixed automorphism is determined by $\alpha(v)=cv$, where $c\in
C(X_0,\mathbb{T})$ and $c\varphi(c)=1$. Conversely, these relations define
such an automorphism. Point-norm convergence is uniform convergence of $c$,
since these automorphisms fix $D_0$ and $A_0=D_0+D_0v$. The automorphism is
inner precisely when $c(0)=1$. Indeed, an inner implementer must lie in $U(D_0)$ by maximal abelianness, and $c=u\varphi(u)^{\ast}$ then gives $c(0)=1$. Conversely, when $c(0)=1$, define

$$
u(1/n):=c(1/n),\qquad u(-1/n):=1,\qquad u(0):=1.
$$

This is continuous and satisfies $c=u\varphi(u)^{\ast}$. Consequently $\mathrm{Inn}^{D_0}(A_0)$ is closed in $\mathrm{Aut}^{D_0}(A_0)$, and $\ell_{\mathrm{Aut}}^{D_0}(A_0)=0$.

Let $p_n\in D_0$ be the characteristic function of $\{\pm1/n\}$, and put $w_n:=1-p_n+p_nv$. These are unitary normalisers commuting with $v$. For $f\in C(X_0)$,

$$
\Vert[w_n,f]\Vert=|f(1/n)-f(-1/n)|\longrightarrow0,
$$

so $(w_n)$ is central. Its $n$th matrix coordinate is $J$, whereas the $n$th
coordinate of every central unitary is scalar. Hence

$$
\mathrm{dist}(w_n,U(ZA_0))\geq \inf_{|z|=1}\Vert J-z1\Vert=\sqrt2.
$$

{prf:ref}`prop-nrl-relative-phillips` makes $\ell_{\mathrm{Aut}}(A_0|D_0)$
positive, and {prf:ref}`thm-nrl-relative-first-dichotomy` bounds it by $1/2$.
It is therefore $1/2$. Finally, {prf:ref}`lem-nrl-upper-bound-automorphism`(2) bounds the absolute length by $1$, and the outer derivation, together
with Theorem 8.4 and Corollary 8.5 of {cite}`LupiniDerivationLength2026v3`, makes it $1$.
:::

:::{prf:proposition}
:label: prop-nrl-five-small-value-realizations

Each of the following five
pairs is realised by a separable unital Cartan pair:

$$
(0,0),\qquad (0,1),\qquad \left(\tfrac12,\tfrac12\right),\qquad
\left(\tfrac12,1\right),\qquad (1,1),
$$

where the coordinates are $(\ell_{\mathrm{Aut}}(A|D),\ell_{\mathrm{Aut}}(A))$.
:::

:::{prf:proof}
The following table gives the examples. Here $D_2$ is the diagonal masa of $M_2$, and a tilde denotes minimal unitisation.

:::{list-table}
:header-rows: 1

* - Lengths
  - Cartan pair
* - $(0,0)$
  - $(M_2,D_2)$
* - $(0,1)$
  - $(A_{\varphi},D_{\varphi})$
* - $(\tfrac12,\tfrac12)$
  - CAR algebra with its canonical tensor diagonal
* - $(\tfrac12,1)$
  - $(A_0,D_0)$
* - $(1,1)$
  - $(\widetilde{c_0(\mathbb{N},M_2)}, \widetilde{c_0(\mathbb{N},D_2)}) $
:::

The finite-dimensional row is immediate. The two reflection rows are
{prf:ref}`prop-nrl-reflection-lengths` and {prf:ref}`prop-nrl-countable-reflection-lengths`. The CAR algebra is simple, unital
and infinite-dimensional. Its bounded derivations are inner, and it is not
continuous trace, so (Theorems 8.3 and 8.4 of {cite}`LupiniDerivationLength2026v3`)
gives absolute automorphism length $1/2$; {prf:ref}`prop-nrl-cartan-half-length-rigidity` then gives the same relative length.

For the last row, put

$$
A:=\widetilde{c_0(\mathbb{N},M_2)},\qquad D:=\widetilde{c_0(\mathbb{N},D_2)}.
$$

The coordinatewise diagonal expectation is faithful, the matrix units in
individual summands are normalisers, and the relative commutant is $D$. Thus
$D$ is Cartan. Let $e_n$ be the first-coordinate rank-one projection in the $n$th summand. Given a dense sequence $(a_j)$ in $\mathrm{Ball}(A)$, choose
distinct $n(k)$ such that

$$
\Vert[e_{n(k)},a_j]\Vert\leq2^{-k}\qquad(j\leq k).
$$

This is possible because every element of $A$ has matrix coordinates
converging to a scalar matrix. These projections are orthogonal, and
evaluation at the $n(k)$th coordinate is an irreducible representation which
kills the other projections and satisfies

$$
\inf_{t\in\mathbb{R}}\Vert e_{11}-t1_{M_2}\Vert=\tfrac12.
$$

{prf:ref}`lem-nrl-diagonal-ape-separation`(2) gives the diagonal APE property,
and {prf:ref}`prop-nrl-diagonal-ape-complexity` gives $\ell_{\mathrm{Aut}}(A|D)\geq1$.

To compute the absolute length, bounded $\ast$-derivations of $A$ preserve
the individual matrix summands and are implemented there by unique traceless
self-adjoint matrices $h_n$ through $\mathrm{ad}(ih_n)$. The implementing
sequence is uniformly bounded, since

$$
\Vert\mathrm{ad}(ih_n)\Vert=2\Vert h_n\Vert
$$

by Stampfli's norm formula {cite}`Stampfli1970`, the distance from a
traceless self-adjoint element of $M_{2}$ to the scalars being its norm.
Conversely, every bounded sequence of such matrices implements a bounded $\ast$-derivation of $A$ coordinatewise. This derivation is inner precisely
when $h_n\to0$: the traceless parts of the coordinates of an element of $A$
tend to zero, and a null sequence itself belongs to $A$. It follows that
inner derivations form a norm-closed proper subspace of the bounded $\ast$-derivations. The absolute first-level criterion (Theorem 8.4 of {cite}`LupiniDerivationLength2026v3`) therefore gives $\ell_{\mathrm{Aut}}(A)=1$. The
inequality $\ell_{\mathrm{Aut}}(A|D)\leq\ell_{\mathrm{Aut}}(A)$ completes
the last row.
:::

Together with {prf:ref}`thm-nrl-no-relative-refined-half`, these examples
give a complete classification of the $D$-invariant–absolute pairs at and
below the first level.

(sec-nrl-small-values-summary)=
### Summary at the first two levels

We conclude by collecting the results of this section, together with those
of [](#sec-nrl-relative-length) and [](#sec-nrl-inner-exactness),
into a single statement about the small values of the phantom and Borel
lengths of $\mathrm{Out}(A)$ and $\mathrm{Out}(A|D)$. Recall that $\ell _{\mathrm{Aut}}(A)=\ell _{\mathrm{Ph}}\bigl(\mathrm{Out}(A)\bigr)$ and $\ell _{\mathrm{Aut}}(A|D)=\ell _{\mathrm{Ph}}\bigl(\mathrm{Out}(A|D)\bigr)$. The
point of part (1) is that at or below the first level the phantom and Borel
lengths coincide, so that the entire small-value analysis can be carried out
with either of them.

:::{prf:corollary}
:label: cor-nrl-small-values-summary

Let $A$ be a separable unital C*-algebra
and let $D\subseteq A$ be a Cartan subalgebra.

1. The four conditions

   $$
   \ell _{\mathrm{Aut}}(A|D)\leq 1,\qquad \ell _{\mathrm{Aut}}(A)\leq 1,\qquad
   \ell _{\boldsymbol{\Delta }}\bigl(\mathrm{Out}(A|D)\bigr)\leq 1,\qquad \ell
   _{\boldsymbol{\Delta }}\bigl(\mathrm{Out}(A)\bigr)\leq 1
   $$

   are equivalent, and when they hold the phantom and Borel lengths agree:

   $$
   \ell _{\boldsymbol{\Delta }}\bigl(\mathrm{Out}(A|D)\bigr)=\ell _{\mathrm{Aut}}(A|D)\text{,}\qquad \ell _{\boldsymbol{\Delta }}\bigl(\mathrm{Out}(A)\bigr)=\ell _{\mathrm{Aut}}(A)\text{.}
   $$
2. Suppose that these conditions hold. Then

   $$
   \ell _{\mathrm{Aut}}(A|D)\leq \ell _{\mathrm{Aut}}(A)\in \left\{
   0,1/2,1\right\}, \qquad \ell_{\mathrm{Aut}}(A|D)\in\{0,1/2,1\},
   $$

   and

   $$
   \bigl(\ell _{\mathrm{Aut}}(A|D),\ell _{\mathrm{Aut}}(A)\bigr)\in \left\{
   (0,0),\ (0,1),\ (1/2,1/2),\ (1/2,1),\ (1,1)\right\} \text{.}
   $$

   The pair $(0,1/2)$ is excluded by half-length rigidity. All five listed
   pairs occur by {prf:ref}`prop-nrl-five-small-value-realizations`.
3. If $D$ is a C*-diagonal, then

   $$
   \ell _{\mathrm{Aut}}(A|D)=0\quad \Longleftrightarrow \quad \ell _{\mathrm{Aut}}(A)=0\quad \Longleftrightarrow \quad A\text{ has continuous trace;}
   $$

   in particular the pair $(0,1)$ does not occur for a C*-diagonal.
4. Suppose that the Weyl groupoid of $(A,D)$ is residually topologically
   principal and admits some exact twist. Then, with no restriction on the size
   of the lengths,

   $$
   \ell _{\mathrm{Aut}}(A|D)=\ell _{\mathrm{Aut}}(A)\qquad \text{and}\qquad
   \ell _{\boldsymbol{\Delta }}\bigl(\mathrm{Out}(A|D)\bigr)=\ell _{\boldsymbol{\Delta }}\bigl(\mathrm{Out}(A)\bigr)\text{.}
   $$

   The only pairs occurring in this class with the common length at most $1$
   are $(0,0)$, $\left( 1/2,1/2\right) $ and $(1,1)$.
:::

:::{prf:proof}
$D$ is a regular masa and is the range of a conditional expectation by
{prf:ref}`def-nrl-Cartan`, and it satisfies normaliser correction
by {prf:ref}`cor-nrl-cartan-nc`; hence {prf:ref}`lem-nrl-upper-bound-automorphism` applies to the inclusion $D\subseteq A$.

(1) By {prf:ref}`cor-nrl-automorphism-main`,

$$
\ell _{\mathrm{Aut}}(A|D)\leq\ell _{\mathrm{Aut}}(A);
$$

in particular, $\ell _{\mathrm{Aut}}(A)\leq1$ implies $\ell _{\mathrm{Aut}}(A|D)\leq1$. Conversely, part (2) of {prf:ref}`lem-nrl-upper-bound-automorphism` gives $\ell _{\mathrm{Aut}}(A)\leq1$ from $\ell _{\mathrm{Aut}}(A|D)\leq1$. By the transfer rule of {prf:ref}`cor-nrl-delta-transfer`,

$$
\ell _{\boldsymbol{\Delta }}\bigl(\mathrm{Out}(A|D)\bigr)=\tau \left( \ell _{\mathrm{Aut}}(A|D)\right) \text{,}\qquad \ell _{\boldsymbol{\Delta }}\bigl(\mathrm{Out}(A)\bigr)=\tau \left( \ell _{\mathrm{Aut}}(A)\right) \text{,}
$$

and $\tau $ is the identity on $[0,1]$ by part (3) of that corollary. This
gives the displayed equalities. For the converse implications involving the
Borel lengths, note that an element $r$ of $\omega _{1}^{\mathrm{Ph}}$ with $r>1$ satisfies $r\geq 1+\frac{1}{2}-\varepsilon$, whence monotonicity of $\tau $ and $\tau \bigl(1+\frac{1}{2}-\varepsilon\bigr)=1+\frac{1}{2}-\varepsilon$ give $\tau \left( r\right) >1$. Thus $\tau \left( r\right) \leq 1$ if and only if $r\leq 1$, and the four
conditions are equivalent.

(2) {prf:ref}`cor-nrl-automorphism-main` gives $\ell _{\mathrm{Aut}}(A|D)\leq\ell _{\mathrm{Aut}}(A)$. The automorphism length of a separable
unital C*-algebra is never equal to $\frac{1}{2}+\varepsilon $ (Corollary 8.5 of {cite}`LupiniDerivationLength2026v3`), so

$$
\ell _{\mathrm{Aut}}(A)\in\{0,1/2,1\}.
$$

{prf:ref}`thm-nrl-no-relative-refined-half` excludes the value $1/2+\varepsilon$ for the
relative length as well, so $\ell_{\mathrm{Aut}}(A|D)\in\{0,1/2,1\}$. These
constraints leave the five listed pairs and $(0,1/2)$. The latter is
excluded by {prf:ref}`prop-nrl-cartan-half-length-rigidity`, which
asserts that $\ell_{\mathrm{Aut}}(A)=\frac12$ implies $\ell_{\mathrm{Aut}}(A|D)=\frac12$. The realisations are supplied by {prf:ref}`prop-nrl-five-small-value-realizations`.

(3) This is {prf:ref}`prop-nrl-diagonal-relative-absolute-inner-closedness`; in particular $\ell _{\mathrm{Aut}}(A|D)=0$ and $\ell _{\mathrm{Aut}}(A)=1$ cannot occur together.

(4) If $\ell _{\mathrm{Aut}}(A|D)\geq1$, the Cartan assertion of
{prf:ref}`thm-nrl-high-relative-collapse` gives
$\ell_{\mathrm{Aut}}(A|D)=\ell_{\mathrm{Aut}}(A)$, and the Borel lengths
agree by the transfer rule. It remains to
consider $\ell _{\mathrm{Aut}}(A|D)\leq1$. By {prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero`, the conditions $\mathrm{out}(A)=0 $ and $\ell _{\mathrm{Aut}}(A|D)\leq\frac{1}{2}$ are equivalent, and
so are $\ell _{\mathrm{Aut}}(A|D)<1$ and $\ell _{\mathrm{Aut}}(A|D)\leq\frac{1}{2}$; the latter equivalence rules out $\ell _{\mathrm{Aut}}(A|D)=\frac{1}{2}+\varepsilon $. By Theorem 8.4 of {cite}`LupiniDerivationLength2026v3`, the
condition $\mathrm{out}(A)=0$ is also equivalent to $\ell _{\mathrm{Aut}}(A)\leq\frac{1}{2}$. Hence

$$
\ell _{\mathrm{Aut}}(A|D)\leq \tfrac{1}{2} \quad\Longleftrightarrow\quad
\ell _{\mathrm{Aut}}(A)\leq \tfrac{1}{2}\text{.}
$$

Moreover, $\ell _{\mathrm{Aut}}(A|D)=0$ if and only if $\ell _{\mathrm{Aut}}(A)=0$. One implication follows from $\ell _{\mathrm{Aut}}(A|D)\leq\ell _{\mathrm{Aut}}(A)$. For the other, if $\ell _{\mathrm{Aut}}(A|D)=0$, then the
displayed equivalence gives $\ell _{\mathrm{Aut}}(A)\leq\frac{1}{2}$, while
equality is impossible: {prf:ref}`prop-nrl-cartan-half-length-rigidity`
would give $\ell _{\mathrm{Aut}}(A|D)=\frac{1}{2}$. Since the elements of $\omega _{1}^{\mathrm{Ph}}$ that are at most $\frac{1}{2}$ are $0$ and $\frac{1}{2}$, the two equivalences just obtained also give

$$
\ell _{\mathrm{Aut}}(A|D)=\frac{1}{2} \quad\Longleftrightarrow\quad \ell _{\mathrm{Aut}}(A)=\frac{1}{2}.
$$

The remaining case is $\ell _{\mathrm{Aut}}(A|D)=1$; then $\ell _{\mathrm{Aut}}(A)\geq1$, while part (1) gives $\ell _{\mathrm{Aut}}(A)\leq1$. Thus the
two automorphism lengths agree in every case. The statement about the Borel
lengths follows from part (1).
:::

:::{prf:remark}
:label: rem-nrl-theorem-excludes-upper-fractional-value

{prf:ref}`thm-nrl-no-relative-refined-half` excludes the upper fractional value
and the initial lower fractional value for every Cartan pair. In part (4), residual topological principality and an
exact reference twist are used to identify the relative and absolute lengths
below $1$; the conclusion transfers from the reference twist to the chosen
twist. At and above $1$, {prf:ref}`thm-nrl-high-relative-collapse`
gives equality for every Cartan pair. The primitive-quotient and
non-Hausdorff-spectrum results additionally provide direct structural
criteria for diagonal APE and the resulting lower bounds.
:::

(sec-nrl-remaining-questions)=
### Remaining questions

{prf:ref}`thm-nrl-no-relative-refined-half` excludes both
$1/2+\varepsilon$ and $3/2-\varepsilon$ for every Cartan pair. Thus the
initial lower fractional distinction does not produce an exception to
equality of the five global lengths at and above $1$. The remaining
exact-reference-twist question concerns the identification of relative
and absolute vanishing conditions and lengths below $1$.

:::{prf:remark} No exact reference twist
:label: rem-nrl-no-exact-reference-twist

Does {prf:ref}`thm-nrl-inner-exact-diagonal-derivation-zero` remain valid for every separable
unital Cartan pair whose Weyl groupoid is residually topologically
principal, without assuming that the groupoid admits an exact twist?
:::

The quotient argument does not answer this question. Indeed, for an
invariant open set $U\subseteq G^{(0)}$ and $F=G^{(0)}\setminus U$, put

$$
J_U=C_r^*(G|_U;\Sigma|_U),\qquad I_F=\ker\bigl(C_r^*(G;\Sigma)\longrightarrow C_r^*(G|_F;\Sigma|_F)\bigr).
$$

Failure of exactness means that $J_U\subsetneq I_F$ can occur although $J_U\cap D=I_F\cap D=C_0(U)$. The quotient by $J_U$ then has the nonzero
ideal $I_F/J_U$, disjoint from the image of $D$. Residual topological
principality makes the reduced $F$-pair Cartan, but does not identify it
with the quotient by $J_U$. This is an obstruction to the quotient proof,
and does not itself give a counterexample to the proposed extension.
