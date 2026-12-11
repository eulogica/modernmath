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

:::{prf:theorem} {cite:t}`Hjorth2006`
:label: thm-hjorth-unbounded

Every uncountable abelian Polish group has Polish subgroups of unbounded
Borel complexity: for every $\xi<\omega_1$ it has a Polish subgroup that is
not $\boldsymbol{\Pi}^0_\xi$ {cite}`Hjorth2006`.
:::

(sec-proofs-polish-subgroups)=
## Proofs: Polish subgroups, potential complexity and Solecki subgroups

This subsection and the four that follow reproduce, from the paper of Lupini
{cite}`LupiniPolishSubgroupsArXiv2026` in its second arXiv version, of 26 November
2026, the proofs of the results stated in [](#sec-polish-subgroups),
[](#sec-complexity-classes) and [](#sec-operator-ranges); the paper continues at
the end of [](#sec-complexity-classes) and [](#sec-operator-ranges). The paper is an
amended edition of the paper {cite}`LupiniJEMS2026` that incorporates, with proofs,
the corrections of the Corrigendum {cite}`LupiniCorrigendum2026`; its terminology is
the one adopted throughout this encyclopaedia, so that Polish subgroups are the
subgroups usually called Polishable. The text is that of the paper, with British
spelling and with the names of the fractional indices of
{prf:ref}`def-cc-fractional-classes`: its sections appear as subsections, its macros are expanded and its
labels renamed, and of its introduction only the statements of the main results
are kept. These subsections reproduce Sections 2–4 of the paper. As in the paper,
$\mathbb{N}=\{1,2,\ldots\}$ and $\omega=\{0,1,\ldots\}$. The paper has not been
refereed. Each result of [](#sec-polish-subgroups)–[](#sec-operator-ranges)
is proved under its statement there, from those of the paper. Where the
encyclopaedia requires every statement to be self-contained and every result
to be proved or sourced, the reproduced text is amended, and the part of the
paper concerned says so: here, the source of {prf:ref}`prop-cc-fs-reduce`
is named in its header.

(sec-cc-main-results)=
## Main results of the paper

The Solecki rank and the complexity classes are those of
{prf:ref}`def-cc-solecki-subgroups` and {prf:ref}`def-cc-complexity-class`. The
fractional indices, the Borel index $\ell_{\boldsymbol\Delta}$ and the sets
$\mathcal I_{\mathbb Z}$ and $\mathcal I_{\mathrm B}$ are those of
{prf:ref}`def-cc-fractional-classes`, and [the table of fractional indices](#tab-fractional-classes)
is the table of fractional indices there. Fréchet subspaces and Banach subspaces
are the ranges of continuous injective linear maps from separable Fréchet and
Banach spaces ({prf:ref}`def-cc-frechet-banach`).

:::{prf:theorem}
:label: thm-cc-classification

Let $H$ be a nonopen Polish subgroup of a Polish group $G$, and let
$\rho$ be its Solecki rank.

1. If $\rho$ is zero or a limit ordinal, then the complexity class
   of $H$ is $\boldsymbol\Pi^0_{1+\rho}$.
2. If $\rho$ is a successor, then the complexity class of $H$ is
   one of $\boldsymbol\Sigma^0_{1+\rho}$, $D(\boldsymbol\Pi^0_{1+\rho})$,
   and $\boldsymbol\Pi^0_{1+\rho+1}$. With $S=s_{\rho-1}^H(G)$, it is
   $\boldsymbol\Pi^0_{1+\rho+1}$ unless $H\in D(\boldsymbol\Pi^0_2)(S)$.
   It is $\boldsymbol\Sigma^0_{1+\rho}$ if and only if
   $H\in\boldsymbol\Sigma^0_2(S)$ when $\rho-1$ is zero or a limit, and
   if and only if $H\in\boldsymbol\Sigma^0_3(s_{\rho-2}^H(G))$ when
   $\rho-1$ is a successor.

Conversely, for every $\rho<\omega_1$, each class listed for $\rho$ is
the complexity class of a nonopen Polish subgroup of Solecki rank
$\rho$ of some Polish group. All of them, except
$\boldsymbol\Sigma^0_{1+\rho}$ with $\rho-1$ a successor, occur among
the Polish subgroups of $\mathbb Z^{\mathbb N}$.
:::

In this notation, {prf:ref}`thm-cc-classification` states that
every nonopen Polish subgroup $H$ of a Polish group $G$ satisfies

$$
 \ell_{\boldsymbol\Delta}(G/H)\in\omega_1^{\boldsymbol\Delta},
$$ (eq-cc-upper)

that its complexity class is the class in the last column of
[the table of fractional indices](#tab-fractional-classes) at this index, that every index in
$\omega_1^{\boldsymbol\Delta}$ occurs, and that every index in
$\mathcal I_{\mathbb Z}$ is realised by a nonopen Polish subgroup of
$\mathbb Z^{\mathbb N}$. The indices outside $\mathcal I_{\mathbb Z}$
are the indices $\sigma+1/2-\varepsilon$ with $\sigma$ a successor;
each of them is realised by a Banach subspace of a Hilbert space
({prf:ref}`thm-cc-additive-ranges`).

:::{prf:theorem}
:label: thm-cc-classification-nonarchimedean

Let $H$ be a nonopen Polish subgroup of a Polish group $G$.
If the intrinsic Polish group $H$ is non-Archimedean, then

$$
 \ell_{\boldsymbol\Delta}(G/H)\in\omega_1[1/2].
$$

Conversely, every $\xi\in\omega_1[1/2]$ is realised by a nonopen
non-Archimedean Polish subgroup of $\mathbb Z^{\mathbb N}$.
:::

:::{prf:theorem}
:label: thm-cc-classification-frechet

The possible Borel indices of the ranges of nonsurjective continuous
linear maps between separable Fréchet spaces are exactly
$\omega_1^{\boldsymbol\Delta}$. More explicitly, for every such
$T:X\to Y$ one has
$\ell_{\boldsymbol\Delta}(T(X);Y)\in\omega_1^{\boldsymbol\Delta}$,
and every index in this set occurs. The corresponding exact
nonselfdual complexity classes are given by
[the table of fractional indices](#tab-fractional-classes).
:::

:::{prf:theorem}
:label: thm-cc-classification-banach

The possible Borel indices of the ranges of nonsurjective continuous
linear maps between separable Banach spaces are exactly
$\mathcal I_{\mathrm B}$. Thus they are all the indices in
$\omega_1^{\boldsymbol\Delta}$ except the positive limit ordinals.
For every $\xi\in\mathcal I_{\mathrm B}$ there are separable
Banach spaces $X,Y$ and a nonsurjective compact injective linear operator
$T:X\to Y$ with $\ell_{\boldsymbol\Delta}(T(X);Y)=\xi$.
The corresponding exact nonselfdual complexity classes are given by
[the table of fractional indices](#tab-fractional-classes).
:::

(sec-cc-polishable)=
## Polish subgroups

A *Polish space* is a second countable topological space whose topology
is induced by a complete metric. A *Polish group* is a group in the
category of Polish spaces, namely a Polish space that is endowed with a
continuous group operation such that the function that maps each element to
its inverse is also continuous (in fact, the latter requirement holds
automatically; see the remark after (Corollary 9.15 of {cite}`Kechris1995`)). A subgroup $H$ of a Polish group $G$ is called a *Polish
subgroup* if it is Borel and there exists a Polish group topology on $H$
whose open sets are Borel in $G$. If such a topology on $H$
exists, it is unique by Theorem 9.10 of {cite}`Kechris1995`. In the
following, we will regard $H$ as a Polish group with respect to its unique
Polish group topology, which is in general finer than the subspace topology
induced from $G$. Equivalently, $H$ is a Polish subgroup of $G$ if and
only if there exists a Polish group $\tilde{H}$ and a continuous group
homomorphism $\varphi :\tilde{H}\rightarrow G$ with image equal to $H$.
Noticing that one can assume without loss of generality that $\varphi $ is
an injection, the equivalence of the two definitions follows from Theorem 9.10 of {cite}`Kechris1995` and the fact that if $f:X\rightarrow Y$
is an injective Borel function between standard Borel spaces, then for
every Borel $A\subseteq X$, $f(A)$ is
a Borel subset of $Y$ and $f|_{A}$ is a Borel isomorphism between $A$ and $f(A)$ (Corollary 15.2 of {cite}`Kechris1995`). If $G$ is a Polish group
and $H\ $is a Polish subgroup of $G$, then $G$ is a *Polish* $H$
*-space* with respect to the action $h\cdot x=xh^{-1}$ of $H$ on $G$ (Section 2.2 of {cite}`BeckerKechris1996`). Its orbit relation is $E_H^G$, defined by $x^{-1}y\in H$. Recall that a Polish group $G$ is 
*non-Archimedean* if it admits a basis of neighbourhoods of the identity
consisting of open subgroups; see Theorem 2.4.1 of {cite}`Gao2009`
for equivalent characterisations.

:::{prf:remark} Terminology
:label: rem-cc-terminology

The subgroups called *Polish subgroups* here are usually called
*Polishable subgroups* in the descriptive set theory literature;
see Section 1.6 of {cite}`BeckerKechris1996` and
Section 1.2 of {cite}`FarahSolecki2006`. We always equip such a subgroup
with its unique Polish group topology compatible with the inherited
Borel structure. This topology can be strictly finer than the subspace
topology. Likewise, our terms *Fréchet subspace* and
*Banach subspace* refer to the compatible intrinsic complete
topology, which need not be the topology inherited from the containing
space. The inclusion map is continuous in each case.
:::

:::{prf:lemma}
:label: lem-cc-intersection-polishable

Suppose that $G$ is a Polish group.
Let $\left( G_{n}\right) _{n\in \omega }$ be a sequence of Polish
subgroups of $G$. Then $G_{\omega }:=\bigcap_{n\in \omega }G_{n}$ is a
Polish subgroup of $G$. If $G_{n}$ is non-Archimedean for every $n\in
\omega $, then $G_{\omega }$ is non-Archimedean as well. Suppose, in
addition, that the family $(G_n)_{n\in\omega}$ is
*downward-directed under inclusion*: for every $m,n\in\omega$
there exists $k\in\omega$ such that $G_k\subseteq G_m\cap G_n$.
If $A\subseteq G_{\omega }$ is dense in $G_{n}$ for every $n\in\omega$,
then $A$ is dense in $G_{\omega }$ with its canonical Polish topology.
:::

:::{prf:proof}

We have that $G_{\omega }$ is the image of the Polish group

$$
Z:=\left\{ \left( x_{n}\right) _{n\in \omega }\in \prod_{n\in \omega
}G_{n}:\forall n\in \omega \text{, }x_{n}=x_{n+1}\right\} \subseteq
\prod_{n\in \omega }G_{n}
$$

under the continuous injective group homomorphism $Z\rightarrow G$, $\left(
x_{n}\right) _{n\in \omega }\mapsto x_{0}$. This shows that $G_{\omega }$ is
Polish. If $G_{n}$ is non-Archimedean for every $n\in \omega $, then $Z$
is non-Archimedean, and hence $G_{\omega }$ is non-Archimedean as well.

For the density assertion, assume that the family is downward-directed.
The diagonal description gives a basis for the topology on $G_\omega$
consisting of finite intersections

$$
 B=G_\omega\cap U_1\cap\cdots\cap U_r,
$$

where $U_i$ is open in some $G_{n_i}$. Suppose that $B$ is nonempty,
and choose $x\in B$. Directedness gives an index $m$ such that
$G_m\subseteq\bigcap_{i=1}^r G_{n_i}$.
Each inclusion $G_m\to G_{n_i}$ is a Borel homomorphism between
the canonical Polish groups, and is therefore continuous.
Thus $G_m\cap U_1\cap\cdots\cap U_r$ is a nonempty open subset of
$G_m$, containing $x$, and meets $A$ by density in $G_m$.
Since $A\subseteq G_\omega$, this point belongs to $B$.
Every nonempty basic open set in $G_\omega$ therefore meets $A$.
:::

(sec-cc-potential)=
## Potential complexity

This section shows that the complexity of a Polish subgroup $H$ of a
Polish group $G$ coincides with the potential complexity of its coset
equivalence relation $E_H^G$
({prf:ref}`thm-cc-polishable-complexity`). This is the device
through which Borel reductions between coset relations transfer
complexity bounds in [](#sec-cc-coset-maps). The equivalence
holds for every Borel subgroup ({prf:ref}`prop-cc-criterion`),
with one argument at all levels: category quantifiers applied to
the sections of a single Borel relation. We also show that the duals
of the difference classes do not occur as exact classes of Polish
subgroups ({prf:ref}`lem-cc-difference`), give an example separating
$\boldsymbol\Sigma^0_2$ from $D(\boldsymbol\Pi^0_2)$, and recall the
collapse of Farah and Solecki above limit levels.

A *complexity class* $\Gamma $ is a function $X\mapsto \Gamma \left(
X\right) $ that assigns to each Polish space $X$ a collection $\Gamma \left(
X\right) $ of Borel subsets, such that if $X,Y$ are Polish spaces and $f:X\rightarrow Y$ is a continuous function, then $f^{-1}(A)\in \Gamma \left(
X\right) $ for every $A\in \Gamma \left( Y\right) $. For a complexity class $\Gamma $, we let $D\left( \Gamma \right) $ be the complexity class
consisting of *differences* between sets in $\Gamma $. For the
Borel classes considered here, $D(\boldsymbol\Pi^0_\alpha)
=D(\boldsymbol\Sigma^0_\alpha)$, denoted by
$D_2(\boldsymbol\Sigma^0_\alpha)$ in
Section 22.E of {cite}`Kechris1995`. We let $\check{\Gamma}$ be the *dual* complexity
class of $\Gamma $, such that $\check{\Gamma}\left( X\right) $ comprises the 
*complements* of the elements of $\Gamma \left( X\right) $. We say that 
$\Gamma $ is self-dual if $\Gamma =\check{\Gamma}$. If $\Gamma $ is a
complexity class that is not self-dual, then we say that $\Gamma $ is the
complexity class of $A\subseteq X$ if $A\in \Gamma \left( X\right) $ and $A\notin \check{\Gamma}\left( X\right) $. We will be mainly interested in the
complexity classes $\boldsymbol{\Sigma }_{\alpha }^{0}$, $\boldsymbol{\Pi }
_{\alpha }^{0}$, $\boldsymbol{\Delta }_{\alpha }^{0}$, and $D(\boldsymbol{
\Pi }_{\alpha }^{0})$ for $1\leq\alpha<\omega _1$; see Section 11.B of {cite}`Kechris1995`.

If $X$ is a standard Borel space and $E$ is an equivalence relation on $X$,
then $E$ has potential complexity $\Gamma $ if there exists a Polish
topology $\tau $ on $X$ that induces the Borel structure of $X$ such that $E\in \Gamma \left( \tau \times \tau \right) $ (Definition 1, p. 152 of {cite}`Louveau1994`). This is equivalent to the assertion that there
exists a Borel equivalence relation $F$ on a Polish space $Y$ such that
$F\in\Gamma(Y\times Y)$ and $E\leq_B F$. Indeed, one implication
uses the identity map. Conversely, choose a Polish realisation of
the standard Borel space $X$ and a Borel reduction $f:X\to Y$.
Refine the topology on $X$, preserving its Borel sets, to make the
inverse images under $f$ of a countable open basis of $Y$ open
(Theorem 13.11 of {cite}`Kechris1995`). Then $f$ is continuous,
and $E=(f\times f)^{-1}(F)$ belongs to $\Gamma$.
Compare (Lemma 12.5.4 of {cite}`Gao2009`) for orbit relations.

:::{prf:proposition}
:label: prop-cc-criterion

Let $K$ be a Borel subgroup of a Polish group $P$, let
$1\leq\alpha<\omega_1$, and let

$$
 \Gamma\in\{\boldsymbol{\Sigma}^0_\alpha,\boldsymbol{\Pi}^0_\alpha,
            D(\boldsymbol{\Pi}^0_\alpha)\}.
$$

Then $E_K^P$ is potentially $\Gamma$ if and only if $K\in\Gamma(P)$.
:::

:::{prf:proof}

If $K\in\Gamma(P)$, then $E_K^P\in\Gamma(P\times P)$, since it is the
inverse image of $K$ under the continuous map $(x,y)\mapsto x^{-1}y$.

Conversely, by the equivalence just recalled there are a Polish
space $Y$, an equivalence relation $F\in\Gamma(Y\times Y)$, and a
Borel reduction $f\colon P\to Y$ of $E_K^P$ to $F$. There is a
comeager $G_\delta$ set $C\subseteq P$ such that the restriction of
$f$ to $C$ is continuous (Theorem 8.38 of {cite}`Kechris1995`).
Then $E_K^P\cap(C\times C)$ is the inverse image of $F$ under the
continuous map $C\times C\to Y\times Y$ induced by $f$, so it is
relatively $\Gamma$ in $C\times C$, and there is
$B\in\Gamma(P\times P)$ such that

$$
 B\cap(C\times C)=E_K^P\cap(C\times C).
$$

Put

$$
 A=\{(h,x)\in P\times P:(x,xh)\in B\}.
$$

Then $A\in\Gamma(P\times P)$, as the inverse image of $B$ under a
continuous map. Fix $h\in P$. The set $C\cap Ch^{-1}$ is comeager in
$P$, and for each of its points $x$ both $x$ and $xh$ lie in $C$;
hence $(h,x)\in A$ if and only if $h=x^{-1}(xh)\in K$. Thus the
section $A_h=\{x\in P:(h,x)\in A\}$ is comeager in $P$ if $h\in K$,
and meager in $P$ if $h\notin K$. Consequently

$$
 K=\{h\in P:A_h\text{ is nonmeager}\}
  =\{h\in P:A_h\text{ is comeager}\}.
$$ (eq-cc-section-dichotomy)

The nonmeager-section quantifier preserves additive classes, and the
comeager-section quantifier preserves multiplicative classes
(Exercises 22.22–22.23 of {cite}`Kechris1995`). By
{eq}`eq-cc-section-dichotomy`, $K\in\boldsymbol\Sigma^0_\alpha(P)$ if
$\Gamma=\boldsymbol\Sigma^0_\alpha$, and
$K\in\boldsymbol\Pi^0_\alpha(P)$ if $\Gamma=\boldsymbol\Pi^0_\alpha$.

Suppose finally that $\Gamma=D(\boldsymbol\Pi^0_\alpha)$. Write
$A=Q\setminus R$ with $Q,R\in\boldsymbol\Pi^0_\alpha(P\times P)$,
and let $Q^*$ and $R^*$ be the sets of those $h\in P$ for which $Q_h$,
respectively $R_h$, is comeager in $P$. Both belong to
$\boldsymbol\Pi^0_\alpha(P)$. If $h\in K$, then $Q_h\supseteq A_h$ is
comeager, while $R_h$ is disjoint from the comeager set $A_h$ and is
therefore meager; thus $h\in Q^*\setminus R^*$. If $h\notin K$ and
$Q_h$ is comeager, then $R_h\supseteq Q_h\setminus A_h$ is comeager,
since $A_h$ is meager; thus $h\notin Q^*\setminus R^*$. Therefore
$K=Q^*\setminus R^*\in D(\boldsymbol\Pi^0_\alpha)(P)$.
:::

For $\alpha\geq3$ and Polish subgroups, {prf:ref}`prop-cc-criterion`
is due to Hjorth, Kechris, and Louveau
(Propositions 5.1–5.2 of {cite}`HKL1998`).
For Polish subgroups, membership in the dual of a difference class
reduces to membership in one of the two classes involved.

:::{prf:lemma}
:label: lem-cc-difference

Suppose that $G$ is a Polish group, and $H$ is a
Polish subgroup of $G$. Let $1\leq\alpha<\omega_1$. If $H$ is $\check{D}(\boldsymbol{\Pi }_{\alpha }^{0})$, then $H$ is either $\boldsymbol{
\Pi }_{\alpha }^{0}$ or $\boldsymbol{\Sigma }_{\alpha }^{0}$.
:::

:::{prf:proof}

Adopt the notation of the Vaught transform with respect to the left
translation action of $H$ on $G$. We have that $H=A\cup B$ where $A$ is $\boldsymbol{\Sigma }_{\alpha }^{0}$ and $B$ is $\boldsymbol{\Pi }_{\alpha
}^{0}$. If $x\in H$, then we have that either $x\in A^{\Delta H}$ or $x\in
B^{\ast H}$. Since $A^{\Delta H}$ and $B^{\ast H}$ are $H$-invariant, we
have that either $H\subseteq A^{\Delta H}$ or $H\subseteq B^{\ast H}$. Since 
$A^{\Delta H}$ and $B^{\ast H}$ are contained in $H$, we have that either $H=A^{\Delta H}$ or $H=B^{\ast H}$. This concludes the proof.
:::

For Polish subgroups, {prf:ref}`prop-cc-criterion` takes the
following form.

:::{prf:theorem}
:label: thm-cc-polishable-complexity

Let $G$ be a Polish group, let $H$ be a Polish subgroup of $G$, and
let $E_H^G$ be its coset equivalence relation.

1. $E_H^G$ is potentially $\boldsymbol{\Pi}^0_2$ if and only if $H$ is closed in $G$.
2. $E_H^G$ is potentially $\boldsymbol{\Sigma}^0_2$ if and only if
   $H\in\boldsymbol{\Sigma}^0_2(G)$.
3. For every $1\leq\alpha<\omega_1$ and
   
   
   $$
    \Gamma\in\{\boldsymbol{\Sigma}^0_\alpha,\boldsymbol{\Pi}^0_\alpha,D(\boldsymbol{\Pi}^0_\alpha)\},
   $$
   
   
   $E_H^G$ is potentially $\Gamma$ if and only if $H\in\Gamma(G)$.

In fractional notation, for every $\xi\in\omega_1^{\mathrm{Ph}}$,

$$
 E_H^G\text{ is potentially }\Gamma_\xi
 \quad\Longleftrightarrow\quad
 H\in\Gamma_\xi(G)
 \quad\Longleftrightarrow\quad
 \ell_{\boldsymbol\Delta}(G/H)\leq\xi.
$$

:::

Item (2) is the case $\alpha=2$ of Item (3); it is stated separately
because it is used repeatedly below.

:::{prf:proof}

Items (2) and (3) are instances of {prf:ref}`prop-cc-criterion`.
By Item (3), $E_H^G$ is potentially $\boldsymbol\Pi^0_2$ exactly when
$H$ is $G_\delta$ in $G$. A $G_\delta$ subgroup is closed: $H$ is then
a dense $G_\delta$ subset of the Polish group $\overline H^{\,G}$, so
each coset of $H$ in $\overline H^{\,G}$ is comeager there, and two
cosets cannot be disjoint. This proves Item (1). The fractional
formulation follows by applying these equivalences to each pointclass
of [the table of fractional indices](#tab-fractional-classes). At a lower fractional value the
pointclass is a union, so membership, and potential membership,
means membership in one of its two constituent pointclasses.
:::

:::{prf:example}
:label: ex-cc-bv

There is a Polish subgroup $H\leq\mathbb R^{\mathbb N}$ with
$H\in D(\boldsymbol{\Pi}^0_2)(\mathbb R^{\mathbb N})$ for which $E_H^{\mathbb R^{\mathbb N}}$ is not
potentially $\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:proof}

Take

$$
 H=\operatorname{bv}_0(\mathbb R)
 =\left\{x\in\mathbb R^{\mathbb N}:x_n\longrightarrow0,\quad
          \sum_{n=1}^{\infty}|x_n-x_{n+1}|<\infty\right\}.
$$

The variation norm $\|x\|_{\mathrm{var}}=\sum_n|x_n-x_{n+1}|$ makes
$H$ a separable Banach space: the map

$$
 \ell_1\longrightarrow H,\qquad
 (a_n)_n\longmapsto\bigl(\sum_{k\geq n}a_k\bigr)_n
$$

is an isometric isomorphism. Its inclusion into $\mathbb R^{\mathbb N}$ is
continuous, so $H$ is Polish.

Let $\mathrm{BV}$ consist of the sequences with finite variation.
Its bounded variation sublevel sets are closed in the product
topology, so $\mathrm{BV}$ is $\boldsymbol{\Sigma}^0_2$. The set

$$
 L=\{x:\liminf_n|x_n|=0\}
   =\bigcap_{k,m\in\mathbb N}\bigcup_{n\geq m}\{x:|x_n|<1/k\}
$$

is $G_\delta$. Since every sequence of finite variation converges,
$H=\mathrm{BV}\cap L\in D(\boldsymbol{\Pi}^0_2)$.

Suppose that $H=\bigcup_jF_j$ with each $F_j$ closed in $\mathbb R^{\mathbb N}$.
Baire category in the Banach topology of $H$ gives $z\in H$,
$\varepsilon>0$, and $j$ such that

$$
 z+B_{\mathrm{var}}(0,\varepsilon)\subseteq F_j.
$$

The product-closed set $F_j-z\subseteq H$ then contains
$B_{\mathrm{var}}(0,\varepsilon)$. Choose $0<c<\varepsilon$.
For every $m\in\mathbb N$, the sequence $x^{(m)}$ defined by

$$
 x^{(m)}_n=
 \begin{cases}c,&n\leq m,\\0,&n>m\end{cases}
$$

has variation norm $c$. These sequences lie in $F_j-z$ and converge
coordinatewise to the constant sequence $(c,c,\ldots)$, which does
not belong to $H$. This contradicts closedness. Hence $H$ is not
$\boldsymbol{\Sigma}^0_2$, and
{prf:ref}`thm-cc-polishable-complexity`(2) proves the assertion.
:::

We now recall some results concerning the possible complexity classes of
Polish subgroups. The following proposition is a reformulation of Corollary 3.4 of {cite}`FarahSolecki2006`.

:::{prf:proposition} Farah–Solecki, Corollary 3.4 of {cite}`FarahSolecki2006`
:label: prop-cc-fs-reduce

Suppose that $G$ is a Polish group, and $H$ is
a Polish subgroup of $G$. If $\lambda <\omega _{1}$ is either zero or a
limit ordinal, and $H$ is $\boldsymbol{\Pi }_{1+\lambda +1}^{0}$ in $G$,
then $H$ is $\boldsymbol{\Pi }_{1+\lambda }^{0}$ in $G$.
:::

(sec-cc-solecki)=
## Solecki subgroups

Suppose that $G$ is a Polish group, and $H$ is a Polish subgroup of $G$.
Then $H$ admits a canonical approximation by Polish subgroups indexed by
countable ordinals. As these were originally described by Solecki in {cite}`Solecki1999`, we call them *Solecki subgroups* of $G$
associated with $H$. They have also been considered in {cite}`Solecki2009,FarahSolecki2006`.

Solecki's (Lemma 2.3 of {cite}`Solecki1999`) implies that $G$ has a
smallest $\boldsymbol{\Pi }_{3}^{0}$ subgroup containing $H$, which we
denote by $s_{1}^{H}(G)$. This can be explicitly described as the subgroup
of $G$ defined by

$$
\bigcap_{V}\bigcup_{z_{0},z_{1}\in H}(z_{0}\overline{V}^{G}\cap \overline{V}
^{G}z_{1})
$$

where $V$ ranges among the open neighbourhoods of the identity in $H$, and $\overline{V}^{G}$ is the closure of $V$ inside of $G$. It is proved in Lemma 2.3 of {cite}`Solecki1999` that $s_{1}^{H}(G)$ satisfies the following
properties—see also Lemma 4.5 of {cite}`Tsankov2006` and 
Section 3 of {cite}`FarahSolecki2006`:

- $s_{1}^{H}\left( G\right) $ is a Polish subgroup of $G$;
- $H$ is dense in $s_{1}^{H}(G)$;
- a neighbourhood basis of $x\in s_{1}^{H}(G)$ consists of sets of the
  form $\overline{Wx}^{G}\cap s_{1}^{H}(G)$ where $W$ is an open neighbourhood
  of the identity in $H$;
- if $A\subseteq G$ is $\boldsymbol{\Pi }_{3}^{0}$ and contains $H$,
  then $A\cap s_{1}^{H}(G)$ is comeager in the Polish group topology of $s_{1}^{H}(G)$.

:::{prf:lemma}
:label: lem-cc-non-archimedean-solecki

Suppose that $G$ is a Polish group, and 
$H$ is a non-Archimedean Polish subgroup of $G$. Then a neighbourhood
basis of the identity in $s_{1}^{H}(G)$ consists of the sets of the form $\overline{W}^{G}\cap s_{1}^{H}(G)$ where $W$ is an open subgroup of $H$. In
particular, $s_{1}^{H}(G)$ is non-Archimedean.
:::

:::{prf:proof}

Since $H$ is non-Archimedean, the first assertion follows from the remarks
above. If $W$ is an open subgroup of $H$, then $\overline{W}^{G}\cap
s_{1}^{H}(G)$ is a subgroup of $s_{1}^{H}(G)$ with nonempty interior, whence
it is open, since a subgroup with nonempty interior is open. Therefore, the second assertion follows from the
first one.
:::

A similar argument as in the proof of Lemma 2.3 of {cite}`Solecki1999`
gives the following.

:::{prf:lemma}
:label: lem-cc-characterize-solecki

Suppose that $G$ is a Polish group, and
that $N$ is a Polish subgroup of $G$. Let $H$ be a Polish subgroup
of $G$ such that:

1. $N\subseteq H$ and $N$ is dense in the Polish group topology of $H$;
2. for every open neighbourhood $V$ of the identity in $N$, 
   
   $\overline{V}
   ^{G}\cap H$
   
    contains an open neighbourhood of the identity in $H$.

If $A\subseteq G$ is $\boldsymbol{\Pi }_{3}^{0}$ and contains $N$, then $A\cap H$ is comeager in $H$. In particular, $H\subseteq s_{1}^{N}(G)$. If $H$
is furthermore $\boldsymbol{\Pi }_{3}^{0}$, then $H=s_{1}^{N}(G)$.
:::

:::{prf:proof}

It suffices to consider the case when $A$ is $\boldsymbol{\Sigma }_{2}^{0}$.
In this case, there exist closed subsets $L_{k}$ of $G$ for $k\in \omega $
such that $A=\bigcup_{k\in \omega }L_{k}$. Suppose that $U\subseteq H$ is a
nonempty open set. Since $N$ is dense in $H$, $U\cap N$ is a nonempty open
subset of $N$. By the Baire Category Theorem, there exists $k_{0}\in \omega $
such that $L_{k_{0}}\cap U\cap N$ is not meager in $N$. Thus, there exist $x\in N$ and an open neighbourhood $V$ of the identity in $N$ such that 

$$
Vx\subseteq L_{k_{0}}\cap U\cap N\text{.}
$$

Since $L_{k_{0}}$ is closed in $G$, we have that $\overline{Vx}^{G}\subseteq
L_{k_{0}}$. By (2), there is an open neighbourhood $W$ of the identity in $H$
such that $Wx\subseteq \overline{Vx}^{G}\subseteq L_{k_{0}}$. This shows
that $x\in U$ is in the interior of $L_{k_{0}}\cap H\subseteq A\cap H$.
Since this holds for every nonempty open subset of $H$, we have that $A\cap
H $ contains a dense open subset of $H$, and hence it is comeager in $H$.
Apply this conclusion to a $\boldsymbol\Pi^0_3$ subgroup
containing $N$. Its intersection with $H$ is a comeager subgroup
of $H$, hence is all of $H$: Pettis's theorem makes it open,
and an open proper subgroup cannot be comeager. Taking that subgroup
to be $s_1^N(G)$ gives $H\subseteq s_1^N(G)$; if $H$ itself is
$\boldsymbol\Pi^0_3$, minimality gives equality.
:::

The sequence of *Solecki subgroups* $s_{\alpha }^{H}(G)$ for $\alpha
<\omega _{1}$ of $G$ associated with $H$ is defined recursively by setting:

- $s_{0}^{H}(G)=\overline{H}^{G}$;
- $s_{\alpha +1}^{H}(G)=s_{1}^{H}\left( s_{\alpha }^{H}(G)\right) $ for $\alpha <\omega _{1}$;
- $s_{\lambda }^{H}(G)=\bigcap_{\beta <\lambda }s_{\beta }^{H}(G)$ for a
  limit ordinal $\lambda <\omega _{1}$.

At a countable limit stage the preceding Solecki subgroups form a decreasing
family, so {prf:ref}`lem-cc-intersection-polishable` applies. One can
therefore prove by induction on $\alpha <\omega _{1}$ that $s_{\alpha }^{H}(G)$ is a
Polish subgroup of $G$, and $H$ is dense in $s_{\alpha }^{H}(G)$.
Furthermore, by {prf:ref}`lem-cc-non-archimedean-solecki`, if $H$ is
non-Archimedean, then $s_{\alpha }^{H}(G)$ is non-Archimedean for every $1\leq \alpha <\omega _{1}$. It is proved in Theorem 2.1 of {cite}`Solecki1999` that there exists $\alpha <\omega _{1}$ such that $s_{\alpha }^{H}(G)=H$. We call the least countable ordinal $\alpha $ such
that $s_{\alpha }^{H}(G)=H$ the *Solecki rank* of $H$ in $G$, and
denote it by

$$
 \operatorname{rank}_{\mathrm{Sol}}(H,G)
 =\min\{\alpha<\omega_1:s_\alpha^H(G)=H\}.
$$

Since $s_0^H(G)=\overline H^{\,G}$, the rank is zero exactly when $H$
is closed in $G$.

One can define the Polish groups $s_{\alpha }^{H}(G)$ solely in terms of $H$
endowed with the subspace topology inherited from $G$. Indeed, $s_{0}^{H}(G)$
can be seen as the completion of $H$ with respect to a suitable metric that
induces the subspace topology inherited from $G$; see Section 2.1 of {cite}`Solecki1999`. Using {prf:ref}`lem-cc-characterize-solecki` one can
describe the Solecki subgroups of products, as follows.

:::{prf:lemma}
:label: lem-cc-characterize-solecki-product

Suppose that, for every $n\in 
\omega$, $G_{n}$ is a Polish group, and $N_{n}$ is a Polish
subgroup. Define $G=\prod_{n\in \omega }G_{n}$ and $N=\prod_{n\in \omega
}N_{n}$. Then we have that 

$$
s_{\gamma }^{N}(G)=\prod_{n\in \omega }s_{\gamma }^{N_{n}}\left( G_{n}\right)
$$

for every $\gamma <\omega _{1}$.
:::

:::{prf:proof}

It suffices to consider the case when $\gamma =1$. In this case, set

$$
H_{n}:=s_{1}^{N_{n}}\left( G_{n}\right)
$$

for $n\in \omega $, and

$$
H:=\prod_{n\in \omega }H_{n}\text{.}
$$

Then we have that $H$ is a $\boldsymbol{\Pi }_{3}^{0}$ Polish subgroup
of $G$, $N\subseteq H$, and $N$ is dense in $H$. If $V$ is an open
neighbourhood of the identity in $N$, then there exist $n\in \omega $ and
open neighbourhoods $V_{i}$ of the identity in $N_{i}$ for $i<n$ such that $V$
contains 

$$
\prod_{i<n}V_{i}=\{x\in N:\forall i<n\text{, }x_{i}\in V_{i}\}\text{.}
$$

For $i<n$, we have that $\overline{V}_{i}^{G_{i}}\cap H_{i}$ contains an
open neighbourhood $W_{i}$ of the identity in $H_{i}$. Therefore, we have
that $\overline{V}^{G}\cap H$ contains

$$
\prod_{i<n}W_{i}=\{x\in H:\forall i<n\text{, }x_{i}\in W_{i}\}\text{,}
$$

which is an open neighbourhood of the identity in $H$. The conclusion thus
follows from {prf:ref}`lem-cc-characterize-solecki`.
:::
