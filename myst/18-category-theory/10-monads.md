(sec-monads)=
# Monads and their algebras

Every adjunction $F\dashv U$ with $U\colon\mathcal{D}\to\mathcal{C}$ induces on
$\mathcal{C}$ a monad, an endofunctor with a unit and an associative
multiplication. Conversely every monad arises from an adjunction, in a
smallest way, through its Kleisli category, and in a largest way, through its
category of algebras. A functor is monadic when its domain is the category of
algebras of the induced monad; groups, rings, and modules are monadic over
sets, and so, less obviously, are compact Hausdorff spaces.

:::{prf:definition} Monad
:label: def-monad

A *monad* on a category $\mathcal{C}$ consists of a functor
$T\colon\mathcal{C}\to\mathcal{C}$ and natural transformations
$\eta\colon1_{\mathcal{C}}\Rightarrow T$, the *unit*, and
$\mu\colon T^2\Rightarrow T$, the *multiplication*, such that
$\mu\circ T\mu=\mu\circ\mu T$ and $\mu\circ T\eta=1_T=\mu\circ\eta T$.
Thus a monad is a monoid in the category of endofunctors of $\mathcal{C}$,
with composition as product. A *comonad*
on $\mathcal{C}$ is a monad on $\mathcal{C}^{\mathrm{op}}$.
:::

:::{prf:proposition}
:label: prop-monad-from-adjunction

An adjunction $F\dashv U$, with $F\colon\mathcal{C}\to\mathcal{D}$, unit $\eta$,
and counit $\epsilon$, induces a monad $(UF,\eta,U\epsilon F)$ on $\mathcal{C}$.
:::

:::{prf:proof}
The unit laws are the triangle identities of
{prf:ref}`thm-adjunction-unit-counit`, whiskered by $U$ and $F$, and
associativity, $U\epsilon F\circ UFU\epsilon F=U\epsilon F\circ U\epsilon FUF$,
is the naturality of $\epsilon$ applied to the components of $\epsilon$.
:::

:::{prf:definition} Eilenberg–Moore category
:label: def-eilenberg-moore

Let $(T,\eta,\mu)$ be a monad on $\mathcal{C}$. A *$T$-algebra* is a pair
$(A,a)$ of an object $A$ and a morphism $a\colon TA\to A$ with $a\eta_A=1_A$
and $a\circ Ta=a\circ\mu_A$, and a morphism of $T$-algebras $f\colon(A,a)\to
(B,b)$ is a morphism $f\colon A\to B$ with $f a=b\circ Tf$. The $T$-algebras
form the *Eilenberg–Moore category* $\mathcal{C}^T$. The forgetful functor
$U^T\colon\mathcal{C}^T\to\mathcal{C}$ has a left adjoint, which sends $A$ to
the *free algebra* $(TA,\mu_A)$, and this adjunction induces the monad
$T$.
:::

:::{prf:definition} Kleisli category
:label: def-kleisli

The *Kleisli category* $\mathcal{C}_T$ of a monad $(T,\eta,\mu)$ has the
objects of $\mathcal{C}$, and a morphism $A\to B$ of $\mathcal{C}_T$ is a
morphism $A\to TB$ of $\mathcal{C}$; the composite of $f\colon A\to TB$ and
$g\colon B\to TC$ is $\mu_C\circ Tg\circ f$, and the identity of $A$ is
$\eta_A$. There is again an adjunction
between $\mathcal{C}$ and $\mathcal{C}_T$ that induces $T$, and $\mathcal{C}_T$
is equivalent to the full subcategory of free algebras in $\mathcal{C}^T$.
:::

:::{prf:proposition}
:label: prop-comparison-functor

Let $F\dashv U$ be an adjunction, with $U\colon\mathcal{D}\to\mathcal{C}$,
inducing the monad $T$. There are unique functors $\mathcal{C}_T\to\mathcal{D}$
and $K\colon\mathcal{D}\to\mathcal{C}^T$ that commute with the left adjoints
and with the right adjoints; thus the Kleisli adjunction is initial and the
Eilenberg–Moore adjunction is terminal among the adjunctions inducing $T$. The *comparison functor* $K$ sends
$d$ to $(Ud,U\epsilon_d)$.
:::

:::{prf:definition} Monadic functor
:label: def-monadic

An adjunction is *monadic* if its comparison functor $K$ is an
equivalence of categories, and a functor is *monadic* if it has a left
adjoint and the adjunction is monadic. For
instance, the inclusion of a reflective subcategory is monadic.
:::

:::{prf:definition} Split coequaliser
:label: def-split-coequaliser

A *split coequaliser* consists of morphisms $f,g\colon x\to y$,
$h\colon y\to z$, $s\colon z\to y$, and $t\colon y\to x$ with $hf=hg$,
$hs=1_z$, $gt=1_y$, and $ft=sh$; then $h$ is a coequaliser of $f$ and $g$, and
every functor preserves this coequaliser. For a functor $U\colon\mathcal{D}\to\mathcal{C}$, a
*$U$-split pair* is a pair $f,g\colon x\to y$ in $\mathcal{D}$ whose image
under $U$ extends to a split coequaliser in $\mathcal{C}$, and $U$ *creates
coequalisers of $U$-split pairs* if every such pair has a coequaliser in
$\mathcal{D}$ that $U$ sends to a coequaliser isomorphic to the given split
one, and every fork in $\mathcal{D}$ on such a pair whose image under $U$ is
isomorphic to the given split one is a coequaliser.
:::

:::{prf:theorem} Beck's monadicity theorem
:label: thm-beck-monadicity

A functor $U\colon\mathcal{D}\to\mathcal{C}$ that has a left adjoint is
monadic if and only if it creates coequalisers of $U$-split pairs.
:::

:::{prf:example}
:label: ex-monadic-functors

1. The forgetful functors to $\mathbf{Set}$ from monoids, groups, abelian
   groups, rings, modules over a ring, lattices, pointed sets, and $G$-sets are
   monadic.
1. The underlying set functor from compact Hausdorff spaces to sets is monadic. The induced
   monad sends a set to the underlying set of the Stone–Čech compactification of the
   discrete space on it, which is the set of ultrafilters on the set; see also
   {prf:ref}`prop-stone-cech-discrete`.
1. The forgetful functor from topological spaces to sets has a left
   adjoint but is not monadic: a monadic functor reflects isomorphisms, and a
   continuous bijection need not be a homeomorphism
   ({prf:ref}`prop-monadic-properties` and
   {prf:ref}`ex-mono-epi-not-iso`).

:::

:::{prf:proposition}
:label: prop-monadic-properties

Let $U\colon\mathcal{A}\to\mathcal{C}$ be monadic.

1. $U$ reflects isomorphisms; hence a
   bijective continuous map between compact Hausdorff spaces is a
   homeomorphism, and a bijective homomorphism of groups is an isomorphism.
1. $U$ creates all limits that $\mathcal{C}$ has, and the colimits that
   $\mathcal{C}$ has and that $T$ and $T^2$ preserve; in particular, every category monadic over
   $\mathbf{Set}$ is complete.
1. If $T$ is a finitary monad on a locally small, complete, and cocomplete
   category, then the category of $T$-algebras is complete and cocomplete.

:::

% history

Comonads came first, in homological algebra. Godement {cite:p}`Godement1958` used them, under
the name of the fundamental construction, to produce resolutions of sheaves by flabby sheaves.
Huber {cite:p}`Huber1961Homotopy`, who called them standard constructions, developed a homotopy
theory in general categories with them and showed that every pair of adjoint functors induces
one, which is the dual of {prf:ref}`prop-monad-from-adjunction`.

The question whether every monad arises from an adjunction was raised by Hilton and others and
answered twice, independently, in 1965 (Notes to Chapter VI of {cite}`MacLane1998`). Kleisli
{cite:p}`Kleisli1965` gave the category of {prf:ref}`def-kleisli`, and Eilenberg and Moore
{cite:p}`EilenbergMoore1965` the category of algebras of {prf:ref}`def-eilenberg-moore`.
Eilenberg and Moore spoke of triples, and Beck called monadic functors tripleable.

Linton {cite:p}`Linton1966` characterised the categories of algebras for monads on the category
of sets, in the language of equational theories. For a general base category this was done by
Beck, who defined tripleable functors and studied their cohomology in the thesis of 1967
{cite:p}`Beck2003`. The monadicity theorem was presented by Beck at a conference in 1966 and not
published at the time (Notes to Chapter VI of {cite}`MacLane1998`). The version of
{prf:ref}`thm-beck-monadicity` is attributed to Beck by Riehl (p. 173 of {cite}`Riehl2016`).
Manes (Proposition 5.5 of {cite}`Manes1969`) proved that compact Hausdorff spaces are the
algebras for the monad of ultrafilters. Paré {cite:p}`Pare1971` restated the theorem of Beck
with absolute coequalisers, and this led to a short proof for compact Hausdorff spaces, which
Riehl (Corollary 5.5.6 of {cite}`Riehl2016`) reproduces.

The text follows Chapter 5 of the book of Riehl {cite:p}`Riehl2016`. The book of Borceux
{cite:p}`Borceux1994Vol2` is used for the definition of a monad and for compact Hausdorff
spaces, and its Section 4.4 (Section 4.4 of {cite}`Borceux1994Vol2`) has further
characterisations of monadic functors.
