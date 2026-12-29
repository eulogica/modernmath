(sec-heart-of-a-t-structure)=
# The heart of a t-structure

The heart of a t-structure consists of the objects that are concentrated in degree $0$. It is an abelian category, and its short exact sequences are the distinguished triangles whose objects belong to the heart. The truncation to degree $0$ is a homological functor with values in the heart. For the natural t-structure on a derived category, the heart is the given abelian category and this functor is the cohomology in degree $0$.

This page contains the following statements.

* {prf:ref}`def-admissible-arrow` introduces admissible arrows in a subcategory of a triangulated category. {prf:ref}`prop-kernels-of-admissible-arrows` describes their kernels and cokernels, and {prf:ref}`thm-admissible-abelian-subcategories` is a criterion for a subcategory to be abelian.
* {prf:ref}`thm-heart-of-a-t-structure` shows that the heart is abelian, and {prf:ref}`thm-cohomology-of-a-t-structure` is about the cohomology with values in the heart.
* {prf:ref}`thm-non-degenerate-t-structures` describes a non-degenerate t-structure by its cohomology.
* {prf:ref}`prop-extensions-in-the-heart` compares extensions in the heart with arrows of degree one.
* {prf:ref}`thm-bounded-t-structures-and-their-hearts` constructs bounded t-structures from their hearts.
* {prf:ref}`ex-hearts-of-t-structures` is about derived categories.

We use the notation of [](#sec-triangulated-categories) and [](#sec-t-structures). For objects $X$ and $Y$ of a pretriangulated category $\mathcal C$ we write $\mathcal C^n(X,Y)=\mathcal C(X,Y[n])$.

## Abelian subcategories

:::{prf:definition} Admissible arrow
:label: def-admissible-arrow

Let $\mathcal C$ be a pretriangulated category, and let $\mathcal A$ be a full subcategory with $\mathcal C^n(X,Y)=0$ for all $X,Y\in\mathcal A$ and all $n<0$. An arrow $f\colon X\to Y$ of $\mathcal A$ is *admissible* if there are distinguished triangles

$$
X\xrightarrow{\;f\;}Y\xrightarrow{\;u\;}S\xrightarrow{\;v\;}X[1],\qquad K[1]\xrightarrow{\;\alpha\;}S\xrightarrow{\;\beta\;}Q\to K[1][1]
$$

in $\mathcal C$ with $K,Q\in\mathcal A$.
:::

:::{prf:proposition} Kernels and cokernels of admissible arrows
:label: prop-kernels-of-admissible-arrows

In the situation of {prf:ref}`def-admissible-arrow` let $k\colon K\to X$ be the arrow with $k[1]=v\alpha$, and let $q=\beta u\colon Y\to Q$. In the category $\mathcal A$ the arrow $k$ is a kernel of $f$, and $q$ is a cokernel of $f$.
:::

:::{prf:proof}
Let $W\in\mathcal A$. Since $\mathcal C(X[1],W)=0$, the long exact sequence of the first triangle shows that $g\mapsto gu$ is a bijection from $\mathcal C(S,W)$ to the set of the arrows $w\colon Y\to W$ with $wf=0$. Since $\mathcal C(K[1],W)=0$ and $\mathcal C(K[2],W)=0$, the map $\mathcal C(Q,W)\to\mathcal C(S,W)$, $g\mapsto g\beta$, is bijective. So $q$ is a cokernel of $f$.

Since $\mathcal C(W[1],Y)=0$, the map $g\mapsto vg$ is a bijection from $\mathcal C(W[1],S)$ to the set of the arrows $w\colon W[1]\to X[1]$ with $f[1]w=0$. Since $\mathcal C(W[1],Q)=0$ and $\mathcal C(W[1],Q[-1])=0$, the map $\mathcal C(W[1],K[1])\to\mathcal C(W[1],S)$, $g\mapsto\alpha g$, is bijective. So $k$ is a kernel of $f$.
:::

:::{prf:theorem} Criterion for abelian subcategories
:label: thm-admissible-abelian-subcategories

Let $\mathcal C$ be a triangulated category, and let $\mathcal A$ be a full subcategory that contains the zero objects and is closed under isomorphisms and finite direct sums, with $\mathcal C^n(X,Y)=0$ for all $X,Y\in\mathcal A$ and all $n<0$.

1. Let $X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1]$ be a distinguished triangle with $X,Y,Z\in\mathcal A$. In the category $\mathcal A$ the arrow $f$ is a kernel of $g$, and $g$ is a cokernel of $f$. The arrow $h$ is uniquely determined by $f$ and $g$.
1. The following conditions are equivalent.
   1. Every arrow of $\mathcal A$ is admissible.
   1. The category $\mathcal A$ is abelian, and for every short exact sequence $0\to X\xrightarrow{f}Y\xrightarrow{g}Z\to0$ in $\mathcal A$ there is an arrow $h\colon Z\to X[1]$ for which $X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1]$ is a distinguished triangle.

A subcategory that satisfies the conditions in (2) is called an *admissible abelian subcategory* of $\mathcal C$.
:::

:::{prf:proof}
(1) The arrow $g$ is a cokernel of $f$ and $f$ is a kernel of $g$ by the long exact sequences, since $\mathcal C(X[1],W)=0$ and $\mathcal C(W,Z[-1])=0$ for $W\in\mathcal A$. Let $h'$ be another arrow for which the triangle is distinguished. There is a morphism $(1_X,1_Y,c)$ of the two triangles. We have $cg=g$, and hence $c=1_Z$ and $h=h'$.

(2) Assume (a). The category $\mathcal A$ is additive, and by {prf:ref}`prop-kernels-of-admissible-arrows` it has kernels and cokernels. We show first that every epimorphism $g\colon Y\to Z$ of $\mathcal A$ is part of a distinguished triangle $X\xrightarrow{f}Y\xrightarrow{g}Z\to X[1]$ with $X\in\mathcal A$. As $g$ is admissible with the cokernel $0$, the third object of a triangle with the first arrow $g$ is isomorphic to $K[1]$ with $K\in\mathcal A$. The rotation of this triangle has the required form with $X=K$.

Let $f\colon X\to Y$ be an arrow of $\mathcal A$, and let the notation be as in {prf:ref}`def-admissible-arrow`. The cokernel $q=\beta u$ is an epimorphism, and so there is a distinguished triangle $I\xrightarrow{i}Y\xrightarrow{q}Q\to I[1]$ with $I\in\mathcal A$. We apply the octahedron axiom to $Y\xrightarrow{u}S\xrightarrow{\beta}Q$. The third objects for $u$, $\beta$, and $\beta u=q$ are $X[1]$, $K[1][1]$, and $I[1]$. The axiom gives a distinguished triangle with these objects. By rotation and a shift we obtain a distinguished triangle $K\xrightarrow{k'}X\xrightarrow{p}I\to K[1]$, where $p[1]\colon X[1]\to I[1]$ is part of a morphism of triangles with the components $1_Y$ and $\beta$. So $i[1]\,p[1]=f[1]$ and $f=ip$. By (1) the arrow $i$ is a kernel of $q$, and $p$ is a cokernel of its kernel $k'$. As $i$ is a monomorphism, $k'$ is also a kernel of $f$. Hence $p$ is a cokernel of the kernel of $f$, $i$ is a kernel of the cokernel of $f$, and $f=ip$. So $\mathcal A$ is abelian. A short exact sequence $0\to X\to Y\xrightarrow{g}Z\to0$ is part of a distinguished triangle, because the epimorphism $g$ is, and by (1) the first arrow of this triangle is a kernel of $g$.

Assume (b). Let $f\colon X\to Y$ be an arrow of $\mathcal A$ with the kernel $K$, the image $I$, and the cokernel $Q$. There are distinguished triangles $K\to X\xrightarrow{p}I\to K[1]$ and $I\xrightarrow{i}Y\to Q\to I[1]$ with $f=ip$. By the octahedron axiom the third objects $K[1]$, $Q$, and $S$ for $p$, $i$, and $f$ are part of a distinguished triangle $K[1]\to S\to Q\to K[1][1]$. So $f$ is admissible.
:::

## The heart

:::{prf:definition} Heart
:label: def-heart-of-a-t-structure

Let $\mathcal C$ be a triangulated category with a t-structure. The *heart* of the t-structure is the full subcategory

$$
\mathcal C^\heartsuit=\mathcal C^{\le0}\cap\mathcal C^{\ge0}.
$$

For an object $X$ of $\mathcal C$ and $n\in\mathbb Z$ we write

$$
H^0(X)=\tau^{\ge0}\tau^{\le0}X,\qquad H^n(X)=H^0(X[n]).
$$

:::

By {prf:ref}`thm-composition-of-truncations` the object $H^0(X)$ belongs to the heart, and it is naturally isomorphic to $\tau^{\le0}\tau^{\ge0}X$. The object $H^n(X)[-n]$ is naturally isomorphic to $\tau^{\ge n}\tau^{\le n}X$.

:::{prf:theorem} The heart is abelian
:label: thm-heart-of-a-t-structure

Let $\mathcal C$ be a triangulated category with a t-structure. The heart $\mathcal C^\heartsuit$ is an admissible abelian subcategory of $\mathcal C$. If $X\to Y\to Z\to X[1]$ is a distinguished triangle and $X$ and $Z$ belong to the heart, then so does $Y$.
:::

:::{prf:proof}
The last assertion follows from {prf:ref}`thm-orthogonality-for-t-structures`(2), which shows also that the heart contains the zero objects and is closed under finite direct sums. For $X,Y\in\mathcal C^\heartsuit$ and $n<0$ we have $Y[n]\in\mathcal C^{\ge-n}\subseteq\mathcal C^{\ge1}$, and so $\mathcal C(X,Y[n])=0$. Let $f\colon X\to Y$ be an arrow of the heart, and let $X\xrightarrow{f}Y\to S\to X[1]$ be a distinguished triangle. As $Y$ and $X[1]$ belong to $\mathcal C^{\le0}\cap\mathcal C^{\ge-1}$, so does $S$. By {prf:ref}`thm-composition-of-truncations`(2) the object $\tau^{\le-1}S$ belongs to $\mathcal C^{\le-1}\cap\mathcal C^{\ge-1}$, and $\tau^{\ge0}S$ belongs to the heart. So $\tau^{\le-1}S\cong K[1]$ with $K\in\mathcal C^\heartsuit$, and the triangle $\tau^{\le-1}S\to S\to\tau^{\ge0}S\to(\tau^{\le-1}S)[1]$ shows that $f$ is admissible.
:::

:::{prf:theorem} Cohomology with values in the heart
:label: thm-cohomology-of-a-t-structure

Let $\mathcal C$ be a triangulated category with a t-structure. The functor $H^0\colon\mathcal C\to\mathcal C^\heartsuit$ is homological. If $X\in\mathcal C^{\le n}$, then $H^k(X)=0$ for all $k>n$, and if $X\in\mathcal C^{\ge n}$, then $H^k(X)=0$ for all $k<n$. The canonical arrows induce isomorphisms $H^k(\tau^{\le n}X)\cong H^k(X)$ for $k\le n$ and $H^k(X)\cong H^k(\tau^{\ge n}X)$ for $k\ge n$.
:::

:::{prf:proof}
The assertions on $H^k$ follow from {prf:ref}`thm-composition-of-truncations`. Let $X\xrightarrow{f}Y\xrightarrow{g}Z\to X[1]$ be a distinguished triangle. We show that $H^0(X)\to H^0(Y)\to H^0(Z)$ is exact.

(a) Let $X,Y,Z\in\mathcal C^{\le0}$. For an object $U$ of $\mathcal C^{\le0}$ and an object $W$ of the heart, $\mathcal C(H^0(U),W)\cong\mathcal C(U,W)$ is given by the canonical arrow $U\to\tau^{\ge0}U\cong H^0(U)$. As $\mathcal C(X[1],W)=0$, the sequence

$$
0\to\mathcal C(Z,W)\to\mathcal C(Y,W)\to\mathcal C(X,W)
$$

is exact for all $W$ in the heart. So $H^0(Z)$ is a cokernel of $H^0(X)\to H^0(Y)$, and $H^0(X)\to H^0(Y)\to H^0(Z)\to0$ is exact.

(b) Let $X\in\mathcal C^{\le0}$. By {prf:ref}`thm-orthogonality-for-t-structures`(3) the arrow $\tau^{\ge1}g\colon\tau^{\ge1}Y\to\tau^{\ge1}Z$ is an isomorphism. So the third object for the composite $Y\xrightarrow{g}Z\to\tau^{\ge1}Z$ is $(\tau^{\le0}Y)[1]$. We apply the octahedron axiom to these arrows. The third objects for $g$, $Z\to\tau^{\ge1}Z$, and the composite are $X[1]$, $(\tau^{\le0}Z)[1]$, and $(\tau^{\le0}Y)[1]$. By a shift we obtain a distinguished triangle $X\to\tau^{\le0}Y\to\tau^{\le0}Z\to X[1]$, whose second arrow is $\tau^{\le0}g$ and whose first arrow is the factorisation of $f$. By (a) the sequence $H^0(X)\to H^0(Y)\to H^0(Z)\to0$ is exact.

(c) Let $Z\in\mathcal C^{\ge0}$. The assertion (b) for the dual t-structure on $\mathcal C^{\mathrm{op}}$ shows that $0\to H^0(X)\to H^0(Y)\to H^0(Z)$ is exact, because $H^0(X)\cong\tau^{\le0}\tau^{\ge0}X$.

(d) In the general case the octahedron axiom for $\tau^{\le0}X\to X\xrightarrow{f}Y$ gives distinguished triangles

$$
\tau^{\le0}X\to Y\xrightarrow{\;y\;}U\to(\tau^{\le0}X)[1],\qquad\tau^{\ge1}X\to U\xrightarrow{\;z\;}Z\to(\tau^{\ge1}X)[1]
$$

with $zy=g$. By (b) the sequence $H^0(X)\to H^0(Y)\to H^0(U)\to0$ is exact. The object $(\tau^{\ge1}X)[1]$ belongs to $\mathcal C^{\ge0}$, and so (c) for the triangle $U\to Z\to(\tau^{\ge1}X)[1]\to U[1]$ shows that $H^0(U)\to H^0(Z)$ is a monomorphism. Hence $H^0(X)\to H^0(Y)\to H^0(Z)$ is exact.
:::

:::{prf:theorem} Non-degenerate t-structures
:label: thm-non-degenerate-t-structures

Let $\mathcal C$ be a triangulated category with a non-degenerate t-structure.

1. An object $X$ is zero if and only if $H^k(X)=0$ for all $k\in\mathbb Z$. An arrow $f$ of $\mathcal C$ is an isomorphism if and only if $H^k(f)$ is an isomorphism for all $k\in\mathbb Z$.
1. An object $X$ belongs to $\mathcal C^{\le n}$ if and only if $H^k(X)=0$ for all $k>n$, and it belongs to $\mathcal C^{\ge n}$ if and only if $H^k(X)=0$ for all $k<n$.

:::

:::{prf:proof}
Let $H^k(X)=0$ for all $k$. If $X\in\mathcal C^{\le n}$, then $(\tau^{\ge n}X)[n]\cong H^n(X)=0$, and so $X\in\mathcal C^{\le n-1}$ by {prf:ref}`thm-orthogonality-for-t-structures`(1). By induction $X$ belongs to $\mathcal C^{\le m}$ for all $m$, and so $X=0$. By duality $X=0$ also for $X\in\mathcal C^{\ge n}$. In general all cohomology objects of $\tau^{\le0}X$ and $\tau^{\ge1}X$ are zero by {prf:ref}`thm-cohomology-of-a-t-structure`. So these objects are zero, and $X=0$. The second assertion of (1) follows for the third object of a distinguished triangle with the first arrow $f$ from {prf:ref}`prop-criteria-from-long-exact-sequences`(3), because $f$ is an isomorphism if and only if this object is zero.

If $H^k(X)=0$ for all $k>n$, then all cohomology objects of $\tau^{\ge n+1}X$ are zero. So $\tau^{\ge n+1}X=0$ by (1), and $X\in\mathcal C^{\le n}$. The other assertion of (2) is dual, and the converses are part of {prf:ref}`thm-cohomology-of-a-t-structure`.
:::

:::{prf:proposition} Extensions in the heart
:label: prop-extensions-in-the-heart

Let $\mathcal C$ be a triangulated category with a t-structure, and let $A$ and $B$ be objects of the heart. For an extension $E\colon0\to B\xrightarrow{i}M\xrightarrow{p}A\to0$ in the heart let $[E]\in\mathcal C^1(A,B)$ be the unique arrow for which $B\xrightarrow{i}M\xrightarrow{p}A\xrightarrow{[E]}B[1]$ is a distinguished triangle. The map $E\mapsto[E]$ is a bijection from the equivalence classes of extensions of $A$ by $B$ in the heart to $\mathcal C^1(A,B)$.
:::

:::{prf:proof}
The arrow $[E]$ exists and is unique by {prf:ref}`thm-admissible-abelian-subcategories`. An equivalence of $E$ with $E'$ gives an isomorphism between the triangle of $E$ and the triangle with the arrows of $E'$ and the third arrow $[E]$. So $[E']=[E]$ by the uniqueness. Conversely, if $[E]=[E']$, then there is a morphism of distinguished triangles whose components at $A$ and $B$ are the identities. Its component at the middle objects is an isomorphism, and so $E$ and $E'$ are equivalent. For $h\in\mathcal C^1(A,B)$ there is a distinguished triangle $B\to M\to A\xrightarrow{h}B[1]$. By {prf:ref}`thm-heart-of-a-t-structure` $M$ belongs to the heart, and by {prf:ref}`thm-admissible-abelian-subcategories`(1) the sequence $0\to B\to M\to A\to0$ is exact.
:::

:::{prf:theorem} Bounded t-structures and their hearts
:label: thm-bounded-t-structures-and-their-hearts

Let $\mathcal C$ be a triangulated category. For a full subcategory $\mathcal A$ and integers $a\le b$ let

$$
\mathcal A^{[a,b]}=\mathcal A[-a]*\mathcal A[-a-1]*\cdots*\mathcal A[-b],
$$

where $\mathcal A[-n]$ consists of the objects that are isomorphic to $A[-n]$ with $A\in\mathcal A$.

1. Let $\mathcal A$ be the heart of a t-structure on $\mathcal C$. Then $\mathcal A^{[a,b]}=\mathcal C^{\ge a}\cap\mathcal C^{\le b}$ for all $a\le b$. So $\mathcal C^b$ is the smallest triangulated subcategory of $\mathcal C$ that contains $\mathcal A$.
1. Let $\mathcal A$ be an admissible abelian subcategory of $\mathcal C$ such that $Y\in\mathcal A$ for every distinguished triangle $X\to Y\to Z\to X[1]$ with $X,Z\in\mathcal A$. The union $\mathcal B$ of all $\mathcal A^{[a,b]}$ is the smallest triangulated subcategory of $\mathcal C$ that contains $\mathcal A$. There is exactly one bounded t-structure on $\mathcal B$ with the heart $\mathcal A$. It is given by $\mathcal B^{\le0}=\bigcup_{a\le0}\mathcal A^{[a,0]}$ and $\mathcal B^{\ge0}=\bigcup_{b\ge0}\mathcal A^{[0,b]}$.

:::

:::{prf:proof}
(1) The subcategories $\mathcal A[-n]$ with $a\le n\le b$ are contained in $\mathcal C^{\ge a}\cap\mathcal C^{\le b}$, which is closed under extensions. Conversely, let $X$ belong to $\mathcal C^{\ge a}\cap\mathcal C^{\le b}$. If $a=b$, then $X\in\mathcal A[-a]$. If $a<b$, then the triangle of {prf:ref}`thm-truncation-functors` with $\tau^{\le a}X\in\mathcal A[-a]$ and $\tau^{\ge a+1}X\in\mathcal C^{\ge a+1}\cap\mathcal C^{\le b}$ shows by induction on $b-a$ that $X\in\mathcal A[-a]*\mathcal A^{[a+1,b]}$. The last assertion follows from {prf:ref}`prop-bounded-objects-of-a-t-structure`, because a triangulated subcategory that contains $\mathcal A$ contains all $\mathcal A^{[a,b]}$.

(2) We have $\mathcal A[-n]*\mathcal A[-n]=\mathcal A[-n]$ by hypothesis. We show that

$$
\mathcal A[-m]*\mathcal A[-n]\subseteq\mathcal A[-n]*\mathcal A[-m]\quad\text{for }m>n.
$$

Let $A[-m]\to X\to A'[-n]\xrightarrow{h}A[-m][1]$ be a distinguished triangle with $A,A'\in\mathcal A$. If $m>n+1$, then $h=0$ since $\mathcal C^{n-m+1}(A',A)=0$, and $X$ is a direct sum of $A[-m]$ and $A'[-n]$. If $m=n+1$, then $h$ is up to isomorphisms the shift of an arrow $f\colon A'\to A$, and $X$ is isomorphic to $S[-n-1]$ for the third object $S$ of a distinguished triangle with the first arrow $f$. The definition of an admissible arrow gives $S\in\mathcal A[1]*\mathcal A$, and so $X\in\mathcal A[-n]*\mathcal A[-m]$.

By these relations and {prf:ref}`thm-extension-product-is-associative`(1) we have $\mathcal A^{[a,b]}*\mathcal A^{[c,d]}\subseteq\mathcal A^{[r,s]}$ for $r=\min(a,c)$ and $s=\max(b,d)$. As $0\in\mathcal A$, the subcategory $\mathcal A^{[a,b]}$ is contained in $\mathcal A^{[r,s]}$ for $r\le a$ and $b\le s$. So $\mathcal B$ is closed under extensions, and it is closed under shifts. Hence $\mathcal B$ is the smallest triangulated subcategory that contains $\mathcal A$.

We verify the axioms of a t-structure. We have $\mathcal B^{\le n}=\bigcup_{a\le n}\mathcal A^{[a,n]}$ and $\mathcal B^{\ge n}=\bigcup_{b\ge n}\mathcal A^{[n,b]}$, and this gives the second axiom. For $m<n$ we have $\mathcal C(\mathcal A[-m],\mathcal A[-n])=0$. By the exactness of the functors $\mathcal C(X,-)$ and $\mathcal C(-,Y)$ on distinguished triangles it follows that $\mathcal C(X,Y)=0$ for $X\in\mathcal B^{\le0}$ and $Y\in\mathcal B^{\ge1}$. The third axiom follows from $\mathcal A^{[a,b]}=\mathcal A^{[a,0]}*\mathcal A^{[1,b]}$ for $a\le0$ and $b\ge1$. The t-structure is bounded, and its heart contains $\mathcal A$. Let $X$ belong to its heart. We have $X\in\mathcal A^{[a,-1]}*\mathcal A$ for some $a<0$, and so there is a distinguished triangle $P\to X\to A\to P[1]$ with $P\in\mathcal B^{\le-1}$ and $A\in\mathcal A$. The arrow $P\to X$ is zero, and so $A\cong X\oplus P[1]$. The arrow $P[1]\to A$ is zero, because $P[1]\in\mathcal B^{\le-2}$. So $P=0$ and $X\cong A$ belongs to $\mathcal A$.

By (1) a bounded t-structure on $\mathcal B$ with the heart $\mathcal A$ satisfies $\mathcal B^{\le0}=\bigcup_a(\mathcal B^{\ge a}\cap\mathcal B^{\le0})=\bigcup_a\mathcal A^{[a,0]}$, and similarly for $\mathcal B^{\ge0}$. This proves the uniqueness.
:::

:::{prf:example} Hearts of t-structures
:label: ex-hearts-of-t-structures

1. The heart of the natural t-structure on $\mathrm D(\mathcal A)$ consists of the complexes $X$ with $H^k(X)=0$ for all $k\ne0$. By {prf:ref}`thm-objects-in-the-derived-category` it is equivalent to $\mathcal A$, and the functors $H^n$ correspond to the cohomology of complexes.
1. The heart of the t-structure $(\mathcal S,\mathcal S^\perp)$ of {prf:ref}`ex-t-structures`(2) is zero, since $\mathcal S\cap\mathcal S^\perp$ contains only zero objects.
1. Let $(\mathcal T,\mathcal F)$ be the torsion theory of the torsion groups and the torsion-free groups. The heart of the t-structure of {prf:ref}`thm-t-structure-of-a-torsion-theory` on $\mathrm D(\mathbb Z)$ consists of the complexes $X$ for which $H^{-1}(X)$ is torsion-free, $H^0(X)$ is a torsion group, and $H^k(X)=0$ for all other $k$. The exact sequence $0\to\mathbb Z\to\mathbb Q\to\mathbb Q/\mathbb Z\to0$ of abelian groups gives a distinguished triangle whose objects are $\mathbb Q/\mathbb Z$, $\mathbb Z[1]$, and $\mathbb Q[1]$. So

   $$
   0\to\mathbb Q/\mathbb Z\to\mathbb Z[1]\to\mathbb Q[1]\to0
   $$

   is an exact sequence in the heart.

:::

% history

Beilinson, Bernstein, and Deligne prove that the heart of a t-structure is an abelian category and that the cohomology with values in the heart is a homological functor (Theorem 1.3.6 of {cite}`BeilinsonBernsteinDeligne1982`). The criterion for abelian subcategories and the construction of a bounded t-structure from its heart are also from this work (Propositions 1.2.4 and 1.3.13 of {cite}`BeilinsonBernsteinDeligne1982`). The motivating example is the category of perverse sheaves, which is the heart of a t-structure on a derived category of sheaves. Parra and Vitória use the heart of the t-structure of a torsion theory to give an abelian category with coproducts in which direct limits are not exact (Section 5.1 of {cite}`ParraVitoria2019`).

% formalisation-note

In Mathlib, Joël Riou formalises admissible arrows and the criterion for abelian subcategories in `Mathlib/CategoryTheory/Triangulated/TStructure/AbelianSubcategory.lean`, and the heart in `Heart.lean` in the same directory. The links do not cover the statement that the heart is abelian and the statements on the cohomology with values in the heart, on extensions, and on bounded t-structures, and the examples.
