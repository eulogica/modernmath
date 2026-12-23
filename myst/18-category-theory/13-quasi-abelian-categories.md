(sec-quasi-abelian-categories)=
# Quasi-abelian categories and the left heart

In an additive category with kernels and cokernels, a morphism is strict when the canonical
morphism from its coimage to its image is an isomorphism; the abelian categories are those in
which every morphism is strict. In a quasi-abelian category, kernels are stable under pushouts
and cokernels under pullbacks, but a morphism that is monic and epic need not be an isomorphism.
Banach spaces, Fréchet spaces, and Hausdorff, locally compact, or Polish abelian groups form
quasi-abelian categories that are not abelian. A quasi-abelian category has a canonical
completion to an abelian category, its left heart, with the same derived category. The notions
of this entry are applied to topological groups in [](#sec-left-heart-polish).

:::{prf:definition} Quasi-abelian category
:label: def-quasi-abelian-category

An additive category $\mathcal{A}$ is *quasi-abelian* if every morphism
has a kernel and a cokernel, the class of kernels is stable under push-out
along arbitrary morphisms, and the class of cokernels is stable under
pull-back along arbitrary morphisms. The axioms can also be stated in terms of
strict monomorphisms and strict epimorphisms (see also {prf:ref}`def-strict-morphism`), and such categories
are also called *almost abelian*. The opposite of a quasi-abelian
category is quasi-abelian. A
*kernel–cokernel pair* is a pair $(f,g)$ of morphisms
$A\xrightarrow{f}B\xrightarrow{g}C$ such that $f$ is a kernel of $g$ and $g$ is
a cokernel of $f$; in a quasi-abelian category the class of all
kernel–cokernel pairs is an exact structure
({prf:ref}`def-exact-structure`), and its
members are the *short exact sequences* $0\to A\to B\to C\to0$ of
$\mathcal{A}$.
:::

:::{prf:definition} Strict morphism
:label: def-strict-morphism

Let $f\colon A\to B$ be a morphism of a quasi-abelian category. Its
*image* is the subobject $\mathrm{im}(f)=\ker(\mathrm{coker}(f))$ of $B$
and its *coimage* is the quotient $\mathrm{coim}(f)=\mathrm{coker}(\ker(f))$
of $A$. There is a unique morphism $\bar f\colon\mathrm{coim}(f)\to\mathrm{im}(f)$
whose composite with the morphisms $A\to\mathrm{coim}(f)$ and
$\mathrm{im}(f)\to B$ is $f$, and $\bar f$ is monic and epic. The morphism $f$
is *strict* if $\bar f$ is an isomorphism.
:::

:::{prf:proposition}
:label: prop-quasi-abelian-properties

In a quasi-abelian category the following hold; items (1) and (2) hold in every additive category
with kernels and cokernels.

1. a morphism is a kernel if and only if it is monic and strict, and a
   cokernel if and only if it is epic and strict;
1. a morphism $f$ is strict if and only if $f=me$ for a strict monomorphism
   $m$ and a strict epimorphism $e$;
1. composites of strict epimorphisms are strict, and so are composites of
   strict monomorphisms;
1. all finite limits and all finite colimits exist.
:::

:::{prf:remark}
:label: rem-abelian-quasi-abelian

An abelian category is quasi-abelian: kernels and cokernels exist, and in an
abelian category a pushout of a monomorphism is a monomorphism and every
monomorphism is a kernel ({prf:ref}`thm-abelian-properties`), and dually.
Conversely, a quasi-abelian category is abelian if and only if every morphism
is strict, or equivalently every monomorphism is a kernel and every
epimorphism is a cokernel; this is the axiom AB 2)
({prf:ref}`def-abelian-category`). The additive
categories with kernels and cokernels in which every $\bar f$ is monic and
epic are also called semi-abelian. Every quasi-abelian category is of
this kind, but there is a semi-abelian category in this sense that is
not quasi-abelian. These semi-abelian categories are unrelated to
the semi-abelian categories of {prf:ref}`def-homological-category`.
:::

:::{prf:example}
:label: ex-quasi-abelian-categories

Abelian categories are quasi-abelian. The categories of Banach spaces and of
Fréchet spaces with the continuous linear maps are quasi-abelian, by the
open mapping theorem; in the category of Banach spaces, the epimorphisms
are the maps with dense range, so
an injective map with dense range that is not surjective is monic and epic
without being an isomorphism. The
categories of Hausdorff abelian groups, of locally compact abelian groups, and of Polish abelian groups are
quasi-abelian and not abelian
({prf:ref}`prop-hausdorff-abelian-quasi-abelian`
and {prf:ref}`prop-polish-abelian-quasi-abelian`).
:::

:::{prf:definition} Exact functors
:label: def-exact-functors

A functor between categories with finite limits (respectively, finite colimits)
is *finitely continuous* (respectively, *finitely cocontinuous*) if it
preserves finite limits (respectively, finite colimits). Let $F$ be a functor
between quasi-abelian categories. Then $F$ is *left exact* if, for every
short exact sequence $0\to A\to B\to C\to0$, the morphism $F(A)\to F(B)$ is a
kernel of $F(B)\to F(C)$; it is *right exact* if $F(B)\to F(C)$ is a
cokernel of $F(A)\to F(B)$ for every such sequence; and it is *exact* if
it is both.
Such a functor is exact and
finitely continuous if and only if it is additive, exact, and preserves
monomorphisms. In this entry and in the
entries on topological groups that use it, “left exact” and “right exact”
have this meaning, which differs from the
one of {prf:ref}`def-preserve-reflect-create`.
Conditions of left exactness that are equivalent for functors between abelian categories can be
different for functors between quasi-abelian categories.
For an additive functor between abelian categories the two meanings agree:
it is left exact in this sense if and only if it preserves finite limits,
right exact if and only if it preserves finite colimits, and exact if and only
if it is exact in the sense of {prf:ref}`def-exact-functor-abelian`.
:::

:::{prf:definition} Thick subcategory of a quasi-abelian category
:label: def-thick-subcategory

Let $\mathcal{A}$ be a quasi-abelian category. A subcategory $\mathcal{B}$ of
$\mathcal{A}$ is *strictly full* if it is full and every object of
$\mathcal{A}$ isomorphic to an object of $\mathcal{B}$ belongs to $\mathcal{B}$.
A strictly full subcategory $\mathcal{B}$ is a *quasi-abelian
subcategory* if it is a quasi-abelian category and the inclusion functor
$\mathcal{B}\to\mathcal{A}$ is finitely continuous and finitely cocontinuous,
and it is *thick* if moreover it is closed under extensions: whenever
$0\to B_0\to A_1\to B_2\to0$ is a short exact sequence of $\mathcal{A}$ with
$B_0$ and $B_2$ in $\mathcal{B}$, also $A_1$ is in $\mathcal{B}$. This is not the
notion of thick subcategory of a triangulated category.
:::

:::{prf:lemma}
:label: lem-thick-subcategory-criterion

Let $\mathcal{A}$ be a quasi-abelian category and $\mathcal{B}$ a strictly full
subcategory of $\mathcal{A}$ containing a zero object of $\mathcal{A}$. Then
$\mathcal{B}$ is thick if and only if it is closed under extensions, and the
kernel and the cokernel in $\mathcal{A}$ of every morphism of $\mathcal{B}$ are
in $\mathcal{B}$.
:::

:::{prf:definition} Projective and injective objects
:label: def-projective-injective

Let $\mathcal{A}$ be a quasi-abelian category with its short exact sequences.
An object $P$ is *projective* if the functor $\mathrm{Hom}(P,-)$ to
abelian groups is exact, and an object $I$ is *injective* if
$\mathrm{Hom}(-,I)$ is exact; the same definitions apply in every exact
category. Equivalently,
$P$ is projective if and only if every cokernel with target $P$ has a right
inverse, and dually for injective objects. The category $\mathcal{A}$ has *enough
projectives* if every object is the target of a cokernel whose source is
projective, and *enough injectives* if every object is the source of a
kernel whose target is injective. The *homological
dimension* of $\mathcal{A}$ is the least $d$ such that the groups
$\mathrm{Ext}^n(A,B)$ computed in the derived category of $\mathcal{A}$
vanish for all objects $A,B$ and all $n>d$, if there is one. In the category of Banach
spaces there are enough projectives and enough injectives.
:::

:::{prf:definition} Left heart
:label: def-left-heart

Let $\mathcal{A}$ be a quasi-abelian category and $D(\mathcal{A})$ its derived
category. The *left heart* $\mathrm{LH}(\mathcal{A})$ of $\mathcal{A}$
is the heart of $D(\mathcal{A})$ for its canonical left truncation structure;
concretely, it is the full subcategory of $D(\mathcal{A})$ of the objects
isomorphic to complexes $A$ with $A^n=0$ for $n\notin\{-1,0\}$ whose
differential $A^{-1}\to A^0$ is monic, and $\mathcal{A}$ is identified with
the complexes concentrated in degree $0$. It can also be described as a localisation
of the category of such complexes.
The same category is also called the left abelian cover or the right abelian envelope of $\mathcal{A}$.
:::

:::{prf:theorem}
:label: thm-left-heart

Let $\mathcal{A}$ be a quasi-abelian category and
$I\colon\mathcal{A}\to\mathrm{LH}(\mathcal{A})$ the inclusion functor.

1. $\mathrm{LH}(\mathcal{A})$ is an abelian category, and $I$ is fully
   faithful, finitely continuous, and exact.
1. The essential image of $I$ is closed under extensions and under
   subobjects in $\mathrm{LH}(\mathcal{A})$.
1. Every object $M$ of $\mathrm{LH}(\mathcal{A})$ has a presentation by a
   short exact sequence $0\to A_0\to\hat A\to M\to0$ of
   $\mathrm{LH}(\mathcal{A})$ in which $A_0\to\hat A$ is a morphism of
   $\mathcal{A}$, and $M$ is isomorphic to an object of $\mathcal{A}$ if and
   only if $A_0\to\hat A$ is a strict monomorphism of $\mathcal{A}$.
1. $I$ has a left adjoint $U$ with $U\circ I$ isomorphic to the identity,
   so that $\mathcal{A}$ is a reflective subcategory of $\mathrm{LH}(\mathcal{A})$.
1. For every abelian category $\mathcal{M}$, composition with $I$ is an equivalence from the
   category of right exact functors $\mathrm{LH}(\mathcal{A})\to\mathcal{M}$ to that of
   right exact functors $\mathcal{A}\to\mathcal{M}$, and it restricts to an equivalence
   between the finitely continuous exact functors on both sides.
1. If $\mathcal{B}$ is an abelian category and
   $J\colon\mathcal{A}\to\mathcal{B}$ is a fully faithful functor whose
   essential image is closed under subobjects, and every object of
   $\mathcal{B}$ is the target of an epimorphism from an object $J(A)$, then $J$
   extends to an equivalence of categories
   $\mathrm{LH}(\mathcal{A})\to\mathcal{B}$.
1. If $\mathcal{A}$ has countable limits, so does $\mathrm{LH}(\mathcal{A})$,
   and $I$ preserves them.
1. $I$ induces an equivalence of derived categories
   $D(\mathcal{A})\to D(\mathrm{LH}(\mathcal{A}))$.

:::

:::{prf:remark}
:label: rem-left-heart-abelian

If $\mathcal{A}$ is abelian, then $I$ is an equivalence: item (6) of
{prf:ref}`thm-left-heart`, applied to the identity functor of
$\mathcal{A}$, extends it to an equivalence
$\mathrm{LH}(\mathcal{A})\to\mathcal{A}$ whose composite with $I$ is
isomorphic to the identity. In general the objects of $\mathrm{LH}(\mathcal{A})$
are formal quotients of objects of $\mathcal{A}$, as item (3) shows; the left
heart can also be described as a category of formal quotients. For the category of abelian Polish groups,
the left heart is the category of abelian groups with a Polish cover
({prf:ref}`thm-left-heart-pab`).
:::

% history

Raikov {cite:p}`Raikov1969` described a class of additive categories that contains the abelian
ones and keeps the properties of these that are used in homological algebra. Topological abelian
groups, locally convex spaces, Banach spaces, and filtered modules were the examples. Raikov
called these categories semiabelian. Rump (pp. 171–172 of {cite}`Rump2001`) showed that they are
the categories of {prf:ref}`def-quasi-abelian-category`, which Rump called almost abelian. The
name quasi-abelian and the axioms by strict morphisms are due to Schneiders
{cite:p}`Schneiders1999`, who wanted a cohomology theory for sheaves of filtered modules and of
locally convex spaces. Yoneda had used the same name for another notion, recalled in
[](#sec-exact-categories).

Later semi-abelian became the name of the weaker condition mentioned in
{prf:ref}`rem-abelian-quasi-abelian`. That the two conditions agree was known as the conjecture
of Raikov, and Rump {cite:p}`Rump2008` refuted it with a counterexample built from a tilted
algebra. Hoffmann and Spitzweck {cite:p}`HoffmannSpitzweck2007` proved that the Hausdorff
abelian groups and the locally compact abelian groups form quasi-abelian categories.

For the category of Banach spaces the left heart occurs already in the work of Waelbroeck
{cite:p}`Waelbroeck1972` on quotients, before Beilinson, Bernstein, and Deligne
{cite:p}`BeilinsonBernsteinDeligne1982` introduced truncation structures on triangulated
categories and their hearts, and noted that these give back the construction of Waelbroeck
(Section 1 of {cite}`HenrardKvammeVanRoosmalenWegner2023`). Schneiders (Section 1.2 of
{cite}`Schneiders1999`) defined the left heart of every quasi-abelian category and proved most
of {prf:ref}`thm-left-heart`, with the first statement of item (5). The left abelian cover of
Rump {cite:p}`Rump2001` and the right abelian envelope of Bodzenta and Bondal
{cite:p}`BodzentaBondal2024` are defined for wider classes of categories and agree with it here.

The text follows the formulations of Lupini {cite:p}`Lupini2024Heart` and of Casarosa, Codenotti,
and Lupini {cite:p}`CasarosaCodenottiLupini2026`, who apply these notions to topological groups.
The meaning of left and right exact in {prf:ref}`def-exact-functors` is that of Lupini (Section
2.3 of {cite}`Lupini2024Heart`), where it is stated for functors to an abelian category and
used, as here, between quasi-abelian categories; Schneiders distinguishes several classes of
left exact functors. The thick subcategories are those of {cite}`CasarosaCodenottiLupini2026`.
The definition of a quasi-abelian category by kernels and cokernels, its exact structure and the
projective and injective objects follow Bühler {cite:p}`Buhler2010`, and the comparison with
functors between abelian categories follows Borceux {cite:p}`Borceux1994Vol2`.
