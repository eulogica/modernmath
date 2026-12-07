(sec-operator-ranges)=
# Fréchet and Banach subspaces

The range of a continuous linear map between separable Fréchet spaces is a
Polish subgroup of the target, and its natural complete topology can differ
substantially from the topology inherited from the target. Classical
operator-range theory exhibits both restrictions on the possible Borel classes
of such ranges and examples of unbounded complexity. Saint Raymond constructed
arbitrarily complex normed subspaces of $c_0(K)$, with $K$ countable, and
developed canonical models for injective maps between separable Fréchet
spaces {cite}`SaintRaymond1976`. Banakh, Dobrowolski and Plichko related the
Borel class of an operator range to the class of its inverse and obtained
further restrictions in the additive and difference classes
(Theorems 1.1–1.3 of {cite}`BDP2000`). This section records these restrictions and
the classification of the ranges in Lupini's paper
{cite}`LupiniPolishSubgroupsArXiv2026`, in the notation of
{prf:ref}`def-cc-fractional-classes`.

:::{prf:definition} Fréchet and Banach subspaces
:label: def-cc-frechet-banach

Let $V$ be a separable Fréchet space. A linear subspace $Y$ of $V$ is a
*Fréchet subspace*, respectively a *Banach subspace*, of $V$ if it
is the range of a continuous injective linear map from a separable Fréchet
space, respectively from a separable Banach space, into $V$
(Subsection 1.4 of {cite}`LupiniPolishSubgroupsArXiv2026`). Such a subspace is a Polish
subgroup of the additive group of $V$, and the topology transported from the
domain is its Polish group topology; it need not be the topology inherited
from $V$. Banach subspaces are called SB subspaces in {cite}`DingGao2008`, and
Polishable subspaces in {cite}`Malicki2008`.
:::

:::{prf:theorem} Saint Raymond; Banakh–Dobrowolski–Plichko
:label: thm-bdp-restrictions

Let $T\colon X\to Y$ be an injective continuous linear map between separable
infinite-dimensional Fréchet spaces, and let $\alpha<\omega_1$.

1. If $\alpha$ is zero or a limit and
   $T(X)\in\boldsymbol{\Pi}^0_{1+\alpha+1}(Y)$, then
   $T(X)\in\boldsymbol{\Pi}^0_{1+\alpha}(Y)$.

1. If moreover $X$ is a Banach space, $\alpha$ is a positive limit and
   $T(X)\in\boldsymbol{\Pi}^0_{\alpha+1}(Y)$, then
   $T(X)\in\boldsymbol{\Pi}^0_{1+\xi}(Y)$ for some $\xi<\alpha$.

1. If $T(X)\in\boldsymbol{\Pi}^0_{1+\alpha+1}(Y)\cap\boldsymbol{\Sigma}^0_{1+\alpha+1}(Y)$,
   then $T(X)\in D(\boldsymbol{\Pi}^0_{1+\alpha})(Y)$.

These are Theorems 1.2 and 1.3 of {cite}`BDP2000`, in the notation used here;
the first two go back to Saint Raymond (Theorem 38 of {cite}`SaintRaymond1976`).
:::

:::{prf:theorem} Ding–Gao
:label: thm-ding-gao

Let $Y$ be an infinite-dimensional separable Banach space and let
$\alpha<\omega_1$. Then $Y$ has a Banach subspace that is not
$\boldsymbol{\Pi}^0_\alpha$ in $Y$ (Theorem 1.1 of {cite}`DingGao2008`).
:::

Malicki showed that every infinite-dimensional separable Banach space has
Polishable subspaces of arbitrarily high Borel class
(Corollary 4 of {cite}`Malicki2008`).

:::{prf:theorem} {cite:t}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-frechet-classification

The Borel indices of the ranges of nonsurjective continuous linear maps between
separable Fréchet spaces are exactly the indices in
$\omega_1^{\boldsymbol\Delta}$, with the complexity classes given by the table
of fractional indices. For a Fréchet subspace $Y$ of a separable Fréchet
space $X$ and $\alpha<\omega_1$, the Solecki subgroup $s^Y_\alpha(X)$ is the
smallest $\boldsymbol{\Pi}^0_{1+\alpha+1}$ Fréchet subspace of $X$
containing $Y$.
:::

:::{prf:proof}
These are {prf:ref}`thm-cc-classification-frechet`
and {prf:ref}`thm-cc-characterize-solecki-frechet`.
:::

:::{prf:theorem} {cite:t}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-banach-classification

The Borel indices of the ranges of nonsurjective continuous linear maps between
separable Banach spaces are exactly the indices in $\mathcal I_{\mathrm B}$,
that is, all the indices in $\omega_1^{\boldsymbol\Delta}$ except the positive
limit ordinals. Every such index occurs in every separable
infinite-dimensional Banach space $Y$: for every $\xi\in\mathcal I_{\mathrm B}$
there are a separable Banach space $X$ and a compact injective linear operator
$S\colon X\to Y$ with $\ell_{\boldsymbol\Delta}(S(X);Y)=\xi$, and for $\xi>0$
the range can be chosen dense.
:::

:::{prf:proof}
These are {prf:ref}`thm-cc-classification-banach` and
{prf:ref}`cor-cc-banach-fixed-target`.
:::

Much of this realisation theory is classical. Banakh, Dobrowolski and Plichko
stated the fixed-target assertions in
Theorems 2.6–2.8 and Proposition 2.10 of {cite}`BDP2000`, apart from the classes
$D(\boldsymbol{\Pi}^0_{1+\lambda+1})$ with $\lambda$ zero or a countable
limit; the closed case is elementary. Ding and Gao, and Malicki, constructed
arbitrarily complex ranges in fixed targets
{cite}`DingGao2008,Malicki2008`. Two constructions complete the realisations:
{prf:ref}`thm-cc-successor-additive` and {prf:ref}`thm-cc-bdp-question`
(Subsection 1.4 of {cite}`LupiniPolishSubgroupsArXiv2026`).

:::{prf:remark} The questions of Malicki
:label: rem-cc-malicki-questions

Malicki ended his paper, received in January 2007, with two questions
(p. 322 of {cite}`Malicki2008`). The first asks whether, for a given Banach space
$Y$, there is a single Banach space whose images in $Y$ under linear embeddings
have unbounded Borel complexity. The fixed-domain construction of Banakh,
Dobrowolski and Plichko, published in 2000, already answers it affirmatively:
for every separable nonquasireflexive Banach space $X$, every separable Banach
space $Y$ and every $\alpha<\omega_1$ there is a compact injective dense
operator $T\colon X\to Y$ with
$T(X)\in\boldsymbol{\Pi}^0_{1+\alpha+2}(Y)\setminus\boldsymbol{\Pi}^0_{1+\alpha+1}(Y)$
(Theorem 2.6 of {cite}`BDP2000`). The second asks whether, for a given
$\alpha<\omega_1$, some Banach space has all its nontrivial Polishable
subspaces of Borel class higher than $\alpha$. With nontrivial understood as
nonclosed, no lower bound beyond the obvious one holds: a nonclosed Polish
subgroup is never $\boldsymbol{\Pi}^0_2$ ({prf:ref}`thm-farah-solecki`),
and every separable infinite-dimensional Banach space $Y$ has a dense Banach
subspace of complexity class $\boldsymbol{\Sigma}^0_2$, the index $\tfrac12$
of {prf:ref}`thm-cc-banach-classification`. This already follows from the
case $\alpha=0$ of Theorem 2.7 of {cite}`BDP2000`
(Subsection 1.4 of {cite}`LupiniPolishSubgroupsArXiv2026`); see also
Section 5.5 of {cite}`LupiniOperatorImages2026`.
:::

:::{prf:theorem} Banakh–Dobrowolski–Plichko {cite:p}`BDP2000`, Lupini {cite:p}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-successor-additive

Let $\lambda$ be zero or a countable limit, let $1\leq n<\omega$, and put
$\beta=1+\lambda+n$. There are a Banach space $X$ with separable bidual and a
compact injective linear operator $T\colon X\to\ell_2$ whose range $H$
satisfies
$H\in\boldsymbol{\Sigma}^0_\beta(\ell_2)\setminus\boldsymbol{\Pi}^0_\beta(\ell_2)$.
The Solecki rank of $H$ in $\ell_2$ is $\lambda+n$, and
$H\in\boldsymbol{\Sigma}^0_2\bigl(s^H_{\lambda+n-1}(\ell_2)\bigr)$.
:::

:::{prf:proof}
This is {prf:ref}`thm-cc-additive-ranges`, with $\alpha=\lambda+n$.
:::

The existence assertion is Theorem 2.7 of {cite}`BDP2000`. The paper
{cite}`LupiniPolishSubgroupsArXiv2026` gives a complete proof, using a
quotient-norm construction and a saturated-fibre calculation in place of the
norm-closedness and ball-image steps in Case 2 of the proof of
Theorem 1.10 of {cite}`BDP2000`, which is used for the classes
$\boldsymbol{\Sigma}^0_{1+\lambda+n+1}$ with $n\geq1$. For $n\geq2$ these
ranges realise the additive alternative in
{prf:ref}`thm-cc-solecki-rank-classes`.

:::{prf:corollary} A question of Hjorth, Kechris and Louveau
:label: cor-cc-hkl-question

Let $\lambda$ be zero or a countable limit and let $2\leq n<\omega$. There is a
continuous action of a Polish group on a Polish space whose orbit equivalence
relation is potentially $\boldsymbol{\Sigma}^0_{1+\lambda+n}$ but not
potentially $\boldsymbol{\Pi}^0_{1+\lambda+n}$; in the terminology of
p. 65 of {cite}`HKL1998`, its potential class is
$\boldsymbol{\Sigma}^0_{1+\lambda+n}$. In particular, $\boldsymbol{\Sigma}^0_3$
is the potential class of the orbit equivalence relation of a continuous action
of a Polish group (Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`). None of
these classes is the potential class of the orbit equivalence relation of a
Borel action of a closed subgroup of $S_\infty$ (Theorem 1 of {cite}`HKL1998`).
:::

:::{prf:proof}
Put $\beta=1+\lambda+n$, and let $H$ be the range of the operator
$T\colon X\to\ell_2$ of {prf:ref}`thm-cc-successor-additive`, so that
$H\in\boldsymbol{\Sigma}^0_\beta(\ell_2)\setminus\boldsymbol{\Pi}^0_\beta(\ell_2)$.
The Polish group $H$, with the topology transported from $X$, acts continuously
on $\ell_2$ by $h\cdot x=x-h$, since the inclusion of $H$ into $\ell_2$ is
continuous, and the orbit equivalence relation of this action is the coset
relation $E_H^{\ell_2}$. By {prf:ref}`thm-cc-potential-coset`,
$E_H^{\ell_2}$ is potentially $\boldsymbol{\Sigma}^0_\beta$ and not potentially
$\boldsymbol{\Pi}^0_\beta$. The case $\lambda=0$, $n=2$ gives
$\boldsymbol{\Sigma}^0_3$. The classes $\boldsymbol{\Sigma}^0_{1+\lambda+n}$
with $n\geq2$ do not occur in the list of Theorem 1 of {cite}`HKL1998`.
:::

Hjorth, Kechris and Louveau, in their paper received in December 1996,
remarked that very little was known about the potential Wadge classes of the
orbit equivalence relations of actions of general Polish groups, and that it
was unknown, for example, whether $\boldsymbol{\Sigma}^0_3$ can be such a class
(p. 68 of {cite}`HKL1998`). {prf:ref}`cor-cc-hkl-question` answers this. For
Polish subgroups and classes from the third level on, they had already
identified the potential class of the coset relation with the complexity class
of the subgroup (Proposition 5.1, p. 88 of {cite}`HKL1998`), so within this family
the question asks for a Polish subgroup of complexity class
$\boldsymbol{\Sigma}^0_3$. Operator ranges of this class are asserted to exist
in Theorem 2.7 of {cite}`BDP2000`, but in this case the proof there passes through
the step of Theorem 1.10 of {cite}`BDP2000` discussed above
(Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`).

:::{prf:theorem} {cite:t}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-bdp-question

For every positive countable limit ordinal $\lambda$ there are a separable
Banach space $X$ and a compact injective linear operator
$T\colon X\to\ell_2$ whose range has complexity class
$D(\boldsymbol{\Pi}^0_{\lambda+1})$: it belongs to
$D(\boldsymbol{\Pi}^0_{\lambda+1})(\ell_2)$ but to neither
$\boldsymbol{\Sigma}^0_{\lambda+1}(\ell_2)$ nor
$\boldsymbol{\Pi}^0_{\lambda+1}(\ell_2)$. Its Solecki rank is $\lambda+1$.
:::

:::{prf:proof}
{prf:ref}`thm-cc-limit-difference` gives a range $N$ of Solecki rank
$\lambda+1$ with $\ell_{\boldsymbol\Delta}(N;\ell_2)=\lambda+1/2+\varepsilon$.
Thus $N$ belongs to
$\Gamma_{\lambda+1/2+\varepsilon}=D(\boldsymbol{\Pi}^0_{\lambda+1})$ and not
to $\Gamma_{\lambda+1/2}=\boldsymbol{\Sigma}^0_{\lambda+1}$. If $N$ were
$\boldsymbol{\Pi}^0_{\lambda+1}$, it would be $\boldsymbol{\Pi}^0_\lambda$ by
{prf:ref}`thm-farah-solecki`, and its Borel class would be at most
$\lambda$.
:::

This answers affirmatively a question of Banakh, Dobrowolski and Plichko
(Question 2.11, p. 47 of {cite}`BDP2000`): in the present indexing, whether at
every positive countable limit $\lambda$ an operator image can belong to
$D(\boldsymbol{\Pi}^0_{\lambda+1})$ without belonging to
$\boldsymbol{\Sigma}^0_{\lambda+1}$ or $\boldsymbol{\Pi}^0_{\lambda+1}$; they
note that the zero case in their indexing was known. Their definition permits
a Fréchet domain, and the group construction, specialised to linear spaces,
already gives an affirmative answer in that generality. The domain of the
Banach construction contains a closed copy of $\ell_1$. The problem is also
discussed in Section 7.5 of {cite}`LupiniCorrigendum2026` and
Theorem B(4), Sections 4.1 and 4.5 of {cite}`LupiniOperatorImages2026`; the
latter gives stronger nuclear realisations using the construction of the
Corrigendum (Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`). In a problem list
published in 2007, Banakh, Cauty and Zarichnyi wrote, citing {cite}`BDP2000`,
that each Borel class of their list of classes of operator images between
separable Banach spaces, the difference classes included, contains an operator
image (p. 615 of {cite}`BanakhCautyZarichnyi2007`); for the classes
$D(\boldsymbol{\Pi}^0_{\lambda+1})$ with $\lambda$ a positive limit,
{cite}`BDP2000` gives no construction and asks Question 2.11 instead
(Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`).

:::{prf:definition} Coefficient spaces
:label: def-cc-coefficient-space

Let $X$ be a Banach space with a Schauder basis $(x_n)$. Its *coefficient
space* is

$$
\operatorname{coef}(X,(x_n))=\Bigl\{(a_n)\in\mathbb{R}^{\mathbb{N}}:
\sum_na_nx_n\text{ converges in }X\Bigr\}.
$$

The coefficient map $X\to\mathbb{R}^{\mathbb{N}}$ is a continuous injective
linear map with this range, so the coefficient space is a Banach subspace of
$\mathbb{R}^{\mathbb{N}}$ (Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`),
{cite}`Ding2017`.
:::

:::{prf:corollary} Ding's question; Banakh–Dobrowolski–Plichko {cite:p}`BDP2000`
:label: cor-cc-coefficient-spaces

If the coefficient space of a Schauder basis of a Banach space is
$\boldsymbol{\Delta}^0_3$ in $\mathbb{R}^{\mathbb{N}}$, then it is the
intersection of an $F_\sigma$ set and a $G_\delta$ set, that is, it belongs to
$D(\boldsymbol{\Pi}^0_2)=D(\boldsymbol{\Sigma}^0_2)$.
:::

:::{prf:proof}
The coefficient space is a Banach subspace, and hence a Polish subgroup, of
$\mathbb{R}^{\mathbb{N}}$. If it is $\boldsymbol{\Delta}^0_3$,
{prf:ref}`prop-cc-pi3-local` puts it in
$D(\boldsymbol{\Pi}^0_2)$. The classes $D(\boldsymbol{\Pi}^0_2)$ and
$D(\boldsymbol{\Sigma}^0_2)$ coincide, since both consist of the intersections
of an $F_\sigma$ set and a $G_\delta$ set.
:::

Ding asked in 2015 whether a coefficient space can be
$\boldsymbol{\Delta}^0_3$ without being a difference of two
$\boldsymbol{\Sigma}^0_2$ sets (Question 6.3(I), p. 1479 of {cite}`Ding2017`);
the question already appears in his preprint
(Question 7.3(I) of {cite}`Ding2015`). The corollary answers it in the negative.
For coefficient spaces it already follows from
Theorem 1.3, with $\alpha=1$ of {cite}`BDP2000`; the negative answer is stated in
p. 2198 of {cite}`LupiniJEMS2026` and discussed further in
Theorem A(i), Section 5.4, Proposition 5.6 of {cite}`LupiniOperatorImages2026`.
