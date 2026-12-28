(sec-total-complexes)=
# Total complexes and tensor products of complexes

The total complex of a double complex has in degree $n$ the direct sum of the objects of the double
complex whose two indices have the sum $n$. The tensor product of two complexes of modules is an
example. If $P$ is the complex of abelian groups with $\mathbb Z$ in the degrees $-1$ and $0$ and
with the multiplication by $2$ as its differential, then $P\otimes P$ has the groups $\mathbb Z$,
$\mathbb Z^2$, and $\mathbb Z$ in the degrees $-2$, $-1$, and $0$, and its cohomology is
$\mathbb Z/2$ in the degrees $-1$ and $0$.

This page contains the following statements.

- {prf:ref}`def-double-complex` and {prf:ref}`def-total-complex` introduce double complexes and their
  total complexes, and {prf:ref}`prop-properties-of-total-complexes` describes the effect of exact
  sequences, of the transposition, and of shifts.
- {prf:ref}`thm-quasi-isomorphisms-and-total-complexes` shows that a morphism of double complexes
  induces a quasi-isomorphism of the total complexes if it is a quasi-isomorphism on every column or
  on every row.
- {prf:ref}`def-bifunctor-on-complexes`, {prf:ref}`thm-bifunctors-on-complexes`, and
  {prf:ref}`cor-bifunctors-and-quasi-isomorphisms` extend functors of two variables to complexes.
- {prf:ref}`def-tensor-product-of-complexes` and {prf:ref}`thm-monoidal-category-of-complexes` treat
  the tensor product of complexes, its associativity, and its symmetry.
- {prf:ref}`thm-functorial-left-resolutions` constructs resolutions that are functors of the resolved
  complex.
- {prf:ref}`thm-balance-of-tor` shows that the groups $\mathrm{Tor}$ can be computed by a resolution
  of either variable, and {prf:ref}`thm-kunneth-formula` is the Künneth formula for the cohomology of
  a tensor product.
- {prf:ref}`ex-total-complexes` contains cones, universal coefficients, and a double complex with
  exact rows and columns whose total complex is not acyclic.

Throughout, $\mathcal A$ is an additive category ({prf:ref}`def-additive-category`). The notation
for complexes, shifts, homotopies, and cones is that of [](#sec-homotopy-category-of-complexes). We
describe a morphism from a direct sum by its values on the summands. So a formula such as
$x\mapsto d_1x+(-1)^pd_2x$ stands for the morphism with this restriction to the summand to which $x$
belongs.

## Double complexes

:::{prf:definition} Double complexes
:label: def-double-complex

A *double complex* $X$ in $\mathcal A$ is a family of objects $X^{p,q}$ for $p,q\in\mathbb Z$ with
morphisms

$$
d_1\colon X^{p,q}\to X^{p+1,q}\qquad\text{and}\qquad d_2\colon X^{p,q}\to X^{p,q+1}
$$

such that $d_1d_1=0$, $d_2d_2=0$, and $d_1d_2=d_2d_1$. A *morphism* $f\colon X\to Y$ of double
complexes is a family of morphisms $f^{p,q}\colon X^{p,q}\to Y^{p,q}$ that commute with $d_1$ and
with $d_2$. The complex $X^{p,\bullet}$ with the differential $d_2$ is the *column* of $X$ with the
index $p$, and the complex $X^{\bullet,q}$ with the differential $d_1$ is the *row* with the index
$q$.

The *transposed* double complex $X^{\mathrm t}$ has the objects $(X^{\mathrm t})^{p,q}=X^{q,p}$, and
its differentials $d_1$ and $d_2$ are the differentials $d_2$ and $d_1$ of $X$. For integers $k$ and
$l$ the *shifted* double complex $X[k,l]$ has the objects $X[k,l]^{p,q}=X^{p+k,q+l}$ and the
differentials $(-1)^kd_1$ and $(-1)^ld_2$. The double complex $X$ has *finite diagonals* if for
every $n$ there are only finitely many pairs $(p,q)$ with $p+q=n$ and $X^{p,q}\ne0$.
:::

A double complex is the same as a complex in the additive category $\mathrm C(\mathcal A)$, namely
the complex of the columns $X^{p,\bullet}$ with the differentials $d_1$.

:::{prf:definition} Total complex
:label: def-total-complex

Let $X$ be a double complex in $\mathcal A$ such that the direct sums $\bigoplus_{p+q=n}X^{p,q}$
exist for all $n$. The *total complex* of $X$ is the complex $\mathrm{Tot}(X)$ with

$$
\mathrm{Tot}(X)^n=\bigoplus_{p+q=n}X^{p,q},\qquad dx=d_1x+(-1)^pd_2x\quad\text{for }x\in X^{p,q}.
$$

A morphism $f\colon X\to Y$ of double complexes induces the morphism of complexes
$\mathrm{Tot}(f)\colon\mathrm{Tot}(X)\to\mathrm{Tot}(Y)$ with $x\mapsto f^{p,q}x$ for
$x\in X^{p,q}$. So $\mathrm{Tot}$ is an additive functor.
:::

The direct sums exist if $\mathcal A$ has countable direct sums, and also if $X$ has finite
diagonals. The total complex is a complex, since for $x\in X^{p,q}$

$$
ddx=d_1d_1x+(-1)^{p+1}d_2d_1x+(-1)^pd_1d_2x+d_2d_2x=0.
$$

:::{prf:proposition} Properties of total complexes
:label: prop-properties-of-total-complexes

Let $X$ be a double complex in $\mathcal A$ that has a total complex.

1. Let $\mathcal A$ be abelian, and let $0\to X\to Y\to Z\to0$ be morphisms of double complexes with
   finite diagonals such that $0\to X^{p,q}\to Y^{p,q}\to Z^{p,q}\to0$ is exact for all $p$ and $q$.
   Then the sequence $0\to\mathrm{Tot}(X)\to\mathrm{Tot}(Y)\to\mathrm{Tot}(Z)\to0$ is exact.
2. The morphism $\mathrm{Tot}(X)\to\mathrm{Tot}(X^{\mathrm t})$ that maps $x\in X^{p,q}$ to
   $(-1)^{pq}x\in(X^{\mathrm t})^{q,p}$ is an isomorphism of complexes. It is natural in $X$.
3. For integers $k$ and $l$ the morphism

   $$
   \sigma_{k,l}\colon\mathrm{Tot}(X[k,l])\to\mathrm{Tot}(X)[k+l]
   $$

   that maps $x\in X[k,l]^{p,q}$ to $(-1)^{pl}x\in X^{p+k,q+l}$ is an isomorphism of complexes. It is
   natural in $X$.
4. We have $X[k,0][0,l]=X[0,l][k,0]=X[k,l]$. The composite of $\sigma_{0,l}$ for $X[k,0]$ and
   $\sigma_{k,0}$ for $X$ is $\sigma_{k,l}$. The composite of $\sigma_{k,0}$ for $X[0,l]$ and
   $\sigma_{0,l}$ for $X$ is $(-1)^{kl}\sigma_{k,l}$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-abelian-category-of-complexes` exactness can be checked in each degree, and
finite direct sums of exact sequences are exact.

(2) The morphism is an isomorphism in each degree. Let $\tau$ denote it, and let $x\in X^{p,q}$. The
first index of $\tau x$ in $X^{\mathrm t}$ is $q$. So

$$
\begin{aligned}
\tau(dx)&=(-1)^{(p+1)q}d_1x+(-1)^{p+p(q+1)}d_2x=(-1)^{pq}\bigl((-1)^qd_1x+d_2x\bigr),\\
d(\tau x)&=(-1)^{pq}\bigl(d_2x+(-1)^qd_1x\bigr).
\end{aligned}
$$

(3) For $x\in X[k,l]^{p,q}$ we have in $\mathrm{Tot}(X)[k+l]$

$$
\begin{aligned}
\sigma_{k,l}(dx)&=(-1)^{(p+1)l+k}d_1x+(-1)^{pl+p+l}d_2x,\\
d(\sigma_{k,l}x)&=(-1)^{k+l}(-1)^{pl}\bigl(d_1x+(-1)^{p+k}d_2x\bigr),
\end{aligned}
$$

and these are equal.

(4) An element $x\in X[k,l]^{p,q}$ belongs to $X[k,0][0,l]^{p,q}$, and the first composite
multiplies it by $(-1)^{pl}$. It also belongs to $X[0,l][k,0]^{p,q}=X[0,l]^{p+k,q}$. So the second
composite multiplies it by $(-1)^{(p+k)l}$.
:::

:::{prf:theorem} Quasi-isomorphisms and total complexes
:label: thm-quasi-isomorphisms-and-total-complexes

Let $\mathcal A$ be an abelian category, and let $X$ and $Y$ be double complexes in $\mathcal A$
with finite diagonals.

1. Let $f\colon X\to Y$ be a morphism such that $f^{p,\bullet}\colon X^{p,\bullet}\to Y^{p,\bullet}$ is
   a quasi-isomorphism for all $p$, or such that $f^{\bullet,q}\colon X^{\bullet,q}\to Y^{\bullet,q}$
   is a quasi-isomorphism for all $q$. Then $\mathrm{Tot}(f)$ is a quasi-isomorphism.
2. If all columns of $X$ are acyclic, or if all rows of $X$ are acyclic, then $\mathrm{Tot}(X)$ is
   acyclic.
3. Suppose that $X^{p,q}=0$ for all $p<0$, and let $\varepsilon\colon W\to X^{0,\bullet}$ be a morphism
   of complexes such that the sequence $0\to W^q\xrightarrow{\varepsilon}X^{0,q}\to X^{1,q}\to\cdots$
   is exact for every $q$. Then $\varepsilon$ defines a quasi-isomorphism $W\to\mathrm{Tot}(X)$.
   Dually, if $X^{p,q}=0$ for all $p>0$ and $\varepsilon\colon X^{0,\bullet}\to W$ is a morphism of
   complexes such that $\cdots\to X^{-1,q}\to X^{0,q}\xrightarrow{\varepsilon}W^q\to0$ is exact for
   every $q$, then $\varepsilon$ defines a quasi-isomorphism $\mathrm{Tot}(X)\to W$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-properties-of-total-complexes`(2) it suffices to consider the first condition.
For an integer $a$ let $F^aX$ be the double complex with the objects $X^{p,q}$ for $p\ge a$ and with
zero objects for $p<a$. It is a subobject of $X$, since $d_1$ and $d_2$ do not lower the index $p$.
The total complex of $F^aX/F^{a+1}X$ has the object $X^{a,n-a}$ in degree $n$ and the differential
$(-1)^ad_2$. So it is the shift $X^{a,\bullet}[-a]$, and $f$ induces a quasi-isomorphism from it to
$Y^{a,\bullet}[-a]$. For $a<b$ the sequence

$$
0\to\mathrm{Tot}(F^{b}X/F^{b+1}X)\to\mathrm{Tot}(F^aX/F^{b+1}X)\to\mathrm{Tot}(F^aX/F^bX)\to0
$$

is exact by {prf:ref}`prop-properties-of-total-complexes`(1). By induction on $b-a$, the long exact
cohomology sequences and the five lemma show that $f$ induces quasi-isomorphisms
$\mathrm{Tot}(F^aX/F^bX)\to\mathrm{Tot}(F^aY/F^bY)$ for all $a<b$.

Let $n$ be an integer. Since $X$ and $Y$ have finite diagonals, there are $a<b$ such that
$X^{p,q}=Y^{p,q}=0$ if $p+q\in\{n-1,n,n+1\}$ and if $p<a$ or $p\ge b$. The morphisms

$$
\mathrm{Tot}(X)\leftarrow\mathrm{Tot}(F^aX)\to\mathrm{Tot}(F^aX/F^bX)
$$

are isomorphisms in the degrees $n-1$, $n$, and $n+1$, and so are the corresponding morphisms for
$Y$. Hence $H^n(\mathrm{Tot}(f))$ is an isomorphism.

(2) This is (1) for the morphism from $X$ to the double complex $0$.

(3) We regard $W$ as a double complex with the column $W$ for $p=0$ and with zero columns for
$p\ne0$. Its total complex is $W$. In the first case $\varepsilon$ is a morphism of double complexes
from $W$ to $X$, because the composite of $\varepsilon$ and $d_1$ is zero. By
{prf:ref}`prop-complexes-in-one-degree`(3) it is a quasi-isomorphism on every row. So the assertion
follows from (1). The second case is the same with a morphism from $X$ to $W$.
:::

## Functors of two variables

:::{prf:definition} Functors of two variables on complexes
:label: def-bifunctor-on-complexes

Let $\mathcal B$ and $\mathcal C$ be additive categories, and let
$F\colon\mathcal A\times\mathcal B\to\mathcal C$ be a functor that is additive in each variable. For
complexes $X$ in $\mathcal A$ and $Y$ in $\mathcal B$ the objects $F(X^p,Y^q)$ with the
differentials $d_1=F(d_X,1)$ and $d_2=F(1,d_Y)$ form a double complex in $\mathcal C$. If it has a
total complex, this total complex is denoted by $F(X,Y)$. So

$$
F(X,Y)^n=\bigoplus_{p+q=n}F(X^p,Y^q),\qquad d=F(d_X,1)+(-1)^pF(1,d_Y)\quad\text{on }F(X^p,Y^q).
$$

Morphisms $f\colon X\to X'$ and $g\colon Y\to Y'$ of complexes induce a morphism
$F(f,g)\colon F(X,Y)\to F(X',Y')$ with the restrictions $F(f^p,g^q)$ to $F(X^p,Y^q)$.
:::

The double complex has finite diagonals if $X$ and $Y$ are both bounded below, if they are both
bounded above, or if one of them is bounded.

:::{prf:theorem} Homotopies, shifts, and cones in two variables
:label: thm-bifunctors-on-complexes

Let $F\colon\mathcal A\times\mathcal B\to\mathcal C$ be a functor that is additive in each variable,
and suppose that $\mathcal C$ has countable direct sums.

1. If $f\simeq f'\colon X\to X'$ and $g\simeq g'\colon Y\to Y'$, then $F(f,g)\simeq F(f',g')$. So $F$
   induces a functor $\mathrm K(\mathcal A)\times\mathrm K(\mathcal B)\to\mathrm K(\mathcal C)$ that is
   additive in each variable.
2. For all integers $k$ and $l$ the morphisms $(-1)^{pl}$ on the objects $F(X^{p+k},Y^{q+l})$ form a
   natural isomorphism $F(X[k],Y[l])\cong F(X,Y)[k+l]$.
3. Let $f\colon X\to X'$ and $g\colon Y\to Y'$ be morphisms of complexes. The morphisms

   $$
   \begin{aligned}
   F(\mathrm{Cone}(f),Y)&\to\mathrm{Cone}(F(f,1_Y)),&(u,v)&\mapsto(u,v),\\
   F(X,\mathrm{Cone}(g))&\to\mathrm{Cone}(F(1_X,g)),&(u,v)&\mapsto((-1)^pu,v)
   \end{aligned}
   $$

   are isomorphisms of complexes, where $(u,v)$ belongs to $F(X^{p+1},Y^q)\oplus F(X'^p,Y^q)$ in the
   first line and to $F(X^p,Y^{q+1})\oplus F(X^p,Y'^q)$ in the second line.
4. With the isomorphisms $F(X[1],Y)\cong F(X,Y)[1]$ and $F(X,Y[1])\cong F(X,Y)[1]$ of (2) the functors
   $F(-,Y)\colon\mathrm K(\mathcal A)\to\mathrm K(\mathcal C)$ and
   $F(X,-)\colon\mathrm K(\mathcal B)\to\mathrm K(\mathcal C)$ map distinguished triangles to
   distinguished triangles.

The same assertions hold without the assumption on $\mathcal C$ for all complexes for which the
total complexes in question exist.
:::

:::{prf:proof}
(1) Let $h$ be a homotopy from $f$ to $f'$, so that $f-f'=dh+hd$. The morphisms
$s=F(h,g)\colon F(X^p,Y^q)\to F(X'^{p-1},Y'^q)$ satisfy

$$
\begin{aligned}
ds+sd&=F(dh,g)+(-1)^{p-1}F(h,dg)+F(hd,g)+(-1)^pF(h,gd)\\
&=F(f-f',g)=F(f,g)-F(f',g),
\end{aligned}
$$

since $dg=gd$. Let $k$ be a homotopy from $g$ to $g'$. The morphisms
$s=(-1)^pF(f',k)\colon F(X^p,Y^q)\to F(X'^p,Y'^{q-1})$ satisfy

$$
\begin{aligned}
ds+sd&=(-1)^pF(df',k)+F(f',dk)+(-1)^{p+1}F(f'd,k)+F(f',kd)\\
&=F(f',g)-F(f',g').
\end{aligned}
$$

So $F(f,g)\simeq F(f',g)\simeq F(f',g')$.

(2) The double complex of $X[k]$ and $Y[l]$ is the double complex of $X$ and $Y$ shifted by $(k,l)$.
So the assertion is {prf:ref}`prop-properties-of-total-complexes`(3).

(3) The differential of $F(\mathrm{Cone}(f),Y)$ maps $(u,v)$ to

$$
\bigl(-F(d,1)u+(-1)^pF(1,d)u,\;F(f,1)u+F(d,1)v+(-1)^pF(1,d)v\bigr).
$$

The first index of $u$ as an element of $F(X,Y)$ is $p+1$. So its differential is
$du=F(d,1)u-(-1)^pF(1,d)u$, and the displayed element is $(-du,F(f,1)u+dv)$, which is the
differential in the cone of $F(f,1_Y)$.

The differential of $F(X,\mathrm{Cone}(g))$ maps $(u,v)$ to the sum of $(F(d,1)u,F(d,1)v)$, whose
first index is $p+1$, and of

$$
(-1)^p\bigl(-F(1,d)u,\;F(1,g)u+F(1,d)v\bigr),
$$

whose first index is $p$. The second morphism maps this sum to an element with the first component
$-(-1)^pF(d,1)u-F(1,d)u=-d((-1)^pu)$ and the second component $F(1,g)((-1)^pu)+dv$. This is the
differential of $((-1)^pu,v)$ in the cone of $F(1_X,g)$.

(4) The isomorphisms of (3) are compatible with the morphisms $i_f$ and $p_f$ of the cones, if the
shifts are identified by (2). So they define isomorphisms from the images of the triangles $T(f)$
and $T(g)$ to the triangles $T(F(f,1_Y))$ and $T(F(1_X,g))$.
:::

:::{prf:corollary} Quasi-isomorphisms in one variable
:label: cor-bifunctors-and-quasi-isomorphisms

Let $F\colon\mathcal A\times\mathcal B\to\mathcal C$ be a functor of abelian categories that is
additive in each variable, and let $Y$ be a complex in $\mathcal B$ such that the functor $F(-,Y^q)$
is exact for every $q$. Let $f\colon X\to X'$ be a quasi-isomorphism of complexes in $\mathcal A$.
Suppose that $X$, $X'$, and $Y$ are bounded above, that they are bounded below, or that $Y$ is
bounded. Then $F(f,1_Y)\colon F(X,Y)\to F(X',Y)$ is a quasi-isomorphism. In particular $F(X,Y)$ is
acyclic if $X$ is acyclic. The analogous assertion holds with the roles of the variables exchanged.
:::

:::{prf:proof}
The double complexes have finite diagonals. The morphism $F(f,1_Y)$ on the rows with the index $q$
is the image of $f$ under the exact functor $F(-,Y^q)$, so it is a quasi-isomorphism by
{prf:ref}`thm-exact-functors-and-complexes`(2). The assertion follows from
{prf:ref}`thm-quasi-isomorphisms-and-total-complexes`(1).
:::

## Tensor products of complexes

:::{prf:definition} Tensor product of complexes
:label: def-tensor-product-of-complexes

Let $R$ be a ring. The tensor product $M\otimes_RN$ of a right $R$-module $M$ and a left $R$-module
$N$ is the abelian group with the generators $x\otimes y$ for $x\in M$ and $y\in N$, which are
additive in $x$ and in $y$ and satisfy $xa\otimes y=x\otimes ay$ for $a\in R$. If $R$ is
commutative, it is the $R$-module of {prf:ref}`def-tensor-product-of-modules`. A right $R$-module
$M$ is *flat* if the functor $M\otimes_R-$ from left $R$-modules to abelian groups is exact, and a
left $R$-module $N$ is flat if $-\otimes_RN$ is exact. For commutative rings this agrees with
{prf:ref}`def-flat-module`.

Let $X$ be a complex of right $R$-modules and $Y$ a complex of left $R$-modules. The *tensor
product* $X\otimes_RY$ is the complex of abelian groups that the functor $\otimes_R$ defines, that
is,

$$
(X\otimes_RY)^n=\bigoplus_{p+q=n}X^p\otimes_RY^q,\qquad d(x\otimes y)=dx\otimes y+(-1)^px\otimes dy\quad\text{for }x\in X^p.
$$

If $R$ is commutative, then $X\otimes_RY$ is a complex of $R$-modules.
:::

If $x$ and $y$ are cocycles, then $x\otimes y$ is a cocycle, and its class depends only on the
classes of $x$ and $y$. So there are homomorphisms

$$
H^p(X)\otimes_RH^q(Y)\to H^{p+q}(X\otimes_RY),\qquad[x]\otimes[y]\mapsto[x\otimes y].
$$

:::{prf:theorem} Associativity and symmetry of the tensor product
:label: thm-monoidal-category-of-complexes

Tensor products of complexes have the following properties.

1. Let $\mathcal A$ have the structure of a monoidal category with the tensor product $\otimes$ and the
   unit object $I$. Suppose that $\otimes$ is additive in each variable, that $\mathcal A$ has
   countable direct sums, and that the functors $A\otimes-$ and $-\otimes A$ preserve them for every
   object $A$. Then the category $\mathrm C(\mathcal A)$ is a monoidal category with the tensor product
   of complexes that $\otimes$ defines, with the unit object $I[0]$, and with the associator and the
   unitors of $\mathcal A$ on the summands $(X^p\otimes Y^q)\otimes Z^r$, $I\otimes X^n$, and
   $X^n\otimes I$.
2. Let $R$ be a commutative ring, and let $X$ and $Y$ be complexes of $R$-modules. The homomorphisms

   $$
   \sigma_{X,Y}\colon X\otimes_RY\to Y\otimes_RX,\qquad x\otimes y\mapsto(-1)^{pq}y\otimes x\quad\text{for }x\in X^p,\ y\in Y^q,
   $$

   form an isomorphism of complexes that is natural in $X$ and $Y$. We have
   $\sigma_{Y,X}\sigma_{X,Y}=1$. Under the associativity isomorphisms, $\sigma_{X,Y\otimes Z}$ is the
   composite of $\sigma_{X,Y}\otimes1_Z$ and $1_Y\otimes\sigma_{X,Z}$.
:::

:::{prf:proof}
(1) Since the tensor product preserves countable direct sums, the complexes $(X\otimes Y)\otimes Z$
and $X\otimes(Y\otimes Z)$ have in degree $n$ the direct sums of the objects
$(X^p\otimes Y^q)\otimes Z^r$ and $X^p\otimes(Y^q\otimes Z^r)$ with $p+q+r=n$. Their differentials
on these summands are

$$
\begin{gathered}
(d\otimes1)\otimes1+(-1)^p(1\otimes d)\otimes1+(-1)^{p+q}(1\otimes1)\otimes d,\\
d\otimes(1\otimes1)+(-1)^p1\otimes(d\otimes1)+(-1)^{p+q}1\otimes(1\otimes d).
\end{gathered}
$$

So the associators of $\mathcal A$ commute with the differentials. The differential of
$I[0]\otimes X$ is $1\otimes d$ on $I\otimes X^n$, and that of $X\otimes I[0]$ is $d\otimes1$ on
$X^n\otimes I$. So the unitors commute with the differentials. The naturality and the pentagon and
triangle identities hold on each summand, because they hold in $\mathcal A$.

(2) The double complex of $Y$ and $X$ is isomorphic to the transposed double complex of $X$ and $Y$
by $x\otimes y\mapsto y\otimes x$. So $\sigma_{X,Y}$ is an isomorphism of complexes by
{prf:ref}`prop-properties-of-total-complexes`(2). The two equations hold because of
$(-1)^{pq}(-1)^{qp}=1$ and $(-1)^{p(q+r)}=(-1)^{pq}(-1)^{pr}$.
:::

## Resolutions

:::{prf:theorem} Functorial left resolutions
:label: thm-functorial-left-resolutions

Let $\mathcal A$ be an abelian category, let $L\colon\mathcal A\to\mathcal A$ be a functor with
$L(0)=0$, and let $\pi\colon L\to1_{\mathcal A}$ be a natural transformation such that
$\pi_A\colon L(A)\to A$ is an epimorphism for every object $A$. The functor $L$ need not be
additive. For an object $A$ we define $K_0(A)=A$ and, for $n\ge0$,

$$
L_n(A)=L(K_n(A)),\qquad K_{n+1}(A)=\ker\bigl(\pi_{K_n(A)}\colon L(K_n(A))\to K_n(A)\bigr).
$$

1. The $L_n$ are functors with $L_n(0)=0$, and there is an exact sequence

   $$
   \cdots\to L_2(A)\to L_1(A)\to L_0(A)\xrightarrow{\;\pi_A\;}A\to0,
   $$

   which is natural in $A$.
2. Let $X$ be a complex in $\mathcal A$ that is bounded above. The objects $L_{-p}(X^q)$ for $p\le0$
   form a double complex with finite diagonals, where $L_{-p}(X^q)$ has the indices $p$ and $q$. The
   morphisms $\pi$ define a quasi-isomorphism from its total complex $L(X)$ to $X$. It is natural in
   $X$, and $L(X)^n=\bigoplus_{k\ge0}L_k(X^{n+k})$ is a finite direct sum of objects of the form
   $L(A)$.
3. Let $\mathcal A$ be the category of left modules over a ring $R$. For a module $M$ let $L(M)$ be the
   free module with the basis elements $[x]$ for the nonzero $x\in M$, and let $[0]=0$. For a
   homomorphism $f\colon M\to N$ let $L(f)[x]=[f(x)]$, and let $\pi_M[x]=x$. Then $L$ and $\pi$ satisfy
   the assumptions. So every complex $X$ of modules that is bounded above has a quasi-isomorphism
   $L(X)\to X$ that is natural in $X$, and $L(X)$ is a complex of free modules that is bounded above.
:::

:::{prf:proof}
(1) A morphism $A\to B$ induces a morphism $L(A)\to L(B)$ that is compatible with $\pi$, and hence a
morphism $K_1(A)\to K_1(B)$. By induction all $K_n$ and $L_n$ are functors with the value $0$ at
$0$. The differential $L_{n+1}(A)\to L_n(A)$ is the composite of the epimorphism
$L(K_{n+1}(A))\to K_{n+1}(A)$ and the inclusion $K_{n+1}(A)\to L(K_n(A))$. So its image is the
kernel of $L(K_n(A))\to K_n(A)$, which is also the kernel of the differential $L_n(A)\to L_{n-1}(A)$
if $n\ge1$.

(2) A zero morphism is a morphism that factors through the object $0$. So a functor with the value
$0$ at $0$ maps zero morphisms to zero morphisms, and $L_k(X)$ is a complex for every $k$. By (1)
the differentials $L_{k+1}(X^q)\to L_k(X^q)$ are morphisms of complexes, and we obtain a double
complex. Let $X^q=0$ for all $q>b$. The diagonal with $p+q=n$ consists of the objects $L_k(X^{n+k})$
with $k\ge0$, and these are zero for $k>b-n$. By (1) the assumptions of the second case of
{prf:ref}`thm-quasi-isomorphisms-and-total-complexes`(3) hold for $\pi\colon L_0(X)\to X$.

(3) The equations $L(gf)=L(g)L(f)$ and $\pi_NL(f)=f\pi_M$ hold on the elements $[x]$, and $\pi_M$ is
surjective.
:::

:::{prf:theorem} Balance of Tor
:label: thm-balance-of-tor

Let $R$ be a ring, let $M$ be a right $R$-module, and let $N$ be a left $R$-module. We regard a
chain complex $P$ as a complex with the objects $P^{-n}=P_n$ and write $H_n$ for $H^{-n}$.

1. Let $P\to M$ and $Q\to N$ be projective resolutions. The morphisms

   $$
   P\otimes_RN\leftarrow P\otimes_RQ\to M\otimes_RQ
   $$

   are quasi-isomorphisms. So there are natural isomorphisms
   $\mathrm{Tor}_n^R(M,N)\cong H_n(P\otimes_RQ)\cong H_n(M\otimes_RQ)$.
2. Projective modules are flat. If $M$ or $N$ is flat, then $\mathrm{Tor}_n^R(M,N)=0$ for all $n\ge1$.
3. If $\cdots\to F_1\to F_0\to M\to0$ is an exact sequence with flat right $R$-modules $F_n$, then
   $\mathrm{Tor}_n^R(M,N)\cong H_n(F\otimes_RN)$ for all $n$.
4. An exact sequence $0\to M'\to M\to M''\to0$ of right $R$-modules induces a natural long exact
   sequence

   $$
   \begin{aligned}
   \cdots\to\mathrm{Tor}_n^R(M',N)&\to\mathrm{Tor}_n^R(M,N)\to\mathrm{Tor}_n^R(M'',N)\\
   &\to\mathrm{Tor}_{n-1}^R(M',N)\to\cdots.
   \end{aligned}
   $$
:::

:::{prf:proof}
(2) A free right module $M$ is a direct sum of copies of $R$, and $M\otimes_R-$ is the direct sum of
copies of the forgetful functor. So $M$ is flat, and direct summands of flat modules are flat. The
assertion holds for left modules by the same argument.

(1) The complexes $P$ and $Q$ are bounded above. The functors $P_n\otimes_R-$ and $-\otimes_RQ_n$
are exact by the first assertion of (2). So {prf:ref}`cor-bifunctors-and-quasi-isomorphisms` applies
to the quasi-isomorphisms $Q\to N[0]$ and $P\to M[0]$. Homomorphisms $M\to M'$ and $N\to N'$ extend
to the resolutions by {prf:ref}`thm-comparison-of-resolutions`, uniquely up to homotopy. So the
isomorphisms are natural.

We prove the second assertion of (2). If $N$ is flat, then $H_n(P\otimes_RN)=0$ for all $n\ge1$,
because the sequence $\cdots\to P_1\to P_0\to M\to0$ remains exact. If $M$ is flat, then
$H_n(M\otimes_RQ)=0$ for all $n\ge1$ for the same reason, and the assertion follows from (1).

(3) Let $Q\to N$ be a projective resolution. By {prf:ref}`cor-bifunctors-and-quasi-isomorphisms` the
morphisms $F\otimes_RN\leftarrow F\otimes_RQ\to M\otimes_RQ$ are quasi-isomorphisms, and the
assertion follows from (1).

(4) The sequence $0\to M'\otimes_RQ\to M\otimes_RQ\to M''\otimes_RQ\to0$ is exact, since the modules
$Q_n$ are flat. By (1) its long exact cohomology sequence is the asserted one.
:::

:::{prf:theorem} Künneth formula
:label: thm-kunneth-formula

Let $R$ be a ring, let $X$ be a complex of right $R$-modules, and let $Y$ be a complex of left
$R$-modules. Suppose that the modules $X^n$ and their submodules $B^n(X)=d(X^{n-1})$ are flat for
all $n$.

1. For every $n$ there is an exact sequence

   $$
   \begin{aligned}
   0\to\bigoplus_{p+q=n}H^p(X)\otimes_RH^q(Y)&\to H^n(X\otimes_RY)\\
   &\to\bigoplus_{p+q=n+1}\mathrm{Tor}_1^R(H^p(X),H^q(Y))\to0,
   \end{aligned}
   $$

   whose first homomorphism maps $[x]\otimes[y]$ to $[x\otimes y]$. It is natural in $X$ and $Y$.
2. If the modules $B^n(X)$ and $B^n(Y)$ are projective for all $n$, then the sequence in (1) splits.
3. If $R$ is a field, then $\bigoplus_{p+q=n}H^p(X)\otimes_RH^q(Y)\cong H^n(X\otimes_RY)$ for all $n$.
:::

:::{prf:proof}
(1) Let $Z^n$ be the kernel of $d\colon X^n\to X^{n+1}$ and let $B^n=B^n(X)$. We regard $Z$ and $B$
as complexes with zero differentials. The sequence of complexes $0\to Z\to X\xrightarrow{d}B[1]\to0$
is exact. For every left module $N$ the long exact sequences of {prf:ref}`thm-balance-of-tor`(4) for
$0\to Z^n\to X^n\to B^{n+1}\to0$ show that $\mathrm{Tor}_1^R(Z^n,N)=0$. So all $Z^n$ are flat, by
the long exact sequence of {prf:ref}`prop-tor-ext`(3) in the second variable. Since $B^{n+1}$ is
flat, the sequence

$$
0\to Z\otimes_RY\to X\otimes_RY\to B[1]\otimes_RY\to0
$$

is exact in each degree. The complex $Z\otimes_RY$ is the direct sum of the complexes
$Z^p\otimes_RY$, up to shifts and signs of the differentials. By
{prf:ref}`thm-exact-functors-and-complexes`(1) for the exact functors $Z^p\otimes_R-$ and
$B^{p+1}\otimes_R-$ we find

$$
\begin{gathered}
H^n(Z\otimes_RY)=\bigoplus_{p+q=n}Z^p\otimes_RH^q(Y),\\
H^n(B[1]\otimes_RY)=\bigoplus_{p+q=n}B^{p+1}\otimes_RH^q(Y).
\end{gathered}
$$

Let $b\in B^{p+1}$, let $y\in Y^q$ be a cocycle, and let $x\in X^p$ with $dx=b$. Then
$d(x\otimes y)=b\otimes y$. So the connecting homomorphism
$H^n(B[1]\otimes_RY)\to H^{n+1}(Z\otimes_RY)$ is the direct sum of the homomorphisms
$\iota\otimes1\colon B^{p+1}\otimes_RH^q(Y)\to Z^{p+1}\otimes_RH^q(Y)$, where $\iota$ is the
inclusion. Since $Z^{p+1}$ is flat, the exact sequence $0\to B^{p+1}\to Z^{p+1}\to H^{p+1}(X)\to0$
gives an exact sequence

$$
\begin{aligned}
0\to\mathrm{Tor}_1^R(H^{p+1}(X),H^q(Y))&\to B^{p+1}\otimes_RH^q(Y)\\
&\xrightarrow{\;\iota\otimes1\;}Z^{p+1}\otimes_RH^q(Y)\to H^{p+1}(X)\otimes_RH^q(Y)\to0.
\end{aligned}
$$

So the long exact cohomology sequence consists of the asserted exact sequences: the cokernel of the
connecting homomorphism to $H^n(Z\otimes_RY)$ is the first sum, and the kernel of the one from
$H^n(B[1]\otimes_RY)$ is the second sum. All constructions are natural.

(2) Since $B^{n+1}(X)$ is projective, $Z^n(X)$ is a direct summand of $X^n$. Let
$r\colon X^n\to Z^n(X)$ be a retraction for every $n$. The homomorphisms
$\varphi\colon X^n\to H^n(X)$ with $\varphi(x)=[r(x)]$ satisfy $\varphi(dx)=[dx]=0$. So they form a
morphism of complexes from $X$ to the complex $H(X)$ with zero differential, and $\varphi(x)=[x]$
for every cocycle $x$. In the same way we obtain $\psi\colon Y\to H(Y)$. The morphism
$\varphi\otimes\psi$ induces a homomorphism from $H^n(X\otimes_RY)$ to
$\bigoplus_{p+q=n}H^p(X)\otimes_RH^q(Y)$ that maps $[x\otimes y]$ to $[x]\otimes[y]$ for cocycles
$x$ and $y$. So it is a left inverse of the first homomorphism in (1).

(3) Every module over a field is free, and hence flat. So the groups $\mathrm{Tor}_1$ are zero by
{prf:ref}`thm-balance-of-tor`(2).
:::

:::{prf:example} Cones, universal coefficients, and an infinite double complex
:label: ex-total-complexes

Total complexes occur in the following examples.

1. Let $f\colon X\to Y$ be a morphism of complexes. The double complex with the column $X$ for $p=-1$,
   the column $Y$ for $p=0$, and the differential $d_1=f$ has the total complex $\mathrm{Cone}(f)$. For
   $x$ in the column with the index $-1$ we have $dx=fx-d_Xx$, as in the cone.
2. Let $m$ be a positive integer, and let $P$ be the complex $\mathbb Z\xrightarrow{m}\mathbb Z$ in the
   degrees $-1$ and $0$. For every complex $Y$ of abelian groups, $P\otimes Y$ is the cone of the
   multiplication $m\colon Y\to Y$. The long exact cohomology sequence of the cone splits into the
   exact sequences

   $$
   0\to H^n(Y)/mH^n(Y)\to H^n(P\otimes Y)\to\{z\in H^{n+1}(Y):mz=0\}\to0.
   $$

   This is the Künneth formula for $P$, since the only cohomology of $P$ is $\mathbb Z/m$ in degree
   $0$. If the groups $Y^n$ are free, then $P\otimes Y\to Y/mY$ is a quasi-isomorphism, and the
   sequences describe the cohomology of $Y/mY$. For $m=2$ and $Y=P$ we obtain the cohomology of the
   first paragraph.
3. The assumption on the diagonals in {prf:ref}`thm-quasi-isomorphisms-and-total-complexes` cannot be
   omitted. Let $X^{p,-p}=X^{p+1,-p}=\mathbb Z$ for all $p$, and let all other groups $X^{p,q}$ be
   zero. Let the differentials $d_1\colon X^{p,-p}\to X^{p+1,-p}$ and $d_2\colon X^{p,-p}\to X^{p,1-p}$
   be the identity of $\mathbb Z$. All rows and all columns of $X$ are acyclic. Let $e_p$ and $f_p$ be
   the generators of $X^{p,-p}$ and $X^{p+1,-p}$. The total complex has the bases $(e_p)$ in degree $0$
   and $(f_p)$ in degree $1$, and $de_p=f_p+(-1)^pf_{p-1}$. So $H^0(\mathrm{Tot}(X))=0$. The relations
   $f_p=(-1)^{p+1}f_{p-1}$ show that $H^1(\mathrm{Tot}(X))$ is an infinite cyclic group.
:::

% history

Cartan and Eilenberg define double complexes with two differentials that anticommute, and the
complex that belongs to a double complex has the sum of the two differentials (Chapter IV, Section 4
of {cite}`CartanEilenberg1956`). They apply functors of several variables to complexes and obtain
the sign in the differential of a tensor product from a general rule for the interchange of symbols
(Chapter IV, Section 5 of {cite}`CartanEilenberg1956`). In the convention of this page the two
differentials commute, and the sign belongs to the total complex. This is the convention of
Kashiwara and Schapira (Section 11.5 of {cite}`KashiwaraSchapira2006`) and of the Stacks Project
(Tag 012Y of {cite}`StacksProject`).

In 1923 Künneth calculated the Betti numbers and the torsion coefficients of a product of manifolds
(Section 1.3 of {cite}`Weibel1999`). Cartan and Eilenberg prove an exact sequence for the homology
of a tensor product of complexes if the groups $\mathrm{Tor}_1$ of the boundaries and of the
homology of the first complex with the boundaries and with the cycles of the second complex are
zero, and they show that it splits for projective complexes over hereditary rings (Chapter VI,
Theorems 3.1 and 3.2 of {cite}`CartanEilenberg1956`). {prf:ref}`thm-kunneth-formula`(1) is the
version of Mac Lane (Chapter V, Theorem 10.2 of {cite}`MacLane1995`) and of Weibel (Theorem 3.6.3 of
{cite}`Weibel1994`).

The derived functors of a functor of two variables are defined by Cartan and Eilenberg with
resolutions of both variables, so that the homology of a double complex gives them (Chapter V of
{cite}`CartanEilenberg1956`). Weibel defines $\mathrm{Tor}$ as the derived functor of one variable
and compares the two choices with the total complex of the tensor product of two resolutions, by a
lemma on double complexes with exact rows or columns that lie in a half-plane (Theorem 2.7.2 and
Lemma 2.7.3 of {cite}`Weibel1994`). The comparison of total complexes under a condition on the
iterated cohomology, without spectral sequences, is a theorem in the book of Kashiwara and Schapira
(Theorem 12.5.4 of {cite}`KashiwaraSchapira2006`).

% formalisation-note

In Mathlib double complexes are defined in `Mathlib/Algebra/Homology/HomologicalBicomplex.lean`, for
complexes of any shape. Total complexes, their symmetry, and their shifts are the subject of the
files `TotalComplex.lean`, `TotalComplexSymmetry.lean`, and `TotalComplexShift.lean` of the
directory `Mathlib/Algebra/Homology`, and the files `Bifunctor.lean`, `BifunctorHomotopy.lean`,
`BifunctorShift.lean`, `BifunctorFlip.lean`, and `BifunctorAssociator.lean` treat functors of two
variables. The monoidal structure on complexes is in `Mathlib/Algebra/Homology/Monoidal.lean`, and
functorial left resolutions of objects are in the directory
`Mathlib/Algebra/Homology/LeftResolution`. These files are by Joël Riou, the first one and
`Monoidal.lean` jointly with Kim Morrison. The derived functors of a tensor product are in
`Mathlib/CategoryTheory/Monoidal/Tor.lean` by Kim Morrison. The statements on exact sequences and
quasi-isomorphisms of total complexes, on the symmetry of the tensor product, and on the Künneth
formula are linked to files of Tau Ceti in `TauCeti/Algebra/Homology`, and those on $\mathrm{Tor}$
to files in `TauCeti/CategoryTheory/Preadditive/ModCat` and
`TauCeti/CategoryTheory/Abelian/LeftDerived`. The distinguished triangles in
{prf:ref}`thm-bifunctors-on-complexes` and the resolutions of complexes in
{prf:ref}`thm-functorial-left-resolutions` are not formalised in this form.
