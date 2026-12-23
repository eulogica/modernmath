(sec-adjunctions)=
# Adjunctions

An adjunction is a pair of opposite functors $F\colon\mathcal{C}\to\mathcal{D}$ and
$G\colon\mathcal{D}\to\mathcal{C}$ with a natural bijection between morphisms $Fc\to d$ and
morphisms $c\to Gd$. Free constructions are left adjoint to forgetful functors, tensor products
are left adjoint to hom functors, and reflections onto full subcategories, such as the Hausdorff
quotient of a topological group or the sheaf associated with a presheaf, are left adjoint to
inclusions. In topology, the product of a space with the unit interval is left adjoint to the
space of paths, and the realisation of simplicial sets is left adjoint to the singular functor.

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
are *transposes* of each other. Naturality means that for morphisms
$h\colon c'\to c$ and $k\colon d\to d'$ a square $k\circ f^\sharp=g^\sharp\circ
Fh$ in $\mathcal{D}$ commutes if and only if the transposed square
$Gk\circ f^\flat=g^\flat\circ h$ commutes in $\mathcal{C}$.
:::

:::{prf:definition} Unit and counit
:label: def-unit-counit

Given an adjunction $F\dashv G$, the transposes of the identities $1_{Fc}$ and
$1_{Gd}$ are the components of natural transformations
$\eta\colon1_{\mathcal{C}}\Rightarrow GF$, the *unit*, and
$\epsilon\colon FG\Rightarrow1_{\mathcal{D}}$, the *counit*. By the naturality of the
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
for all objects $c$ and $d$.
:::

:::{prf:example}
:label: ex-adjunctions

1. The free group functor is left adjoint to the forgetful functor from
   groups to sets; the unit sends an element of a set $S$ to the corresponding
   one-letter word in the free group on $S$, and the counit sends a word in the
   elements of a group $G$ to their product in $G$.
1. The forgetful functor from topological spaces to sets has a left
   adjoint, giving a set the discrete topology, and a right adjoint, giving it
   the indiscrete topology.
1. For rings $R$ and $S$ and an $R$-$S$-bimodule $M$, the functor
   $M\otimes_S-$ from left $S$-modules to left $R$-modules is left adjoint to
   $\mathrm{Hom}_R(M,-)$.
1. An adjunction between ordered sets, viewed as categories, is a Galois
   connection; then $FGF=F$ and $GFG=G$.

:::

:::{prf:proposition} Adjoints as universal arrows
:label: prop-adjoint-universal-arrows

A functor $U\colon\mathcal{A}\to\mathcal{S}$ has a left adjoint if and only
if, for every object $s$ of $\mathcal{S}$, the category $s\downarrow U$, whose
objects are the pairs $(a,f)$ with $f\colon s\to Ua$ and whose morphisms
$(a,f)\to(a',f')$ are the morphisms $g\colon a\to a'$ with $Ug\circ f=f'$, has
an initial object; the initial objects are the units $\eta_s\colon s\to UFs$.
:::

:::{prf:proposition}
:label: prop-adjoints-unique

1. Two left adjoints of the same functor are naturally isomorphic, by a
   unique natural isomorphism compatible with the units and counits; dually
   for right adjoints.
1. If $F\dashv G$ and $F'\dashv G'$ with $F\colon\mathcal{C}\to\mathcal{D}$
   and $F'\colon\mathcal{D}\to\mathcal{E}$, then $F'F\dashv GG'$.

:::

:::{prf:proposition}
:label: prop-adjoint-equivalence

Every equivalence of categories can be made an *adjoint equivalence*, one
in which the natural isomorphisms satisfy the triangle identities, by
replacing either one of the given natural isomorphisms; in particular, every
functor that is part of an equivalence is both a left and a right adjoint.
:::

:::{prf:definition} Reflective subcategory
:label: def-reflective-subcategory

A full subcategory $\mathcal{D}$ of $\mathcal{C}$ is *reflective* if the
inclusion has a left adjoint $L$, the *reflector*; the unit
$c\to Lc$ is the reflection of $c$, and the counit $Ld\to d$ is an
isomorphism for every object $d$ of $\mathcal{D}$. Dually, $\mathcal{D}$ is
*coreflective* if the inclusion has a right adjoint. The inclusion of a
reflective subcategory creates all limits that $\mathcal{C}$ has, and the
subcategory has all colimits that $\mathcal{C}$ has, obtained by applying the
reflector to the colimits in $\mathcal{C}$.
:::

:::{prf:example}
:label: ex-reflective-subcategories

The compact Hausdorff spaces form a reflective subcategory of the category of
topological spaces, with the Stone–Čech compactification as reflector
({prf:ref}`ex-stone-cech`). The Hausdorff spaces form a reflective
subcategory of the category of topological spaces, and the Hausdorff topological groups form a
reflective subcategory of the category of topological groups
({prf:ref}`prop-hausdorff-reflection`). The sheaves on a space or on a
site form a reflective subcategory of the presheaves
({prf:ref}`thm-sheafification-space` and {prf:ref}`thm-associated-sheaf`),
and a quasi-abelian category is a reflective subcategory of its left heart
({prf:ref}`thm-left-heart`).
:::

% history

Galois connections between ordered sets are older than adjoint functors; Ore {cite:p}`Ore1944`
studied them in general. In category theory, universal constructions, which Samuel
{cite:p}`Samuel1948` and Bourbaki described in general terms, were not yet seen as functors in
two directions (Notes to Chapter IV of {cite}`MacLane1998`).

Adjoint functors were introduced by Kan {cite:p}`Kan1958`, in work motivated by simplicial
objects; Riehl (p. 115 of {cite}`Riehl2016`) gives the same credit. The definition given there,
a natural equivalence between two functors of morphisms, is {prf:ref}`def-adjunction`. The first
examples were the tensor product of abelian groups, left adjoint to the hom functor, the product
of a space with the unit interval, left adjoint to the space of paths, and the realisation of
simplicial sets, then called c.s.s. complexes, left adjoint to the singular functor (§1, pp.
294–295 of {cite}`Kan1958`). Kan observed that each of two adjoint functors determines the other
up to a unique natural equivalence (§1, p. 294 of {cite}`Kan1958`), and developed units, counits,
and limits as adjoints. That a unit and a counit with the triangle identities determine an
adjunction, which is {prf:ref}`thm-adjunction-unit-counit`, was stated by Huber (Theorem 4.1 of
{cite}`Huber1961Homotopy`). According to Freyd (Appendix of {cite}`Freyd1964`), the name was
borrowed from functional analysis. An adjoint equivalence had occurred before, as the notion of
equivalence used by Grothendieck (§1.2 of {cite}`Grothendieck1957`).

Freyd, in the thesis of 1960 and in the book (Chapter 3, Exercises F to N of {cite}`Freyd1964`),
and Lawvere stressed the central place of adjunctions (Notes to Chapter IV of
{cite}`MacLane1998`). The book of Freyd has a section on reflections. It shows that a
subcategory is reflective exactly when its inclusion has a left adjoint, that a full reflective
subcategory of a complete or cocomplete category is again complete or cocomplete, and it gives
the Hausdorff spaces and the compact spaces as examples. In that book a reflective subcategory
need not be full, while in {prf:ref}`def-reflective-subcategory` it is.

The text follows Chapter 4 of the book of Riehl {cite:p}`Riehl2016`.
