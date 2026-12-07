(sec-complexity-classes)=
# Complexity classes of Polish subgroups

Which Borel complexity classes occur for Polish subgroups, and how is the
class reflected in the intrinsic topology? The Solecki rank alone does not
answer the second question at successor stages, where additive and difference
classes can have the same rank. The classification of Lupini's manuscript
{cite}`LupiniPolishSubgroups2026` resolves this by examining a subgroup inside
its last two Solecki subgroups. It is stated on a scale of fractional indices,
which records the exact class of a Polish subgroup as a single index. The
manuscript is an amended edition of the paper {cite}`LupiniJEMS2026`; the
classification and constructions there require the corrections of the
Corrigendum {cite}`LupiniCorrigendum2026`, which the manuscript incorporates
with proofs.

:::{prf:definition} Fractional indices and Borel classes
:label: def-cc-fractional-classes

The ordered set $\omega_1[1/2]$ contains $\alpha$ and $\alpha+1/2$ for every
$\alpha<\omega_1$, with $\alpha<\alpha+\tfrac12<\alpha+1$. Its refinement
$\omega_1^{\mathrm{Ph}}$ also contains $\alpha+1/2+\varepsilon$ for every
$\alpha<\omega_1$ and $\sigma+1/2-\varepsilon$ for every countable successor
$\sigma$. Thus, for $\lambda$ zero or a countable limit and $\sigma$ a
countable successor,

$$
\lambda<\lambda+\tfrac12<\lambda+\tfrac12+\varepsilon<\lambda+1,\qquad
\sigma<\sigma+\tfrac12-\varepsilon<\sigma+\tfrac12<\sigma+\tfrac12+\varepsilon<\sigma+1.
$$

These are formal symbols, not ordinal fractions or real perturbations. Addition
on the left by a countable ordinal $\beta$ is extended by
$\beta+(\alpha+\tfrac12)=(\beta+\alpha)+\tfrac12$ and
$\beta+(\alpha+\tfrac12\pm\varepsilon)=(\beta+\alpha)+\tfrac12\pm\varepsilon$
whenever the symbols are defined. To each $\xi\in\omega_1^{\mathrm{Ph}}$ is
assigned a *cumulative pointclass* $\Gamma_\xi$ by the table of
fractional indices below, where a union of pointclasses means membership in
either pointclass. The family $(\Gamma_\xi)_\xi$ is increasing. The
*Borel class* of a Borel subset $A$ of a Polish space $X$ is

$$
\ell_{\boldsymbol\Delta}(A;X)=\min\{\xi\in\omega_1^{\mathrm{Ph}}:A\in\Gamma_\xi(X)\},
$$

so that $\ell_{\boldsymbol\Delta}(A;X)\leq\xi$ exactly when
$A\in\Gamma_\xi(X)$. The repeated successor upper half-step is never a least
index, so the Borel class belongs to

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

The fractional scale and the cumulative pointclasses are those of
Sections 2.1–2.2 of {cite}`LupiniDerivationLength2026`, as recalled in
Introduction of {cite}`LupiniPolishSubgroups2026`.
:::

:::{table} Fractional indices: $\lambda$ is zero or a countable limit, and $\sigma$ is a countable successor. The last column gives the complexity class of a nonopen Polish subgroup of Borel class $\xi$, by {prf:ref}`thm-cc-polish-subgroup-classification`.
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

For example, the complexity classes $\boldsymbol{\Sigma}^0_3$ and
$D(\boldsymbol{\Pi}^0_3)$ correspond to the indices $1+1/2-\varepsilon$ and
$1+1/2$, and for a positive countable limit $\lambda$ the class
$D(\boldsymbol{\Pi}^0_{\lambda+1})$ corresponds to $\lambda+1/2+\varepsilon$.
The cumulative class at $\sigma+1/2-\varepsilon$ is selfdual; the sets that
first appear at that index are the $\boldsymbol\Sigma^0_{1+\sigma+1}$ sets
that are not $\boldsymbol\Pi^0_{1+\sigma+1}$.

:::{prf:theorem} {cite:t}`LupiniPolishSubgroups2026`
:label: thm-cc-polish-subgroup-classification

Let $G$ be a Polish group and $H$ a nonopen Polish subgroup of $G$. Then
$\ell_{\boldsymbol\Delta}(G/H)\in\omega_1^{\boldsymbol\Delta}$, and the
complexity class of $H$ in $G$ is the class in the last column of the table of
fractional indices at this index. Conversely, every index in
$\omega_1^{\boldsymbol\Delta}$ is the Borel class of a nonopen Polish subgroup
of some Polish group, and every index in $\mathcal I_{\mathbb Z}$ is the Borel
class of a nonopen Polish subgroup of $\mathbb{Z}^{\mathbb{N}}$.
:::

:::{prf:proof}
This is {prf:ref}`thm-cc-classification`.
:::

:::{prf:theorem} {cite:t}`LupiniPolishSubgroups2026`
:label: thm-cc-solecki-rank-classes

Let $H$ be a nonopen Polish subgroup of a Polish group $G$, with Solecki rank
$\rho=\lambda+n$, where $\lambda$ is zero or a countable limit and $n<\omega$.

1. If $n=0$, the complexity class of $H$ is $\boldsymbol{\Pi}^0_{1+\rho}$.

1. If $n\geq1$, put $S=s^H_{\rho-1}(G)$, with its own Polish group
   topology. The complexity class of $H$ is $\boldsymbol{\Pi}^0_{1+\rho+1}$ if
   $H\notin D(\boldsymbol{\Pi}^0_2)(S)$. If $H\in D(\boldsymbol{\Pi}^0_2)(S)$, it
   is $\boldsymbol{\Sigma}^0_{1+\rho}$ if $H\in\boldsymbol{\Sigma}^0_2(S)$ and,
   when $n\geq2$, also $H\in\boldsymbol{\Sigma}^0_3(s^H_{\rho-2}(G))$; otherwise
   it is $D(\boldsymbol{\Pi}^0_{1+\rho})$.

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

:::{prf:theorem} Hjorth–Kechris–Louveau {cite:p}`HKL1998`, Lupini {cite:p}`LupiniPolishSubgroups2026`
:label: thm-cc-classifiable-classes

Let $H$ be a nonopen Polish subgroup of a Polish group $G$. If the coset
relation $E_H^G$ is classifiable by countable structures, in particular if
the Polish group $H$ is non-Archimedean, then
$\ell_{\boldsymbol\Delta}(G/H)\in\omega_1[1/2]$; neither $G$ need be abelian
nor $H$ normal. Conversely, every index in $\omega_1[1/2]$ is the Borel class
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
(Theorem 1, Propositions 5.1–5.2 and Section 5 of {cite}`HKL1998`).

:::{prf:proposition} {cite:t}`LupiniPolishSubgroups2026`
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

:::{prf:theorem} Coset injections {cite:p}`LupiniPolishSubgroups2026`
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
manuscript gives an example, and a compatibility condition under which the
stages correspond ({prf:ref}`ex-cc-solecki-coset-swap` and
{prf:ref}`cor-cc-solecki-nonnormal`
and {prf:ref}`cor-cc-solecki-isomorphism`).

:::{prf:theorem} Saint Raymond rank {cite:p}`LupiniPolishSubgroups2026`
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

:::{prf:theorem} Realisations in countable powers {cite:p}`LupiniPolishSubgroups2026`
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

:::{prf:remark} The published classification
:label: rem-cc-corrigendum

The classification of {cite}`LupiniJEMS2026` requires the corrections of
{cite}`LupiniCorrigendum2026`. In particular, the successor additive classes
$\boldsymbol{\Sigma}^0_{1+\rho}$, with $\rho-1$ a successor, must be retained,
and they occur ({prf:ref}`thm-cc-successor-additive`). The two-stage test of
{prf:ref}`thm-cc-solecki-rank-classes`, through the subgroup
$s^H_{\rho-2}(G)$, decides the alternative between the additive and the
difference class that the Corrigendum leaves open
(Introduction of {cite}`LupiniPolishSubgroups2026`).
:::
