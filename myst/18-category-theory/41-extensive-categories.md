(sec-extensive-categories)=
# Extensive categories

An extensive category is a category with finite coproducts in which a morphism to a coproduct $A+B$ is the same as a pair of morphisms, one to $A$ and one to $B$. For example, a continuous map from a space $Z$ to the disjoint union of two spaces $A$ and $B$ divides $Z$
into two open subspaces, one that is mapped to $A$ and one that is mapped to $B$, and the map is determined by its restrictions to them.

This is a condition on the compatibility of coproducts with pullbacks. It has the same form for colimits of other shapes, and these colimits are called van Kampen colimits. In a van Kampen colimit, an object over the colimit is the same as a compatible family of objects over
the members of the diagram.

This page contains the following statements.

* {prf:ref}`def-van-kampen-colimit` introduces universal and van Kampen colimits, and {prf:ref}`prop-van-kampen-colimit` compares them.
* {prf:ref}`def-extensive-category` introduces extensive categories. {prf:ref}`thm-extensive-category` characterises them by universal and disjoint coproducts, and {prf:ref}`prop-extensive-two-point` by the coproduct of two terminal
  objects.
* {prf:ref}`thm-extensive-sets-spaces` shows that the categories of sets and of topological spaces are extensive, and {prf:ref}`thm-extensive-inheritance` gives constructions of extensive categories.
* {prf:ref}`thm-extensive-finite-coproducts` treats coproducts of finite families and their pullbacks.
* {prf:ref}`prop-extensive-slices` describes extensive categories by their slice categories, and {prf:ref}`prop-extensive-distributive` shows that extensive categories with finite products are distributive.
* {prf:ref}`ex-extensive-categories` describes maps to a two-point space, and categories that are not extensive.

Strict initial objects, disjoint coproducts, and distributive categories are introduced on [](#sec-distributive-categories). The initial object is denoted by $0$ and a terminal object by $1$. Pushouts that are van Kampen colimits are treated on
[](#sec-adhesive-categories).

:::{prf:definition} Universal and van Kampen colimits
:label: def-van-kampen-colimit

Let $\mathcal J$ be a small category. A natural transformation $\alpha\colon F'\Rightarrow F$ between functors $\mathcal J\to\mathcal C$ is *equifibred* if for every morphism $u\colon i\to j$ of $\mathcal J$ the naturality square with the sides $F'u$,
$\alpha_i$, $\alpha_j$, and $Fu$ is a pullback square.

Let $\lambda=(\lambda_j\colon Fj\to c)_j$ be a cone under a diagram $F\colon\mathcal J\to\mathcal C$. Consider a diagram $F'\colon\mathcal J\to\mathcal C$, a cone $\lambda'=(\lambda_j'\colon F'j\to c')_j$ under $F'$, an equifibred natural transformation
$\alpha\colon F'\Rightarrow F$, and a morphism $h\colon c'\to c$ such that the square

$$
\begin{array}{ccc}
F'j & \xrightarrow{\;\lambda_j'\;} & c'\\
{\scriptstyle\alpha_j}\downarrow & & \downarrow{\scriptstyle h}\\
Fj & \xrightarrow{\;\lambda_j\;} & c
\end{array}
$$

commutes for every object $j$ of $\mathcal J$.

1. The cone $\lambda$ is *universal* if, for all such data for which the squares are pullback squares for all $j$, the cone $\lambda'$ is a colimit cone.
1. The cone $\lambda$ is a *van Kampen* cone if, for all such data, the cone $\lambda'$ is a colimit cone if and only if the squares are pullback squares for all $j$.
:::

If $\mathcal J$ has only identity morphisms, as for coproducts, then every natural transformation is equifibred.

:::{prf:proposition} Comparison of colimits
:label: prop-van-kampen-colimit

Let $\lambda$ be a cone under a diagram $F\colon\mathcal J\to\mathcal C$ with summit $c$.

1. If $\lambda$ is a van Kampen cone, then it is universal. If $\lambda$ is universal, then it is a colimit cone.
1. If in {prf:ref}`def-van-kampen-colimit` the squares are pullback squares for all $j$, then a natural transformation $\alpha$ for which they commute is equifibred. So if $\mathcal C$ has pullbacks, then $\lambda$ is universal if and only if, for every
   morphism $h\colon c'\to c$, the object $c'$ is a colimit of the pullbacks $c'\times_cFj$ with their projections to $c'$.
1. If $\mathcal J$ is empty, then $\lambda$ is an object $c$ of $\mathcal C$, and $\lambda$ is universal if and only if it is a van Kampen cone, and if and only if $c$ is a strict initial object.
:::

:::{prf:proof}
The first statement is clear from the definition. For the second one, take $F'=F$, $\lambda'=\lambda$, $\alpha=1$, and $h=1_c$. All squares are pullback squares, so $\lambda$ is a colimit cone.

For the second part, let $u\colon i\to j$ be a morphism of $\mathcal J$. Since $\lambda_j'\circ F'u=\lambda_i'$ and $\lambda_j\circ Fu=\lambda_i$, the square for $i$ is the outer rectangle formed by the naturality square for $u$ and the square for $j$. By
{prf:ref}`thm-pullback-pasting` the naturality square is a pullback square. In a category with pullbacks, every $h$ gives data as in the definition with $F'j=c'\times_cFj$.

For the third part, the data consist of a morphism $h\colon c'\to c$, and the condition on the squares is empty. Both properties say that every object $c'$ with a morphism to $c$ is an initial object. For $c'=c$ this says that $c$ is initial. Then a morphism from $c'$ to
$c$ is an isomorphism if and only if $c'$ is initial.
:::

:::{prf:definition} Extensive category
:label: def-extensive-category

A category $\mathcal C$ *has pullbacks along coprojections* if for every coproduct $A+B$ of two objects the coprojection $A\to A+B$ has a pullback along every morphism $Z\to A+B$. A category $\mathcal C$ is *extensive* if it has finite coproducts and
pullbacks along coprojections, and if every coproduct of two objects is a van Kampen cone. The last condition says that, in every commutative diagram

$$
\begin{array}{ccccc}
X & \xrightarrow{\;m\;} & Z & \xleftarrow{\;n\;} & Y\\
{\scriptstyle r}\downarrow & & \downarrow{\scriptstyle h} & & \downarrow{\scriptstyle s}\\
A & \xrightarrow{\;i\;} & A+B & \xleftarrow{\;j\;} & B
\end{array}
$$

whose bottom row is a coproduct, the top row is a coproduct if and only if both squares are pullback squares. An extensive category with finite limits is called *lextensive*.
:::

:::{prf:theorem} Universal and disjoint coproducts
:label: thm-extensive-category

Let $\mathcal C$ be a category with finite coproducts and pullbacks along coprojections.

1. If the coproducts of two objects of $\mathcal C$ are universal, then the initial object of $\mathcal C$ is strict.
1. The category $\mathcal C$ is extensive if and only if the coproducts of two objects of $\mathcal C$ are universal and disjoint.
:::

:::{prf:proof}
For the first part, the object $0$ with the coprojections $1_0$ and $1_0$ is a coproduct of $0$ and $0$. Let $f\colon X\to0$ be a morphism. The pullback of $1_0$ along $f$ is $X$ with the projections $1_X$ and $f$. Since the coproduct is universal, $X$ with the coprojections
$1_X$ and $1_X$ is a coproduct of $X$ and $X$. So for any two morphisms $u,v\colon X\to Y$ there is a morphism $w$ with $w1_X=u$ and $w1_X=v$, and $u=v$. There is a morphism $X\to0\to Y$. So $X$ is initial, and $f$ is an isomorphism.

Suppose that $\mathcal C$ is extensive. By {prf:ref}`prop-van-kampen-colimit` the coproducts are universal. Let $A+B$ be a coproduct with coprojections $i$ and $j$. The object $B$ with the coprojections $0\to B$ and $1_B$ is a coproduct of $0$ and $B$. It is the top
row of a diagram as in {prf:ref}`def-extensive-category` in which the vertical morphisms are $0\to A$, $j$, and $1_B$. So both squares are pullback squares. The left square says that $0$ is the pullback of $i$ and $j$. The right square says that $j$ has the kernel
pair $(1_B,1_B)$, so $j$ is a monomorphism by {prf:ref}`prop-mono-kernel-pair`. By symmetry $i$ is a monomorphism. So the coproduct is disjoint.

Conversely, suppose that coproducts of two objects are universal and disjoint. If in a diagram as in {prf:ref}`def-extensive-category` both squares are pullback squares, then the top row is a coproduct, by universality. Suppose that the top row is a coproduct. Let $P$ be
the pullback of $i$ along $h$, with the projections $p\colon P\to Z$ and $a\colon P\to A$. The claim is that the morphism $t\colon X\to P$ with $pt=m$ and $at=r$ is an isomorphism. Let $P_X$ and $P_Y$ be the pullbacks of $m$ and $n$ along $p$. Since the coproduct $Z$ of $X$ and $Y$
is universal, $P$ is a coproduct of $P_X$ and $P_Y$. The object $P_Y$ has a morphism to $A$, through $P$, and a morphism to $B$, through $Y$, whose composites with $i$ and $j$ are equal. The coproduct $A+B$ is disjoint, so there is a morphism $P_Y\to0$, and $P_Y$ is initial
by the first part. Hence the coprojection $P_X\to P$ is an isomorphism. The projection $P_X\to X$ is a monomorphism, because it is a pullback of $p$, which is a pullback of the monomorphism $i$ ({prf:ref}`prop-pullback-stability`). It has a right inverse
$X\to P_X$, given by $t$ and $1_X$. So it is an isomorphism, and the right inverse is an isomorphism too. The composite of $X\to P_X$ and $P_X\to P$ is $t$. So $t$ is an isomorphism and the left square is a pullback square. By symmetry the right square is one.
:::

:::{prf:proposition} The coproduct of two terminal objects
:label: prop-extensive-two-point

Let $\mathcal C$ be a category with finite coproducts, pullbacks along coprojections, and a terminal object $1$. Then $\mathcal C$ is extensive if and only if the coproduct $1+1$ is a van Kampen cone.
:::

:::{prf:proof}
Suppose that the coproduct $1+1$ is a van Kampen cone, and consider a diagram as in {prf:ref}`def-extensive-category`. Let $t\colon A+B\to1+1$ be the coproduct of the morphisms $A\to1$ and $B\to1$. Since $A+B$ is a coproduct, the squares

$$
\begin{array}{ccccc}
A & \xrightarrow{\;i\;} & A+B & \xleftarrow{\;j\;} & B\\
\downarrow & & \downarrow{\scriptstyle t} & & \downarrow\\
1 & \longrightarrow & 1+1 & \longleftarrow & 1
\end{array}
$$

are pullback squares. By {prf:ref}`thm-pullback-pasting`, the two squares of the given diagram are pullback squares if and only if the rectangles formed with these squares are pullback squares. The rectangles have the vertical morphisms $X\to1$, $th$, and $Y\to1$. Since
$1+1$ is a van Kampen cone, they are pullback squares if and only if the top row is a coproduct. The other direction is clear.
:::

:::{prf:theorem} Sets and topological spaces
:label: thm-extensive-sets-spaces

The category of sets and the category of topological spaces with the continuous maps are extensive. The category of finite sets is extensive.
:::

:::{prf:proof}
These categories have finite coproducts, which are disjoint unions, and they have pullbacks. By {prf:ref}`prop-extensive-two-point` it is enough to consider the coproduct $1+1=\{0,1\}$, which is a discrete space in the case of topological spaces. Let
$h\colon Z\to\{0,1\}$ be a morphism, and let $m\colon X\to Z$ and $n\colon Y\to Z$ be morphisms such that $hm$ is constant with value $0$ and $hn$ is constant with value $1$. The pullbacks of the two points along $h$ are the subsets $Z_0=h^{-1}(0)$ and
$Z_1=h^{-1}(1)$ of $Z$, with the subspace topology in the case of spaces. So both squares are pullback squares if and only if $m$ and $n$ induce isomorphisms $X\cong Z_0$ and $Y\cong Z_1$.

The set $Z$ is the disjoint union of $Z_0$ and $Z_1$. In the case of spaces, both subsets are open, so $Z$ has the topology of the disjoint union. Hence, if $X\cong Z_0$ and $Y\cong Z_1$, then $Z$ is a coproduct of $X$ and $Y$. Conversely, if $Z$ is a coproduct of $X$ and
$Y$, then $m$ and $n$ are isomorphisms onto disjoint subspaces with union $Z$. Since $m(X)\subseteq Z_0$ and $n(Y)\subseteq Z_1$, these subspaces are $Z_0$ and $Z_1$.
:::

:::{prf:theorem} Constructions of extensive categories
:label: thm-extensive-inheritance

Let $\mathcal C$ be an extensive category.

1. If $\mathcal C$ has pullbacks, then the functor category $\mathcal C^{\mathcal A}$ is extensive for every small category $\mathcal A$.
1. Let $\mathcal D$ be a category with finite coproducts and pullbacks. If there is a conservative functor $F\colon\mathcal D\to\mathcal C$ that preserves finite coproducts and pullbacks, then $\mathcal D$ is extensive.
1. Suppose that $\mathcal C$ has pullbacks. Let $\mathcal D$ be a reflective subcategory of $\mathcal C$ whose reflector preserves pullbacks. Then $\mathcal D$ is extensive.

In particular, categories of presheaves of sets on small categories and Grothendieck toposes are extensive.
:::

:::{prf:proof}
For the first part, finite coproducts and pullbacks in $\mathcal C^{\mathcal A}$ exist and are computed objectwise by {prf:ref}`prop-limits-functor-categories`. So a diagram $X\to Z\leftarrow Y$ in $\mathcal C^{\mathcal A}$ is a coproduct if and only if its
values at all objects are coproducts, and a square is a pullback square if and only if its values at all objects are pullback squares. The condition of {prf:ref}`def-extensive-category` holds for the values.

For the second part, consider a commutative diagram in $\mathcal D$ as in {prf:ref}`def-extensive-category`. The top row is a coproduct if and only if the canonical morphism $X+Y\to Z$ is an isomorphism. Since $F$ is conservative and preserves coproducts, this holds
if and only if the image of the top row is a coproduct in $\mathcal C$. In the same way, the squares are pullback squares if and only if their images are. The image of the bottom row is a coproduct, so the condition for $\mathcal C$ gives the condition for $\mathcal D$.

For the third part, let $L\colon\mathcal C\to\mathcal D$ be the reflector and $\eta$ the unit. Regard $\mathcal D$ as a full subcategory of $\mathcal C$, and identify $Ld$ with $d$ for objects $d$ of $\mathcal D$. Pullbacks of $\mathcal D$ are pullbacks in $\mathcal C$, and
$L$ preserves coproducts by {prf:ref}`thm-adjoints-preserve-limits`. So $\mathcal D$ has finite coproducts, and the coproduct of objects $A$ and $B$ of $\mathcal D$ is $L(A+B)$, where $A+B$ is the coproduct in $\mathcal C$, with the coprojections $\eta i$ and
$\eta j$. Let $X\to Z\leftarrow Y$ be the top row of a diagram in $\mathcal D$ over $A\to L(A+B)\leftarrow B$.

Suppose first that both squares are pullback squares. Let $Z'$ be the pullback of $h\colon Z\to L(A+B)$ along $\eta\colon A+B\to L(A+B)$ in $\mathcal C$. By {prf:ref}`thm-pullback-pasting` the objects $X$ and $Y$ are the pullbacks of $A$ and $B$ along $Z'\to A+B$. So $Z'$
is a coproduct of $X$ and $Y$ in $\mathcal C$. The functor $L$ preserves the pullback square of $Z'$, and $L\eta$ is an isomorphism. So the projection $Z'\to Z$ becomes an isomorphism $LZ'\cong LZ=Z$. Hence $Z$ is a coproduct of $X$ and $Y$ in $\mathcal D$.

Suppose now that the top row is a coproduct in $\mathcal D$. Up to isomorphism, $Z=L(X+Y)$ and $h=L(r+s)$, where $r+s\colon X+Y\to A+B$ is the coproduct in $\mathcal C$ of the given morphisms $r\colon X\to A$ and $s\colon Y\to B$. Since $\mathcal C$ is extensive, $X$
is the pullback of $A\to A+B$ along $r+s$. The functor $L$ preserves this pullback, so $X$ is the pullback of $A\to L(A+B)$ along $h$. The same holds for $Y$.

The category of sets is extensive by {prf:ref}`thm-extensive-sets-spaces`. So categories of presheaves are extensive by the first part. A Grothendieck topos is equivalent to a category of sheaves on a small site, which is a reflective subcategory of a category of
presheaves with a reflector that preserves finite limits, by {prf:ref}`thm-associated-sheaf`.
:::

:::{prf:theorem} Finite coproducts and pullbacks
:label: thm-extensive-finite-coproducts

Let $\mathcal C$ be an extensive category.

1. Every coproduct of a finite family of objects of $\mathcal C$ is a van Kampen cone, and it is disjoint. Its coprojections have pullbacks along all morphisms.
1. Suppose that $\mathcal C$ has pullbacks. Let $(f_i\colon X_i\to S)_{i\in I}$ and $(g_k\colon Y_k\to S)_{k\in K}$ be finite families of morphisms. The canonical morphism

   $$
   \coprod_{i\in I,\,k\in K}X_i\times_SY_k\longrightarrow\Bigl(\coprod_{i\in I}X_i\Bigr)\times_S\Bigl(\coprod_{k\in K}Y_k\Bigr)
   $$

   is an isomorphism.
1. Suppose that $\mathcal C$ has pullbacks. For $\nu=1,2$ consider a pullback square with the sides $P_\nu\to B_\nu$, $P_\nu\to C_\nu$, $B_\nu\to D_\nu$, and $C_\nu\to D_\nu$. The square with the sides $P_1+P_2\to B_1+B_2$, $P_1+P_2\to C_1+C_2$,
   $B_1+B_2\to D_1+D_2$, and $C_1+C_2\to D_1+D_2$ is a pullback square.
:::

:::{prf:proof}
The first part is proved by induction on the number $n$ of members of the family $A_1,\dots,A_n$. For $n=0$ the coproduct is a strict initial object by {prf:ref}`thm-extensive-category`, and it is a van Kampen cone by {prf:ref}`prop-van-kampen-colimit`. For $n=1$
the coprojection is an isomorphism, and both conditions in {prf:ref}`def-van-kampen-colimit` say that $\lambda_1'$ is an isomorphism. Let $n\geq2$, let $A'$ be the coproduct of $A_1,\dots,A_{n-1}$, and let $A=A'+A_n$. The coprojections $A_l\to A$ with $l<n$ are
composites $A_l\to A'\to A$. So they have pullbacks along all morphisms, by the induction hypothesis and {prf:ref}`thm-pullback-pasting`. Let $h\colon Z\to A$ be a morphism, and let $u_l\colon X_l\to Z$ and $a_l\colon X_l\to A_l$ be morphisms such that the squares
commute.

Suppose that these squares are pullback squares. Let $Z'$ be the pullback of $A'\to A$ along $h$. Then $Z$ is a coproduct of $Z'$ and $X_n$. By {prf:ref}`thm-pullback-pasting`, $X_l$ is the pullback of $A_l\to A'$ along $Z'\to A'$ for $l<n$. So $Z'$ is a coproduct of
$X_1,\dots,X_{n-1}$ by the induction hypothesis, and $Z$ is a coproduct of $X_1,\dots,X_n$. Conversely, suppose that $Z$ is a coproduct of the objects $X_l$. Let $Z'$ be the coproduct of $X_1,\dots,X_{n-1}$, with the morphism $Z'\to A'$ given by the morphisms $a_l$. Then $Z$
is a coproduct of $Z'$ and $X_n$. Since $\mathcal C$ is extensive, $Z'$ is the pullback of $A'\to A$, and $X_n$ is the pullback of $A_n\to A$. By the induction hypothesis $X_l$ is the pullback of $A_l\to A'$ along $Z'\to A'$ for $l<n$, and by
{prf:ref}`thm-pullback-pasting` it is the pullback of $A_l\to A$ along $h$. Finally, for each $l$ the object $A$ is a coproduct of $A_l$ and the coproduct of the other members, and the coprojection of $A_k$ with $k\neq l$ factors through the latter. So the coprojections
are monomorphisms, and the pullback of two different ones has a morphism to $0$ and is initial, by {prf:ref}`thm-extensive-category`.

For the second part, let $X$ and $Y$ be the two coproducts. By the first part, $X\times_SY$ is a coproduct of the pullbacks of the coprojections $X_i\to X$ along the projection $X\times_SY\to X$, and these are the objects $X_i\times_SY$ by
{prf:ref}`thm-pullback-pasting`. In the same way $X_i\times_SY$ is a coproduct of the objects $X_i\times_SY_k$ for $k\in K$.

For the third part, put $D=D_1+D_2$. By the second part, the pullback of $B_1+B_2$ and $C_1+C_2$ over $D$ is a coproduct of the four objects $B_\nu\times_DC_\mu$. Since $D_1\to D$ and $D_2\to D$ are monomorphisms, $B_\nu\times_DC_\nu=B_\nu\times_{D_\nu}C_\nu\cong P_\nu$. For
$\nu\neq\mu$ the object $B_\nu\times_DC_\mu$ has a morphism to $D_1\times_DD_2$, which is initial. So it is initial, because the initial object is strict.
:::

:::{prf:proposition} Extensive categories and slices
:label: prop-extensive-slices

Let $\mathcal C$ be a category with finite coproducts and pullbacks along coprojections. Then $\mathcal C$ is extensive if and only if, for all objects $A$ and $B$, the functor

$$
P\colon\mathcal C/(A+B)\longrightarrow\mathcal C/A\times\mathcal C/B
$$

given by the pullbacks along the two coprojections is an equivalence of categories. A quasi-inverse then sends a pair of morphisms $r\colon X\to A$ and $s\colon Y\to B$ to $r+s\colon X+Y\to A+B$.
:::

:::{prf:proof}
Let $S$ be the functor that sends $(r,s)$ to $r+s$, and let $h\colon Z\to A+B$ be a morphism. A morphism from $r+s$ to $h$ in $\mathcal C/(A+B)$ is a pair of morphisms $X\to Z$ and $Y\to Z$ whose composites with $h$ are $ir$ and $js$. By the universal property of the pullbacks,
this is a morphism from $(r,s)$ to $P(h)$. So $S$ is left adjoint to $P$. The components of the unit are the canonical morphisms from $X$ and $Y$ to the pullbacks of $A$ and $B$ along $r+s$. The component of the counit at $h$ is the canonical morphism from the coproduct of the
pullbacks of $A$ and $B$ along $h$ to $Z$.

The counit is an isomorphism if and only if every diagram as in {prf:ref}`def-extensive-category` with two pullback squares has a coproduct as its top row. The unit is an isomorphism if and only if every such diagram whose top row is a coproduct has two pullback
squares. So $\mathcal C$ is extensive if and only if, for all $A$ and $B$, the unit and the counit are isomorphisms. If they are, then $P$ and $S$ are quasi-inverse equivalences. Conversely, if $P$ is an equivalence, then by {prf:ref}`prop-adjoint-equivalence` it has a
left adjoint for which the unit and the counit are isomorphisms. By {prf:ref}`prop-adjoints-unique` the same holds for the left adjoint $S$.
:::

:::{prf:proposition} Extensive categories with finite products
:label: prop-extensive-distributive

Let $\mathcal C$ be a category with finite products, finite coproducts, and pullbacks along coprojections in which the coproducts of two objects are universal. Then $\mathcal C$ is distributive. In particular, an extensive category with finite products is distributive.
:::

:::{prf:proof}
Let $A$, $B$, and $C$ be objects. The square with the sides $1_A\times i\colon A\times B\to A\times(B+C)$, $i\colon B\to B+C$, and the projections to $B$ and to $B+C$ is a pullback square, since a morphism to $A\times B$ is a pair of morphisms to $A$ and $B$. The same
holds for $C$. Since the coproduct $B+C$ is universal, $A\times(B+C)$ is a coproduct of $A\times B$ and $A\times C$ with the coprojections $1_A\times i$ and $1_A\times j$.
:::

:::{prf:example} Connected spaces, and categories that are not extensive
:label: ex-extensive-categories

1. Let $\mathcal C$ be an extensive category with a terminal object. By {prf:ref}`def-extensive-category`, applied to $1+1$, a morphism $Z\to1+1$ is the same as a decomposition of $Z$ as a coproduct of two objects, up to isomorphisms of the two members. For a
   topological space $Z$, these are the decompositions of $Z$ into two disjoint open subsets. So a nonempty space $Z$ is connected if and only if there are exactly two continuous maps from $Z$ to the discrete space $\{0,1\}$.
1. By {prf:ref}`thm-extensive-sets-spaces` and {prf:ref}`prop-extensive-distributive`, the category of topological spaces is distributive.
1. In the categories of pointed sets, of groups, and of vector spaces over a field, the initial object is terminal, and it is not strict. So these categories are not extensive.
1. Let $L$ be a partially ordered set with finite least upper bounds, regarded as a category. The coproduct of $a$ and $a$ is $a$, with identities as coprojections. If $L$ is extensive, then this coproduct is disjoint, so every element $a$ is the smallest one. So a
   distributive lattice with a smallest and a largest element, and with more than one element, is a distributive category that is not extensive.
:::

% history

Lack and Sobociński recall extensive categories, and refer for them to the article of Carboni, Lack, and Walters (Section 1 of {cite}`LackSobocinski2005`). Their definition is the condition on diagrams of {prf:ref}`def-extensive-category`
(Definition 1.2 of {cite}`LackSobocinski2005`), and they give the equivalent form in terms of slice categories (Proposition 1.3 of {cite}`LackSobocinski2005`). They introduce van Kampen squares, which are the case of pushouts of
{prf:ref}`def-van-kampen-colimit` (Definition 2.1 of {cite}`LackSobocinski2005`). Heindel and Sobociński define van Kampen cones for diagrams of any shape, and characterise them by a universal property in a bicategory of spans
(Definition 4.2 and Theorem 6.3 of {cite}`HeindelSobocinski2011`). They also mention that extensive categories are distributive (Introduction of {cite}`HeindelSobocinski2011`). Garner and Lack treat lextensive categories, with the characterisation by stable and disjoint coproducts, as an
instance of a general notion of exactness (Section 5.3 of {cite}`GarnerLack2012Lex`).

% formalisation-note

In Mathlib, universal and van Kampen colimits and extensive categories are treated by Andrew Yang in `Mathlib/CategoryTheory/Limits/VanKampen.lean` and `Mathlib/CategoryTheory/Extensive.lean`. A category with universal finite coproducts is called there
finitary pre-extensive, and an extensive category is called finitary extensive. The links do not cover the converse direction of {prf:ref}`thm-extensive-category`, {prf:ref}`prop-extensive-slices`, or {prf:ref}`prop-extensive-distributive`.
