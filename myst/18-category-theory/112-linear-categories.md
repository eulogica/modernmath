(sec-linear-categories)=
# Linear categories

Let $k$ be a commutative ring. In a $k$-linear category the morphisms from one object to another form a $k$-module, and the composition is bilinear. For $k=\mathbb Z$ these are the preadditive categories. A linear category with one object is the same thing as a $k$-algebra, and a linear functor on it with values in the $k$-modules is the same thing as a module over this algebra. For this reason a linear category behaves in many respects like an algebra with several objects.

This page contains the following statements.

* {prf:ref}`def-linear-category` introduces linear categories and functors, and {prf:ref}`prop-linear-structures-and-the-centre` describes linear structures by the centre of the category.
* {prf:ref}`prop-linear-functors` and {prf:ref}`prop-additive-adjoint-functors` contain criteria for a functor to be linear, and {prf:ref}`thm-functors-that-preserve-kernels` shows that a functor that preserves kernels preserves all finite limits.
* {prf:ref}`prop-constructions-of-linear-categories` contains constructions of linear categories, and {prf:ref}`thm-free-linear-category` makes an arbitrary category linear.
* {prf:ref}`def-module-over-a-linear-category` introduces modules over a linear category. {prf:ref}`thm-linear-yoneda` is the Yoneda lemma for them, and {prf:ref}`thm-category-of-modules-over-a-linear-category` shows that they form an abelian category.
* {prf:ref}`ex-linear-categories` contains rings and matrices.

Throughout, $k$ is a commutative ring, and $\mathbf{Mod}_k$ is the category of $k$-modules. The zero morphism between two objects of a preadditive category is written $0$. A *kernel* of a morphism $f$ of a preadditive category is an equaliser of $f$ and $0$, also if the category has no zero object.

## Linear categories and functors

:::{prf:definition} Linear category
:label: def-linear-category

A *$k$-linear category* is a category $\mathcal C$ whose sets of morphisms $\mathcal C(X,Y)$ are $k$-modules and whose composition maps

$$
\mathcal C(Y,Z)\times\mathcal C(X,Y)\to\mathcal C(X,Z),\qquad(g,f)\mapsto gf,
$$

are $k$-bilinear. A functor $F\colon\mathcal C\to\mathcal D$ between $k$-linear categories is *$k$-linear* if the maps $\mathcal C(X,Y)\to\mathcal D(FX,FY)$ are homomorphisms of $k$-modules.
:::

A $k$-linear category is preadditive ({prf:ref}`def-additive-category`), and a $k$-linear functor is additive. A preadditive category is a $\mathbb Z$-linear category, and an additive functor is a $\mathbb Z$-linear functor. The category $\mathbf{Mod}_k$ is $k$-linear.

:::{prf:proposition} Linear structures and the centre
:label: prop-linear-structures-and-the-centre

Let $\mathcal C$ be a preadditive category. The *centre* $Z(\mathcal C)$ of $\mathcal C$ consists of the natural transformations from the identity functor of $\mathcal C$ to itself. These are the families $z=(z_X)$ of endomorphisms $z_X\colon X\to X$ with $fz_X=z_Yf$ for all $f\colon X\to Y$.

1. With the addition and the composition of the components, $Z(\mathcal C)$ is a commutative ring. If $\mathcal C$ is not small, its elements may form a proper class.
1. The structures of a $k$-linear category on $\mathcal C$ with the given addition correspond to the homomorphisms of rings $\varphi\colon k\to Z(\mathcal C)$. The homomorphism that corresponds to a $k$-linear structure is $\varphi(r)_X=r1_X$, and $\varphi$ determines the structure by $rf=f\varphi(r)_X=\varphi(r)_Yf$ for $f\colon X\to Y$.

:::

:::{prf:proof}
(1) Sums, products, and negatives of families with the stated property have it again, since composition is bilinear. The ring is commutative, because the property of $z$ for the morphism $f=z'_X$ gives $z'_Xz_X=z_Xz'_X$.

(2) In a $k$-linear category $f(r1_X)=rf=(r1_Y)f$. So $\varphi(r)=(r1_X)$ is an element of $Z(\mathcal C)$. We have $(rs)1_X=(r1_X)(s1_X)$, so $\varphi$ is a homomorphism of rings, and it determines the multiplication by scalars. Conversely, let $\varphi$ be given, and let $rf=f\varphi(r)_X$. This is the same as $\varphi(r)_Yf$. The $\mathcal C(X,Y)$ become $k$-modules, because $\varphi$ is a homomorphism of rings and the composition is bilinear. Moreover $g(rf)=gf\varphi(r)_X=r(gf)$ and $(rg)f=\varphi(r)_Zgf=r(gf)$. So the composition is $k$-bilinear.
:::

:::{prf:proposition} Linear functors
:label: prop-linear-functors

Let $\mathcal C$, $\mathcal D$, and $\mathcal E$ be $k$-linear categories.

1. An additive functor $F\colon\mathcal C\to\mathcal D$ is $k$-linear if and only if $F(r1_X)=r1_{FX}$ for all $r\in k$ and all objects $X$ of $\mathcal C$.
1. Composites of $k$-linear functors are $k$-linear, and a functor that is isomorphic to a $k$-linear functor is $k$-linear.
1. Let $F\colon\mathcal C\to\mathcal D$ be a $k$-linear functor that is full and essentially surjective, and let $G\colon\mathcal D\to\mathcal E$ be a functor. If $GF$ is $k$-linear, then so is $G$. In particular, a quasi-inverse of a $k$-linear equivalence is $k$-linear.
1. If $k=\mathbb Q$, then every additive functor from $\mathcal C$ to $\mathcal D$ is $\mathbb Q$-linear.

:::

:::{prf:proof}
(1) If the condition holds, then $F(rf)=F(f(r1_X))=F(f)(r1_{FX})=rF(f)$ for $f\colon X\to Y$.

(2) The first assertion is clear. If $\theta\colon F\to G$ is an isomorphism of functors, then $G(f)=\theta_YF(f)\theta_X^{-1}$ is a $k$-linear function of $f$ when $F(f)$ is.

(3) Let $D$ and $D'$ be objects of $\mathcal D$, and choose isomorphisms $u\colon FX\to D$ and $u'\colon FX'\to D'$. Let $h_1,h_2\colon D\to D'$ and $r_1,r_2\in k$. There are $f_i\colon X\to X'$ with $F(f_i)=u'^{-1}h_iu$. Then $F(r_1f_1+r_2f_2)=u'^{-1}(r_1h_1+r_2h_2)u$, and hence

$$
G(r_1h_1+r_2h_2)=G(u')\,GF(r_1f_1+r_2f_2)\,G(u)^{-1}=r_1G(h_1)+r_2G(h_2).
$$

If $F$ is an equivalence with the quasi-inverse $G$, then $GF$ is isomorphic to the identity functor. So $GF$ is $k$-linear by (2).

(4) An additive map between vector spaces over $\mathbb Q$ is $\mathbb Q$-linear.
:::

:::{prf:proposition} Adjoints of linear functors
:label: prop-additive-adjoint-functors

Let $F\colon\mathcal C\to\mathcal D$ be left adjoint to $G\colon\mathcal D\to\mathcal C$, where $\mathcal C$ and $\mathcal D$ are $k$-linear categories.

1. The functor $F$ is $k$-linear if and only if $G$ is. In this case the bijections $\mathcal D(FX,Y)\cong\mathcal C(X,GY)$ are isomorphisms of $k$-modules.
1. If $\mathcal C$ and $\mathcal D$ are additive categories, then $F$ and $G$ are additive.

:::

:::{prf:proof}
(1) Let $\eta$ be the unit of the adjunction. The bijection is $\Phi(h)=G(h)\eta_X$ for $h\colon FX\to Y$. If $G$ is $k$-linear, then $\Phi$ is a homomorphism of $k$-modules. By the naturality of $\eta$ we have $\Phi(F(f))=\eta_{X'}f$ for $f\colon X\to X'$. So

$$
\begin{aligned}
\Phi(F(r_1f_1+r_2f_2))&=\eta_{X'}(r_1f_1+r_2f_2)\\
&=r_1\Phi(F(f_1))+r_2\Phi(F(f_2))=\Phi(r_1F(f_1)+r_2F(f_2)),
\end{aligned}
$$

and $F$ is $k$-linear, since $\Phi$ is injective. The converse is dual.

(2) The functor $F$ preserves finite coproducts by {prf:ref}`thm-adjoints-preserve-limits`. So it preserves biproducts, and it is additive by {prf:ref}`def-additive-category`. By (1), for $k=\mathbb Z$, the functor $G$ is additive too.
:::

In a preadditive category an equaliser of $f$ and $g$ is the same thing as a kernel of $f-g$, because $fh=gh$ means $(f-g)h=0$. A morphism $f$ is a monomorphism if and only if $fh=0$ implies $h=0$. If the category has a zero object, this means that the morphism from $0$ to the source of $f$ is a kernel of $f$.

:::{prf:theorem} Functors that preserve kernels
:label: thm-functors-that-preserve-kernels

Let $\mathcal C$ be an additive category in which every morphism has a kernel, and let $\mathcal D$ be a preadditive category. Let $F\colon\mathcal C\to\mathcal D$ be a functor that maps zero morphisms to zero morphisms and that preserves kernels. Then $F$ is additive and preserves all finite limits. Dually, a functor that preserves zero morphisms and cokernels on an additive category with cokernels is additive and preserves all finite colimits.
:::

:::{prf:proof}
Let $A\oplus B$ be a biproduct with the injections $s_A,s_B$ and the projections $p_A,p_B$. First we show that $F$ preserves it. The morphism $s_A$ is a kernel of $p_B$. Indeed, if $p_Bt=0$, then $t=(s_Ap_A+s_Bp_B)t=s_A(p_At)$, and $s_A$ is a monomorphism. So $F(s_A)$ is a kernel of $F(p_B)$. Let $e=1-F(s_B)F(p_B)$, an endomorphism of $F(A\oplus B)$. Then $F(p_B)e=F(p_B)-F(p_Bs_B)F(p_B)=0$. So there is a morphism $u$ with $e=F(s_A)u$. We compose with $F(p_A)$. Since $F(p_As_A)=1$ and $F(p_As_B)=0$, we find that $u=F(p_A)e=F(p_A)$. This gives

$$
F(s_A)F(p_A)+F(s_B)F(p_B)=1 .
$$

So $F(A\oplus B)$ is a biproduct of $FA$ and $FB$.

Now let $f,g\colon A\to B$, and let $s_1,s_2$ and $p_1,p_2$ be the morphisms of the biproduct $B\oplus B$. Then $f+g=(p_1+p_2)(s_1f+s_2g)$. The equation above for $B\oplus B$ gives $F(p_1+p_2)=F(p_1)+F(p_2)$, since $(p_1+p_2)s_i=1$ for $i=1,2$. It also gives $F(s_1f+s_2g)=F(s_1)F(f)+F(s_2)F(g)$, since $p_1(s_1f+s_2g)=f$ and $p_2(s_1f+s_2g)=g$. The product of these two morphisms is $F(f)+F(g)$. So $F$ is additive.

The zero object of $\mathcal C$ is mapped to an object whose identity is $0$, and such an object is a zero object. So $F$ preserves finite products. It also preserves equalisers, because an equaliser of $f$ and $g$ is a kernel of $f-g$, and $F(f-g)=F(f)-F(g)$. By {prf:ref}`thm-limits-products-equalisers` finite limits are constructed from finite products and equalisers. So $F$ preserves them. The dual statement is the same statement for the opposite categories.
:::

## Constructions

:::{prf:proposition} Constructions of linear categories
:label: prop-constructions-of-linear-categories

Let $\mathcal C$ be a $k$-linear category.

1. The opposite category $\mathcal C^{\mathrm{op}}$ and every full subcategory of $\mathcal C$ are $k$-linear, and the inclusion of a full subcategory is $k$-linear.
1. Let $\mathcal J$ be a small category. The category of functors from $\mathcal J$ to $\mathcal C$ is $k$-linear, where $(r\alpha+s\beta)_j=r\alpha_j+s\beta_j$ for natural transformations $\alpha$ and $\beta$. The evaluation at an object of $\mathcal J$ is a $k$-linear functor.
1. Let $L\colon\mathcal A\to\mathcal C$ and $R\colon\mathcal B\to\mathcal C$ be $k$-linear functors. The comma category $L\downarrow R$ is $k$-linear, with the operations on the components of morphisms, and the functors from it to $\mathcal A$ and to $\mathcal B$ are $k$-linear. In particular, the arrow category of $\mathcal C$ is $k$-linear.
1. Let $T\colon\mathcal C\to\mathcal C$ be a $k$-linear functor. The category of $T$-algebras and the category of $T$-coalgebras are $k$-linear, and so are the forgetful functors from them to $\mathcal C$. If $T$ is a monad, the same holds for its Eilenberg–Moore category, and dually for a comonad.

:::

:::{prf:proof}
In each case the morphisms from one object to another form a submodule of a module of morphisms in $\mathcal C$ or of a product of such modules, because they are defined by linear conditions. The composition is that of $\mathcal C$, or of the components, and so it is bilinear. (1) is clear.

(2) A natural transformation $F\to G$ is an element $\alpha$ of $\prod_j\mathcal C(F(j),G(j))$ with $G(u)\alpha_i=\alpha_jF(u)$ for all $u\colon i\to j$.

(3) A morphism from $(A,B,h\colon LA\to RB)$ to $(A',B',h')$ is an element $(a,b)$ of $\mathcal A(A,A')\times\mathcal B(B,B')$ with $R(b)h=h'L(a)$. This condition is linear in $(a,b)$, because $L$ and $R$ are linear. The arrow category is the case in which $L$ and $R$ are the identity functor of $\mathcal C$.

(4) A morphism from an algebra $(X,\theta)$ to an algebra $(X',\theta')$ is an element $f$ of $\mathcal C(X,X')$ with $f\theta=\theta'T(f)$. This condition is linear in $f$, because $T$ is linear. For a monad the Eilenberg–Moore category is a full subcategory of the category of algebras of the functor $T$. The statements on coalgebras are dual.
:::

:::{prf:theorem} Free linear category
:label: thm-free-linear-category

Let $\mathcal C$ be a category. Let $k[\mathcal C]$ have the same objects as $\mathcal C$, and let its morphisms from $X$ to $Y$ be the elements of the free $k$-module on the set $\mathcal C(X,Y)$. The composition of $k[\mathcal C]$ is the $k$-bilinear map that extends the composition of $\mathcal C$.

1. This is a $k$-linear category, and the canonical maps $\mathcal C(X,Y)\to k[\mathcal C](X,Y)$ define a functor $J\colon\mathcal C\to k[\mathcal C]$.
1. For every $k$-linear category $\mathcal D$ and every functor $F\colon\mathcal C\to\mathcal D$ there is a unique $k$-linear functor $\overline F\colon k[\mathcal C]\to\mathcal D$ with $\overline FJ=F$. For two functors $F$ and $G$ from $\mathcal C$ to $\mathcal D$, the natural transformations from $\overline F$ to $\overline G$ are the same as the natural transformations from $F$ to $G$.

:::

:::{prf:proof}
(1) The associativity and the unit laws are equations between multilinear maps. So it is enough to check them on the elements of the bases, where they hold in $\mathcal C$.

(2) The functor $\overline F$ is $F$ on objects, and on morphisms it is the unique $k$-linear map that extends $F\colon\mathcal C(X,Y)\to\mathcal D(FX,FY)$. It is compatible with the composition, because this can be checked on the bases. For a family $\alpha_X\colon FX\to GX$ the equation $\overline G(f)\alpha_X=\alpha_Y\overline F(f)$ is linear in $f$. So it holds for all morphisms of $k[\mathcal C]$ if it holds for the morphisms of $\mathcal C$.
:::

## Modules over a linear category

:::{prf:definition} Module over a linear category
:label: def-module-over-a-linear-category

Let $\mathcal C$ be a small $k$-linear category. A *right $\mathcal C$-module* is a $k$-linear functor $M\colon\mathcal C^{\mathrm{op}}\to\mathbf{Mod}_k$, and a *left $\mathcal C$-module* is a $k$-linear functor $\mathcal C\to\mathbf{Mod}_k$. The morphisms are the natural transformations. The category of right $\mathcal C$-modules is written $\mathbf{Mod}\text{-}\mathcal C$. The right module $h_X=\mathcal C(-,X)$ is the module *represented by* $X$.
:::

:::{prf:theorem} Linear Yoneda lemma
:label: thm-linear-yoneda

Let $\mathcal C$ be a small $k$-linear category.

1. For every right $\mathcal C$-module $M$ and every object $X$ of $\mathcal C$, the map

   $$
   \mathrm{Hom}(h_X,M)\to M(X),\qquad\varphi\mapsto\varphi_X(1_X),
   $$

   is an isomorphism of $k$-modules, and it is natural in $X$ and $M$. Every natural transformation from $\mathcal C(-,X)$ to $M$ as functors with values in the category of sets is a morphism of modules.
1. The functor $X\mapsto h_X$ from $\mathcal C$ to $\mathbf{Mod}\text{-}\mathcal C$ is $k$-linear, full, and faithful, and it preserves all limits that exist in $\mathcal C$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-yoneda` the natural transformations between the functors with values in sets correspond to the elements $x$ of $M(X)$, where $x$ corresponds to the maps $\varphi_Y(f)=M(f)(x)$ for $f\colon Y\to X$. These maps are $k$-linear in $f$, because $M$ is a $k$-linear functor. So they form a morphism of modules, and the map of the statement is bijective. It is $k$-linear by the definition of the operations on natural transformations.

(2) For $M=h_{X'}$ the inverse of the isomorphism in (1) is the map $\mathcal C(X,X')\to\mathrm{Hom}(h_X,h_{X'})$ given by the functor. So the functor is $k$-linear, full, and faithful. Let $X$ be the limit of a diagram $(X_j)$ in $\mathcal C$. By {prf:ref}`prop-representables-preserve-limits` the set $\mathcal C(Y,X)$ is the limit of the sets $\mathcal C(Y,X_j)$ for every object $Y$. Limits of $k$-modules are formed on the underlying sets, and limits of functors are formed at each object ({prf:ref}`prop-limits-functor-categories`). So $h_X$ is the limit of the modules $h_{X_j}$.
:::

:::{prf:theorem} The category of modules
:label: thm-category-of-modules-over-a-linear-category

Let $\mathcal C$ be a small $k$-linear category.

1. The category $\mathbf{Mod}\text{-}\mathcal C$ is abelian and $k$-linear, and it has all small limits and colimits. They are formed at each object of $\mathcal C$. In particular, a sequence $L\to M\to N$ of $\mathcal C$-modules is exact if and only if $L(X)\to M(X)\to N(X)$ is exact for every object $X$ of $\mathcal C$.
1. The modules $h_X$, for the objects $X$ of $\mathcal C$, form a separating set of $\mathbf{Mod}\text{-}\mathcal C$. Every module is the cokernel of a morphism between direct sums of modules of the form $h_X$.

:::

:::{prf:proof}
(1) The category of all functors $\mathcal C^{\mathrm{op}}\to\mathbf{Mod}_k$ is abelian ({prf:ref}`ex-abelian-categories`) and $k$-linear ({prf:ref}`prop-constructions-of-linear-categories`), and its limits and colimits are formed at each object ({prf:ref}`prop-limits-functor-categories`). Let $(M_j)$ be a small diagram of $k$-linear functors. Its limit $M$ maps a morphism $f$ to the limit of the maps $M_j(f)$, and this is a $k$-linear function of $f$. So $M$ is a module, and the same argument applies to the colimit. So the full subcategory $\mathbf{Mod}\text{-}\mathcal C$ is closed under all small limits and colimits. In particular, it contains the kernels, the cokernels, the finite direct sums, and the images of its morphisms. So it is abelian, and exactness can be checked at each object.

(2) Let $\varphi\colon M\to N$ be a nonzero morphism, and let $x\in M(X)$ with $\varphi_X(x)\ne0$. By {prf:ref}`thm-linear-yoneda` there is a morphism $\psi\colon h_X\to M$ with $\psi_X(1_X)=x$. Then $\varphi\psi\ne0$. So the modules $h_X$ form a separating set. For a module $M$ let $P$ be the direct sum of the modules $h_X$ over all pairs $(X,x)$ with $x\in M(X)$. The morphisms that correspond to the elements $x$ define a morphism $P\to M$. It is an epimorphism, since its component at each object is surjective. In the same way there is an epimorphism from a direct sum $Q$ of modules $h_X$ to the kernel of $P\to M$. So $M$ is the cokernel of the composite $Q\to P$.
:::

:::{prf:example} Rings and matrices
:label: ex-linear-categories

1. A $k$-algebra $R$ defines a $k$-linear category $\Sigma R$ with one object $*$, with $\Sigma R(*,*)=R$, and with the multiplication of $R$ as composition. Every $k$-linear category with one object is of this form. The $k$-linear functors from $\Sigma R$ to $\Sigma S$ are the homomorphisms of $k$-algebras from $R$ to $S$. A left $\Sigma R$-module is a $k$-module $M$ with a homomorphism of $k$-algebras from $R$ to the ring of endomorphisms of $M$, which is a left $R$-module. In the same way, right $\Sigma R$-modules are right $R$-modules. The centre of $\Sigma R$ is the centre of the ring $R$.
1. Let $G$ be a group, considered as a category with one object. Then $k[G]$ is the category with one object that corresponds to the group algebra of $G$. By {prf:ref}`thm-free-linear-category`, its left modules are the $k$-modules with an action of $G$ by $k$-linear automorphisms.
1. Let $\mathcal C$ be a $k$-linear category with finitely many objects. The elements of the direct sum $R$ of the modules $\mathcal C(X,Y)$ can be multiplied like matrices, where the product of $g\in\mathcal C(Y',Z)$ and $f\in\mathcal C(X,Y)$ is $gf$ if $Y=Y'$ and is $0$ otherwise. This is a $k$-algebra with the unit element $\sum_X1_X$. A left $\mathcal C$-module $M$ defines a left $R$-module $\bigoplus_XM(X)$, and a left $R$-module $N$ defines a left $\mathcal C$-module with the values $1_XN$. These two constructions are inverse to each other up to isomorphism. So the left $\mathcal C$-modules are the left $R$-modules.
1. Let $\mathcal C$ have two objects $X$ and $Y$ with $\mathcal C(X,X)=k1_X\cong k$, $\mathcal C(Y,Y)=k1_Y\cong k$, $\mathcal C(X,Y)=kf\cong k$, and $\mathcal C(Y,X)=0$. A left $\mathcal C$-module is a homomorphism $M(X)\to M(Y)$ of $k$-modules. By (3) these homomorphisms are the left modules over the ring of lower triangular matrices of size $2$ with entries in $k$.
1. The category of sets is not preadditive. There is no map from a nonempty set to the empty set, whereas a group has at least one element.

:::

% history

In an exercise of a book of 1964, Freyd defined a pre-additive category as a category with a zero object and an addition of the morphisms with a common source and target, subject to the distributive laws, and called a functor between them additive if it preserves this addition (Exercise 2-A, p. 60 of {cite}`Freyd1964`). The foreword to the reprint adds that this exercise was rewritten for the second printing, and that the first printing had used the word monoidal for these categories. The same book shows that a functor between abelian categories that preserves kernels is additive (Theorem 3.12 of {cite}`Freyd1964`), that the additive functors from a small abelian category to the category of abelian groups form an abelian category (Theorem 5.11 of {cite}`Freyd1964`), and that the Yoneda lemma holds for them (Theorem 5.34 of {cite}`Freyd1964`). Mitchell regarded preadditive categories as rings with several objects {cite:p}`Mitchell1972`. Garkusha calls the categories of additive functors from a small preadditive category to the category of abelian groups module categories, and represents every Grothendieck category as a quotient category of such a category (Introduction and Theorem 4.1 of {cite}`Garkusha2001`).

Bar-Natan formed linear combinations of the morphisms of a category of cobordisms in order to construct Khovanov's homology for tangles (Section 3 of {cite}`BarNatan2005`). The Stacks Project defines linear categories as a preparation for differential graded categories (Tag 09MI of {cite}`StacksProject`).

% formalisation-note

In Mathlib, preadditive categories and additive functors are in `Mathlib/CategoryTheory/Preadditive/Basic.lean`, by Markus Himmel and Jakob von Raumer, and in `Mathlib/CategoryTheory/Preadditive/AdditiveFunctor.lean`, by Adam Topaz and Kim Morrison. Linear categories are in the directory `Mathlib/CategoryTheory/Linear`, also by Kim Morrison. The linear structures given by the centre are in `Mathlib/CategoryTheory/Center/Linear.lean`, by Joël Riou, and adjoints of additive functors are in `Mathlib/CategoryTheory/Adjunction/Additive.lean`, by Sophie Morel and Joël Riou. {prf:ref}`thm-functors-that-preserve-kernels` is in `Mathlib/CategoryTheory/Preadditive/LeftExact.lean`, by Markus Himmel and Jakob von Raumer, and the free linear category is in `Mathlib/Algebra/Category/ModuleCat/Adjunctions.lean`, by Kim Morrison and Johan Commelin. In Mathlib the scalars of a linear category form a semiring, which need not be commutative. The links do not cover {prf:ref}`thm-category-of-modules-over-a-linear-category`.
