(sec-left-heart-polish)=
# The left heart of abelian Polish groups

The quotient of a Polish group by a Polish subgroup that is not closed is not a
Polish group, but it can be kept, together with its presentation, as a group
with a Polish cover. Groups with a Polish cover, with the homomorphisms that
have Borel lifts, were introduced by Bergfalk, Lupini and Panagiotopoulos
(Definitions 3.1 and 3.2 of {cite}`BergfalkLupiniPanagiotopoulos2024a`), who showed
that Ext of countable groups and other invariants of homological algebra and
algebraic topology are functors with values in them
(Section 1 of {cite}`Lupini2024Heart`). The editor's paper {cite}`Lupini2024Heart`
shows that the abelian groups with a Polish cover form the left heart of the
category $\mathbf{PAb}$ of abelian Polish groups
([](#sec-categories-abelian-groups)), and that the same holds for its
thick subcategories. The proof uses Solecki's characterisation of Polish
subgroups by their coset equivalence relations
({prf:ref}`prop-polish-cover-quotients`). All results of this entry are
from these two refereed papers. Polish subgroups
({prf:ref}`def-cc-polish-subgroup`) are called Polishable subgroups in
{cite}`Lupini2024Heart` and {cite}`BergfalkLupiniPanagiotopoulos2024a`.

:::{prf:definition} Abelian group with a Polish cover
:label: def-abelian-group-polish-cover

An *abelian group with a Polish cover* is an abelian group $G=\hat G/N$
presented as the quotient of an abelian Polish group $\hat G$ by a Polish
subgroup $N$ of $\hat G$; the presentation is part of the data
(Definition 3.6 of {cite}`Lupini2024Heart`; Definition 3.1 of {cite}`BergfalkLupiniPanagiotopoulos2024a`). An abelian Polish
group $\hat G$ is identified with $\hat G/\{0\}$. Direct sums and countable
products are $(\hat G\oplus\hat H)/(N\oplus M)$ and
$\prod_k\hat G_k/\prod_kN_k$ (Section 3.2 of {cite}`Lupini2024Heart`). A subgroup
$H$ of $G$ is a *subgroup with a Polish cover* if
$\hat H=\{x\in\hat G:x+N\in H\}$ is a Polish subgroup of $\hat G$; then
$H=\hat H/N$ and $G/H=\hat G/\hat H$ are regarded as abelian groups with a
Polish cover (Definition 4.1 of {cite}`Lupini2024Heart`).
:::

:::{prf:definition} Borel-definable homomorphisms
:label: def-borel-definable-homomorphism

Let $G=\hat G/N$ and $H=\hat H/M$ be abelian groups with a Polish cover and
$\varphi\colon G\to H$ a homomorphism. A *lift* of $\varphi$ is a function
$f\colon\hat G\to\hat H$ with $\varphi(x+N)=f(x)+M$ for all $x\in\hat G$. The
homomorphism $\varphi$ is *Borel-definable* if it has a Borel lift,
*continuously definable* if it has a continuous lift, and *liftable*
if it has a lift that is a continuous homomorphism
(Definition 3.8 of {cite}`Lupini2024Heart`; Definition 3.2 of {cite}`BergfalkLupiniPanagiotopoulos2024a`). We write
$\mathbf{M}$ for the category of abelian groups with a Polish cover and
Borel-definable homomorphisms (Section 1 of {cite}`Lupini2024Heart`). The inverse of
a bijective Borel-definable homomorphism is Borel-definable
(Remark 3.10 of {cite}`Lupini2024Heart`).
:::

:::{prf:proposition}
:label: prop-polish-cover-quotients

Let $G$ be an abelian Polish group and $L$ a Borel subgroup of $G$. Then $L$ is
a Polish subgroup of $G$ if and only if there is no Borel function
$f\colon\mathbb{R}^\omega\to G$ such that, for all $x,y\in\mathbb{R}^\omega$,
$$
x-y\in\mathbb{R}^{(\omega)}\iff f(x)-f(y)\in L,
$$
where $\mathbb{R}^{(\omega)}$ is the subgroup of eventually zero sequences;
that is, if and only if the coset equivalence relation of $\mathbb{R}^{(\omega)}$
in $\mathbb{R}^\omega$ is not Borel reducible to that of $L$ in $G$
({prf:ref}`def-borel-reduction`). This is the equivalence of (1) and (3)
of a proposition of Lupini (Proposition 4.3 of {cite}`Lupini2024Heart`), in which such an $f$ is a
Borel-definable injection of $\mathbb{R}^\omega/\mathbb{R}^{(\omega)}$ into
$G/L$. That $L$ is a Polish subgroup when there is no such $f$ is a theorem of
Solecki, and the converse rests on a theorem of Kechris and Louveau
(proof of Proposition 4.3 of {cite}`Lupini2024Heart`). A Borel isomorphism of
$\mathbb{R}$ with $2^{\mathbb{N}}$, applied in each coordinate, carries the coset
equivalence relation of $\mathbb{R}^{(\omega)}$ to $E_1$
({prf:ref}`def-e1`); and when $L$ is a Polish subgroup, its coset
equivalence relation is the orbit equivalence relation of a continuous action
of $L$ ({prf:ref}`def-cc-polish-subgroup`), to which $E_1$ is not Borel
reducible ({prf:ref}`prop-benchmark-nonreductions`).
:::

:::{prf:proposition}
:label: prop-polish-cover-images

Let $\varphi\colon G\to H$ be a Borel-definable homomorphism of abelian groups
with a Polish cover. The preimage of a subgroup with a Polish cover of $H$ is a
subgroup with a Polish cover of $G$, and the image of a subgroup with a Polish
cover of $G$ is a subgroup with a Polish cover of $H$
(Proposition 4.4 of {cite}`Lupini2024Heart`); in particular $\ker(\varphi)$ and
$\varphi(G)$ are subgroups with a Polish cover. If $\varphi$ is surjective,
there is a Borel function $\psi\colon\hat H\to\hat G$ with
$\varphi(\psi(h)+N)=h+M$ for all $h\in\hat H$
(Corollary 4.5 of {cite}`Lupini2024Heart`).
:::

:::{prf:theorem}
:label: thm-borel-definable-graph

For a homomorphism $\varphi\colon G\to H$ of abelian groups with a Polish cover,
the following are equivalent (Theorem 4.6 and Proposition 4.7 of {cite}`Lupini2024Heart`):

1. $\varphi$ is Borel-definable;
1. the graph $\{(x,\varphi(x)):x\in G\}$ is a subgroup with a Polish cover of
   $G\oplus H$;
1. there are an abelian group with a Polish cover $L$, a bijective liftable
   homomorphism $\sigma\colon L\to G$ and a liftable homomorphism
   $\psi\colon L\to H$ with $\varphi=\psi\circ\sigma^{-1}$;
1. the graph of $\varphi$ is an analytic subgroup of $G\oplus H$;
1. $\varphi$ has a Baire measurable lift.

If $\hat G$ is non-Archimedean, these conditions are also equivalent to
$\varphi$ being continuously definable (Remark 3.11 of {cite}`Lupini2024Heart`; Proposition 4.6 of {cite}`BergfalkLupiniPanagiotopoulos2024a`).
:::

:::{prf:theorem} Lupini
:label: thm-left-heart-pab

The category $\mathbf{M}$ of abelian groups with a Polish cover and
Borel-definable homomorphisms is abelian. The inclusion functor
$\mathbf{PAb}\to\mathbf{M}$, $\hat G\mapsto\hat G/\{0\}$, is fully faithful,
exact and countably continuous, and it extends to an equivalence of
categories $\mathrm{LH}(\mathbf{PAb})\to\mathbf{M}$
(Theorem 6.3 of {cite}`Lupini2024Heart`). The kernel of a morphism
$\varphi\colon X\to Y$ of $\mathbf{M}$ is the inclusion of $\ker(\varphi)$ and
its cokernel is the quotient map $Y\to Y/\varphi(X)$
(proof of Theorem 6.3 of {cite}`Lupini2024Heart`). The epimorphisms of $\mathbf{M}$
are the surjective Borel-definable homomorphisms, and the forgetful functor
from $\mathbf{PAb}$ to abelian groups extends to an exact functor from
$\mathbf{M}$ to abelian groups (Section 1 of {cite}`Lupini2024Heart`). The
theorem holds more generally for the Polish modules over a Polish ring and the
modules with a Polish cover (Theorem 6.3 of {cite}`Lupini2024Heart`).
:::

:::{prf:remark}
:label: rem-left-heart-pab

By the description of kernels and cokernels in
{prf:ref}`thm-left-heart-pab`, for every abelian group with a Polish cover
$\hat G/N$ the sequence $0\to N\to\hat G\to\hat G/N\to0$ is short exact in
$\mathbf{M}$, with $N$ carrying its Polish group topology. It is a
presentation as in {prf:ref}`thm-left-heart`(3), and the morphism $N\to\hat G$ of
$\mathbf{PAb}$ is a strict monomorphism exactly when $N$ is closed in $\hat G$
({prf:ref}`prop-polish-abelian-quasi-abelian`). Accordingly, $\hat G/N$ is isomorphic in
$\mathbf{M}$ to an abelian Polish group exactly when $N$ is closed. If $N$ is
closed, the quotient group $\hat G/N$ is Polish ({prf:ref}`thm-quotients`), and the identity
of $\hat G/N$, which has the quotient map $\hat G\to\hat G/N$ as a continuous
lift, is such an isomorphism. Conversely, if $\varphi$ is an isomorphism of
$\hat G/N$ onto an abelian Polish group $P$, the composite of the quotient
map $\hat G\to\hat G/N$ with $\varphi$ is a morphism of $\mathbf{PAb}$, by
full faithfulness, with kernel $N$, so $N$ is closed. The full faithfulness of the inclusion
also follows from the automatic continuity of Borel homomorphisms between
Polish groups ({prf:ref}`thm-automatic-continuity`).
:::

:::{prf:theorem} Lupini
:label: thm-left-heart-thick

Let $\mathcal{B}$ be a thick subcategory of $\mathbf{PAb}$. An abelian group
with a $\mathcal{B}$-cover is an abelian group with a Polish cover
$\hat G/N$ such that $\hat G$ and $N$, with its Polish group topology, are in
$\mathcal{B}$. The full subcategory of $\mathbf{M}$ of abelian groups with a
$\mathcal{B}$-cover is abelian, and the inclusion of $\mathcal{B}$ extends to an
equivalence of $\mathrm{LH}(\mathcal{B})$ with it; if $\mathcal{B}$ has
countable limits and its inclusion in $\mathbf{PAb}$ preserves them, then this
category has countable limits and its inclusion in $\mathbf{M}$ preserves them
(Definition 6.4, Theorem 6.14 and Proposition 6.16 of {cite}`Lupini2024Heart`). In
particular this describes the left hearts of the categories of non-Archimedean,
of locally compact, of finite-dimensional locally compact, of totally
disconnected locally compact and of compactly generated abelian Polish groups,
of abelian real Lie groups, and of the locally compact abelian Polish groups
that are topological torsion groups, topological $p$-groups or of finite ranks
(Theorem 6.18 of {cite}`Lupini2024Heart`), and, since the pro-Lie abelian Polish
groups form a thick subcategory
({prf:ref}`thm-thick-subcategories-pab`), the left heart of the category of
pro-Lie abelian Polish groups (Section 2.18 of {cite}`CasarosaCodenottiLupini2026`),
which is an abelian category with enough projectives and homological
dimension $1$ (remarks after Definition 2.9 of {cite}`CasarosaCodenottiLupini2026`).
:::

:::{prf:remark}
:label: rem-solecki-subfunctors

For an abelian group with a Polish cover $G=\hat G/N$ and $\alpha<\omega_1$,
let $s_\alpha(G)=s^N_\alpha(\hat G)/N$, where $s^N_\alpha(\hat G)$ is the
$\alpha$-th Solecki subgroup of $N$ in $\hat G$
({prf:ref}`def-cc-solecki-subgroups`). Then $s_\alpha(G)$ is the smallest
$\boldsymbol{\Pi}^0_{1+\alpha+1}$ subgroup of $G$ (Theorem 4.16 of {cite}`Lupini2024Heart`),
and every Borel-definable homomorphism $\varphi\colon G\to H$ maps $s_\alpha(G)$
into $s_\alpha(H)$, so that $G\mapsto s_\alpha(G)$ is a subfunctor of the
identity functor of $\mathbf{M}$ (Theorem 4.17 of {cite}`Lupini2024Heart`).
:::
