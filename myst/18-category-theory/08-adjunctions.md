(sec-adjunctions)=
# Adjunctions

An adjunction is a pair of opposite functors $F\colon\mathcal{C}\to\mathcal{D}$
and $G\colon\mathcal{D}\to\mathcal{C}$ with a natural bijection between
morphisms $Fc\to d$ and morphisms $c\to Gd$. Free constructions are left
adjoint to forgetful functors, tensor products are left adjoint to hom
functors, and reflections onto full subcategories, such as the Hausdorff
quotient of a topological group or the sheaf associated with a presheaf, are
left adjoint to inclusions. Adjoint functors were introduced by Kan, whose
first examples were the tensor product of abelian groups, left adjoint to the
hom functor, the product of a space with the unit interval, left adjoint to
the space of paths, and the realisation of c.s.s. complexes, left adjoint
to the singular functor (§1, pp. 294–295 of {cite}`Kan1958`; p. 115 of {cite}`Riehl2016`).

:::{prf:definition} Adjunction
:label: def-adjunction

An *adjunction* between categories $\mathcal{C}$ and $\mathcal{D}$
consists of functors $F\colon\mathcal{C}\to\mathcal{D}$ and
$G\colon\mathcal{D}\to\mathcal{C}$ and bijections
$$
\mathcal{D}(Fc,d)\cong\mathcal{C}(c,Gd)
$$
natural in $c$ and in $d$; then $F$ is *left adjoint* to $G$ and $G$
*right adjoint* to $F$, written $F\dashv G$, and corresponding morphisms
are *transposes* of each other (Definition 4.1.1 and
Notation 4.1.5 of {cite}`Riehl2016`). This is Kan's definition
(§1, p. 294 of {cite}`Kan1958`). Naturality means that for morphisms
$h\colon c'\to c$ and $k\colon d\to d'$ a square $k\circ f^\sharp=g^\sharp\circ
Fh$ in $\mathcal{D}$ commutes if and only if the transposed square
$Gk\circ f^\flat=g^\flat\circ h$ commutes in $\mathcal{C}$
(Lemma 4.1.3 of {cite}`Riehl2016`).
:::

:::{prf:definition} Unit and counit
:label: def-unit-counit

Given an adjunction $F\dashv G$, the transposes of the identities $1_{Fc}$ and
$1_{Gd}$ are the components of natural transformations
$\eta\colon1_{\mathcal{C}}\Rightarrow GF$, the *unit*, and
$\epsilon\colon FG\Rightarrow1_{\mathcal{D}}$, the *counit*
(Lemmas 4.2.2 and 4.2.3 of {cite}`Riehl2016`). By the naturality of the
bijections, the transpose of $f\colon Fc\to d$ is $Gf\circ\eta_c$, and the
transpose of $g\colon c\to Gd$ is $\epsilon_d\circ Fg$.
:::

:::{prf:theorem}
:label: thm-adjunction-unit-counit

For functors $F\colon\mathcal{C}\to\mathcal{D}$ and
$G\colon\mathcal{D}\to\mathcal{C}$, there is an adjunction $F\dashv G$ if and
only if there are natural transformations $\eta\colon1_{\mathcal{C}}\Rightarrow
GF$ and $\epsilon\colon FG\Rightarrow1_{\mathcal{D}}$ satisfying the
*triangle identities*
$$
\epsilon_{Fc}\circ F\eta_c=1_{Fc},\qquad G\epsilon_d\circ\eta_{Gd}=1_{Gd}
$$
for all objects $c$ and $d$ (Definition 4.2.5 and
Proposition 4.2.6 of {cite}`Riehl2016`).
:::

:::{prf:example}
:label: ex-adjunctions

1. The free group functor is left adjoint to the forgetful functor from
   groups to sets; the unit sends an element of a set $S$ to the corresponding
   one-letter word in the free group on $S$, and the counit sends a word in the
   elements of a group $G$ to their product in $G$
   (Example 4.2.4 of {cite}`Riehl2016`).
1. The forgetful functor from topological spaces to sets has a left
   adjoint, giving a set the discrete topology, and a right adjoint, giving it
   the indiscrete topology (Example 4.1.6 of {cite}`Riehl2016`).
1. For rings $R$ and $S$ and an $R$-$S$-bimodule $M$, the functor
   $M\otimes_S-$ from left $S$-modules to left $R$-modules is left adjoint to
   $\mathrm{Hom}_R(M,-)$ (proof of Corollary 4.5.8 of {cite}`Riehl2016`).
1. An adjunction between ordered sets, viewed as categories, is a Galois
   connection; then $FGF=F$ and $GFG=G$ (Corollary 4.2.8 of {cite}`Riehl2016`).

:::

:::{prf:proposition} Adjoints as universal arrows
:label: prop-adjoint-universal-arrows

A functor $U\colon\mathcal{A}\to\mathcal{S}$ has a left adjoint if and only
if, for every object $s$ of $\mathcal{S}$, the category $s\downarrow U$, whose
objects are the pairs $(a,f)$ with $f\colon s\to Ua$ and whose morphisms
$(a,f)\to(a',f')$ are the morphisms $g\colon a\to a'$ with $Ug\circ f=f'$, has
an initial object; the initial objects are the units $\eta_s\colon s\to UFs$
(Lemma 4.6.1 of {cite}`Riehl2016`).
:::

:::{prf:proposition}
:label: prop-adjoints-unique

1. Two left adjoints of the same functor are naturally isomorphic, by a
   unique natural isomorphism compatible with the units and counits; dually
   for right adjoints (Proposition 4.4.1 of {cite}`Riehl2016`). Kan already
   observed that each of two adjoint functors determines the other up to a
   unique natural equivalence (§1, p. 294 of {cite}`Kan1958`).
1. If $F\dashv G$ and $F'\dashv G'$ with $F\colon\mathcal{C}\to\mathcal{D}$
   and $F'\colon\mathcal{D}\to\mathcal{E}$, then $F'F\dashv GG'$
   (Proposition 4.4.4 of {cite}`Riehl2016`).

:::

:::{prf:proposition}
:label: prop-adjoint-equivalence

Every equivalence of categories can be made an *adjoint equivalence*, one
in which the natural isomorphisms satisfy the triangle identities, by
replacing either one of the given natural isomorphisms; in particular, every
functor that is part of an equivalence is both a left and a right adjoint
(Proposition 4.4.5 of {cite}`Riehl2016`).
:::

:::{prf:definition} Reflective subcategory
:label: def-reflective-subcategory

A full subcategory $\mathcal{D}$ of $\mathcal{C}$ is *reflective* if the
inclusion has a left adjoint $L$, the *reflector*; the unit
$c\to Lc$ is the reflection of $c$, and the counit $Ld\to d$ is an
isomorphism for every object $d$ of $\mathcal{D}$
(Definition 4.5.12 and Lemma 4.5.13 of {cite}`Riehl2016`). Dually, $\mathcal{D}$ is
*coreflective* if the inclusion has a right adjoint. The inclusion of a
reflective subcategory creates all limits that $\mathcal{C}$ has, and the
subcategory has all colimits that $\mathcal{C}$ has, obtained by applying the
reflector to the colimits in $\mathcal{C}$ (Proposition 4.5.15 of {cite}`Riehl2016`).
:::

:::{prf:example}
:label: ex-reflective-subcategories

The compact Hausdorff spaces form a reflective subcategory of the category of
topological spaces, with the Stone–Čech compactification as reflector
({prf:ref}`ex-stone-cech`). The Hausdorff spaces form a reflective
subcategory of the category of topological spaces
(Exercise 4.6.ii of {cite}`Riehl2016`), and the Hausdorff topological groups form a
reflective subcategory of the category of topological groups
({prf:ref}`prop-hausdorff-reflection`). The sheaves on a space or on a
site form a reflective subcategory of the presheaves
({prf:ref}`thm-sheafification-space` and {prf:ref}`thm-associated-sheaf`),
and a quasi-abelian category is a reflective subcategory of its left heart
({prf:ref}`thm-left-heart`).
:::
