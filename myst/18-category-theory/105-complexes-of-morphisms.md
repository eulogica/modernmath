(sec-complexes-of-morphisms)=
# Complexes of morphisms

The complex of morphisms between two complexes consists in degree $n$ of the families of morphisms
that raise the degree by $n$, and its cohomology in degree zero is the group of homotopy classes of
morphisms between the two complexes. For example, let $P$ be the complex of abelian groups with
$\mathbb Z$ in the degrees $-1$ and $0$ and with the multiplication by $2$ as its differential. The
complex of morphisms from $P$ to $P$ has the cohomology $\mathbb Z/2$ in the degrees $0$ and $1$ and
zero in all other degrees.

This page contains the following statements.

- {prf:ref}`def-complex-of-morphisms` introduces the complex of morphisms, and
  {prf:ref}`prop-composition-of-cochains` its composition, for which the differential satisfies the
  Leibniz rule.
- {prf:ref}`thm-cohomology-of-complexes-of-morphisms` identifies its cocycles, coboundaries, and
  cohomology with morphisms, null-homotopic morphisms, and morphisms of the homotopy category.
- {prf:ref}`prop-shifts-of-complexes-of-morphisms` and {prf:ref}`thm-cones-and-complexes-of-morphisms`
  describe the effect of shifts and cones.
- {prf:ref}`thm-homotopy-equivalences-and-complexes-of-morphisms` characterises homotopy equivalences
  by complexes of morphisms.
- {prf:ref}`prop-exactness-of-complexes-of-morphisms` and
  {prf:ref}`prop-complexes-of-morphisms-in-one-degree` treat exact sequences and complexes with one
  non-zero object.
- {prf:ref}`ex-complexes-of-morphisms` computes the complex of the first paragraph.

Throughout, $\mathcal A$ is an additive category ({prf:ref}`def-additive-category`). The notation
for complexes, shifts, homotopies, and cones is that of [](#sec-homotopy-category-of-complexes).
Complexes of abelian groups are complexes in the category of abelian groups, and for them we use
elements.

## Cochains, cocycles, and coboundaries

:::{prf:definition} Complex of morphisms
:label: def-complex-of-morphisms

Let $X$ and $Y$ be complexes in $\mathcal A$. A *cochain* of degree $n$ from $X$ to $Y$ is a family
$f=(f^k)_{k\in\mathbb Z}$ of morphisms $f^k\colon X^k\to Y^{k+n}$ of $\mathcal A$. The *complex of
morphisms* $\mathrm{Hom}^\bullet(X,Y)$ is the complex of abelian groups with

$$
\begin{gathered}
\mathrm{Hom}^n(X,Y)=\prod_{k\in\mathbb Z}\mathrm{Hom}_{\mathcal A}(X^k,Y^{k+n}),\\
df=d_Yf-(-1)^nfd_X\quad\text{for }f\in\mathrm{Hom}^n(X,Y).
\end{gathered}
$$

So $(df)^k=d_Y^{k+n}f^k-(-1)^nf^{k+1}d_X^k$. The *composite* of cochains $f\in\mathrm{Hom}^n(X,Y)$
and $g\in\mathrm{Hom}^m(Y,Z)$ is the cochain $gf\in\mathrm{Hom}^{m+n}(X,Z)$ with
$(gf)^k=g^{k+n}f^k$.
:::

The equation $d^2=0$ holds, since for $f$ of degree $n$

$$
\begin{aligned}
ddf&=d_Y(d_Yf-(-1)^nfd_X)-(-1)^{n+1}(d_Yf-(-1)^nfd_X)d_X\\
&=-(-1)^nd_Yfd_X-(-1)^{n+1}d_Yfd_X=0.
\end{aligned}
$$

:::{prf:proposition} Composition of cochains
:label: prop-composition-of-cochains

Let $X$, $Y$, $Z$, and $W$ be complexes in $\mathcal A$.

1. The composition of cochains is bilinear and associative, and the identities
   $1_X\in\mathrm{Hom}^0(X,X)$ are neutral elements with $d(1_X)=0$. For $f\in\mathrm{Hom}^n(X,Y)$ and
   $g\in\mathrm{Hom}^m(Y,Z)$ we have the *Leibniz rule*

   $$
   d(gf)=(dg)f+(-1)^mg(df).
   $$
2. Morphisms of complexes $u\colon X'\to X$ and $v\colon Y\to Y'$ define a morphism of complexes
   $\mathrm{Hom}^\bullet(X,Y)\to\mathrm{Hom}^\bullet(X',Y')$ by $f\mapsto vfu$. So
   $\mathrm{Hom}^\bullet$ is an additive functor in each variable, contravariant in the first one and
   covariant in the second one.
3. An additive functor $F\colon\mathcal A\to\mathcal B$ between additive categories defines morphisms
   of complexes $\mathrm{Hom}^\bullet(X,Y)\to\mathrm{Hom}^\bullet(F(X),F(Y))$ by
   $(f^k)\mapsto(F(f^k))$, which are compatible with the composition.
:::

:::{prf:proof}
(1) The first assertions hold because they hold for the composition of $\mathcal A$, and
$d(1_X)=d_X-d_X=0$. The right-hand side of the Leibniz rule is

$$
\begin{aligned}
&(d_Zg-(-1)^mgd_Y)f+(-1)^mg(d_Yf-(-1)^nfd_X)\\
&\qquad=d_Zgf-(-1)^{m+n}gfd_X=d(gf).
\end{aligned}
$$

(2) A morphism of complexes is a cochain $u$ of degree $0$ with $du=0$. So the Leibniz rule gives
$d(vfu)=v(df)u$.

(3) The functor $F$ preserves sums and composites, and hence the formula for the differential.
:::

So the complexes in $\mathcal A$ with the complexes of morphisms form a category whose sets of
morphisms are complexes of abelian groups and whose composition satisfies the Leibniz rule. Such a
category is called a *differential graded category*.

:::{prf:theorem} Cohomology of the complex of morphisms
:label: thm-cohomology-of-complexes-of-morphisms

Let $X$ and $Y$ be complexes in $\mathcal A$, and let $n$ be an integer.

1. A cochain $f\in\mathrm{Hom}^n(X,Y)$ satisfies $df=0$ if and only if the morphisms
   $f^k\colon X^k\to Y[n]^k$ form a morphism of complexes $X\to Y[n]$.
2. Let $f\in\mathrm{Hom}^n(X,Y)$ satisfy $df=0$, and let $h\in\mathrm{Hom}^{n-1}(X,Y)$. Then $f=dh$ if
   and only if $(-1)^nh$ is a homotopy from $f\colon X\to Y[n]$ to $0$. In particular, the homotopies
   between morphisms of complexes $f,g\colon X\to Y$ are the cochains $h$ of degree $-1$ with $dh=f-g$.
3. The identity on cochains induces an isomorphism of abelian groups

   $$
   H^n(\mathrm{Hom}^\bullet(X,Y))\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,Y[n]),
   $$

   which is natural in $X$ and $Y$. For $f\in\mathrm{Hom}^n(X,Y)$ and $g\in\mathrm{Hom}^m(Y,Z)$ with
   $df=0$ and $dg=0$, it maps the class of $gf$ to the composite of $f\colon X\to Y[n]$ and
   $g[n]\colon Y[n]\to Z[m+n]$.
:::

:::{prf:proof}
(1) The differential of $Y[n]$ is $(-1)^nd_Y$. So $f$ is a morphism of complexes to $Y[n]$ if and
only if $(-1)^nd_Yf=fd_X$, which means $df=0$.

(2) Let $h'=(-1)^nh$, regarded as a family of morphisms $X^k\to Y[n]^{k-1}$. Then

$$
d_{Y[n]}h'+h'd_X=d_Yh+(-1)^nhd_X=dh,
$$

since $h$ has the degree $n-1$. The second assertion is the case $n=0$ for $f-g$.

(3) By (1) and (2) the cocycles of degree $n$ are the morphisms $X\to Y[n]$, and the coboundaries
are the null-homotopic ones. The assertion on composites holds because
$(gf)^k=g^{k+n}f^k=g[n]^kf^k$, and it contains the naturality.
:::

## Shifts and cones

:::{prf:proposition} Shifts of complexes of morphisms
:label: prop-shifts-of-complexes-of-morphisms

Let $X$ and $Y$ be complexes in $\mathcal A$, and let $k$ be an integer.

1. We have $\mathrm{Hom}^\bullet(X,Y[k])=\mathrm{Hom}^\bullet(X,Y)[k]$.
2. The maps $f\mapsto(-1)^{nk}f$ for $f\in\mathrm{Hom}^n(X[k],Y)$ form an isomorphism of complexes
   $\mathrm{Hom}^\bullet(X[k],Y)\to\mathrm{Hom}^\bullet(X,Y)[-k]$.
:::

:::{prf:proof}
(1) Both complexes consist in degree $n$ of the families of morphisms $X^j\to Y^{j+n+k}$. The
differential of the first one is $(-1)^kd_Yf-(-1)^nfd_X=(-1)^k(d_Yf-(-1)^{n+k}fd_X)$, which is the
differential of the second one.

(2) A cochain of degree $n$ from $X[k]$ to $Y$ is a family of morphisms $X^{j+k}\to Y^{j+n}$, which
is a cochain of degree $n-k$ from $X$ to $Y$. Its differential is $d_Yf-(-1)^n(-1)^kfd_X$ in both
complexes $\mathrm{Hom}^\bullet(X[k],Y)$ and $\mathrm{Hom}^\bullet(X,Y)$. The differential of
$\mathrm{Hom}^\bullet(X,Y)[-k]$ has the additional factor $(-1)^k$, and
$(-1)^{(n+1)k}=(-1)^k(-1)^{nk}$.
:::

:::{prf:theorem} Complexes of morphisms and cones
:label: thm-cones-and-complexes-of-morphisms

Let $f\colon X\to Y$ be a morphism of complexes in $\mathcal A$, and let $W$ be a complex in
$\mathcal A$.

1. Let $f_*\colon\mathrm{Hom}^\bullet(W,X)\to\mathrm{Hom}^\bullet(W,Y)$ be the morphism $a\mapsto fa$.
   There is an isomorphism of complexes

   $$
   \mathrm{Cone}(f_*)\to\mathrm{Hom}^\bullet(W,\mathrm{Cone}(f)),
   $$

   which maps $(a,b)$ with $a\in\mathrm{Hom}^{n+1}(W,X)$ and $b\in\mathrm{Hom}^n(W,Y)$ to the cochain
   $w\mapsto(aw,bw)$.
2. Let $f^*\colon\mathrm{Hom}^\bullet(Y,W)\to\mathrm{Hom}^\bullet(X,W)$ be the morphism $g\mapsto gf$.
   There is an isomorphism of complexes

   $$
   \mathrm{Hom}^\bullet(\mathrm{Cone}(f),W)\to\mathrm{Cone}(f^*)[-1],
   $$

   which maps the cochain $(x,y)\mapsto hx+gy$ with $h\in\mathrm{Hom}^{n-1}(X,W)$ and
   $g\in\mathrm{Hom}^n(Y,W)$ to $(g,(-1)^{n-1}h)$.
:::

:::{prf:proof}
Both maps are bijective, since $\mathrm{Cone}(f)^k=X^{k+1}\oplus Y^k$ is a biproduct. We compare the
differentials.

(1) Let $c$ be the cochain $w\mapsto(aw,bw)$. Then $dc$ is the cochain

$$
\begin{aligned}
w\mapsto{}&(-d_Xaw,\,faw+d_Ybw)-(-1)^n(ad_Ww,\,bd_Ww)\\
&=(-(da)w,\,(fa+db)w),
\end{aligned}
$$

since $a$ has the degree $n+1$ and $b$ has the degree $n$. The differential of $\mathrm{Cone}(f_*)$
maps $(a,b)$ to $(-da,fa+db)$.

(2) Let $c$ be the cochain $(x,y)\mapsto hx+gy$. Then $dc$ is the cochain

$$
\begin{aligned}
(x,y)\mapsto{}&d_Whx+d_Wgy-(-1)^n(-hd_Xx+gfx+gd_Yy)\\
&=(dh-(-1)^ngf)x+(dg)y.
\end{aligned}
$$

It is mapped to $(dg,(-1)^ndh-gf)$. The differential of $\mathrm{Cone}(f^*)[-1]$ is the negative of
that of $\mathrm{Cone}(f^*)$, so it maps $(g,(-1)^{n-1}h)$ to $-(-dg,gf+(-1)^{n-1}dh)$, which is the
same.
:::

:::{prf:theorem} Homotopy equivalences and complexes of morphisms
:label: thm-homotopy-equivalences-and-complexes-of-morphisms

Let $f\colon X\to Y$ be a morphism of complexes in $\mathcal A$. For a complex $W$ in $\mathcal A$
let

$$
f_*\colon\mathrm{Hom}^\bullet(W,X)\to\mathrm{Hom}^\bullet(W,Y)\qquad\text{and}\qquad f^*\colon\mathrm{Hom}^\bullet(Y,W)\to\mathrm{Hom}^\bullet(X,W)
$$

be the compositions with $f$. The following conditions are equivalent.

1. The morphism $f$ is a homotopy equivalence.
2. For every complex $W$ in $\mathcal A$ the morphism $f_*$ is a homotopy equivalence.
3. For every complex $W$ in $\mathcal A$ the morphism $f_*$ is a quasi-isomorphism.
4. For every complex $W$ in $\mathcal A$ the morphism $f^*$ is a quasi-isomorphism.
:::

:::{prf:proof}
Let $u\colon X\to Y$ be null-homotopic. By {prf:ref}`thm-cohomology-of-complexes-of-morphisms`(2) we
have $u=dh$ with a cochain $h$ of degree $-1$. For every cochain $a$ from $W$ to $X$ the Leibniz
rule gives $ua=(dh)a=d(ha)+h(da)$. So $a\mapsto ha$ is a homotopy from $u_*$ to $0$. Hence the
functor $\mathrm{Hom}^\bullet(W,-)$ maps homotopic morphisms to homotopic morphisms, and (1) implies
(2). If $a$ is a cochain of degree $n$ from $Y$ to $W$, then $d(ah)=(da)h+(-1)^nau$. So
$a\mapsto(-1)^nah$ is a homotopy $s$ from $u^*$ to $0$, since

$$
(ds+sd)a=(-1)^nd(ah)+(-1)^{n+1}(da)h=au.
$$

Hence (1) also implies that $f^*$ is a homotopy equivalence, and therefore (4), by
{prf:ref}`prop-homotopies-of-complexes`(3). In the same way (2) implies (3).

Suppose that (3) holds. In degree $0$ we find with
{prf:ref}`thm-cohomology-of-complexes-of-morphisms`(3) that the composition with $f$ is a bijection
$\mathrm{Hom}_{\mathrm K(\mathcal A)}(W,X)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(W,Y)$ for all $W$.
By the Yoneda lemma ({prf:ref}`thm-yoneda`) $f$ is an isomorphism in $\mathrm K(\mathcal A)$, and
hence a homotopy equivalence by {prf:ref}`thm-homotopy-category-of-complexes`(1). The same argument
with the maps
$\mathrm{Hom}_{\mathrm K(\mathcal A)}(Y,W)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,W)$ shows that
(4) implies (1).
:::

## Exact sequences and complexes in one degree

:::{prf:proposition} Exactness of complexes of morphisms
:label: prop-exactness-of-complexes-of-morphisms

Let $\mathcal A$ be abelian, let $0\to Y'\to Y\to Y''\to0$ be an exact sequence of complexes in
$\mathcal A$, and let $X$ be a complex in $\mathcal A$. The sequence

$$
0\to\mathrm{Hom}^\bullet(X,Y')\to\mathrm{Hom}^\bullet(X,Y)\to\mathrm{Hom}^\bullet(X,Y'')
$$

is exact. If every $X^k$ is projective or if the given sequence is split in each degree, then the
last morphism is an epimorphism, and there is a long exact sequence of abelian groups

$$
\cdots\to[X,Y'[n]]\to[X,Y[n]]\to[X,Y''[n]]\to[X,Y'[n+1]]\to\cdots,
$$

where $[X,Z]$ denotes the group $\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,Z)$.
:::

:::{prf:proof}
In degree $n$ the sequence is the product over $k$ of the sequences

$$
0\to\mathrm{Hom}_{\mathcal A}(X^k,Y'^{k+n})\to\mathrm{Hom}_{\mathcal A}(X^k,Y^{k+n})\to\mathrm{Hom}_{\mathcal A}(X^k,Y''^{k+n}).
$$

These are exact since $Y'^{k+n}$ is the kernel of $Y^{k+n}\to Y''^{k+n}$, and products of exact
sequences of abelian groups are exact. If $X^k$ is projective or if $Y^{k+n}\to Y''^{k+n}$ has a
right inverse, then the last homomorphism is surjective. The long exact sequence is the one of
{prf:ref}`thm-long-exact-cohomology-sequence`, with the groups of
{prf:ref}`thm-cohomology-of-complexes-of-morphisms`(3).
:::

Applied to $\mathcal A^{\mathrm{op}}$, the proposition gives the corresponding statement for
$\mathrm{Hom}^\bullet(-,X)$ with injective objects $X^k$.

:::{prf:proposition} Complexes of morphisms from an object and to an object
:label: prop-complexes-of-morphisms-in-one-degree

Let $A$ be an object of $\mathcal A$, and let $X$ be a complex in $\mathcal A$. We regard $A$ as the
complex $A[0]$.

1. The complex $\mathrm{Hom}^\bullet(A,X)$ consists of the groups $\mathrm{Hom}_{\mathcal A}(A,X^n)$
   with the differentials $u\mapsto du$. So $\mathrm{Hom}_{\mathrm K(\mathcal A)}(A,X[n])$ is the
   quotient of the group of all $u\colon A\to X^n$ with $du=0$ by the subgroup of all $dv$ with
   $v\colon A\to X^{n-1}$.
2. The complex $\mathrm{Hom}^\bullet(X,A)$ consists of the groups $\mathrm{Hom}_{\mathcal A}(X^{-n},A)$
   in degree $n$ with the differentials $u\mapsto(-1)^{n+1}ud$.
3. Let $\mathcal A$ be abelian and let $A$ be projective. The map that sends the class of
   $u\colon A\to X^n$ with $du=0$ to $[u]$ is an isomorphism
   $\mathrm{Hom}_{\mathrm K(\mathcal A)}(A,X[n])\to\mathrm{Hom}_{\mathcal A}(A,H^n(X))$.
:::

:::{prf:proof}
Parts (1) and (2) are special cases of {prf:ref}`def-complex-of-morphisms`, since the differential
of $A[0]$ is zero, and of {prf:ref}`thm-cohomology-of-complexes-of-morphisms`(3).

(3) The functor $\mathrm{Hom}_{\mathcal A}(A,-)$ from $\mathcal A$ to the category of abelian groups
is exact, as $A$ is projective. By {prf:ref}`thm-exact-functors-and-complexes`(1) the cohomology of
the complex $\mathrm{Hom}_{\mathcal A}(A,X^\bullet)$ in degree $n$ is
$\mathrm{Hom}_{\mathcal A}(A,H^n(X))$, by the given map.
:::

:::{prf:example} Endomorphisms of a complex of two groups
:label: ex-complexes-of-morphisms

Let $P$ be the complex of abelian groups with $P^{-1}=P^0=\mathbb Z$, with $d^{-1}=2$, and with zero
in the other degrees. We have

$$
\mathrm{Hom}^{-1}(P,P)=\mathbb Z,\quad\mathrm{Hom}^0(P,P)=\mathbb Z\oplus\mathbb Z,\quad\mathrm{Hom}^1(P,P)=\mathbb Z.
$$

Here $h\in\mathbb Z$ in degree $-1$ is a homomorphism $P^0\to P^{-1}$, the pair $(a,b)$ in degree
$0$ consists of endomorphisms of $P^{-1}$ and $P^0$, and $c\in\mathbb Z$ in degree $1$ is a
homomorphism $P^{-1}\to P^0$. The differentials are $h\mapsto(2h,2h)$ and $(a,b)\mapsto2a-2b$.
Therefore

$$
\begin{gathered}
H^{-1}(\mathrm{Hom}^\bullet(P,P))=0,\\
H^0(\mathrm{Hom}^\bullet(P,P))=\mathbb Z/2,\qquad H^1(\mathrm{Hom}^\bullet(P,P))=\mathbb Z/2.
\end{gathered}
$$

The non-zero class $\theta$ of degree $1$ is given by the identity $P^{-1}\to P^0$. It is the
morphism $P\to P[1]$ of {prf:ref}`ex-homotopy-category-of-complexes`(2), which is zero on the
cohomology. By the Leibniz rule the composition of cochains makes the cohomology of
$\mathrm{Hom}^\bullet(P,P)$ a graded ring. It is $(\mathbb Z/2)[\theta]$ with $\theta^2=0$, since
there are no non-zero cochains of degree $2$.
:::

% history

Weibel constructs the complex of morphisms from a double complex with the groups
$\mathrm{Hom}(P_p,I^q)$, by a change of signs, and remarks that different conventions for the signs
are in use (2.7.4 of {cite}`Weibel1994`). He shows that its cocycles and coboundaries are the
morphisms to a shift and the null-homotopic ones (2.7.5 of {cite}`Weibel1994`). He also states, and
leaves the proof as an exercise, that the complex is a functor of two variables on homotopy
categories that is compatible with their triangulated structure (Section 10.7 of
{cite}`Weibel1994`). The definition on this page has the signs of Kashiwara and Schapira (Section
11.7 of {cite}`KashiwaraSchapira2006`) and of the Stacks Project, where the composition and the
Leibniz rule are part of the construction of the differential graded category of complexes (Tag 09L9
of {cite}`StacksProject`). {prf:ref}`thm-cohomology-of-complexes-of-morphisms` is Proposition 11.7.3
of the book of Kashiwara and Schapira for $n=0$ (Proposition 11.7.3 of
{cite}`KashiwaraSchapira2006`).

% formalisation-note

In Mathlib the complexes of morphisms between complexes indexed by the integers are the subject of
the files `HomComplex.lean`, `HomComplexShift.lean`, `HomComplexCohomology.lean`, and
`HomComplexSingle.lean` of the directory `Mathlib/Algebra/Homology/HomotopyCategory`, by Joël Riou.
Mathlib writes the composite of cochains in the order of the arrows, and it allows any integer that
is equal to the sum of the degrees as the degree of a composite. The description of cochains from
and to a cone is in `Mathlib/Algebra/Homology/HomotopyCategory/MappingCone.lean`, also by Joël Riou.
{prf:ref}`thm-homotopy-equivalences-and-complexes-of-morphisms`,
{prf:ref}`prop-exactness-of-complexes-of-morphisms`, and {prf:ref}`ex-complexes-of-morphisms` are
not linked.
