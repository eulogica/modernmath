(sec-actions-of-monoidal-categories)=
# Actions of monoidal categories

A monoidal category can act on another category, as a monoid acts on a set. An object of the monoidal category and an object of the other category then have a product, which is an object of the other category, and this product is associative and unital up to coherent isomorphisms. A monoid in the monoidal category can act on an object of the other category, and such an object is called a module over the monoid.

Copies of an object indexed by a set, tensor products of vector spaces with representations, and the application of endofunctors to objects are actions of monoidal categories. Modules over rings, sets with a group action, and algebras over a monad are modules over monoids in this sense. If the action has right adjoints in the second variable, then the category is enriched in the monoidal category that acts on it.

This page contains the following statements.

* {prf:ref}`def-action-of-a-monoidal-category` introduces actions, and {prf:ref}`prop-actions-of-monoidal-categories-basic` describes them by functors to endofunctors and by bicategories.
* {prf:ref}`def-linear-functor-between-actions` introduces lax linear functors, and {prf:ref}`prop-linear-functors-basic` contains their composition and their adjoints.
* {prf:ref}`def-module-over-a-monoid-object` introduces modules over monoids, and {prf:ref}`thm-modules-over-monoid-objects` identifies them with the algebras over a monad.
* {prf:ref}`prop-restriction-of-scalars-monoid-objects` contains restriction of scalars, and {prf:ref}`rem-modules-and-linear-functors` describes the effect of lax linear functors on modules.
* {prf:ref}`thm-closed-actions-and-enrichment` constructs an enriched category from an action with right adjoints.
* {prf:ref}`ex-actions-of-monoidal-categories` contains copies of objects, modules over rings, and algebras over monads.

In what follows, $\mathcal C$ is a monoidal category with the structural isomorphisms $\alpha$, $\lambda$, and $\rho$ and with the unit object $I$.

## Actions

:::{prf:definition} Action of a monoidal category
:label: def-action-of-a-monoidal-category

An *action* of $\mathcal C$ on a category $\mathcal A$, more precisely a *left action*, consists of a functor $\odot\colon\mathcal C\times\mathcal A\to\mathcal A$ and of natural isomorphisms

$$
\alpha^\odot_{X,Y,A}\colon(X\otimes Y)\odot A\to X\odot(Y\odot A),\qquad\lambda^\odot_A\colon I\odot A\to A
$$

such that for all objects $X,Y,Z$ of $\mathcal C$ and $A$ of $\mathcal A$

$$
\begin{aligned}
\alpha^\odot_{X,Y,Z\odot A}\,\alpha^\odot_{X\otimes Y,Z,A}&=(1_X\odot\alpha^\odot_{Y,Z,A})\,\alpha^\odot_{X,Y\otimes Z,A}\,(\alpha_{X,Y,Z}\odot1_A),\\
(1_X\odot\lambda^\odot_A)\,\alpha^\odot_{X,I,A}&=\rho_X\odot1_A.
\end{aligned}
$$

A *right action* of $\mathcal C$ on $\mathcal A$ is a left action of $\mathcal C^{\mathrm{rev}}$ on $\mathcal A$. Its values are written as $A\odot X$, so that there are isomorphisms $A\odot(X\otimes Y)\cong(A\odot X)\odot Y$. A category with a left action of $\mathcal C$ is also called a *$\mathcal C$-module category*.
:::

The category $\mathcal C$ acts on itself from the left and from the right by its tensor product.

:::{prf:proposition} Equivalent descriptions of actions
:label: prop-actions-of-monoidal-categories-basic

Let $\mathcal A$ be a category.

1. For every action of $\mathcal C$ on $\mathcal A$ and for all $X\in\mathcal C$ and $A\in\mathcal A$ we have $\lambda^\odot_{X\odot A}\,\alpha^\odot_{I,X,A}=\lambda_X\odot1_A$.
1. Let $\mathrm{End}(\mathcal A)$ be the monoidal category of endofunctors with $F\otimes G=GF$ of {prf:ref}`prop-endofunctor-monoidal-category`. The actions of $\mathcal C$ on $\mathcal A$ correspond to the strong monoidal functors $\mathcal C^{\mathrm{rev}}\to\mathrm{End}(\mathcal A)$. The functor that corresponds to an action sends $X$ to $X\odot-$, and its comparison maps are the inverses of $\alpha^\odot$ and $\lambda^\odot$.
1. An action of $\mathcal C$ on $\mathcal A$ is the same as a bicategory with two objects $0$ and $1$ for which the category of $1$-morphisms $1\to1$ is $\mathcal C$, that of $1$-morphisms $0\to1$ is $\mathcal A$, that of $1$-morphisms $0\to0$ has one object and one morphism, there are no $1$-morphisms $1\to0$, and the unitors $A1_0\to A$ and the associators $(XA)1_0\to X(A1_0)$ are identities for $X\in\mathcal C$ and $A\in\mathcal A$.
1. An action of $\mathcal C$ on $\mathcal A$ gives an action of $\mathcal C^{\mathrm{op}}$ on $\mathcal A^{\mathrm{op}}$ with the same values on objects.

:::

:::{prf:proof}
(3) The composition of $1$-morphisms $0\to1\to1$ is $\odot$, and that of $1\to1\to1$ is $\otimes$. Every axiom of a bicategory in which a $1$-morphism $0\to0$ occurs holds, because the corresponding structural isomorphisms are identities. The other instances of the pentagon and of the triangle axiom are the axioms for $\mathcal C$ and the two equations of {prf:ref}`def-action-of-a-monoidal-category`.

(1) This is one of the equations for the unitors that hold in every bicategory by {prf:ref}`thm-bicategory-unit-coherence`, applied to the bicategory in (3).

(2) A functor $\odot\colon\mathcal C\times\mathcal A\to\mathcal A$ is the same as a functor $\Phi$ from $\mathcal C$ to the category of endofunctors with $\Phi(X)=X\odot-$. In $\mathrm{End}(\mathcal A)$ we have $\Phi(X)\otimes\Phi(Y)=\Phi(Y)\Phi(X)$, which sends $A$ to $Y\odot(X\odot A)$, and $\Phi(X\otimes^{\mathrm{rev}}Y)=\Phi(Y\otimes X)$. So natural isomorphisms $\Phi(X)\otimes\Phi(Y)\to\Phi(X\otimes^{\mathrm{rev}}Y)$ and $1_{\mathcal A}\to\Phi(I)$ are the same as natural isomorphisms $\alpha^\odot$ and $\lambda^\odot$, by taking inverses. Since the associators and unitors of $\mathrm{End}(\mathcal A)$ are identities, the axioms of a monoidal functor are the three equations in the definition and in (1), up to taking inverses.

(4) The isomorphisms are the inverses of $\alpha^\odot$ and $\lambda^\odot$, regarded as morphisms of $\mathcal A^{\mathrm{op}}$.
:::

By (3) and {prf:ref}`cor-omission-of-associators` we can omit the isomorphisms $\alpha^\odot$ and $\lambda^\odot$ in the same way as the associators and unitors of a monoidal category.

:::{prf:definition} Lax linear functor
:label: def-linear-functor-between-actions

Let $\mathcal C$ act on the categories $\mathcal A$ and $\mathcal B$. A *lax $\mathcal C$-linear functor* $\mathcal A\to\mathcal B$ is a functor $F\colon\mathcal A\to\mathcal B$ with morphisms $\theta_{X,A}\colon X\odot F(A)\to F(X\odot A)$, natural in $X\in\mathcal C$ and $A\in\mathcal A$, such that

$$
\begin{aligned}
F(\alpha^\odot_{X,Y,A})\,\theta_{X\otimes Y,A}&=\theta_{X,Y\odot A}\,(1_X\odot\theta_{Y,A})\,\alpha^\odot_{X,Y,F(A)},\\
F(\lambda^\odot_A)\,\theta_{I,A}&=\lambda^\odot_{F(A)}.
\end{aligned}
$$

It is *$\mathcal C$-linear* if all $\theta_{X,A}$ are isomorphisms. An *oplax $\mathcal C$-linear functor* has instead morphisms $F(X\odot A)\to X\odot F(A)$ with the dual axioms, that is, it is a lax linear functor for the actions of $\mathcal C^{\mathrm{op}}$ on $\mathcal A^{\mathrm{op}}$ and $\mathcal B^{\mathrm{op}}$.
:::

:::{prf:proposition} Composition and adjoints of linear functors
:label: prop-linear-functors-basic

Let $\mathcal C$ act on $\mathcal A$, $\mathcal B$, and $\mathcal D$.

1. If $F\colon\mathcal A\to\mathcal B$ and $G\colon\mathcal B\to\mathcal D$ are lax linear with the morphisms $\theta$ and $\theta'$, then $GF$ is lax linear with the morphisms $G(\theta_{X,A})\,\theta'_{X,F(A)}$.
1. Let $L\colon\mathcal A\to\mathcal B$ be left adjoint to $R\colon\mathcal B\to\mathcal A$. The oplax linear structures on $L$ correspond to the lax linear structures on $R$. The morphism $\delta_{X,A}\colon L(X\odot A)\to X\odot L(A)$ is the transpose of

   $$
   X\odot A\xrightarrow{1\odot\eta}X\odot RL(A)\xrightarrow{\theta_{X,L(A)}}R(X\odot L(A)),
   $$

   and $\theta_{X,B}\colon X\odot R(B)\to R(X\odot B)$ is the transpose of $(1_X\odot\varepsilon_B)\,\delta_{X,R(B)}$.

:::

:::{prf:proof}
(1) This is a direct verification. For instance,

$$
\begin{aligned}
&GF(\alpha^\odot)\,G(\theta_{X\otimes Y,A})\,\theta'_{X\otimes Y,FA}\\
&\quad=G(\theta_{X,Y\odot A})\,G(1_X\odot\theta_{Y,A})\,G(\alpha^\odot)\,\theta'_{X\otimes Y,FA}\\
&\quad=G(\theta_{X,Y\odot A})\,G(1_X\odot\theta_{Y,A})\,\theta'_{X,Y\odot FA}\,(1_X\odot\theta'_{Y,FA})\,\alpha^\odot\\
&\quad=G(\theta_{X,Y\odot A})\,\theta'_{X,F(Y\odot A)}\,\bigl(1_X\odot G(\theta_{Y,A})\theta'_{Y,FA}\bigr)\,\alpha^\odot.
\end{aligned}
$$

(2) For a fixed object $X$ the two formulas are the bijection of {prf:ref}`thm-mates-correspondence` between the natural transformations $L(X\odot-)\Rightarrow X\odot L(-)$ and $X\odot R(-)\Rightarrow R(X\odot-)$ for the adjunction $L\dashv R$ on both sides. By the naturality of the units and counits the formulas are natural in $X$ if and only if one of the two families is. By {prf:ref}`thm-mates-pasting` the bijection is compatible with the composition of such transformations. So the axioms for $\delta$ correspond to the axioms for $\theta$.
:::

## Modules over a monoid

:::{prf:definition} Module over a monoid
:label: def-module-over-a-monoid-object

Let $\mathcal C$ act on $\mathcal A$, and let $M$ be a monoid in $\mathcal C$ with the unit $e\colon I\to M$ and the multiplication $m\colon M\otimes M\to M$. An *$M$-module* in $\mathcal A$ is an object $A$ of $\mathcal A$ with a morphism $a\colon M\odot A\to A$ such that

$$
a\,(m\odot1_A)=a\,(1_M\odot a)\,\alpha^\odot_{M,M,A},\qquad a\,(e\odot1_A)=\lambda^\odot_A.
$$

A *morphism of $M$-modules* $(A,a)\to(B,b)$ is a morphism $f\colon A\to B$ with $f\,a=b\,(1_M\odot f)$. The category of $M$-modules is denoted by $\mathrm{Mod}_M(\mathcal A)$.
:::

For the action of $\mathcal C$ on itself from the left these are the *left $M$-modules* in $\mathcal C$, and for the action from the right they are the *right $M$-modules*. The multiplication makes $M$ a left and a right module over itself.

:::{prf:theorem} Modules are algebras over a monad
:label: thm-modules-over-monoid-objects

Let $\mathcal C$ act on $\mathcal A$ and let $M$ be a monoid in $\mathcal C$.

1. The functor $T=M\odot-\colon\mathcal A\to\mathcal A$ is a monad with the unit $(e\odot1_A)(\lambda^\odot_A)^{-1}$ and the multiplication $(m\odot1_A)(\alpha^\odot_{M,M,A})^{-1}$. Its Eilenberg–Moore category is $\mathrm{Mod}_M(\mathcal A)$.
1. The forgetful functor $\mathrm{Mod}_M(\mathcal A)\to\mathcal A$ has the left adjoint $A\mapsto M\odot A$, with the action of $M$ by its multiplication. It is monadic, it reflects isomorphisms, and it creates all limits that $\mathcal A$ has and all colimits that $\mathcal A$ has and that the functors $M\odot-$ and $M\odot(M\odot-)$ preserve.

:::

:::{prf:proof}
(1) We omit the isomorphisms $\alpha^\odot$ and $\lambda^\odot$, as in {prf:ref}`cor-omission-of-associators`. The unit of $T$ is $e\odot1_A$, its multiplication is $m\odot1_A$, and $T$ applied to a morphism $f$ is $1_M\odot f$. So the axioms of a monad are the equations $m(m\otimes1)=m(1\otimes m)$ and $m(e\otimes1)=1=m(1\otimes e)$, tensored with $1_A$. The equations for a $T$-algebra and for a morphism of $T$-algebras are the equations in {prf:ref}`def-module-over-a-monoid-object`.

(2) By (1) and {prf:ref}`def-eilenberg-moore` the free algebra on $A$ is $(M\odot A,m\odot1_A)$. The other statements are {prf:ref}`prop-monadic-properties` for the forgetful functor of the Eilenberg–Moore category, for which the comparison functor is the identity.
:::

:::{prf:proposition} Restriction of scalars
:label: prop-restriction-of-scalars-monoid-objects

Let $\mathcal C$ act on $\mathcal A$.

1. A morphism of monoids $f\colon M\to N$ gives a functor $f^*\colon\mathrm{Mod}_N(\mathcal A)\to\mathrm{Mod}_M(\mathcal A)$ with $f^*(A,a)=(A,a\,(f\odot1_A))$ that is the identity on underlying morphisms.
1. Every object $A$ of $\mathcal A$ is a module over the monoid $I$ with the action $\lambda^\odot_A\colon I\odot A\to A$.

:::

:::{prf:proof}
(1) We have $a(f\odot1)(m_M\odot1)=a(m_N\odot1)((f\otimes f)\odot1)=a(1\odot a)(f\odot(f\odot1))\alpha^\odot=a(f\odot1)\bigl(1\odot a(f\odot1)\bigr)\alpha^\odot$ and $a(f\odot1)(e_M\odot1)=a(e_N\odot1)=\lambda^\odot_A$. A morphism $h$ of $N$-modules satisfies $h\,a(f\odot1)=b(1\odot h)(f\odot1)=b(f\odot1)(1\odot h)$.

(2) The unit of the monoid $I$ is $1_I$, so the second equation for a module holds. The multiplication of $I$ is $\lambda_I=\rho_I$, and $\lambda^\odot_A(\rho_I\odot1)=\lambda^\odot_A(1_I\odot\lambda^\odot_A)\alpha^\odot_{I,I,A}$ is the first equation.
:::

:::{prf:remark} Uniqueness and linear functors
:label: rem-modules-and-linear-functors

We have $(gf)^*=f^*g^*$ for homomorphisms $f\colon M\to N$ and $g\colon N\to P$, and $1_M^*=1$. The second equation of {prf:ref}`def-module-over-a-monoid-object` for the monoid $I$ says that $a=\lambda^\odot_A$, so an object of $\mathcal A$ has exactly one structure of an $I$-module. Every morphism of $\mathcal A$ is a morphism of $I$-modules by the naturality of $\lambda^\odot$. So the forgetful functor $\mathrm{Mod}_I(\mathcal A)\to\mathcal A$ is an isomorphism of categories.

Let $\mathcal C$ also act on $\mathcal B$. A lax linear functor $F\colon\mathcal A\to\mathcal B$ gives functors $\mathrm{Mod}_M(\mathcal A)\to\mathrm{Mod}_M(\mathcal B)$ with $(A,a)\mapsto(F(A),F(a)\,\theta_{M,A})$ for all monoids $M$ in $\mathcal C$, because

$$
\begin{aligned}
F(a)\theta_{M,A}(m\odot1)&=F(a)F(m\odot1)\theta_{M\otimes M,A}\\
&=F(a)F(1\odot a)F(\alpha^\odot)\theta_{M\otimes M,A}\\
&=F(a)F(1\odot a)\theta_{M,M\odot A}(1\odot\theta_{M,A})\alpha^\odot\\
&=F(a)\theta_{M,A}\bigl(1\odot F(a)\theta_{M,A}\bigr)\alpha^\odot
\end{aligned}
$$

and $F(a)\theta_{M,A}(e\odot1)=F(a(e\odot1))\theta_{I,A}=F(\lambda^\odot_A)\theta_{I,A}=\lambda^\odot_{F(A)}$. The naturality of $\theta$ shows that $F$ preserves morphisms of modules.
:::

## Actions with right adjoints

:::{prf:theorem} Closed actions and enriched categories
:label: thm-closed-actions-and-enrichment

Let $\mathcal C$ be locally small and act on a locally small category $\mathcal A$. Suppose that for every object $A$ of $\mathcal A$ the functor $-\odot A\colon\mathcal C\to\mathcal A$ has a right adjoint $\mathcal H(A,-)$, with the counit $\mathrm{ev}\colon\mathcal H(A,B)\odot A\to B$.

1. The objects of $\mathcal A$ are the objects of a $\mathcal C$-category with the hom-objects $\mathcal H(A,B)$. The composition $\mathcal H(B,C)\otimes\mathcal H(A,B)\to\mathcal H(A,C)$ corresponds to

   $$
   \begin{aligned}
   (\mathcal H(B,C)\otimes\mathcal H(A,B))\odot A&\xrightarrow{\alpha^\odot}\mathcal H(B,C)\odot(\mathcal H(A,B)\odot A)\\
   &\xrightarrow{1\odot\mathrm{ev}}\mathcal H(B,C)\odot B\xrightarrow{\mathrm{ev}}C,
   \end{aligned}
   $$

   and the identity $I\to\mathcal H(A,A)$ corresponds to $\lambda^\odot_A$. The underlying category is isomorphic to $\mathcal A$.
1. Let $M$ be a monoid in $\mathcal C$ and let $A$ be an object of $\mathcal A$. The adjunction gives a bijection from the set of morphisms $M\odot A\to A$ that make $A$ an $M$-module to the set of morphisms of monoids $M\to\mathcal H(A,A)$.

:::

:::{prf:proof}
We omit the isomorphisms $\alpha^\odot$ and $\lambda^\odot$. Let $M_{\mathcal H}$ denote the composition and $j$ the identities, so that $\mathrm{ev}(M_{\mathcal H}\odot1)=\mathrm{ev}(1\odot\mathrm{ev})$ and $\mathrm{ev}(j_A\odot1)=1_A$.

(1) The proof of {prf:ref}`thm-closed-category-self-enriched` uses only these equations and the naturality of the action, so it applies here with $\odot$ in the place of the tensor product in the last factor. The isomorphism with the underlying category is given by the bijections $\mathcal A(A,B)\cong\mathcal A(I\odot A,B)\cong\mathcal C(I,\mathcal H(A,B))$.

(2) Let $a\colon M\odot A\to A$ correspond to $h\colon M\to\mathcal H(A,A)$, so $a=\mathrm{ev}(h\odot1)$. The morphisms $hm$ and $M_{\mathcal H}(h\otimes h)$ correspond to $a(m\odot1)$ and to

$$
\mathrm{ev}\,(1\odot\mathrm{ev})\,((h\otimes h)\odot1)=\mathrm{ev}\,(h\odot\mathrm{ev}(h\odot1))=a\,(1\odot a).
$$

The morphisms $he$ and $j_A$ correspond to $a(e\odot1)$ and to the identity. So $h$ is a morphism of monoids if and only if $a$ is the action of a module.
:::

:::{prf:example} Copies of objects, rings, and monads
:label: ex-actions-of-monoidal-categories

1. Let $\mathcal A$ be a locally small category with coproducts. The category of sets with the Cartesian product acts on $\mathcal A$, and $S\odot A$ is the coproduct of copies of $A$ indexed by the elements of $S$. The right adjoint of $-\odot A$ is $\mathcal A(A,-)$. A monoid in the category of sets is an ordinary monoid $M$, and by {prf:ref}`thm-closed-actions-and-enrichment`(2) an $M$-module in $\mathcal A$ is an object $A$ with a homomorphism from $M$ to the monoid of endomorphisms of $A$. For a group $M$ and the category of sets these are the sets with an action of $M$.
1. The action of $\mathcal C$ on itself from the left satisfies the condition of {prf:ref}`thm-closed-actions-and-enrichment` if and only if $\mathcal C$ is closed. In this case the theorem gives the enrichment of $\mathcal C$ in itself.
1. Let $\mathcal C$ be the category of abelian groups with the tensor product. A monoid in $\mathcal C$ is a ring $R$, and the left and right $R$-modules in $\mathcal C$ are the usual ones. For an $R$-module $N$ and an abelian group $X$ the group $X\otimes N$ is an $R$-module. This is an action of $\mathcal C$ on the category of $R$-modules, and $\mathcal H(N,N')$ is the group of homomorphisms $N\to N'$ of $R$-modules.
1. For every category $\mathcal A$ the category $\mathrm{End}(\mathcal A)^{\mathrm{rev}}$ acts on $\mathcal A$ by $F\odot A=F(A)$. The monoids in it are the monads on $\mathcal A$, and the modules over a monad are its algebras.
1. A strong monoidal functor $F\colon\mathcal C\to\mathcal D$ gives an action of $\mathcal C$ on $\mathcal D$ with $X\odot D=F(X)\otimes D$. If $\mathcal C$ acts on $\mathcal A$ and $\mathcal J$ is a category, then $\mathcal C$ acts on the category of functors $\mathcal J\to\mathcal A$ by $(X\odot G)(j)=X\odot G(j)$.

:::

% history

Janelidze and Kelly define an action of a monoidal category by a strong monoidal functor to the category of endofunctors and describe it by the functor $\odot$ with its coherence conditions and by a bicategory with two objects. They study when this functor has a right adjoint, and they call the construction of the enriched category from an action with right adjoints “often-rediscovered folklore” (Sections 1 and 2 of {cite}`JanelidzeKelly2001`). López Franco and Vasilakopoulou refer to Bénabou for the description by bicategories and treat enrichments without a symmetry of the monoidal category (Section 2 of {cite}`LopezFrancoVasilakopoulou2020`). Ostrik studies module categories over monoidal categories of representations and shows that many of them are categories of modules over a monoid {cite:p}`Ostrik2003`. According to Ostrik, the definition of a module category appears first in lectures of Bernstein and in work of Crane and Frenkel (Remark 3 of {cite}`Ostrik2003`). Douglas, Schommer-Pries, and Snyder show that the adjoint of an oplax or a lax functor of module categories is lax or oplax (Lemma 2.11 of {cite}`DouglasSchommerPriesSnyder2019`). Schwede and Shipley use that the modules over a monoid $R$ are the algebras over the monad $R\otimes-$ to construct a model structure on their category (Section 5 of {cite}`SchwedeShipley2000`). The creation of limits and colimits by monadic functors is treated in the book of Riehl (Theorem 5.6.5 of {cite}`Riehl2016`).

% formalisation-note

In Mathlib, actions of monoidal categories are in the folder `Mathlib/CategoryTheory/Monoidal/Action` by Robin Carlier, and modules over monoids are in `Mathlib/CategoryTheory/Monoidal/Mod.lean` by Kim Morrison, Paul Lezeau, and Robin Carlier. Mathlib also requires the equation of {prf:ref}`prop-actions-of-monoidal-categories-basic`(1) in the definition of an action. The links do not cover {prf:ref}`prop-linear-functors-basic`, {prf:ref}`thm-modules-over-monoid-objects`, {prf:ref}`rem-modules-and-linear-functors`, and {prf:ref}`thm-closed-actions-and-enrichment`.
