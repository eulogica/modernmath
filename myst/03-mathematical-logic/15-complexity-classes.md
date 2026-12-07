(sec-complexity-classes)=
# Complexity classes of Polish subgroups

Which Borel complexity classes occur for Polish subgroups, and how is the
class reflected in the intrinsic topology? The Solecki rank of a Polish
subgroup determines the least multiplicative class containing it
({prf:ref}`thm-cc-solecki-minimality` and {prf:ref}`thm-farah-solecki`). At a
successor rank three complexity classes remain possible, an additive, a
difference and a multiplicative one, and the classification of Lupini's
paper {cite}`LupiniPolishSubgroupsArXiv2026` decides among them by examining
the subgroup inside its last two Solecki subgroups. The classes that occur form
a single increasing scale, and the fractional ordinals of the companion paper
{cite}`LupiniDerivationLength2026` index this scale: each nonopen Polish
subgroup receives one fractional index, its Borel index, which records its complexity
class and its Solecki rank. The statements of this section and the next follow
the second arXiv version of Lupini's paper, whose proofs are reproduced
in [](#sec-proofs-polish-subgroups) to [](#sec-proofs-operator-ranges).
The paper is an amended edition of the paper {cite}`LupiniJEMS2026`; the
classification and constructions there require the corrections of the
Corrigendum {cite}`LupiniCorrigendum2026`, which the paper incorporates
with proofs.

:::{prf:theorem} {cite:t}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-solecki-rank-classes

Let $H$ be a nonopen Polish subgroup of a Polish group $G$, with Solecki rank
$\rho=\lambda+n$, where $\lambda$ is zero or a countable limit and $n<\omega$.

1. If $n=0$, that is, if $\rho$ is zero or a limit, the complexity class of
   $H$ is $\boldsymbol{\Pi}^0_{1+\rho}$.

1. If $n\geq1$, that is, if $\rho$ is a successor, the complexity class of
   $H$ is one of $\boldsymbol{\Sigma}^0_{1+\rho}$, $D(\boldsymbol{\Pi}^0_{1+\rho})$
   and $\boldsymbol{\Pi}^0_{1+\rho+1}$. Put $S=s^H_{\rho-1}(G)$, with its own
   Polish group topology. The complexity class of $H$ is
   $\boldsymbol{\Pi}^0_{1+\rho+1}$ if $H\notin D(\boldsymbol{\Pi}^0_2)(S)$. If
   $H\in D(\boldsymbol{\Pi}^0_2)(S)$, it is $\boldsymbol{\Sigma}^0_{1+\rho}$ if
   $H\in\boldsymbol{\Sigma}^0_2(S)$ and, when $n\geq2$, also
   $H\in\boldsymbol{\Sigma}^0_3(s^H_{\rho-2}(G))$; otherwise it is
   $D(\boldsymbol{\Pi}^0_{1+\rho})$.

If the Polish group $H$ is non-Archimedean, the class
$\boldsymbol{\Sigma}^0_{1+\rho}$ does not occur when $n\geq2$, and the class
$D(\boldsymbol{\Pi}^0_{1+\rho})$ does not occur when $n=1$.
:::

:::{prf:proof}
Read {prf:ref}`thm-cc-complexity` through the table of fractional indices,
with $\alpha=\rho$ and $\delta=\rho-1$, so that $1+\delta+1=1+\rho$ and, when
$n=1$, $1+\lambda+1=1+\rho$. In case (1) the class is
$\boldsymbol{\Pi}^0_{1+\lambda}=\boldsymbol{\Pi}^0_{1+\rho}$, and in
case (2a) it is $\boldsymbol{\Pi}^0_{1+\rho+1}$. In case (2b) the index is
$\lambda+1/2+\varepsilon$ or $\delta+1/2$, and the class is
$D(\boldsymbol{\Pi}^0_{1+\rho})$. In case (2c), and in the first alternative
of case (2d), the index is $\lambda+1/2$ or $\delta+1/2-\varepsilon$, and the
class is $\boldsymbol{\Sigma}^0_{1+\rho}$; in the second alternative of
case (2d) it is $D(\boldsymbol{\Pi}^0_{1+\rho})$. The last assertion is the
final sentence of {prf:ref}`thm-cc-complexity`.
:::

When $n\geq2$, that is, when $\rho-1$ is a successor, the condition at the
earlier stage decides the alternative on its own.

:::{prf:corollary} The two-stage test
:label: cor-cc-two-stage-test

Let $H$ be a nonopen Polish subgroup of a Polish group $G$ whose Solecki rank
$\rho$ is a successor with $\rho-1$ a successor. Then the complexity class of
$H$ is $\boldsymbol{\Sigma}^0_{1+\rho}$ if and only if
$H\in\boldsymbol{\Sigma}^0_3\bigl(s^H_{\rho-2}(G)\bigr)$, and in this case
$H\in\boldsymbol{\Sigma}^0_2\bigl(s^H_{\rho-1}(G)\bigr)$
(Theorem 1.1 and the discussion after Theorem 6.7 of {cite}`LupiniPolishSubgroupsArXiv2026`).
:::

:::{prf:proof}
Put $\beta=1+\rho$ and $T=s^H_{\rho-2}(G)$, so that
$1+(\rho-2)+2=1+(\rho-1)+1=\beta$. If $H\in\boldsymbol{\Sigma}^0_\beta(G)$,
{prf:ref}`cor-cc-relativize`, applied with $L=H$ at the stages $\rho-2$
and $\rho-1$, gives $H\in\boldsymbol{\Sigma}^0_3(T)$ and
$H\in\boldsymbol{\Sigma}^0_2\bigl(s^H_{\rho-1}(G)\bigr)$. Conversely, if
$H\in\boldsymbol{\Sigma}^0_3(T)$, {prf:ref}`lem-cc-unrelativize` gives
$A\in\boldsymbol{\Sigma}^0_\beta(G)$ with $H=A\cap T$, and
$T\in\boldsymbol{\Pi}^0_{\beta-1}(G)\subseteq\boldsymbol{\Sigma}^0_\beta(G)$
by {prf:ref}`thm-cc-characterize-solecki`, so
$H\in\boldsymbol{\Sigma}^0_\beta(G)$. Finally, $H\notin\boldsymbol{\Pi}^0_\beta(G)$:
otherwise $H$ would be the smallest $\boldsymbol{\Pi}^0_{1+(\rho-1)+1}$
subgroup of $G$ containing $H$, so $s^H_{\rho-1}(G)=H$ by
{prf:ref}`thm-cc-characterize-solecki`, and the Solecki rank of $H$ would be
at most $\rho-1$. Hence the complexity class of $H$ is
$\boldsymbol{\Sigma}^0_\beta$ exactly when $H\in\boldsymbol{\Sigma}^0_\beta(G)$,
that is, exactly when $H\in\boldsymbol{\Sigma}^0_3(T)$.
:::

Together, {prf:ref}`thm-cc-solecki-rank-classes` and
{prf:ref}`cor-cc-two-stage-test` give the classification in the form of
Theorem 1.1 of {cite}`LupiniPolishSubgroupsArXiv2026`: at a successor rank $\rho$ the
class is $\boldsymbol{\Pi}^0_{1+\rho+1}$ unless
$H\in D(\boldsymbol{\Pi}^0_2)(S)$; it is $\boldsymbol{\Sigma}^0_{1+\rho}$ if
and only if $H\in\boldsymbol{\Sigma}^0_2(S)$ when $\rho-1$ is zero or a limit,
and if and only if $H\in\boldsymbol{\Sigma}^0_3(s^H_{\rho-2}(G))$ when $\rho-1$
is a successor. In the second case relative $\boldsymbol{\Sigma}^0_2$
membership in $S$ leaves both alternatives open, and both occur: the summable
sequence groups of Theorem 9.3(3) of {cite}`LupiniPolishSubgroupsArXiv2026` have the
difference class, and the operator ranges of
{prf:ref}`thm-cc-successor-additive` have the additive class. So the
two-stage test cannot be shortened
(Subsection 1.1 of {cite}`LupiniPolishSubgroupsArXiv2026`).

Listed rank by rank, the possible complexity classes of nonopen Polish
subgroups form one increasing sequence of cumulative classes:
$\boldsymbol{\Pi}^0_{1+\lambda}$ at a rank $\lambda$ that is zero or a limit,
followed at the rank $\lambda+1$ by $\boldsymbol{\Sigma}^0_{1+\lambda+1}$,
$D(\boldsymbol{\Pi}^0_{1+\lambda+1})$ and $\boldsymbol{\Pi}^0_{1+\lambda+2}$.
At a rank $\sigma+1$ with $\sigma$ a successor the additive class
$\boldsymbol{\Sigma}^0_{1+\sigma+1}$ is not comparable with the multiplicative
class $\boldsymbol{\Pi}^0_{1+\sigma+1}$ of the rank $\sigma$, so the sequence
continues there with the union of the two, then with
$D(\boldsymbol{\Pi}^0_{1+\sigma+1})$ and $\boldsymbol{\Pi}^0_{1+\sigma+2}$. To
index this sequence, the paper
(Subsection 1.2 of {cite}`LupiniPolishSubgroupsArXiv2026`) uses the fractional ordinals
and the cumulative pointclasses of the companion paper
(Sections 2.1–2.2 of {cite}`LupiniDerivationLength2026`): an ordinal for each
multiplicative class, a half-stage value $\alpha+\tfrac12$, and a formal
symbol $\varepsilon$ to place the remaining classes just before or just after a
half-stage value.

:::{prf:definition} Fractional indices and the Borel index
:label: def-cc-fractional-classes

The ordered set $\omega_1[1/2]$ contains $\alpha$ and $\alpha+1/2$ for every
$\alpha<\omega_1$, with $\alpha<\alpha+\tfrac12<\alpha+1$. The ordered set
$\omega_1^{\mathrm{Ph}}$ contains $\omega_1[1/2]$ and also
$\alpha+1/2+\varepsilon$ for every $\alpha<\omega_1$ and
$\sigma+1/2-\varepsilon$ for every countable successor $\sigma$. Thus, for
$\lambda$ zero or a countable limit and $\sigma$ a countable successor,

$$
\lambda<\lambda+\tfrac12<\lambda+\tfrac12+\varepsilon<\lambda+1,\qquad
\sigma<\sigma+\tfrac12-\varepsilon<\sigma+\tfrac12<\sigma+\tfrac12+\varepsilon<\sigma+1.
$$

The indices are the \emph{ordinals} $\alpha$, the \emph{half-stage} values
$\alpha+\tfrac12$, the \emph{upper fractional} values
$\alpha+\tfrac12+\varepsilon$ and the \emph{lower fractional} values
$\sigma+\tfrac12-\varepsilon$, $\sigma$ a successor. These are formal symbols,
not ordinal fractions or real perturbations; the
symbol $\varepsilon$ occurs only as part of them. Addition on the left by a
countable ordinal $\beta$ is extended by
$\beta+(\alpha+\tfrac12)=(\beta+\alpha)+\tfrac12$ and
$\beta+(\alpha+\tfrac12\pm\varepsilon)=(\beta+\alpha)+\tfrac12\pm\varepsilon$
whenever the symbols are defined. To each $\xi\in\omega_1^{\mathrm{Ph}}$ is
assigned a *cumulative pointclass* $\Gamma_\xi$ by the table of
fractional indices below, where a union of pointclasses means membership in
either pointclass, not a union of two sets. The family $(\Gamma_\xi)_\xi$ is
increasing. The *Borel index* of a Borel subset $A$ of a Polish space $X$
is

$$
\ell_{\boldsymbol\Delta}(A;X)=\min\{\xi\in\omega_1^{\mathrm{Ph}}:A\in\Gamma_\xi(X)\},
$$

so that $\ell_{\boldsymbol\Delta}(A;X)\leq\xi$ exactly when
$A\in\Gamma_\xi(X)$; it is called the *Borel class* of $A$ in $X$ in
Section 2.2 of {cite}`LupiniDerivationLength2026`. For every successor $\sigma$
the pointclasses $\Gamma_{\sigma+1/2}$ and $\Gamma_{\sigma+1/2+\varepsilon}$
are equal, so the upper fractional value $\sigma+\tfrac12+\varepsilon$ is never
a least index,
and the Borel index belongs to

$$
\omega_1^{\boldsymbol\Delta}=\omega_1^{\mathrm{Ph}}\setminus
\{\sigma+\tfrac12+\varepsilon:\sigma<\omega_1\text{ a successor}\}.
$$

For a Polish subgroup $H$ of a Polish group $G$ one writes
$\ell_{\boldsymbol\Delta}(G/H)=\ell_{\boldsymbol\Delta}(H;G)$, with no
normality assumption. Finally,

$$
\mathcal I_{\mathbb Z}=\omega_1[1/2]\cup
\{\lambda+\tfrac12+\varepsilon:\lambda<\omega_1\text{ zero or a limit}\},\qquad
\mathcal I_{\mathrm B}=\omega_1^{\boldsymbol\Delta}\setminus
\{\lambda:0<\lambda<\omega_1\text{ a limit}\}.
$$

The fractional ordinals and the cumulative pointclasses are those of
Sections 2.1–2.2 of {cite}`LupiniDerivationLength2026`, as used in
Subsection 1.2 of {cite}`LupiniPolishSubgroupsArXiv2026`.
:::

:::{table} Fractional indices: $\lambda$ is zero or a countable limit, and $\sigma$ is a countable successor. The last column gives the complexity class of a nonopen Polish subgroup of Borel index $\xi$, by {prf:ref}`thm-cc-polish-subgroup-classification`.
:name: tab-fractional-classes

| Index $\xi$ | Cumulative pointclass $\Gamma_\xi$ | Exact nonselfdual class |
|---|---|---|
| $\lambda$ | $\boldsymbol\Pi^0_{1+\lambda}$ | $\boldsymbol\Pi^0_{1+\lambda}$ |
| $\sigma$ | $\boldsymbol\Pi^0_{1+\sigma+1}$ | $\boldsymbol\Pi^0_{1+\sigma+1}$ |
| $\lambda+1/2$ | $\boldsymbol\Sigma^0_{1+\lambda+1}$ | $\boldsymbol\Sigma^0_{1+\lambda+1}$ |
| $\lambda+1/2+\varepsilon$ | $D(\boldsymbol\Pi^0_{1+\lambda+1})$ | $D(\boldsymbol\Pi^0_{1+\lambda+1})$ |
| $\sigma+1/2-\varepsilon$ | $\boldsymbol\Pi^0_{1+\sigma+1}\cup\boldsymbol\Sigma^0_{1+\sigma+1}$ | $\boldsymbol\Sigma^0_{1+\sigma+1}$ |
| $\sigma+1/2$ | $D(\boldsymbol\Pi^0_{1+\sigma+1})$ | $D(\boldsymbol\Pi^0_{1+\sigma+1})$ |
| $\sigma+1/2+\varepsilon$ | $D(\boldsymbol\Pi^0_{1+\sigma+1})$ | never a least index |
:::

The cumulative class at $\sigma+1/2-\varepsilon$ is selfdual, so the Borel
index must be distinguished from the complexity class: the sets whose least
index is $\sigma+1/2-\varepsilon$ are exactly the
$\boldsymbol\Sigma^0_{1+\sigma+1}$ sets that are not
$\boldsymbol\Pi^0_{1+\sigma+1}$. For arbitrary Borel sets a least index alone
need not determine a nonselfdual complexity class; for Polish subgroups it
does, by the theorem below. For example, the complexity classes
$\boldsymbol{\Sigma}^0_3$ and $D(\boldsymbol{\Pi}^0_3)$ correspond to the
indices $1+1/2-\varepsilon$ and $1+1/2$, and for a positive countable limit
$\lambda$ the class $D(\boldsymbol{\Pi}^0_{\lambda+1})$ corresponds to
$\lambda+1/2+\varepsilon$ (Subsection 1.2 of {cite}`LupiniPolishSubgroupsArXiv2026`).
For every $\xi\in\omega_1^{\mathrm{Ph}}$, the coset relation $E_H^G$ of a
Polish subgroup $H$ of $G$ is potentially $\Gamma_\xi$
({prf:ref}`def-cc-potential-complexity`) exactly when
$\ell_{\boldsymbol\Delta}(G/H)\leq\xi$
(Theorem 3.3 of {cite}`LupiniPolishSubgroupsArXiv2026`;
compare {prf:ref}`thm-cc-potential-coset`).

:::{prf:theorem} {cite:t}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-polish-subgroup-classification

Let $G$ be a Polish group and $H$ a nonopen Polish subgroup of $G$. Then
$\ell_{\boldsymbol\Delta}(G/H)\in\omega_1^{\boldsymbol\Delta}$, and the
complexity class of $H$ in $G$ is the class in the last column of the table of
fractional indices at this index. Conversely, every index in
$\omega_1^{\boldsymbol\Delta}$ is the Borel index of a nonopen Polish subgroup
of some Polish group, and every index in $\mathcal I_{\mathbb Z}$ is the Borel
index of a nonopen Polish subgroup of $\mathbb{Z}^{\mathbb{N}}$.
:::

:::{prf:proof}
This is the formulation of {prf:ref}`thm-cc-classification` through the
Borel index, stated after it in Subsection [](#sec-cc-main-results). The
indices displayed in {prf:ref}`thm-cc-complexity` lie in
$\omega_1^{\boldsymbol\Delta}$, and the table of fractional indices gives the
complexity class at each of them. The converse assertions are proved together
with {prf:ref}`thm-cc-classification`, from
{prf:ref}`thm-cc-complexityp` and {prf:ref}`thm-cc-additive-ranges`.
:::

Rounding the Borel index up to an ordinal recovers the Solecki rank:
$\operatorname{rank}_{\mathrm{Sol}}(H,G)=\min\{\alpha<\omega_1:\ell_{\boldsymbol\Delta}(G/H)\leq\alpha\}$
(the discussion after Theorem 6.7 of {cite}`LupiniPolishSubgroupsArXiv2026`; see the
discussion after {prf:ref}`thm-cc-complexity`). Read through the table, the
converse assertion therefore says that for every countable ordinal $\rho$
each class listed for $\rho$ in {prf:ref}`thm-cc-solecki-rank-classes` is
the complexity class of a nonopen Polish subgroup of Solecki rank $\rho$ of
some Polish group, and that all of them except $\boldsymbol\Sigma^0_{1+\rho}$
with $\rho-1$ a successor occur among the Polish subgroups of
$\mathbb{Z}^{\mathbb{N}}$ (Theorem 1.1 of {cite}`LupiniPolishSubgroupsArXiv2026`). The
indices outside $\mathcal I_{\mathbb Z}$ are the $\sigma+1/2-\varepsilon$ with
$\sigma$ a successor; each of them is the Borel index of a Banach subspace of
$\ell_2$ ({prf:ref}`thm-cc-successor-additive`).

:::{prf:theorem} Hjorth–Kechris–Louveau {cite:p}`HKL1998`, Lupini {cite:p}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-classifiable-classes

Let $H$ be a nonopen Polish subgroup of a Polish group $G$. If the coset
relation $E_H^G$ is classifiable by countable structures, in particular if
the Polish group $H$ is non-Archimedean, then
$\ell_{\boldsymbol\Delta}(G/H)\in\omega_1[1/2]$; neither $G$ need be abelian
nor $H$ normal. Conversely, every index in $\omega_1[1/2]$ is the Borel index
of a nonopen non-Archimedean Polish subgroup of $\mathbb{Z}^{\mathbb{N}}$.
:::

:::{prf:proof}
This is {prf:ref}`thm-cc-countable-structures`; for non-Archimedean $H$ it
is also {prf:ref}`thm-cc-classification-nonarchimedean`.
:::

For non-Archimedean subgroups this list is implicit in the results of Hjorth,
Kechris and Louveau, who determined the potential classes of the equivalence
relations induced by Borel actions of closed subgroups of $S_\infty$ and
realised them in $\mathbb{Z}_2^{\mathbb{N}}$
(Theorem 1, Propositions 5.1–5.2 and Section 5 of {cite}`HKL1998`). A different
question concerns a single group acting on many spaces.

:::{prf:theorem} {cite:t}`Allison2020`
:label: thm-allison-spectrum

Let $\Delta$ be a countable discrete group. The classes $\Gamma$ in the list of
Theorem 1 of {cite}`HKL1998` for which some continuous action of
$\Delta^{\mathbb{N}}$ on a Polish space has an orbit equivalence relation that
is potentially in $\Gamma$ but not potentially in any earlier class of the list
form an initial segment of the list (Theorem 5.10 of {cite}`Allison2020`). For
$\Delta=\mathbb{Z}$ they form the whole list (Corollary 5.11 of {cite}`Allison2020`).
:::

:::{prf:proposition} {cite:t}`LupiniPolishSubgroupsArXiv2026`
:label: prop-cc-delta03

Let $H$ be a Polish subgroup of a Polish group $G$. If $H$ is both
$\boldsymbol{\Sigma}^0_3$ and $\boldsymbol{\Pi}^0_3$ in $G$, then
$H\in D(\boldsymbol{\Pi}^0_2)(G)$: it is the intersection of an $F_\sigma$
set and a $G_\delta$ set. The hypothesis that $H$ is $\boldsymbol{\Pi}^0_3$
cannot be dropped: there is a Banach subspace of $\ell_2$ that is
$\boldsymbol{\Sigma}^0_3$ but not $\boldsymbol{\Pi}^0_3$, and hence not the
intersection of an $F_\sigma$ set and a $G_\delta$ set.
:::

:::{prf:proof}
The first assertion is the last part of {prf:ref}`prop-cc-pi3-local`,
and the example is {prf:ref}`cor-cc-additive-counterexample`.
:::

For ranges of continuous linear maps between separable Fréchet spaces the
first assertion already follows from a theorem of Banakh, Dobrowolski and
Plichko ({prf:ref}`thm-bdp-restrictions`); its consequence for coefficient
spaces of Schauder bases is {prf:ref}`cor-cc-coefficient-spaces`.

:::{prf:theorem} Coset injections {cite:p}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-coset-injections

Let $N\leq G$ and $M\leq H$ be Polish subgroups of Polish groups, and let
$f\colon G\to H$ be a Borel function inducing an injection
$G/N\to H/M$, $gN\mapsto f(g)M$; neither the subgroups need be normal nor $f$
a homomorphism. Then, for every $1\leq\xi<\omega_1$ and every
$\Gamma\in\{\boldsymbol{\Sigma}^0_\xi,\boldsymbol{\Pi}^0_\xi,D(\boldsymbol{\Pi}^0_\xi)\}$,
$M\in\Gamma(H)$ implies $N\in\Gamma(G)$, and
$\operatorname{rank}_{\mathrm{Sol}}(N,G)\leq\operatorname{rank}_{\mathrm{Sol}}(M,H)$.
If the induced map is a bijection, the two subgroups have the same complexity
classes and the same Solecki rank.
:::

:::{prf:proof}
These are {prf:ref}`cor-cc-coset-bijection`
and {prf:ref}`cor-cc-solecki-rank-borel`.
:::

Coset bijections need not preserve the individual Solecki subgroups; the
paper gives an example, and a compatibility condition under which the
stages correspond ({prf:ref}`ex-cc-solecki-coset-swap` and
{prf:ref}`cor-cc-solecki-nonnormal`
and {prf:ref}`cor-cc-solecki-isomorphism`).

:::{prf:theorem} Saint Raymond rank {cite:p}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-saint-raymond

Let $H$ be a Polish subgroup of a Polish group $G$. The *Saint Raymond
rank* of $H$ in $G$ is the least countable ordinal $\alpha$ such that every
open subset of the Polish group $H$ is the intersection with $H$ of a
$\boldsymbol{\Sigma}^0_{1+\alpha}$ subset of $G$. It equals the Solecki rank
of $H$ in $G$.
:::

:::{prf:proof}
The rank is that of {prf:ref}`def-cc-degree`, and the equality is
{prf:ref}`thm-cc-saint-raymond-rank`.
:::

:::{prf:theorem} Realisations in countable powers {cite:p}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-powers

Let $G$ be a nontrivial Polish group. For every
$\xi\in\mathcal I_{\mathbb Z}$ there is a nonopen abelian Polish subgroup $H$
of $G^{\mathbb{N}}$ with $\ell_{\boldsymbol\Delta}(G^{\mathbb{N}}/H)=\xi$,
whose Polish group topology admits a compatible complete left-invariant
metric. If $G$ is countable and discrete, then for every
$\xi\in\omega_1[1/2]$ there is a nonopen non-Archimedean Polish subgroup $N$
of $G^{\mathbb{N}}$ with $\ell_{\boldsymbol\Delta}(G^{\mathbb{N}}/N)=\xi$,
again with a compatible complete left-invariant metric.
:::

:::{prf:proof}
These are {prf:ref}`thm-cc-main` and {prf:ref}`thm-cc-nonarch-cli-realization`.
:::

:::{prf:remark} A question of Farah and Solecki
:label: rem-cc-farah-solecki-question

Farah and Solecki asked whether every uncountable Polish group contains Polish
subgroups of every Solecki rank, and noted that Hjorth's theorem
({prf:ref}`thm-hjorth-unbounded`) gives a positive answer for abelian
groups (Question 6.1, p. 540 of {cite}`FarahSolecki2006`). Hjorth, working from a
preprint of {cite}`FarahSolecki2006`, presents his theorem as a partial answer
to their question, and conjectures that there is an uncountable Polish group
all of whose abelian subgroups are discrete
(Introduction and Conjecture 4.1 of {cite}`Hjorth2006`). For ranks alone, Hjorth's
theorem already gives Polish subgroups of every Solecki rank in
$G^{\mathbb{N}}$ for every nontrivial Polish group $G$; what
{prf:ref}`thm-cc-powers` adds is the exact complexity class at each rank.
Since $G^{\mathbb{N}}$ contains an uncountable closed abelian subgroup, these
results do not bear on the question beyond the abelian case
(Subsection 1.5 and Remark 9.10 of {cite}`LupiniPolishSubgroupsArXiv2026`); see also
Subsection 8.6 of {cite}`LupiniOperatorImages2026`.
:::

:::{prf:remark} The published classification
:label: rem-cc-corrigendum

The classification of {cite}`LupiniJEMS2026` requires the corrections of
{cite}`LupiniCorrigendum2026`. In particular, the successor additive classes
$\boldsymbol{\Sigma}^0_{1+\rho}$, with $\rho-1$ a successor, must be retained,
and they occur ({prf:ref}`thm-cc-successor-additive`). The two-stage test of
{prf:ref}`thm-cc-solecki-rank-classes` and
{prf:ref}`cor-cc-two-stage-test`, through the subgroup
$s^H_{\rho-2}(G)$, decides the alternative between the additive and the
difference class that the Corrigendum leaves open
(Subsection 1.6 of {cite}`LupiniPolishSubgroupsArXiv2026`). The paper lists what is
new relative to the article {cite}`LupiniJEMS2026` and the Corrigendum: besides the two-stage test,
the proof of the stage identities for its sequence groups, the realisations in
$G^{\mathbb{N}}$ for every nontrivial Polish group $G$
({prf:ref}`thm-cc-powers`), where the article assumes that $G$ admits a
compatible complete left-invariant metric, and the formulation of the
classification through the Borel index
(Subsection 1.6 of {cite}`LupiniPolishSubgroupsArXiv2026`).
:::
