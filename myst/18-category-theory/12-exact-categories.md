(sec-exact-categories)=
# Exact categories

Many additive categories that are not abelian still have a good notion of short exact sequence:
an extension-closed full subcategory of an abelian category, such as the finitely generated
projective modules over a ring, or the Banach spaces with the sequences that are exact as
sequences of vector spaces and have closed image. An exact structure on an additive category is
a class of short sequences that satisfies the axioms suggested by these examples, and an exact
category, or Quillen- exact category, is an additive category with such a class. This is a
different notion from the Barr- exact categories of [](#sec-regular-categories), which are
defined without additivity; an additive category is Barr-exact if and only if it is abelian.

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
exact sequences*. The notion is self-dual.
:::

:::{prf:remark} Quillen's axioms
:label: rem-quillen-axioms

Take an additive category embedded as a full subcategory of an
abelian category and closed under extensions, with the sequences that are
exact in the abelian category. Three properties of these
sequences form Quillen's axioms for an exact category, and they are equivalent to the axioms of
{prf:ref}`def-exact-structure`. The first of Quillen's axioms, that split
exact sequences are exact, follows from the axioms given here, and the third, the *obscure axiom*, is a consequence of the others. The axioms in
{prf:ref}`def-exact-structure` are themselves redundant.
:::

:::{prf:proposition}
:label: prop-exact-structure-properties

In an exact category:

1. isomorphisms are admissible monics and admissible epics, and the split
   sequences $A\to A\oplus B\to B$ are short exact;
1. the direct sum of two short exact sequences is a short exact
   sequence;
1. a commutative square with horizontal arrows admissible monics
   $i\colon A\to B$ and $i'\colon A'\to B'$ and vertical arrows
   $f\colon A\to A'$ and $f'\colon B\to B'$ is a pushout if and only if the
   sequence $A\to B\oplus A'\to B'$ whose morphisms have components $i,-f$ and
   $f',i'$ is short exact, and then the square is also a pullback;
1. if $i$ has a cokernel and $ji$ is an admissible monic for some $j$, then
   $i$ is an admissible monic;
1. (the five lemma) if two short exact sequences are related by a
   morphism whose outer components are isomorphisms, then its middle
   component is an isomorphism.

:::

:::{prf:example}
:label: ex-exact-categories

1. Every additive category is exact with respect to the split exact
   sequences, the smallest exact structure; for it, every object is
   projective and injective.
1. An abelian category is exact with respect to all its short exact
   sequences, and more generally a quasi-abelian category is exact with
   respect to all its kernel–cokernel pairs
   ({prf:ref}`def-quasi-abelian-category`).
1. A full subcategory of an exact category that is closed under
   extensions is exact with respect to the sequences that are exact in the
   ambient category; for example, the
   categories of projective or of injective objects of an exact category, with
   the split exact structure.
1. The categories of Banach spaces, of Fréchet spaces, and of abelian
   Polish groups, with the continuous linear maps or homomorphisms, are
   quasi-abelian, hence exact, by the open mapping theorem; for topological groups, see
   [](#sec-categories-abelian-groups).

:::

:::{prf:definition} Exact functor
:label: def-exact-functor-exact-categories

An additive functor $F\colon(\mathcal{A},\mathcal{E})\to(\mathcal{A}',
\mathcal{E}')$ between exact categories is *exact* if it sends
$\mathcal{E}$ into $\mathcal{E}'$, and it *reflects exactness* if a pair
of composable morphisms whose image is in $\mathcal{E}'$ is in $\mathcal{E}$. An exact functor preserves pushouts along
admissible monics and pullbacks along admissible epics.
:::

:::{prf:theorem} Embedding theorem
:label: thm-exact-embedding

Let $(\mathcal{A},\mathcal{E})$ be a small exact category. There are an abelian
category $\mathcal{B}$ and a fully faithful exact functor
$\mathcal{A}\to\mathcal{B}$ that reflects exactness and whose image is closed
under extensions; one may take for $\mathcal{B}$ the category of left exact
functors $\mathcal{A}^{\mathrm{op}}\to\mathbf{Ab}$ and for the functor the
Yoneda embedding $A\mapsto\mathrm{Hom}_{\mathcal{A}}(-,A)$. So the small exact
categories are, up to equivalence, the extension-closed full subcategories
of abelian categories, with the induced exact structures.
:::

% history

Classes of short exact sequences on an additive category were axiomatised several times.
Buchsbaum {cite:p}`Buchsbaum1955` used the name exact category for what is now an abelian
category. Heller {cite:p}`Heller1958` considered an additive category with a class of
distinguished morphisms, and called it abelian. The quasi-abelian $\mathcal{S}$-categories of
Yoneda {cite:p}`Yoneda1960`, studied for the theory of extensions, are the exact categories of
today, as Bühler explains in a historical note (pp. 3–4 of {cite}`Buhler2010`), which lists
further predecessors.

Quillen {cite:p}`Quillen1973` introduced the notion under its present name in the work on higher
algebraic $K$-theory. The aim was to describe without reference to an ambient abelian category
what is needed to define the $K$-groups of a full subcategory closed under extensions. Quillen
remarked that the conditions are essentially those of Heller, and that the categories of Heller
are the exact ones in which every projector has an image (§2, pp. 99–100 of
{cite}`Quillen1973`).

The third axiom of Quillen was called obscure by Thomason (Appendix A of
{cite}`ThomasonTrobaugh1990`). Yoneda had already proved that it follows from the others, and
Keller (Appendix A of {cite}`Keller1990`) found this again thirty years later and showed that a
part of the axioms suffices.

{prf:ref}`thm-exact-embedding` is known as the Gabriel–Quillen embedding theorem. Quillen (p.
100 of {cite}`Quillen1973`) stated it without details and referred to the methods of Gabriel
{cite:p}`Gabriel1962`, and Thomason (Appendix A of {cite}`ThomasonTrobaugh1990`) gave a proof.

The text follows the survey of Bühler {cite:p}`Buhler2010`. Its axioms, in
{prf:ref}`def-exact-structure`, are shown there to be equivalent to those of Quillen, and its
proof of the embedding theorem follows Thomason. The exact categories of Barr {cite:p}`Barr1971`
are a different notion, treated in [](#sec-regular-categories).
