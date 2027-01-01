(sec-abelian-categories)=
# Additive and abelian categories

In an additive category the morphisms between two objects form an abelian group, composition is
bilinear, and finite products and coproducts coincide. Abelian categories are the additive
categories with kernels and cokernels in which every morphism induces an isomorphism from its
coimage to its image; in them the usual diagram lemmas of homological algebra hold, and every
small abelian category embeds fully and exactly in a category of modules. Modules over a ring
and sheaves of abelian groups form abelian categories; Hausdorff topological groups do not.

:::{prf:definition} Additive category
:label: def-additive-category

A category is *preadditive* if each of its sets of morphisms
$\mathrm{Hom}(A,B)$ is an abelian group and composition is bilinear. In a preadditive category, an
object is initial if and only if it is terminal, in which case it is a
*zero object*, and its zero morphisms are the neutral elements of the
groups $\mathrm{Hom}(A,B)$; and a product of two objects $A,B$ exists if and
only if their coproduct exists, both being given by an object $A\oplus B$ with
morphisms $p_A,p_B$ out of it and $s_A,s_B$ into it such that $p_As_A=1_A$,
$p_Bs_B=1_B$, $p_As_B=0$, $p_Bs_A=0$, and $s_Ap_A+s_Bp_B=1_{A\oplus B}$, a
*biproduct*. An *additive category* is a
preadditive category with a zero object $0$ in which every pair of objects
$A,B$ has a biproduct $A\oplus B$.
A functor $F$ between preadditive categories is *additive* if
$F(f_0+f_1)=F(f_0)+F(f_1)$ for all morphisms $f_0,f_1\colon A\to B$; between
additive categories this holds if and only if $F$ preserves biproducts of
pairs of objects, if and only if it preserves finite products.
:::

:::{prf:proposition}
:label: prop-additive-structure-unique

On a category, any two additive structures are equal. Let $C$ be an object,
$C\oplus C$ a product of $C$ with itself, with projections $p_1,p_2$, and
$\Delta_C\colon C\to C\oplus C$ the diagonal. For each additive structure,
$p_1-p_2$ is a cokernel of $\Delta_C$, and the difference of two morphisms
$a,b\colon A\to C$ is the composite of $(a,b)\colon A\to C\oplus C$ with
$p_1-p_2$; so any two additive structures on a category
are isomorphic. They
are in fact equal: two cokernels of $\Delta_C$ with codomain $C$ differ by an
automorphism $\phi$ of $C$, so the differences $a-_1b$ and $a-_2b$ for two
additive structures satisfy $a-_2b=\phi(a-_1b)$; taking for $b$ the zero morphism, which is the
neutral element for both ({prf:ref}`def-additive-category`), gives
$a=\phi a$, so $\phi=1_C$, and the two structures have the same difference,
hence the same sum $a+b=a-(0-b)$. Thus being additive is a property
of a category rather than a structure on it. The notion is self-dual.
:::

:::{prf:definition} Abelian category
:label: def-abelian-category

For a morphism $f\colon A\to B$ of an additive category with kernels and
cokernels, the *image* $\mathrm{im}(f)$ is the kernel of the cokernel of
$f$ and the *coimage* $\mathrm{coim}(f)$ is the cokernel of the kernel of
$f$; there is a canonical morphism $\bar f\colon\mathrm{coim}(f)\to\mathrm{im}(f)$
whose composite with $A\to\mathrm{coim}(f)$ and with $\mathrm{im}(f)\to B$ is
$f$. An *abelian category* is an
additive category in which every morphism has a kernel and a cokernel and
every canonical morphism $\bar f$ is an isomorphism; these two conditions are the axioms AB 1) and AB 2).
Equivalently, an abelian category is a category with a zero object, binary
products and coproducts, and kernels and cokernels, in which every
monomorphism is a kernel and every epimorphism is a cokernel. In quasi-abelian terms
([](#sec-quasi-abelian-categories)), an abelian category is a
quasi-abelian category in which every morphism is strict
(compare {prf:ref}`rem-abelian-quasi-abelian`).
:::

:::{prf:theorem}
:label: thm-abelian-properties

Let $\mathcal{A}$ be an abelian category.

1. The opposite category $\mathcal{A}^{\mathrm{op}}$ is abelian.
1. $\mathcal{A}$ is finitely complete and finitely cocomplete.
1. A morphism of $\mathcal{A}$ is an isomorphism if and only if it is a
   monomorphism and an epimorphism;
   it is a monomorphism if and only if its kernel is $0$.
1. Every morphism $f$ factors, uniquely up to isomorphism, as $f=ip$ with
   $i$ a monomorphism and $p$ an epimorphism, and then $i$ is the kernel of the
   cokernel of $f$ and $p$ the cokernel of its kernel; every monomorphism is
   the kernel of its cokernel and every epimorphism the cokernel of its kernel.
1. A pushout of a monomorphism is a monomorphism, and the pushout square
   is also a pullback.

:::

:::{prf:example}
:label: ex-abelian-categories

1. For a ring $R$, the categories of left and of right $R$-modules are
   abelian, and so is $\mathbf{Ab}$.
1. If $\mathcal{A}$ is abelian and $\mathcal{J}$ is small, the functor
   category $\mathcal{A}^{\mathcal{J}}$ is abelian; in particular, presheaves of
   modules on a small category form an abelian category. Sheaves of abelian groups on a
   space, and sheaves of modules on a site, also form abelian categories
   ({prf:ref}`thm-sheaves-abelian` and {prf:ref}`thm-abelian-sheaves-site`).
1.  The Hausdorff topological modules over a
   topological ring, with the continuous homomorphisms, form an additive
   category in which every morphism has a kernel and a cokernel and the
   canonical morphisms $\bar f$ are bijective but need not be isomorphisms; so
   this category is not abelian. For
   abelian topological groups, the inclusion of the discrete group
   $\mathbb{Q}$ in $\mathbb{R}$ is monic and epic but not an isomorphism
   ({prf:ref}`ex-rationals-in-reals`); these categories are quasi-abelian
   ([](#sec-categories-abelian-groups)).

:::

:::{prf:definition} Exact sequences
:label: def-exact-sequence

In an abelian category, a composable pair $A\xrightarrow{f}B\xrightarrow{g}C$
is *exact* if the image of $f$ is the kernel of $g$, and a sequence of
morphisms is exact if each consecutive pair is exact; a *short exact
sequence* is an exact sequence $0\to A\to B\to C\to0$. Thus
$0\to A\xrightarrow{f}B$ is exact if and only if $f$ is a monomorphism, and a
sequence $0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$ is short exact if and
only if $f$ is a kernel of $g$ and $g$ a cokernel of $f$. A short exact sequence
*splits* if $g$ has a right inverse, equivalently if $f$ has a left
inverse, equivalently if $B\cong A\oplus C$ compatibly with $f$ and $g$.
:::

:::{prf:theorem} Diagram lemmas
:label: thm-diagram-lemmas

In an abelian category the five lemma, the short five lemma, the nine lemma,
the Noether isomorphism theorems, and the snake lemma hold. They can be proved with
pseudo-elements, morphisms into an object used in place of its elements.
:::

[](#sec-snake-lemma) states the five lemma, the snake lemma, and the nine lemma in full, and proves
them.

:::{prf:definition} Exact functors between abelian categories
:label: def-exact-functor-abelian

An additive functor $F$ between abelian categories is *left exact* if it
preserves exact sequences of the form $0\to A\to B\to C$, *right exact*
if it preserves exact sequences $A\to B\to C\to0$, and *exact* if it
preserves short exact sequences. It is left exact if and only if it preserves
finite limits, right exact if and only if it preserves finite colimits, and
exact if and only if it preserves both, which holds if and only if it
preserves all exact sequences. So these notions agree with those of
{prf:ref}`def-preserve-reflect-create`. Every representable functor
$\mathrm{Hom}(A,-)$ is left exact.
:::

:::{prf:corollary}
:label: cor-adjoints-abelian

An adjoint functor between abelian categories is additive; a left adjoint is
right exact and a right adjoint is left exact.
:::

:::{prf:theorem} Freyd–Mitchell embedding theorem
:label: thm-freyd-mitchell

Every small abelian category has a full, faithful, and exact embedding in the
category of modules over some ring. It allows diagram lemmas in a small abelian
category to be proved by chasing elements of modules.
:::

:::{prf:proof}
Let $\mathcal C$ be a small abelian category. The category
$\mathcal A=\mathrm{Ind}(\mathcal C^{\mathrm{op}})$ is a Grothendieck category, and the functor
$\mathcal C^{\mathrm{op}}\to\mathcal A$ is full, faithful, and exact by
{prf:ref}`thm-ind-objects-of-an-abelian-category`. So $\mathcal C\to\mathcal A^{\mathrm{op}}$ is
full, faithful, and exact as well. Let $S$ be the set of the images of the objects of $\mathcal C$.
By {prf:ref}`thm-embedding-into-modules` there are a ring $R$ and an exact and faithful functor
$H\colon\mathcal A^{\mathrm{op}}\to\mathrm{Mod}(R)$ that is bijective on the morphisms of
$\mathcal A^{\mathrm{op}}$ that start in an object of $S$. The composite
$\mathcal C\to\mathcal A^{\mathrm{op}}\to\mathrm{Mod}(R)$ is full, faithful, and exact.
:::

:::{prf:definition} Grothendieck's axioms
:label: def-grothendieck-axioms

For an abelian category $\mathcal{A}$, Grothendieck's axiom AB 3) asks that
every family of objects have a direct sum (a coproduct); AB 4) asks moreover
that direct sums of monomorphisms be monomorphisms; and AB 5) asks, besides
AB 3), that for every increasing filtered family $(A_i)$ of subobjects of an
object $A$ and every subobject $B$ of $A$, the sum of the $A_i\cap B$ be the
intersection of $B$ with the sum of the $A_i$. The axioms AB 3*), AB 4*) and
AB 5*) are the dual ones. A family $(U_i)$ of objects is a family of
*generators* if, for every object $A$ and every subobject $B\neq A$, some
morphism $U_i\to A$ does not factor through $B$, and an object $U$ is a
*generator* if $\{U\}$ is such a family. An abelian category is a *Grothendieck category* if it has a
generator and small colimits, and small filtered colimits in it are exact; the categories of modules
over a ring are examples.
:::

:::{prf:example}
:label: ex-grothendieck-axioms

The category of modules over a ring satisfies AB 6) (a strengthening of
AB 5)), AB 3*) and AB 4*), but not AB 5*); its opposite, which by Pontryagin
duality is the category of compact abelian groups when the ring is
$\mathbb{Z}$, satisfies the dual axioms, so AB 5) does not follow from AB 4).
The category of sheaves of abelian groups on a topological space satisfies
AB 5) and AB 3*) but not AB 4*), because a product of epimorphisms of sheaves
need not be an epimorphism; and an abelian category satisfying both AB 5) and
AB 5*) has only zero objects.
:::

:::{prf:theorem} Existence of injective objects
:label: thm-grothendieck-injectives

An object $M$ of an abelian category is *injective* if the functor
$\mathrm{Hom}(-,M)$, which is always left exact, is exact. In an abelian
category that satisfies AB 5) and has a generator, every object is a
subobject of an injective object. In the same way,
every Grothendieck category has enough injectives.
:::

% history

Mac Lane ({cite}`MacLane1948`; {cite}`MacLane1950`) looked for axioms on a category under which
theorems on abelian groups hold together with their duals, after a question about the possible
values of homology theories (Notes to Chapter VIII of {cite}`MacLane1998`). Buchsbaum
{cite:p}`Buchsbaum1955` gave a workable system of axioms, showed that the homological algebra of
modules carries over, and proved the usual diagram lemmas from the axioms. These categories were
called exact there. Grothendieck {cite:p}`Grothendieck1957` introduced them separately (p. 17 of
{cite}`KashiwaraSchapira1990`), stated that the two papers overlap only in the section on the
definition, and developed the theory to unite the cohomology of sheaves with the derived
functors of functors of modules. Riehl (p. 223 of {cite}`Riehl2016`) also credits Buchsbaum with
the notion and Grothendieck with its development, and gives as the aim a uniform treatment of
the coefficients of the cohomology theories of the time. The definition by kernels, cokernels,
and the comparison of coimage and image, which {prf:ref}`def-abelian-category` follows, is the
one given there, by the axioms AB 1) and AB 2). The name abelian, which goes back to Mac Lane,
prevailed (Appendix of {cite}`Freyd1964`). Heller {cite:p}`Heller1958` used it for a wider class
of categories.

Grothendieck also introduced the axioms AB 3) to AB 6) and generators, with the examples and
counterexamples of {prf:ref}`ex-grothendieck-axioms`, and noted that Hausdorff topological
modules do not form an abelian category (§§1.4, 1.5, and 1.9 of {cite}`Grothendieck1957`). The
proof there of {prf:ref}`thm-grothendieck-injectives` extends an argument of Baer
{cite:p}`Baer1940`, who had embedded every abelian group with a ring of operators in one that is
a direct summand of every group containing it (Appendix of {cite}`Freyd1964`). The name
Grothendieck category came later; Kashiwara and Schapira {cite:p}`KashiwaraSchapira2006`
attribute to Grothendieck the theorem that such a category has enough injectives.

Exact embeddings of small abelian categories in the category of abelian groups were obtained
about 1960 by Freyd, Heron, and Lubkin, by different proofs ({cite}`Lubkin1960`; Introduction and
Appendix of {cite}`Freyd1964`). Mitchell {cite:p}`Mitchell1964` proved that a full, exact
embedding in a category of modules exists, which is {prf:ref}`thm-freyd-mitchell`, and observed
that statements on the existence of morphisms can then be transferred as well. The book of Freyd
{cite:p}`Freyd1964` ends with this theorem and credits it to Mitchell.

That the addition of morphisms is determined by the other axioms was observed by Freyd, who
found the idea already in Mac Lane (Appendix of {cite}`Freyd1964`). For
{prf:ref}`prop-additive-structure-unique` the text follows Borceux (Proposition 1.2.7 of
{cite}`Borceux1994Vol2`), where two additive structures are shown to be isomorphic. The rest
also follows mainly Chapter 1 of that book {cite:p}`Borceux1994Vol2`, with pseudo-elements for
the diagram lemmas. The book of Riehl {cite:p}`Riehl2016` is used for adjoint functors and for
the name of the embedding theorem, and the terms for additive categories agree with those of
Schneiders {cite:p}`Schneiders1999`, Lupini {cite:p}`Lupini2024Heart`, and Casarosa, Codenotti,
and Lupini {cite:p}`CasarosaCodenottiLupini2026`.
