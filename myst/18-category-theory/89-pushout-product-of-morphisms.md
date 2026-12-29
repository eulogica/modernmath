(sec-pushout-product-monoidal-category)=
# The monoidal category of morphisms

The morphisms of a monoidal category with finite colimits are the objects of another monoidal category, in which the tensor product of two morphisms is their pushout-product. For two inclusions of sets the pushout-product is the inclusion of the pairs in which at least one of the two elements belongs to the smaller set. The unit object is the morphism from the initial object to the unit object.

This tensor product is a case of Day convolution, and its internal hom is the pullback-hom. It is used in homotopy theory for the compatibility of tensor products with lifting properties. Its monoids generalise two-sided ideals of rings.

This page contains the following statements.

* {prf:ref}`thm-pushout-product-monoidal-category` constructs the monoidal category of morphisms with its braidings and its internal homs.
* {prf:ref}`prop-pushout-products-basic` contains special cases, composites, and cokernels.
* {prf:ref}`thm-monoids-for-the-pushout-product` describes the monoids for the pushout-product.
* {prf:ref}`ex-pushout-product-monoidal-category` contains sets, spaces, and ideals of rings.

In what follows, $\mathcal C$ is a locally small monoidal category with the unit object $I$ that has finite colimits, and the functors $X\otimes-$ and $-\otimes X$ preserve finite colimits for all objects $X$. The initial object is denoted by $\varnothing$. We write $\mathrm{Arr}(\mathcal C)$ for the category whose objects are the morphisms of $\mathcal C$ and whose morphisms are the commutative squares. It is the category of functors from the ordered set $\{0<1\}$ to $\mathcal C$, where $f\colon A\to B$ corresponds to the functor with $0\mapsto A$ and $1\mapsto B$. The pushout-product of $f\colon A\to B$ and $g\colon K\to L$ is the morphism

$$
f\mathbin{\square}g\colon(A\otimes L)\sqcup_{A\otimes K}(B\otimes K)\to B\otimes L
$$

of {prf:ref}`def-pushout-product`.

:::{prf:theorem} Monoidal category of morphisms
:label: thm-pushout-product-monoidal-category

1. The category $\mathrm{Arr}(\mathcal C)$ is a monoidal category with the tensor product $f\mathbin{\square}g$ and with the unit object $\varnothing\to I$. It is the Day convolution on the category of functors $\{0<1\}\to\mathcal C$, where $\{0<1\}$ is a monoidal category with the minimum as tensor product.
1. If $\mathcal C$ is braided or symmetric, then so is $\mathrm{Arr}(\mathcal C)$.
1. The functor $\mathrm{Arr}(\mathcal C)\to\mathcal C$ that sends $f\colon A\to B$ to $B$ is strong monoidal.
1. If $\mathcal C$ is closed and has finite limits, then $\mathrm{Arr}(\mathcal C)$ is closed. The internal hom of $f\colon A\to B$ and $p\colon X\to Y$ is the pullback-hom

   $$
   \langle f,p\rangle\colon[B,X]\to[A,X]\times_{[A,Y]}[B,Y].
   $$

:::

:::{prf:proof}
(1) and (2) The minimum is a commutative and associative operation with the neutral element $1$, and it is monotone. So $\{0<1\}$ is a symmetric monoidal category with finitely many morphisms, and the statements about Day convolution hold for it and for $\mathcal C$, because $\mathcal C$ has finite colimits that the tensor product preserves. Let $F$ and $G$ be the functors that correspond to $f$ and $g$. By the definition of a pointwise Kan extension

$$
(F*G)(c)=\operatorname*{colim}_{\min(a,b)\leq c}F(a)\otimes G(b).
$$

For $c=1$ the index category has the greatest element $(1,1)$, and the colimit is $F(1)\otimes G(1)=B\otimes L$. For $c=0$ the index category consists of $(0,0)$, $(0,1)$, and $(1,0)$, and the colimit is the pushout of $A\otimes L\leftarrow A\otimes K\to B\otimes K$. The morphism between them is given by $f\otimes1$ and $1\otimes g$, so it is $f\mathbin{\square}g$. The unit $J$ with $J(c)=\{0<1\}(1,c)\cdot I$ is $\varnothing\to I$.

(3) The equations of {prf:ref}`thm-day-convolution-monoidal-category` for the objects $a=b=c=1$ show that the isomorphisms $\omega_{1,1}$ and $\iota$ are the comparison maps of a strong monoidal functor.

(4) By {prf:ref}`thm-day-convolution-closed` the internal hom has the value $\int_a[F(a),P(\min(c,a))]$ at $c$, where $P$ corresponds to $p$. For $c=1$ a wedge consists of morphisms to $[A,X]$ and to $[B,Y]$ with the same composite to $[A,Y]$, so the end is the pullback. For $c=0$ it consists of morphisms to $[A,X]$ and to $[B,X]$ such that the first one is the composite of the second one with $[f,X]$, so the end is $[B,X]$. The morphism between the ends has the components $[f,X]$ and $[B,p]$.
:::

:::{prf:proposition} Special cases, composites, and cokernels
:label: prop-pushout-products-basic

Let $f\colon A\to B$, $f'\colon B\to C$, and $g\colon K\to L$ be morphisms of $\mathcal C$.

1. For every object $X$ the pushout-product of $\varnothing\to X$ and $g$ is isomorphic to $1_X\otimes g$, and that of $f$ and $\varnothing\to X$ is isomorphic to $f\otimes1_X$. The functor $X\mapsto(\varnothing\to X)$ from $\mathcal C$ to $\mathrm{Arr}(\mathcal C)$ is strong monoidal and fully faithful.
1. If $f$ or $g$ is an isomorphism, then so is $f\mathbin{\square}g$.
1. The morphism $(f'f)\mathbin{\square}g$ is the composite of a pushout of $f\mathbin{\square}g$ with $f'\mathbin{\square}g$.
1. If $\mathcal C$ is a preadditive monoidal category, then the cokernel of $f\mathbin{\square}g$ is the tensor product of the cokernels of $f$ and $g$.

:::

:::{prf:proof}
(1) The objects $\varnothing\otimes K$ and $\varnothing\otimes L$ are initial, because the tensor product preserves initial objects. So the pushout is $X\otimes K$, and the pushout-product is $1_X\otimes g$. The other statement is similar. In particular the pushout-product of $\varnothing\to X$ and $\varnothing\to Y$ is $\varnothing\to X\otimes Y$. A morphism from $\varnothing\to X$ to $\varnothing\to Y$ is a morphism $X\to Y$. By {prf:ref}`thm-pushout-product-monoidal-category`(3) the axioms of a monoidal functor hold on the codomains, and on the initial domains they are clear.

(2) If $f$ is an isomorphism, then $A\otimes K\to B\otimes K$ is one, so the coprojection of $A\otimes L$ into the pushout is an isomorphism by {prf:ref}`prop-pullback-stability`. Its composite with $f\mathbin{\square}g$ is the isomorphism $f\otimes1_L$.

(3) Let $P$ be the domain of $(f'f)\mathbin{\square}g$. The morphism $f'$ induces a morphism from the domain of $f\mathbin{\square}g$ to $P$. We compute the pushout of this morphism and of $f\mathbin{\square}g$. A morphism from it to an object $T$ consists of a morphism $u\colon B\otimes L\to T$ and of a morphism $P\to T$, that is, of morphisms $v\colon A\otimes L\to T$ and $w\colon C\otimes K\to T$ that agree on $A\otimes K$, with $v=u(f\otimes1)$ and $w(f'\otimes1)=u(1\otimes g)$. So $v$ is determined by $u$, and it agrees with $w$ on $A\otimes K$. Hence such a morphism is a pair $(u,w)$ with $w(f'\otimes1)=u(1\otimes g)$, and the pushout is the domain of $f'\mathbin{\square}g$. The composite $P\to C\otimes L$ is given by $f'f\otimes1$ and $1\otimes g$, so it is $(f'f)\mathbin{\square}g$.

(4) A morphism $h$ from $B\otimes L$ satisfies $h(f\mathbin{\square}g)=0$ if and only if $h(f\otimes1)=0$ and $h(1\otimes g)=0$. The initial object is a zero object, so the direct sum of $A\otimes L$ and $B\otimes K$ is a pushout and exists, and the assertion is {prf:ref}`thm-tensor-products-of-cokernels`.
:::

:::{prf:theorem} Monoids for the pushout-product
:label: thm-monoids-for-the-pushout-product

A monoid in $\mathrm{Arr}(\mathcal C)$ is the same thing as a monoid $(R,\mu,\eta)$ in $\mathcal C$ together with an object $J$ and morphisms

$$
l\colon R\otimes J\to J,\qquad r\colon J\otimes R\to J,\qquad j\colon J\to R
$$

such that

1. $l$ is a left action and $r$ is a right action of $R$ on $J$, and $r(l\otimes1)=l(1\otimes r)\alpha$;
1. $jl=\mu(1\otimes j)$ and $jr=\mu(j\otimes1)$;
1. $l(j\otimes1)=r(1\otimes j)$ as morphisms $J\otimes J\to J$.

The monoid is given by the morphism $j\colon J\to R$. It is called a *Smith ideal* of $\mathcal C$.
:::

:::{prf:proof}
By {prf:ref}`thm-monoids-for-day-convolution` a monoid in $\mathrm{Arr}(\mathcal C)$ is a lax monoidal functor $F$ from $\{0<1\}$ with the minimum to $\mathcal C$. Let $R=F(1)$, $J=F(0)$, and let $j$ be the image of $0<1$. The structure of $F$ consists of $\eta=e^F\colon I\to R$ and of the morphisms $\mu=\mu^F_{1,1}$, $l=\mu^F_{1,0}$, $r=\mu^F_{0,1}$, and $\mu^F_{0,0}\colon J\otimes J\to J$. The naturality means that the equations in (2) hold and that $\mu^F_{0,0}=l(j\otimes1)=r(1\otimes j)$. So $\mu^F_{0,0}$ is determined by the other data, and the naturality is equivalent to (2) and (3).

The unit axioms of $F$ say that $\eta$ is a unit of $\mu$ and that it acts as the identity on $J$ from both sides. The axiom for the associators for the triples $(1,1,1)$, $(1,1,0)$, $(1,0,1)$, and $(0,1,1)$ says that $\mu$ is associative, that $l$ and $r$ are associative, and that $r(l\otimes1)=l(1\otimes r)\alpha$. For a triple with at least two entries $0$, both sides of the axiom are obtained by naturality from the axiom for a triple with exactly one entry $0$, by composition with $j$ in the other variables. So these cases follow.
:::

:::{prf:example} Sets, spaces, and ideals
:label: ex-pushout-product-monoidal-category

1. Let $A\subseteq B$ and $K\subseteq L$ be sets. The pushout-product of the inclusions for the Cartesian product is the inclusion of $(A\times L)\cup(B\times K)$ into $B\times L$. The same description holds for simplicial sets.
1. Let $D^m$ be the cube $[0,1]^m$ with the boundary $S^{m-1}$. In the category of compactly generated weak Hausdorff spaces the pushout-product of $S^{m-1}\to D^m$ and $S^{n-1}\to D^n$ is $S^{m+n-1}\to D^{m+n}$, because a point of $D^m\times D^n$ is a boundary point if and only if one of its components is one.
1. Let $\mathcal C$ be the category of modules over a commutative ring $k$, and let $R$ be a $k$-algebra. If $j$ is injective, then a Smith ideal $j\colon J\to R$ is the inclusion of a two-sided ideal of $R$, and condition (3) follows from condition (2), since $j(l(j(x)\otimes y))=j(x)j(y)=j(r(x\otimes j(y)))$. The cokernel of a Smith ideal is the $k$-algebra $R/j(J)$. An example in which $j$ is not injective is the morphism $j=0\colon J\to R$ for a non-zero $R$-bimodule $J$.

:::

% history

The monoidal structure on the category of morphisms by the pushout-product is due to Hovey for symmetric closed categories. In a preprint Hovey constructs it with the pullback-hom as internal hom (Theorem 1.2 of {cite}`Hovey2014`) and describes its monoids by the conditions of {prf:ref}`thm-monoids-for-the-pushout-product` (Proposition 1.7 of {cite}`Hovey2014`), following a talk of Smith on ideals of ring spectra. White and Yau use this monoidal structure (Definition 2.2(3) of {cite}`WhiteYau2019`) and describe the corresponding ideals for algebras over an operad, which include the monoids as a case (Proposition 3.3.3 of {cite}`WhiteYau2024`). They also prove that for a monoidal model category the category of morphisms with the pushout-product and with the projective model structure is again a monoidal model category (Theorem 3.1 of {cite}`WhiteYau2019`). Riehl treats pushout-products and pullback-homs for functors of two variables (Section 11.1 of {cite}`Riehl2014`). In another paper White and Yau show that the cokernel is a strong symmetric monoidal functor from the category of morphisms with the pushout-product to the category of morphisms with the tensor product, and they attribute most of these observations to Hovey (Proposition 2.4.3 of {cite}`WhiteYau2024`). Riehl and Verity use the behaviour of pushout-products under composition in the theory of Reedy categories (Observation 5.1 of {cite}`RiehlVerity2014`).

% formalisation-note

In Mathlib, the pushout-product and the pullback-hom in monoidal categories are in `Mathlib/CategoryTheory/Monoidal/PushoutProduct.lean`, and the monoidal category of morphisms is in `Mathlib/CategoryTheory/Monoidal/Arrow.lean`, both by Jack McKoen. Mathlib treats the monoidal category of morphisms for a Cartesian closed category with pushouts and an initial object. The links do not cover the parts (2) to (4) of {prf:ref}`prop-pushout-products-basic`, {prf:ref}`thm-monoids-for-the-pushout-product`, and {prf:ref}`ex-pushout-product-monoidal-category`.
