(sec-graded-objects)=
# Graded objects

A graded object of a category is a family of objects indexed by a set, and a morphism of graded objects is a family of morphisms. If the indices form a monoid and the category is monoidal, then graded objects have a tensor product, in which the degrees are multiplied and the terms with the same degree are added. The monoids for this tensor product are the graded monoids, which generalise graded algebras.

Graded modules, bigraded modules, and the underlying objects of complexes are examples. A map between index sets induces a functor that adds up the objects over the fibres of the map. For a homomorphism of monoids this functor is compatible with the tensor products, and for the map to a point it gives the total object.

This page contains the following statements.

* {prf:ref}`def-graded-object` introduces graded objects, and {prf:ref}`prop-change-of-grading` contains the change of the index set.
* {prf:ref}`thm-tensor-product-of-graded-objects` constructs the tensor product, and {prf:ref}`prop-braiding-of-graded-objects` the braidings.
* {prf:ref}`thm-change-of-grading-monoidal` is about homomorphisms between the monoids of indices, and {prf:ref}`prop-internal-homs-of-graded-objects` contains the internal homs.
* {prf:ref}`prop-graded-monoids` describes the monoids for the tensor product.
* {prf:ref}`ex-graded-objects` contains graded modules, graded algebras, and bigraded objects.

## Families of objects

:::{prf:definition} Graded object
:label: def-graded-object

Let $S$ be a set and let $\mathcal C$ be a category. An *$S$-graded object* of $\mathcal C$ is a family $X=(X_s)_{s\in S}$ of objects of $\mathcal C$. A *morphism* $f\colon X\to Y$ of $S$-graded objects is a family of morphisms $f_s\colon X_s\to Y_s$. The category of $S$-graded objects is denoted by $\mathrm{Gr}_S(\mathcal C)$. It is the category of functors from $S$, as a category with only identity morphisms, to $\mathcal C$.

For a map $p\colon S\to T$ and a $T$-graded object $Y$ let $p^*Y=(Y_{p(s)})_{s\in S}$. For an $S$-graded object $X$ let $p_!X$ be the $T$-graded object with

$$
(p_!X)_t=\coprod_{p(s)=t}X_s,
$$

if these coproducts exist. For the map from $S$ to a point this is the *total object* $\coprod_{s\in S}X_s$. If $\mathcal C$ has an initial object, $X$ is an object of $\mathcal C$, and $s\in S$, then $X(s)$ denotes the graded object with $X$ in degree $s$ and initial objects in all other degrees.
:::

:::{prf:proposition} Change of the grading
:label: prop-change-of-grading

Let $p\colon S\to T$ and $q\colon T\to U$ be maps, and let $\mathcal C$ be a category with coproducts indexed by the fibres of $p$, $q$, and $qp$.

1. The functor $p_!\colon\mathrm{Gr}_S(\mathcal C)\to\mathrm{Gr}_T(\mathcal C)$ is left adjoint to $p^*$. If $p$ is bijective, then $p^*$ is an isomorphism of categories.
1. We have $(qp)^*=p^*q^*$, and there is an isomorphism $(qp)_!\cong q_!p_!$, natural in graded objects, that is compatible with the coprojections of the summands.
1. If $\mathcal C$ has an initial object, then the functor $X\mapsto X(s)$ is left adjoint to $Y\mapsto Y_s$ for every $s\in S$. It is fully faithful.
1. If $\mathcal C$ has a zero object, then $p_!$ is faithful. In particular a morphism of graded objects is determined by the induced morphism between the total objects.

:::

:::{prf:proof}
(1) Morphisms $p_!X\to Y$ are families of morphisms $X_s\to Y_{p(s)}$ for $s\in S$, by the universal property of coproducts. If $p$ is bijective, then the functor $(p^{-1})^*$ is the inverse of $p^*$.

(2) The first equation is clear. The second statement follows from it, since left adjoints of the same functor are isomorphic. Both sides are the coproduct of the $X_s$ with $qp(s)=u$ in degree $u$, and the isomorphism is compatible with the coprojections by its definition.

(3) A morphism $X(s)\to Y$ is a morphism $X\to Y_s$ in degree $s$ and the unique morphism from an initial object in the other degrees. In particular the morphisms $X(s)\to X'(s)$ are the morphisms $X\to X'$, so the functor is fully faithful.

(4) The coprojection $\iota_s\colon Y_s\to(p_!Y)_{p(s)}$ is a split monomorphism: a left inverse is $1$ on the summand $Y_s$ and zero on the other summands. If $f,g\colon X\to Y$ satisfy $p_!f=p_!g$, then $\iota_sf_s=(p_!f)\iota_s=(p_!g)\iota_s=\iota_sg_s$, and so $f_s=g_s$.
:::

## Tensor products

In what follows, $M$ is a monoid with the neutral element $e$, written multiplicatively, and $\kappa$ is an infinite cardinal such that for every $m\in M$ there are fewer than $\kappa$ pairs $(a,b)\in M\times M$ with $ab=m$. For $M=\mathbb N$ with the addition we can take $\kappa=\aleph_0$. Moreover $\mathcal C$ is a monoidal category with the unit object $I$ that has coproducts of all families of fewer than $\kappa$ objects, and the functors $X\otimes-$ and $-\otimes X$ preserve these coproducts for all $X$. In particular $\mathcal C$ has an initial object.

:::{prf:theorem} Tensor product of graded objects
:label: thm-tensor-product-of-graded-objects

The category $\mathrm{Gr}_M(\mathcal C)$ is a monoidal category with the tensor product

$$
(X\otimes Y)_m=\coprod_{ab=m}X_a\otimes Y_b
$$

and with the unit object $I(e)$. The associator is the morphism whose composite with the coprojection of the summand $(X_a\otimes Y_b)\otimes Z_c$ is $\alpha_{X_a,Y_b,Z_c}$, followed by the coprojection of the summand $X_a\otimes(Y_b\otimes Z_c)$.
:::

:::{prf:proof}
The tensor product of $f\colon X\to X'$ and $g\colon Y\to Y'$ is given by $f_a\otimes g_b$ on the summands, so it is a functor. Since the tensor product of $\mathcal C$ preserves the coproducts, we have

$$
((X\otimes Y)\otimes Z)_m=\coprod_{nc=m}\Bigl(\coprod_{ab=n}X_a\otimes Y_b\Bigr)\otimes Z_c\cong\coprod_{abc=m}(X_a\otimes Y_b)\otimes Z_c,
$$

and similarly $(X\otimes(Y\otimes Z))_m\cong\coprod_{abc=m}X_a\otimes(Y_b\otimes Z_c)$. So the associator is a well-defined natural isomorphism. In the same way a product of four graded objects in any bracketing is a coproduct of the products $W_a\otimes X_b\otimes Y_c\otimes Z_d$ in this bracketing. The two sides of the pentagon identity are determined by their composites with the coprojections, and these agree by the pentagon identity in $\mathcal C$.

An initial object is an empty coproduct. So $I(e)_a\otimes X_b$ is an initial object for $a\neq e$, and $(I(e)\otimes X)_m\cong I\otimes X_m$. The left unitor is given by $\lambda_{X_m}$, and the right unitor is given by $\rho_{X_m}$ in the same way. The triangle identity follows from the triangle identity in $\mathcal C$ for the summands $(X_a\otimes I)\otimes Y_b$, because all other summands are initial.
:::

:::{prf:proposition} Braidings of graded objects
:label: prop-braiding-of-graded-objects

Let $M$ be commutative, and let $c$ be a braiding of $\mathcal C$. Let $\chi\colon M\times M\to\mathrm{Aut}(I)$ be a map with

$$
\chi(a,bb')=\chi(a,b)\,\chi(a,b'),\qquad\chi(aa',b)=\chi(a,b)\,\chi(a',b)
$$

for all $a,a',b,b'\in M$. Then $\mathrm{Gr}_M(\mathcal C)$ has a braiding that is given on the summand $X_a\otimes Y_b$ by the morphism $\chi(a,b)\cdot c_{X_a,Y_b}\colon X_a\otimes Y_b\to Y_b\otimes X_a$, followed by the coprojection of $(Y\otimes X)_{ba}$. If $c$ is a symmetry and $\chi(a,b)\chi(b,a)=1$ for all $a$ and $b$, then this braiding is a symmetry.
:::

:::{prf:proof}
By {prf:ref}`prop-scalars-of-a-monoidal-category` scalars commute with composition and tensor products in $\mathcal C$. So the given morphisms are natural isomorphisms. On the summand $X_a\otimes Y_b\otimes Z_{b'}$ the equation $c_{X,Y\otimes Z}=(1_Y\otimes c_{X,Z})(c_{X,Y}\otimes1_Z)$ is the corresponding equation in $\mathcal C$, multiplied by $\chi(a,bb')$ on the left side and by $\chi(a,b)\chi(a,b')$ on the right side. The other equation is similar, and so is the condition for a symmetry.
:::

The map with $\chi(a,b)=1$ for all $a$ and $b$ always satisfies the condition. If $\mathcal C$ is preadditive and $M=\mathbb Z$ or $M=\mathbb N$, then $\chi(a,b)=(-1)^{ab}$ gives the *sign rule*.

:::{prf:theorem} Homomorphisms and the tensor product
:label: thm-change-of-grading-monoidal

Let $\varphi\colon M\to N$ be a homomorphism of monoids. Let $\kappa$ be an infinite cardinal that is larger than the cardinality of every fibre of $\varphi$, of the set $\{(a,b)\in M\times M\mid ab=m\}$ for every $m\in M$, and of the set $\{(a,b)\in N\times N\mid ab=n\}$ for every $n\in N$. Suppose that $\mathcal C$ has coproducts of families of fewer than $\kappa$ objects, and that the tensor product preserves these coproducts in each variable.

1. The functor $\varphi_!\colon\mathrm{Gr}_M(\mathcal C)\to\mathrm{Gr}_N(\mathcal C)$ is strong monoidal, and $\varphi^*$ is lax monoidal. If $\mathcal C$ is braided, $M$ and $N$ are commutative, and the braidings of {prf:ref}`prop-braiding-of-graded-objects` for $\chi$ on $N$ and for $\chi\circ(\varphi\times\varphi)$ on $M$ are used, then $\varphi_!$ is braided.
1. The functor $\mathcal C\to\mathrm{Gr}_M(\mathcal C)$ with $X\mapsto X(e)$ is strong monoidal and fully faithful, and its right adjoint $Y\mapsto Y_e$ is lax monoidal.
1. If $\kappa$ is larger than the cardinality of $M$, then the total object defines a strong monoidal functor $\mathrm{Gr}_M(\mathcal C)\to\mathcal C$. So

   $$
   \coprod_{m\in M}(X\otimes Y)_m\cong\Bigl(\coprod_{a\in M}X_a\Bigr)\otimes\Bigl(\coprod_{b\in M}Y_b\Bigr).
   $$

:::

:::{prf:proof}
(1) In degree $n$ we have

$$
\begin{aligned}
\varphi_!(X\otimes Y)_n&=\coprod_{\varphi(m)=n}\coprod_{ab=m}X_a\otimes Y_b\cong\coprod_{\varphi(a)\varphi(b)=n}X_a\otimes Y_b\\
&\cong\coprod_{uv=n}\Bigl(\coprod_{\varphi(a)=u}X_a\Bigr)\otimes\Bigl(\coprod_{\varphi(b)=v}Y_b\Bigr),
\end{aligned}
$$

and the last object is $(\varphi_!X\otimes\varphi_!Y)_n$. Moreover $\varphi_!(I(e))\cong I(e)$. These isomorphisms are the identity on the summands $X_a\otimes Y_b$, and the axioms of a monoidal functor and of a braided functor hold on every summand. The functor $\varphi^*$ is a right adjoint of $\varphi_!$, so it is lax monoidal by {prf:ref}`thm-monoidal-adjunctions`.

(2) and (3) are the cases of the homomorphism from the trivial monoid to $M$ and of the homomorphism from $M$ to the trivial monoid, together with {prf:ref}`prop-change-of-grading`(3).
:::

:::{prf:proposition} Internal homs of graded objects
:label: prop-internal-homs-of-graded-objects

Let $\mathcal C$ be closed, and suppose that $\mathcal C$ has products indexed by $M$. Then $\mathrm{Gr}_M(\mathcal C)$ is closed, with

$$
[Y,Z]_a=\prod_{b\in M}[Y_b,Z_{ab}].
$$

:::

:::{prf:proof}
Morphisms $X\otimes Y\to Z$ are families of morphisms $X_a\otimes Y_b\to Z_{ab}$ for $a,b\in M$. They correspond to families of morphisms $X_a\to[Y_b,Z_{ab}]$, and so to families of morphisms $X_a\to\prod_b[Y_b,Z_{ab}]$ for $a\in M$. These bijections are natural in $X$.
:::

:::{prf:proposition} Graded monoids
:label: prop-graded-monoids

A monoid in $\mathrm{Gr}_M(\mathcal C)$ is the same thing as an $M$-graded object $A$ with morphisms $\mu_{a,b}\colon A_a\otimes A_b\to A_{ab}$ and $\eta\colon I\to A_e$ such that

$$
\mu_{ab,c}\,(\mu_{a,b}\otimes1)=\mu_{a,bc}\,(1\otimes\mu_{b,c})\,\alpha,\qquad\mu_{e,a}\,(\eta\otimes1)=\lambda_{A_a},\qquad\mu_{a,e}\,(1\otimes\eta)=\rho_{A_a}
$$

for all $a,b,c\in M$. Equivalently, it is a lax monoidal functor from $M$, as a monoidal category with only identity morphisms, to $\mathcal C$. The object $A_e$ is a monoid in $\mathcal C$, and if the total object exists as in {prf:ref}`thm-change-of-grading-monoidal`(3), then $\coprod_{m}A_m$ is a monoid in $\mathcal C$. For the braiding of {prf:ref}`prop-braiding-of-graded-objects` the monoid $A$ is commutative if and only if $\mu_{b,a}\,(\chi(a,b)\cdot c_{A_a,A_b})=\mu_{a,b}$ for all $a$ and $b$.
:::

:::{prf:proof}
A morphism $A\otimes A\to A$ is a family of morphisms $\mu_{a,b}$, and a morphism $I(e)\to A$ is a morphism $I\to A_e$. The axioms of a monoid and the commutativity can be verified on the summands. The equations are also the axioms of a lax monoidal functor. The functors $Y\mapsto Y_e$ and $Y\mapsto\coprod_mY_m$ are lax monoidal by {prf:ref}`thm-change-of-grading-monoidal`, so they preserve monoids by {prf:ref}`thm-monoidal-functors-preserve-monoids`.
:::

:::{prf:example} Graded modules and algebras
:label: ex-graded-objects

Let $k$ be a commutative ring and let $\mathcal C$ be the category of $k$-modules.

1. The $M$-graded objects of $\mathcal C$ are the $M$-graded $k$-modules. By {prf:ref}`prop-change-of-grading`(4) a graded module can be regarded as a module with a decomposition $X=\bigoplus_{m\in M}X_m$, and morphisms are the linear maps that preserve the degree. By {prf:ref}`thm-change-of-grading-monoidal`(3) the tensor product of graded modules is the tensor product of modules with a decomposition.
1. The monoids in $\mathrm{Gr}_M(\mathcal C)$ are the $M$-graded $k$-algebras. For $M=\mathbb N$ and the sign rule $\chi(a,b)=(-1)^{ab}$ the commutative monoids are the graded algebras with $xy=(-1)^{ab}yx$ for $x$ of degree $a$ and $y$ of degree $b$.
1. For $M=\mathbb Z\times\mathbb Z$ the graded objects are bigraded modules. The functor $\varphi_!$ for the addition $\varphi\colon\mathbb Z\times\mathbb Z\to\mathbb Z$ sends a bigraded module $X$ to the graded module with $\bigoplus_{p+q=n}X_{p,q}$ in degree $n$, and it is strong monoidal.
1. Let $\mathcal C$ be the category of sets with the Cartesian product. The $M$-graded sets are the sets $X$ with a map $X\to M$, where $X_m$ is the fibre of $m$, and the tensor product of $X\to M$ and $Y\to M$ is $X\times Y\to M\times M\to M$. A monoid in $\mathrm{Gr}_M(\mathcal C)$ is a monoid with a homomorphism to $M$.

:::

% history

López Franco and Vasilakopoulou describe the tensor product of $\mathbb N$-graded objects, which they call the Cauchy tensor product, as a case of Day convolution, together with its internal homs, its braidings, and its monoids (Section 4.2 of {cite}`LopezFrancoVasilakopoulou2020`). They also consider other tensor products of graded objects, such as the tensor product in each degree (Section 4.1 of {cite}`LopezFrancoVasilakopoulou2020`). Riehl proves that the left Kan extension along a functor $K$ is left adjoint to the composition with $K$ and gives the formula by colimits (Proposition 6.1.5 and Theorem 6.2.1 of {cite}`Riehl2016`). For a map between sets this is the change of the grading. Brandenburg proves a universal property of the graded objects of a cocomplete symmetric monoidal category $\mathcal C$: the symmetric monoidal functors on $\mathrm{Gr}_M(\mathcal C)$ that preserve colimits are the functors $X\mapsto\coprod_mF(X_m)\otimes L_m$ for such a functor $F$ on $\mathcal C$ and a symmetric monoidal functor $L$ on the commutative monoid $M$ (Proposition 5.4.2 of {cite}`Brandenburg2014`). For commutative monoids and cocomplete symmetric monoidal categories the strong monoidal functors in {prf:ref}`thm-change-of-grading-monoidal` are special cases.

% formalisation-note

In Mathlib, graded objects are in `Mathlib/CategoryTheory/GradedObject.lean` by Kim Morrison and Joël Riou, and their tensor product is in `Mathlib/CategoryTheory/GradedObject/Monoidal.lean` by the same authors. The braiding is in `Mathlib/CategoryTheory/GradedObject/Braiding.lean` by Joël Riou, for the case $\chi=1$. The links do not cover {prf:ref}`thm-change-of-grading-monoidal`, {prf:ref}`prop-internal-homs-of-graded-objects`, {prf:ref}`prop-graded-monoids`, and {prf:ref}`ex-graded-objects`.
