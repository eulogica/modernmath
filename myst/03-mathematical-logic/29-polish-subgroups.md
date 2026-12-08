(sec-polish-subgroups)=
# Polish subgroups

A continuous homomorphism between Polish groups can have a range that is far
from closed. Its range nevertheless carries a natural Polish group topology,
inherited from the quotient by the kernel, and is a Borel subset of the
target. These ranges are the Polish subgroups of this section. The
terminology is that of Lupini's paper {cite}`LupiniPolishSubgroupsArXiv2026`,
which is adopted throughout the encyclopaedia; in most of the literature these
subgroups are called Polishable. Solecki's canonical approximation of a Polish
subgroup by a decreasing transfinite sequence of Polish subgroups connects its
intrinsic topology with its Borel complexity, which is the subject of
[](#sec-complexity-classes). The results of the paper, with their
proofs, are reproduced in
[](#sec-proofs-polish-subgroups)–[](#sec-proofs-operator-ranges).

:::{prf:definition} Polish subgroups
:label: def-cc-polish-subgroup

Let $G$ be a Polish group. A subgroup $H$ of $G$ is a *Polish subgroup* of
$G$ if it is Borel in $G$ and there is a Polish group topology on $H$ whose
open sets are Borel in $G$. Such a topology is unique
(see also {prf:ref}`prop-cc-polish-subgroup-ranges`), and $H$ is always regarded
as a Polish group with it; it is in general finer than the subspace topology.
The *coset equivalence relation* of $H$ is the equivalence relation
$E_H^G$ on $G$ given by

$$
x\mathrel{E_H^G}y\iff x^{-1}y\in H.
$$

It is the orbit equivalence relation of the action $h\cdot x=xh^{-1}$ of $H$
on $G$, which makes $G$ a Polish $H$-space
(Section 2 of {cite}`LupiniPolishSubgroupsArXiv2026`); see also
Section 2.2 of {cite}`BeckerKechris1996`. Polish subgroups are usually called
*Polishable subgroups* (Section 1.6 of {cite}`BeckerKechris1996`; Section 1.2 of {cite}`FarahSolecki2006`); the term used here is that of {cite}`LupiniPolishSubgroupsArXiv2026`.
:::

:::{prf:proposition} Ranges of continuous homomorphisms
:label: prop-cc-polish-subgroup-ranges

Let $G$ be a Polish group and $H$ a subgroup of $G$. Then $H$ is a Polish
subgroup of $G$ if and only if there are a Polish group $K$ and a continuous
homomorphism $\varphi\colon K\to G$ with $\varphi(K)=H$. A Polish group
topology on $H$ whose open sets are Borel in $G$ is unique, generates the
Borel structure that $H$ inherits from $G$, and makes the inclusion map
$H\to G$ continuous (Section 2 of {cite}`LupiniPolishSubgroupsArXiv2026`).
:::

:::{prf:proof}
Let $\tau$ be a Polish group topology on $H$ whose open sets are Borel in $G$.
Then $H$ is Borel in $G$, so it is a standard Borel space with the Borel
structure inherited from $G$ ({prf:ref}`cor-borel-subspace-standard`),
and every $\tau$-Borel set is Borel in $G$. The identity map from $H$, with the
inherited Borel structure, to $(H,\tau)$ is thus a Borel bijection between
standard Borel spaces, and hence a Borel isomorphism
({prf:ref}`thm-lusin-souslin`). So $\tau$ generates the inherited Borel
structure. The inclusion map $(H,\tau)\to G$ is then a Borel homomorphism
between Polish groups, and hence continuous
({prf:ref}`thm-automatic-continuity`); this proves one implication, with
$K=(H,\tau)$. If $\tau'$ is another such topology, the identity maps between
$(H,\tau)$ and $(H,\tau')$ are Borel homomorphisms, hence continuous, and so
$\tau=\tau'$ (Theorem 9.10 of {cite}`Kechris1995`).

Conversely, let $\varphi\colon K\to G$ be a continuous homomorphism with range
$H$. Its kernel $N$ is a closed normal subgroup of $K$, so $K/N$ is a Polish
group ({prf:ref}`thm-quotients`) (Theorem 2.2.10 of {cite}`Gao2009`), and $\varphi$ induces a continuous
injective homomorphism $\tilde\varphi\colon K/N\to G$ with range $H$. By
{prf:ref}`thm-lusin-souslin`, $H$ is Borel in $G$ and $\tilde\varphi$ maps
the Borel sets of $K/N$ onto Borel subsets of $G$; see also the proof of
Theorem 2.3.3 of {cite}`Gao2009`. Transporting the topology of $K/N$ along
$\tilde\varphi$ gives a Polish group topology on $H$ whose open sets are Borel
in $G$.
:::

:::{prf:example}
:label: ex-cc-polish-subgroups

Let $G$ be a Polish group.

1. Closed subgroups of $G$ are Polish subgroups, with the subspace topology
   ({prf:ref}`prop-closed-subgroups`). A subgroup that is Polish in the
   subspace topology is closed; a Polish subgroup in general is not.

1. For $1\leq p<\infty$, the groups $\ell^p$ and $c_0$ are Polish subgroups
   of $\mathbb{R}^{\mathbb{N}}$, with their Banach space topologies
   ({prf:ref}`def-ellp`).

1. More generally, the range of a continuous linear map between separable
   Fréchet spaces is a Polish subgroup of the target; the Fréchet and Banach
   subspaces of [](#sec-operator-ranges) are the ranges of such maps.

1. The intersection of a sequence of Polish subgroups of $G$ is a Polish
   subgroup of $G$, and it is non-Archimedean if all of them are
   (see also {prf:ref}`lem-cc-intersection-polishable`).
:::

:::{prf:definition} Complexity classes
:label: def-cc-complexity-class

Let $X$ be a Polish space and $1\leq\xi<\omega_1$. The class
$D(\boldsymbol{\Pi}^0_\xi)(X)$ consists of the differences $A\setminus B$ of
two $\boldsymbol{\Pi}^0_\xi$ subsets of $X$, that is, of the intersections of
a $\boldsymbol{\Pi}^0_\xi$ set with a $\boldsymbol{\Sigma}^0_\xi$ set. For
$\Gamma$ one of $\boldsymbol{\Sigma}^0_\xi$, $\boldsymbol{\Pi}^0_\xi$ and
$D(\boldsymbol{\Pi}^0_\xi)$, a set $A\subseteq X$ has *complexity class*
$\Gamma$ if $A\in\Gamma(X)$ and $X\setminus A\notin\Gamma(X)$, that is, if it
belongs to $\Gamma$ and not to the dual class
(Subsection 1.1 of {cite}`LupiniPolishSubgroupsArXiv2026`). A proper open subgroup of a
Polish group is clopen, so the classification of
[](#sec-complexity-classes) concerns nonopen subgroups.
:::

:::{prf:definition} Potential complexity
:label: def-cc-potential-complexity

Let $\Gamma$ be a class of sets in Polish spaces closed under continuous
preimages, such as one of the classes $\boldsymbol{\Sigma}^0_\xi$,
$\boldsymbol{\Pi}^0_\xi$ or $D(\boldsymbol{\Pi}^0_\xi)$ of
{prf:ref}`def-cc-complexity-class`. An equivalence relation $E$ on a
Polish space $X$ is *potentially* $\Gamma$ if there is a Polish topology
on $X$, with the same Borel sets as the given one, in which $E$ belongs to
$\Gamma(X\times X)$. The notion is due to Louveau
(Definition 1, p. 152 of {cite}`Louveau1994`); see also p. 65 of {cite}`HKL1998`.
:::

:::{prf:theorem} Potential complexity of coset relations
:label: thm-cc-potential-coset

Let $G$ be a Polish group and $H$ a Polish subgroup of $G$. For every
$1\leq\xi<\omega_1$ and every
$\Gamma\in\{\boldsymbol{\Sigma}^0_\xi,\boldsymbol{\Pi}^0_\xi,
D(\boldsymbol{\Pi}^0_\xi)\}$, the coset relation $E_H^G$ is potentially
$\Gamma$ if and only if $H\in\Gamma(G)$. In particular, $E_H^G$ is potentially
closed exactly when $H$ is closed. The equivalence holds for every Borel
subgroup $H$ of $G$, with no normality assumption
(Proposition 3.1 of {cite}`LupiniPolishSubgroupsArXiv2026`); for Polish subgroups and
$\xi\geq3$ it is due to Hjorth, Kechris and Louveau
(Propositions 5.1–5.2 of {cite}`HKL1998`).
:::

:::{prf:proof}
The equivalence is {prf:ref}`thm-cc-polishable-complexity`(3), and its case
$\Gamma=\boldsymbol{\Pi}^0_1$ is the assertion on closed subgroups. For
arbitrary Borel subgroups it is {prf:ref}`prop-cc-criterion`.
:::

A $G_\delta$ Polish subgroup is closed ({prf:ref}`thm-farah-solecki`), so
$E_H^G$ is even potentially $\boldsymbol{\Pi}^0_2$ only when $H$ is closed
({prf:ref}`thm-cc-polishable-complexity`(1)).

:::{prf:definition} Solecki subgroups and Solecki rank
:label: def-cc-solecki-subgroups

Let $H$ be a Polish subgroup of a Polish group $G$. Solecki showed that $G$ has
a smallest $\boldsymbol{\Pi}^0_3$ subgroup containing $H$, denoted
$s_1^H(G)$ (Lemma 2.3 of {cite}`Solecki1999`); explicitly,

$$
s_1^H(G)=\bigcap_V\bigcup_{z_0,z_1\in H}\bigl(z_0\overline{V}^{\,G}\cap\overline{V}^{\,G}z_1\bigr),
$$

where $V$ ranges over the open neighbourhoods of the identity in $H$ and
$\overline{V}^{\,G}$ is the closure of $V$ in $G$. It is a Polish subgroup of
$G$ in which $H$ is dense. The *Solecki subgroups* $s_\alpha^H(G)$, for
$\alpha<\omega_1$, are defined by

$$
s_0^H(G)=\overline{H}^{\,G},\qquad
s_{\alpha+1}^H(G)=s_1^H\bigl(s_\alpha^H(G)\bigr),\qquad
s_\lambda^H(G)=\bigcap_{\beta<\lambda}s_\beta^H(G)
$$

for nonzero limits $\lambda$, where each $s_\alpha^H(G)$ carries its own
Polish group topology. Each is a Polish subgroup of $G$ containing $H$ as a
dense subgroup, and the sequence reaches $H$ at a countable stage
(Theorem 2.1 of {cite}`Solecki1999`); the least such stage is the *Solecki
rank* of $H$ in $G$, written $\operatorname{rank}_{\mathrm{Sol}}(H,G)$
(Section 4 of {cite}`LupiniPolishSubgroupsArXiv2026`). The Solecki subgroups were also
studied in {cite}`Solecki2009,FarahSolecki2006`.
Compare {prf:ref}`rem-solecki-subfunctors`.
:::

:::{prf:theorem} Minimality of the Solecki subgroups
:label: thm-cc-solecki-minimality

Let $H$ be a Polish subgroup of a Polish group $G$ and let $\alpha<\omega_1$.
Then $s_\alpha^H(G)$ is the smallest
$\boldsymbol{\Pi}^0_{1+\alpha+1}$ subgroup of $G$ containing $H$
(Theorem 5.4 of {cite}`LupiniPolishSubgroupsArXiv2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-cc-characterize-solecki`.
:::

:::{prf:theorem} Farah–Solecki
:label: thm-farah-solecki

Let $H$ be a Polish subgroup of a Polish group $G$, and let $\lambda<\omega_1$
be zero or a limit ordinal. If $H\in\boldsymbol{\Pi}^0_{1+\lambda+1}(G)$, then
$H\in\boldsymbol{\Pi}^0_{1+\lambda}(G)$ (Corollary 3.4 of {cite}`FarahSolecki2006`).
In particular, a $G_\delta$ Polish subgroup is closed.
:::

:::{prf:theorem} Hjorth–Kechris–Louveau
:label: thm-hkl-nonarchimedean

Let $H$ be a Polish subgroup of a Polish group $G$ whose Polish group topology
is non-Archimedean, and let $\lambda<\omega_1$ be zero or a limit ordinal. If
$H\in\boldsymbol{\Sigma}^0_{1+\lambda+2}(G)$, then
$H\in\boldsymbol{\Sigma}^0_{1+\lambda+1}(G)$. For positive limits $\lambda$
this follows from Theorem 4.1(iii) of {cite}`HKL1998`; the case $\lambda=0$ is
proved in Proposition 6.6 of {cite}`LupiniPolishSubgroupsArXiv2026`.
:::

:::{prf:proof}
This is {prf:ref}`prop-cc-hkl2`.
:::

:::{prf:theorem} {cite:t}`Hjorth2006`
:label: thm-hjorth-unbounded

Every uncountable abelian Polish group has Polish subgroups of unbounded
Borel complexity: for every $\xi<\omega_1$ it has a Polish subgroup that is
not $\boldsymbol{\Pi}^0_\xi$ {cite}`Hjorth2006`.
:::
