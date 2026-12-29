(sec-exact-squares)=
# Exact squares

An exact square is a square of functors, commutative up to a natural transformation, along which pointwise Kan extensions can be computed. If one restricts a Kan extension along the bottom functor of the square, then one obtains the Kan extension of the functor restricted along the top functor. For example, the comma category of two functors with the same target gives an exact square. Exact squares are used to compute derived functors with resolutions ([](#sec-derivability-structures)).

This page contains the following statements.

* {prf:ref}`def-exact-square` introduces exact squares, and {prf:ref}`thm-criteria-for-exact-squares` characterises them by final and initial functors.
* {prf:ref}`thm-composition-of-exact-squares` is about horizontal and vertical composition, and {prf:ref}`prop-products-of-exact-squares` about products.
* {prf:ref}`thm-exact-squares-and-adjoint-functors` compares exactness with the condition that a mate is an isomorphism.
* {prf:ref}`prop-examples-of-exact-squares` gives examples, and {prf:ref}`prop-exact-squares-and-homotopies` is a criterion that uses homotopies.
* {prf:ref}`thm-exact-squares-and-kan-extensions` is about pointwise Kan extensions, and {prf:ref}`thm-exactness-by-base-change` characterises exact squares by them.
* {prf:ref}`ex-exact-squares` contains examples.

We use the notation for comma categories, final functors, and Kan extensions of [](#sec-comma-categories), [](#sec-final-functors), and [](#sec-kan-extensions). We enlarge the universe so that all categories on this page are small ({prf:ref}`rem-foundations`).

## Squares of functors

:::{prf:definition} Exact square
:label: def-exact-square

A *square of functors* consists of functors

$$
T\colon\mathcal C_1\to\mathcal C_2,\qquad L\colon\mathcal C_1\to\mathcal C_3,\qquad R\colon\mathcal C_2\to\mathcal C_4,\qquad B\colon\mathcal C_3\to\mathcal C_4
$$

and a natural transformation $w\colon RT\to BL$. The functors are the *top*, the *left*, the *right*, and the *bottom* functor of the square. For objects $X_2$ of $\mathcal C_2$ and $X_3$ of $\mathcal C_3$ and an arrow $g\colon RX_2\to BX_3$ let $\mathcal J_g$ be the following category. Its objects are the triples $(X,a,b)$ of an object $X$ of $\mathcal C_1$ and arrows $a\colon X_2\to TX$ and $b\colon LX\to X_3$ with

$$
B(b)\,w_X\,R(a)=g .
$$

An arrow $(X,a,b)\to(X',a',b')$ is an arrow $f\colon X\to X'$ of $\mathcal C_1$ with $T(f)a=a'$ and $b'L(f)=b$. The square is *exact* if the category $\mathcal J_g$ is connected for all $X_2$, $X_3$, and $g$.
:::

A square whose four functors are given and that commutes, $RT=BL$, is regarded as a square with $w=1$. Exact squares are also called *Guitart exact*. The *opposite* of the square $w$ is the square with the top functor $L^{\mathrm{op}}$, the left functor $T^{\mathrm{op}}$, the right functor $B^{\mathrm{op}}$, the bottom functor $R^{\mathrm{op}}$, and the natural transformation $w^{\mathrm{op}}\colon B^{\mathrm{op}}L^{\mathrm{op}}\to R^{\mathrm{op}}T^{\mathrm{op}}$.

:::{prf:theorem} Criteria for exactness
:label: thm-criteria-for-exact-squares

For a square $w\colon RT\to BL$ of functors the following conditions are equivalent.

1. The square is exact.
1. For every object $X_3$ of $\mathcal C_3$ the functor

   $$
   L\downarrow X_3\longrightarrow R\downarrow BX_3,\qquad(X,b)\mapsto(TX,B(b)w_X),
   $$

   is final.
1. For every object $X_2$ of $\mathcal C_2$ the functor

   $$
   X_2\downarrow T\longrightarrow RX_2\downarrow B,\qquad(X,a)\mapsto(LX,w_XR(a)),
   $$

   is initial.
1. The opposite square is exact.

:::

:::{prf:proof}
Let $\Phi$ be the functor in (2). An object of $R\downarrow BX_3$ is a pair $(X_2,g)$ with $g\colon RX_2\to BX_3$. An object of the comma category $(X_2,g)\downarrow\Phi$ consists of an object $(X,b)$ of $L\downarrow X_3$ and an arrow $a\colon X_2\to TX$ with $B(b)w_XR(a)=g$. So this category is $\mathcal J_g$, and (1) and (2) are equivalent. In the same way the comma category $\Psi\downarrow(X_3,g)$ for the functor $\Psi$ in (3) is $\mathcal J_g$, and (1) and (3) are equivalent. The category $\mathcal J_g$ of the opposite square is the opposite category of $\mathcal J_g$ for the given square. A category is connected if and only if its opposite is.
:::

:::{prf:theorem} Composition of exact squares
:label: thm-composition-of-exact-squares

Let $w\colon RT\to BL$ be a square of functors as in {prf:ref}`def-exact-square`.

1. Let $w'\colon R'B\to B'L'$ be a square with the top functor $B\colon\mathcal C_3\to\mathcal C_4$, and let

   $$
   w''=(B'L'L\xleftarrow{\;w'L\;}R'BL\xleftarrow{\;R'w\;}R'RT)
   $$

   be the vertical composite, a square with the top functor $T$ and the bottom functor $B'$. If $w$ and $w'$ are exact, then so is $w''$. If $w$ and $w''$ are exact and $R$ is essentially surjective, then $w'$ is exact.
1. Let $w'\colon R'T'\to B'R$ be a square with the left functor $R\colon\mathcal C_2\to\mathcal C_4$, and let

   $$
   w''=(B'BL\xleftarrow{\;B'w\;}B'RT\xleftarrow{\;w'T\;}R'T'T)
   $$

   be the horizontal composite, a square with the left functor $L$ and the right functor $R'$. If $w$ and $w'$ are exact, then so is $w''$. If $w$ and $w''$ are exact and $B$ is essentially surjective, then $w'$ is exact.

:::

:::{prf:proof}
(1) We use condition (3) of {prf:ref}`thm-criteria-for-exact-squares`. For an object $X_2$ of $\mathcal C_2$ the functor $X_2\downarrow T\to R'RX_2\downarrow B'$ of the square $w''$ is the composite

$$
X_2\downarrow T\longrightarrow RX_2\downarrow B\longrightarrow R'RX_2\downarrow B'
$$

of the functor of $w$ at $X_2$ and the functor of $w'$ at $RX_2$. By {prf:ref}`prop-final-composition`, in its dual form, a composite of initial functors is initial. If the first functor and the composite are initial, then so is the second one. So under the hypotheses of the last assertion the functor of $w'$ is initial at all objects $RX_2$. An isomorphism $X\cong RX_2$ in $\mathcal C_4$ gives isomorphisms of the comma categories at $X$ and at $RX_2$ that are compatible with the functors of $w'$. So the functor of $w'$ at $X$ is initial for every object $X$ of $\mathcal C_4$.

(2) We use condition (2) of {prf:ref}`thm-criteria-for-exact-squares`. For an object $X_3$ of $\mathcal C_3$ the functor $L\downarrow X_3\to R'\downarrow B'BX_3$ of the square $w''$ is the composite of the functor $L\downarrow X_3\to R\downarrow BX_3$ of $w$ and the functor $R\downarrow BX_3\to R'\downarrow B'BX_3$ of $w'$ at $BX_3$. So the assertions follow from {prf:ref}`prop-final-composition` as in (1).
:::

:::{prf:proposition} Products of exact squares
:label: prop-products-of-exact-squares

Let $J$ be a finite set, and for $j\in J$ let $w_j\colon R_jT_j\to B_jL_j$ be a square of functors. If all squares $w_j$ are exact, then the square $\prod_jw_j$ with the functors $\prod_jT_j$, $\prod_jL_j$, $\prod_jR_j$, and $\prod_jB_j$ is exact.
:::

:::{prf:proof}
The category $\mathcal J_g$ for a family $g=(g_j)$ is the product of the categories $\mathcal J_{g_j}$. A finite product of connected categories is connected. For it has an object, and any two objects are joined by a zigzag that changes one coordinate after the other.
:::

:::{prf:theorem} Exact squares and adjoint functors
:label: thm-exact-squares-and-adjoint-functors

Let $w\colon RT\to BL$ be a square of functors.

1. Suppose that $L$ has a right adjoint $L'$ and that $R$ has a right adjoint $R'$. The square is exact if and only if the mate

   $$
   TL'\longrightarrow R'RTL'\xrightarrow{\;R'wL'\;}R'BLL'\longrightarrow R'B
   $$

   is an isomorphism, where the first arrow is given by the unit of $R\dashv R'$ and the last one by the counit of $L\dashv L'$.
1. Suppose that $T$ has a left adjoint $T'$ and that $B$ has a left adjoint $B'$. The square is exact if and only if the mate

   $$
   B'R\longrightarrow B'RTT'\xrightarrow{\;B'wT'\;}B'BLT'\longrightarrow LT'
   $$

   is an isomorphism, where the first arrow is given by the unit of $T'\dashv T$ and the last one by the counit of $B'\dashv B$.

:::

:::{prf:proof}
(1) Let $X_3$ be an object of $\mathcal C_3$. The category $L\downarrow X_3$ has the terminal object $(L'X_3,\epsilon)$, and $R\downarrow BX_3$ has the terminal object $(R'BX_3,\epsilon)$. By {prf:ref}`prop-final-examples`(1) and {prf:ref}`prop-final-composition` the functor $L\downarrow X_3\to R\downarrow BX_3$ is final if and only if the image of $(L'X_3,\epsilon)$ is a terminal object. This image is $TL'X_3$ with the arrow $B(\epsilon)w_{L'X_3}\colon RTL'X_3\to BX_3$. It is terminal if and only if the corresponding arrow $TL'X_3\to R'BX_3$ is an isomorphism, and this arrow is the component of the mate at $X_3$. So the assertion follows from {prf:ref}`thm-criteria-for-exact-squares`.

(2) This is (1) for the opposite square.
:::

:::{prf:proposition} Examples of exact squares
:label: prop-examples-of-exact-squares

1. Let $w\colon RT\to BL$ be a natural isomorphism. If $T$ and $B$ are equivalences of categories, or if $L$ and $R$ are equivalences of categories, then the square is exact.
1. Let $R\colon\mathcal C_2\to\mathcal C_4$ and $B\colon\mathcal C_3\to\mathcal C_4$ be functors. The square whose top and left functors are the projections of the comma category $R\downarrow B$, with the natural transformation $\kappa$ whose component at $(X_2,X_3,h)$ is $h$, is exact.
1. Let $\mathbf 1$ be the category with one arrow. A functor $K\colon\mathcal J\to\mathcal D$ is final if and only if the commutative square with the top functor $K$, the left functor $\mathcal J\to\mathbf 1$, the right functor $\mathcal D\to\mathbf 1$, and the bottom functor $1_{\mathbf 1}$ is exact.
1. Let $F\colon\mathcal C\to\mathcal D$ be a functor and let $X$ be an object of $\mathcal C$ such that all products $X\times Y$ exist in $\mathcal C$ and are preserved by $F$. The commutative square with the top functor $\mathcal C/X\to\mathcal D/FX$ induced by $F$, the bottom functor $F$, and the forgetful functors $\mathcal C/X\to\mathcal C$ and $\mathcal D/FX\to\mathcal D$ as left and right functors is exact.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-adjoint-equivalence` an equivalence is part of an adjunction whose unit and counit are isomorphisms. So the mates in {prf:ref}`thm-exact-squares-and-adjoint-functors` are isomorphisms.

(2) Let $g\colon RX_2\to BX_3$ be an arrow. The category $\mathcal J_g$ contains the object $c=((X_2,X_3,g),1,1)$. Let $((X_2',X_3',h),a,b)$ be an object of $\mathcal J_g$, so that $a\colon X_2\to X_2'$, $b\colon X_3'\to X_3$, and $B(b)hR(a)=g$. The pairs $(a,1)$ and $(1,b)$ are arrows

$$
((X_2',X_3',h),a,b)\longleftarrow((X_2,X_3',hR(a)),1,b)\longrightarrow((X_2,X_3,g),1,1)
$$

of $\mathcal J_g$. So $\mathcal J_g$ is connected.

(3) For an object $d$ of $\mathcal D$ the category $\mathcal J_g$ for the only possible $g$ is $d\downarrow K$.

(4) Let $p\colon A\to FX$ be an object of $\mathcal D/FX$, let $Y$ be an object of $\mathcal C$, and let $g\colon A\to FY$ be an arrow. An object of $\mathcal J_g$ is given by arrows $x\colon Z\to X$ and $y\colon Z\to Y$ of $\mathcal C$ and an arrow $a\colon A\to FZ$ with $F(x)a=p$ and $F(y)a=g$. Since $F$ preserves the product $X\times Y$, there is a unique arrow $a_0\colon A\to F(X\times Y)$ with the components $p$ and $g$. With the projections of $X\times Y$ it is a terminal object of $\mathcal J_g$. So $\mathcal J_g$ is connected.
:::

:::{prf:proposition} Exact squares and homotopies
:label: prop-exact-squares-and-homotopies

Let $w\colon RT\to BL$ be a square of functors in which $w$ is an isomorphism, $T$ is full and essentially surjective, and $B$ is full. Suppose that for any two arrows $f_0,f_1\colon LX\to Y$ of $\mathcal C_3$ with $B(f_0)=B(f_1)$ there are arrows $i_0,i_1\colon X\to P$ of $\mathcal C_1$ and $h\colon LP\to Y$ of $\mathcal C_3$ with

$$
T(i_0)=T(i_1),\qquad hL(i_0)=f_0,\qquad hL(i_1)=f_1 .
$$

Then the square is exact.
:::

:::{prf:proof}
Let $g\colon RX_2\to BX_3$ be an arrow. Since $T$ is essentially surjective, there are an object $X$ of $\mathcal C_1$ and an isomorphism $a\colon X_2\to TX$. Since $B$ is full, there is an arrow $b\colon LX\to X_3$ with $B(b)=g\,R(a)^{-1}w_X^{-1}$. So $(X,a,b)$ is an object of $\mathcal J_g$. Let $(X',a',b')$ be another object. Since $T$ is full, there is an arrow $f\colon X\to X'$ with $T(f)=a'a^{-1}$. It is an arrow $(X,a,b'L(f))\to(X',a',b')$ of $\mathcal J_g$. It remains to join $(X,a,f_0)$ and $(X,a,f_1)$, where $f_0=b$ and $f_1=b'L(f)$. As $w_XR(a)$ is an isomorphism, $B(f_0)=B(f_1)$. Let $i_0$, $i_1$, and $h$ be as in the hypothesis, and let $\tilde a=T(i_0)a=T(i_1)a$. The naturality of $w$ gives

$$
B(h)\,w_P\,R(\tilde a)=B(h)\,BL(i_0)\,w_X\,R(a)=B(f_0)\,w_X\,R(a)=g .
$$

So $(P,\tilde a,h)$ is an object of $\mathcal J_g$, and $i_0\colon(X,a,f_0)\to(P,\tilde a,h)$ and $i_1\colon(X,a,f_1)\to(P,\tilde a,h)$ are arrows of $\mathcal J_g$.
:::

## Kan extensions

:::{prf:theorem} Exact squares and pointwise Kan extensions
:label: thm-exact-squares-and-kan-extensions

Let $w\colon RT\to BL$ be an exact square, and let $\mathcal E$ be a category.

1. Let $F\colon\mathcal C_2\to\mathcal E$ and $K\colon\mathcal C_4\to\mathcal E$ be functors with a natural transformation $\eta\colon F\to KR$, and let $\eta'=(Kw)(\eta T)\colon FT\to KRT\to KBL$. If $(K,\eta)$ is a pointwise left Kan extension of $F$ along $R$, then $(KB,\eta')$ is a pointwise left Kan extension of $FT$ along $L$. The converse holds if $B$ is essentially surjective.
1. Let $G\colon\mathcal C_3\to\mathcal E$ and $K\colon\mathcal C_4\to\mathcal E$ be functors with a natural transformation $\varepsilon\colon KB\to G$, and let $\varepsilon'=(\varepsilon L)(Kw)\colon KRT\to KBL\to GL$. If $(K,\varepsilon)$ is a pointwise right Kan extension of $G$ along $B$, then $(KR,\varepsilon')$ is a pointwise right Kan extension of $GL$ along $T$. The converse holds if $R$ is essentially surjective.

:::

:::{prf:proof}
(1) Let $X_3$ be an object of $\mathcal C_3$, and let $\Phi\colon L\downarrow X_3\to R\downarrow BX_3$ be the final functor of {prf:ref}`thm-criteria-for-exact-squares`(2). The restriction along $\Phi$ of the diagram $(X_2,g)\mapsto FX_2$ on $R\downarrow BX_3$ is the diagram $(X,b)\mapsto FTX$ on $L\downarrow X_3$. The restriction of the cone of the arrows $K(g)\eta_{X_2}$ consists of the arrows

$$
K(B(b)w_X)\,\eta_{TX}=KB(b)\,\eta'_X .
$$

By {prf:ref}`thm-final-functor-colimits`(2) the first cone is a colimit cone if and only if the second one is. This proves the first assertion. If $(KB,\eta')$ is a pointwise left Kan extension, then the condition for $(K,\eta)$ holds at all objects $BX_3$. If $B$ is essentially surjective, it holds at all objects of $\mathcal C_4$.

(2) This is (1) for the opposite square and the category $\mathcal E^{\mathrm{op}}$.
:::

:::{prf:theorem} Exactness and base change
:label: thm-exactness-by-base-change

Let $w\colon RT\to BL$ be a square of functors. For a functor $F\colon\mathcal C_2\to\mathbf{Set}$ let $\mathrm{Lan}_RF$ and $\mathrm{Lan}_L(FT)$ be the pointwise left Kan extensions, and let

$$
\beta_F\colon\mathrm{Lan}_L(FT)\longrightarrow(\mathrm{Lan}_RF)B
$$

be the natural transformation that corresponds to $FT\to(\mathrm{Lan}_RF)RT\to(\mathrm{Lan}_RF)BL$. The following conditions are equivalent.

1. The square is exact.
1. For every functor $F\colon\mathcal C_2\to\mathbf{Set}$ the natural transformation $\beta_F$ is an isomorphism.
1. For every object $X_2$ of $\mathcal C_2$ the natural transformation $\beta_F$ is an isomorphism for $F=\mathcal C_2(X_2,-)$.

:::

:::{prf:proof}
If the square is exact, then $(\mathrm{Lan}_RF)B$ is a left Kan extension of $FT$ along $L$ by {prf:ref}`thm-exact-squares-and-kan-extensions`, and so $\beta_F$ is an isomorphism. Clearly (2) implies (3). As $\mathbf{Set}$ has all colimits, all left Kan extensions here are pointwise by {prf:ref}`thm-pointwise-kan`. Suppose that (3) holds, and let $F=\mathcal C_2(X_2,-)$. The functor $\mathcal C_4(RX_2,-)$ with the maps $\mathcal C_2(X_2,Y)\to\mathcal C_4(RX_2,RY)$ is a left Kan extension of $F$ along $R$. For by the Yoneda lemma a natural transformation from $F$ to $SR$ is the same thing as an element of $SRX_2$, and hence the same thing as a natural transformation $\mathcal C_4(RX_2,-)\to S$. For an object $X_3$ of $\mathcal C_3$ the colimit

$$
(\mathrm{Lan}_L(FT))(X_3)=\operatorname{colim}_{(X,b)\in L\downarrow X_3}\mathcal C_2(X_2,TX)
$$

is the set of the equivalence classes of the triples $(X,a,b)$ with $a\colon X_2\to TX$ and $b\colon LX\to X_3$ for the equivalence relation that is generated by $(X,a,b'L(f))\sim(X',T(f)a,b')$ for the arrows $f\colon X\to X'$. The map $\beta_F$ sends the class of $(X,a,b)$ to $B(b)w_XR(a)$. So the elements of the fibre over $g\colon RX_2\to BX_3$ are the connected components of the category $\mathcal J_g$. As $\beta_F$ is bijective at $X_3$, the category $\mathcal J_g$ is connected for all $g$.
:::

:::{prf:example} Exact and other squares
:label: ex-exact-squares

1. Let $K\colon\mathcal C\to\mathcal D$ be a functor, and let $d$ be an object of $\mathcal D$, regarded as a functor $\mathbf 1\to\mathcal D$. The square of the comma category $K\downarrow d$ is exact. For this square {prf:ref}`thm-exact-squares-and-kan-extensions`(1) says that the value at $d$ of a pointwise left Kan extension of $F$ along $K$ is a colimit over $K\downarrow d$.
1. A pullback square of categories need not be exact. Let $\mathcal C_4$ be the category with two objects $0$ and $1$ and one arrow $0\to1$ besides the identities. The pullback of the functors $R\colon\mathbf 1\to\mathcal C_4$ with value $0$ and $B\colon\mathbf 1\to\mathcal C_4$ with value $1$ is empty. So for $g\colon0\to1$ the category $\mathcal J_g$ is empty, and the square is not exact.
1. Let the four categories be partially ordered sets. The functors are maps that preserve the order, with $RTX\le BLX$ for all $X$. The square is exact if and only if for all $X_2$ and $X_3$ with $RX_2\le BX_3$ the set of the elements $X$ with $X_2\le TX$ and $LX\le X_3$ is not empty, and any two elements of this set are joined by a sequence of elements of the set in which consecutive elements are comparable.

:::

% history

Guitart introduced exact squares in a series of papers that began in 1980. Maltsiniotis recalls that they are the squares of small categories for which the two base change morphisms between categories of presheaves are isomorphisms, and that Guitart characterised them by the connectedness of the categories $\mathcal J_g$. Maltsiniotis generalises exact squares to a homotopical setting, in which the condition that these categories are connected is replaced by the condition that their classifying spaces are contractible, and compares them with the squares of Beck and Chevalley and with derivators (Introduction and Section 2 of {cite}`Maltsiniotis2012`). Kahn and Maltsiniotis used exact squares in their work on derivability structures, in which they generalise the existence theorems for derived functors. Maltsiniotis refers to this work for the name of exact squares in the sense of Guitart (Section 2.4 of {cite}`Maltsiniotis2012`).

% formalisation-note

In Mathlib, Joël Riou formalises exact squares in the directory `Mathlib/CategoryTheory/GuitartExact`, with their composition, their opposites, their products, and their relation to pointwise Kan extensions. The links do not cover {prf:ref}`thm-exact-squares-and-adjoint-functors`, the converse in {prf:ref}`thm-exactness-by-base-change`, the parts of {prf:ref}`prop-examples-of-exact-squares` on comma categories and final functors, and the examples.
