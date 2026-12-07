(sec-abelian-categories)=
# Additive and abelian categories

In an additive category the morphisms between two objects form an abelian
group, composition is bilinear, and finite products and coproducts coincide.
As Riehl recounts, abelian categories were introduced by Buchsbaum and
developed by Grothendieck (p. 223 of {cite}`Riehl2016`). They are the additive
categories with
kernels and cokernels in which every morphism induces an isomorphism from its
coimage to its image; in them the usual diagram lemmas of homological algebra
hold, and every small abelian category embeds fully and exactly in a category
of modules. Modules over a ring and sheaves of abelian groups form abelian
categories; Hausdorff topological groups do not.

:::{prf:definition} Additive category
:label: def-additive-category

A category is *preadditive* if each of its sets of morphisms
$\mathrm{Hom}(A,B)$ is an abelian group and composition is bilinear
(Definition 1.2.1 of {cite}`Borceux1994Vol2`). In a preadditive category, an
object is initial if and only if it is terminal, in which case it is a
*zero object*, and its zero morphisms are the neutral elements of the
groups $\mathrm{Hom}(A,B)$; and a product of two objects $A,B$ exists if and
only if their coproduct exists, both being given by an object $A\oplus B$ with
morphisms $p_A,p_B$ out of it and $s_A,s_B$ into it such that $p_As_A=1_A$,
$p_Bs_B=1_B$, $p_As_B=0$, $p_Bs_A=0$ and $s_Ap_A+s_Bp_B=1_{A\oplus B}$, a
*biproduct* (Propositions 1.2.3 and 1.2.4 and
Definition 1.2.5 of {cite}`Borceux1994Vol2`). An *additive category* is a
preadditive category with a zero object $0$ in which every pair of objects
$A,B$ has a biproduct $A\oplus B$ (Definition 1.2.6 of {cite}`Borceux1994Vol2`; Section 2.1 of {cite}`CasarosaCodenottiLupini2026`).
A functor $F$ between preadditive categories is *additive* if
$F(f_0+f_1)=F(f_0)+F(f_1)$ for all morphisms $f_0,f_1\colon A\to B$; between
additive categories this holds if and only if $F$ preserves biproducts of
pairs of objects, if and only if it preserves finite products
(Definition 1.3.1 and Proposition 1.3.4 of {cite}`Borceux1994Vol2`; Section 2.1 of {cite}`Lupini2024Heart`).
:::

:::{prf:proposition}
:label: prop-additive-structure-unique

On a category, any two additive structures are equal. Let $C$ be an object,
$C\oplus C$ a product of $C$ with itself, with projections $p_1,p_2$, and
$\Delta_C\colon C\to C\oplus C$ the diagonal. For each additive structure,
$p_1-p_2$ is a cokernel of $\Delta_C$, and the difference of two morphisms
$a,b\colon A\to C$ is the composite of $(a,b)\colon A\to C\oplus C$ with
$p_1-p_2$; Borceux concludes that any two additive structures on a category
are isomorphic (Proposition 1.2.7 and its proof of {cite}`Borceux1994Vol2`). They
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
$f$ (Definition 1.1.1 of {cite}`Schneiders1999`). An *abelian category* is an
additive category in which every morphism has a kernel and a cokernel and
every canonical morphism $\bar f$ is an isomorphism; this is Grothendieck's
definition, by his axioms AB 1) and AB 2) (§1.4, p. 127 of {cite}`Grothendieck1957`).
Equivalently, an abelian category is a category with a zero object, binary
products and coproducts, and kernels and cokernels, in which every
monomorphism is a kernel and every epimorphism is a cokernel
(Definition 1.4.1, Theorems 1.5.5 and 1.6.4 of {cite}`Borceux1994Vol2`; Definition E.5.1 of {cite}`Riehl2016`). In quasi-abelian terms
([](#sec-quasi-abelian-categories)), an abelian category is a
quasi-abelian category in which every morphism is strict
(compare {prf:ref}`rem-abelian-quasi-abelian`).
:::

:::{prf:theorem}
:label: thm-abelian-properties

Let $\mathcal{A}$ be an abelian category.

1. The opposite category $\mathcal{A}^{\mathrm{op}}$ is abelian
   (Proposition 1.4.2 of {cite}`Borceux1994Vol2`).
1. $\mathcal{A}$ is finitely complete and finitely cocomplete
   (Proposition 1.5.3 of {cite}`Borceux1994Vol2`).
1. A morphism of $\mathcal{A}$ is an isomorphism if and only if it is a
   monomorphism and an epimorphism (Proposition 1.5.1 of {cite}`Borceux1994Vol2`);
   it is a monomorphism if and only if its kernel is $0$
   (Proposition 1.5.4 of {cite}`Borceux1994Vol2`).
1. Every morphism $f$ factors, uniquely up to isomorphism, as $f=ip$ with
   $i$ a monomorphism and $p$ an epimorphism, and then $i$ is the kernel of the
   cokernel of $f$ and $p$ the cokernel of its kernel; every monomorphism is
   the kernel of its cokernel and every epimorphism the cokernel of its kernel
   (Theorem 1.5.5 and Proposition 1.5.7 of {cite}`Borceux1994Vol2`).
1. A pushout of a monomorphism is a monomorphism, and the pushout square
   is also a pullback (Proposition 1.7.6 of {cite}`Borceux1994Vol2`).

:::

:::{prf:example}
:label: ex-abelian-categories

1. For a ring $R$, the categories of left and of right $R$-modules are
   abelian, and so is $\mathbf{Ab}$ (Examples 1.4.6 of {cite}`Borceux1994Vol2`).
1. If $\mathcal{A}$ is abelian and $\mathcal{J}$ is small, the functor
   category $\mathcal{A}^{\mathcal{J}}$ is abelian
   (Proposition 1.4.4 of {cite}`Borceux1994Vol2`); in particular, presheaves of
   modules on a small category form an abelian category
   (Examples 1.4.6 of {cite}`Borceux1994Vol2`). Sheaves of abelian groups on a
   space, and sheaves of modules on a site, also form abelian categories
   ({prf:ref}`thm-sheaves-abelian` and {prf:ref}`thm-abelian-sheaves-site`).
1. Grothendieck observed that the Hausdorff topological modules over a
   topological ring, with the continuous homomorphisms, form an additive
   category in which every morphism has a kernel and a cokernel and the
   canonical morphisms $\bar f$ are bijective but need not be isomorphisms; so
   this category is not abelian (§1.4, p. 127 of {cite}`Grothendieck1957`). For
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
sequence* is an exact sequence $0\to A\to B\to C\to0$
(Definitions 1.8.1, 1.8.4 and 1.8.6 of {cite}`Borceux1994Vol2`). Thus
$0\to A\xrightarrow{f}B$ is exact if and only if $f$ is a monomorphism, and a
sequence $0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$ is short exact if and
only if $f$ is a kernel of $g$ and $g$ a cokernel of $f$
(Proposition 1.8.5 of {cite}`Borceux1994Vol2`). A short exact sequence
*splits* if $g$ has a right inverse, equivalently if $f$ has a left
inverse, equivalently if $B\cong A\oplus C$ compatibly with $f$ and $g$
(Proposition 1.8.7 and Definition 1.8.8 of {cite}`Borceux1994Vol2`).
:::

:::{prf:theorem} Diagram lemmas
:label: thm-diagram-lemmas

In an abelian category the five lemma, the short five lemma, the nine lemma,
the Noether isomorphism theorems and the snake lemma hold
(Lemmas 1.10.3–1.10.9 of {cite}`Borceux1994Vol2`). Borceux proves them with
pseudo-elements, morphisms into an object used in place of its elements
(Section 1.9 of {cite}`Borceux1994Vol2`).
:::

:::{prf:definition} Exact functors between abelian categories
:label: def-exact-functor-abelian

An additive functor $F$ between abelian categories is *left exact* if it
preserves exact sequences of the form $0\to A\to B\to C$, *right exact*
if it preserves exact sequences $A\to B\to C\to0$, and *exact* if it
preserves short exact sequences. It is left exact if and only if it preserves
finite limits, right exact if and only if it preserves finite colimits, and
exact if and only if it preserves both, which holds if and only if it
preserves all exact sequences (Definition 1.11.1 and Propositions 1.11.2
and 1.11.3 of {cite}`Borceux1994Vol2`). So these notions agree with those of
{prf:ref}`def-preserve-reflect-create`. Every representable functor
$\mathrm{Hom}(A,-)$ is left exact (§1.4 of {cite}`Grothendieck1957`).
:::

:::{prf:corollary}
:label: cor-adjoints-abelian

An adjoint functor between abelian categories is additive; a left adjoint is
right exact and a right adjoint is left exact (Corollary 4.5.11 of {cite}`Riehl2016`).
:::

:::{prf:theorem} Freyd–Mitchell embedding theorem
:label: thm-freyd-mitchell

Every small abelian category has a full, faithful and exact embedding in the
category of modules over some ring (Theorem 1.14.9 of {cite}`Borceux1994Vol2`).
Riehl calls this the Freyd–Mitchell embedding theorem
(Theorem E.5.2 of {cite}`Riehl2016`). It allows diagram lemmas in a small abelian
category to be proved by chasing elements of modules
(pp. xi and 86 of {cite}`Borceux1994Vol2`).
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
*generator* if $\{U\}$ is such a family
(§§1.5 and 1.9, pp. 128–129 and 134 of {cite}`Grothendieck1957`). Kashiwara and
Schapira call an abelian category a *Grothendieck category* if it has a
generator and small colimits, and small filtered colimits in it are exact
(Definition 8.3.24 of {cite}`KashiwaraSchapira2006`); the categories of modules
over a ring are examples (Examples 8.3.25 of {cite}`KashiwaraSchapira2006`).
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
AB 5*) has only zero objects (§1.5, p. 129 of {cite}`Grothendieck1957`).
:::

:::{prf:theorem} Grothendieck
:label: thm-grothendieck-injectives

An object $M$ of an abelian category is *injective* if the functor
$\mathrm{Hom}(-,M)$, which is always left exact, is exact. In an abelian
category that satisfies AB 5) and has a generator, every object is a
subobject of an injective object
(§1.10 and Théorème 1.10.1 of {cite}`Grothendieck1957`). In the same way,
every Grothendieck category has enough injectives, a result that Kashiwara
and Schapira attribute to Grothendieck
(Theorem 9.6.2 of {cite}`KashiwaraSchapira2006`).
:::
