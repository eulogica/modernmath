(sec-quasi-abelian-categories)=
# Additive and quasi-abelian categories

The abelian topological groups and the continuous homomorphisms form an
additive category, but not an abelian one: a continuous injective homomorphism
with dense image, such as the inclusion of the discrete group $\mathbb{Q}$ in
$\mathbb{R}$, is both a monomorphism and an epimorphism without being an
isomorphism ({prf:ref}`ex-rationals-in-reals`). The categories of
Hausdorff, of locally compact and of Polish abelian groups are quasi-abelian,
and a quasi-abelian category has a canonical completion to an abelian
category, its left heart. This entry recalls these notions of category theory
as they are used for topological groups in {cite}`Lupini2024Heart` and
{cite}`CasarosaCodenottiLupini2026`, with Bühler's survey {cite}`Buhler2010`
for exact structures. They belong to the part Category theory, which has no
entries yet, and are stated here briefly, with descriptive labels.

:::{prf:definition} Additive category
:label: def-additive-category

A category is *preadditive* if each of its sets of morphisms
$\mathrm{Hom}(A,B)$ is an abelian group and composition is bilinear. In a
preadditive category, binary products and binary coproducts coincide and are
called *biproducts*, and an object is initial if and only if it is
terminal, in which case it is a *zero object*. An *additive category*
is a preadditive category with a zero object $0$ in which every pair of objects
$A,B$ has a biproduct $A\oplus B$. A functor $F$ between additive categories is
*additive* if $F(f_0+f_1)=F(f_0)+F(f_1)$ for all morphisms
$f_0,f_1\colon A\to B$, equivalently if it preserves biproducts of pairs of
objects (Section 2.1 of {cite}`Lupini2024Heart`; Section 2.1 of {cite}`CasarosaCodenottiLupini2026`).
:::

:::{prf:definition} Quasi-abelian category
:label: def-quasi-abelian-category

An additive category $\mathcal{A}$ is *quasi-abelian* if every morphism
has a kernel and a cokernel, the class of kernels is stable under push-out
along arbitrary morphisms, and the class of cokernels is stable under
pull-back along arbitrary morphisms (Definition 4.1 of {cite}`Buhler2010`; Section 2.2 of {cite}`Lupini2024Heart`); Rump calls such categories almost
abelian (Section 2.2 of {cite}`Lupini2024Heart`). The opposite of a quasi-abelian
category is quasi-abelian (Remark 4.2 of {cite}`Buhler2010`). A
*kernel–cokernel pair* is a pair $(f,g)$ of morphisms
$A\xrightarrow{f}B\xrightarrow{g}C$ such that $f$ is a kernel of $g$ and $g$ is
a cokernel of $f$; in a quasi-abelian category the class of all
kernel–cokernel pairs is an exact structure in the sense of Quillen
(Definition 2.1 and Proposition 4.4 of {cite}`Buhler2010`), and its members are
the *short exact sequences* $0\to A\to B\to C\to0$ of $\mathcal{A}$
(Section 2.3 of {cite}`Lupini2024Heart`; Section 2.6 of {cite}`CasarosaCodenottiLupini2026`).
:::

:::{prf:definition} Strict morphism
:label: def-strict-morphism

Let $f\colon A\to B$ be a morphism of a quasi-abelian category. Its
*image* is the subobject $\mathrm{im}(f)=\ker(\mathrm{coker}(f))$ of $B$
and its *coimage* is the quotient $\mathrm{coim}(f)=\mathrm{coker}(\ker(f))$
of $A$. There is a unique morphism $\bar f\colon\mathrm{coim}(f)\to\mathrm{im}(f)$
whose composite with the morphisms $A\to\mathrm{coim}(f)$ and
$\mathrm{im}(f)\to B$ is $f$, and $\bar f$ is monic and epic. The morphism $f$
is *strict* if $\bar f$ is an isomorphism
(Section 2.2 of {cite}`Lupini2024Heart`; Proposition 4.8 of {cite}`Buhler2010`).
:::

:::{prf:proposition}
:label: prop-quasi-abelian-properties

In a quasi-abelian category:

1. a morphism is a kernel if and only if it is monic and strict, and a
   cokernel if and only if it is epic and strict;
1. a morphism $f$ is strict if and only if $f=me$ for a strict monomorphism
   $m$ and a strict epimorphism $e$;
1. composites of strict epimorphisms are strict, and so are composites of
   strict monomorphisms;
1. all finite limits and all finite colimits exist

(Section 2.2 of {cite}`Lupini2024Heart`).
:::

:::{prf:definition} Abelian category
:label: def-abelian-category

An *abelian category* is a quasi-abelian category in which every monic
morphism is a kernel and every epic morphism is a cokernel, or equivalently
every morphism is strict (Section 2.3 of {cite}`Lupini2024Heart`; Remark 4.7 of {cite}`Buhler2010`).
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
it is both (Section 2.3 of {cite}`Lupini2024Heart`). Such a functor is exact and
finitely continuous if and only if it is additive, exact and preserves
monomorphisms (Corollary 2.2 of {cite}`Lupini2024Heart`).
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
$B_0$ and $B_2$ in $\mathcal{B}$, also $A_1$ is in $\mathcal{B}$
(Definition 2.7 of {cite}`CasarosaCodenottiLupini2026`; Section 2.3 and Definition 6.15 of {cite}`Lupini2024Heart`). This is not the
notion of thick subcategory of a triangulated category
(Definition 2.7 of {cite}`CasarosaCodenottiLupini2026`).
:::

:::{prf:lemma}
:label: lem-thick-subcategory-criterion

Let $\mathcal{A}$ be a quasi-abelian category and $\mathcal{B}$ a strictly full
subcategory of $\mathcal{A}$ containing a zero object of $\mathcal{A}$. Then
$\mathcal{B}$ is thick if and only if it is closed under extensions, and the
kernel and the cokernel in $\mathcal{A}$ of every morphism of $\mathcal{B}$ are
in $\mathcal{B}$ (Lemma 2.8 of {cite}`CasarosaCodenottiLupini2026`).
:::

:::{prf:definition} Projective and injective objects
:label: def-projective-injective

Let $\mathcal{A}$ be a quasi-abelian category with its short exact sequences.
An object $P$ is *projective* if the functor $\mathrm{Hom}(P,-)$ to
abelian groups is exact, and an object $I$ is *injective* if
$\mathrm{Hom}(-,I)$ is exact (Definition 11.1 of {cite}`Buhler2010`). Equivalently,
$P$ is projective if and only if every cokernel with target $P$ has a right
inverse (Proposition 11.3 of {cite}`Buhler2010`), and dually for injective objects
(Remark 11.2 of {cite}`Buhler2010`). The category $\mathcal{A}$ has *enough
projectives* if every object is the target of a cokernel whose source is
projective, and *enough injectives* if every object is the source of a
kernel whose target is injective (Definition 11.9 of {cite}`Buhler2010`; Section 2.15 of {cite}`CasarosaCodenottiLupini2026`). The *homological
dimension* of $\mathcal{A}$ is the least $d$ such that the groups
$\mathrm{Ext}^n(A,B)$ computed in the derived category of $\mathcal{A}$
vanish for all objects $A,B$ and all $n>d$, if there is one
(Section 2.15 of {cite}`CasarosaCodenottiLupini2026`).
:::

:::{prf:definition} Left heart
:label: def-left-heart

Let $\mathcal{A}$ be a quasi-abelian category and $D(\mathcal{A})$ its derived
category. The *left heart* $\mathrm{LH}(\mathcal{A})$ of $\mathcal{A}$
is the heart of $D(\mathcal{A})$ for its canonical left truncation structure;
concretely, it is the full subcategory of $D(\mathcal{A})$ of the complexes
$A$ with $A^n=0$ for $n\notin\{-1,0\}$ whose differential $A^{-1}\to A^0$ is
monic, and $\mathcal{A}$ is identified with the complexes concentrated in
degree $0$ (Section 2.18 of {cite}`CasarosaCodenottiLupini2026`; Section 1 of {cite}`Lupini2024Heart`), following Schneiders. The same category
appears, under other names, as the left abelian cover of Rump and the right
abelian envelope of Bodzenta and Bondal (Section 2.3 of {cite}`Lupini2024Heart`).
:::

:::{prf:theorem}
:label: thm-left-heart

Let $\mathcal{A}$ be a quasi-abelian category and
$I\colon\mathcal{A}\to\mathrm{LH}(\mathcal{A})$ the inclusion functor.

1. $\mathrm{LH}(\mathcal{A})$ is an abelian category, and $I$ is fully
   faithful, finitely continuous and exact (Proposition 2.3 of {cite}`Lupini2024Heart`; Section 2.18 of {cite}`CasarosaCodenottiLupini2026`).
1. The essential image of $I$ is closed under extensions and under
   subobjects in $\mathrm{LH}(\mathcal{A})$ (Proposition 2.3 of {cite}`Lupini2024Heart`).
1. Every object $M$ of $\mathrm{LH}(\mathcal{A})$ has a presentation by a
   short exact sequence $0\to A_0\to\hat A\to M\to0$ of
   $\mathrm{LH}(\mathcal{A})$ in which $A_0\to\hat A$ is a morphism of
   $\mathcal{A}$, and $M$ is isomorphic to an object of $\mathcal{A}$ if and
   only if $A_0\to\hat A$ is a strict monomorphism of $\mathcal{A}$
   (Proposition 2.3 of {cite}`Lupini2024Heart`).
1. $I$ has a left adjoint $U$ with $U\circ I$ isomorphic to the identity,
   so that $\mathcal{A}$ is a reflective subcategory of $\mathrm{LH}(\mathcal{A})$
   (Proposition 2.3 of {cite}`Lupini2024Heart`).
1. For every abelian category $\mathcal{M}$, composition with $I$ is an
   equivalence from the category of right exact functors
   $\mathrm{LH}(\mathcal{A})\to\mathcal{M}$ to that of right exact functors
   $\mathcal{A}\to\mathcal{M}$, and it restricts to an equivalence between the
   finitely continuous exact functors on both sides
   (Proposition 2.3 of {cite}`Lupini2024Heart`).
1. If $\mathcal{B}$ is an abelian category and
   $J\colon\mathcal{A}\to\mathcal{B}$ is a fully faithful functor whose
   essential image is closed under subobjects, and every object of
   $\mathcal{B}$ is the target of an epimorphism from an object $J(A)$, then $J$
   extends to an equivalence of categories
   $\mathrm{LH}(\mathcal{A})\to\mathcal{B}$ (Proposition 2.3 of {cite}`Lupini2024Heart`).
1. If $\mathcal{A}$ has countable limits, so does $\mathrm{LH}(\mathcal{A})$,
   and $I$ preserves them (Proposition 6.1 of {cite}`Lupini2024Heart`).
1. $I$ induces an equivalence of derived categories
   $D(\mathcal{A})\to D(\mathrm{LH}(\mathcal{A}))$
   (Section 2.18 of {cite}`CasarosaCodenottiLupini2026`).

Lupini collects items (1) to (6) from Schneiders's memoir on quasi-abelian
categories, and Casarosa, Codenotti and Lupini record item (8) from it.
:::

:::{prf:remark}
:label: rem-left-heart-abelian

If $\mathcal{A}$ is abelian, then $I$ is an equivalence: item (6) of
{prf:ref}`thm-left-heart`, applied to the identity functor of
$\mathcal{A}$, extends it to an equivalence
$\mathrm{LH}(\mathcal{A})\to\mathcal{A}$ whose composite with $I$ is
isomorphic to the identity. In general the objects of $\mathrm{LH}(\mathcal{A})$
are formal quotients of objects of $\mathcal{A}$, as item (3) shows; the left
heart is also described in the literature as a category of formal quotients
(Section 1 of {cite}`Lupini2024Heart`).
:::
