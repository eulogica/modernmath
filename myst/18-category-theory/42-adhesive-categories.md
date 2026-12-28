(sec-adhesive-categories)=
# Adhesive categories

An adhesive category is a category in which objects can be glued along a common subobject, by a pushout, and in which this gluing is compatible with pullbacks. For example, two directed graphs that contain copies of the same graph can be glued along these copies. The two
graphs are then subgraphs of the result, and they intersect exactly in the common subgraph.

The compatibility is expressed by a condition on commutative cubes. It implies that in an adhesive category the union of two subobjects is obtained by gluing them along their intersection, and that intersections distribute over unions. The category of sets is adhesive, and so are
categories of presheaves and of sheaves. The category of topological spaces is not adhesive.

This page contains the following statements.

* {prf:ref}`def-van-kampen-square` introduces van Kampen squares, and {prf:ref}`prop-van-kampen-square` describes them as van Kampen colimits and shows that monomorphisms are preserved.
* {prf:ref}`thm-extensive-van-kampen-square` shows that in an extensive category the pushouts along coprojections are van Kampen squares.
* {prf:ref}`def-adhesive-category` introduces adhesive categories, and {prf:ref}`thm-adhesive-monomorphisms` describes their monomorphisms.
* {prf:ref}`thm-adhesive-examples` shows that the category of sets is adhesive and gives constructions of adhesive categories.
* {prf:ref}`thm-adhesive-unions` describes unions of subobjects, and {prf:ref}`cor-adhesive-pushout-product` applies it to products of monomorphisms.
* {prf:ref}`prop-adhesive-extensive` compares adhesive categories with extensive categories, and {prf:ref}`ex-adhesive-categories` describes categories that have only one of the two properties, or none.

Van Kampen colimits and extensive categories are introduced on [](#sec-extensive-categories), and subobjects with their intersections and unions on [](#sec-subobjects). A *pushout along a monomorphism* is a pushout square in which one of the two morphisms with
the common domain is a monomorphism.

:::{prf:definition} Van Kampen square
:label: def-van-kampen-square

Consider a pushout square with the sides $m\colon C\to A$, $f\colon C\to B$, $g\colon A\to D$, and $n\colon B\to D$, so that $gm=nf$. A *cube over the square* consists of a commutative square with the sides $m'\colon C'\to A'$, $f'\colon C'\to B'$, $g'\colon A'\to D'$,
and $n'\colon B'\to D'$, called the top face, and of morphisms $a\colon A'\to A$, $b\colon B'\to B$, $c\colon C'\to C$, and $d\colon D'\to D$ such that the four squares

$$
\begin{array}{ccc}
C' & \xrightarrow{\;m'\;} & A'\\
{\scriptstyle c}\downarrow & & \downarrow{\scriptstyle a}\\
C & \xrightarrow{\;m\;} & A
\end{array}
\qquad
\begin{array}{ccc}
C' & \xrightarrow{\;f'\;} & B'\\
{\scriptstyle c}\downarrow & & \downarrow{\scriptstyle b}\\
C & \xrightarrow{\;f\;} & B
\end{array}
\qquad
\begin{array}{ccc}
A' & \xrightarrow{\;g'\;} & D'\\
{\scriptstyle a}\downarrow & & \downarrow{\scriptstyle d}\\
A & \xrightarrow{\;g\;} & D
\end{array}
\qquad
\begin{array}{ccc}
B' & \xrightarrow{\;n'\;} & D'\\
{\scriptstyle b}\downarrow & & \downarrow{\scriptstyle d}\\
B & \xrightarrow{\;n\;} & D
\end{array}
$$

commute. The first two are the back faces, and the last two are the front faces.

The pushout square is a *van Kampen square* if, for every cube over it whose back faces are pullback squares, the top face is a pushout square if and only if both front faces are pullback squares.
:::

:::{prf:proposition} Properties of van Kampen squares
:label: prop-van-kampen-square

Consider a pushout square with the sides $m\colon C\to A$, $f\colon C\to B$, $g\colon A\to D$, and $n\colon B\to D$.

1. The square is a van Kampen square if and only if $D$, with the morphisms $g$, $n$, and $gm$, is a van Kampen cone under the diagram $A\xleftarrow{\;m\;}C\xrightarrow{\;f\;}B$.
1. Suppose that the square is a van Kampen square and that $m$ is a monomorphism. Then $n$ is a monomorphism, and the square is a pullback square.
:::

:::{prf:proof}
For the first part, a cube over the square is the same as a second diagram $A'\leftarrow C'\to B'$ with a natural transformation to the given one, a cone under it with summit $D'$, and a compatible morphism $d$. The back faces are the naturality squares of this natural
transformation. So the transformation is equifibred if and only if the back faces are pullback squares. The squares of {prf:ref}`def-van-kampen-colimit` for the objects $A$ and $B$ of the diagram are the front faces. The square for $C$ is formed by the first back face and
the first front face. By {prf:ref}`thm-pullback-pasting` it is a pullback square if these two are. So both definitions say the same.

For the second part, consider the cube whose top face has the sides $1_C$, $f\colon C\to B$, $f\colon C\to B$, and $1_B$, with $a=m$, $b=1_B$, $c=1_C$, and $d=n$. The first back face has the sides $1_C$, $1_C$, $m$, and $m$, and it is a pullback square, since $m$ is a
monomorphism ({prf:ref}`prop-mono-kernel-pair`). The second back face has two opposite sides that are identities, so it is a pullback square. The top face is a pushout square for the same reason ({prf:ref}`prop-pullback-stability`). So both front faces are pullback
squares. The second front face has the sides $1_B$, $1_B$, $n$, and $n$. So $n$ is a monomorphism. The first front face has the sides $f\colon C\to B$, $m$, $n$, and $g$. It is the given square.
:::

:::{prf:theorem} Pushouts along coprojections
:label: thm-extensive-van-kampen-square

Let $\mathcal C$ be an extensive category with pullbacks. Let $m\colon C\to C+E$ be a coprojection of a coproduct, and let $f\colon C\to B$ be a morphism. The coprojection $n\colon B\to B+E$ and the morphism $g=f+1_E\colon C+E\to B+E$ form a pushout square with $m$ and $f$,
and this square is a van Kampen square.
:::

:::{prf:proof}
A morphism from $B+E$ to an object $T$ is a pair of morphisms $B\to T$ and $E\to T$. A pair of morphisms $B\to T$ and $C+E\to T$ that agree on $C$ is the same. So the square is a pushout square.

Consider a cube over it, with the notation of {prf:ref}`def-van-kampen-square`, whose back faces are pullback squares. So $C'$ is the pullback of $m\colon C\to C+E$ along $a\colon A'\to C+E$. Let $E'$ be the pullback of $E\to C+E$ along $a$, and let $e\colon E'\to E$ be
the projection. Since $\mathcal C$ is extensive, $A'$ is a coproduct of $C'$ and $E'$. So by the first paragraph the top face is a pushout square if and only if $D'$, with $n'\colon B'\to D'$ and the composite $k\colon E'\to A'\to D'$, is a coproduct of $B'$ and $E'$. The
composite of $k$ and $d\colon D'\to B+E$ is the composite of $e$ and the coprojection $E\to B+E$. Since $\mathcal C$ is extensive, the top face is a pushout square if and only if the two squares

$$
\begin{array}{ccccc}
B' & \xrightarrow{\;n'\;} & D' & \xleftarrow{\;k\;} & E'\\
{\scriptstyle b}\downarrow & & \downarrow{\scriptstyle d} & & \downarrow{\scriptstyle e}\\
B & \longrightarrow & B+E & \longleftarrow & E
\end{array}
$$

are pullback squares. The left one is the second front face.

Suppose that both front faces are pullback squares. The coprojection $E\to B+E$ is the composite of $E\to C+E$ and $g$. So the right square is formed by the square that defines $E'$ and by the first front face, and it is a pullback square by
{prf:ref}`thm-pullback-pasting`. Hence the top face is a pushout square.

Suppose that the top face is a pushout square. Then both squares of the diagram are pullback squares, and so are the second back face and the square with the sides $1_{E'}$, $e$, $e$, and $1_E$. The first front face, with the sides $A'\to D'$, $a$, $d$, and $g$, is the coproduct
of these two squares: $A'=C'+E'$, $D'=B'+E'$, and the four sides are $f'+1_{E'}$, $c+e$, $b+e$, and $f+1_E$. By the third part of {prf:ref}`thm-extensive-finite-coproducts` it is a pullback square.
:::

:::{prf:definition} Adhesive category
:label: def-adhesive-category

A category is *adhesive* if it has pullbacks, if every monomorphism $C\to A$ has a pushout along every morphism $C\to B$, and if every pushout along a monomorphism is a van Kampen square.
:::

In particular, a pushout along a monomorphism is *stable under pullback*: for every morphism $d\colon D'\to D$ to the pushout of $A\leftarrow C\to B$, the object $D'$ is a pushout of $D'\times_DA\leftarrow D'\times_DC\to D'\times_DB$. Indeed, these pullbacks form a cube
whose front faces and back faces are pullback squares by {prf:ref}`thm-pullback-pasting`.

:::{prf:theorem} Monomorphisms of an adhesive category
:label: thm-adhesive-monomorphisms

Let $\mathcal C$ be an adhesive category.

1. Consider a pushout square with the sides $m\colon C\to A$, $f\colon C\to B$, $g\colon A\to D$, and $n\colon B\to D$ in which $m$ is a monomorphism. Then $n$ is a monomorphism, and the square is a pullback square.
1. Every monomorphism of $\mathcal C$ is regular.
1. The category $\mathcal C$ is balanced: a morphism that is a monomorphism and an epimorphism is an isomorphism.
:::

:::{prf:proof}
The first part is the second part of {prf:ref}`prop-van-kampen-square`. For the second part, let $m\colon C\to A$ be a monomorphism, and let $n_1,n_2\colon A\to D$ be the two morphisms of a pushout of $m$ along itself. By the first part this square is a pullback square.
Let $p\colon T\to A$ be a morphism with $n_1p=n_2p$. Then there is a unique morphism $t\colon T\to C$ with $mt=p$. So $m$ is an equaliser of $n_1$ and $n_2$. The third part follows from {prf:ref}`prop-balanced-categories`.
:::

:::{prf:theorem} Examples and constructions of adhesive categories
:label: thm-adhesive-examples

1. The category of sets is adhesive.
1. If $\mathcal C$ is adhesive, then the functor category $\mathcal C^{\mathcal A}$ is adhesive for every small category $\mathcal A$.
1. If $\mathcal C$ is adhesive and $c$ is an object of $\mathcal C$, then the slice category $\mathcal C/c$ and the coslice category $c/\mathcal C$ are adhesive.
1. Let $\mathcal D$ be a reflective subcategory of an adhesive category $\mathcal C$ whose reflector preserves pullbacks. Then $\mathcal D$ is adhesive.

In particular, categories of presheaves of sets on small categories and Grothendieck toposes are adhesive.
:::

:::{prf:proof}
In the category of sets every injective map $C\to A$ is a coprojection, since $A$ is the disjoint union of the image and its complement. The category of sets has pullbacks and pushouts, and it is extensive by {prf:ref}`thm-extensive-sets-spaces`. So it is adhesive by
{prf:ref}`thm-extensive-van-kampen-square`.

For the second part, pullbacks in $\mathcal C^{\mathcal A}$ are computed objectwise by {prf:ref}`prop-limits-functor-categories`. A morphism is a monomorphism if and only if its kernel pair consists of identities ({prf:ref}`prop-mono-kernel-pair`). So a morphism
of $\mathcal C^{\mathcal A}$ is a monomorphism if and only if all its components are. By {prf:ref}`prop-limits-functor-categories` again, pushouts along monomorphisms exist and are computed objectwise. So for a cube over such a pushout, a face is a pushout square or a pullback square if and only if its
values at all objects of $\mathcal A$ are. Here the top face is considered only if the back faces are pullback squares. Then one of its sides is a pullback of a monomorphism, so its pushout is computed objectwise too. The condition of
{prf:ref}`def-van-kampen-square` holds for the values.

For the third part, let $U\colon\mathcal C/c\to\mathcal C$ be the forgetful functor. A pushout in $\mathcal C$ of a diagram of $\mathcal C/c$ has a unique morphism to $c$ that makes it a pushout in $\mathcal C/c$, by the first part of {prf:ref}`thm-slice-limits`. A pullback
in $\mathcal C/c$ is a pullback in $\mathcal C$, since two morphisms to objects of $\mathcal C/c$ whose composites to a third object over $c$ agree have the same composite to $c$. By {prf:ref}`prop-slice-morphisms` the functor $U$ preserves and reflects monomorphisms. So a
square of $\mathcal C/c$ is a pullback square, or a pushout along a monomorphism, if and only if it is one in $\mathcal C$, and the condition of {prf:ref}`def-van-kampen-square` passes from $\mathcal C$ to $\mathcal C/c$. For the coslice category, the dual statements hold:
its pullbacks are those of $\mathcal C$, with the induced morphism from $c$, and a pushout in $\mathcal C$ of a diagram of $c/\mathcal C$, with the morphism from $c$, is a pushout in $c/\mathcal C$. A morphism is a monomorphism if and only if its kernel pair consists of
identities, so the forgetful functor preserves and reflects monomorphisms, and the same argument applies.

For the fourth part, let $L\colon\mathcal C\to\mathcal D$ be the reflector and $\eta$ the unit. Identify $Ld$ with $d$ for objects $d$ of $\mathcal D$. Pullbacks of $\mathcal D$ are pullbacks in $\mathcal C$, so a monomorphism of $\mathcal D$ is a monomorphism in
$\mathcal C$. The functor $L$ preserves pushouts by {prf:ref}`thm-adjoints-preserve-limits`. So the pushout in $\mathcal D$ of $m\colon C\to A$ and $f\colon C\to B$, with $m$ a monomorphism, is $D=LQ$, where $Q$ is the pushout in $\mathcal C$, with the morphisms
$A\to Q\to LQ$ and $B\to Q\to LQ$. Consider a cube over this square in $\mathcal D$ whose back faces are pullback squares.

If both front faces are pullback squares, let $Q'$ be the pullback of $d\colon D'\to LQ$ along $\eta\colon Q\to LQ$ in $\mathcal C$. By {prf:ref}`thm-pullback-pasting`, $A'$ and $B'$ are the pullbacks of $A$ and $B$ along $Q'\to Q$. So $Q'$ is a pushout of
$A'\leftarrow C'\to B'$ in $\mathcal C$, because the pushout $Q$ is a van Kampen square. The functor $L$ preserves the pullback $Q'$, and $L\eta$ is an isomorphism, so $LQ'\cong LD'=D'$. Hence $D'$ is a pushout of $A'\leftarrow C'\to B'$ in $\mathcal D$. Conversely, suppose that
the top face is a pushout square in $\mathcal D$. The morphism $m'$ is a pullback of $m$, so it is a monomorphism. Let $Q'$ be the pushout of $A'\leftarrow C'\to B'$ in $\mathcal C$. Up to isomorphism, $D'=LQ'$ and $d$ is the image under $L$ of the induced morphism
$Q'\to Q$. Since $Q$ is a van Kampen square, $A'$ and $B'$ are the pullbacks of $A$ and $B$ along $Q'\to Q$. The functor $L$ preserves these pullbacks, so the front faces are pullback squares.

The last statement follows from the first, the second, and the fourth part, because a Grothendieck topos is equivalent to a category of sheaves on a small site, and the associated sheaf functor preserves finite limits by {prf:ref}`thm-associated-sheaf`.
:::

:::{prf:theorem} Unions of subobjects
:label: thm-adhesive-unions

Let $X$ be an object of an adhesive category $\mathcal C$, and let $a\colon A\to X$ and $b\colon B\to X$ be monomorphisms. Let $p\colon A\times_XB\to A$ and $q\colon A\times_XB\to B$ be the projections of their pullback, and let $D$ be the pushout of $p$ and $q$.

1. The morphism $w\colon D\to X$ given by $a$ and $b$ is a monomorphism, and $[w]$ is the union of the subobjects $[a]$ and $[b]$.
1. For every morphism $f\colon Y\to X$ one has $f^*([a]\vee[b])=f^*[a]\vee f^*[b]$.
1. For subobjects $r$, $s$, and $t$ of $X$ one has $r\wedge(s\vee t)=(r\wedge s)\vee(r\wedge t)$.
:::

:::{prf:proof}
The morphism $p$ is a monomorphism, because it is a pullback of $b$. So the pushout $D$ exists, and it is stable under pullback. Let $u\colon A\to D$ and $v\colon B\to D$ be its morphisms, so that $wu=a$ and $wv=b$.

The first step is to show that the projection $A\times_XD\to A$ is an isomorphism. Consider the pullback of the pushout $D$ along the projection $A\times_XD\to D$. By {prf:ref}`thm-pullback-pasting` it says that $A\times_XD$ is a pushout of

$$
A\times_XA\longleftarrow A\times_X(A\times_XB)\longrightarrow A\times_XB .
$$

Since $a$ is a monomorphism, a morphism to $A\times_X(A\times_XB)$ is the same as a morphism to $A\times_XB$. So the arrow on the right is an isomorphism, and by {prf:ref}`prop-pullback-stability` the morphism $A\times_XA\to A\times_XD$ is an isomorphism. Its composite with
the projection to $A$ is the projection $A\times_XA\to A$, which is an isomorphism because $a$ is a monomorphism. So $A\times_XD\to A$ is an isomorphism. In the same way, $B\times_XD\to B$ is an isomorphism. The projection $(A\times_XB)\times_XD\to A\times_XB$ is an isomorphism,
because it is a pullback of $A\times_XD\to A$ along $p$.

Now consider the pullback of the pushout $D$ along the first projection $D\times_XD\to D$. It says that $D\times_XD$ is a pushout of $A\times_XD\leftarrow(A\times_XB)\times_XD\to B\times_XD$. The projection $D\times_XD\to D$ is induced by the three isomorphisms above. So it is
an isomorphism, and $w$ is a monomorphism by {prf:ref}`prop-mono-kernel-pair`.

The subobject $[w]$ contains $[a]$ and $[b]$. Let $[k]$, with $k\colon K\to X$, be a subobject that contains both, so that $a=ka'$ and $b=kb'$. Then $ka'p=kb'q$, and $a'p=b'q$ because $k$ is a monomorphism. So there is a morphism $t\colon D\to K$ with $tu=a'$ and $tv=b'$. Then
$kt$ and $w$ agree on $A$ and on $B$, so $kt=w$ and $[w]\leq[k]$. This proves the first part.

For the second part, the pullback $Y\times_XD$ is a pushout of $Y\times_XA\leftarrow Y\times_X(A\times_XB)\to Y\times_XB$, and $Y\times_X(A\times_XB)$ is the pullback of $Y\times_XA$ and $Y\times_XB$ over $Y$. By the first part, applied to the object $Y$, the subobject of $Y$ given
by $Y\times_XD$ is the union of $f^*[a]$ and $f^*[b]$. For the third part, let $r=[f]$ for a monomorphism $f\colon R\to X$. By {prf:ref}`prop-subobject-pullback`, $r\wedge s=f_*f^*s$ for all $s$, where $f_*$ is composition with $f$. The map $f_*$ is left adjoint to $f^*$,
so it preserves unions. Hence the third part follows from the second one.
:::

:::{prf:corollary} Pushout-products of monomorphisms
:label: cor-adhesive-pushout-product

Let $\mathcal C$ be an adhesive category with finite products, and let $f\colon A\to B$ and $g\colon X\to Y$ be monomorphisms of $\mathcal C$. The morphism

$$
(A\times Y)\sqcup_{A\times X}(B\times X)\longrightarrow B\times Y
$$

with the components $f\times1_Y$ and $1_B\times g$ is a monomorphism, where the domain is the pushout of $1_A\times g$ and $f\times1_X$.
:::

:::{prf:proof}
The morphisms $f\times1_Y$ and $1_B\times g$ are monomorphisms. A morphism to $B\times Y$ that factors through both has a first component that factors through $f$ and a second component that factors through $g$. So $A\times X$, with $1_A\times g$ and $f\times1_X$, is the
pullback of these two morphisms. Now the first part of {prf:ref}`thm-adhesive-unions` applies.
:::

This morphism is the pushout-product of $f$ and $g$ for the functor of products. {prf:ref}`def-pushout-product` introduces pushout-products for other functors of two variables.

:::{prf:proposition} Adhesive and extensive categories
:label: prop-adhesive-extensive

An adhesive category is extensive if and only if it has a strict initial object.
:::

:::{prf:proof}
An extensive category has a strict initial object by {prf:ref}`thm-extensive-category`. Conversely, let $\mathcal C$ be an adhesive category with a strict initial object $0$, and let $A$ and $B$ be objects. The morphism $0\to A$ is a monomorphism by
{prf:ref}`prop-strict-initial-object`. So $A\leftarrow0\to B$ has a pushout, which is a coproduct of $A$ and $B$, and it is a van Kampen square. Hence $\mathcal C$ has finite coproducts, and it has pullbacks. Consider a commutative diagram as in
{prf:ref}`def-extensive-category`, with the top row $X\to Z\leftarrow Y$. It gives a cube over the pushout square of $A\leftarrow0\to B$ whose top face has the sides $0\to X$, $0\to Y$, $X\to Z$, and $Y\to Z$. By {prf:ref}`prop-strict-initial-object` the back faces are
pullback squares. The top face is a pushout square if and only if the top row is a coproduct. So the condition for the van Kampen square gives the condition for the diagram.
:::

:::{prf:example} Graphs, pointed sets, spaces, and abelian groups
:label: ex-adhesive-categories

1. A directed graph, or quiver, is a functor to the category of sets from the category with two objects and two parallel morphisms besides the identities. So the category of directed graphs is adhesive.
1. The category of pointed sets is the coslice category of the category of sets under a set with one element. So it is adhesive. Its initial object is terminal and not strict, so it is not extensive.
1. The categories of topological spaces and of partially ordered sets are not adhesive, because they are not balanced. For topological spaces, the identity map from a set with two points and the discrete topology to the same set with the indiscrete topology is a monomorphism and an
   epimorphism, but it is not a homeomorphism. For ordered sets, consider the identity map of $\{0,1\}$ from the order in which $0$ and $1$ are not comparable to the order with $0<1$. The category of topological spaces is extensive by {prf:ref}`thm-extensive-sets-spaces`.
1. The category of abelian groups is not adhesive, although it is balanced. In the group $\mathbb Z^2$ let $r$, $s$, and $t$ be the subgroups generated by $(1,1)$, $(1,0)$, and $(0,1)$. Then $r\wedge(s\vee t)=r$, but $r\wedge s$ and $r\wedge t$ are zero. This contradicts the third
   part of {prf:ref}`thm-adhesive-unions`.
:::

% history

Adhesive categories were introduced by Lack and Sobociński as a setting for the rewriting of graphs and similar structures {cite:p}`LackSobocinski2005`. The article of 2005 contains the definitions, the relation to extensive categories, the properties of monomorphisms, and the
description of unions that are given on this page (Sections 2 to 5 of {cite}`LackSobocinski2005`). The proof that the morphism from the pushout is monic is different there. Example 3.4 of the article shows directly that certain pushouts of ordered sets and of spaces are not stable
under pullback, and it also treats groupoids and small categories (Example 3.4 of {cite}`LackSobocinski2005`).

Garner and Lack characterise adhesive categories by a simpler condition. A category with pullbacks is adhesive if and only if pushouts along monomorphisms exist, are stable under pullback, and are pullback squares (Theorem 3.2 of {cite}`GarnerLack2012`). Van Kampen squares are the
case of pushouts of the van Kampen cones of Heindel and Sobociński (Section 4 of {cite}`HeindelSobocinski2011`).

% formalisation-note

In Mathlib, van Kampen squares and adhesive categories are treated by Andrew Yang and Jack McKoen in `Mathlib/CategoryTheory/Adhesive/Basic.lean`, slice categories by Dénes Pápai in `Mathlib/CategoryTheory/Adhesive/Over.lean`, and unions and
pushout-products by Jack McKoen in the files `Subobject.lean` and `PushoutProduct.lean` of the same folder. The links do not cover the second and third parts of {prf:ref}`thm-adhesive-unions` or {prf:ref}`prop-adhesive-extensive`.
