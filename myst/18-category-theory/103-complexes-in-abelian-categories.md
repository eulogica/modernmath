(sec-complexes-in-abelian-categories)=
# Complexes in an abelian category

A complex in an abelian category is a sequence of objects and morphisms, indexed by the integers, in
which the composite of any two consecutive morphisms is zero. For example, a morphism
$u\colon A\to B$ gives a complex with $A$ in degree $0$, with $B$ in degree $1$, and with zero in
all other degrees. Its cohomology objects are the kernel of $u$ in degree $0$ and the cokernel of
$u$ in degree $1$.

This page contains the following statements.

- {prf:ref}`def-complex-in-an-abelian-category` and {prf:ref}`thm-abelian-category-of-complexes`
  introduce the abelian category of complexes, and {prf:ref}`prop-cohomology-functors` its cohomology
  functors.
- {prf:ref}`prop-opposite-complexes` and {prf:ref}`thm-exact-functors-and-complexes` treat opposite
  complexes and the action of functors on complexes.
- {prf:ref}`prop-complexes-in-one-degree` describes complexes with only one non-zero object, and it
  expresses resolutions by quasi-isomorphisms.
- {prf:ref}`thm-long-exact-cohomology-sequence` is the long exact cohomology sequence, and
  {prf:ref}`thm-two-out-of-three-for-complexes` contains its consequences for acyclic complexes and
  quasi-isomorphisms.
- {prf:ref}`thm-euler-poincare-formula` is the Euler–Poincaré formula.
- {prf:ref}`ex-complexes-in-abelian-categories` describes complexes with two non-zero objects and
  periodic complexes.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`).
[](#sec-chain-complexes) treats complexes of modules, and works with their elements. Here we use the
generalised elements of {prf:ref}`def-generalised-element` in their place, and we often keep the
name of a generalised element after a refinement. We index complexes cohomologically, so that the
differentials raise the degree by one. All statements hold for chain complexes as well, since a
chain complex $(X_n,d_n)$ becomes a cochain complex by $X^n=X_{-n}$.

## Complexes and their cohomology

:::{prf:definition} Complexes in an abelian category
:label: def-complex-in-an-abelian-category

A *complex* $X$ in $\mathcal A$ is a family $(X^n)_{n\in\mathbb Z}$ of objects with morphisms
$d^n=d_X^n\colon X^n\to X^{n+1}$, the *differentials*, such that $d^{n+1}d^n=0$ for all $n$. A
*morphism of complexes* $f\colon X\to Y$ is a family of morphisms $f^n\colon X^n\to Y^n$ with
$d_Y^nf^n=f^{n+1}d_X^n$ for all $n$. The complexes in $\mathcal A$ and their morphisms form a
category $\mathrm C(\mathcal A)$.

Let $X$ be a complex and $n$ an integer. The objects of *cocycles*, of *opcocycles*, and the
*cohomology* of $X$ in degree $n$ are the objects

$$
Z^n(X)=\ker d^n,\qquad Q^n(X)=\operatorname{coker}d^{n-1},\qquad H^n(X)
$$

of the short complex $X^{n-1}\xrightarrow{d^{n-1}}X^n\xrightarrow{d^n}X^{n+1}$
({prf:ref}`def-homology-of-a-short-complex`). So a generalised element $x$ of $X^n$ with $d^nx=0$
has a class $[x]$, which is a generalised element of $H^n(X)$.

The complex $X$ is *acyclic* if $H^n(X)=0$ for all $n$. A morphism of complexes $f\colon X\to Y$
consists of morphisms of these short complexes, so it induces morphisms $H^n(X)\to H^n(Y)$
({prf:ref}`prop-homology-of-short-complexes-functor`). It is a *quasi-isomorphism* if they are
isomorphisms for all $n$.
:::

We often write $d$ for $d^n$. If the objects of a complex are given only for some degrees, the
others are zero.

:::{prf:theorem} The abelian category of complexes
:label: thm-abelian-category-of-complexes

The category $\mathrm C(\mathcal A)$ is abelian. Kernels, cokernels, images, and biproducts of
complexes are formed in each degree, and for every $n$ the functor
$\mathrm C(\mathcal A)\to\mathcal A$, $X\mapsto X^n$, is exact. A sequence $X\to Y\to Z$ of
complexes with zero composite is exact if and only if $X^n\to Y^n\to Z^n$ is exact for every $n$. A
sequence $0\to X\to Y\to Z\to0$ of complexes is exact if and only if $0\to X^n\to Y^n\to Z^n\to0$ is
exact for every $n$.
:::

:::{prf:proof}
The complex of zero objects is a zero object. The biproducts $X^n\oplus Y^n$ with the differentials
$d_X\oplus d_Y$ form a biproduct of $X$ and $Y$, and the composition is bilinear. Let
$f\colon X\to Y$ be a morphism of complexes. Since $f^{n+1}d=df^n$, the differential of $X$
restricts to a morphism $\ker f^n\to\ker f^{n+1}$. The objects $\ker f^n$ with these morphisms form
a complex $K$. A morphism $h\colon T\to X$ with $fh=0$ factors in each degree through a unique
morphism $T^n\to\ker f^n$, and these morphisms commute with the differentials, since
$\ker f^{n+1}\to X^{n+1}$ is a monomorphism. So $K$ is a kernel of $f$. Dually the cokernels of the
$f^n$ form a cokernel of $f$.

It follows that $f$ is a monomorphism if and only if every $f^n$ is one, since both conditions say
that the kernel is zero. If $f$ is a monomorphism, then $f^n$ is a kernel of its cokernel in each
degree, and so $f$ is a kernel of its cokernel. Dually, every epimorphism is a cokernel of its
kernel. So $\mathrm C(\mathcal A)$ is abelian. The functor $X\mapsto X^n$ preserves kernels,
cokernels, and biproducts, so it is exact. The homology of $X\to Y\to Z$ is formed from kernels and
cokernels, so it is the complex of the homology objects of $X^n\to Y^n\to Z^n$. It is zero if and
only if each of these is zero, and {prf:ref}`prop-homology-of-short-complexes-functor`(2) gives the
assertions on exactness.
:::

:::{prf:proposition} The cohomology functors
:label: prop-cohomology-functors

1. Let $f\colon X\to Y$ be a morphism of complexes in $\mathcal A$. For every $n$ there is a unique
   morphism $H^n(f)$ from $H^n(X)$ to $H^n(Y)$ with $H^n(f)[x]=[f^nx]$ for all generalised elements $x$
   of $X^n$ with $dx=0$. So $H^n$ is an additive functor from $\mathrm C(\mathcal A)$ to $\mathcal A$.
2. Let $f\colon X\to Y$ and $g\colon Y\to Z$ be morphisms of complexes in $\mathcal A$. If two of the
   morphisms $f$, $g$, and $gf$ are quasi-isomorphisms, then so is the third.
3. For every complex $X$ in $\mathcal A$ and every $n$ the differential $d^n$ induces a morphism
   $e^n\colon Q^n(X)\to Z^{n+1}(X)$, and the sequence

   $$
   0\to H^n(X)\xrightarrow{\;\iota\;}Q^n(X)\xrightarrow{\;e^n\;}Z^{n+1}(X)\xrightarrow{\;\pi\;}H^{n+1}(X)\to0
   $$

   is exact and natural in $X$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-homology-of-short-complexes-functor`(1) for the morphism of short
complexes with the components $f^{n-1}$, $f^n$, and $f^{n+1}$.

(2) This follows from $H^n(gf)=H^n(g)H^n(f)$, because the same is true for isomorphisms.

(3) Since $d^nd^{n-1}=0$ and $d^{n+1}d^n=0$, there is a unique $e^n$ such that $d^n$ is the
composite of $X^n\to Q^n(X)$, $e^n$, and $Z^{n+1}(X)\to X^{n+1}$. As $Z^{n+1}(X)\to X^{n+1}$ is a
monomorphism, the kernel of $e^n$ is the kernel of the morphism $Q^n(X)\to X^{n+1}$ induced by
$d^n$, which is $\iota$ by {prf:ref}`def-homology-of-a-short-complex`. As $X^n\to Q^n(X)$ is an
epimorphism, the cokernel of $e^n$ is the cokernel of the morphism $X^n\to Z^{n+1}(X)$ induced by
$d^n$, which is $\pi$. The naturality holds because all morphisms are induced by the differentials.
:::

:::{prf:proposition} Opposite complexes
:label: prop-opposite-complexes

Let $X$ be a complex in $\mathcal A$. The objects $(X^{\mathrm{op}})^n=X^{-n}$ of
$\mathcal A^{\mathrm{op}}$, with the differentials $(X^{\mathrm{op}})^n\to(X^{\mathrm{op}})^{n+1}$
given by $d_X^{-n-1}\colon X^{-n-1}\to X^{-n}$, form a complex $X^{\mathrm{op}}$ in
$\mathcal A^{\mathrm{op}}$. This defines an isomorphism of categories
$\mathrm C(\mathcal A)^{\mathrm{op}}\to\mathrm C(\mathcal A^{\mathrm{op}})$. For every $n$ we have

$$
Z^n(X^{\mathrm{op}})=Q^{-n}(X),\qquad Q^n(X^{\mathrm{op}})=Z^{-n}(X),\qquad H^n(X^{\mathrm{op}})=H^{-n}(X).
$$

In particular $X$ is acyclic if and only if $X^{\mathrm{op}}$ is acyclic, and a morphism $f$ of
complexes is a quasi-isomorphism if and only if $f^{\mathrm{op}}$ is one.
:::

:::{prf:proof}
The equations $d^{n+1}d^n=0$ and $df=fd$ are preserved when the arrows are reversed and $n$ is
replaced by $-n$, and the construction is its own inverse. The short complex that defines
$H^n(X^{\mathrm{op}})$ is the opposite of the short complex that defines $H^{-n}(X)$. So the
assertions follow from {prf:ref}`prop-homology-of-short-complexes-functor`(3).
:::

Let $F\colon\mathcal A\to\mathcal B$ be an additive functor between abelian categories. For a
complex $X$ in $\mathcal A$ the objects $F(X^n)$ with the differentials $F(d^n)$ form a complex
$F(X)$ in $\mathcal B$. In this way $F$ defines an additive functor
$\mathrm C(\mathcal A)\to\mathrm C(\mathcal B)$, which is also denoted by $F$.

:::{prf:theorem} Exact functors on complexes
:label: thm-exact-functors-and-complexes

Let $F\colon\mathcal A\to\mathcal B$ be an exact functor between abelian categories.

1. For every complex $X$ in $\mathcal A$ and every $n$ there is a unique isomorphism
   $H^n(F(X))\to F(H^n(X))$ that maps $[F(x)]$ to $F([x])$ for every generalised element $x$ of $X^n$
   with $dx=0$. It is natural in $X$.
2. The functor $F$ maps acyclic complexes to acyclic complexes and quasi-isomorphisms to
   quasi-isomorphisms.
3. Suppose that $F$ is faithful. A complex $X$ in $\mathcal A$ is acyclic if and only if $F(X)$ is
   acyclic, and a morphism $f$ of complexes in $\mathcal A$ is a quasi-isomorphism if and only if
   $F(f)$ is one.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-exact-functors-and-homology`(1) for the short complex
$X^{n-1}\to X^n\to X^{n+1}$.

(2) By (1) the objects $H^n(F(X))$ and the morphisms $H^n(F(f))$ are isomorphic to $F(H^n(X))$ and
$F(H^n(f))$, and $F$ preserves zero objects and isomorphisms.

(3) By {prf:ref}`thm-exact-functors-and-homology`(2) the complex $X$ is exact in each degree if and
only if $F(X)$ is, and $H^n(f)$ is an isomorphism if and only if $F(H^n(f))$ is one.
:::

## Complexes with one non-zero object

:::{prf:definition} Complexes concentrated in one degree
:label: def-complex-in-one-degree

Let $A$ be an object of $\mathcal A$ and $n$ an integer. We write $A[-n]$ for the complex with the
object $A$ in degree $n$ and with zero objects in all other degrees. A morphism $u\colon A\to B$
gives a morphism of complexes $u[-n]\colon A[-n]\to B[-n]$.
:::

:::{prf:proposition} Morphisms from and to complexes in one degree
:label: prop-complexes-in-one-degree

Let $A$ be an object of $\mathcal A$, let $n$ be an integer, and let $X$ be a complex in
$\mathcal A$.

1. We have $H^n(A[-n])=A$ and $H^m(A[-n])=0$ for $m\ne n$. The functor $A\mapsto A[-n]$ from
   $\mathcal A$ to $\mathrm C(\mathcal A)$ is exact and fully faithful.
2. The map $f\mapsto f^n$ is a bijection from the morphisms $A[-n]\to X$ onto the morphisms
   $u\colon A\to X^n$ with $d^nu=0$, and it is a bijection from the morphisms $X\to A[-n]$ onto the
   morphisms $v\colon X^n\to A$ with $vd^{n-1}=0$.
3. Let $X^m=0$ for all $m<0$, and let $u\colon A\to X^0$ satisfy $d^0u=0$. The morphism of complexes
   $A[0]\to X$ defined by $u$ is a quasi-isomorphism if and only if the sequence

   $$
   0\to A\xrightarrow{\;u\;}X^0\xrightarrow{\;d^0\;}X^1\xrightarrow{\;d^1\;}X^2\to\cdots
   $$

   is exact. Dually, let $X^m=0$ for all $m>0$, and let $v\colon X^0\to A$ satisfy $vd^{-1}=0$. The
   morphism of complexes $X\to A[0]$ defined by $v$ is a quasi-isomorphism if and only if the sequence
   $\cdots\to X^{-2}\to X^{-1}\to X^0\xrightarrow{v}A\to0$ is exact.
:::

:::{prf:proof}
(1) The homology of $0\to A\to0$ is $A$. By (2) a morphism $A[-n]\to B[-n]$ is the same thing as a
morphism $A\to B$, and the exactness follows from {prf:ref}`thm-abelian-category-of-complexes`.

(2) A morphism $f\colon A[-n]\to X$ is determined by $f^n$, since the other components start at zero
objects. The only condition on $f^n$ that is not automatic is the one for the square that ends at
$X^{n+1}$, and it says that $d^nf^n=0$. The second assertion is dual to the first one.

(3) Since $X^{-1}=0$, we have $H^0(X)=\ker d^0$. The morphism $A\to\ker d^0$ induced by $u$ is an
isomorphism if and only if $u$ is a kernel of $d^0$, which means that $0\to A\to X^0\to X^1$ is
exact. For $m>0$ the condition is that $H^m(X)=0$, which means that $X^{m-1}\to X^m\to X^{m+1}$ is
exact. In negative degrees both complexes are zero. The second assertion follows from the first one
by {prf:ref}`prop-opposite-complexes`.
:::

A complex $X$ as in the first part of (3), with the quasi-isomorphism $A[0]\to X$, is called a
*right resolution* of $A$. A complex $X$ as in the second part, with the quasi-isomorphism
$X\to A[0]$, is a *left resolution* of $A$. The projective resolutions of
{prf:ref}`def-projective-resolution` are left resolutions of modules.

## The long exact cohomology sequence

:::{prf:theorem} Long exact cohomology sequence
:label: thm-long-exact-cohomology-sequence

Let $0\to X'\xrightarrow{f}X\xrightarrow{g}X''\to0$ be an exact sequence of complexes in
$\mathcal A$.

1. For every $n$ there is a unique morphism $\delta^n\colon H^n(X'')\to H^{n+1}(X')$ with the following
   property. If $x''$, $x$, and $x'$ are generalised elements of $X''^n$, $X^n$, and $X'^{n+1}$ over
   the same object with

   $$
   dx''=0,\qquad gx=x'',\qquad fx'=dx,
   $$

   then $dx'=0$ and $\delta^n[x'']=[x']$. For every $x''$ with $dx''=0$ such $x$ and $x'$ exist after a
   refinement.
2. The sequence of the morphisms $H^n(f)$, $H^n(g)$, and $\delta^n$,

   $$
   \cdots\to H^n(X')\to H^n(X)\to H^n(X'')\xrightarrow{\;\delta^n\;}H^{n+1}(X')\to H^{n+1}(X)\to\cdots,
   $$

   is exact.
3. Let $0\to Y'\to Y\to Y''\to0$ be a second exact sequence of complexes in $\mathcal A$, and let
   $\varphi'\colon X'\to Y'$, $\varphi\colon X\to Y$, and $\varphi''\colon X''\to Y''$ be morphisms of
   complexes that commute with the morphisms of the two sequences. Then
   $\delta^nH^n(\varphi'')=H^{n+1}(\varphi')\delta^n$ for every $n$.
:::

:::{prf:proof}
We apply {prf:ref}`thm-snake-lemma` twice. For every $m$ the rows $0\to X'^m\to X^m\to X''^m\to0$
and $0\to X'^{m+1}\to X^{m+1}\to X''^{m+1}\to0$ are exact and form with the differentials a snake
diagram. So

$$
\begin{gathered}
0\to Z^m(X')\to Z^m(X)\to Z^m(X''),\\
Q^{m+1}(X')\to Q^{m+1}(X)\to Q^{m+1}(X'')\to0
\end{gathered}
$$

are exact. The first sequence for $m=n+1$ and the second one for $m=n-1$ are the rows of a
commutative diagram

$$
\begin{array}{ccccccccc}
&&Q^n(X')&\to&Q^n(X)&\to&Q^n(X'')&\to&0\\
&&{\scriptstyle e^n}\downarrow&&{\scriptstyle e^n}\downarrow&&{\scriptstyle e^n}\downarrow&&\\
0&\to&Z^{n+1}(X')&\to&Z^{n+1}(X)&\to&Z^{n+1}(X''),&&
\end{array}
$$

whose vertical morphisms have the kernels $H^n$ and the cokernels $H^{n+1}$, by
{prf:ref}`prop-cohomology-functors`(3). Let $\delta^n$ be its connecting morphism.

(1) Let $x''$, $x$, and $x'$ be as in the statement. We have $fdx'=dfx'=ddx=0$, so $dx'=0$. The
class $[x'']$ corresponds to the class of $x''$ in $Q^n(X'')$, and this is the image of the class
$b$ of $x$ in $Q^n(X)$. The morphism $e^n$ maps $b$ to $dx=fx'$. So {prf:ref}`thm-snake-lemma`(1)
gives $\delta^n[x'']=[x']$. For a given $x''$ there is $x$ after a refinement, because $g$ is an
epimorphism in each degree. Then $gdx=dx''=0$, so $dx=fx'$ for some $x'$. By
{prf:ref}`prop-homology-classes`(1) this determines $\delta^n$.

(2) The exactness at $H^n(X)$, at $H^n(X'')$, and at $H^{n+1}(X')$ is part (2) of
{prf:ref}`thm-snake-lemma` for this diagram.

(3) The morphisms $\varphi'$, $\varphi$, and $\varphi''$ induce a morphism of snake diagrams, so
{prf:ref}`prop-naturality-of-the-snake-lemma`(1) applies.
:::

:::{prf:theorem} Two out of three for complexes
:label: thm-two-out-of-three-for-complexes

Let $0\to X'\xrightarrow{f}X\xrightarrow{g}X''\to0$ be an exact sequence of complexes in
$\mathcal A$.

1. If two of the complexes $X'$, $X$, and $X''$ are acyclic, then so is the third.
2. The morphism $f$ is a quasi-isomorphism if and only if $X''$ is acyclic, and $g$ is a
   quasi-isomorphism if and only if $X'$ is acyclic.
3. In the situation of {prf:ref}`thm-long-exact-cohomology-sequence`(3), if two of the morphisms
   $\varphi'$, $\varphi$, and $\varphi''$ are quasi-isomorphisms, then so is the third.
:::

:::{prf:proof}
(1) In the long exact sequence each object is between two objects of the other two complexes.

(2) If $X''$ is acyclic, the sequence $0\to H^n(X')\to H^n(X)\to0$ is exact for every $n$. If $f$ is
a quasi-isomorphism, then $H^n(g)=0$ and $\delta^n=0$, because the neighbouring morphisms $H^n(f)$
and $H^{n+1}(f)$ are an epimorphism and a monomorphism. So the exactness at $H^n(X'')$ gives
$H^n(X'')=0$. The assertion on $g$ is proved in the same way.

(3) The three morphisms induce a morphism between the two long exact sequences, by
{prf:ref}`thm-long-exact-cohomology-sequence`(3). Every object of the third kind has two neighbours
on each side that belong to the other two kinds, so the assertion follows from
{prf:ref}`thm-five-lemma`(3).
:::

## The Euler–Poincaré formula

:::{prf:theorem} Euler–Poincaré formula
:label: thm-euler-poincare-formula

Let $G$ be an abelian group, and let $\lambda$ be a map that assigns an element $\lambda(A)\in G$ to
every object $A$ of $\mathcal A$, with $\lambda(B)=\lambda(A)+\lambda(C)$ for every short exact
sequence $0\to A\to B\to C\to0$. Let $X$ be a complex in $\mathcal A$ with $X^n=0$ for all but
finitely many $n$. Then

$$
\sum_{n\in\mathbb Z}(-1)^n\lambda(X^n)=\sum_{n\in\mathbb Z}(-1)^n\lambda(H^n(X)).
$$
:::

:::{prf:proof}
The short exact sequence of zero objects gives $\lambda(0)=0$. So both sums have only finitely many
non-zero terms. Let $B^n$ be the image of $d^{n-1}$. The sequences

$$
\begin{gathered}
0\to Z^n(X)\to X^n\to B^{n+1}\to0,\\
0\to B^n\to Z^n(X)\to H^n(X)\to0
\end{gathered}
$$

are exact. Hence $\lambda(X^n)=\lambda(H^n(X))+\lambda(B^n)+\lambda(B^{n+1})$. In the alternating
sum over $n$ the terms $\lambda(B^n)$ occur twice, with opposite signs.
:::

For example, let $\mathcal A$ be the category of finite-dimensional vector spaces over a field, and
let $\lambda$ be the dimension. The formula says that the alternating sum $\sum_n(-1)^n\dim X^n$,
the *Euler characteristic* of $X$, depends only on the cohomology of $X$. For the category of finite
abelian groups one can take the logarithm of the order for $\lambda$. If $X$ is acyclic, both sides
are zero.

:::{prf:example} Two-term complexes and periodic complexes
:label: ex-complexes-in-abelian-categories

The complexes in these examples have at most two different non-zero differentials.

1. Let $u\colon A\to B$ be a morphism of $\mathcal A$, and let $X$ be the complex with $X^0=A$,
   $X^1=B$, $d^0=u$, and zero objects in the other degrees. Then $H^0(X)=\ker u$ and
   $H^1(X)=\operatorname{coker}u$. The identities of $A$ and $B$ give an exact sequence
   $0\to B[-1]\to X\to A[0]\to0$ of complexes. Its connecting morphism $\delta^0\colon A\to B$ is $u$:
   for $x''=1_A$ we can take $x=1_A$ and $x'=u$.
2. Let $\varphi,\psi\colon A\to A$ be morphisms with $\varphi\psi=\psi\varphi=0$. There is a complex
   $X$ with $X^n=A$ for all $n$ and with the differentials $d^n=\varphi$ for even $n$ and $d^n=\psi$
   for odd $n$. Its cohomology is the homology of $A\xrightarrow{\psi}A\xrightarrow{\varphi}A$ in even
   degrees and that of $A\xrightarrow{\varphi}A\xrightarrow{\psi}A$ in odd degrees. For example, let
   $A=\mathbb Z/8$. The multiplications by $2$ and $4$ give an acyclic complex, and for
   $\varphi=\psi=4$ the cohomology is isomorphic to $\mathbb Z/2$ in every degree.
3. Let $X^n=A$ for $n\le0$ and $X^n=0$ for $n>0$, with $d^{-1}=0$, $d^{-2}=1$, $d^{-3}=0$, and so on.
   Then $H^0(X)=A$, and $H^n(X)=0$ for $n\ne0$. So the identity of $X^0$ defines a quasi-isomorphism
   $X\to A[0]$ ({prf:ref}`prop-complexes-in-one-degree`).
:::

% history

According to Weibel, the concept of an exact sequence first appeared in an abstract of Hurewicz from
1941, on the long exact cohomology sequence of a closed subset, and Kelley and Pitcher introduced
the name in 1947 (pp. 803 and 813 of {cite}`Weibel1999`). They constructed the connecting map for a
complex and a subcomplex, and proved that the long homology sequence is exact. Cartan and Eilenberg
derive the long exact sequence for modules with a differential from the exact sequence of the
kernels and cokernels, applied to cycles and their dual objects (Chapter IV, Theorem 1.1 of
{cite}`CartanEilenberg1956`). Buchsbaum proved it by the same argument in his exact categories,
which are the abelian categories without the requirement that direct sums exist (p. 815 of
{cite}`Weibel1999`; Part II, Theorem 1.2 of {cite}`Buchsbaum1955`). The proof on this page is also
the one of Kashiwara and Schapira (Theorems 12.2.4 and 12.3.3 of {cite}`KashiwaraSchapira2006`),
whose notation for complexes is used here. For a contravariant functor they multiply the
differential in degree $n$ by $(-1)^n$ (Definition 11.3.12 of {cite}`KashiwaraSchapira2006`). The
complexes $X^{\mathrm{op}}$ on this page have no signs.

That the complexes in an abelian category form an abelian category is proved in the book of Weibel
(Theorem 1.2.3 of {cite}`Weibel1994`) and stated in the Stacks Project (Tag 0114 of
{cite}`StacksProject`). The description of a resolution as a quasi-isomorphism from an object,
regarded as a complex, is part of the definition of an injective resolution in the Stacks Project
(Tag 013I of {cite}`StacksProject`). {prf:ref}`thm-exact-functors-and-complexes` goes back to Cartan
and Eilenberg, who treat functors of several variables on modules with a differential (Chapter IV,
Section 7, Theorem 7.2 of {cite}`CartanEilenberg1956`). The first part of
{prf:ref}`thm-two-out-of-three-for-complexes` is an exercise of Weibel (Exercise 1.3.1 of
{cite}`Weibel1994`). The Euler–Poincaré formula is stated by Weibel for the class of a bounded
complex in the Grothendieck group of an abelian category (Chapter II, Proposition 6.6 of
{cite}`Weibel2013`).

% formalisation-note

In Mathlib complexes are defined in the file `Mathlib/Algebra/Homology/HomologicalComplex.lean`, by
Johan Commelin and Kim Morrison. The degrees belong to any type with a *complex shape*, a relation
that says between which degrees the differentials go, so that cochain complexes, chain complexes,
and complexes indexed by the natural numbers are special cases. The cohomology is defined in
`Mathlib/Algebra/Homology/ShortComplex/HomologicalComplex.lean`, and quasi-isomorphisms in
`Mathlib/Algebra/Homology/QuasiIso.lean`, by Kim Morrison and Joël Riou. The abelian category of
complexes, the long exact sequence, and its consequences are in the files
`HomologicalComplexAbelian.lean`, `HomologySequence.lean`, and `HomologySequenceLemmas.lean` of the
directory `Mathlib/Algebra/Homology`, by Joël Riou. The Euler characteristic of a complex is defined
in `Mathlib/Algebra/Homology/EulerCharacteristic.lean`, by Jesse Alama. Tau Ceti proves the
Euler–Poincaré formula and the cases of {prf:ref}`thm-two-out-of-three-for-complexes` that are not
in Mathlib. The complexes in the last two parts of {prf:ref}`ex-complexes-in-abelian-categories` are
in `Mathlib/Algebra/Homology/AlternatingConst.lean`, by Andrew Yang, for degrees that are natural
numbers.
