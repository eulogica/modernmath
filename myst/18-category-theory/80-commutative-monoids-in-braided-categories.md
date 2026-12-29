(sec-commutative-monoids-in-braided-categories)=
# Commutative monoids in braided categories

In a braided monoidal category the tensor product of two monoids is again a monoid, and one can say when a monoid is commutative. The commutative monoids of sets, the commutative algebras over a commutative ring, and the graded-commutative algebras are examples.

A monoid is commutative if and only if its multiplication is a homomorphism of monoids. So the commutative monoids are the monoids in the category of monoids. In a symmetric monoidal category the tensor product of commutative monoids is their coproduct, in the same way as the tensor product of two commutative rings is their coproduct in the category of commutative rings.

This page contains the following statements.

* {prf:ref}`thm-tensor-product-of-monoid-objects` constructs the tensor product of monoids, and {prf:ref}`prop-braided-functors-and-monoids` shows its compatibility with braided functors.
* {prf:ref}`def-commutative-monoid-object` introduces commutative monoids, and {prf:ref}`thm-eckmann-hilton-for-monoids` is the Eckmann–Hilton theorem for monoids.
* {prf:ref}`prop-functors-and-commutative-monoids` describes the action of functors on commutative monoids and commutative monoids as braided functors.
* {prf:ref}`prop-tensor-products-of-commutative-monoids` contains functor categories and tensor products of commutative monoids, {prf:ref}`rem-limits-of-commutative-monoids` describes their limits, and {prf:ref}`thm-coproducts-of-commutative-monoids` describes their coproducts.
* {prf:ref}`ex-commutative-monoid-objects` contains commutative monoids of sets, algebras, and graded algebras.

In what follows, $\mathcal C$ and $\mathcal D$ are braided monoidal categories with the braidings denoted by $c$. We omit the associators and unitors in proofs, as in {prf:ref}`cor-omission-of-associators`. The isomorphism $\tau_{X,X',Y,Y'}$ is that of {prf:ref}`thm-tensor-product-is-monoidal`, so it is $1_X\otimes c_{X',Y}\otimes1_{Y'}$ without the associators.

## Tensor products of monoids

:::{prf:theorem} Tensor product of monoids
:label: thm-tensor-product-of-monoid-objects

1. Let $A$ and $B$ be monoids in $\mathcal C$. Then $A\otimes B$ is a monoid with the multiplication and the unit

   $$
   \begin{aligned}
   (\mu_A\otimes\mu_B)\,\tau_{A,B,A,B}&\colon(A\otimes B)\otimes(A\otimes B)\to A\otimes B,\\
   (\eta_A\otimes\eta_B)\,\lambda_I^{-1}&\colon I\to A\otimes B.
   \end{aligned}
   $$
1. With this tensor product $\mathrm{Mon}(\mathcal C)$ is a monoidal category, and the forgetful functor $\mathrm{Mon}(\mathcal C)\to\mathcal C$ is strong monoidal with identities as comparison maps.
1. If $\mathcal C$ is symmetric, then the symmetry $c_{A,B}\colon A\otimes B\to B\otimes A$ is a homomorphism for all monoids $A$ and $B$, and $\mathrm{Mon}(\mathcal C)$ is a symmetric monoidal category.

The dual statements hold for comonoids: the comultiplication of $C\otimes D$ is the composite of $\Delta_C\otimes\Delta_D$ and $\tau_{C,C,D,D}$.
:::

:::{prf:proof}
(1) A monoid in $\mathcal C\times\mathcal C$ is a pair of monoids in $\mathcal C$. The tensor product $\otimes\colon\mathcal C\times\mathcal C\to\mathcal C$ is a strong monoidal functor by {prf:ref}`thm-tensor-product-is-monoidal`(1). By {prf:ref}`thm-monoidal-functors-preserve-monoids`(1) it sends $(A,B)$ to a monoid with the given structure, and it sends pairs of homomorphisms to homomorphisms.

(2) By (1) the tensor product is a functor on $\mathrm{Mon}(\mathcal C)$. The structural isomorphisms are monoidal natural transformations by {prf:ref}`thm-tensor-product-is-monoidal`(2), so their components at monoids are homomorphisms by {prf:ref}`thm-monoidal-functors-preserve-monoids`(2). Here $I$ is the monoid of {prf:ref}`prop-monoid-objects-basic`(3). The axioms hold because they hold in $\mathcal C$.

(3) The symmetry is a monoidal natural transformation by {prf:ref}`thm-tensor-product-is-monoidal`(3), so again its components at monoids are homomorphisms.

The dual statements are the statements for $\mathcal C^{\mathrm{op}}$ with the braiding of {prf:ref}`prop-reversed-braidings`(2): the morphism of $\mathcal C$ that corresponds to $1_C\otimes c_{D,C}\otimes1_D$ in $\mathcal C^{\mathrm{op}}$ is $1_C\otimes c_{C,D}\otimes1_D\colon C\otimes C\otimes D\otimes D\to C\otimes D\otimes C\otimes D$.
:::

If the braiding is not a symmetry, there is a second multiplication on $A\otimes B$, which uses the inverse braiding of {prf:ref}`prop-reversed-braidings`(1).

:::{prf:proposition} Braided functors and tensor products of monoids
:label: prop-braided-functors-and-monoids

Let $F\colon\mathcal C\to\mathcal D$ be a braided lax monoidal functor, and let $A$ and $B$ be monoids in $\mathcal C$. Then $\mu^F_{A,B}\colon FA\otimes FB\to F(A\otimes B)$ and $e^F\colon I\to F(I)$ are homomorphisms of monoids. So $\mathrm{Mon}(F)\colon\mathrm{Mon}(\mathcal C)\to\mathrm{Mon}(\mathcal D)$ is a lax monoidal functor with the comparison maps of $F$. It is strong monoidal if $F$ is, and it is braided if $\mathcal C$ and $\mathcal D$ are symmetric.
:::

:::{prf:proof}
Let $\mu^F_{X_1,\dots,X_4}\colon FX_1\otimes\dots\otimes FX_4\to F(X_1\otimes\dots\otimes X_4)$ be the composite of comparison maps, which does not depend on the order in which they are applied. Since $F$ is braided, $F(1\otimes c_{B,A}\otimes1)\,\mu^F_{A,B,A,B}=\mu^F_{A,A,B,B}\,(1\otimes c_{FB,FA}\otimes1)$. Let $m=(\mu_A\otimes\mu_B)\,\tau$ be the multiplication of $A\otimes B$. Then

$$
\begin{aligned}
&F(m)\,\mu^F_{A\otimes B,A\otimes B}\,(\mu^F_{A,B}\otimes\mu^F_{A,B})\\
&\quad=F(\mu_A\otimes\mu_B)\,F(1\otimes c_{B,A}\otimes1)\,\mu^F_{A,B,A,B}\\
&\quad=F(\mu_A\otimes\mu_B)\,\mu^F_{A,A,B,B}\,(1\otimes c_{FB,FA}\otimes1)\\
&\quad=\mu^F_{A,B}\,\bigl(F(\mu_A)\mu^F_{A,A}\otimes F(\mu_B)\mu^F_{B,B}\bigr)\,(1\otimes c_{FB,FA}\otimes1),
\end{aligned}
$$

so $\mu^F_{A,B}$ is compatible with the multiplications. The unit of $F(A\otimes B)$ is $F(\eta_A\otimes\eta_B)e^F$, and $\mu^F_{A,B}(F(\eta_A)e^F\otimes F(\eta_B)e^F)=F(\eta_A\otimes\eta_B)\,\mu^F_{I,I}\,(e^F\otimes e^F)$ is the same morphism, because $\mu^F_{I,I}(e^F\otimes1)=1$ without the unitors. The morphism $e^F$ is the unit of the monoid $F(I)$, so it is a homomorphism by {prf:ref}`prop-monoid-objects-basic`(3). The equations for a lax monoidal functor and for a braided one hold because they hold for $F$.
:::

## Commutative monoids

:::{prf:definition} Commutative monoid in a braided category
:label: def-commutative-monoid-object

A monoid $(A,\mu,\eta)$ in $\mathcal C$ is *commutative* if $\mu\,c_{A,A}=\mu$. The full subcategory of $\mathrm{Mon}(\mathcal C)$ of the commutative monoids is denoted by $\mathrm{CMon}(\mathcal C)$. A comonoid $(C,\Delta,\epsilon)$ is *cocommutative* if $c_{C,C}\,\Delta=\Delta$.
:::

Since $\mu\,c_{A,A}=\mu$ if and only if $\mu=\mu\,c_{A,A}^{-1}$, a monoid is commutative for the braiding $c$ if and only if it is commutative for the inverse braiding.

:::{prf:theorem} Eckmann–Hilton theorem for monoids
:label: thm-eckmann-hilton-for-monoids

Let $(A,\mu,\eta)$ be a monoid in $\mathcal C$, and let $\nu\colon A\otimes A\to A$ and $\iota\colon I\to A$ be morphisms with $\nu(\iota\otimes1_A)=\lambda_A$ and $\nu(1_A\otimes\iota)=\rho_A$. If $\nu$ and $\iota$ are homomorphisms of monoids for $\mu$ and $\eta$, then $\nu=\mu$ and $\iota=\eta$, and $(A,\mu,\eta)$ is commutative.

Conversely, a monoid $(A,\mu,\eta)$ is commutative if and only if $\mu\colon A\otimes A\to A$ is a homomorphism of monoids. So the functor $\mathrm{CMon}(\mathcal C)\to\mathrm{Mon}(\mathrm{Mon}(\mathcal C))$ that sends $(A,\mu,\eta)$ to the monoid $(A,\mu,\eta)$ with the multiplication $\mu$ and the unit $\eta$ is an isomorphism of categories.
:::

:::{prf:proof}
The unit of the monoid $I$ is the identity, so $\iota=\eta$. The morphism $\nu$ is compatible with the multiplications, that is,

$$
\nu\,(\mu\otimes\mu)\,(1\otimes c_{A,A}\otimes1)=\mu\,(\nu\otimes\nu)\colon A\otimes A\otimes A\otimes A\to A.
$$

We compose both sides with $1\otimes\eta\otimes\eta\otimes1\colon A\otimes A\to A\otimes A\otimes A\otimes A$. By naturality and {prf:ref}`prop-braiding-equations`(1) we have $c_{A,A}(\eta\otimes\eta)=\eta\otimes\eta$, so the left side becomes $\nu$ and the right side becomes $\mu$. Hence $\nu=\mu$. We compose both sides with $\eta\otimes1\otimes1\otimes\eta$. The left side becomes $\nu\,c_{A,A}$ and the right side becomes $\mu$. Hence $\mu\,c_{A,A}=\mu$.

If $\mu$ is a homomorphism, then the first part with $\nu=\mu$ shows that $A$ is commutative. Let $A$ be commutative. By associativity

$$
\mu(\mu\otimes\mu)(1\otimes c_{A,A}\otimes1)=\mu(\mu\otimes1)(1\otimes\mu c_{A,A}\otimes1)=\mu(\mu\otimes1)(1\otimes\mu\otimes1)=\mu(\mu\otimes\mu),
$$

and $\mu(\eta\otimes\eta)=\eta$, so $\mu$ is a homomorphism. The morphism $\eta$ is a homomorphism by {prf:ref}`prop-monoid-objects-basic`(3). The last statement follows, since by the first part every monoid in $\mathrm{Mon}(\mathcal C)$ has this form.
:::

:::{prf:proposition} Functors and commutative monoids
:label: prop-functors-and-commutative-monoids

1. If $F\colon\mathcal C\to\mathcal D$ is a braided lax monoidal functor and $A$ is a commutative monoid in $\mathcal C$, then $FA$ is a commutative monoid. This gives a functor $\mathrm{CMon}(F)\colon\mathrm{CMon}(\mathcal C)\to\mathrm{CMon}(\mathcal D)$, and it is compatible with composition and with monoidal natural transformations.
1. Let $F$ be a braided strong monoidal functor. If $F$ is fully faithful, then so is $\mathrm{CMon}(F)$. If $F$ has a right adjoint $G$ for which the lax monoidal structure of {prf:ref}`thm-monoidal-adjunctions`(2) is braided, then $\mathrm{CMon}(G)$ is a right adjoint of $\mathrm{CMon}(F)$, and if $F$ is moreover an equivalence of categories, then so is $\mathrm{CMon}(F)$.
1. The isomorphism of {prf:ref}`prop-monoids-as-monoidal-functors` restricts to an isomorphism from the category of braided lax monoidal functors $\mathbf1\to\mathcal C$ to $\mathrm{CMon}(\mathcal C)$.

:::

:::{prf:proof}
(1) We have $F(\mu)\,\mu^F\,c_{FA,FA}=F(\mu)\,F(c_{A,A})\,\mu^F=F(\mu)\,\mu^F$. The other statements follow from {prf:ref}`thm-monoidal-functors-preserve-monoids`, because $\mathrm{CMon}$ is a full subcategory of $\mathrm{Mon}$.

(2) If $F$ is fully faithful, then so is $\mathrm{Mon}(F)$ by {prf:ref}`thm-monoidal-functors-preserve-monoids`, and hence so is its restriction to the full subcategories. If $G$ is braided, then $\mathrm{Mon}(F)$ and $\mathrm{Mon}(G)$ preserve commutative monoids by (1), so the adjunction of {prf:ref}`thm-monoidal-functors-preserve-monoids`(4) restricts to the full subcategories. If $F$ is an equivalence of categories, then the unit and the counit are isomorphisms, and so are those of the restriction.

(3) For a lax monoidal functor $F\colon\mathbf1\to\mathcal C$ with the monoid $A=F(*)$ the condition of {prf:ref}`def-braided-monoidal-functor` is $\mu=\mu\,c_{A,A}$.
:::

By {prf:ref}`prop-braided-functors`(3) the right adjoint $G$ of a braided strong monoidal functor is always braided. So the condition on $G$ in {prf:ref}`prop-functors-and-commutative-monoids`(2) holds for every right adjoint.

:::{prf:proposition} Functor categories and tensor products
:label: prop-tensor-products-of-commutative-monoids

1. Let $\mathcal J$ be a category. The isomorphism of {prf:ref}`prop-monoids-in-functor-categories` restricts to an isomorphism $\mathrm{CMon}(\mathcal C^{\mathcal J})\cong\mathrm{CMon}(\mathcal C)^{\mathcal J}$.
1. If $\mathcal C$ is symmetric and $A$ and $B$ are commutative monoids, then the monoid $A\otimes B$ of {prf:ref}`thm-tensor-product-of-monoid-objects` is commutative.

:::

:::{prf:proof}
(1) The braiding of $\mathcal C^{\mathcal J}$ is defined at every object of $\mathcal J$, so a monoid in $\mathcal C^{\mathcal J}$ is commutative if and only if its values are.

(2) By the first equation of {prf:ref}`thm-tensor-product-is-monoidal`(3) we have

$$
\begin{aligned}
(\mu_A\otimes\mu_B)\,\tau_{A,B,A,B}\,c_{A\otimes B,A\otimes B}&=(\mu_A\otimes\mu_B)(c_{A,A}\otimes c_{B,B})\,\tau_{A,B,A,B}\\
&=(\mu_A\otimes\mu_B)\,\tau_{A,B,A,B}.
\end{aligned}
$$

:::

:::{prf:remark} Limits and the monoidal structure
:label: rem-limits-of-commutative-monoids

The forgetful functor $\mathrm{CMon}(\mathcal C)\to\mathcal C$ creates all limits. By {prf:ref}`thm-limits-of-monoid-objects` it suffices to show that a limit $L$ in $\mathrm{Mon}(\mathcal C)$ of commutative monoids $A_j$ is commutative, and for the projections $\pi_j$ we have

$$
\pi_j\,\mu_L\,c_{L,L}=\mu_{A_j}(\pi_j\otimes\pi_j)\,c_{L,L}=\mu_{A_j}\,c_{A_j,A_j}(\pi_j\otimes\pi_j)=\mu_{A_j}(\pi_j\otimes\pi_j)=\pi_j\,\mu_L.
$$

The unit object $I$ is a commutative monoid, because $c_{I,I}=1$. So if $\mathcal C$ is symmetric, then by {prf:ref}`prop-tensor-products-of-commutative-monoids`(2) and {prf:ref}`prop-constructions-of-monoidal-categories`(1) the category $\mathrm{CMon}(\mathcal C)$ is a symmetric monoidal category with the tensor product of $\mathrm{Mon}(\mathcal C)$.
:::

:::{prf:theorem} Coproducts of commutative monoids
:label: thm-coproducts-of-commutative-monoids

Let $\mathcal C$ be a symmetric monoidal category, and let $A$ and $B$ be commutative monoids in $\mathcal C$. The morphisms

$$
i_A=(1_A\otimes\eta_B)\,\rho_A^{-1}\colon A\to A\otimes B,\qquad i_B=(\eta_A\otimes1_B)\,\lambda_B^{-1}\colon B\to A\otimes B
$$

are homomorphisms, and $A\otimes B$ with $i_A$ and $i_B$ is a coproduct of $A$ and $B$ in $\mathrm{CMon}(\mathcal C)$. For homomorphisms $f\colon A\to E$ and $g\colon B\to E$ to a commutative monoid $E$ the corresponding homomorphism is $\mu_E(f\otimes g)\colon A\otimes B\to E$. The monoid $I$ is an initial object, so $\mathrm{CMon}(\mathcal C)$ has all finite coproducts.
:::

:::{prf:proof}
The morphisms $\eta_A$ and $\eta_B$ are homomorphisms by {prf:ref}`prop-monoid-objects-basic`(3), and tensor products of homomorphisms and the unitors are homomorphisms by {prf:ref}`thm-tensor-product-of-monoid-objects`. So $i_A$ and $i_B$ are homomorphisms. The morphism $\mu_E$ is a homomorphism by {prf:ref}`thm-eckmann-hilton-for-monoids`, so $\mu_E(f\otimes g)$ is one. We have $\mu_E(f\otimes g)i_A=\mu_E(f\otimes\eta_E)=f$ and similarly $\mu_E(f\otimes g)i_B=g$. For the uniqueness, the composite

$$
A\otimes B\xrightarrow{i_A\otimes i_B}(A\otimes B)\otimes(A\otimes B)\to A\otimes B
$$

with the multiplication of $A\otimes B$ is $(\mu_A\otimes\mu_B)(1\otimes c_{B,A}\otimes1)(1\otimes\eta_B\otimes\eta_A\otimes1)=(\mu_A\otimes\mu_B)(1\otimes\eta_A\otimes\eta_B\otimes1)=1$. So a homomorphism $h\colon A\otimes B\to E$ satisfies $h=\mu_E(hi_A\otimes hi_B)$, and it is determined by $hi_A$ and $hi_B$. The monoid $I$ is commutative, because $c_{I,I}=1$, and it is initial by {prf:ref}`prop-monoid-objects-basic`(3).
:::

:::{prf:example} Commutative algebras and graded algebras
:label: ex-commutative-monoid-objects

1. The commutative monoids in $\mathbf{Set}$ with the Cartesian product are the usual commutative monoids. By {prf:ref}`thm-coproducts-of-commutative-monoids` the product $M\times N$ of two commutative monoids is also their coproduct.
1. Let $R$ be a commutative ring. The commutative monoids in the category of $R$-modules are the commutative $R$-algebras. The monoid $A\otimes B$ of {prf:ref}`thm-tensor-product-of-monoid-objects` is the algebra $A\otimes_RB$ with $(a\otimes b)(a'\otimes b')=aa'\otimes bb'$, and for commutative algebras it is the coproduct.
1. Let $k$ be a field. The monoids in the category of $\mathbb Z$-graded vector spaces over $k$ are the graded algebras. For the symmetry $c(v\otimes w)=(-1)^{ab}w\otimes v$ with $v\in V_a$ and $w\in W_b$ the commutative ones are the algebras with $vw=(-1)^{ab}wv$, and the multiplication on $A\otimes B$ is $(a\otimes b)(a'\otimes b')=(-1)^{pq}aa'\otimes bb'$ for $b$ of degree $p$ and $a'$ of degree $q$.

:::

% history

Majid proves by a graphical calculation that the tensor product of two algebras in a braided category is an algebra, as a generalisation of the tensor product of superalgebras (Lemma 2.1 of {cite}`Majid1994`). López Franco and Vasilakopoulou recall that the monoids and the comonoids in a braided monoidal category form monoidal categories (Section 2.5 of {cite}`LopezFrancoVasilakopoulou2020`). The definition of commutative monoids follows Johnson and Yau (Definition 1.2.29 of {cite}`JohnsonYau2020`). Müger recalls the Eckmann–Hilton argument for sets with two multiplications and derives from it that the endomorphisms of the unit object of a monoidal category commute (Section 1.2 of {cite}`Mueger2010`). Brandenburg notes that the tensor product of two commutative monoids in a symmetric monoidal category is their coproduct (Remark 4.1.5 of {cite}`Brandenburg2014`).

% formalisation-note

In Mathlib, the tensor product of monoids is in `Mathlib/CategoryTheory/Monoidal/Mon.lean`, and commutative monoids are in `Mathlib/CategoryTheory/Monoidal/CommMon_.lean`, both by Kim Morrison. Cocommutative comonoids are by Jacob Reinhold in `Mathlib/CategoryTheory/Monoidal/CommComon_.lean`. Of {prf:ref}`thm-eckmann-hilton-for-monoids` the links cover only the statement that the multiplication of a commutative monoid is a homomorphism, and they do not cover {prf:ref}`thm-coproducts-of-commutative-monoids` or the symmetry of the category of comonoids in {prf:ref}`thm-tensor-product-of-monoid-objects`. Some structures in {prf:ref}`thm-tensor-product-of-monoid-objects`, {prf:ref}`prop-braided-functors-and-monoids`, and {prf:ref}`prop-tensor-products-of-commutative-monoids` are instances without names in Mathlib.
