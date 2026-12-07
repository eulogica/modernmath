(sec-proofs-polish-subgroups)=
# Proofs: Polish subgroups, potential complexity and Solecki subgroups

This section and the five that follow reproduce, from the manuscript of Lupini {cite}`LupiniPolishSubgroups2026` in its version of 24 November 2026,
the proofs of the results stated in [](#sec-polish-subgroups),
[](#sec-complexity-classes) and [](#sec-operator-ranges). The manuscript is
an amended edition of the paper {cite}`LupiniJEMS2026` that incorporates, with
proofs, the corrections of the Corrigendum {cite}`LupiniCorrigendum2026`; its
terminology is the one adopted throughout this encyclopaedia, so that Polish
subgroups are the subgroups usually called Polishable. The text is that of the
manuscript, with British spelling: its sections appear as subsections, its
macros are expanded and its labels renamed, and of its introduction only the
statements of the main results are kept. This section reproduces
Sections 2–4 of the manuscript. As in the manuscript,
$\mathbb{N}=\{1,2,\ldots\}$ and $\omega=\{0,1,\ldots\}$. The manuscript has not been refereed. Each result of [](#sec-polish-subgroups)–[](#sec-operator-ranges) is proved under its statement there, from those of the manuscript. Where the
encyclopaedia requires every statement to be self-contained and every result
to be proved or sourced, the reproduced text is amended, and the section
concerned says so: here, the source of {prf:ref}`prop-cc-fs-reduce`
is named in its header.

(sec-cc-main-results)=
## Main results of the manuscript

The fractional indices and the Borel class $\ell_{\boldsymbol\Delta}$ are those of {prf:ref}`def-cc-fractional-classes`, and the sets $\mathcal I_{\mathbb Z}$ and $\mathcal I_{\mathrm B}$ are defined there. Fréchet subspaces and Banach subspaces are the ranges of continuous injective linear maps from separable Fréchet and Banach spaces ({prf:ref}`def-cc-frechet-banach`).

:::{prf:theorem}
:label: thm-cc-classification

Let $G$ be a Polish group and let $H$ be a nonopen Polish subgroup.
The nonselfdual complexity class of $H$ in $G$ is the class in
the last column of [the table of fractional indices](#tab-fractional-classes) corresponding
to its Borel index

$$
\xi:=\ell_{\boldsymbol\Delta}(G/H)\in\omega_1^{\boldsymbol\Delta}.
$$ (eq-cc-upper)

Conversely, every $\xi\in\omega_1^{\boldsymbol\Delta}$ occurs: there exist such
$G,H$ with $\ell_{\boldsymbol\Delta}(G/H)=\xi$.
Furthermore, every $\xi\in\mathcal I_{\mathbb Z}$ is realised by a
nonopen Polish subgroup of $\mathbb Z^{\mathbb N}$.
:::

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

The possible Borel classes of the ranges of nonsurjective continuous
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

The possible Borel classes of the ranges of nonsurjective continuous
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
automatically; see the remark after Corollary 9.15 of {cite}`Kechris1995`). A subgroup $H$ of a Polish group $G$ is called a *Polish
subgroup* if it is Borel and there exists a Polish group topology on $H$
whose open sets are Borel in $G$. If such a topology on $H$
exists, it is unique by Theorem 9.10 of {cite}`Kechris1995`. In the
following, we will regard $H$ as a Polish group with respect to its unique
Polish group topology, which is in general finer than the subspace topology
induced from $G$. Equivalently, $H$ is a Polish subgroup of $G$ if and
only if there exists a Polish group $\tilde{H}$ and a continuous group
homomorphism $\varphi :\tilde{H}\rightarrow G$ with image equal to $H$.
Noticing that one can assume without loss of generality that $\varphi$ is
an injection, the equivalence of the two definitions follows from Theorem 9.10 of {cite}`Kechris1995` and the fact that if $f:X\rightarrow Y$
is an injective Borel function between standard Borel spaces, then for
every Borel $A\subseteq X$, $f(A)$ is
a Borel subset of $Y$ and $f|_{A}$ is a Borel isomorphism between $A$ and $f(A)$ (Corollary 15.2 of {cite}`Kechris1995`). If $G$ is a Polish group
and $H$ is a Polish subgroup of $G$, then $G$ is a *Polish* $H$*-space* with respect to the action $h\cdot x=xh^{-1}$ of $H$ on $G$ (Section 2.2 of {cite}`BeckerKechris1996`). Its orbit relation is $E_H^G$, defined by $x^{-1}y\in H$. Recall that a Polish group $G$ is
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
\omega$ , then $G_{\omega }$ is non-Archimedean as well. Suppose, in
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
Polish. If $G_{n}$ is non-Archimedean for every $n\in \omega$ , then $Z$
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

A *complexity class* $\Gamma$ is a function $X\mapsto \Gamma \left(
X\right)$ that assigns to each Polish space $X$ a collection $\Gamma \left(
X\right)$ of Borel subsets, such that if $X,Y$ are Polish spaces and $f:X\rightarrow Y$ is a continuous function, then $f^{-1}(A)\in \Gamma \left(
X\right)$ for every $A\in \Gamma \left( Y\right)$ . For a complexity class $\Gamma$ , we let $D\left( \Gamma \right)$ be the complexity class
consisting of *differences* between sets in $\Gamma$ . For the
Borel classes considered here, $D(\boldsymbol\Pi^0_\alpha)
=D(\boldsymbol\Sigma^0_\alpha)$, denoted by
$D_2(\boldsymbol\Sigma^0_\alpha)$ in
Section 22.E of {cite}`Kechris1995`. We let $\check{\Gamma}$ be the *dual* complexity
class of $\Gamma$ , such that $\check{\Gamma}\left( X\right)$ comprises the
*complements* of the elements of $\Gamma \left( X\right)$ . We say that
$\Gamma$ is self-dual if $\Gamma =\check{\Gamma}$. If $\Gamma$ is a
complexity class that is not self-dual, then we say that $\Gamma$ is the
complexity class of $A\subseteq X$ if $A\in \Gamma \left( X\right)$ and $A\notin \check{\Gamma}\left( X\right)$ . We will be mainly interested in the
complexity classes $\boldsymbol{\Sigma }_{\alpha }^{0}$, $\boldsymbol{\Pi }_{\alpha }^{0}$, $\boldsymbol{\Delta }_{\alpha }^{0}$, and $D(\boldsymbol{\Pi }_{\alpha }^{0})$ for $1\leq\alpha<\omega _1$; see Section 11.B of {cite}`Kechris1995`.

If $X$ is a standard Borel space and $E$ is an equivalence relation on $X$,
then $E$ has potential complexity $\Gamma$ if there exists a Polish
topology $\tau$ on $X$ that induces the Borel structure of $X$ such that $E\in \Gamma \left( \tau \times \tau \right)$ (Definition 1, p. 152 of {cite}`Louveau1994`). This is equivalent to the assertion that there
exists a Borel equivalence relation $F$ on a Polish space $Y$ such that
$F\in\Gamma(Y\times Y)$ and $E\leq_B F$. Indeed, one implication
uses the identity map. Conversely, choose a Polish realisation of
the standard Borel space $X$ and a Borel reduction $f:X\to Y$.
Refine the topology on $X$, preserving its Borel sets, to make the
inverse images under $f$ of a countable open basis of $Y$ open
(Theorem 13.11 of {cite}`Kechris1995`). Then $f$ is continuous,
and $E=(f\times f)^{-1}(F)$ belongs to $\Gamma$.
Compare (Lemma 12.5.4 of {cite}`Gao2009`) for orbit relations. The following result is essentially
proved in Section 5 of {cite}`HKL1998`.

:::{prf:proposition} Hjorth–Kechris–Louveau
:label: prop-cc-hkl

Suppose that $G$ is a Polish group, and $X$ is a
Polish $G$-space. For $x\in X$, denote by $\left[ x\right]$ the
corresponding $G$-orbit. Let $\Gamma$ be a complexity class, and assume
that the orbit equivalence relation $E_{G}^{X}$ is potentially $\Gamma$ .
Suppose that $\alpha$ is a countable ordinal.

1. If $\Gamma$ is the class $\boldsymbol{\Pi }_{\alpha }^{0}$ for $\alpha \geq 2$, $\boldsymbol{\Sigma }_{\alpha }^{0}$ for $\alpha \geq 3$, or
   $D(\boldsymbol{\Pi }_{\alpha }^{0})$ for $\alpha \geq 2$, then $\left\{ x\in
   X:\left[ x\right] \in \Gamma \right\}$ is comeager in $X$.

1. If $\Gamma$ is the class $\check{D}(\boldsymbol{\Pi }_{\alpha }^{0})$
   for $\alpha \geq 3$, then $\{x\in X:\left[ x\right]$ is either $\boldsymbol{\Pi }_{\alpha }^{0}$ or $\boldsymbol{\Sigma }_{\alpha }^{0}\}$ is comeager
   in $X$.
:::

The high-level cases are due to
Proposition 5.2 of {cite}`HKL1998`; the proof also records
the low-level extensions needed below.

:::{prf:proof}
Fix a countable open basis $\left\{ U_{i}:i\in \omega \right\}$ of $G$.
Below we adopt the Vaught transform notation as in Section 3.2 of {cite}`Gao2009`. By Theorem 8.38 of {cite}`Kechris1995`, there
exists a dense $G_{\delta }$ set $W\subseteq X$ such that $E_{G}^{X}\cap
\left( W\times W\right) \in \Gamma \left( W\times W\right)$ . Notice that $W^{\ast G}$ is also a dense $G_{\delta }$ subset of $X$. Fix $x\in W\cap
W^{\ast G}$. Thus, we have that $\left[ x\right] \cap W\in \Gamma (W)$. If $\Gamma =\boldsymbol{\Sigma }_{\alpha }^{0}$ for $\alpha \geq 3$, then $\left[
x\right] \cap W=A\cap W$ for some $A\in \boldsymbol{\Sigma }_{\alpha
}^{0}\left( X\right)$ . Then we have that $\left[ x\right] =\left( \left[ x\right] \cap W\right) ^{\Delta G}=\left( A\cap W\right) ^{\Delta G}$ is $\boldsymbol{\Sigma }_{\alpha }^{0}$ in $X$. If $\Gamma =\boldsymbol{\Pi }_{\alpha }^{0}$ for $\alpha \geq 2$, then $\left[ x\right] \cap W=B\cap W$
for some $B\in \boldsymbol{\Pi }_{\alpha }^{0}\left( X\right)$ . Then $\left[
x\right] =\left( W\cap \left[ x\right] \right) ^{\ast G}=\left( B\cap
W\right) ^{\ast G}$ is $\boldsymbol{\Pi }_{\alpha }^{0}$ in $X$. If $\Gamma
=D(\boldsymbol{\Pi }_{\alpha }^{0})$ for $\alpha \geq 2$, then $W\cap \left[
x\right] =A\cap B\cap W$ where $A\in \boldsymbol{\Sigma }_{\alpha }^{0}(X)$
and $B\in \boldsymbol{\Pi }_{\alpha }^{0}(X)$. Thus, $\left[ x\right]
=A^{\Delta G}\cap \left( B\cap W\right) ^{\ast G}\in D(\boldsymbol{\Pi }_{\alpha }^{0})$.

If $\Gamma =\check{D}(\boldsymbol{\Pi }_{\alpha }^{0})$ for $\alpha \geq 3$,
then $W\cap \left[ x\right] =\left( A\cap W\right) \cup \left( B\cap
W\right)$ , where $A\in \boldsymbol{\Sigma }_{\alpha }^{0}\left( X\right)$
and $B\in \boldsymbol{\Pi }_{\alpha }^{0}\left( X\right)$ . Thus, $\left[ x\right] =\left( A\cap W\right) ^{\Delta G}$ or $\left[ x\right] =\left(
B\cap W\right) ^{\ast G}$. Hence, either $\left[ x\right]$ is $\boldsymbol{\Sigma }_{\alpha }^{0}$ or $\left[ x\right]$ is $\boldsymbol{\Pi }_{\alpha
}^{0}$.
:::

A similar proof as Proposition {prf:ref}`prop-cc-hkl` gives the following.

:::{prf:lemma}
:label: lem-cc-difference

Suppose that $G$ is a Polish group, and $H$ is a
Polish subgroup of $G$. Let $1\leq\alpha<\omega_1$. If $H$ is $\check{D}(\boldsymbol{\Pi }_{\alpha }^{0})$, then $H$ is either $\boldsymbol{\Pi }_{\alpha }^{0}$ or $\boldsymbol{\Sigma }_{\alpha }^{0}$.
:::

:::{prf:proof}
Adopt the notation of the Vaught transform with respect to the left
translation action of $H$ on $G$. We have that $H=A\cup B$ where $A$ is $\boldsymbol{\Sigma }_{\alpha }^{0}$ and $B$ is $\boldsymbol{\Pi }_{\alpha
}^{0}$. If $x\in H$, then we have that either $x\in A^{\Delta H}$ or $x\in
B^{\ast H}$. Since $A^{\Delta H}$ and $B^{\ast H}$ are $H$-invariant, we
have that either $H\subseteq A^{\Delta H}$ or $H\subseteq B^{\ast H}$. Since
$A^{\Delta H}$ and $B^{\ast H}$ are contained in $H$, we have that either $H=A^{\Delta H}$ or $H=B^{\ast H}$. This concludes the proof.
:::

:::{prf:theorem}
:label: thm-cc-polishable-complexity

Let $G$ be a Polish group, let $H$ be a Polish subgroup of $G$, and
let $E_H^G$ be its coset equivalence relation.

1. $E_H^G$ is potentially $\boldsymbol{\Pi}^0_2$ if and only if $H$ is closed in $G$.

1. $E_H^G$ is potentially $\boldsymbol{\Sigma}^0_2$ if and only if
   $H\in\boldsymbol{\Sigma}^0_2(G)$.

1. For every $1\leq\alpha<\omega_1$ and

   $$
   \Gamma\in\{\boldsymbol{\Sigma}^0_\alpha,\boldsymbol{\Pi}^0_\alpha,D(\boldsymbol{\Pi}^0_\alpha)\},
   $$

   $E_H^G$ is potentially $\Gamma$ if and only if $H\in\Gamma(G)$.

Item (2) is the case $\alpha=2$ of Item (3). It corrects the
second-additive assertion of Theorem 3.3(2) of {cite}`LupiniJEMS2026`.
For the higher-level classes, the equivalence is
Propositions 5.1–5.2 of {cite}`HKL1998`.
In fractional notation, for every $\xi\in\omega_1^{\mathrm{Ph}}$,

$$
E_H^G\text{ is potentially }\Gamma_\xi
 \quad\Longleftrightarrow\quad
 H\in\Gamma_\xi(G)
 \quad\Longleftrightarrow\quad
 \ell_{\boldsymbol\Delta}(G/H)\leq\xi.
$$
:::

:::{prf:proof}
The forward direction in (1) follows from smoothness: a potentially
$\boldsymbol\Pi^0_2$ equivalence relation is smooth
(Lemma 12.5.3 of {cite}`Gao2009`), and the coset relation is
smooth only for a closed subgroup (p. 574 of {cite}`Solecki2009`).
The converse follows by continuity of $(x,y)\mapsto x^{-1}y$.
Item (2) is {prf:ref}`prop-cc-criterion` below.
For (3), potential openness gives countably many classes
(Lemma 12.5.2 of {cite}`Gao2009`); a Borel subgroup of countable
index is nonmeager and hence open by Pettis's theorem.
The classes $\boldsymbol\Pi^0_1$, $\boldsymbol\Pi^0_2$,
and $D(\boldsymbol\Pi^0_1)$ follow from (1); the
$\boldsymbol\Sigma^0_2$ case is Item (2). The remaining cases follow from {prf:ref}`prop-cc-hkl`.
The fractional formulation follows by applying these equivalences
to each assigned pointclass. At a lower half-step the pointclass is
a union, so membership, and potential membership, means membership
in one of its two constituent pointclasses.
:::

:::{prf:proposition}
:label: prop-cc-criterion

Let $H$ be a Borel subgroup of a Polish group $G$. Then $E_H^G$ is
potentially $\boldsymbol{\Sigma}^0_2$ if and only if $H$ is $\boldsymbol{\Sigma}^0_2$ in $G$.
Neither a compatible Polish group topology on $H$ nor normality is required.
:::

:::{prf:proof}
If $H$ is $\boldsymbol{\Sigma}^0_2$, then $E_H^G$ is $\boldsymbol{\Sigma}^0_2$ by continuity of
$(x,y)\mapsto x^{-1}y$.

Conversely, let $f:G\to Y$ be a Borel reduction of $E_H^G$ to an
$\boldsymbol{\Sigma}^0_2$ equivalence relation on a Polish space $Y$. By the
continuity theorem for Baire-measurable maps
(Theorem 8.38 of {cite}`Kechris1995`), there is a comeager $G_\delta$ subset
$C\subseteq G$ on which $f$ is continuous. Therefore

$$
E_H^G\cap C^2=\bigl(\bigcup_{n\in\mathbb{N}}D_n\bigr)\cap C^2
$$

for closed subsets $D_n\subseteq G^2$. Here each relatively closed
piece in $C^2$ has been extended to a closed subset of $G^2$.
For $h\in G$, set

$$
A_n(h)=\{x\in G:(x,xh)\in D_n\}.
$$

These sets are closed. On the comeager set $C\cap Ch^{-1}$, membership
in $\bigcup_n A_n(h)$ holds everywhere when $h\in H$ and nowhere
when $h\notin H$. It follows that

$$
h\in H
 \quad\Longleftrightarrow\quad
 \bigcup_n A_n(h)\text{ is nonmeager}
 \quad\Longleftrightarrow\quad
 \exists n\;\operatorname{int}A_n(h)\ne\varnothing.
$$

The last equivalence is the Baire category theorem for a countable
union of closed sets. If $(V_i)_{i\in\mathbb{N}}$ is a countable basis of
nonempty open subsets of $G$, then

$$
H=\bigcup_{n,i\in\mathbb{N}}
 \{h\in G:\forall x\in V_i\ (x,xh)\in D_n\}.
$$ (eq-cc-closed-union)

Each set inside the union is closed, being an intersection over
$x\in V_i$ of closed inverse images under the continuous maps
$h\mapsto(x,xh)$. Thus {eq}`eq-cc-closed-union` expresses $H$ as an
$\boldsymbol{\Sigma}^0_2$ subset of $G$.
:::

:::{prf:corollary}
:label: cor-cc-local-coset-complexity

Suppose that $G$ is a Polish group and $H$ is a Polish subgroup
of $G$. For a nonempty open subset $U\subseteq G$, let
$E_H^U=E_H^G\mathbin{\upharpoonright}U$ be the restriction of the
coset relation to $U$. For every $1\leq\alpha<\omega_1$ and

$$
\Gamma\in\{\boldsymbol{\Sigma}^0_\alpha,
 \boldsymbol{\Pi}^0_\alpha,D(\boldsymbol{\Pi}^0_\alpha)\},
$$

$E_H^U$ is potentially $\Gamma$ if and only if $H\in\Gamma(G)$.
:::

:::{prf:proof}
If $H\in\Gamma(G)$, continuity of $(x,y)\mapsto x^{-1}y$ gives
$E_H^U\in\Gamma(U^2)$.
Conversely, suppose that $f:U\to Y$ is a Borel reduction of
$E_H^U$ to a $\Gamma$ equivalence relation on a Polish space $Y$.
There is a comeager $G_\delta$ set $C\subseteq U$ on which $f$
is continuous (Theorem 8.38 of {cite}`Kechris1995`). Extending a relative
$\Gamma$ set from $C^2$, choose $B\in\Gamma(U^2)$ such that
$B\cap C^2=E_H^G\cap C^2$.
Choose a nonempty open set $W\subseteq U$ and an open
neighbourhood $V$ of $1_G$ such that $WV\subseteq U$, and put

$$
A=\{(h,x)\in V\times W:(x,xh)\in B\}.
$$

Then $A\in\Gamma(V\times W)$. For each $h\in V$, the set
$W\cap C\cap Ch^{-1}$ is comeager in $W$. Hence the section
$A_h$ is comeager in $W$ if $h\in H$, and meager in $W$ otherwise.
The nonmeager-section quantifier preserves additive classes,
and the comeager-section quantifier preserves multiplicative
classes; see Exercises 22.22–22.23 of {cite}`Kechris1995`.
Thus $H\cap V\in\Gamma(V)$ in these two cases.
For the difference case write $A=P\setminus Q$, where
$P,Q\in\boldsymbol{\Pi}^0_\alpha(V\times W)$, and denote the
comeager-section transform by a superscript $*$. The section
dichotomy just proved gives

$$
H\cap V=P^*\setminus Q^*,
$$

so the same conclusion holds for $D(\boldsymbol{\Pi}^0_\alpha)$.

The open sets $hV$, for $h\in H$, cover $\overline H^{\,G}$.
Together with $G\setminus\overline H^{\,G}$, they form an open
cover of $G$ on each member of which $H$ is relatively $\Gamma$.
For the additive class it suffices to pass to a countable subcover
$(U_i)_{i\in\mathbb{N}}$ and write $H=\bigcup_i(H\cap U_i)$, since a
relatively $\boldsymbol{\Sigma}^0_\alpha$ subset of an open set is
$\boldsymbol{\Sigma}^0_\alpha$ in $G$.

The remaining two classes are not handled by that argument, so we
take instead a countable locally finite closed refinement
$(F_i)_{i\in\mathbb{N}}$ of the cover, which exists because $G$ is
metrizable and Lindelöf. Then $H\cap F_i$ is relatively $\Gamma$
in $F_i$ for every $i$. We first record the following.
Since each $F_i$ is closed, every relatively
$\boldsymbol{\Pi}^0_\alpha$ subset of $F_i$ is a
$\boldsymbol{\Pi}^0_\alpha$ subset of $G$; in a relative difference
representation, the two $\boldsymbol{\Pi}^0_\alpha$ sets may likewise
be chosen inside $F_i$.

$$
\text{if }C_i\in\boldsymbol{\Pi}^0_\alpha(G)\text{ and }
C_i\subseteq F_i\text{ for every }i\text{, then }
\bigcup_iC_i\in\boldsymbol{\Pi}^0_\alpha(G).
$$ (eq-cc-locally-finite-union)

For $\alpha=1$ this is the fact that a locally finite union of
closed sets is closed. Suppose that $\alpha=2$. Choose open sets
$O_i\supseteq F_i$ such that $(O_i)_{i\in\mathbb{N}}$ is locally finite;
such an open swelling exists for every locally finite family of closed
sets in a metrizable space. Write

$$
C_i=\bigcap_{k\in\mathbb{N}}U_i^k,
$$

where the sets $U_i^k\subseteq O_i$ are open and decrease with $k$.
Then

$$
\bigcup_iC_i=\bigcap_{k\in\mathbb{N}}\bigcup_iU_i^k.
$$

The inclusion $\subseteq$ is immediate. Conversely, if $x$ lies in
the right-hand side, choose $i_k$ with $x\in U_{i_k}^k$. Only finitely
many values of $i_k$ can occur, by local finiteness of $(O_i)$, so one
value $i$ occurs for infinitely many $k$; since the sets $U_i^k$
decrease, $x\in C_i$. Each inner union is open, and hence the
right-hand side is $\boldsymbol{\Pi}^0_2$.

Now suppose that $\alpha\geq3$, and fix a nondecreasing sequence
$(\beta_k)_{k\in\mathbb{N}}$ with $2\leq\beta_k<\alpha$, cofinal in $\alpha$
if $\alpha$ is a limit and constantly $\gamma$ if
$\alpha=\gamma+1$. Write

$$
C_i=\bigcap_{k\in\mathbb{N}}A_i^k,
 \qquad A_i^k\in\boldsymbol{\Sigma}^0_{\beta_k}(G),
 \qquad A_i^{k+1}\subseteq A_i^k.
$$

The same finite-index argument, now using local finiteness of
$(F_i)$, gives

$$
\bigcup_iC_i
   =\bigcap_{k\in\mathbb{N}}\bigcup_i\bigl(F_i\cap A_i^k\bigr).
$$

Since $\beta_k\geq2$, each $F_i\cap A_i^k$ belongs to
$\boldsymbol{\Sigma}^0_{\beta_k}(G)$; hence the right-hand side is
$\boldsymbol{\Pi}^0_\alpha$. This proves
{eq}`eq-cc-locally-finite-union`.

Applying {eq}`eq-cc-locally-finite-union` to $C_i=H\cap F_i$ settles
the multiplicative class. For the difference class write
$H\cap F_i=P_i\setminus Q_i$, with
$P_i,Q_i\in\boldsymbol{\Pi}^0_\alpha(G)$ contained in $F_i$.
Then

$$
H=\bigl(\bigcup_i P_i\bigr)
   \setminus\bigl(\bigcup_i(P_i\cap Q_i)\bigr).
$$

Indeed, if $x\in P_i$, then $x\in F_i$, so $x\in H$ if and only if
$x\notin Q_i$; hence overlaps among the sets $F_i$ do not affect this
identity.
Both unions are $\boldsymbol{\Pi}^0_\alpha$ by
{eq}`eq-cc-locally-finite-union`, which proves
$H\in D(\boldsymbol{\Pi}^0_\alpha)(G)$.
:::

:::{prf:example}
:label: ex-cc-bv

There is a Polish subgroup $H\leq\mathbb{R}^{\mathbb{N}}$ with
$H\in D(\boldsymbol{\Pi}^0_2)(\mathbb{R}^{\mathbb{N}})$ for which $E_H^{\mathbb{R}^{\mathbb{N}}}$ is not
potentially $\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:proof}
Take

$$
H=\operatorname{bv}_0(\mathbb{R})
 =\left\{x\in\mathbb{R}^{\mathbb{N}}:x_n\longrightarrow0,\quad
          \sum_{n=1}^{\infty}|x_n-x_{n+1}|<\infty\right\}.
$$

The variation norm $\|x\|_{\mathrm{var}}=\sum_n|x_n-x_{n+1}|$ makes
$H$ a separable Banach space: the map

$$
\ell_1\longrightarrow H,\qquad
 (a_n)_n\longmapsto\bigl(\sum_{k\geq n}a_k\bigr)_n
$$

is an isometric isomorphism. Its inclusion into $\mathbb{R}^{\mathbb{N}}$ is
continuous, so $H$ is Polish.

Let $\mathrm{BV}$ consist of the sequences with finite variation.
Its bounded variation sublevel sets are closed in the product
topology, so $\mathrm{BV}$ is $\boldsymbol{\Sigma}^0_2$. The set

$$
L=\{x:\liminf_n|x_n|=0\}
   =\bigcap_{k,m\in\mathbb{N}}\bigcup_{n\geq m}\{x:|x_n|<1/k\}
$$

is $G_\delta$. Since every sequence of finite variation converges,
$H=\mathrm{BV}\cap L\in D(\boldsymbol{\Pi}^0_2)$.

Suppose that $H=\bigcup_jF_j$ with each $F_j$ closed in $\mathbb{R}^{\mathbb{N}}$.
Baire category in the Banach topology of $H$ gives $z\in H$,
$\varepsilon>0$, and $j$ such that

$$
z+B_{\mathrm{var}}(0,\varepsilon)\subseteq F_j.
$$

The product-closed set $F_j-z\subseteq H$ then contains
$B_{\mathrm{var}}(0,\varepsilon)$. Choose $0<c<\varepsilon$.
For every $m\in\mathbb{N}$, the sequence $x^{(m)}$ defined by

$$
x^{(m)}_n=
 \begin{cases}c,&n\leq m,\\0,&n>m\end{cases}
$$

has variation norm $c$. These sequences lie in $F_j-z$ and converge
coordinatewise to the constant sequence $(c,c,\ldots)$, which does
not belong to $H$. This contradicts closedness. Hence $H$ is not
$\boldsymbol{\Sigma}^0_2$, and {prf:ref}`prop-cc-criterion` proves the assertion.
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

Solecki's Lemma 2.3 of {cite}`Solecki1999` implies that $G$ has a
smallest $\boldsymbol{\Pi }_{3}^{0}$ subgroup containing $H$, which we
denote by $s_{1}^{H}(G)$. This can be explicitly described as the subgroup
of $G$ defined by

$$
\bigcap_{V}\bigcup_{z_{0},z_{1}\in H}(z_{0}\overline{V}^{G}\cap \overline{V}^{G}z_{1})
$$

where $V$ ranges among the open neighbourhoods of the identity in $H$, and $\overline{V}^{G}$ is the closure of $V$ inside of $G$. It is proved in Lemma 2.3 of {cite}`Solecki1999` that $s_{1}^{H}(G)$ satisfies the following
properties—see also Lemma 4.5 of {cite}`Tsankov2006` and
Section 3 of {cite}`FarahSolecki2006`:

* $s_{1}^{H}\left( G\right)$ is a Polish subgroup of $G$;

* $H$ is dense in $s_{1}^{H}(G)$;

* a neighbourhood basis of $x\in s_{1}^{H}(G)$ consists of sets of the
  form $\overline{Wx}^{G}\cap s_{1}^{H}(G)$ where $W$ is an open neighbourhood
  of the identity in $H$;

* if $A\subseteq G$ is $\boldsymbol{\Pi }_{3}^{0}$ and contains $H$,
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

1. for every open neighbourhood $V$ of the identity in $N$, $\overline{V}^{G}\cap H$ contains an open neighbourhood of the identity in $H$.

If $A\subseteq G$ is $\boldsymbol{\Pi }_{3}^{0}$ and contains $N$, then $A\cap H$ is comeager in $H$. In particular, $H\subseteq s_{1}^{N}(G)$. If $H$
is furthermore $\boldsymbol{\Pi }_{3}^{0}$, then $H=s_{1}^{N}(G)$.
:::

:::{prf:proof}
It suffices to consider the case when $A$ is $\boldsymbol{\Sigma }_{2}^{0}$.
In this case, there exist closed subsets $L_{k}$ of $G$ for $k\in \omega$
such that $A=\bigcup_{k\in \omega }L_{k}$. Suppose that $U\subseteq H$ is a
nonempty open set. Since $N$ is dense in $H$, $U\cap N$ is a nonempty open
subset of $N$. By the Baire Category Theorem, there exists $k_{0}\in \omega$
such that $L_{k_{0}}\cap U\cap N$ is not meager in $N$. Thus, there exist $x\in N$ and an open neighbourhood $V$ of the identity in $N$ such that

$$
Vx\subseteq L_{k_{0}}\cap U\cap N\text{.}
$$

Since $L_{k_{0}}$ is closed in $G$, we have that $\overline{Vx}^{G}\subseteq
L_{k_{0}}$. By (2), there is an open neighbourhood $W$ of the identity in $H$
such that $Wx\subseteq \overline{Vx}^{G}\subseteq L_{k_{0}}$. This shows
that $x\in U$ is in the interior of $L_{k_{0}}\cap H\subseteq A\cap H$.
Since this holds for every nonempty open subset of $H$, we have that $A\cap
H$ contains a dense open subset of $H$, and hence it is comeager in $H$.
Apply this conclusion to a $\boldsymbol\Pi^0_3$ subgroup
containing $N$. Its intersection with $H$ is a comeager subgroup
of $H$, hence is all of $H$: Pettis's theorem makes it open,
and an open proper subgroup cannot be comeager. Taking that subgroup
to be $s_1^N(G)$ gives $H\subseteq s_1^N(G)$; if $H$ itself is
$\boldsymbol\Pi^0_3$, minimality gives equality.
:::

The sequence of *Solecki subgroups* $s_{\alpha }^{H}(G)$ for $\alpha
<\omega _{1}$ of $G$ associated with $H$ is defined recursively by setting:

* $s_{0}^{H}(G)=\overline{H}^{G}$;

* $s_{\alpha +1}^{H}(G)=s_{1}^{H}\left( s_{\alpha }^{H}(G)\right)$ for $\alpha <\omega _{1}$;

* $s_{\lambda }^{H}(G)=\bigcap_{\beta <\lambda }s_{\beta }^{H}(G)$ for a
  limit ordinal $\lambda <\omega _{1}$.

At a countable limit stage the preceding Solecki subgroups form a decreasing
family, so Lemma {prf:ref}`lem-cc-intersection-polishable` applies. One can
therefore prove by induction on $\alpha <\omega _{1}$ that $s_{\alpha }^{H}(G)$ is a
Polish subgroup of $G$, and $H$ is dense in $s_{\alpha }^{H}(G)$.
Furthermore, by Lemma {prf:ref}`lem-cc-non-archimedean-solecki`, if $H$ is
non-Archimedean, then $s_{\alpha }^{H}(G)$ is non-Archimedean for every $1\leq \alpha <\omega _{1}$. It is proved in Theorem 2.1 of {cite}`Solecki1999` that there exists $\alpha <\omega _{1}$ such that $s_{\alpha }^{H}(G)=H$. We call the least countable ordinal $\alpha$ such
that $s_{\alpha }^{H}(G)=H$ the *Solecki rank* of $H$ in $G$.

One can define the Polish groups $s_{\alpha }^{H}(G)$ solely in terms of $H$
endowed with the subspace topology inherited from $G$. Indeed, $s_{0}^{H}(G)$
can be seen as the completion of $H$ with respect to a suitable metric that
induces the subspace topology inherited from $G$; see Section 2.1 of {cite}`Solecki1999`. Using Lemma {prf:ref}`lem-cc-characterize-solecki` one can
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

for $n\in \omega$ , and

$$
H:=\prod_{n\in \omega }H_{n}\text{.}
$$

Then we have that $H$ is a $\boldsymbol{\Pi }_{3}^{0}$ Polish subgroup
of $G$, $N\subseteq H$, and $N$ is dense in $H$. If $V$ is an open
neighbourhood of the identity in $N$, then there exist $n\in \omega$ and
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
follows from Lemma {prf:ref}`lem-cc-characterize-solecki`.
:::
