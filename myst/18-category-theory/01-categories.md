---
description: "Categories, objects and morphisms, with identity arrows, composition, opposite categories, and examples from groups, spaces and modules."
---

(sec-categories)=
# Categories, objects and morphisms

A category consists of objects and of morphisms between them, with an
associative composition that has identities. Groups and homomorphisms,
topological spaces and continuous maps, modules over a ring and linear maps
form categories, and so do a single group, a partially ordered set or the
matrices over a ring, whose morphisms are not maps at all. Reversing all the
morphisms of a category gives its opposite category, so that every notion and
every theorem of category theory has a dual.

:::{prf:definition} Category
:label: def-category

A *category* $\mathcal{C}$ consists of a collection of *objects*, a
collection of *morphisms*, each with a specified *domain* and
*codomain* (one writes $f\colon X\to Y$ for a morphism with domain $X$
and codomain $Y$), an *identity morphism* $1_X\colon X\to X$ for each
object $X$, and for each pair of morphisms $f\colon X\to Y$ and
$g\colon Y\to Z$ a *composite* $gf=g\circ f\colon X\to Z$, such that
$1_Yf=f=f1_X$ for every $f\colon X\to Y$ and $h(gf)=(hg)f$ whenever the
composites are defined (Definition 1.1.1 of {cite}`Riehl2016`). The collection of
morphisms from $X$ to $Y$ is written $\mathcal{C}(X,Y)$ or $\mathrm{Hom}(X,Y)$
((1.1.8) of {cite}`Riehl2016`). A category is *small* if its morphisms form a
set, and *locally small* if each $\mathcal{C}(X,Y)$ is a set
(Definitions 1.1.6 and 1.1.7 of {cite}`Riehl2016`). A *subcategory*
$\mathcal{D}$ of $\mathcal{C}$ is given by a subcollection of the objects and
of the morphisms that contains the domain, the codomain and the identities of
its objects and morphisms and is closed under composition; it is *full*
if $\mathcal{D}(X,Y)=\mathcal{C}(X,Y)$ for all objects $X,Y$ of $\mathcal{D}$
(p. 8 and Remark 1.5.8 of {cite}`Riehl2016`).
:::

:::{prf:example}
:label: ex-categories

1. The sets and the functions between them form a category
   $\mathbf{Set}$; so do topological spaces and continuous maps
   ($\mathbf{Top}$), groups and homomorphisms ($\mathbf{Grp}$), unital rings
   and unital homomorphisms, and the left modules over a ring $R$ and their
   homomorphisms ($R\text{-}\mathbf{Mod}$, written $\mathbf{Ab}$ when
   $R=\mathbb{Z}$) (Example 1.1.3 of {cite}`Riehl2016`). None of these is small;
   all are locally small (p. 7 of {cite}`Riehl2016`).
1. For a unital ring $R$ there is a category whose objects are the
   positive integers and whose morphisms $n\to m$ are the $m\times n$ matrices
   over $R$, composed by matrix multiplication. A monoid, in particular a
   group $G$, is a category $BG$ with one object whose morphisms are the
   elements of $G$. A preordered set $(P,\leq)$ is a category with exactly
   one morphism $x\to y$ when $x\leq y$ and none otherwise
   (Example 1.1.4 of {cite}`Riehl2016`).
1. The small categories and the functors between them
   ({prf:ref}`def-functor`) form a category $\mathbf{Cat}$
   (p. 20 of {cite}`Riehl2016`).

:::

:::{prf:remark} Size
:label: rem-foundations

The objects of $\mathbf{Set}$ do not form a set, which is why
{prf:ref}`def-category` speaks of collections. Eilenberg and Mac Lane
regarded the concept of a category as “essentially an auxiliary one”, needed
only so that every functor has a definite class as domain and range, and left
the reader free to choose a foundation (§6, pp. 246–247 of {cite}`EilenbergMacLane1945`).
A common choice is to work with Grothendieck universes, as in
(Exposé I, §§0–1 of {cite}`ArtinGrothendieckVerdier1972`); Riehl takes the existence of a sequence of
inaccessible cardinals as one way of doing so
(Remark 1.1.5 and footnote 13 of {cite}`Riehl2016`). In the entries on category theory, the size conditions that matter
are stated explicitly: smallness of the categories that index diagrams, and
local smallness of the categories in which representable functors are formed.
:::

:::{prf:definition} Opposite category and duality
:label: def-opposite-category

The *opposite* $\mathcal{C}^{\mathrm{op}}$ of a category $\mathcal{C}$
has the same objects and a morphism $f^{\mathrm{op}}\colon Y\to X$ for each
morphism $f\colon X\to Y$ of $\mathcal{C}$, with $g^{\mathrm{op}}f^{\mathrm{op}}
=(fg)^{\mathrm{op}}$ (Definition 1.2.1 of {cite}`Riehl2016`). The axioms of a
category are self-dual, so every theorem about all categories, applied to the
opposite categories, gives a *dual* theorem, in which the direction of
every morphism is reversed (pp. 9–10 of {cite}`Riehl2016`). For instance, the
opposite of a group, viewed as a category $BG$, is the category $B(G^{\mathrm{op}})$
of the opposite group (Example 1.2.2 of {cite}`Riehl2016`).
:::

:::{prf:definition} Isomorphisms, monomorphisms and epimorphisms
:label: def-special-morphisms

A morphism $f\colon X\to Y$ is an *isomorphism* if there is a morphism
$g\colon Y\to X$ with $gf=1_X$ and $fg=1_Y$; then $X$ and $Y$ are
*isomorphic*, $X\cong Y$. An isomorphism from an object to itself is an
*automorphism*, and a *groupoid* is a category in which every
morphism is an isomorphism (Definitions 1.1.9 and 1.1.11 of {cite}`Riehl2016`).
The morphism $f$ is a *monomorphism* (or is *monic*) if $fh=fk$
implies $h=k$ for all morphisms $h,k\colon W\to X$, and an *epimorphism*
(or *epic*) if $hf=kf$ implies $h=k$ for all $h,k\colon Y\to Z$; these
notions are dual to each other (Definition 1.2.7 of {cite}`Riehl2016`). If
$rs=1_X$ for morphisms $s\colon X\to Y$ and $r\colon Y\to X$, then $s$ is a
*split monomorphism* (a *section* of $r$) and $r$ is a *split
epimorphism* (a *retraction* of $s$) (Example 1.2.9 of {cite}`Riehl2016`).
:::

:::{prf:proposition}
:label: prop-special-morphisms

In any category:

1. a morphism $f\colon X\to Y$ is an isomorphism if and only if, for every
   object $W$, composition with $f$ is a bijection
   $\mathcal{C}(W,X)\to\mathcal{C}(W,Y)$, if and only if, for every object
   $Z$, composition with $f$ is a bijection $\mathcal{C}(Y,Z)\to\mathcal{C}(X,Z)$
   (Lemma 1.2.3 of {cite}`Riehl2016`);
1. split monomorphisms are monic and split epimorphisms are epic; in
   particular every isomorphism is monic and epic
   (Examples 1.2.9 and 1.2.10 of {cite}`Riehl2016`);
1. composites of monomorphisms are monomorphisms, and if $gf$ is monic
   then $f$ is monic; dually, composites of epimorphisms are epimorphisms, and
   if $gf$ is epic then $g$ is epic (Lemma 1.2.11 of {cite}`Riehl2016`).

:::

:::{prf:proof}
For (1), if $f$ has an inverse $g$ then composition with $g$ inverts
composition with $f$. Conversely, if $f_*\colon\mathcal{C}(Y,X)\to\mathcal{C}(Y,Y)$
is bijective there is $g\colon Y\to X$ with $fg=1_Y$; then $f(gf)=f=f1_X$, and
injectivity of $f_*\colon\mathcal{C}(X,X)\to\mathcal{C}(X,Y)$ gives $gf=1_X$.
The second equivalence is the first one in $\mathcal{C}^{\mathrm{op}}$
(proof of Lemma 1.2.3 of {cite}`Riehl2016`). For (2), if $rs=1_X$ and $sh=sk$, then
$h=rsh=rsk=k$, and dually. For (3), if $f$ and $g$ are monic and $gfh=gfk$,
then $fh=fk$ and $h=k$; if $gf$ is monic and $fh=fk$, then $gfh=gfk$ and
$h=k$. The statements about epimorphisms are dual.
:::

:::{prf:example}
:label: ex-mono-epi-not-iso

In $\mathbf{Set}$ the monomorphisms are the injections, the epimorphisms are
the surjections and the isomorphisms are the bijections
(Examples 1.1.10 and 1.2.8 of {cite}`Riehl2016`). A morphism that is monic and epic
need not be an isomorphism: the inclusion $\mathbb{Z}\to\mathbb{Q}$ is monic
and epic in the category of unital rings, but there is no ring homomorphism
$\mathbb{Q}\to\mathbb{Z}$ (Example 1.2.10 of {cite}`Riehl2016`). In the category of
topological spaces the isomorphisms are the homeomorphisms, which is more than
being a continuous bijection (Example 1.1.10 of {cite}`Riehl2016`). For a similar
example among topological groups, the inclusion of the discrete group
$\mathbb{Q}$ in $\mathbb{R}$, see also {prf:ref}`ex-rationals-in-reals`.
:::

:::{prf:definition} Initial, terminal and zero objects
:label: def-initial-terminal

An object $I$ is *initial* if for every object $X$ there is exactly one
morphism $I\to X$, and *terminal* if for every object $X$ there is
exactly one morphism $X\to I$ (Definition 1.6.14 of {cite}`Riehl2016`). A
*zero object* is an object that is both initial and terminal; in a
category with a zero object $0$, a morphism is a *zero morphism* if it
factors through $0$, and there is exactly one zero morphism $0\colon X\to Y$
between any two objects (Definitions 1.1.1 and 1.1.2 and
Proposition 1.1.3 of {cite}`Borceux1994Vol2`).
:::

:::{prf:example}
:label: ex-initial-terminal

The empty set is initial and a one-point set is terminal in $\mathbf{Set}$
and in $\mathbf{Top}$; the trivial group and the zero module are zero objects
of $\mathbf{Grp}$ and of $R\text{-}\mathbf{Mod}$; $\mathbb{Z}$ is initial and
the zero ring is terminal among unital rings; and the category of fields has
neither an initial nor a terminal object, since there are no homomorphisms
between fields of different characteristic (Example 1.6.15 of {cite}`Riehl2016`).
Any two initial objects, and any two terminal objects, are isomorphic by a
unique isomorphism ({prf:ref}`cor-terminal-unique`).
:::
