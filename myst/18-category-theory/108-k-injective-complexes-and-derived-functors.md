(sec-k-injective-complexes)=
# K-injective complexes and derived functors

A complex in an abelian category is K-injective if every morphism from an acyclic complex to it is
null-homotopic. In the derived category the morphisms to such a complex are the homotopy classes of
morphisms of complexes. For example, the complex $\mathbb Q\to\mathbb Q/\mathbb Z$ of abelian groups
in the degrees $0$ and $1$ is K-injective, and the inclusion $\mathbb Z\to\mathbb Q$ defines a
quasi-isomorphism from $\mathbb Z$ to it. A right derived functor applies an additive functor to
such a replacement: the functor $\mathrm{Hom}(\mathbb Z/2,-)$ maps $\mathbb Z$ to zero, but it maps
the complex $\mathbb Q\to\mathbb Q/\mathbb Z$ to a complex with the cohomology $\mathbb Z/2$ in
degree $1$.

This page contains the following statements.

- {prf:ref}`def-k-injective-complex` introduces K-injective and K-projective complexes.
  {prf:ref}`prop-operations-on-k-injective-complexes` collects the operations that preserve them, and
  {prf:ref}`thm-morphisms-to-k-injective-complexes` characterises them by the morphisms in the derived
  category.
- {prf:ref}`thm-bounded-below-complexes-of-injectives` shows that bounded below complexes of injective
  objects are K-injective.
- {prf:ref}`thm-injective-resolutions-of-complexes` constructs injective resolutions of complexes that
  are bounded below.
- {prf:ref}`thm-factorisations-of-morphisms-of-complexes` and
  {prf:ref}`thm-lifting-properties-of-morphisms-of-complexes` factor morphisms of complexes and solve
  lifting problems.
- {prf:ref}`thm-derived-category-and-injective-objects` describes the bounded below derived category
  by complexes of injective objects.
- {prf:ref}`def-right-derived-functor` introduces derived functors, and
  {prf:ref}`thm-existence-of-right-derived-functors` shows that they exist and computes them.
- {prf:ref}`def-higher-derived-functors` and {prf:ref}`thm-higher-derived-functors` treat the higher
  derived functors of an additive functor.
- {prf:ref}`thm-acyclic-objects-and-derived-functors` computes derived functors by acyclic objects,
  and {prf:ref}`thm-derived-functors-of-composites` treats composites of functors.
- {prf:ref}`ex-k-injective-complexes` contains an acyclic complex of injective objects that is not
  K-injective, and a complex that is not isomorphic to the sum of its cohomology objects in the
  derived category.

Throughout, $\mathcal A$, $\mathcal B$, and $\mathcal C$ are abelian categories. The notation for
complexes and derived categories is that of [](#sec-homotopy-category-of-complexes),
[](#sec-truncations-of-complexes), and [](#sec-derived-categories). In particular $\gamma$ denotes
the localisation functors from $\mathrm C(\mathcal A)$ and $\mathrm K(\mathcal A)$ to
$\mathrm D(\mathcal A)$. Injective and projective objects are those of
{prf:ref}`def-projective-injective`. In an abelian category all monomorphisms are kernels, so
$\mathcal A$ has enough injectives if and only if every object has a monomorphism to an injective
object. An additive functor $F\colon\mathcal A\to\mathcal B$ acts on complexes, and on homotopy
categories by $\mathrm K(F)$. We write $F(X)$ for the image of a complex $X$.

## K-injective and K-projective complexes

:::{prf:definition} K-injective and K-projective complexes
:label: def-k-injective-complex

A complex $I$ in $\mathcal A$ is *K-injective* if $\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,I)=0$ for
every acyclic complex $X$. A complex $P$ in $\mathcal A$ is *K-projective* if
$\mathrm{Hom}_{\mathrm K(\mathcal A)}(P,X)=0$ for every acyclic complex $X$.

A *K-injective resolution* of a complex $X$ is a quasi-isomorphism $X\to I$ to a K-injective complex
$I$, and a *K-projective resolution* of $X$ is a quasi-isomorphism $P\to X$ from a K-projective
complex $P$.
:::

:::{prf:proposition} Operations on K-injective complexes
:label: prop-operations-on-k-injective-complexes

K-injective complexes have the following properties.

1. A complex that is isomorphic to a K-injective complex in $\mathrm K(\mathcal A)$ is K-injective. A
   complex $I$ is K-injective if and only if $I[k]$ is K-injective, where $k$ is an integer.
2. If two of the three complexes in a distinguished triangle $I\to J\to L\to I[1]$ of
   $\mathrm K(\mathcal A)$ are K-injective, then so is the third one.
3. Let $(I_t)_{t\in T}$ be a family of K-injective complexes such that the products $I^n=\prod_tI_t^n$
   exist in $\mathcal A$. Then the complex $I$ of these products is K-injective.
4. Let $F\colon\mathcal A\to\mathcal B$ be an additive functor that has an exact left adjoint. If $I$
   is a K-injective complex in $\mathcal A$, then $F(I)$ is a K-injective complex in $\mathcal B$.
5. A complex $P$ in $\mathcal A$ is K-projective if and only if the complex $P^{\mathrm{op}}$ in
   $\mathcal A^{\mathrm{op}}$ is K-injective. So the properties (1)–(4) have duals for K-projective
   complexes.
:::

:::{prf:proof}
(1) The first assertion is clear. The shift is an automorphism of $\mathrm K(\mathcal A)$, so
$\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,I[k])\cong\mathrm{Hom}_{\mathrm K(\mathcal A)}(X[-k],I)$,
and $X[-k]$ is acyclic if and only if $X$ is.

(2) By (1) and a rotation of the triangle we may assume that $I$ and $L$ are K-injective. Let $X$ be
acyclic. By {prf:ref}`thm-representable-exactness-for-triangles` the sequence

$$
\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,I)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,J)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,L)
$$

is exact. The first and the last group are zero, and so is the group in the middle.

(3) Let $X$ be acyclic, and let $f\colon X\to I$ be a morphism of complexes with the components
$f_t\colon X\to I_t$. There are homotopies $h_t$ from $f_t$ to $0$. The morphisms
$h^n\colon X^n\to I^{n-1}$ with the components $h_t^n$ form a homotopy from $f$ to $0$.

(4) Let $G$ be the left adjoint, and let $X$ be an acyclic complex in $\mathcal B$. The natural
isomorphisms $\mathrm{Hom}_{\mathcal B}(X^n,F(I^m))\cong\mathrm{Hom}_{\mathcal A}(G(X^n),I^m)$ of
abelian groups are compatible with the differentials. So they map morphisms of complexes $X\to F(I)$
to morphisms of complexes $G(X)\to I$, and they map homotopies to homotopies. The complex $G(X)$ is
acyclic by {prf:ref}`thm-exact-functors-and-complexes`. Hence
$\mathrm{Hom}_{\mathrm K(\mathcal B)}(X,F(I))\cong\mathrm{Hom}_{\mathrm K(\mathcal A)}(G(X),I)=0$.

(5) By {prf:ref}`prop-opposite-complexes` the functor $X\mapsto X^{\mathrm{op}}$ is an isomorphism
from $\mathrm C(\mathcal A)^{\mathrm{op}}$ to $\mathrm C(\mathcal A^{\mathrm{op}})$, and it
preserves acyclic complexes. A homotopy with the components $h^k\colon X^k\to Y^{k-1}$ corresponds
to the homotopy with the components $h^{1-k}\colon(Y^{\mathrm{op}})^k\to(X^{\mathrm{op}})^{k-1}$ in
$\mathcal A^{\mathrm{op}}$. Therefore

$$
\mathrm{Hom}_{\mathrm K(\mathcal A)}(P,X)\cong\mathrm{Hom}_{\mathrm K(\mathcal A^{\mathrm{op}})}(X^{\mathrm{op}},P^{\mathrm{op}}).
$$
:::

:::{prf:theorem} Morphisms to K-injective complexes
:label: thm-morphisms-to-k-injective-complexes

For a complex $I$ in $\mathcal A$ the conditions (1)–(5) are equivalent.

1. The complex $I$ is K-injective.
2. For every quasi-isomorphism $s\colon X\to Y$ the map
   $\mathrm{Hom}_{\mathrm K(\mathcal A)}(Y,I)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,I)$,
   $g\mapsto gs$, is bijective.
3. For every complex $X$ the map
   $\gamma\colon\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,I)\to\mathrm{Hom}_{\mathrm D(\mathcal A)}(X,I)$
   is bijective.
4. For every quasi-isomorphism $s\colon I\to Y$ there is a morphism $t\colon Y\to I$ with
   $ts\simeq1_I$.
5. For every acyclic complex $X$ the complex $\mathrm{Hom}^\bullet(X,I)$ of abelian groups is acyclic.

Moreover, a quasi-isomorphism between K-injective complexes is a homotopy equivalence, and an
acyclic K-injective complex is contractible. The dual assertions hold for K-projective complexes. In
particular, if $P$ is K-projective, then the map
$\mathrm{Hom}_{\mathrm K(\mathcal A)}(P,X)\to\mathrm{Hom}_{\mathrm D(\mathcal A)}(P,X)$ is bijective
for every complex $X$.
:::

:::{prf:proof}
Suppose that (1) holds. A quasi-isomorphism $s\colon X\to Y$ is part of a distinguished triangle
$X\to Y\to C\to X[1]$ with an acyclic complex $C$. By
{prf:ref}`thm-representable-exactness-for-triangles` the sequence

$$
\mathrm{Hom}_{\mathrm K(\mathcal A)}(C,I)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(Y,I)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,I)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(C[-1],I)
$$

is exact. The first and the last group are zero. This proves (2).

Suppose that (2) holds. By {prf:ref}`thm-derived-category-and-homotopy-category`(3) a morphism
$\varphi\colon X\to I$ of $\mathrm D(\mathcal A)$ is of the form $\gamma(f)\gamma(s)^{-1}$ with a
quasi-isomorphism $s\colon X'\to X$. By (2) there is a morphism $g$ with $f\simeq gs$, and so
$\varphi=\gamma(g)$. If $\gamma(g)=\gamma(g')$, then there is a quasi-isomorphism $s$ with
$gs\simeq g's$ by part (4) of the same theorem, and $g\simeq g'$ by (2). This proves (3).

Suppose that (3) holds, and let $s\colon I\to Y$ be a quasi-isomorphism. There is a morphism
$t\colon Y\to I$ with $\gamma(t)=\gamma(s)^{-1}$. Then $\gamma(ts)=\gamma(1_I)$, and $ts\simeq1_I$
by (3). This proves (4).

Suppose that (4) holds, and let $f\colon X\to I$ be a morphism from an acyclic complex. It is part
of a distinguished triangle $X\xrightarrow{f}I\xrightarrow{s}C\to X[1]$ in $\mathrm K(\mathcal A)$,
and $s$ is a quasi-isomorphism by {prf:ref}`thm-acyclic-complexes-in-the-homotopy-category`. With
$t$ as in (4) we find $f\simeq tsf\simeq0$. This proves (1).

By {prf:ref}`thm-cohomology-of-complexes-of-morphisms`(3) the cohomology of the complex
$\mathrm{Hom}^\bullet(X,I)$ in degree $n$ is isomorphic to the group
$\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,I[n])$ and hence to
$\mathrm{Hom}_{\mathrm K(\mathcal A)}(X[-n],I)$, and $X[-n]$ is acyclic if $X$ is. So (1) and (5)
are equivalent.

Let $s\colon I\to J$ be a quasi-isomorphism of K-injective complexes. By (4) there is $t$ with
$ts\simeq1_I$. Then $t$ is a quasi-isomorphism, and again by (4) there is $u$ with $ut\simeq1_J$. So
$t$ is an isomorphism in $\mathrm K(\mathcal A)$, and so is its right inverse $s$. If $I$ is acyclic
and K-injective, then the element $1_I$ of $\mathrm{Hom}_{\mathrm K(\mathcal A)}(I,I)$ is zero. The
dual assertions follow from {prf:ref}`prop-operations-on-k-injective-complexes`(5) and
{prf:ref}`thm-derived-category-and-homotopy-category`(5).
:::

:::{prf:theorem} Bounded below complexes of injective objects
:label: thm-bounded-below-complexes-of-injectives

Complexes of injective and projective objects satisfy the following conditions.

1. A complex of injective objects that is bounded below is K-injective. In particular it is
   contractible if it is acyclic.
2. A complex of projective objects that is bounded above is K-projective. In particular it is
   contractible if it is acyclic.
3. For an object $A$ of $\mathcal A$, the complex $A[0]$ is K-injective if and only if $A$ is
   injective, and it is K-projective if and only if $A$ is projective.
:::

:::{prf:proof}
(1) Let $I$ be a complex of injective objects with $I^k=0$ for all $k<a$, and let $f\colon X\to I$
be a morphism from an acyclic complex. We construct morphisms $h^k\colon X^k\to I^{k-1}$ with

$$
f^k=d^{k-1}h^k+h^{k+1}d^k
$$

for all $k$. For $k\le a$ let $h^k=0$, so that the equation holds for all $k<a$. Suppose that
$m\ge a$ and that $h^k$ is defined for all $k\le m$ such that the equation holds for all $k<m$. Then

$$
(f^m-d^{m-1}h^m)d^{m-1}=d^{m-1}(f^{m-1}-h^md^{m-1})=d^{m-1}d^{m-2}h^{m-1}=0.
$$

Since $X$ is acyclic, the image of $d^{m-1}$ is the kernel of $d^m$. So $f^m-d^{m-1}h^m$ factors
through the image of $d^m$, which is a subobject of $X^{m+1}$. As $I^m$ is injective, there is a
morphism $h^{m+1}\colon X^{m+1}\to I^m$ with $h^{m+1}d^m=f^m-d^{m-1}h^m$. The morphisms $h^k$ form a
homotopy from $f$ to $0$. The second assertion is part of
{prf:ref}`thm-morphisms-to-k-injective-complexes`.

(2) This is (1) for $\mathcal A^{\mathrm{op}}$, by
{prf:ref}`prop-operations-on-k-injective-complexes`(5).

(3) If $A$ is injective, then $A[0]$ is K-injective by (1). Conversely, let $A[0]$ be K-injective,
let $i\colon B\to B'$ be a monomorphism, and let $u\colon B\to A$ be a morphism. The complex
$B\to B'\to\operatorname{coker}i$ in the degrees $0$, $1$, and $2$ is acyclic, and $u$ defines a
morphism from it to $A[0]$. A homotopy from this morphism to $0$ consists of a morphism
$h\colon B'\to A$ with $u=hi$. So $A$ is injective. The assertion on projective objects is the dual
one.
:::

The bound in this theorem cannot be omitted, as {prf:ref}`ex-k-injective-complexes`(1) shows.

## Injective resolutions and factorisations

:::{prf:theorem} Injective resolutions of complexes
:label: thm-injective-resolutions-of-complexes

Let $\mathcal J$ be a class of objects of $\mathcal A$ that contains $0$ such that every object of
$\mathcal A$ has a monomorphism to an object of $\mathcal J$. For example, let $\mathcal J$ be the
class of all injective objects if $\mathcal A$ has enough injectives. Let $X$ be a complex in
$\mathcal A$, and let $a$ be an integer.

1. If $X^k=0$ for all $k<a$, then there is a quasi-isomorphism $i\colon X\to I$ such that $I^k$ belongs
   to $\mathcal J$ and $i^k$ is a monomorphism for all $k$ and such that $I^k=0$ for all $k<a$.
2. If $H^k(X)=0$ for all $k<a$, then there is a quasi-isomorphism $X\to I$ such that $I^k$ belongs to
   $\mathcal J$ for all $k$ and such that $I^k=0$ for all $k<a$.

In particular, if $\mathcal A$ has enough injectives, then every complex in
$\mathrm C^+(\mathcal A)$ has a K-injective resolution by a complex of injective objects in
$\mathrm C^+(\mathcal A)$. Dually, if $\mathcal A$ has enough projectives, then every complex in
$\mathrm C^-(\mathcal A)$ has a K-projective resolution by a complex of projective objects in
$\mathrm C^-(\mathcal A)$.
:::

:::{prf:proof}
(1) For a complex $Y$ let $Q^n(Y)$ be the cokernel of $d^{n-1}$. The differential induces a morphism
$Q^n(Y)\to Y^{n+1}$ with the kernel $H^n(Y)$ and the cokernel $Q^{n+1}(Y)$. We construct the objects
$I^n$, the differentials $d^{n-1}\colon I^{n-1}\to I^n$, and the monomorphisms
$i^n\colon X^n\to I^n$ inductively such that the morphism $Q^n(X)\to Q^n(I)$ induced by $i^n$ is a
monomorphism. For $n<a$ all objects are zero.

Suppose that this is done up to the degree $n$. Let $P$ be the pushout of the morphisms
$Q^n(X)\to X^{n+1}$ and $Q^n(X)\to Q^n(I)$, and let $P\to I^{n+1}$ be a monomorphism to an object of
$\mathcal J$. If $n+1<a$, then $P=0$ and we take $I^{n+1}=0$. We obtain the diagram

$$
\begin{array}{ccccc}
Q^n(X)&\to&X^{n+1}&&\\
\downarrow&&\downarrow&&\\
Q^n(I)&\to&P&\to&I^{n+1}.
\end{array}
$$

It defines the differential $I^n\to Q^n(I)\to P\to I^{n+1}$, whose composite with $d^{n-1}$ is zero,
and the morphism $i^{n+1}\colon X^{n+1}\to P\to I^{n+1}$, for which $i^{n+1}d^n=d^ni^n$. Since
$Q^n(X)\to Q^n(I)$ is a monomorphism, so is $X^{n+1}\to P$ by
{prf:ref}`thm-squares-and-exact-sequences`(4), and hence so is $i^{n+1}$. By the same theorem the
square is also a pullback, and it induces an isomorphism of the kernels of its two horizontal
morphisms and, by part (3), of their cokernels. The kernel of $Q^n(I)\to P$ is the kernel of
$Q^n(I)\to I^{n+1}$. So $H^n(X)\to H^n(I)$ is an isomorphism. The cokernel of $Q^n(X)\to X^{n+1}$ is
$Q^{n+1}(X)$. It is isomorphic to the cokernel of $Q^n(I)\to P$, which is a subobject of the
cokernel $Q^{n+1}(I)$ of $Q^n(I)\to I^{n+1}$, because $P\to I^{n+1}$ is a monomorphism. So
$Q^{n+1}(X)\to Q^{n+1}(I)$ is a monomorphism, and the induction continues.

(2) The morphism $\pi_a\colon X\to\tau^{\ge a}X$ is a quasi-isomorphism by
{prf:ref}`thm-cohomology-of-truncations`(2). We compose it with a quasi-isomorphism as in (1) for
the complex $\tau^{\ge a}X$.

If $\mathcal J$ is the class of injective objects, then the complexes $I$ are K-injective by
{prf:ref}`thm-bounded-below-complexes-of-injectives`(1). The dual assertion is the one for
$\mathcal A^{\mathrm{op}}$.
:::

:::{prf:theorem} Factorisations of morphisms of complexes
:label: thm-factorisations-of-morphisms-of-complexes

Suppose that $\mathcal A$ has enough injectives. Let $f\colon X\to Y$ be a morphism of complexes in
$\mathcal A$ that are bounded below.

1. There is a factorisation $f=pi$ with a complex $E$ in $\mathrm C^+(\mathcal A)$, a monomorphism
   $i\colon X\to E$, and a quasi-isomorphism $p\colon E\to Y$ such that every $p^n$ is an epimorphism
   with an injective kernel.
2. There is a factorisation $f=pi$ with a complex $E$ in $\mathrm C^+(\mathcal A)$, a monomorphism
   $i\colon X\to E$ that is a quasi-isomorphism, and a morphism $p\colon E\to Y$ such that every $p^n$
   is an epimorphism with an injective kernel.
:::

:::{prf:proof}
(1) For every $n$ let $u^n\colon X^n\to J^n$ be a monomorphism to an injective object, where $J^n=0$
if $X^n=0$. Let $J$ be the complex of the objects $J^n$ with zero differentials. The cone of $1_J$
has the objects $J^{n+1}\oplus J^n$ and the differentials $(x,y)\mapsto(0,x)$. It is contractible by
{prf:ref}`prop-universal-property-of-the-cone`(3). The formula $x\mapsto(udx,ux)$ defines a morphism
of complexes $X\to\mathrm{Cone}(1_J)$, since both composites with the differentials are
$x\mapsto(0,udx)$. It is a monomorphism, because $u$ is one. Let

$$
E=\mathrm{Cone}(1_J)\oplus Y,\qquad i(x)=(udx,ux,fx),
$$

and let $p$ be the projection to $Y$. The kernel of $p$ is $\mathrm{Cone}(1_J)$. It is acyclic and
consists of injective objects. So $p$ is a quasi-isomorphism by
{prf:ref}`thm-long-exact-cohomology-sequence`.

(2) Suppose first that $f$ is a monomorphism, and let $q\colon Y\to Z$ be its cokernel. By
{prf:ref}`thm-injective-resolutions-of-complexes` there is a quasi-isomorphism $j\colon Z\to I$ to a
complex of injective objects in $\mathrm C^+(\mathcal A)$. Let $E=\mathrm{Cone}(jq)[-1]$. Its
objects are $E^n=Y^n\oplus I^{n-1}$, and its differentials are $(y,z)\mapsto(dy,-jqy-dz)$. Let
$p(y,z)=y$ and $i(x)=(fx,0)$. These are morphisms of complexes, since $qf=0$, and $pi=f$. Every
$p^n$ is an epimorphism with the injective kernel $I^{n-1}$. The morphism $i$ is a monomorphism, and
its cokernel is the complex of the objects $Z^n\oplus I^{n-1}$, which is $\mathrm{Cone}(j)[-1]$.
This complex is acyclic by {prf:ref}`thm-acyclic-complexes-in-the-homotopy-category`(1). So $i$ is a
quasi-isomorphism by {prf:ref}`thm-long-exact-cohomology-sequence`.

In general let $f=p_1i_1$ be a factorisation as in (1), and let $i_1=p_2i$ be the factorisation of
the monomorphism $i_1$ that we have just constructed. Let $p=p_1p_2$. Every $p^n$ is an epimorphism,
and its kernel is part of an exact sequence

$$
0\to\ker p_2^n\to\ker p^n\to\ker p_1^n\to0.
$$

The first object is injective, so the sequence splits, and $\ker p^n$ is the biproduct of two
injective objects. It is injective.
:::

:::{prf:theorem} Lifting properties of morphisms of complexes
:label: thm-lifting-properties-of-morphisms-of-complexes

Let

$$
\begin{array}{ccc}
A&\xrightarrow{\;u\;}&X\\
{\scriptstyle i}\downarrow&&\downarrow{\scriptstyle p}\\
B&\xrightarrow{\;v\;}&Y
\end{array}
$$

be a commutative square of complexes in $\mathcal A$ such that $i$ is a monomorphism, every $p^n$ is
an epimorphism with an injective kernel, and the complex $\ker p$ is bounded below. If $i$ or $p$ is
a quasi-isomorphism, then there is a morphism of complexes $w\colon B\to X$ with $wi=u$ and $pw=v$.
:::

:::{prf:proof}
Let $\kappa\colon K\to X$ be the kernel of $p$, and let $\pi\colon B\to Q$ be the cokernel of $i$.
Since $K^n$ is injective, the exact sequence $0\to K^n\to X^n\to Y^n\to0$ splits. So there are
morphisms $\sigma\colon Y^n\to X^n$ and $\rho\colon X^n\to K^n$ with $p\sigma=1$ and
$\kappa\rho+\sigma p=1$, and there is a morphism $\mu\colon B^n\to K^n$ with $\mu i=\rho u$. The
morphism $\lambda=\kappa\mu+\sigma v\colon B^n\to X^n$ satisfies

$$
\lambda i=\kappa\rho u+\sigma vi=(\kappa\rho+\sigma p)u=u,\qquad p\lambda=v.
$$

The morphisms $\lambda$ need not commute with the differentials. Let
$e=d\lambda-\lambda d\colon B^n\to X^{n+1}$. Then $ei=du-ud=0$ and $pe=dv-vd=0$. So there is a
unique $\theta\colon Q^n\to K^{n+1}$ with $e=\kappa\theta\pi$. Since $de+ed=0$, we have
$d\theta+\theta d=0$. This means that $\theta$ is a morphism of complexes from $Q$ to $K[1]$.

The complex $K[1]$ is a bounded below complex of injective objects, so it is K-injective. If $i$ is
a quasi-isomorphism, then $Q$ is acyclic by the long exact cohomology sequence, and $\theta$ is
null-homotopic. If $p$ is a quasi-isomorphism, then $K$ is acyclic. So $K[1]$ is contractible, and
$\theta$ is null-homotopic as well. Let $h\colon Q^n\to K[1]^{n-1}=K^n$ form a homotopy from
$\theta$ to $0$, that is, $\theta=-dh+hd$ with the differential $d$ of $K$. The morphisms
$w=\lambda+\kappa h\pi$ satisfy $wi=u$, $pw=v$, and

$$
dw-wd=\kappa\theta\pi+\kappa(dh-hd)\pi=0.
$$

So $w$ is a morphism of complexes.
:::

By the last two theorems, the category $\mathrm C^+(\mathcal A)$ satisfies the axioms of a model
category on factorisations and liftings if $\mathcal A$ has enough injectives. The weak equivalences
are the quasi-isomorphisms, the cofibrations are the monomorphisms, and the fibrations are the
morphisms $p$ such that every $p^n$ is an epimorphism with an injective kernel.

:::{prf:theorem} Derived category and injective objects
:label: thm-derived-category-and-injective-objects

Let $\mathcal I$ and $\mathcal P$ be the full subcategories of the injective objects and of the
projective objects of $\mathcal A$. Let $\mathrm K^+(\mathcal I)$ and $\mathrm K^-(\mathcal P)$ be
the full subcategories of $\mathrm K^+(\mathcal A)$ and $\mathrm K^-(\mathcal A)$ whose objects are
complexes of objects of $\mathcal I$ and of $\mathcal P$.

1. The functors $\mathrm K^+(\mathcal I)\to\mathrm D^+(\mathcal A)$ and
   $\mathrm K^-(\mathcal P)\to\mathrm D^-(\mathcal A)$ induced by $\gamma$ are fully faithful.
2. If $\mathcal A$ has enough injectives, then $\mathrm K^+(\mathcal I)\to\mathrm D^+(\mathcal A)$ is
   an equivalence of categories. Every complex $X$ with $H^k(X)=0$ for all $k<a$ is isomorphic in
   $\mathrm D(\mathcal A)$ to a complex $I$ of injective objects with $I^k=0$ for all $k<a$.
3. If $\mathcal A$ has enough projectives, then $\mathrm K^-(\mathcal P)\to\mathrm D^-(\mathcal A)$ is
   an equivalence of categories.
4. The functor $\gamma$ from the full subcategory of the K-injective complexes in
   $\mathrm K(\mathcal A)$ to $\mathrm D(\mathcal A)$ is fully faithful. If every complex in
   $\mathcal A$ has a K-injective resolution, then it is an equivalence.
:::

:::{prf:proof}
(1) and (4) The functors are fully faithful by {prf:ref}`thm-morphisms-to-k-injective-complexes`(3)
and its dual, since the complexes in $\mathrm K^+(\mathcal I)$ are K-injective and those in
$\mathrm K^-(\mathcal P)$ are K-projective by {prf:ref}`thm-bounded-below-complexes-of-injectives`.
A K-injective resolution $X\to I$ is an isomorphism in $\mathrm D(\mathcal A)$. So the functor in
(4) is essentially surjective under the assumption made there.

(2) and (3) The second assertion of (2) is {prf:ref}`thm-injective-resolutions-of-complexes`(2). It
implies that the first functor is essentially surjective. By
{prf:ref}`thm-derived-category-and-homotopy-category`(5), part (3) is part (2) for
$\mathcal A^{\mathrm{op}}$.
:::

## Derived functors

An additive functor need not map quasi-isomorphisms to quasi-isomorphisms. A derived functor is the
best approximation of it by a functor on the derived category.

:::{prf:definition} Derived functors
:label: def-right-derived-functor

Let $F\colon\mathcal A\to\mathcal B$ be an additive functor, and let $*$ be the symbol $+$ or no
symbol. A *right derived functor* of $F$ on $\mathrm D^*(\mathcal A)$ is a functor
$\mathrm RF\colon\mathrm D^*(\mathcal A)\to\mathrm D^*(\mathcal B)$ with a natural transformation

$$
\xi\colon\gamma\,\mathrm K(F)\to\mathrm RF\,\gamma
$$

of functors from $\mathrm K^*(\mathcal A)$ to $\mathrm D^*(\mathcal B)$ that has the following
universal property. For every functor $G\colon\mathrm D^*(\mathcal A)\to\mathrm D^*(\mathcal B)$ and
every natural transformation $\zeta\colon\gamma\,\mathrm K(F)\to G\gamma$ there is a unique natural
transformation $\eta\colon\mathrm RF\to G$ with $\zeta_X=\eta_X\xi_X$ for all $X$ in
$\mathrm K^*(\mathcal A)$.

Dually, let $*$ be the symbol $-$ or no symbol. A *left derived functor* of $F$ on
$\mathrm D^*(\mathcal A)$ is a functor
$\mathrm LF\colon\mathrm D^*(\mathcal A)\to\mathrm D^*(\mathcal B)$ with a natural transformation
$\mathrm LF\,\gamma\to\gamma\,\mathrm K(F)$ through which every natural transformation
$G\gamma\to\gamma\,\mathrm K(F)$ factors uniquely.
:::

By the universal property, a right derived functor of $F$ with its natural transformation is unique
up to a unique isomorphism, if it exists.

:::{prf:theorem} Existence of derived functors
:label: thm-existence-of-right-derived-functors

Let $F\colon\mathcal A\to\mathcal B$ be an additive functor, and let $*$ be the symbol $+$ or no
symbol. Suppose that every complex $X$ in $\mathrm K^*(\mathcal A)$ has a K-injective resolution
$X\to I$ with $I$ in $\mathrm K^*(\mathcal A)$. For $*=+$ this is the case if $\mathcal A$ has
enough injectives.

1. The functor $F$ has a right derived functor $\mathrm RF$ on $\mathrm D^*(\mathcal A)$. The morphism
   $\xi_I\colon F(I)\to\mathrm RF(I)$ is an isomorphism for every K-injective complex $I$ in
   $\mathrm K^*(\mathcal A)$. So a K-injective resolution $X\to I$ in $\mathrm K^*(\mathcal A)$ induces
   an isomorphism $\mathrm RF(X)\cong F(I)$ in $\mathrm D^*(\mathcal B)$.
2. The functor $\mathrm RF$ is additive. There are natural isomorphisms
   $\mathrm RF(X[1])\cong\mathrm RF(X)[1]$ that are compatible with $\xi$, and with these $\mathrm RF$
   maps distinguished triangles to distinguished triangles.
3. For every natural transformation $\varphi\colon F\to F'$ of additive functors from $\mathcal A$ to
   $\mathcal B$ there is a unique natural transformation
   $\mathrm R\varphi\colon\mathrm RF\to\mathrm RF'$ with
   $\mathrm R\varphi_X\,\xi_X=\xi'_X\,\gamma(\varphi_X)$ for all $X$. We have
   $\mathrm R(\varphi'\varphi)=\mathrm R\varphi'\,\mathrm R\varphi$.
4. If $F$ is exact, then the functor induced by $\mathrm D(F)$ on $\mathrm D^*(\mathcal A)$ with the
   identity as $\xi$ is a right derived functor of $F$.
5. Dually, if $\mathcal A$ has enough projectives, then $F$ has a left derived functor $\mathrm LF$ on
   $\mathrm D^-(\mathcal A)$, and $\mathrm LF(X)\cong F(P)$ for every quasi-isomorphism $P\to X$ from a
   complex $P$ of projective objects in $\mathrm C^-(\mathcal A)$.
:::

:::{prf:proof}
(1) For every $X$ in $\mathrm K^*(\mathcal A)$ we choose a K-injective resolution
$r_X\colon X\to I_X$ in $\mathrm K^*(\mathcal A)$. Let $f\colon X\to Y$ be a morphism of
$\mathrm K^*(\mathcal A)$. By {prf:ref}`thm-morphisms-to-k-injective-complexes`(2) there is a unique
morphism $I(f)\colon I_X\to I_Y$ of $\mathrm K^*(\mathcal A)$ with $I(f)r_X=r_Yf$. By the uniqueness
$I$ is a functor. If $f$ is a quasi-isomorphism, then so is $I(f)$, and $I(f)$ is an isomorphism in
$\mathrm K^*(\mathcal A)$ by the same theorem. So the functor $X\mapsto\gamma(F(I_X))$ inverts
quasi-isomorphisms. The functor $\gamma\colon\mathrm K^*(\mathcal A)\to\mathrm D^*(\mathcal A)$ is a
localisation, by {prf:ref}`thm-derived-category-and-homotopy-category`(1) or by
{prf:ref}`thm-bounded-derived-categories`(3). So by
{prf:ref}`thm-categorical-localisation-universal-property` there is a functor $\mathrm RF$ with
natural isomorphisms $\mathrm RF(\gamma(X))\cong\gamma(F(I_X))$, by which we identify the two sides.
Let $\xi_X=\gamma(F(r_X))$. This is natural in $X$. If $X$ is K-injective, then $r_X$ is an
isomorphism in $\mathrm K^*(\mathcal A)$, and so $\xi_X$ is an isomorphism.

Let $\zeta\colon\gamma\,\mathrm K(F)\to G\gamma$ be a natural transformation. By
{prf:ref}`thm-categorical-localisation-universal-property` the natural transformations
$\mathrm RF\to G$ correspond to the natural transformations $\mathrm RF\,\gamma\to G\gamma$. So it
suffices to consider complexes $X$ in $\mathrm K^*(\mathcal A)$ and morphisms of
$\mathrm K^*(\mathcal A)$. If $\eta$ satisfies $\zeta_X=\eta_X\xi_X$ for all $X$, then
$\eta_{I_X}=\zeta_{I_X}\xi_{I_X}^{-1}$, and
$\eta_X=G(\gamma(r_X))^{-1}\,\eta_{I_X}\,\mathrm RF(\gamma(r_X))$ since $\eta$ is natural. So $\eta$
is unique. For the existence let

$$
\eta_X=G(\gamma(r_X))^{-1}\zeta_{I_X}\colon\gamma(F(I_X))\to G(\gamma(X)).
$$

For $f\colon X\to Y$ in $\mathrm K^*(\mathcal A)$ we have

$$
\begin{aligned}
\zeta_{I_Y}\,\gamma(F(I(f)))&=G(\gamma(I(f)))\,\zeta_{I_X},\\
G(\gamma(r_Y))^{-1}G(\gamma(I(f)))&=G(\gamma(f))\,G(\gamma(r_X))^{-1},
\end{aligned}
$$

since $\zeta$ is natural and $I(f)r_X=r_Yf$. So $\eta$ is natural. Moreover

$$
\eta_X\xi_X=G(\gamma(r_X))^{-1}\zeta_{I_X}\gamma(F(r_X))=G(\gamma(r_X))^{-1}G(\gamma(r_X))\zeta_X=\zeta_X.
$$

The last assertion holds because $\mathrm RF$ maps the isomorphism $\gamma(X)\to\gamma(I)$ to an
isomorphism.

(2) Let $\mathcal K$ be the full subcategory of the K-injective complexes in
$\mathrm K^*(\mathcal A)$. By {prf:ref}`thm-morphisms-to-k-injective-complexes`(3) and the existence
of the resolutions the functor $\gamma\colon\mathcal K\to\mathrm D^*(\mathcal A)$ is an equivalence
of categories. On $\mathcal K$ the natural transformation $\xi$ is an isomorphism from the additive
functor $\gamma\,\mathrm K(F)$ to $\mathrm RF\,\gamma$. So $\mathrm RF$ is additive. The category
$\mathcal K$ is closed under shifts, and $\mathrm K(F)$ commutes with them. So the isomorphisms
$\xi$ define natural isomorphisms $\mathrm RF(I[1])\cong\mathrm RF(I)[1]$ for $I$ in $\mathcal K$,
and these extend uniquely to natural isomorphisms $\mathrm RF(X[1])\cong\mathrm RF(X)[1]$ for all
$X$ in $\mathrm D^*(\mathcal A)$. They are compatible with $\xi$ for all complexes $X$ in
$\mathrm K^*(\mathcal A)$, because $\xi$ is natural for the morphisms $r_X$ and $r_X[1]$.

Let a distinguished triangle in $\mathrm D^*(\mathcal A)$ be given. Up to isomorphism its first
morphism is $\gamma(f)$ with a morphism $f\colon I\to J$ of complexes in $\mathcal K$. By
{prf:ref}`prop-comparison-of-distinguished-completions` the triangle is isomorphic to the image of
$T(f)$, and $\mathrm{Cone}(f)$ is K-injective by
{prf:ref}`prop-operations-on-k-injective-complexes`(2). Hence $\xi$ defines an isomorphism from the
image of $\mathrm K(F)(T(f))=T(F(f))$ in $\mathrm D^*(\mathcal B)$ to the image of the triangle
under $\mathrm RF$. So this image is distinguished.

(3) This is the universal property of $\mathrm RF$ for the natural transformation
$\xi'\,\gamma(\varphi)$, and the equation follows from the uniqueness.

(4) We have $\gamma\,\mathrm K(F)=\mathrm D(F)\gamma$ by
{prf:ref}`thm-exact-functors-and-derived-categories`. By
{prf:ref}`thm-categorical-localisation-universal-property` every natural transformation
$\mathrm D(F)\gamma\to G\gamma$ comes from a unique natural transformation $\mathrm D(F)\to G$.

(5) By {prf:ref}`thm-derived-category-and-homotopy-category`(5) this is (1) for the functor
$F^{\mathrm{op}}\colon\mathcal A^{\mathrm{op}}\to\mathcal B^{\mathrm{op}}$. The resolutions exist by
{prf:ref}`thm-injective-resolutions-of-complexes`, and they are K-projective by
{prf:ref}`thm-bounded-below-complexes-of-injectives`(2).
:::

:::{prf:definition} Higher derived functors and acyclic objects
:label: def-higher-derived-functors

Suppose that $\mathcal A$ has enough injectives, and let $F\colon\mathcal A\to\mathcal B$ be an
additive functor with the right derived functor $\mathrm RF$ on $\mathrm D^+(\mathcal A)$. The
*higher derived functors* of $F$ are the functors

$$
\mathrm R^nF=H^n\circ\mathrm RF\colon\mathrm D^+(\mathcal A)\to\mathcal B.
$$

For an object $A$ of $\mathcal A$ we write $\mathrm R^nF(A)$ for $\mathrm R^nF(A[0])$. The object
$A$ is *$F$-acyclic* if $\xi_A\colon F(A)[0]\to\mathrm RF(A[0])$ is an isomorphism. This means that
$\mathrm R^nF(A)=0$ for all $n\ne0$ and that the morphism $F(A)\to\mathrm R^0F(A)$ induced by
$\xi_A$ is an isomorphism.
:::

:::{prf:theorem} Properties of higher derived functors
:label: thm-higher-derived-functors

Suppose that $\mathcal A$ has enough injectives, and let $F\colon\mathcal A\to\mathcal B$ be an
additive functor.

1. Let $0\to A\to I^0\to I^1\to\cdots$ be an exact sequence in $\mathcal A$ with injective objects
   $I^n$. Then $\mathrm R^nF(A)$ is isomorphic to the cohomology in degree $n$ of the complex
   $F(I^0)\to F(I^1)\to\cdots$. In particular $\mathrm R^nF(A)=0$ for all $n<0$.
2. For every exact sequence $0\to A\to B\to C\to0$ in $\mathcal A$ there is a natural long exact
   sequence

   $$
   \begin{aligned}
   0\to\mathrm R^0F(A)&\to\mathrm R^0F(B)\to\mathrm R^0F(C)\\
   &\to\mathrm R^1F(A)\to\mathrm R^1F(B)\to\mathrm R^1F(C)\to\cdots.
   \end{aligned}
   $$
3. The morphism $F(A)\to\mathrm R^0F(A)$ is an isomorphism for all objects $A$ if and only if $F$ is
   left exact.
4. Injective objects are $F$-acyclic, and if $F$ is exact, then all objects are $F$-acyclic. If $F$ is
   left exact, then $A$ is $F$-acyclic if and only if $\mathrm R^nF(A)=0$ for all $n\ge1$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-complexes-in-one-degree`(3) the sequence defines a quasi-isomorphism from
$A[0]$ to the complex $I$ of the objects $I^n$, which is a K-injective resolution by
{prf:ref}`thm-bounded-below-complexes-of-injectives`. So $\mathrm RF(A[0])\cong F(I)$. By
{prf:ref}`thm-injective-resolutions-of-complexes`(1) for the complex $A[0]$ and $a=0$ there are such
sequences for every $A$.

(2) The sequence defines a distinguished triangle in $\mathrm D^+(\mathcal A)$ by
{prf:ref}`thm-triangle-of-a-short-exact-sequence`, which is natural. The functor $\mathrm RF$ maps
it to a distinguished triangle. Its long exact cohomology sequence starts with $\mathrm R^0F(A)$,
since $\mathrm R^{-1}F(C)=0$.

(3) Let $F$ be left exact, and let $I$ be as in (1). Then $F(A)$ is the kernel of
$F(I^0)\to F(I^1)$, which is $H^0(F(I))$. The morphism $F(A)\to\mathrm R^0F(A)$ corresponds to the
morphism induced by $F(A)[0]\to F(I)$, because $\xi$ is natural and $\xi_I$ is an isomorphism. So it
is an isomorphism. Conversely, let $0\to A\to B\to C$ be exact, and let $D$ be the image of
$B\to C$. By (2) for the exact sequences $0\to A\to B\to D\to0$ and $0\to D\to C\to C/D\to0$ the
sequence $0\to\mathrm R^0F(A)\to\mathrm R^0F(B)\to\mathrm R^0F(D)$ is exact, and
$\mathrm R^0F(D)\to\mathrm R^0F(C)$ is a monomorphism. So $\mathrm R^0F$ is left exact.

(4) If $A$ is injective, then $A[0]$ is K-injective, and $\xi_A$ is an isomorphism. The assertion on
exact functors is {prf:ref}`thm-existence-of-right-derived-functors`(4). The last assertion follows
from (1) and (3).
:::

:::{prf:theorem} Acyclic objects compute derived functors
:label: thm-acyclic-objects-and-derived-functors

Suppose that $\mathcal A$ has enough injectives, and let $F\colon\mathcal A\to\mathcal B$ be a left
exact additive functor. Let $X$ be a complex in $\mathrm C^+(\mathcal A)$ such that every $X^k$ is
$F$-acyclic. Then $\xi_X\colon F(X)\to\mathrm RF(X)$ is an isomorphism. In particular, if
$0\to A\to X^0\to X^1\to\cdots$ is an exact sequence with $F$-acyclic objects $X^k$, then
$\mathrm R^nF(A)$ is isomorphic to the cohomology in degree $n$ of the complex
$F(X^0)\to F(X^1)\to\cdots$.
:::

:::{prf:proof}
Let $i\colon X\to I$ be a monomorphism to a complex of injective objects in
$\mathrm C^+(\mathcal A)$ that is a quasi-isomorphism, as in
{prf:ref}`thm-injective-resolutions-of-complexes`, and let $Z$ be its cokernel. The complex $Z$ is
acyclic. The long exact sequences of $0\to X^k\to I^k\to Z^k\to0$ show that $\mathrm R^nF(Z^k)=0$
for all $n\ge1$ and that the sequence $0\to F(X^k)\to F(I^k)\to F(Z^k)\to0$ is exact, since
$\mathrm R^nF(X^k)=0$ for $n\ge1$ and $\mathrm R^nF(I^k)=0$ for $n\ge1$.

We claim that $F(Z)$ is acyclic. Let $B^k$ be the kernel of $Z^k\to Z^{k+1}$, which is the image of
$Z^{k-1}\to Z^k$. Then $B^k=0$ for small $k$, and there are exact sequences
$0\to B^k\to Z^k\to B^{k+1}\to0$. If $B^k$ is $F$-acyclic, then the long exact sequence shows that
$B^{k+1}$ is $F$-acyclic and that $0\to F(B^k)\to F(Z^k)\to F(B^{k+1})\to0$ is exact. By induction
this holds for all $k$. Since $F$ is left exact, $F(B^{k+1})\to F(Z^{k+1})$ is a monomorphism. So
the kernel of $F(Z^k)\to F(Z^{k+1})$ is $F(B^k)$, and this is the image of $F(Z^{k-1})$. This proves
the claim.

By the long exact cohomology sequence of $0\to F(X)\to F(I)\to F(Z)\to0$ the morphism $F(i)$ is a
quasi-isomorphism. We have $\mathrm RF(\gamma(i))\,\xi_X=\xi_I\,\gamma(F(i))$, where
$\mathrm RF(\gamma(i))$, $\xi_I$, and $\gamma(F(i))$ are isomorphisms. So $\xi_X$ is an isomorphism.
In the second assertion the complex $X$ is isomorphic to $A[0]$ in $\mathrm D(\mathcal A)$.
:::

:::{prf:theorem} Derived functors of composites
:label: thm-derived-functors-of-composites

Suppose that $\mathcal A$ and $\mathcal B$ have enough injectives, and let
$F\colon\mathcal A\to\mathcal B$ and $G\colon\mathcal B\to\mathcal C$ be additive functors. We
denote the natural transformations of the derived functors by $\xi^F$, $\xi^G$, and $\xi^{GF}$.

1. There is a unique natural transformation $\theta\colon\mathrm R(GF)\to\mathrm RG\circ\mathrm RF$
   with $\theta_X\,\xi^{GF}_X=\mathrm RG(\xi^F_X)\,\xi^G_{F(X)}$ for all $X$ in
   $\mathrm K^+(\mathcal A)$.
2. If $F$ maps injective objects to injective objects, then $\theta$ is an isomorphism. This is the
   case if $F$ has an exact left adjoint.
3. If $G$ is left exact and $F$ maps injective objects to $G$-acyclic objects, then $\theta$ is an
   isomorphism.
:::

:::{prf:proof}
(1) This is the universal property of $\mathrm R(GF)$.

(2) and (3) By {prf:ref}`thm-derived-category-and-injective-objects`(2) it suffices to show that
$\theta_I$ is an isomorphism for every complex $I$ of injective objects in
$\mathrm K^+(\mathcal A)$. The morphisms $\xi^{GF}_I$ and $\xi^F_I$ are isomorphisms. So $\theta_I$
is an isomorphism if and only if $\xi^G_{F(I)}$ is one. In (2) the complex $F(I)$ consists of
injective objects, and $\xi^G_{F(I)}$ is an isomorphism by
{prf:ref}`thm-existence-of-right-derived-functors`(1). In (3) it is an isomorphism by
{prf:ref}`thm-acyclic-objects-and-derived-functors`. If $F$ has an exact left adjoint and $A$ is an
injective object, then $F(A)[0]=F(A[0])$ is K-injective by
{prf:ref}`prop-operations-on-k-injective-complexes`(4), and $F(A)$ is injective by
{prf:ref}`thm-bounded-below-complexes-of-injectives`(3).
:::

:::{prf:example} Complexes over the ring of integers modulo four
:label: ex-k-injective-complexes

The ring $\mathbb Z/4$ is an injective module over itself. By Baer's criterion, a module over a ring
is injective if every homomorphism from an ideal of the ring to it extends to the ring. So it
suffices to extend homomorphisms from the ideal $2\mathbb Z/4$ to $\mathbb Z/4$. Such a homomorphism
maps $2$ to $0$ or to $2$, and it is the restriction of the multiplication by $0$ or by $1$.

1. Let $X$ be the complex of $\mathbb Z/4$-modules with $X^k=\mathbb Z/4$ and $d^k=2$ for all integers
   $k$. It is acyclic, and its objects are injective and projective. It is not contractible, since a
   homotopy $h$ would give the equation $1=2h^k+2h^{k+1}$ in $\mathbb Z/4$. So $X$ is neither
   K-injective nor K-projective.
2. Let $X$ be the complex $\mathbb Z/4\xrightarrow{2}\mathbb Z/4$ of $\mathbb Z/4$-modules in the
   degrees $0$ and $1$. Its cohomology is $\mathbb Z/2$ in the degrees $0$ and $1$. If $X$ were
   isomorphic to $(\mathbb Z/2)[0]\oplus(\mathbb Z/2)[-1]$ in the derived category, there would be a
   morphism $(\mathbb Z/2)[-1]\to X$ that is an isomorphism on $H^1$. Since $X$ is K-injective, it
   would be given by a morphism of complexes, that is, by an element $x$ of $X^1$ with $2x=0$. But then
   $x\in\{0,2\}$ is in the image of $d^0$, and the morphism is zero on $H^1$. So a complex is not
   determined by its cohomology in the derived category.
3. Let $F=\mathrm{Hom}(\mathbb Z/2,-)$ on the category of abelian groups. The groups $\mathbb Q$ and
   $\mathbb Q/\mathbb Z$ are divisible, and hence injective by Baer's criterion, and
   $0\to\mathbb Z\to\mathbb Q\to\mathbb Q/\mathbb Z\to0$ is exact. So $\mathrm RF(\mathbb Z)$ is given
   by the complex $0\to\mathrm{Hom}(\mathbb Z/2,\mathbb Q/\mathbb Z)$, and we find
   $\mathrm R^1F(\mathbb Z)=\mathbb Z/2$ and $\mathrm R^nF(\mathbb Z)=0$ for $n\ne1$.
:::

% history

Cartan and Eilenberg define the derived functors of additive functors between categories of modules
by resolutions (Chapter V of {cite}`CartanEilenberg1956`). The definition by a universal property on
the derived category is in the notes of Hartshorne's seminar on Grothendieck's duality theory
(Chapter I, Section 5 of {cite}`Hartshorne1966`), which also contain the resolutions of bounded
below complexes (Chapter I, Lemma 4.6 of {cite}`Hartshorne1966`), the equivalence of
$\mathrm K^+(\mathcal I)$ and $\mathrm D^+(\mathcal A)$ (Chapter I, Proposition 4.7 of
{cite}`Hartshorne1966`), and the comparison of the derived functors of a composite (Chapter I,
Proposition 5.4 of {cite}`Hartshorne1966`). There the functors $G$ in the universal property have to
be compatible with the triangulated structure. On this page they are arbitrary functors, and the
derived functors are the same, since both are computed by the same resolutions. Weibel uses the
definition with triangulated functors as well (Definition 10.5.1 and Theorem 10.5.6 of
{cite}`Weibel1994`). Hartshorne remarks that the comparison of the composites takes the place of a
spectral sequence. The corresponding results for projective objects are in Verdier's thesis (Chapter
III, Proposition 2.4.4 of {cite}`Verdier1996`).

The notion of a K-injective complex is due to Spaltenstein, who attributes this form of the
definition to J. Bernstein and notes that it describes the complexes that Verdier calls free on the
right (1.1 of {cite}`Spaltenstein1988`). Spaltenstein proves that all complexes of modules over a
ring and all complexes of sheaves of modules on a topological space have K-injective resolutions
(Theorems C and D of {cite}`Spaltenstein1988`), so that derived functors exist without a boundedness
condition. Kashiwara and Schapira, who call these complexes homotopically injective, prove the
existence of the resolutions for all Grothendieck categories (Theorem 14.3.1 of
{cite}`KashiwaraSchapira2006`), as does the Stacks Project (Tag 079P of {cite}`StacksProject`). The
periodic complex of {prf:ref}`ex-k-injective-complexes`(1) is an example of Verdier (Chapter III,
Remark 2.4.5 of {cite}`Verdier1996`).

Quillen gives the chain complexes that are bounded below in an abelian category with enough
projectives as an example of a model category, and he also mentions the dual structure, with the
monomorphisms as cofibrations (Chapter I, Section 1 of {cite}`Quillen1967`). He states the example
there without a proof. The factorisation of {prf:ref}`thm-factorisations-of-morphisms-of-complexes`
and the lifting property of {prf:ref}`thm-lifting-properties-of-morphisms-of-complexes` are two of
these axioms.

% formalisation-note

In Mathlib K-injective and K-projective complexes are defined in
`Mathlib/Algebra/Homology/HomotopyCategory/KInjective.lean` and `KProjective.lean`, and their
morphisms in the derived category are treated in files of the same names in
`Mathlib/Algebra/Homology/DerivedCategory`. The factorisations are in the directory
`Mathlib/Algebra/Homology/Factorizations`, and the lifting property and the model category of
bounded below complexes in `Mathlib/Algebra/Homology/ModelCategory`. The right derived functor on
the bounded below derived category is defined in `RightDerivedFunctorPlus.lean`, by the methods of
`DerivabilityStructureInjectives.lean`. All these files are by Joël Riou. The operations on
K-injective complexes, the lifting properties for complexes that are not bounded, the right derived
functor on the whole derived category, the long exact sequence of the higher derived functors, and
the theorems on acyclic objects and on composites are linked to files of Tau Ceti in the directories
`HomotopyCategory`, `ModelCategory`, and `DerivedCategory` of `TauCeti/Algebra/Homology` and in
`TauCeti/CategoryTheory/Abelian`.
