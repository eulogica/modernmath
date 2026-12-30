(sec-triangulated-functors)=
# Triangulated functors

A triangulated functor is a functor between triangulated categories that commutes with the shifts and maps distinguished triangles to distinguished triangles. For example, the localisation functor from the homotopy category of complexes in an abelian category to the derived category is triangulated. An adjoint of a triangulated functor is again triangulated, and the opposite of a triangulated category is a triangulated category.

This page contains the following statements.

* {prf:ref}`prop-sums-in-pretriangulated-categories` is about direct sums and products of distinguished triangles, and {prf:ref}`prop-shifts-of-distinguished-triangles` about their shifts.
* {prf:ref}`def-triangulated-functor` introduces triangulated functors, and {prf:ref}`prop-properties-of-triangulated-functors` contains their basic properties.
* {prf:ref}`thm-adjoints-of-triangulated-functors` is about adjoint functors.
* {prf:ref}`thm-transfer-of-triangulated-structures` transfers the octahedron axiom along functors.
* {prf:ref}`thm-opposite-triangulated-category` is about the opposite category.
* {prf:ref}`prop-extensions-of-triangulated-functors` is a criterion for functors on a category of quotients, which applies to derived functors.
* {prf:ref}`ex-triangulated-functors` contains examples.

We use the notation of [](#sec-triangulated-categories) for shifts and triangles and that of [](#sec-functors-that-commute-with-shifts) for commutation structures. All shift functors on preadditive categories are additive.

## Sums and shifts of triangles

:::{prf:proposition} Sums and products of triangles
:label: prop-sums-in-pretriangulated-categories

Let $\mathcal C$ be a pretriangulated category.

1. The category $\mathcal C$ is additive. More precisely, let $X$ and $Z$ be objects of $\mathcal C$, and let $X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{0}X[1]$ be a distinguished triangle. Then there are arrows $r\colon Y\to X$ and $s\colon Z\to Y$ such that $Y$ with $f$, $s$, $r$, and $g$ is a biproduct of $X$ and $Z$.
1. Let $T_j=(X_j\to Y_j\to Z_j\to X_j[1])$ for $j\in J$ be a family of distinguished triangles such that the products of the families $(X_j)$, $(Y_j)$, and $(Z_j)$ exist. The triangle

   $$
   \prod_jX_j\longrightarrow\prod_jY_j\longrightarrow\prod_jZ_j\longrightarrow\Bigl(\prod_jX_j\Bigr)[1]
   $$

   whose last arrow is given by the isomorphism $(\prod_jX_j)[1]\cong\prod_jX_j[1]$ is distinguished. The dual statement holds for coproducts.
1. Let $T$ and $T'$ be triangles in $\mathcal C$. If $T\oplus T'$ is distinguished, then so are $T$ and $T'$.

:::

:::{prf:proof}
(1) A distinguished triangle of this form exists. For complete the zero map $Z[-1]\to X$ to a distinguished triangle $Z[-1]\to X\to Y\to Z[-1][1]$. Its rotation has the first object $X$, a third object isomorphic to $Z$, and the last arrow zero. By {prf:ref}`thm-representable-exactness-for-triangles` for the functors $\mathcal C(Z,-)$ and $\mathcal C(-,X)$ there are arrows $s\colon Z\to Y$ with $gs=1_Z$ and $r'\colon Y\to X$ with $r'f=1_X$. Let $r=r'-r'sg$. Then $rf=1_X$, since $gf=0$, and $rs=0$. The arrow $q=1_Y-fr-sg$ satisfies $gq=0$. So $q=ft$ for an arrow $t\colon Y\to X$, and $t=rft=rq=r-rfr-rsg=0$. Hence $fr+sg=1_Y$, and $Y$ is a biproduct. As $\mathcal C$ has a zero object, it is additive.

(2) The shift functor is an equivalence, and so it preserves products. Let $\prod_jX_j\to\prod_jY_j\to C\to(\prod_jX_j)[1]$ be a distinguished triangle whose first arrow is the product of the first arrows. The projections extend to morphisms from this triangle to the triangles $T_j$. They define a morphism to the product of the triangles that is the identity on the first two objects, with a third component $c\colon C\to\prod_jZ_j$. Let $W$ be an object of $\mathcal C$. The functor $\mathcal C(W,-)$ takes the distinguished triangle to an exact sequence. It also takes the product of the triangles to an exact sequence, since a product of exact sequences of abelian groups is exact. By the five lemma $\mathcal C(W,c)$ is bijective for every $W$. So $c$ is an isomorphism, and the product is distinguished. For coproducts we use the functors $\mathcal C(-,W)$.

(3) Let $T=(X\to Y\to Z\to X[1])$ and $T'=(X'\to Y'\to Z'\to X'[1])$, and let $T\oplus T'$ be distinguished. The functor $\mathcal C(W,-)$ takes $T\oplus T'$ to a long exact sequence as in {prf:ref}`thm-representable-exactness-for-triangles`, and this sequence is the direct sum of the sequences for $T$ and $T'$. So these are exact. Complete the first arrow of $T$ to a distinguished triangle $X\to Y\to C\to X[1]$. The inclusions of $X$ and $Y$ extend to a morphism from this triangle to $T\oplus T'$, and the composition with the projection to $T$ gives a morphism to $T$ that is the identity on $X$ and $Y$. The five lemma shows that $C\to Z$ is an isomorphism.
:::

:::{prf:proposition} Shifts of distinguished triangles
:label: prop-shifts-of-distinguished-triangles

Let $T=(X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1])$ be a triangle in a preadditive category with an integer shift. For $n\in\mathbb Z$ let $T[n]$ be the triangle

$$
X[n]\xrightarrow{(-1)^nf[n]}Y[n]\xrightarrow{(-1)^ng[n]}Z[n]\xrightarrow{(-1)^n\kappa_{n,X}\,h[n]}X[n][1],
$$

where $\kappa_{n,X}=d_{n,1,X}\,d_{1,n,X}^{-1}\colon X[1][n]\to X[n][1]$.

1. The functors $T\mapsto T[n]$ form an integer shift on the category of triangles, with the isomorphisms $e$ and $d_{m,n}$ in every component. The triangle $T[1]$ is the third rotation of $T$.
1. In a pretriangulated category $T$ is distinguished if and only if $T[n]$ is.

:::

:::{prf:proof}
(1) The isomorphisms $\kappa_n\colon S_nS_1\to S_1S_n$ satisfy

$$
(S_1e)\,\kappa_0=eS_1,\qquad(S_1d_{m,n})\,\kappa_{m+n}=(\kappa_nS_m)(S_n\kappa_m)(d_{m,n}S_1),
$$

since both sides of the second equation are composites of components of $d$ that agree by the first equation of {prf:ref}`def-integer-shift-of-category`. So $e$ and $d_{m,n}$ define isomorphisms of triangles $T[0]\to T$ and $T[m+n]\to T[m][n]$, and the equations for a shift hold because they hold in every component. The third rotation of $T$ is $X[1]\to Y[1]\to Z[1]\to X[1][1]$ with the arrows $-f[1]$, $-g[1]$, and $-h[1]$, and $\kappa_{1,X}=1$.

(2) By (1) and the rotation axiom $T$ is distinguished if and only if $T[1]$ is. As $T[n+1]\cong T[n][1]$, the assertion follows by induction for positive and negative $n$.
:::

## Triangulated functors

:::{prf:definition} Triangulated functor
:label: def-triangulated-functor

Let $F\colon\mathcal C\to\mathcal D$ be a functor that commutes with shifts, with the commutation structure $c$. For a triangle $T=(X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1])$ in $\mathcal C$ let $F(T)$ be the triangle

$$
FX\xrightarrow{\;F(f)\;}FY\xrightarrow{\;F(g)\;}FZ\xrightarrow{\;c_{1,X}F(h)\;}(FX)[1].
$$

Let $\mathcal C$ and $\mathcal D$ be pretriangulated categories. The functor $F$ is *triangulated*, or *exact*, if $F(T)$ is distinguished for every distinguished triangle $T$.
:::

:::{prf:proposition} Properties of triangulated functors
:label: prop-properties-of-triangulated-functors

Let $\mathcal C$, $\mathcal D$, and $\mathcal E$ be pretriangulated categories, and let $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal E$ be functors that commute with shifts.

1. The identity functor is triangulated. If $F$ and $G$ are triangulated, then so is $GF$.
1. A triangulated functor is additive.
1. If there is an isomorphism $F\cong F'$ that commutes with shifts, then $F$ is triangulated if and only if $F'$ is.
1. Suppose that $G$ is triangulated and fully faithful. A triangle $T$ in $\mathcal D$ is distinguished if and only if $G(T)$ is. The functor $F$ is triangulated if and only if $GF$ is.
1. Suppose that $F$ is triangulated and that every arrow of $\mathcal D$ is isomorphic to $F(f)$ for an arrow $f$ of $\mathcal C$. Then every distinguished triangle in $\mathcal D$ is isomorphic to $F(T)$ for a distinguished triangle $T$ in $\mathcal C$. The functor $G$ is triangulated if and only if $GF$ is.

:::

:::{prf:proof}
(1) We have $(GF)(T)=G(F(T))$ for the commutation structure of $GF$.

(2) Let $F$ be triangulated. The triangle $0\to0\to0\to0[1]$ is distinguished, and so is its image, whose first two arrows are identities of $F0$. By {prf:ref}`lem-successive-arrows-in-distinguished-triangles` their composite is zero. So $F0$ is a zero object, and $F$ maps zero arrows to zero arrows. For objects $X$ and $Z$ the triangle $FX\to F(X\oplus Z)\to FZ\xrightarrow{0}(FX)[1]$ is distinguished. Let $i_X,i_Z$ and $p_X,p_Z$ be the inclusions and projections of $X\oplus Z$. We have $F(p_X)F(i_X)=1$, $F(p_Z)F(i_Z)=1$, and $F(p_X)F(i_Z)=0$. The computation in the proof of {prf:ref}`prop-sums-in-pretriangulated-categories`(1) shows that $F(X\oplus Z)$ is a biproduct of $FX$ and $FZ$ with the images of the inclusions and projections. So $F$ is additive by {prf:ref}`prop-additive-structure-unique`.

(3) The isomorphism induces isomorphisms of triangles $F(T)\cong F'(T)$.

(4) Let $T$ be a triangle in $\mathcal D$ with the first arrow $f$ such that $G(T)$ is distinguished, and let $T'$ be a distinguished triangle with the first arrow $f$. By {prf:ref}`prop-comparison-of-distinguished-completions` there is an isomorphism $G(T)\cong G(T')$ that is the identity on the first two objects. As $G$ is fully faithful, it is the image of an isomorphism $T\cong T'$. So $T$ is distinguished. The second assertion follows from the first for the triangles $F(T)$.

(5) Let $T'$ be a distinguished triangle in $\mathcal D$ with the first arrow $f'$. There are an arrow $f$ of $\mathcal C$ and an isomorphism $f'\cong F(f)$. Let $T$ be a distinguished triangle with the first arrow $f$. By {prf:ref}`prop-comparison-of-distinguished-completions` we have $T'\cong F(T)$. If $GF$ is triangulated, then $G(T')\cong(GF)(T)$ is distinguished.
:::

:::{prf:theorem} Adjoints of triangulated functors
:label: thm-adjoints-of-triangulated-functors

Let $\mathcal C$ and $\mathcal D$ be pretriangulated categories, and let $F\colon\mathcal C\to\mathcal D$ be left adjoint to $G\colon\mathcal D\to\mathcal C$. Suppose that both functors have commutation structures for which the unit and the counit commute with shifts. Then $F$ is triangulated if and only if $G$ is triangulated. In particular, a quasi-inverse of a triangulated equivalence is triangulated.
:::

:::{prf:proof}
Let $F$ be triangulated, and let $T=(X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1])$ be a distinguished triangle in $\mathcal D$. Complete $G(f)$ to a distinguished triangle $T'=(GX\to GY\to C\to(GX)[1])$. By the axiom on morphisms of triangles there is a morphism $F(T')\to T$ whose first two components are $\varepsilon_X$ and $\varepsilon_Y$. Let $u\colon FC\to Z$ be its third component, and let $v\colon C\to GZ$ be the arrow that corresponds to $u$ under the adjunction. Since the unit and the counit commute with shifts, $(1,1,v)$ is a morphism $T'\to G(T)$. For an object $W$ of $\mathcal C$ the functor $\mathcal C(W,-)$ takes $G(T)$ to a sequence that is isomorphic to the sequence of the groups $\mathcal D(FW,-)$ for $T$, by the adjunction and the isomorphisms $\mathcal C(W,(GX)[1])\cong\mathcal C(W,G(X[1]))\cong\mathcal D(FW,X[1])$. So it is exact, and it remains exact if we continue it with the terms for $X[1]$ and $Y[1]$. The five lemma shows that $\mathcal C(W,v)$ is bijective for all $W$. Hence $v$ is an isomorphism and $G(T)$ is distinguished. The other implication follows by duality from {prf:ref}`thm-opposite-triangulated-category`. The last assertion follows from {prf:ref}`thm-adjoint-functors-and-shifts`.
:::

:::{prf:theorem} Transfer of the octahedron axiom
:label: thm-transfer-of-triangulated-structures

Let $F\colon\mathcal C\to\mathcal D$ be a triangulated functor between pretriangulated categories.

1. If $F$ is fully faithful and $\mathcal D$ is a triangulated category, then $\mathcal C$ is a triangulated category.
1. Suppose that for every pair of arrows $X'\to Y'\to Z'$ of $\mathcal D$ there are a pair $X\to Y\to Z$ of arrows of $\mathcal C$ and isomorphisms $X'\cong FX$, $Y'\cong FY$, and $Z'\cong FZ$ that are compatible with the arrows. If $\mathcal C$ is a triangulated category, then so is $\mathcal D$.

:::

:::{prf:proof}
(1) Let $T_f$, $T_{gf}$, and $T_g$ be distinguished triangles in $\mathcal C$ as in {prf:ref}`def-triangulated-category`. The octahedron axiom for their images gives arrows $F(C_f)\to F(C_{gf})\to F(C_g)$. They are the images of arrows $a$ and $b$, which satisfy the required equations because $F$ is faithful. The image of the triangle of the cones is distinguished, and hence the triangle is distinguished by {prf:ref}`prop-properties-of-triangulated-functors`(4).

(2) The octahedron axiom for a pair of arrows does not depend on the choice of the distinguished triangles, by {prf:ref}`prop-comparison-of-distinguished-completions`, and it is invariant under isomorphisms of the pair. So it suffices to consider the images of pairs of arrows of $\mathcal C$ and the images of distinguished triangles in $\mathcal C$. The image of the arrows $a$ and $b$ for $\mathcal C$ satisfies the axiom for $\mathcal D$.
:::

## The opposite category

:::{prf:theorem} Opposite of a triangulated category
:label: thm-opposite-triangulated-category

Let $\mathcal C$ be a pretriangulated category. For a triangle $T=(X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1])$ in $\mathcal C$ let $T^{\mathrm{op}}$ be the triangle

$$
Z\xrightarrow{\;g\;}Y\xrightarrow{\;f\;}X\xrightarrow{\;h'\;}Z[-1]\qquad\text{with}\qquad h'=\eta_X^{-1}\,h[-1]\colon Z[-1]\to X
$$

in $\mathcal C^{\mathrm{op}}$, where $\eta_X\colon X\to X[1][-1]$ is the isomorphism of {prf:ref}`def-integer-shift-of-category`.

1. The category $\mathcal C^{\mathrm{op}}$ with the shift of {prf:ref}`prop-shift-on-the-opposite-category` and with the triangles that are isomorphic to $T^{\mathrm{op}}$ for a distinguished triangle $T$ in $\mathcal C$ is a pretriangulated category. The triangle $T$ is distinguished if and only if $T^{\mathrm{op}}$ is. The distinguished triangles in $(\mathcal C^{\mathrm{op}})^{\mathrm{op}}=\mathcal C$ are the given ones.
1. If $\mathcal C$ is a triangulated category, then so is $\mathcal C^{\mathrm{op}}$.
1. A functor $F\colon\mathcal C\to\mathcal D$ between pretriangulated categories that commutes with shifts is triangulated if and only if $F^{\mathrm{op}}$ is.

:::

:::{prf:proof}
(1) The assignment $T\mapsto T^{\mathrm{op}}$ is an equivalence from the opposite of the category of triangles in $\mathcal C$ to the category of triangles in $\mathcal C^{\mathrm{op}}$, since $h\mapsto h'$ is a bijection $\mathcal C(Z,X[1])\to\mathcal C(Z[-1],X)$ that is natural in $X$ and $Z$, and it is its own quasi-inverse. This gives the second and the third assertion.

Let $\sigma$ be the inverse of the rotation from the proof of {prf:ref}`prop-rotation-of-triangles`. The triangle $\sigma T$ is

$$
Z[-1]\xrightarrow{-h'}X\xrightarrow{f}Y\xrightarrow{\varepsilon_Z^{-1}g}Z[-1][1],
$$

and $(\varepsilon_Z^{-1}g)'=\eta_{Z[-1]}^{-1}(\varepsilon_Z^{-1})[-1]\,g[-1]=g[-1]$ by the equation $(R\varepsilon)(\eta R)=1_R$. So $(\sigma T)^{\mathrm{op}}$ is the triangle $Y\to X\to Z[-1]\to Y[-1]$ with the arrows $f$, $-h'$, and $g[-1]$, and it is isomorphic to the triangle with the arrows $f$, $h'$, and $-g[-1]$, the rotation of $T^{\mathrm{op}}$. Hence the rotation axiom for $\mathcal C$ implies the one for $\mathcal C^{\mathrm{op}}$.

For an object $X$ the triangle $0\to X\xrightarrow{1}X\to0[1]$ in $\mathcal C$ is distinguished, because it is isomorphic to the image of $X\xrightarrow{1}X\to0\to X[1]$ under $\sigma$. Its opposite is $X\xrightarrow{1}X\to0\to X[-1]$. For an arrow $f\colon X\to Y$ of $\mathcal C$ there is a distinguished triangle in $\mathcal C$ with the second arrow $f$, a suitable inverse rotation, and its opposite has the first arrow $f\colon Y\to X$. A commuting square between the second arrows of two distinguished triangles in $\mathcal C$ extends to a morphism of triangles by the rotation axiom. This gives the extension axiom for $\mathcal C^{\mathrm{op}}$.

(2) Let $X\xrightarrow{f}Y\xrightarrow{g}Z$ be arrows of $\mathcal C$. By (1) the distinguished triangles in $\mathcal C^{\mathrm{op}}$ whose first arrows are $g$, $gf$, and $f$ are the opposites of distinguished triangles

$$
\begin{gathered}
K_g\xrightarrow{k_g}Y\xrightarrow{g}Z\xrightarrow{w_g}K_g[1],\qquad
K_{gf}\xrightarrow{k_{gf}}X\xrightarrow{gf}Z\xrightarrow{w_{gf}}K_{gf}[1],\\
K_f\xrightarrow{k_f}X\xrightarrow{f}Y\xrightarrow{w_f}K_f[1].
\end{gathered}
$$

We apply the octahedron axiom for $\mathcal C$ to their rotations. It gives arrows $K_f[1]\to K_{gf}[1]\to K_g[1]$, which we write as $b[1]$ and $a[1]$ with $b\colon K_f\to K_{gf}$ and $a\colon K_{gf}\to K_g$, and a distinguished triangle with the arrows $b[1]$, $a[1]$, and $-w_f[1]\,k_g[1]$. The equations are

$$
b[1]\,w_f=w_{gf}\,g,\quad k_{gf}\,b=k_f,\quad a[1]\,w_{gf}=w_g,\quad k_g\,a=f\,k_{gf}.
$$

The triangle with the arrows $b[1]$, $a[1]$, and $-(w_fk_g)[1]$ is isomorphic to the triangle with the arrows $-b[1]$, $-a[1]$, and $-(w_fk_g)[1]$. So by {prf:ref}`prop-shifts-of-distinguished-triangles` the triangle $K_f\xrightarrow{b}K_{gf}\xrightarrow{a}K_g\xrightarrow{w_fk_g}K_f[1]$ is distinguished. Its opposite is the triangle of the cones in $\mathcal C^{\mathrm{op}}$ for the arrows $a\colon K_g\to K_{gf}$ and $b\colon K_{gf}\to K_f$ of $\mathcal C^{\mathrm{op}}$, and the four equations are the conditions of {prf:ref}`def-triangulated-category`.

(3) The triangle $F^{\mathrm{op}}(T^{\mathrm{op}})$ is isomorphic to $F(T)^{\mathrm{op}}$ by the definition of the commutation structure of $F^{\mathrm{op}}$. So the assertion follows from (1).
:::

## Extensions of triangulated functors

:::{prf:proposition} Criterion for triangulated extensions
:label: prop-extensions-of-triangulated-functors

Let $\mathcal C$, $\mathcal D$, and $\mathcal E$ be pretriangulated categories, let $L\colon\mathcal C\to\mathcal D$ and $F\colon\mathcal C\to\mathcal E$ be triangulated functors, and let $G\colon\mathcal D\to\mathcal E$ be a functor that commutes with shifts, with a natural transformation $\xi\colon F\to GL$ that commutes with shifts.

1. Suppose that for every arrow $u$ of $\mathcal D$ there is a distinguished triangle $T=(X\xrightarrow{f}Y\to Z\to X[1])$ in $\mathcal C$ such that $u$ is isomorphic to $L(f)$ and $\xi_X$, $\xi_Y$, and $\xi_Z$ are isomorphisms. Then $G$ is triangulated.
1. Let $\Phi\colon(\mathcal C_1,W_1)\to(\mathcal C,W)$ be a right derivability structure such that $\Phi$ is a triangulated functor between pretriangulated categories, $L$ is a localisation at $W$, every arrow of $\mathcal D$ is isomorphic to an arrow $L(f)$, and every arrow of $\mathcal C$ has a right resolution. If $F\Phi$ inverts $W_1$, then the right derived functor of $F$ with respect to $L$ is triangulated.

:::

:::{prf:proof}
(1) Let $T'$ be a distinguished triangle in $\mathcal D$ with the first arrow $u$, and let $T$ be as in the hypothesis. By {prf:ref}`prop-comparison-of-distinguished-completions` the triangles $T'$ and $L(T)$ are isomorphic. Since $\xi$ commutes with shifts, it defines an isomorphism $F(T)\to G(L(T))$. So $G(T')\cong F(T)$ is distinguished.

(2) By {prf:ref}`thm-derived-functors-and-shifts` the derived functor $\mathrm RF$ and $\xi\colon F\to\mathrm RF\,L$ commute with shifts. Let $u$ be an arrow of $\mathcal D$. It is isomorphic to $L(f)$ for an arrow $f$ of $\mathcal C$. Since $f$ has a right resolution, $L(f)$ is isomorphic to $L\Phi(g)$ for an arrow $g$ of $\mathcal C_1$. Let $T$ be a distinguished triangle in $\mathcal C_1$ with the first arrow $g$. By {prf:ref}`thm-derived-functors-from-derivability-structures`(2) the transformation $\xi$ is an isomorphism at the objects of $\Phi(T)$, and (1) applies.
:::

:::{prf:example} Triangulated functors
:label: ex-triangulated-functors

1. For an additive functor $F\colon\mathcal A\to\mathcal B$ between additive categories the functor $\mathrm K(F)\colon\mathrm K(\mathcal A)\to\mathrm K(\mathcal B)$ is triangulated by {prf:ref}`thm-homotopy-category-is-triangulated`. For an abelian category $\mathcal A$ the functor $\gamma\colon\mathrm K(\mathcal A)\to\mathrm D(\mathcal A)$ is triangulated by {prf:ref}`thm-derived-category-is-triangulated`.
1. Let $F\colon\mathcal A\to\mathcal B$ be an additive functor between abelian categories, and suppose that $\mathcal A$ has enough injectives. The inclusion of $\mathrm K^+(\mathcal I)$ in $\mathrm K^+(\mathcal A)$ is a right derivability structure by {prf:ref}`ex-derivability-structures`(1). Every arrow of $\mathrm D^+(\mathcal A)$ is isomorphic to the image of an arrow of $\mathrm K^+(\mathcal A)$, and every arrow of $\mathrm K^+(\mathcal A)$ has a right resolution, because the objects of $\mathrm K^+(\mathcal I)$ are local. So $\mathrm RF\colon\mathrm D^+(\mathcal A)\to\mathrm D^+(\mathcal B)$ is triangulated by {prf:ref}`prop-extensions-of-triangulated-functors`(2).
1. Let $\mathcal C$ be a pretriangulated category. The shift functor $S_n$ commutes with shifts by the isomorphisms $S_nS_m\cong S_mS_n$ that $d$ defines, and also by the products of these isomorphisms with $(-1)^{mn}$. With the second structure it is triangulated by {prf:ref}`prop-shifts-of-distinguished-triangles`, because the triangle with the arrows $f[n]$, $g[n]$, and $(-1)^n\kappa_{n,X}h[n]$ is isomorphic to $T[n]$.

:::

% history

Verdier defines exact functors between triangulated categories as graded functors that preserve distinguished triangles (Chapter II, Definition 1.1.3 of {cite}`Verdier1996`). The Stacks Project uses the names exact functor and triangulated functor (Tag 014V of {cite}`StacksProject`), and Yekutieli uses the second (Definition 5.2.1 of {cite}`Yekutieli2020`). Krause states that an adjoint of an exact functor is exact, for both adjoints, and refers to a book of Neeman for the proof (Lemma 4.2.1 of {cite}`Krause2010`).

Verdier defines the opposite of a triangulated category (Chapter II, Section 1.1.7 of {cite}`Verdier1996`). The convention on this page is the same. It has no signs, and the opposite of the opposite category is the given triangulated category. Beilinson, Bernstein, and Deligne use this triangulated structure for arguments by duality (Section 1.1.1 of {cite}`BeilinsonBernsteinDeligne1982`). Other sign conventions are in use. Yekutieli describes a structure with a sign in the third arrow, and explains the difficulty of comparing it with the homotopy category of complexes (Section 5.6 and Remark 5.6.12 of {cite}`Yekutieli2020`). For this category Yekutieli transports the triangulated structure from the homotopy category of the opposite category.

% formalisation-note

In Mathlib, Joël Riou formalises triangulated functors in `Mathlib/CategoryTheory/Triangulated/Functor.lean` and the shift of triangles in `TriangleShift.lean` in the same directory. The directory `Opposite` contains the triangulated structure of the opposite category, by Riou, Sophie Morel, and Justus Springer, and `Adjunction.lean` by Riou and Morel is about adjoint functors. The criterion for derived functors is in the files `RightDerivedTriangulated.lean` and `DerivesTriangulated.lean`. The links do not cover the statement on coproducts in part (2) and part (3) of {prf:ref}`prop-sums-in-pretriangulated-categories`, and the examples.
