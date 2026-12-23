(sec-yoneda)=
# Representable functors and the Yoneda lemma

An object of a category is determined, up to a unique isomorphism, by the
morphisms into it, or by the morphisms out of it. The Yoneda lemma makes this
precise: the natural transformations out of a represented functor
$\mathcal{C}(c,-)$ are the elements of their target at $c$. Universal
properties, such as those of free objects, tensor products, and the limits of
[](#sec-limits), are statements that certain functors are
representable.

:::{prf:definition} Representable functor
:label: def-representable-functor

Let $\mathcal{C}$ be locally small. A functor $F\colon\mathcal{C}\to\mathbf{Set}$
(respectively, $F\colon\mathcal{C}^{\mathrm{op}}\to\mathbf{Set}$) is
*representable* if it is naturally isomorphic to $\mathcal{C}(c,-)$
(respectively, $\mathcal{C}(-,c)$) for some object $c$; a
*representation* of $F$ is such an object $c$ together with a specified
natural isomorphism. A *presheaf* on a
category $\mathcal{C}$ is a functor $\mathcal{C}^{\mathrm{op}}\to\mathbf{Set}$.
:::

:::{prf:example}
:label: ex-representable-functors

The identity functor of $\mathbf{Set}$ is represented by a one-point set; the
forgetful functor from groups to sets is represented by $\mathbb{Z}$, since a
homomorphism $\mathbb{Z}\to G$ is determined by the image of $1$; and the
forgetful functor from unital rings to sets is represented by the polynomial
ring $\mathbb{Z}[x]$. A locally small category
has a terminal object if and only if the constant functor
$\mathcal{C}^{\mathrm{op}}\to\mathbf{Set}$ with value a one-point set is
representable.
:::

:::{prf:theorem} Yoneda lemma
:label: thm-yoneda

Let $\mathcal{C}$ be a locally small category, $F\colon\mathcal{C}\to
\mathbf{Set}$ a functor, and $c$ an object of $\mathcal{C}$. The map
$$
\mathrm{Nat}(\mathcal{C}(c,-),F)\to Fc,\qquad \alpha\mapsto\alpha_c(1_c),
$$
is a bijection, natural in $c$ and in $F$; its inverse sends $x\in Fc$ to the
natural transformation whose component at $d$ is $f\mapsto Ff(x)$. Dually, natural transformations
$\mathcal{C}(-,c)\Rightarrow F$ to a functor $F\colon\mathcal{C}^{\mathrm{op}}
\to\mathbf{Set}$ correspond to the elements of $Fc$.
:::

:::{prf:proof}
Write $\Phi(\alpha)=\alpha_c(1_c)$ and, for $x\in Fc$, define
$\Psi(x)_d\colon\mathcal{C}(c,d)\to Fd$ by $\Psi(x)_d(f)=Ff(x)$. For
$g\colon d\to e$ and $f\in\mathcal{C}(c,d)$ one has $\Psi(x)_e(gf)=F(gf)(x)=
Fg(Ff(x))$, so $\Psi(x)$ is natural, and $\Phi\Psi(x)=F(1_c)(x)=x$. Conversely,
if $\alpha$ is natural, then for $f\colon c\to d$ naturality applied to
$1_c\in\mathcal{C}(c,c)$ gives $\alpha_d(f)=Ff(\alpha_c(1_c))$, that is,
$\Psi\Phi(\alpha)=\alpha$. The
naturality of the bijection in $c$ and in $F$ is checked in the same way.
:::

:::{prf:corollary} Yoneda embedding
:label: cor-yoneda-embedding

For a locally small category $\mathcal{C}$, the functors
$y\colon\mathcal{C}\to\mathbf{Set}^{\mathcal{C}^{\mathrm{op}}}$,
$c\mapsto\mathcal{C}(-,c)$, and $\mathcal{C}^{\mathrm{op}}\to
\mathbf{Set}^{\mathcal{C}}$, $c\mapsto\mathcal{C}(c,-)$, are fully faithful
embeddings: every natural transformation $\mathcal{C}(-,c)\Rightarrow
\mathcal{C}(-,d)$ is composition with a unique morphism $c\to d$.
:::

:::{prf:proof}
By {prf:ref}`thm-yoneda`, applied to the functor $F=\mathcal{C}(-,d)$,
the natural transformations $\mathcal{C}(-,c)\Rightarrow\mathcal{C}(-,d)$ correspond to
elements of $\mathcal{C}(c,d)$, and the transformation corresponding to
$f\colon c\to d$ is composition with $f$.
:::

:::{prf:corollary}
:label: cor-representing-object-unique

If two objects $x$ and $y$ of a locally small category represent the same
functor, then they are isomorphic, and there is a unique isomorphism between
them compatible with the two representations.
:::

:::{prf:proof}
The composite of the two representations is a natural isomorphism
$\mathcal{C}(-,x)\Rightarrow\mathcal{C}(-,y)$ (or between the covariant
represented functors). By {prf:ref}`cor-yoneda-embedding` it is
composition with a unique morphism $x\to y$, which is an isomorphism because a
fully faithful functor reflects isomorphisms
({prf:ref}`def-full-faithful`).
:::

:::{prf:corollary}
:label: cor-terminal-unique

Any two terminal objects of a category are isomorphic by a unique isomorphism,
and so are any two initial objects.
:::

:::{prf:definition} Universal element
:label: def-universal-element

A *universal property* of an object $c$ is a representable functor $F$
together with a *universal element* $x\in Fc$ that defines, through the
Yoneda lemma, a natural isomorphism $\mathcal{C}(c,-)\cong F$ or
$\mathcal{C}(-,c)\cong F$. For instance,
$x\in\mathbb{Z}[x]$ is the universal element of the forgetful functor from
unital rings to sets, and a ring homomorphism $\mathbb{Z}[x]\to R$ corresponds
to its value at $x$. The *category of
elements* of a functor $F\colon\mathcal{C}\to\mathbf{Set}$ has as objects the
pairs $(c,x)$ with $x\in Fc$ and as morphisms $(c,x)\to(c',x')$ the morphisms
$f\colon c\to c'$ with $Ff(x)=x'$.
:::

:::{prf:proposition} Representability and the category of elements
:label: prop-category-of-elements

A functor $F\colon\mathcal{C}\to\mathbf{Set}$ is representable if and only if
its category of elements has an initial object, and dually a contravariant
functor is representable if and only if its category of elements has a terminal
object.
:::

:::{prf:corollary} Cayley's theorem
:label: cor-cayley

Every group $G$ is isomorphic to a subgroup of a group of permutations: the
Yoneda embedding of the one-object category $BG$ identifies $G$ with the group
of $G$-equivariant automorphisms of the right $G$-set $G$, which act by left
multiplication.
:::

% history

The analogue of Cayley's theorem for categories came before the Yoneda lemma. Eilenberg and Mac
Lane (Appendix, pp. 292–294 of {cite}`EilenbergMacLane1945`) let the morphisms of a category act
by composition on the sets of all morphisms into its objects, and compared this faithful functor
with the regular representation of a group. Universal properties were formulated in general by
Samuel {cite:p}`Samuel1948`, with free topological groups as an application, and the work of
Bourbaki made them widely known (Notes to Chapter III of {cite}`MacLane1998`). Mac Lane suggests
that representable functors first occurred in topology, in the form of universal examples such
as those for cohomology operations.

The lemma goes back to Yoneda. Mac Lane relates it to the paper of 1954 on the homology of
modules {cite:p}`Yoneda1954` and to a private communication, and told how Yoneda explained the
lemma in Paris at about that time; Mac Lane gave the lemma its name (p. 55 of
{cite}`Riehl2016`). According to Riehl (p. 57, footnote 7 of {cite}`Riehl2016`) it first
appeared in print in an exposé of Grothendieck of 1960 {cite:p}`Grothendieck1960`. That exposé
recalls as its first proposition that the functor of {prf:ref}`cor-yoneda-embedding` is fully
faithful, defines representable functors, and explains the solution of a universal problem as
the representation of a functor (§ A.1 of {cite}`Grothendieck1960`). It uses this language to
prove theorems of existence in algebraic geometry. The book of Freyd (Theorem 5.32 of
{cite}`Freyd1964`) proves {prf:ref}`thm-yoneda` for additive functors, with the naturality in
both variables, under the name of the Yoneda functions.

The text follows Chapter 2 of the book of Riehl {cite:p}`Riehl2016`, also for the category of
elements and for the deduction of Cayley's theorem.
