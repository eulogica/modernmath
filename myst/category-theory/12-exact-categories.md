(sec-exact-categories)=
# Exact categories

Many additive categories that are not abelian still have a good notion of
short exact sequence: an extension-closed full subcategory of an abelian
category, such as the finitely generated projective modules over a ring, or
the Banach spaces with the sequences that are exact as sequences of vector
spaces and have closed image. Quillen axiomatised such classes of sequences
in his work on higher algebraic $K$-theory; an exact category in his sense is
an additive category with such a class. This is a different notion from the
exact categories of Barr in [](#sec-regular-categories), which are
defined without additivity; an additive category is exact in the sense of
Barr if and only if it is abelian (Section 1 of {cite}`Buhler2010`).

:::{prf:definition} Exact structure
:label: def-exact-structure

Let $\mathcal{A}$ be an additive category. A *kernel–cokernel pair* is a
pair of composable morphisms $A'\xrightarrow{i}A\xrightarrow{p}A''$ such that
$i$ is a kernel of $p$ and $p$ is a cokernel of $i$. Given a class
$\mathcal{E}$ of kernel–cokernel pairs, an *admissible monic* is a
morphism $i$ such that $(i,p)\in\mathcal{E}$ for some $p$, and an
*admissible epic* is defined dually. An *exact structure* on
$\mathcal{A}$ is a class $\mathcal{E}$ of kernel–cokernel pairs, closed under
isomorphisms, such that the identities are admissible monics and admissible
epics, the admissible monics and the admissible epics are each closed under
composition, the pushout of an admissible monic along any morphism exists and
is an admissible monic, and the pullback of an admissible epic along any
morphism exists and is an admissible epic. An *exact category* is an
additive category with an exact structure, whose members are its *short
exact sequences* (Definition 2.1 of {cite}`Buhler2010`). The notion is self-dual
(Remark 2.2 of {cite}`Buhler2010`).
:::

:::{prf:remark} Quillen's axioms
:label: rem-quillen-axioms

Quillen starts from an additive category embedded as a full subcategory of an
abelian category and closed under extensions, with the sequences that are
exact in the abelian category, and takes three of their properties as the
axioms of an exact category (§2, p. 99 of {cite}`Quillen1973`). Bühler shows that
his axioms are equivalent to Quillen's: Quillen's first axiom, that split
exact sequences are exact, follows from them, and the third, which Thomason
called the obscure axiom, is a consequence of the others, as Yoneda and later
Keller observed; Keller also showed that the axioms in
{prf:ref}`def-exact-structure` are redundant
(Remarks 2.4, 2.8 and 2.17 and Proposition 2.16 of {cite}`Buhler2010`).
:::

:::{prf:proposition}
:label: prop-exact-structure-properties

In an exact category:

1. isomorphisms are admissible monics and admissible epics, and the split
   sequences $A\to A\oplus B\to B$ are short exact
   (Remark 2.3 and Lemma 2.7 of {cite}`Buhler2010`);
1. the direct sum of two short exact sequences is a short exact
   sequence (Proposition 2.9 of {cite}`Buhler2010`);
1. a commutative square with horizontal arrows admissible monics
   $i\colon A\to B$ and $i'\colon A'\to B'$ and vertical arrows
   $f\colon A\to A'$ and $f'\colon B\to B'$ is a pushout if and only if the
   sequence $A\to B\oplus A'\to B'$ whose morphisms have components $i,-f$ and
   $f',i'$ is short exact, and then the square is also a pullback
   (Proposition 2.12 of {cite}`Buhler2010`);
1. if $i$ has a cokernel and $ji$ is an admissible monic for some $j$, then
   $i$ is an admissible monic (Proposition 2.16 of {cite}`Buhler2010`);
1. (the five lemma) if two short exact sequences are related by a
   morphism whose outer components are isomorphisms, then its middle
   component is an isomorphism (Corollary 3.2 of {cite}`Buhler2010`).

:::

:::{prf:example}
:label: ex-exact-categories

1. Every additive category is exact with respect to the split exact
   sequences, the smallest exact structure; for it, every object is
   projective and injective (Section 13.1 of {cite}`Buhler2010`).
1. An abelian category is exact with respect to all its short exact
   sequences, and more generally a quasi-abelian category is exact with
   respect to all its kernel–cokernel pairs
   ({prf:ref}`def-quasi-abelian-category`)
   (Section 13.2 of {cite}`Buhler2010`).
1. A full subcategory of an exact category that is closed under
   extensions is exact with respect to the sequences that are exact in the
   ambient category (Section 13.3 of {cite}`Buhler2010`); for example, the
   categories of projective or of injective objects of an exact category, with
   the split exact structure (Example 13.5 of {cite}`Buhler2010`).
1. The categories of Banach spaces, of Fréchet spaces and of abelian
   Polish groups, with the continuous linear maps or homomorphisms, are
   quasi-abelian, hence exact, by the open mapping theorem
   (Examples 13.1–13.3 of {cite}`Buhler2010`); for topological groups, see
   [](#sec-categories-abelian-groups).

:::

:::{prf:definition} Exact functor
:label: def-exact-functor-exact-categories

An additive functor $F\colon(\mathcal{A},\mathcal{E})\to(\mathcal{A}',
\mathcal{E}')$ between exact categories is *exact* if it sends
$\mathcal{E}$ into $\mathcal{E}'$, and it *reflects exactness* if a pair
of composable morphisms whose image is in $\mathcal{E}'$ is in $\mathcal{E}$
(Definition 5.1 of {cite}`Buhler2010`). An exact functor preserves pushouts along
admissible monics and pullbacks along admissible epics
(Proposition 5.2 of {cite}`Buhler2010`).
:::

:::{prf:theorem} Embedding theorem
:label: thm-exact-embedding

Let $(\mathcal{A},\mathcal{E})$ be a small exact category. There are an abelian
category $\mathcal{B}$ and a fully faithful exact functor
$\mathcal{A}\to\mathcal{B}$ that reflects exactness and whose image is closed
under extensions; one may take for $\mathcal{B}$ the category of left exact
functors $\mathcal{A}^{\mathrm{op}}\to\mathbf{Ab}$ and for the functor the
Yoneda embedding $A\mapsto\mathrm{Hom}_{\mathcal{A}}(-,A)$. Bühler states this
theorem after Thomason (Theorem A.1 of {cite}`Buhler2010`). So the small exact
categories are, up to equivalence, the extension-closed full subcategories
of abelian categories, with the induced exact structures
(Example 13.4 of {cite}`Buhler2010`).
:::
