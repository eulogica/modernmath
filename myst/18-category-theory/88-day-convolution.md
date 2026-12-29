(sec-day-convolution)=
# Day convolution

Day convolution is a tensor product of functors defined on a monoidal category. The value of the convolution of two functors at an object is a colimit of tensor products of values of the two functors, over all ways to map a tensor product of two objects to the given object. This generalises the convolution of functions on a monoid and the tensor product of graded objects.

The monoids for Day convolution are the lax monoidal functors. With Day convolution the category of presheaves on a small monoidal category is a closed monoidal category, and strong monoidal functors to a cocomplete monoidal category whose tensor product preserves colimits in each variable extend to it.

This page contains the following statements.

* {prf:ref}`def-day-convolution` introduces Day convolution, and {prf:ref}`prop-day-convolution-basic` contains the formula by coends and the convolution of representable functors.
* {prf:ref}`prop-kan-extensions-and-external-products` is about left Kan extensions and external products.
* {prf:ref}`thm-day-convolution-monoidal-category` constructs the monoidal category of functors, and {prf:ref}`thm-day-convolution-closed` its internal homs.
* {prf:ref}`thm-monoids-for-day-convolution` identifies the monoids with the lax monoidal functors.
* {prf:ref}`thm-day-convolution-of-presheaves` extends strong monoidal functors to the category of presheaves.
* {prf:ref}`ex-day-convolution` contains graded objects, sets over a monoid, and functions on a monoid.

In what follows, $\kappa$ is an infinite cardinal, $\mathcal A$ is a monoidal category with fewer than $\kappa$ morphisms, and $\mathcal V$ is a locally small monoidal category. We suppose that $\mathcal V$ has the colimits of all functors on categories with fewer than $\kappa$ morphisms and that the functors $X\otimes-$ and $-\otimes X$ preserve these colimits for all objects $X$. For a small category $\mathcal A$ this holds for example if $\mathcal V$ is cocomplete and the functors $X\otimes-$ and $-\otimes X$ preserve all colimits. For a category $\mathcal A$ with finitely many morphisms finite colimits suffice. We write $I$ for the unit objects of $\mathcal A$ and of $\mathcal V$ and $\mathcal V^{\mathcal A}$ for the category of functors $\mathcal A\to\mathcal V$. For a set $S$ and an object $v$ of $\mathcal V$ let $S\cdot v$ be the coproduct of copies of $v$ indexed by $S$.

## Convolution of functors

:::{prf:definition} Day convolution
:label: def-day-convolution

The *external product* of two functors $F\colon\mathcal J\to\mathcal V$ and $G\colon\mathcal K\to\mathcal V$ is the functor $F\boxtimes G\colon\mathcal J\times\mathcal K\to\mathcal V$ with $(j,k)\mapsto F(j)\otimes G(k)$. A *Day convolution* of $F,G\in\mathcal V^{\mathcal A}$ is a pointwise left Kan extension $F*G\colon\mathcal A\to\mathcal V$ of $F\boxtimes G$ along the functor $\otimes\colon\mathcal A\times\mathcal A\to\mathcal A$. So it comes with morphisms

$$
\omega_{a,b}\colon F(a)\otimes G(b)\to(F*G)(a\otimes b),
$$

natural in $a$ and $b$. A *unit for Day convolution* is a pointwise left Kan extension $J\colon\mathcal A\to\mathcal V$ of the functor $\mathbf1\to\mathcal V$ with value $I$ along the functor $\mathbf1\to\mathcal A$ with value $I$, where $\mathbf1$ is the category with one object and one morphism. It comes with a morphism $\iota\colon I\to J(I)$.
:::

:::{prf:proposition} Coend formula and representable functors
:label: prop-day-convolution-basic

Let $F,G,H\in\mathcal V^{\mathcal A}$.

1. A Day convolution $F*G$ and a unit $J$ exist, and

   $$
   (F*G)(c)\cong\int^{a,b}\mathcal A(a\otimes b,c)\cdot\bigl(F(a)\otimes G(b)\bigr),\qquad J(c)\cong\mathcal A(I,c)\cdot I.
   $$
1. Composition with $\omega$ is a bijection from the natural transformations $F*G\Rightarrow H$ to the families of morphisms $F(a)\otimes G(b)\to H(a\otimes b)$ that are natural in $a$ and $b$. Composition with $\iota$ is a bijection from the natural transformations $J\Rightarrow H$ to the morphisms $I\to H(I)$.
1. For objects $a$ and $b$ of $\mathcal A$ and $v$ and $w$ of $\mathcal V$ there is an isomorphism

   $$
   \bigl(\mathcal A(a,-)\cdot v\bigr)*\bigl(\mathcal A(b,-)\cdot w\bigr)\cong\mathcal A(a\otimes b,-)\cdot(v\otimes w).
   $$

:::

:::{prf:proof}
(1) A functor $K\colon\mathcal J\to\mathcal A$ on a category $\mathcal J$ with fewer than $\kappa$ morphisms gives categories $K\downarrow c$ with fewer than $\kappa$ morphisms. So the colimits in the definition of the pointwise left Kan extensions $F*G$ and $J$ exist. The coproducts indexed by the sets of morphisms of $\mathcal A$ exist too, and the formulas are those of {prf:ref}`prop-kan-coend`. For the unit the coend is over a category with one morphism.

(2) A pointwise left Kan extension is a left Kan extension by {prf:ref}`thm-pointwise-kan`, and this is its universal property.

(3) Since the tensor product of $\mathcal V$ preserves coproducts, $(\mathcal A(a,a')\cdot v)\otimes(\mathcal A(b,b')\cdot w)\cong(\mathcal A(a,a')\times\mathcal A(b,b'))\cdot(v\otimes w)$. So by (2) and the Yoneda lemma for the category $\mathcal A\times\mathcal A$ the natural transformations from the left side to $H$ correspond to the morphisms $v\otimes w\to H(a\otimes b)$. By the Yoneda lemma for $\mathcal A$ the same holds for the right side.
:::

:::{prf:proposition} Kan extensions and external products
:label: prop-kan-extensions-and-external-products

Let $K\colon\mathcal J\to\mathcal J'$ be a functor between categories with fewer than $\kappa$ morphisms, and let $\widehat F\colon\mathcal J'\to\mathcal V$ with $\eta\colon F\Rightarrow\widehat FK$ be a pointwise left Kan extension of $F\colon\mathcal J\to\mathcal V$ along $K$. For every functor $G\colon\mathcal K\to\mathcal V$ on a small category $\mathcal K$ the functor $\widehat F\boxtimes G$ with the morphisms $\eta_j\otimes1_{G(k)}$ is a pointwise left Kan extension of $F\boxtimes G$ along $K\times1_{\mathcal K}$, and $G\boxtimes\widehat F$ with the morphisms $1_{G(k)}\otimes\eta_j$ is a pointwise left Kan extension of $G\boxtimes F$ along $1_{\mathcal K}\times K$.
:::

:::{prf:proof}
Let $j'$ be an object of $\mathcal J'$ and $k$ an object of $\mathcal K$. The category $(K\times1)\downarrow(j',k)$ is the product of the categories $K\downarrow j'$ and $\mathcal K/k$. We show that the functor

$$
T\colon K\downarrow j'\to(K\downarrow j')\times(\mathcal K/k),\qquad x\mapsto(x,1_k),
$$

is final. For an object $(y,v)$ of the product, with $v\colon l\to k$, a morphism from $(y,v)$ to $T(x)$ consists of a morphism $y\to x$ and of the unique morphism $v\to1_k$ of $\mathcal K/k$. So the category of these morphisms is the category of objects under $y$, which has the initial object $1_y$ and is therefore connected. By {prf:ref}`thm-final-functor-colimits` it suffices to consider the diagram on $K\downarrow j'$ with the values $F(j)\otimes G(k)$. The morphisms $\widehat F(u)\eta_j\colon F(j)\to\widehat F(j')$ form a colimit cone. The functor $-\otimes G(k)$ preserves it, because $K\downarrow j'$ has fewer than $\kappa$ morphisms. The other statement is similar.
:::

## The monoidal category of functors

:::{prf:theorem} Day convolution is a tensor product
:label: thm-day-convolution-monoidal-category

The category $\mathcal V^{\mathcal A}$ is a monoidal category with the tensor product $F*G$ and the unit object $J$. The associator $\alpha^*$ and the unitors $\lambda^*$ and $\rho^*$ are characterised by the equations

$$
\begin{aligned}
(F*(G*H))(\alpha_{a,b,c})\,\alpha^*\,\omega_{a\otimes b,c}\,(\omega_{a,b}\otimes1)&=\omega_{a,b\otimes c}\,(1\otimes\omega_{b,c})\,\alpha,\\
F(\lambda_a)\,\lambda^*\,\omega_{I,a}\,(\iota\otimes1)=\lambda_{F(a)},\qquad F(\rho_a)\,\rho^*\,\omega_{a,I}\,(1\otimes\iota)&=\rho_{F(a)}.
\end{aligned}
$$

If $\mathcal A$ and $\mathcal V$ are braided, then $\mathcal V^{\mathcal A}$ is braided with the braiding $c^*$ that is characterised by

$$
(G*F)(c_{a,b})\,c^*_{F,G}\,\omega_{a,b}=\omega_{b,a}\,c_{F(a),G(b)}.
$$

If $\mathcal A$ and $\mathcal V$ are symmetric, then so is $\mathcal V^{\mathcal A}$.
:::

:::{prf:proof}
By {prf:ref}`prop-day-convolution-basic`(2) the convolution is a functor in both variables, and $\omega$ is natural in $F$ and $G$.

Let $E\in\mathcal V^{\mathcal A}$. By {prf:ref}`prop-kan-extensions-and-external-products` the functor $(F*G)\boxtimes H$ is a left Kan extension of $(F\boxtimes G)\boxtimes H$. So the natural transformations $(F*G)*H\Rightarrow E$ correspond to the natural families of morphisms

$$
(F(a)\otimes G(b))\otimes H(c)\to E((a\otimes b)\otimes c)
$$

by composition with $\omega_{a\otimes b,c}(\omega_{a,b}\otimes1)$. In the same way the natural transformations $F*(G*H)\Rightarrow E$ correspond to the natural families $F(a)\otimes(G(b)\otimes H(c))\to E(a\otimes(b\otimes c))$. The associators of $\mathcal A$ and $\mathcal V$ give a bijection between these two kinds of families, which is natural in $E$. So there is a unique isomorphism $\alpha^*$ that satisfies the first equation. Similarly the natural transformations $J*F\Rightarrow E$ correspond to the natural families $I\otimes F(a)\to E(I\otimes a)$, by composition with $\omega_{I,a}(\iota\otimes1)$, and so to the natural transformations $F\Rightarrow E$. This gives $\lambda^*$, and $\rho^*$ is similar.

A natural transformation from a product of four functors in any bracketing is determined by its composites with the analogous universal families, by repeated application of {prf:ref}`prop-kan-extensions-and-external-products`. For both sides of the pentagon identity these composites are equal by the pentagon identities in $\mathcal A$ and in $\mathcal V$. The triangle identity follows in the same way from the triangle identities in $\mathcal A$ and in $\mathcal V$.

Let $\mathcal A$ and $\mathcal V$ be braided. The equation for $c^*$ defines a natural isomorphism, since the morphisms $c_{a,b}$ and $c_{F(a),G(b)}$ are natural isomorphisms. We verify the equation for $c^*_{F,G*H}$ and omit the associators. We write $\omega_{a,b,c}$ for the universal families for three functors, and for $f\colon x\to y$ in $\mathcal A$ we write $f_\ast$ for the value at $f$ of a convolution. By the naturality of the braiding of $\mathcal V$

$$
c^*_{F,G*H}\,\omega_{a,b,c}=(c_{a,b\otimes c}^{-1})_\ast\,\omega_{b,c,a}\,c_{F(a),G(b)\otimes H(c)}.
$$

On the other hand

$$
\begin{aligned}
&(1*c^*_{F,H})(c^*_{F,G}*1)\,\omega_{a,b,c}\\
&\quad=(c_{a,b}^{-1}\otimes1)_\ast\,(1\otimes c_{a,c}^{-1})_\ast\,\omega_{b,c,a}\,(1\otimes c_{F(a),H(c)})(c_{F(a),G(b)}\otimes1).
\end{aligned}
$$

The two expressions are equal by the equations for the braidings of $\mathcal A$ and of $\mathcal V$. The other equation of {prf:ref}`def-braided-monoidal-category` is similar. If the two braidings are symmetries, then $c^*_{G,F}\,c^*_{F,G}\,\omega_{a,b}=(c_{a,b}^{-1})_\ast(c_{b,a}^{-1})_\ast\,\omega_{a,b}=\omega_{a,b}$.
:::

:::{prf:theorem} Internal homs for Day convolution
:label: thm-day-convolution-closed

Let $\mathcal V$ be closed, and suppose that it has the limits of all functors on categories with fewer than $\kappa$ morphisms. Then $\mathcal V^{\mathcal A}$ with Day convolution is closed, and

$$
[F,G](c)=\int_a[F(a),G(c\otimes a)].
$$

:::

:::{prf:proof}
The ends exist, because by {prf:ref}`prop-ends-as-limits` they are limits of functors on a category with fewer than $\kappa$ morphisms, and they are functors of $c$. The natural transformations $H*F\Rightarrow G$ correspond to the families of morphisms $H(c)\otimes F(a)\to G(c\otimes a)$ that are natural in $c$ and $a$. These correspond to the families of morphisms $H(c)\to[F(a),G(c\otimes a)]$ that are natural in $c$ and that form a wedge in the variable $a$. By the universal property of the end these are the natural transformations $H\Rightarrow[F,G]$. All bijections are natural in $H$.
:::

:::{prf:theorem} Monoids for Day convolution
:label: thm-monoids-for-day-convolution

Let $F\in\mathcal V^{\mathcal A}$. The formulas

$$
\mu^F_{a,b}=\mu\,\omega_{a,b}\colon F(a)\otimes F(b)\to F(a\otimes b),\qquad e^F=\eta_I\,\iota\colon I\to F(I)
$$

define a bijection from the structures $(\mu\colon F*F\Rightarrow F,\ \eta\colon J\Rightarrow F)$ of a monoid for Day convolution to the structures of a lax monoidal functor on $F$. The homomorphisms of monoids are the monoidal natural transformations. If $\mathcal A$ and $\mathcal V$ are braided, then the commutative monoids correspond to the braided lax monoidal functors.
:::

:::{prf:proof}
The formulas define bijections for the data by {prf:ref}`prop-day-convolution-basic`(2). By the proof of {prf:ref}`thm-day-convolution-monoidal-category` we can compare the two sides of every axiom after composition with the universal families. We have

$$
\begin{aligned}
\mu(\mu*1)\,\omega_{a\otimes b,c}(\omega_{a,b}\otimes1)&=\mu^F_{a\otimes b,c}(\mu^F_{a,b}\otimes1),\\
F(\alpha_{a,b,c})\,\mu(1*\mu)\,\alpha^*\,\omega_{a\otimes b,c}(\omega_{a,b}\otimes1)&=\mu(1*\mu)\,\omega_{a,b\otimes c}(1\otimes\omega_{b,c})\,\alpha\\
&=\mu^F_{a,b\otimes c}(1\otimes\mu^F_{b,c})\,\alpha.
\end{aligned}
$$

So the associative law for $\mu$ is the axiom of a lax monoidal functor for the associators. The unit laws are compared in the same way. A natural transformation $\theta\colon F\Rightarrow G$ satisfies $\theta\mu=\mu(\theta*\theta)$ if and only if $\theta_{a\otimes b}\,\mu^F_{a,b}=\mu^G_{a,b}(\theta_a\otimes\theta_b)$, and similarly for the units. Finally, $F(c_{a,b})\,\mu\,c^*\,\omega_{a,b}=\mu\,\omega_{b,a}\,c_{F(a),F(b)}=\mu^F_{b,a}\,c_{F(a),F(b)}$, so $\mu c^*=\mu$ is the equation of a braided functor.
:::

## Presheaves

:::{prf:theorem} Convolution of presheaves and monoidal functors
:label: thm-day-convolution-of-presheaves

Let $\widehat{\mathcal A}=\mathbf{Set}^{\mathcal A^{\mathrm{op}}}$ be the category of presheaves on $\mathcal A$, with the Day convolution for the monoidal category $\mathcal A^{\mathrm{op}}$ and the Cartesian product of sets.

1. The Yoneda embedding $y\colon\mathcal A\to\widehat{\mathcal A}$ is a strong monoidal functor.
1. Suppose that $\mathcal V$ is cocomplete and that the functors $X\otimes-$ and $-\otimes X$ preserve all colimits. Let $T\colon\mathcal A\to\mathcal V$ be a strong monoidal functor. The colimit-preserving functor $T_!\colon\widehat{\mathcal A}\to\mathcal V$ with $T_!y\cong T$ of {prf:ref}`thm-free-cocompletion` has exactly one structure of a strong monoidal functor for which this isomorphism is monoidal.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-day-convolution-basic`(3) for one-element sets $v$ and $w$ there is an isomorphism $y(a)*y(b)\cong y(a\otimes b)$. It corresponds to the family of maps $\mathcal A(a',a)\times\mathcal A(b',b)\to\mathcal A(a'\otimes b',a\otimes b)$ with $(f,g)\mapsto f\otimes g$. The unit is $J=\mathcal A(-,I)=y(I)$. The axioms of a monoidal functor can be verified for these families. For the associators, both sides send $(f,g,h)$ to $\alpha((f\otimes g)\otimes h)=(f\otimes(g\otimes h))\alpha$.

(2) By {prf:ref}`thm-free-cocompletion` the functor $T_!$ is left adjoint to the functor $N$ with $N(v)=\mathcal V(T-,v)$. The maps

$$
\mathcal V(T(a),v)\times\mathcal V(T(b),w)\to\mathcal V(T(a\otimes b),v\otimes w),\qquad(f,g)\mapsto(f\otimes g)(\mu^T_{a,b})^{-1},
$$

are natural in $a$ and $b$. So they define natural transformations $N(v)*N(w)\Rightarrow N(v\otimes w)$, and with the element $(e^T)^{-1}$ of $\mathcal V(T(I),I)$ they make $N$ a lax monoidal functor. The axioms hold by the axioms for $T$. By {prf:ref}`thm-monoidal-adjunctions` the functor $T_!$ is oplax monoidal, with comparison maps $\delta\colon T_!(P*Q)\to T_!P\otimes T_!Q$ and $T_!(J)\to I$.

We compute them on representable presheaves with $T_!y\cong T$. The unit $y(a)\to NT_!y(a)$ of the adjunction corresponds to the element $1_{T(a)}$ of $\mathcal V(T(a),T(a))$. So by the characterisation of $\delta$ in {prf:ref}`thm-monoidal-adjunctions`(1) the comparison map $T(a\otimes b)\to T(a)\otimes T(b)$ is $(\mu^T_{a,b})^{-1}$, and the map $T(I)\to I$ is $(e^T)^{-1}$. In particular they are isomorphisms. The convolution of presheaves preserves colimits in each variable, because $\widehat{\mathcal A}$ and its reversed monoidal category are closed by {prf:ref}`thm-day-convolution-closed`. Since $T_!$ preserves colimits and every presheaf is a colimit of representable presheaves by {prf:ref}`thm-density`, the comparison maps are isomorphisms for all presheaves $P$ and $Q$. So $T_!$ is strong monoidal, and the computation shows that $T_!y\cong T$ is monoidal. Conversely, if this isomorphism is monoidal, then the comparison maps of $T_!$ are determined at $J$ and at representable presheaves $P$ and $Q$. By naturality they are determined for all $P$ and $Q$, because $T_!P\otimes T_!Q$ is a colimit of the objects $T_!y(a)\otimes T_!y(b)$. So the structure is unique.
:::

:::{prf:example} Graded objects and functions on a monoid
:label: ex-day-convolution

1. Let $M$ be a monoid, regarded as a monoidal category with only identity morphisms. The functors $M\to\mathcal V$ are the $M$-graded objects, and their Day convolution is the tensor product of graded objects $(X*Y)_m=\coprod_{ab=m}X_a\otimes Y_b$ of {prf:ref}`thm-tensor-product-of-graded-objects`.
1. Let $M$ be a monoid and let $\mathcal V$ be the set $\{0,1\}$ with the order $0\leq1$ and with the tensor product given by the minimum. The functors $M\to\mathcal V$ are the subsets of $M$, and the convolution of two subsets is $AB=\{ab\mid a\in A,\ b\in B\}$. The monoids are the submonoids of $M$.
1. Let $\mathcal V$ be the set $[0,\infty]$ with one morphism $s\to t$ if $s\geq t$ and with the tensor product $s+t$. For functions $f$ and $g$ on a monoid $M$ the convolution is $(f*g)(m)=\inf_{ab=m}(f(a)+g(b))$.
1. Let $\mathcal A$ be a commutative monoid $G$ with an order for which the multiplication is monotone, regarded as a symmetric monoidal category, and let $\mathcal V=\{0,1\}$. The functors $G\to\mathcal V$ are the upper sets of $G$, and the convolution of $A$ and $B$ is the upper set generated by $AB$. For $G=\mathbb R$ with the addition the internal hom $[A,B]$ is the set of all $c$ with $c+A\subseteq B$.

:::

% history

Loregian presents Day convolution as a generalisation of the convolution of functions on a topological group and gives the formula by a coend, the universal property as a left Kan extension, and the internal homs (Section 6.2 of {cite}`Loregian2021`). López Franco and Vasilakopoulou attribute the construction to Day, give the braiding, and use it for graded objects and for species, which are functors on the category of finite sets and bijections (Sections 3.1 and 4.2 of {cite}`LopezFrancoVasilakopoulou2020`). Glasman recalls that Day identified the commutative monoids for the convolution with lax monoidal functors, and proves the analogous statement for $\infty$-categories (Section 1 and Proposition 2.12 of {cite}`Glasman2016`). Brandenburg proves the universal property of the category of presheaves with Day convolution for symmetric monoidal categories (Section 5.1 of {cite}`Brandenburg2014`).

% formalisation-note

In Mathlib, Day convolution is in `Mathlib/CategoryTheory/Monoidal/DayConvolution.lean` and in the folder of the same name by Robin Carlier, and external products of functors are in `Mathlib/CategoryTheory/Monoidal/ExternalProduct/Basic.lean` and `Mathlib/CategoryTheory/Monoidal/ExternalProduct/KanExtension.lean` by the same author. Mathlib assumes only the Kan extensions and the preservation of the colimits that occur in the construction. The links do not cover {prf:ref}`thm-monoids-for-day-convolution`, {prf:ref}`thm-day-convolution-of-presheaves`, and {prf:ref}`ex-day-convolution`.
