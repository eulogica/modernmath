(sec-short-complexes)=
# Short complexes and their homology

A short complex in an abelian category is a pair of composable morphisms whose composite is zero,
and its homology is an object that measures how far the pair is from being exact. For example, the
short complex $\mathbb Z\to\mathbb Z\to0$ whose first map is the multiplication by $5$ has the
homology $\mathbb Z/5$. For modules the homology is the kernel of the second map modulo the image of
the first.

This page contains the following statements.

- {prf:ref}`def-short-complex` and {prf:ref}`def-homology-of-a-short-complex` introduce short
  complexes and their homology, and {prf:ref}`thm-two-descriptions-of-homology` shows that the
  homology is a quotient of the cycles and also a subobject of the cokernel of the first morphism.
- {prf:ref}`def-generalised-element`, {prf:ref}`prop-generalised-elements`, and
  {prf:ref}`prop-homology-classes` replace the elements of a module by morphisms into an object, so
  that arguments with elements remain possible in every abelian category.
- {prf:ref}`prop-homology-of-short-complexes-functor` and {prf:ref}`prop-epi-iso-mono-homology`
  describe the maps between homology objects, and {prf:ref}`thm-exact-functors-and-homology` shows
  that exact functors preserve homology.
- {prf:ref}`def-splitting` and {prf:ref}`thm-splittings` treat split short complexes.
- {prf:ref}`ex-short-complexes` describes short complexes of modules and of sheaves.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`). The kernel of a
morphism $g$ is written $\ker g$ and its cokernel $\operatorname{coker}g$. They are objects with a
morphism from $\ker g$ to the source of $g$ and a morphism from the target of $g$ to
$\operatorname{coker}g$. A statement about $\mathcal A$ also holds in the opposite category
$\mathcal A^{\mathrm{op}}$, which is abelian ({prf:ref}`thm-abelian-properties`). This gives the
*dual* statement, in which the arrows are reversed.

## Short complexes and generalised elements

:::{prf:definition} Short complexes
:label: def-short-complex

A *short complex* $S$ in $\mathcal A$ consists of objects $X_1,X_2,X_3$ and morphisms

$$
X_1\xrightarrow{\;f\;}X_2\xrightarrow{\;g\;}X_3
$$

with $gf=0$. A *morphism* $\varphi\colon S\to S'$ to a short complex
$X_1'\xrightarrow{f'}X_2'\xrightarrow{g'}X_3'$ consists of morphisms $\varphi_i\colon X_i\to X_i'$
for $i=1,2,3$ with $\varphi_2f=f'\varphi_1$ and $\varphi_3g=g'\varphi_2$. With the composition and
the addition of the components, the short complexes in $\mathcal A$ form an additive category. The
*opposite* of $S$ is the short complex $S^{\mathrm{op}}$ in $\mathcal A^{\mathrm{op}}$ formed by
$X_3\xrightarrow{g}X_2\xrightarrow{f}X_1$.

The short complex $S$ is *exact* if the image of $f$ is the kernel of $g$, as in
{prf:ref}`def-exact-sequence`. It is *short exact* if moreover $f$ is a monomorphism and $g$ is an
epimorphism.
:::

An element $x$ of an $R$-module $X$ is the same thing as a homomorphism $R\to X$. In a general
abelian category no single object plays the role of $R$. For this reason we use the morphisms from
all objects.

:::{prf:definition} Generalised elements and refinements
:label: def-generalised-element

Let $X$ be an object of $\mathcal A$. A *generalised element* of $X$, defined over an object $T$, is
a morphism $x\colon T\to X$. A morphism $f\colon X\to Y$ maps it to the generalised element $fx$ of
$Y$. If $q\colon T'\to T$ is an epimorphism, then the generalised element $xq$ over $T'$ is called a
*refinement* of $x$. Let $p\colon X\to\operatorname{coker}f'$ be the cokernel of a morphism
$f'\colon X'\to X$. The generalised element $px$ of $\operatorname{coker}f'$ is called the *class*
of $x$ and is written $[x]$.
:::

A generalised element is zero if and only if one of its refinements is zero.

:::{prf:proposition} Exactness on generalised elements
:label: prop-generalised-elements

1. A morphism $f\colon X\to Y$ of $\mathcal A$ is a monomorphism if and only if the only generalised
   element $x$ of $X$ with $fx=0$ over any object is $x=0$.
2. A morphism $f\colon X\to Y$ of $\mathcal A$ is an epimorphism if and only if for every generalised
   element $y\colon T\to Y$ there are an epimorphism $q\colon T'\to T$ and a generalised element
   $x\colon T'\to X$ with $yq=fx$.
3. A short complex $X_1\xrightarrow{f}X_2\xrightarrow{g}X_3$ in $\mathcal A$ is exact if and only if
   for every generalised element $x_2\colon T\to X_2$ with $gx_2=0$ there are an epimorphism
   $q\colon T'\to T$ and a generalised element $x_1\colon T'\to X_1$ with $x_2q=fx_1$.
:::

:::{prf:proof}
(1) If $fx=fx'$, then $f(x-x')=0$. So the condition says that $f$ can be cancelled on the left.

(2) Let $f$ be an epimorphism, and let $q\colon T'\to T$ and $x\colon T'\to X$ be the pullback of
$f$ and $y$. In an abelian category the pullback of an epimorphism is an epimorphism, by the dual of
{prf:ref}`thm-abelian-properties`(5). So $q$ is an epimorphism, and $yq=fx$. Conversely, the
condition for $T=Y$ and $y=1_Y$ gives an epimorphism $q=fx$. If $hf=h'f$, then $hq=h'q$, and hence
$h=h'$.

(3) Let $i\colon Z\to X_2$ be the kernel of $g$, and let $f_0\colon X_1\to Z$ be the morphism with
$if_0=f$. The image of $f$ is contained in $Z$, and $f_0$ is the composite of the epimorphism
$X_1\to\operatorname{im}f$ and the monomorphism $\operatorname{im}f\to Z$. Hence $f_0$ is an
epimorphism if and only if $\operatorname{im}f\to Z$ is one, which means that
$\operatorname{im}f\to Z$ is an isomorphism, by {prf:ref}`thm-abelian-properties`(3). So the short
complex is exact if and only if $f_0$ is an epimorphism. The generalised elements $x_2$ with
$gx_2=0$ are those of the form $iz$ with a unique generalised element $z$ of $Z$, and $x_2q=fx_1$
means $zq=f_0x_1$. So the assertion is part (2) for $f_0$.
:::

Finitely many refinements can be made one after the other, since composites of epimorphisms are
epimorphisms. So a proof that chooses preimages of elements of modules finitely often becomes a
proof for every abelian category, if each choice is made after a refinement.

## Homology

:::{prf:definition} Cycles and opcycles
:label: def-cycles-and-opcycles

Let $S$ be a short complex $X_1\xrightarrow{f}X_2\xrightarrow{g}X_3$ in $\mathcal A$. The object of
*cycles* $Z(S)$ of $S$ is the kernel of $g$, and the object of *opcycles* $Q(S)$ is the cokernel of
$f$, with the canonical morphisms

$$
i\colon Z(S)=\ker g\to X_2\qquad\text{and}\qquad p\colon X_2\to Q(S)=\operatorname{coker}f.
$$

Since $gf=0$, there are unique morphisms

$$
f_0\colon X_1\to Z(S)\qquad\text{and}\qquad g_0\colon Q(S)\to X_3
$$

with $if_0=f$ and $g_0p=g$.
:::

:::{prf:theorem} Two descriptions of homology
:label: thm-two-descriptions-of-homology

Let $S$ be a short complex in $\mathcal A$, with the notation of {prf:ref}`def-cycles-and-opcycles`.
Let $\pi\colon Z(S)\to\operatorname{coker}f_0$ and $\iota\colon\ker g_0\to Q(S)$ be the canonical
morphisms. There is a unique morphism

$$
c\colon\operatorname{coker}f_0\to\ker g_0\qquad\text{with}\qquad\iota c\pi=pi,
$$

and $c$ is an isomorphism.
:::

:::{prf:proof}
We have $pif_0=pf=0$, so there is a unique $u\colon\operatorname{coker}f_0\to Q(S)$ with $u\pi=pi$.
Moreover $g_0u\pi=g_0pi=gi=0$, and $\pi$ is an epimorphism, so $g_0u=0$. Hence there is a unique $c$
with $\iota c=u$. Since $\pi$ is an epimorphism and $\iota$ is a monomorphism, $c$ is the only
morphism with $\iota c\pi=pi$.

We show that $c$ is a monomorphism. Let $a\colon T\to\operatorname{coker}f_0$ satisfy $ca=0$. By
{prf:ref}`prop-generalised-elements`(2) there are an epimorphism $q\colon T'\to T$ and
$z\colon T'\to Z(S)$ with $aq=\pi z$. Then $piz=\iota c\pi z=\iota caq=0$. The kernel of $p$ is the
image of $f$, so the short complex formed by $f$ and $p$ is exact, and by
{prf:ref}`prop-generalised-elements`(3) there are an epimorphism $q'\colon T''\to T'$ and
$x\colon T''\to X_1$ with $izq'=fx=if_0x$. Since $i$ is a monomorphism, $zq'=f_0x$, and so
$aqq'=\pi f_0x=0$. As $qq'$ is an epimorphism, $a=0$.

In the opposite category the objects $Z(S)$ and $Q(S)$, the morphisms $f_0$ and $g_0$, and the
morphisms $\pi$ and $\iota$ exchange their roles, and $c$ is the morphism for $S^{\mathrm{op}}$. So
$c$ is also an epimorphism, and hence an isomorphism by {prf:ref}`thm-abelian-properties`(3).
:::

:::{prf:definition} Homology of a short complex
:label: def-homology-of-a-short-complex

Let $S$ be a short complex in $\mathcal A$. The *homology* of $S$ is the object
$H(S)=\operatorname{coker}f_0$ with the epimorphism $\pi\colon Z(S)\to H(S)$ and with the
monomorphism $\iota\colon H(S)\to Q(S)$ that {prf:ref}`thm-two-descriptions-of-homology` gives by
the identification of $\operatorname{coker}f_0$ with $\ker g_0$ along $c$. So

$$
X_1\xrightarrow{f_0}Z(S)\xrightarrow{\;\pi\;}H(S)\to0\qquad\text{and}\qquad0\to H(S)\xrightarrow{\;\iota\;}Q(S)\xrightarrow{g_0}X_3
$$

are exact, and $\iota\pi=pi$. Let $x\colon T\to X_2$ be a generalised element with $gx=0$, and let
$z\colon T\to Z(S)$ be the morphism with $iz=x$. The class $\pi z$ of $z$ in $H(S)$ is also called
the *class* of $x$ in $H(S)$ and is written $[x]$.
:::

The factorisation $pi=\iota\pi$ shows that $H(S)$ is the image of the morphism
$pi\colon Z(S)\to Q(S)$.

:::{prf:proposition} Classes in the homology
:label: prop-homology-classes

Let $S$ be a short complex $X_1\xrightarrow{f}X_2\xrightarrow{g}X_3$ in $\mathcal A$.

1. For every generalised element $h\colon T\to H(S)$ there are an epimorphism $q\colon T'\to T$ and a
   generalised element $x\colon T'\to X_2$ with $gx=0$ and $hq=[x]$.
2. Let $x,y\colon T\to X_2$ be generalised elements with $gx=gy=0$. Then $[x+y]=[x]+[y]$. Moreover
   $[x]=[y]$ if and only if there are an epimorphism $q\colon T'\to T$ and a generalised element
   $w\colon T'\to X_1$ with $xq=yq+fw$.
:::

:::{prf:proof}
Part (1) is {prf:ref}`prop-generalised-elements`(2) for the epimorphism $\pi$.

The first assertion of (2) holds because the composition is bilinear. For the second one we may
replace $x$ by $x-y$ and $y$ by $0$. The short complex
$X_1\xrightarrow{f_0}Z(S)\xrightarrow{\pi}H(S)$ is exact. So, by
{prf:ref}`prop-generalised-elements`(3), the class of $x=iz$ is zero if and only if $zq=f_0w$ for an
epimorphism $q$ and a generalised element $w$ of $X_1$. Since $i$ is a monomorphism, this equation
means $xq=fw$.
:::

:::{prf:proposition} Homology as a functor
:label: prop-homology-of-short-complexes-functor

The homology of short complexes in $\mathcal A$ has the following properties.

1. A morphism $\varphi\colon S\to S'$ of short complexes in $\mathcal A$ induces a unique morphism
   $H(\varphi)\colon H(S)\to H(S')$ with $H(\varphi)[x]=[\varphi_2x]$ for every generalised element $x$
   of $X_2$ with $gx=0$. In this way $H$ is an additive functor from the short complexes in
   $\mathcal A$ to $\mathcal A$.
2. A short complex $S$ is exact if and only if $H(S)=0$, and if and only if the morphism
   $pi\colon Z(S)\to Q(S)$ is zero.
3. The homology of $S^{\mathrm{op}}$ is the object $H(S)$ of $\mathcal A^{\mathrm{op}}$, and the
   morphisms $\pi$ and $\iota$ exchange their roles. In particular $S$ is exact if and only if
   $S^{\mathrm{op}}$ is exact.
:::

:::{prf:proof}
(1) Since $g'\varphi_2i=\varphi_3gi=0$, there is a unique $\varphi_Z\colon Z(S)\to Z(S')$ with
$i'\varphi_Z=\varphi_2i$. We have $i'\varphi_Zf_0=\varphi_2f=f'\varphi_1=i'f_0'\varphi_1$, so
$\varphi_Zf_0=f_0'\varphi_1$ and $\pi'\varphi_Zf_0=0$. Hence there is a unique morphism $H(\varphi)$
with $H(\varphi)\pi=\pi'\varphi_Z$. This equation says that $H(\varphi)[i]=[\varphi_2i]$, and by
composition it gives $H(\varphi)[x]=[\varphi_2x]$ for all $x$. The uniqueness shows that $H$
respects identities, composites, and sums.

(2) By the proof of {prf:ref}`prop-generalised-elements`(3) the short complex $S$ is exact if and
only if $f_0$ is an epimorphism. This means that its cokernel $H(S)$ is zero. Since $\pi$ is an
epimorphism and $\iota$ is a monomorphism, $\iota\pi=pi$ is zero if and only if $\pi=0$, which means
that $H(S)=0$.

(3) The first assertion follows from the symmetry of {prf:ref}`thm-two-descriptions-of-homology`,
and the second one follows from it by (2).
:::

By the symmetry in (3), $H(\varphi)$ is also the unique morphism with
$\iota'H(\varphi)=\varphi_Q\iota$, where $\varphi_Q\colon Q(S)\to Q(S')$ is induced by $\varphi_2$.

:::{prf:proposition} A criterion for isomorphisms on homology
:label: prop-epi-iso-mono-homology

Let $\varphi\colon S\to S'$ be a morphism of short complexes in $\mathcal A$.

1. The morphism $H(\varphi)$ is a monomorphism if and only if for all generalised elements
   $x\colon T\to X_2$ and $y\colon T\to X_1'$ with $gx=0$ and $\varphi_2x=f'y$ there are an epimorphism
   $q\colon T'\to T$ and $w\colon T'\to X_1$ with $xq=fw$.
2. The morphism $H(\varphi)$ is an epimorphism if and only if for every generalised element
   $x'\colon T\to X_2'$ with $g'x'=0$ there are an epimorphism $q\colon T'\to T$ and generalised
   elements $x\colon T'\to X_2$ and $y\colon T'\to X_1'$ with $gx=0$ and $x'q=\varphi_2x+f'y$.
3. If $\varphi_1$ is an epimorphism, $\varphi_2$ an isomorphism, and $\varphi_3$ a monomorphism, then
   $H(\varphi)$ is an isomorphism. In particular $S$ is exact if and only if $S'$ is exact.
:::

:::{prf:proof}
(1) Suppose that $H(\varphi)$ is a monomorphism, and let $x$ and $y$ be as in the condition. Then
$H(\varphi)[x]=[f'y]=0$, so $[x]=0$, and {prf:ref}`prop-homology-classes`(2) gives $q$ and $w$.
Conversely, suppose that the condition holds, and let $h\colon T\to H(S)$ satisfy $H(\varphi)h=0$.
By {prf:ref}`prop-homology-classes`, after a refinement $h=[x]$ with $gx=0$, and after a second one
$\varphi_2x=f'y$. So a third refinement of $h$ is $[fw]=0$, and $h=0$.

(2) By {prf:ref}`prop-generalised-elements`(2) and {prf:ref}`prop-homology-classes`(1) the morphism
$H(\varphi)$ is an epimorphism if and only if for every $x'$ with $g'x'=0$ a refinement of $[x']$
has the form $[\varphi_2x]$ with $gx=0$. By {prf:ref}`prop-homology-classes`(2) this is the
condition in (2).

(3) We verify the two conditions. Let $x$ and $y$ be as in (1). There are an epimorphism $q$ and
$w\colon T'\to X_1$ with $yq=\varphi_1w$. Then $\varphi_2xq=f'\varphi_1w=\varphi_2fw$, and hence
$xq=fw$. Let $x'$ be as in (2), and put $x=\varphi_2^{-1}x'$. Then $\varphi_3gx=g'x'=0$, so $gx=0$,
and $x'=\varphi_2x$. So $H(\varphi)$ is an isomorphism by {prf:ref}`thm-abelian-properties`(3), and
the last assertion follows from {prf:ref}`prop-homology-of-short-complexes-functor`(2).
:::

## Exact functors

Let $F\colon\mathcal A\to\mathcal B$ be an additive functor between abelian categories. It maps zero
morphisms to zero morphisms, so it maps a short complex $S$ to a short complex $F(S)$, formed by
$F(f)$ and $F(g)$.

:::{prf:theorem} Exact functors and homology
:label: thm-exact-functors-and-homology

Let $F\colon\mathcal A\to\mathcal B$ be an exact functor between abelian categories, and let $S$ be
a short complex in $\mathcal A$.

1. There is a unique isomorphism $H(F(S))\to F(H(S))$ that maps $[F(x)]$ to $F([x])$ for every
   generalised element $x$ of $X_2$ with $gx=0$. It is natural in $S$.
2. Suppose that $F$ is faithful. Then $S$ is exact if and only if $F(S)$ is exact. A morphism $h$ of
   $\mathcal A$ is a monomorphism, an epimorphism, or an isomorphism if and only if $F(h)$ has the same
   property.
:::

:::{prf:proof}
(1) An exact functor preserves kernels and cokernels, since it preserves finite limits and finite
colimits ({prf:ref}`def-exact-functor-abelian`). So $F(i)$ is a kernel of $F(g)$, the morphism
$F(f_0)$ is the one that $F(f)$ induces into this kernel, and $F(\pi)$ is a cokernel of $F(f_0)$.
Hence $F(H(S))$ with the morphism $F(\pi)$ is a homology object of $F(S)$. The isomorphism between
two cokernels of the same morphism is the one that maps the class of $F(i)$ to $F(\pi)$. This
determines it, and it implies the formula for all $x$ and the naturality.

(2) By the first part $F(p)F(i)$ is the morphism from the cycles to the opcycles of $F(S)$. By
{prf:ref}`prop-homology-of-short-complexes-functor`(2) the short complex $S$ is exact if and only if
$pi=0$, and $F(S)$ is exact if and only if $F(pi)=0$. These conditions are equivalent, as $F$ is
faithful. A morphism $h\colon X\to Y$ is a monomorphism if and only if the short complex
$0\to X\xrightarrow{h}Y$ is exact, and an epimorphism if and only if $X\xrightarrow{h}Y\to0$ is
exact. It is an isomorphism if and only if it is both, by {prf:ref}`thm-abelian-properties`(3).
:::

## Splittings

:::{prf:definition} Splittings
:label: def-splitting

A *splitting* of a short complex $X_1\xrightarrow{f}X_2\xrightarrow{g}X_3$ in $\mathcal A$ is a pair
of morphisms $r\colon X_2\to X_1$ and $s\colon X_3\to X_2$ with

$$
rf=1_{X_1},\qquad gs=1_{X_3},\qquad fr+sg=1_{X_2}.
$$

The short complex is *split* if it has a splitting.
:::

:::{prf:theorem} Properties of splittings
:label: thm-splittings

Let $S$ be a short complex $X_1\xrightarrow{f}X_2\xrightarrow{g}X_3$ in $\mathcal A$.

1. If $(r,s)$ is a splitting of $S$, then $S$ is short exact, $rs=0$, and $X_2$ with the morphisms
   $f,s,r,g$ is a biproduct of $X_1$ and $X_3$.
2. If $(r,s)$ is a splitting of $S$ and $F\colon\mathcal A\to\mathcal B$ is an additive functor to an
   abelian category, then $(F(r),F(s))$ is a splitting of $F(S)$. In particular $F(S)$ is short exact,
   even if $F$ is not exact.
3. Let $S$ be short exact. For every $s$ with $gs=1$ there is a unique $r$ for which $(r,s)$ is a
   splitting, and for every $r$ with $rf=1$ there is a unique $s$ for which $(r,s)$ is a splitting.
4. Let $S$ be short exact. If $X_3$ is projective or $X_1$ is injective, then $S$ is split.
:::

:::{prf:proof}
(1) Since $rf=1$ and $gs=1$, the morphism $f$ is a monomorphism and $g$ is an epimorphism. If
$gx=0$, then $x=(fr+sg)x=f(rx)$, so $S$ is exact by {prf:ref}`prop-generalised-elements`(3). From
$s=(fr+sg)s=frs+s$ we obtain $frs=0$, and so $rs=0$. Together with $gf=0$ and the three equations of
{prf:ref}`def-splitting`, this is the definition of a biproduct.

(2) An additive functor preserves composites, identities, and sums. So $F(r)$ and $F(s)$ satisfy the
three equations, and part (1) applies to $F(S)$.

(3) Let $gs=1$. Then $g(1-sg)=0$. In a short exact sequence $f$ is a kernel of $g$, so there is a
unique $r$ with $fr=1-sg$. Moreover $frf=f-sgf=f$, and hence $rf=1$. The other assertion is the dual
one.

(4) If $X_3$ is projective, the epimorphism $g$, which is a cokernel by
{prf:ref}`thm-abelian-properties`(4), has a right inverse $s$, and part (3) gives a splitting. If
$X_1$ is injective, the monomorphism $f$ has a left inverse.
:::

:::{prf:example} Short complexes of modules and of sheaves
:label: ex-short-complexes

The first three examples concern modules, and the last one concerns sheaves.

1. For a short complex of modules over a ring $R$, the homology is the quotient module
   $\ker g/\operatorname{im}f$. The short complex is exact if and only if every $x_2\in X_2$ with
   $g(x_2)=0$ is $f(x_1)$ for some $x_1\in X_1$. Here refinements are not needed, because a
   homomorphism from $R$ can be lifted along every surjective homomorphism.
2. The multiplication by $4$ gives a short complex $\mathbb Z/8\to\mathbb Z/8\to\mathbb Z/8$. The
   cycles are $2\mathbb Z/8$ and the image is $4\mathbb Z/8$, so the homology is isomorphic to
   $\mathbb Z/2$.
3. The short exact sequence $0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2\to0$ of abelian groups
   is not split, since every homomorphism $\mathbb Z/2\to\mathbb Z$ is zero. The additive functor
   $\mathrm{Hom}(\mathbb Z/2,-)$ maps it to $0\to0\to0\to\mathbb Z/2\to0$, which is not exact.
4. Let $X=\mathbb C\setminus\{0\}$, and let $\mathcal O$ and $\mathcal O^*$ be the sheaves of the
   holomorphic functions and of the holomorphic functions without zeros on open subsets of $X$, with
   the addition and the multiplication. The morphism $\exp\colon\mathcal O\to\mathcal O^*$ is an
   epimorphism of sheaves of abelian groups, because every holomorphic function without zeros has a
   logarithm near each point. The function $z$ is a global section of $\mathcal O^*$ that is not of the
   form $\exp(u)$ with a global section $u$ of $\mathcal O$. A preimage of $z$ exists only on the
   members of an open cover of $X$. This is why {prf:ref}`prop-generalised-elements` needs refinements.
:::

In the last example a section of a sheaf $\mathcal F$ on an open set $U$ is the same thing as a
generalised element $\mathbb Z_U\to\mathcal F$, where $\mathbb Z_U$ is the sheaf associated with the
presheaf that is $\mathbb Z$ on the non-empty open subsets of $U$ and $0$ on the other open sets. If
the sets $U_j$ cover $U$, then the morphism $\bigoplus_j\mathbb Z_{U_j}\to\mathbb Z_U$ is an
epimorphism, and composing with it restricts the section to the sets $U_j$.

% history

Cartan and Eilenberg took care to keep their treatment of homology self-dual. Besides the cycles,
the kernel of the differential $d$ of a module, they introduced a dual object, the cokernel of $d$,
and showed that the homology is equally well a submodule of this cokernel (Introduction to Chapter
IV, p. 53 of {cite}`CartanEilenberg1956`). Buchsbaum gave the same treatment for objects with a
differential in his exact categories, which are the abelian categories without the requirement that
direct sums exist (p. 815 of {cite}`Weibel1999`). He noted that the definition of the homology is
its own dual (Part II, Section 1, pp. 13–14 of {cite}`Buchsbaum1955`). Kashiwara and Schapira define
the cohomology of a complex $X'\to X\to X''$ as any one of the isomorphic objects of
{prf:ref}`thm-two-descriptions-of-homology` (Definition 8.3.8 of {cite}`KashiwaraSchapira2006`).
Cartan and Eilenberg also proved that an exact functor commutes with homology (Chapter IV, Section
7, Theorem 7.2 of {cite}`CartanEilenberg1956`).

Several substitutes for elements have been used in abelian categories. Borceux works with
pseudo-elements (Section 1.9 of {cite}`Borceux1994Vol2`), and the theorem of Freyd and Mitchell
({prf:ref}`thm-freyd-mitchell`) allows one to use the elements of modules. The criterion for
exactness in {prf:ref}`prop-generalised-elements`(3) is a lemma of the book of Kashiwara and
Schapira (Lemma 8.3.12 of {cite}`KashiwaraSchapira2006`), who use it to prove the five lemma and the
snake lemma, and it is also in the Stacks Project (Tag 08N5 of {cite}`StacksProject`). The name
refinement is used in Mathlib, whose documentation attributes it to unpublished notes of Bergman.

Splittings are treated by Kashiwara and Schapira (Proposition 8.3.14 of
{cite}`KashiwaraSchapira2006`) and in the Stacks Project (Tags 010F and 010G of
{cite}`StacksProject`), and the examples of modules follow these books and the book of Weibel
(Exercise 1.1.1 of {cite}`Weibel1994`).

% formalisation-note

In Mathlib short complexes are the subject of the directory `Mathlib/Algebra/Homology/ShortComplex`,
by Joël Riou. According to the file `Basic.lean` there, the notion was first introduced in the
Liquid Tensor Experiment. The files `LeftHomology.lean` and `RightHomology.lean` contain the two
descriptions of the homology, `Homology.lean` their comparison, `Exact.lean` exactness and
splittings, `PreservesHomology.lean` the functors that preserve homology, and `ExactFunctor.lean`,
which is also by Jujian Zhang, the characterisations of exact functors. The arguments with
generalised elements are in `Mathlib/CategoryTheory/Abelian/Refinements.lean`, also by Joël Riou.
Mathlib defines the homology of a short complex in any category with zero morphisms, as a pair of a
left and a right description with an isomorphism between them, and it proves that such pairs exist
in every abelian category. The links do not cover the last three parts of
{prf:ref}`ex-short-complexes`.
