(sec-natural-transformations)=
# Natural transformations

Category theory began with the question of what makes an isomorphism
“natural”. A finite-dimensional vector space is isomorphic to its dual, but
only through the choice of a basis, while its isomorphism with its double dual
is defined at once for all spaces and commutes with all linear maps. A natural transformation
between two functors is a family of morphisms, one for each object, that commutes with all
morphisms in this way.

:::{prf:definition} Natural transformation
:label: def-natural-transformation

Let $F,G\colon\mathcal{C}\to\mathcal{D}$ be functors. A *natural
transformation* $\alpha\colon F\Rightarrow G$ consists of a morphism
$\alpha_c\colon Fc\to Gc$ of $\mathcal{D}$ for each object $c$ of
$\mathcal{C}$, its *component* at $c$, such that
$\alpha_{c'}\circ Ff=Gf\circ\alpha_c$ for every morphism $f\colon c\to c'$. It is
a *natural isomorphism* if every component is an isomorphism; then the
inverses of the components form a natural isomorphism $G\Rightarrow F$. Natural isomorphisms are
also called *natural
equivalences*.
:::

:::{prf:example} The double dual
:label: ex-double-dual

For every vector space $V$ over a field $k$, the map $V\to V^{**}$ that sends
$v$ to evaluation at $v$ is the component of a natural transformation from the
identity functor to the double dual functor; for finite-dimensional spaces it
is a natural isomorphism. By contrast, the isomorphisms between a
finite-dimensional space and its dual do not form a natural transformation:
the identity functor is covariant and the dual functor is contravariant, and
the isomorphisms depend on a choice of basis. The same happens for abelian groups: a locally compact
abelian group is naturally isomorphic to the character group of its character
group, while a finite abelian group is isomorphic to its character group, but
not naturally; the first isomorphism
is Pontryagin duality (compare {prf:ref}`thm-pontryagin-van-kampen`).
:::

:::{prf:proposition}
:label: prop-torsion-not-natural

Every finitely generated abelian group $A$ is isomorphic to $TA\oplus(A/TA)$,
where $TA$ is its torsion subgroup, but no family of such isomorphisms is
natural in $A$ on the category of finitely generated abelian groups.
:::

:::{prf:proof}
Suppose that isomorphisms $\phi_A\colon TA\oplus(A/TA)\to A$ are natural in
$A$. Composing the quotient map $A\to A/TA$, the inclusion
$A/TA\to TA\oplus(A/TA)$, and $\phi_A$ gives a natural transformation $\alpha$
from the identity functor to itself. Since homomorphisms $\mathbb{Z}\to A$
correspond to elements of $A$, naturality forces $\alpha_A(a)=n\cdot a$, where
$\alpha_{\mathbb{Z}}$ is multiplication by $n$; here $n\neq0$, because
$\alpha_{\mathbb{Z}}$ is an isomorphism. But for $A=\mathbb{Z}/2n\mathbb{Z}$
the map $\alpha_A$ factors through $A/TA=0$, so it is zero, while
multiplication by $n$ is not.
:::

:::{prf:definition} Functor categories
:label: def-functor-category

Natural transformations $\alpha\colon F\Rightarrow G$ and $\beta\colon
G\Rightarrow H$ compose componentwise to $\beta\alpha\colon F\Rightarrow H$,
and the functors $\mathcal{C}\to\mathcal{D}$ with the natural transformations
between them form a category $\mathcal{D}^{\mathcal{C}}$, the *functor category*. If
$\mathcal{C}$ is small and
$\mathcal{D}$ is locally small, then $\mathcal{D}^{\mathcal{C}}$ is locally
small; this need not hold if $\mathcal{C}$ is only locally small. A natural transformation is an isomorphism in
$\mathcal{D}^{\mathcal{C}}$ exactly when it is a natural isomorphism.
:::

:::{prf:remark} Passage to limits
:label: rem-eilenberg-mac-lane

Natural isomorphisms of groups pass to direct and inverse
limits: isomorphisms between the terms
of two direct systems, or of two inverse systems, that commute with the maps of the systems induce
an isomorphism of the limits. Isomorphisms of the terms that are not natural need not do so. A
category can also be described by its morphisms alone, with their partially defined
composition,
because its objects correspond to its identity morphisms.
:::

% history

Eilenberg and Mac Lane were led to natural transformations by their work on group extensions and
the universal coefficient theorem {cite:p}`EilenbergMacLane1942Extensions`. There they needed to
know that certain isomorphisms of groups pass to direct and inverse limits, as in
{prf:ref}`rem-eilenberg-mac-lane`, and this holds because the isomorphisms are natural. They say
so in a footnote of the paper of 1945 (p. 236, footnote 4 of {cite}`EilenbergMacLane1945`), and
Riehl (pp. 1–2 of {cite}`Riehl2016`) tells the story in more detail.

The note of 1942 on natural isomorphisms in group theory {cite:p}`EilenbergMacLane1942` defined
functors and natural equivalences only for groups and announced a general axiomatic theory. It
compared the isomorphism of a locally compact abelian group with its second character group,
which is natural, with the isomorphism of a finite abelian group with its character group, which
is not (§§1 and 5 of {cite}`EilenbergMacLane1942`). The paper of 1945
{cite:p}`EilenbergMacLane1945` introduced categories, functors, and natural transformations in
general. It opens with the double dual of a vector space, the first part of
{prf:ref}`ex-double-dual`. Its axioms for a category are stated in terms of the partially
defined composition of the morphisms, there called mappings, and isomorphisms are called
equivalences. {prf:ref}`def-natural-transformation` is the one given there in §7, and §8
considers categories of functors.

The importance of functor categories was stressed later by Grothendieck (§1.6 of
{cite}`Grothendieck1957`), who studied categories of diagrams in an abelian category, and by
Freyd {cite:p}`Freyd1964`, as Mac Lane notes (Notes to Chapter II of {cite}`MacLane1998`).

The text follows Sections 1.4 and 1.7 of the book of Riehl {cite:p}`Riehl2016`.
{prf:ref}`prop-torsion-not-natural` and its proof are taken from there; Riehl learned of this
example from Boyarchenko.
