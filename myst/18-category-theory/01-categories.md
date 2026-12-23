---
description: "Categories, objects, and morphisms, with identity arrows, composition, opposite categories, and examples from groups, spaces, and modules."
---

(sec-categories)=
# Categories, objects, and morphisms

A category consists of objects and of morphisms between them, with an
associative composition that has identities. Groups and homomorphisms,
topological spaces and continuous maps, modules over a ring and linear maps
form categories, and so do a single group, a partially ordered set, or the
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
composites are defined. The collection of
morphisms from $X$ to $Y$ is written $\mathcal{C}(X,Y)$ or $\mathrm{Hom}(X,Y)$. A category is *small* if its morphisms form a
set, and *locally small* if each $\mathcal{C}(X,Y)$ is a set. A *subcategory*
$\mathcal{D}$ of $\mathcal{C}$ is given by a subcollection of the objects and
of the morphisms that contains the domain, the codomain, and the identities of
its objects and morphisms and is closed under composition; it is *full*
if $\mathcal{D}(X,Y)=\mathcal{C}(X,Y)$ for all objects $X,Y$ of $\mathcal{D}$.
:::

:::{prf:example}
:label: ex-categories

1. The sets and the functions between them form a category
   $\mathbf{Set}$; so do topological spaces and continuous maps
   ($\mathbf{Top}$), groups and homomorphisms ($\mathbf{Grp}$), unital rings
   and unital homomorphisms, and the left modules over a ring $R$ and their
   homomorphisms ($R\text{-}\mathbf{Mod}$, written $\mathbf{Ab}$ when
   $R=\mathbb{Z}$). None of these is small;
   all are locally small.
1. For a unital ring $R$ there is a category whose objects are the
   positive integers and whose morphisms $n\to m$ are the $m\times n$ matrices
   over $R$, composed by matrix multiplication. A monoid, in particular a
   group $G$, is a category $BG$ with one object whose morphisms are the
   elements of $G$. A preordered set $(P,\leq)$ is a category with exactly
   one morphism $x\to y$ when $x\leq y$ and none otherwise.
1. The small categories and the functors between them
   ({prf:ref}`def-functor`) form a category $\mathbf{Cat}$.

:::

:::{prf:remark} Size
:label: rem-foundations

The objects of $\mathbf{Set}$ do not form a set, which is why
{prf:ref}`def-category` speaks of collections.
A common choice of foundation is to work with Grothendieck universes; the existence of a sequence of
inaccessible cardinals is one way to
provide them. On the pages about category theory, the size conditions that matter
are stated explicitly: smallness of the categories that index diagrams, and
local smallness of the categories in which representable functors are formed.
:::

:::{prf:definition} Opposite category and duality
:label: def-opposite-category

The *opposite* $\mathcal{C}^{\mathrm{op}}$ of a category $\mathcal{C}$
has the same objects and a morphism $f^{\mathrm{op}}\colon Y\to X$ for each
morphism $f\colon X\to Y$ of $\mathcal{C}$, with $g^{\mathrm{op}}f^{\mathrm{op}}
=(fg)^{\mathrm{op}}$. The axioms of a
category are self-dual, so every theorem about all categories, applied to the
opposite categories, gives a *dual* theorem, in which the direction of
every morphism is reversed. For instance, the
opposite of a group, viewed as a category $BG$, is the category $B(G^{\mathrm{op}})$
of the opposite group.
:::

:::{prf:definition} Isomorphisms, monomorphisms, and epimorphisms
:label: def-special-morphisms

A morphism $f\colon X\to Y$ is an *isomorphism* if there is a morphism
$g\colon Y\to X$ with $gf=1_X$ and $fg=1_Y$; then $X$ and $Y$ are
*isomorphic*, $X\cong Y$. An isomorphism from an object to itself is an
*automorphism*, and a *groupoid* is a category in which every
morphism is an isomorphism.
The morphism $f$ is a *monomorphism* (or is *monic*) if $fh=fk$
implies $h=k$ for all morphisms $h,k\colon W\to X$, and an *epimorphism*
(or *epic*) if $hf=kf$ implies $h=k$ for all $h,k\colon Y\to Z$; these
notions are dual to each other. If
$rs=1_X$ for morphisms $s\colon X\to Y$ and $r\colon Y\to X$, then $s$ is a
*split monomorphism* (a *section* of $r$) and $r$ is a *split
epimorphism* (a *retraction* of $s$).
:::

:::{prf:proposition}
:label: prop-special-morphisms

In any category:

1. a morphism $f\colon X\to Y$ is an isomorphism if and only if, for every
   object $W$, composition with $f$ is a bijection
   $\mathcal{C}(W,X)\to\mathcal{C}(W,Y)$, if and only if, for every object
   $Z$, composition with $f$ is a bijection $\mathcal{C}(Y,Z)\to\mathcal{C}(X,Z)$;
1. split monomorphisms are monic and split epimorphisms are epic; in
   particular every isomorphism is monic and epic;
1. composites of monomorphisms are monomorphisms, and if $gf$ is monic
   then $f$ is monic; dually, composites of epimorphisms are epimorphisms, and
   if $gf$ is epic then $g$ is epic.

:::

:::{prf:proof}
For (1), if $f$ has an inverse $g$ then composition with $g$ inverts
composition with $f$. Conversely, if $f_*\colon\mathcal{C}(Y,X)\to\mathcal{C}(Y,Y)$
is bijective there is $g\colon Y\to X$ with $fg=1_Y$; then $f(gf)=f=f1_X$, and
injectivity of $f_*\colon\mathcal{C}(X,X)\to\mathcal{C}(X,Y)$ gives $gf=1_X$.
The second equivalence is the first one in $\mathcal{C}^{\mathrm{op}}$. For (2), if $rs=1_X$ and $sh=sk$, then
$h=rsh=rsk=k$, and dually. For (3), if $f$ and $g$ are monic and $gfh=gfk$,
then $fh=fk$ and $h=k$; if $gf$ is monic and $fh=fk$, then $gfh=gfk$ and
$h=k$. The statements about epimorphisms are dual.
:::

:::{prf:example}
:label: ex-mono-epi-not-iso

In $\mathbf{Set}$ the monomorphisms are the injections, the epimorphisms are
the surjections, and the isomorphisms are the bijections. A morphism that is monic and epic
need not be an isomorphism: the inclusion $\mathbb{Z}\to\mathbb{Q}$ is monic
and epic in the category of unital rings, but there is no ring homomorphism
$\mathbb{Q}\to\mathbb{Z}$. In the category of
topological spaces the isomorphisms are the homeomorphisms, which is more than
being a continuous bijection. For a similar
example among topological groups, the inclusion of the discrete group
$\mathbb{Q}$ in $\mathbb{R}$, see also {prf:ref}`ex-rationals-in-reals`.
:::

:::{prf:definition} Initial, terminal, and zero objects
:label: def-initial-terminal

An object $I$ is *initial* if for every object $X$ there is exactly one
morphism $I\to X$, and *terminal* if for every object $X$ there is
exactly one morphism $X\to I$. A
*zero object* is an object that is both initial and terminal; in a
category with a zero object $0$, a morphism is a *zero morphism* if it
factors through $0$, and there is exactly one zero morphism $0\colon X\to Y$
between any two objects.
:::

:::{prf:example}
:label: ex-initial-terminal

The empty set is initial and a one-point set is terminal in $\mathbf{Set}$
and in $\mathbf{Top}$; the trivial group and the zero module are zero objects
of $\mathbf{Grp}$ and of $R\text{-}\mathbf{Mod}$; $\mathbb{Z}$ is initial and
the zero ring is terminal among unital rings; and the category of fields has
neither an initial nor a terminal object, since there are no homomorphisms
between fields of different characteristic.
Any two initial objects, and any two terminal objects, are isomorphic by a
unique isomorphism ({prf:ref}`cor-terminal-unique`).
:::

% history

Groupoids are older than categories. Brandt {cite:p}`Brandt1926` met them in the composition of
quaternary quadratic forms and defined them as systems with a partially defined composition, in
which any two units are connected by an element.

Categories, functors, and natural transformations were introduced by Eilenberg and Mac Lane. A
note of 1942 {cite:p}`EilenbergMacLane1942` defined functors and natural isomorphisms for
groups, and the paper of 1945 {cite:p}`EilenbergMacLane1945` gave the axioms of a category. The
theory grew out of their work on limits in Čech cohomology (Notes to Chapter I of
{cite}`MacLane1998`). The paper of 1945 already treated groups and quasi-ordered sets as
categories and defined the dual category (§§11, 13, and 20 of {cite}`EilenbergMacLane1945`). It
regarded the concept of a category as an auxiliary one, needed only so that every functor has a
definite class as domain and as range, and left the choice of a foundation to the reader (§6,
pp. 246–247 of {cite}`EilenbergMacLane1945`).

Mac Lane ({cite}`MacLane1948`; {cite}`MacLane1950`) then used categories to study the duality
between statements about groups that arises when all homomorphisms are reversed. Monomorphisms
and epimorphisms were defined by cancellation, as in {prf:ref}`def-special-morphisms`, in the
paper of Grothendieck on homological algebra (§1.1 of {cite}`Grothendieck1957`). Universes were
used as a foundation by Gabriel (Chapitre I, §1 of {cite}`Gabriel1962`), who named them after
Grothendieck, and in the seminar SGA 4 (Exposé I, §§0–1 of
{cite}`ArtinGrothendieckVerdier1972`).

The text follows the first chapter of the book of Riehl {cite:p}`Riehl2016`, which assumes a
sequence of inaccessible cardinals when a foundation is needed, and the book of Borceux
{cite:p}`Borceux1994Vol2` for zero objects.
