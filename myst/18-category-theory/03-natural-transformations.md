(sec-natural-transformations)=
# Natural transformations

Category theory began with the question of what makes an isomorphism
“natural”. A finite-dimensional vector space is isomorphic to its dual, but
only through the choice of a basis, while its isomorphism with its double dual
is defined at once for all spaces and commutes with all linear maps. Eilenberg
and Mac Lane made this precise in a short note of 1942 on natural
isomorphisms in group theory {cite}`EilenbergMacLane1942`, and in 1945 they
introduced categories, functors and natural transformations in general
{cite}`EilenbergMacLane1945`.

:::{prf:definition} Natural transformation
:label: def-natural-transformation

Let $F,G\colon\mathcal{C}\to\mathcal{D}$ be functors. A *natural
transformation* $\alpha\colon F\Rightarrow G$ consists of a morphism
$\alpha_c\colon Fc\to Gc$ of $\mathcal{D}$ for each object $c$ of
$\mathcal{C}$, its *component* at $c$, such that
$\alpha_{c'}\circ Ff=Gf\circ\alpha_c$ for every morphism $f\colon c\to c'$. It is
a *natural isomorphism* if every component is an isomorphism; then the
inverses of the components form a natural isomorphism $G\Rightarrow F$
(Definition 1.4.1 and Exercise 1.4.i of {cite}`Riehl2016`). This is the definition
of Eilenberg and Mac Lane, who called natural isomorphisms *natural
equivalences* (§7 of {cite}`EilenbergMacLane1945`).
:::

:::{prf:example} The double dual
:label: ex-double-dual

For every vector space $V$ over a field $k$, the map $V\to V^{**}$ that sends
$v$ to evaluation at $v$ is the component of a natural transformation from the
identity functor to the double dual functor; for finite-dimensional spaces it
is a natural isomorphism. By contrast, the isomorphisms between a
finite-dimensional space and its dual do not form a natural transformation:
the identity functor is covariant and the dual functor is contravariant, and
the isomorphisms depend on a choice of basis
(Example 1.4.3 of {cite}`Riehl2016`). This is the example that opens Eilenberg and
Mac Lane's paper of 1945 (Introduction, pp. 231–233 of {cite}`EilenbergMacLane1945`).
Their note of 1942 makes the same point for abelian groups: a locally compact
abelian group is naturally isomorphic to the character group of its character
group, while a finite abelian group is isomorphic to its character group, but
not naturally (§§1 and 5 of {cite}`EilenbergMacLane1942`); the first isomorphism
is Pontryagin duality (compare {prf:ref}`thm-pontryagin-van-kampen`).
:::

:::{prf:proposition}
:label: prop-torsion-not-natural

Every finitely generated abelian group $A$ is isomorphic to $TA\oplus(A/TA)$,
where $TA$ is its torsion subgroup, but no family of such isomorphisms is
natural in $A$ on the category of finitely generated abelian groups
(Proposition 1.4.4 of {cite}`Riehl2016`).
:::

:::{prf:proof}
Suppose that isomorphisms $\phi_A\colon TA\oplus(A/TA)\to A$ are natural in
$A$. Composing the quotient map $A\to A/TA$, the inclusion
$A/TA\to TA\oplus(A/TA)$ and $\phi_A$ gives a natural transformation $\alpha$
from the identity functor to itself. Since homomorphisms $\mathbb{Z}\to A$
correspond to elements of $A$, naturality forces $\alpha_A(a)=n\cdot a$, where
$\alpha_{\mathbb{Z}}$ is multiplication by $n$; here $n\neq0$, because
$\alpha_{\mathbb{Z}}$ is an isomorphism. But for $A=\mathbb{Z}/2n\mathbb{Z}$
the map $\alpha_A$ factors through $A/TA=0$, so it is zero, while
multiplication by $n$ is not (proof of Proposition 1.4.4 of {cite}`Riehl2016`).
:::

:::{prf:definition} Functor categories
:label: def-functor-category

Natural transformations $\alpha\colon F\Rightarrow G$ and $\beta\colon
G\Rightarrow H$ compose componentwise to $\beta\alpha\colon F\Rightarrow H$,
and the functors $\mathcal{C}\to\mathcal{D}$ with the natural transformations
between them form a category $\mathcal{D}^{\mathcal{C}}$, the *functor
category* (Lemma 1.7.1 and Corollary 1.7.2 of {cite}`Riehl2016`); Eilenberg and Mac
Lane already considered categories of functors
(§8 of {cite}`EilenbergMacLane1945`). If $\mathcal{C}$ is small and
$\mathcal{D}$ is locally small, then $\mathcal{D}^{\mathcal{C}}$ is locally
small; this need not hold if $\mathcal{C}$ is only locally small
(Remark 1.7.3 of {cite}`Riehl2016`). A natural transformation is an isomorphism in
$\mathcal{D}^{\mathcal{C}}$ exactly when it is a natural isomorphism.
:::

:::{prf:remark} Origins
:label: rem-eilenberg-mac-lane

Riehl recounts that Eilenberg and Mac Lane were led to these notions by their
work on group extensions and the universal coefficient theorem, where they
needed to know that certain isomorphisms of groups pass to direct and inverse
limits, which they do because they are natural
(pp. 1–2 of {cite}`Riehl2016`); Eilenberg and Mac Lane say the same in a footnote
(p. 236, footnote 4 of {cite}`EilenbergMacLane1945`). Their 1942 note defines
functors and natural equivalences only for groups and announces a general
axiomatic theory (§§2, 4 and 6 of {cite}`EilenbergMacLane1942`); the paper of
1945 gives it, with axioms for categories in terms of the partially defined
composition of their “mappings” and with what are now called isomorphisms
under the name “equivalences” (§1 of {cite}`EilenbergMacLane1945`).
:::
