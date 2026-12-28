(sec-homogenisation-of-affine-spaces)=
# The homogenisation of an affine space

The homogenisation of an affine space is a module that contains the points and the vectors of the space, and in which sums of arbitrary
multiples of points make sense. Affine maps of the space become linear maps of this module.

For example, write a point $x$ of the plane $\mathbb{R}^2$ as the column $\binom{x}{1}$ with three entries, and a vector $v$ as the column
$\binom{v}{0}$. Then the sum of a point and a vector is a point, the difference of two points is a vector, and the affine map
$x\mapsto Ax+b$ is the multiplication by a matrix:

$$
\begin{pmatrix}A&b\\0&1\end{pmatrix}\begin{pmatrix}x\\1\end{pmatrix}=\begin{pmatrix}Ax+b\\1\end{pmatrix}.
$$

The last entry is called the weight. The sum of two points has the weight $2$, and it is twice their midpoint. In an arbitrary affine
space no point and no coordinates are distinguished, and the module of this page is defined without such a choice. Over a field its
one-dimensional subspaces form a projective space, which consists of the points of the affine space and of a hyperplane at infinity.

This page contains:

* {prf:ref}`def-homogenisation-of-an-affine-space`: the homogenisation and the weight;
* {prf:ref}`thm-universal-property-of-the-homogenisation`: its structure, sums of multiples of points, and the universal property;
* {prf:ref}`thm-homogenisation-of-affine-maps`: affine maps as the linear maps that preserve the weight, and the modules that are
  homogenisations;

* {prf:ref}`prop-affine-subspaces-and-bases-in-the-homogenisation`: affine subspaces, affine bases, and the dimension;
* {prf:ref}`thm-projective-completion-of-an-affine-space`: an affine space as the complement of a hyperplane in a projective space.

**Conventions.** As on [](#sec-affine-spaces), $R$ is a ring with unit element, which need not be commutative, modules are
left modules over $R$, and every module is an affine space over itself. The letter $K$ denotes a field. Families of weights and the sums
$\sum_iw_ip_i$ are those of {prf:ref}`def-affine-combination`: only finitely many weights are different from $0$, and $\sum_iw_ip_i$
is a point if $\sum_iw_i=1$ and a vector if $\sum_iw_i=0$. Bases of modules are families. Dimensions of vector spaces and of affine spaces
are cardinal numbers, and their sums are sums of cardinals ({prf:ref}`def-cardinal-operations`). For a vector space $E$ over $K$,
the points of the projective space $\mathbb{P}(E)$ are $[x]=Kx$ with $x\neq0$ in $E$, and for a linear subspace $U$ of $E$ the projective
subspace $\mathbb{P}(U)$ is the set of the points $[x]$ with $x\neq0$ in $U$ ({prf:ref}`def-projective-space`
and {prf:ref}`def-projective-subspace`).

(sec-points-and-vectors-in-one-module)=
## Points and vectors in one module

Let $p_1,\dots,p_n$ be points of an affine space, let $w_1,\dots,w_n\in R$ be weights with an arbitrary sum $r$, and let
$\varphi(x)=\sum_iw_i(p_i-x)$ for every point $x$. As $p_i-x=(p_i-y)+(y-x)$, we have $\varphi(x)-\varphi(y)=r(y-x)$. So the vector
$\varphi(x)$ does not depend on $x$ if $r=0$, and for every $r$ the whole map $\varphi$ is determined by $r$ and by one of its values. The
pairs $(\varphi,r)$ with this property serve as the sums of multiples of points, for every weight $r$.

:::{prf:definition} Homogenisation of an affine space
:label: def-homogenisation-of-an-affine-space

Let $P$ be an affine space over the module $V$. The *homogenisation* $\hat P$ of $P$ is the set of all pairs $(\varphi,r)$ of a map
$\varphi\colon P\to V$ and an element $r\in R$ such that

$$
\varphi(x)-\varphi(y)=r(y-x)\qquad\text{for all }x,y\in P.
$$

It is a module with the operations $(\varphi,r)+(\psi,s)=(\varphi+\psi,r+s)$ and $s(\varphi,r)=(s\varphi,sr)$, where maps are added and
multiplied by $s$ pointwise. The *weight* of $(\varphi,r)$ is $r$, and the linear map $\omega\colon\hat P\to R$,
$\omega(\varphi,r)=r$, is the *weight* of $\hat P$. For $p\in P$ and $v\in V$ let

$$
\hat p=\bigl(x\mapsto p-x,\ 1\bigr)\in\hat P\qquad\text{and}\qquad\bar v=\bigl(x\mapsto v,\ 0\bigr)\in\hat P .
$$

For a subset $X$ of $V$ we write $\overline X=\{\bar v:v\in X\}$.
:::

The operations do not lead out of $\hat P$, because the condition is additive and $s(r(y-x))=(sr)(y-x)$. We have $\hat p\in\hat P$ because
$(p-x)-(p-y)=y-x$. The element $r$ has to be a part of the pair: if $V=0$, then all pairs have the same first member. If $P=V$ is a module
and $R\neq0$, then an element $v$ of $V$ is a point and also a vector, and $\hat v\neq\bar v$. Over the zero ring $\hat P=0$.

:::{prf:theorem} Structure and universal property of the homogenisation
:label: thm-universal-property-of-the-homogenisation

Let $P$ be an affine space over the module $V$, and let $\omega$ be the weight of $\hat P$.

1. The map $v\mapsto\bar v$ from $V$ to $\hat P$ is linear and injective. The map $p\mapsto\hat p$ from $P$ to $\hat P$ is affine and
   injective, and its linear part is $v\mapsto\bar v$. So $\widehat{p+v}=\hat p+\bar v$ and $\hat q-\hat p=\overline{q-p}$ for $p,q\in P$ and
   $v\in V$. For every $o\in P$ the map

   $$
   V\times R\to\hat P,\qquad(v,r)\mapsto\bar v+r\hat o,
   $$

   is an isomorphism of modules, and its inverse is $(\varphi,r)\mapsto(\varphi(o),r)$. The elements $\hat p$ with $p\in P$ generate the
   module $\hat P$.
1. An element of $\hat P$ has the weight $0$ if and only if it is $\bar v$ for some $v\in V$, and it has the weight $1$ if and only if
   it is $\hat p$ for some $p\in P$. If the weight $c$ of $x\in\hat P$ is a unit of $R$, then $x=c\hat p$ for exactly one $p\in P$.
1. Let $(p_i)_{i\in I}$ be a family of points of $P$, and let $(w_i)_{i\in I}$ be a family of weights with the sum $r$. Then
   $\sum_iw_i\hat p_i$ has the weight $r$. It is $\hat q$ with the point $q=\sum_iw_ip_i$ if $r=1$, and $\bar v$ with the vector
   $v=\sum_iw_ip_i$ if $r=0$. If $r$ is a unit, then it is $r\hat q$ with $q=\sum_ir^{-1}w_ip_i$.
1. Let $W$ be a module. For every affine map $f\colon P\to W$ there is exactly one linear map $F\colon\hat P\to W$ with
   $F(\hat p)=f(p)$ for all $p\in P$. We have

   $$
   F(\bar v)=\vec f(v)\qquad\text{and}\qquad F(\varphi,r)=\vec f(\varphi(o))+rf(o)
   $$

   for $v\in V$, $(\varphi,r)\in\hat P$, and every $o\in P$. The map $f\mapsto F$ is an isomorphism from the additive group of the affine
   maps from $P$ to $W$ to the additive group of the linear maps from $\hat P$ to $W$. It takes the constant map with the value $1\in R$ to
   $\omega$.
1. Let $M$ be a module and $j\colon P\to M$ an affine map with the following property: for every module $W$ and every affine map
   $f\colon P\to W$ there is exactly one linear map $F\colon M\to W$ with $F\circ j=f$. Then there is exactly one linear map
   $\hat P\to M$ that takes $\hat p$ to $j(p)$ for all $p\in P$, and it is an isomorphism.
:::

:::{prf:proof}
(1) The map $v\mapsto\bar v$ is linear. It is injective, because $P\neq\emptyset$ and the map $x\mapsto v$ has the value $v$. As
$(p+v)-x=(p-x)+v$, we have $\widehat{p+v}=\hat p+\bar v$. So $p\mapsto\hat p$ is affine with the linear part $v\mapsto\bar v$, and it is
injective by {prf:ref}`prop-linear-parts-of-affine-maps`(3). The formula for $\hat q-\hat p$ is the case $v=q-p$. Let $o\in P$. The
map $\alpha(v,r)=\bar v+r\hat o$ from $V\times R$ to $\hat P$ and the map $\beta(\varphi,r)=(\varphi(o),r)$ in the other direction are
linear, and $\beta(\alpha(v,r))=(v+r(o-o),r)=(v,r)$. If $\beta(\varphi,r)=0$, then $r=0$ and $\varphi(o)=0$, so
$\varphi(x)=\varphi(o)+r(o-x)=0$ for all $x\in P$. So $\beta$ is injective, and $\alpha$ and $\beta$ are inverse to each other. As
$\bar v=\widehat{o+v}-\hat o$, all elements $\bar v+r\hat o$ are in the submodule that is generated by the elements $\hat p$.

(2) We have $\omega(\bar v)=0$ and $\omega(\hat p)=1$. Let $x\in\hat P$ and $o\in P$. By (1) $x=\bar v+r\hat o$ with $r=\omega(x)$ and
$v\in V$. If $r=0$, then $x=\bar v$, and if $r=1$, then $x=\widehat{o+v}$. If $c=\omega(x)$ is a unit, then $c^{-1}x$ has the weight $1$. So
$c^{-1}x=\hat p$ for some $p$, and there is only one such $p$ by (1).

(3) The weight is linear, so $\sum_iw_i\hat p_i$ has the weight $r$. Its first member has the value $u=\sum_iw_i(p_i-o)$ at $o\in P$. By
(1) the element is $\bar u+r\hat o$. This is $\widehat{o+u}$ if $r=1$, and $\bar u$ if $r=0$. By {prf:ref}`def-affine-combination`
the point $o+u$ in the first case and the vector $u$ in the second one are $\sum_iw_ip_i$. If $r$ is a unit, then the weights $r^{-1}w_i$
have the sum $1$, so $r^{-1}\sum_iw_i\hat p_i=\hat q$ with $q=\sum_ir^{-1}w_ip_i$.

(4) By (1) the elements $\hat p$ generate $\hat P$, so there is at most one such $F$. Let $o\in P$, and let
$F(\varphi,r)=\vec f(\varphi(o))+rf(o)$. This map is linear, and $F(\hat p)=\vec f(p-o)+f(o)=f(p)$ for all $p\in P$. As $F$ is unique, the
formula gives the same map for every $o$. The equation $F(\bar v)=\vec f(v)$ is a special case. The sum of two affine maps $f$ and $f'$ from
$P$ to $W$ is affine, with the linear part $\vec f+\vec f'$, and it is extended by the sum of the linear maps that belong to $f$ and $f'$.
So $f\mapsto F$ is a homomorphism. It is injective because $f(p)=F(\hat p)$. If $F\colon\hat P\to W$ is a linear map, then
$f(p)=F(\hat p)$ defines an affine map by {prf:ref}`prop-linear-parts-of-affine-maps`(2), and $F$ belongs to $f$. Finally
$\omega(\hat p)=1$ for all $p\in P$.

(5) By (4) there is exactly one linear map $J\colon\hat P\to M$ with $J(\hat p)=j(p)$ for all $p$. By the property of $M$ there is a linear
map $I\colon M\to\hat P$ with $I(j(p))=\hat p$ for all $p$. The map $I\circ J$ fixes all elements $\hat p$, so it is the identity by (1). As
$J\circ I\circ j=j$, the map $J\circ I$ is the identity of $M$ by the uniqueness for $W=M$ and $f=j$. So $J$ is an isomorphism.
:::

If $R$ is commutative, then $f\mapsto F$ in (4) is an isomorphism of modules. For $P=R^n$ and $o=0$ the isomorphism in (1) identifies
$\hat P$ with $R^{n+1}$, and it takes $\hat x$ to $(x,1)$ and $\bar v$ to $(v,0)$. Over a field, (2) says that every element of $\hat P$
is either a vector $\bar v$ or a multiple $c\hat p$ of a point with $c\neq0$. Over $R=\mathbb{Z}$ this fails: for $P=\mathbb{Z}$ the
element $\bar1+2\hat0$ corresponds to $(1,2)$, and it has the weight $2$, but the elements $2\hat p$ correspond to $(2p,2)$.

(sec-homogenisation-and-affine-maps)=
## Affine maps

:::{prf:theorem} Homogenisation of affine maps
:label: thm-homogenisation-of-affine-maps

Let $P$, $P'$, and $P''$ be affine spaces over the modules $V$, $V'$, and $V''$, and let $\omega$ and $\omega'$ be the weights of $\hat P$
and $\hat P'$.

1. For every affine map $f\colon P\to P'$ there is exactly one linear map $\hat f\colon\hat P\to\hat P'$ with
   $\hat f(\hat p)=\widehat{f(p)}$ for all $p\in P$. We have $\hat f(\bar v)=\overline{\vec f(v)}$ for $v\in V$, and
   $\omega'\circ\hat f=\omega$. For $P'=P$ and $f=\mathrm{id}_P$ the map $\hat f$ is the identity, and $\widehat{h\circ f}=\hat h\circ\hat f$
   for every affine map $h\colon P'\to P''$.
1. The map $f\mapsto\hat f$ is a bijection from the set of the affine maps from $P$ to $P'$ to the set of the linear maps
   $F\colon\hat P\to\hat P'$ with $\omega'\circ F=\omega$.
1. The map $\hat f$ is injective, surjective, or bijective if and only if $f$ has the same property. The map $f\mapsto\hat f$ is an
   isomorphism from the affine group $\operatorname{GA}(P)$ to the group of all $g\in\operatorname{GL}(\hat P)$ with $\omega\circ g=\omega$.
1. Let $M$ be a module, and let $\lambda\colon M\to R$ be a surjective linear map. Then $A=\lambda^{-1}(1)$ is an affine space over
   $\ker\lambda$ with the addition of $M$. There is exactly one linear map $\hat A\to M$ that takes $\hat a$ to $a$ for all $a\in A$. It is
   an isomorphism, it takes $\bar v$ to $v$ for $v\in\ker\lambda$, and its composition with $\lambda$ is the weight of $\hat A$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-universal-property-of-the-homogenisation`(1) and {prf:ref}`prop-linear-parts-of-affine-maps`(2) the map
$p\mapsto\widehat{f(p)}$ from $P$ to $\hat P'$ is affine with the linear part $v\mapsto\overline{\vec f(v)}$. So
{prf:ref}`thm-universal-property-of-the-homogenisation`(4) gives the unique map $\hat f$ and its values at the elements $\bar v$. The
linear maps $\omega'\circ\hat f$ and $\omega$ have the value $1$ at every $\hat p$, so they are equal, because these elements generate
$\hat P$. In the same way $\mathrm{id}_{\hat P}$ and $\hat h\circ\hat f$ have the property that determines the homogenisations of
$\mathrm{id}_P$ and of $h\circ f$.

(2) The map is injective, because $\widehat{f(p)}=\hat f(\hat p)$ determines the point $f(p)$. Let $F$ be a linear map with $\omega'\circ
F=\omega$. By {prf:ref}`thm-universal-property-of-the-homogenisation`(2) there are, for $p\in P$ and $v\in V$, exactly one point
$f(p)\in P'$ and exactly one vector $g(v)\in V'$ with $F(\hat p)=\widehat{f(p)}$ and $F(\bar v)=\overline{g(v)}$. The map $g$ is linear,
because $F$ is linear and $v'\mapsto\overline{v'}$ is linear and injective. From

$$
\widehat{f(p+v)}=F(\hat p+\bar v)=\widehat{f(p)}+\overline{g(v)}=\widehat{f(p)+g(v)}
$$

we get $f(p+v)=f(p)+g(v)$. So $f$ is affine, and $F=\hat f$ by (1).

(3) Let $o\in P$. By {prf:ref}`thm-universal-property-of-the-homogenisation`(1) every element of $\hat P$ is $\bar v+r\hat o$ with
unique $v\in V$ and $r\in R$, and every element of $\hat P'$ is $\overline{v'}+r\widehat{f(o)}$ with unique $v'\in V'$ and $r\in R$. As
$\hat f(\bar v+r\hat o)=\overline{\vec f(v)}+r\widehat{f(o)}$, the map $\hat f$ is injective, surjective, or bijective if and only if
$\vec f$ is. By {prf:ref}`prop-linear-parts-of-affine-maps`(3) the same holds for $f$. By (1) and (2) this gives the statement on
$\operatorname{GA}(P)$.

(4) As $\lambda$ is surjective, $A$ is not empty. If $a\in A$ and $v\in\ker\lambda$, then $a+v\in A$, and the difference of two elements
of $A$ is in $\ker\lambda$. So $A$ is an affine space over $\ker\lambda$. The inclusion of $A$ in $M$ is affine, and its linear part is
the inclusion of $\ker\lambda$. By {prf:ref}`thm-universal-property-of-the-homogenisation`(4) there is exactly one linear map
$F\colon\hat A\to M$ with $F(\hat a)=a$ for all $a\in A$, and $F(\bar v)=v$ for $v\in\ker\lambda$. The map $\lambda\circ F$ has the value
$1$ at every $\hat a$, so it is the weight of $\hat A$. Let $o\in A$. For $v\in\ker\lambda$ and $r\in R$ we have $F(\bar v+r\hat o)=v+ro$
and $\lambda(v+ro)=r$. If $v+ro=0$, then $r=0$ and $v=0$. If $m\in M$ and $r=\lambda(m)$, then $m-ro\in\ker\lambda$, so $m$ is in the
image of $F$. Hence $F$ is an isomorphism.
:::

Let $R$ be commutative, let $P=R^n$ and $P'=R^m$, with columns as elements, and let $f(x)=Ax+b$. If we identify $\hat P$ with $R^{n+1}$
and $\hat P'$ with $R^{m+1}$ as above, then $\hat f$ is the multiplication by the matrix $\begin{pmatrix}A&b\\0&1\end{pmatrix}$. By (3)
the affine group of $R^n$ is isomorphic to the group of the invertible matrices of size $n+1$ with the last row $(0,\dots,0,1)$.

The items (1), (2), and (4) can be summarised as follows. The construction $P\mapsto(\hat P,\omega)$ is an equivalence of categories
({prf:ref}`def-equivalence-of-categories`) from the affine spaces over modules over $R$, with the affine maps, to the pairs
$(M,\lambda)$ of a module $M$ and a surjective linear map $\lambda\colon M\to R$, with the linear maps $F\colon M\to M'$ such that
$\lambda'\circ F=\lambda$.

(sec-homogenisation-subspaces-and-dimension)=
## Subspaces, bases, and the dimension

:::{prf:proposition} Affine subspaces and bases in the homogenisation
:label: prop-affine-subspaces-and-bases-in-the-homogenisation

Let $P$ be an affine space over the module $V$. For a nonempty affine subspace $S$ of $P$ let $U_S$ be the submodule of $\hat P$ that is
generated by the elements $\hat p$ with $p\in S$.

1. If $S$ is a nonempty affine subspace of $P$ and $p\in S$, then $U_S=\overline{\operatorname{dir}(S)}+R\hat p$. The map $S\mapsto
   U_S$ is a bijection from the set of the nonempty affine subspaces of $P$ to the set of the submodules of $\hat P$ that contain an
   element of weight $1$. We have

   $$
   S=\{p\in P:\hat p\in U_S\}\qquad\text{and}\qquad\operatorname{dir}(S)=\{v\in V:\bar v\in U_S\}.
   $$
1. Let $S$ be a nonempty affine subspace of $P$, regarded as an affine space over $\operatorname{dir}(S)$, with the inclusion
   $\iota\colon S\to P$. The linear map $\hat\iota\colon\hat S\to\hat P$ is injective, and its image is $U_S$.
1. A family $(p_i)_{i\in I}$ of points of $P$ is affinely independent if and only if the family $(\hat p_i)_{i\in I}$ in $\hat P$ is
   linearly independent. If $I\neq\emptyset$ and $S=\operatorname{aff}(\{p_i:i\in I\})$, then $(\hat p_i)_{i\in I}$ generates the module
   $U_S$.
1. Let $I\neq\emptyset$. A family $(p_i)_{i\in I}$ of points of $P$ is an affine basis of $P$ if and only if $(\hat p_i)_{i\in I}$ is a
   basis of $\hat P$. In this case the coefficients of $\hat p$ with respect to this basis are the barycentric coordinates of $p$, for
   every $p\in P$. If $(b_j)_{j\in J}$ is a basis of $V$ and $o\in P$, then the elements $\bar b_j$ with $j\in J$ and $\hat o$ form a basis
   of $\hat P$.
1. Let $R=K$ be a field. Then $\dim\hat P=\dim P+1$, and $\dim U_S=\dim S+1$ for every nonempty affine subspace $S$ of $P$.
:::

:::{prf:proof}
(1) For $q\in S$ we have $\hat q=\hat p+\overline{q-p}$, and by {prf:ref}`prop-affine-subspaces-and-directions`(1)
$\operatorname{dir}(S)$ is the set of these vectors $q-p$, and $S=p+\operatorname{dir}(S)$. This gives
$U_S=\overline{\operatorname{dir}(S)}+R\hat p$. The element $\bar w+r\hat p$ with $w\in\operatorname{dir}(S)$ has the weight $r$. So
$\bar v\in U_S$ if and only if $v\in\operatorname{dir}(S)$, and $\hat q\in U_S$ if and only if $\hat q=\hat p+\bar w$ for some
$w\in\operatorname{dir}(S)$, that is, $q\in S$. These are the two equations, and the first one shows that the map is injective.

Let $U$ be a submodule of $\hat P$ that contains an element of weight $1$. By {prf:ref}`thm-universal-property-of-the-homogenisation`(2)
this element is $\hat p$ for some $p\in P$. The set $W=\{v\in V:\bar v\in U\}$ is a submodule of $V$, and $S=p+W$ is an affine subspace with
the direction $W$ by {prf:ref}`prop-affine-subspaces-and-directions`(1). So $U_S=\overline W+R\hat p\subseteq U$. If $x\in U$ has the
weight $r$, then $x-r\hat p$ is an element of $U$ of weight $0$. So it is in $\overline W$, and $x\in U_S$. Hence $U=U_S$.

(2) By {prf:ref}`thm-homogenisation-of-affine-maps`(3) $\hat\iota$ is injective. The module $\hat S$ is generated by the
homogenisations of the points $p\in S$, and $\hat\iota$ takes them to the elements $\hat p\in\hat P$, which generate $U_S$.

(3) Let $(u_i)_{i\in I}$ be a family of weights. By {prf:ref}`thm-universal-property-of-the-homogenisation`(3) the element
$\sum_iu_i\hat p_i$ is $0$ if and only if $\sum_iu_i=0$ and $\sum_iu_ip_i=0$. This gives the first statement. Let $I\neq\emptyset$, and
let $U$ be the submodule that is generated by $(\hat p_i)_{i\in I}$. It is contained in $U_S$, and it contains elements of weight $1$. So
by (1) $U=U_T$, where $T=\{p\in P:\hat p\in U\}$ is an affine subspace that contains all $p_i$. By {prf:ref}`prop-affine-span`(1)
$S\subseteq T$, and so $U_S\subseteq U_T=U$.

(4) By (3) and (1) $(\hat p_i)_{i\in I}$ generates $\hat P=U_P$ if and only if the affine span of the points $p_i$ is $P$. Together with (3)
this gives the first statement. If $\lambda_i(p)$ are the barycentric coordinates of $p$, then $p=\sum_i\lambda_i(p)p_i$ is an affine
combination, and $\hat p=\sum_i\lambda_i(p)\hat p_i$ by {prf:ref}`thm-universal-property-of-the-homogenisation`(3). The last statement
follows from the isomorphism $V\times R\to\hat P$ of {prf:ref}`thm-universal-property-of-the-homogenisation`(1).

(5) As $V$ has a basis by {prf:ref}`thm-existence-of-bases`, the first equation follows from the last statement in (4). The second one
is the first one for the affine space $S$ over $\operatorname{dir}(S)$, because $\hat S$ is isomorphic to $U_S$ by (2).
:::

The coefficients of $c\hat p$ with respect to the basis in (4) are $c\lambda_i(p)$, and they have the sum $c$. The coefficients of a
vector $\bar v$ have the sum $0$. If $I=\emptyset$, the first statement in (4) is still true for $R\neq0$, since then $\hat P\neq0$. But
over the zero ring the empty family is a basis of $\hat P=0$, and it is not an affine basis. A submodule of $\hat P$ without an element of
weight $1$ belongs to no nonempty affine subspace. Over a field these are the subspaces of $\overline V$. Over $\mathbb{Z}$ there are
others, for example the submodule of all elements of even weight.

(sec-projective-completion-of-an-affine-space)=
## The projective completion

:::{prf:theorem} The projective completion of an affine space
:label: thm-projective-completion-of-an-affine-space

Let $P$ be an affine space over the vector space $V$ over $K$. The projective space $\mathbb{P}(\hat P)$ is the *projective
completion* of $P$, and $P_\infty=\mathbb{P}(\overline V)$ is its *hyperplane at infinity*.

1. The set $P_\infty$ is a hyperplane of $\mathbb{P}(\hat P)$, and $p\mapsto[\hat p]$ is a bijection from $P$ to
   $\mathbb{P}(\hat P)\setminus P_\infty$.
1. For a nonempty affine subspace $S$ of $P$ let $\tilde S$ be the span of the points $[\hat p]$ with $p\in S$. The map
   $S\mapsto\tilde S$ is a bijection from the set of the nonempty affine subspaces of $P$ to the set of the projective subspaces of
   $\mathbb{P}(\hat P)$ that are not contained in $P_\infty$. We have

   $$
   S=\{p\in P:[\hat p]\in\tilde S\}\qquad\text{and}\qquad\tilde S\cap P_\infty=\mathbb{P}\bigl(\overline{\operatorname{dir}(S)}\bigr).
   $$

   If $\dim S$ is finite, then $\dim\tilde S=\dim S$. Two nonempty affine subspaces $S$ and $T$ are parallel if and only if
   $\tilde S\cap P_\infty=\tilde T\cap P_\infty$.
1. The map $f\mapsto\mathbb{P}(\hat f)$ is an isomorphism from $\operatorname{GA}(P)$ to the group of those maps $\mathbb{P}(g)$ with
   $g\in\operatorname{GL}(\hat P)$ that take $P_\infty$ onto itself.
1. Let $E$ be a vector space over $K$, and let $H$ be a linear subspace with $\dim(E/H)=1$. There is a linear map $\lambda\colon E\to
   K$ with the kernel $H$. For every such $\lambda$ the set $A=\lambda^{-1}(1)$ is an affine space over $H$, and $a\mapsto[a]$ is a
   bijection from $A$ to $\mathbb{P}(E)\setminus\mathbb{P}(H)$. So $\mathbb{P}(E)\setminus\mathbb{P}(H)$ is an affine space over $H$ with

   $$
   [a]+h=[a+h]\qquad\text{for }a\in A\text{ and }h\in H.
   $$

   If $\lambda'$ is another linear map with the kernel $H$, then $\lambda'=c\lambda$ with $c\in K^\times$. The identity map of
   $\mathbb{P}(E)\setminus\mathbb{P}(H)$ is then an affine isomorphism from the affine space that belongs to $\lambda'$ to the one that
   belongs to $\lambda$, and its linear part is $h\mapsto ch$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-universal-property-of-the-homogenisation`(2) $\overline V$ is the kernel of the weight $\omega\colon\hat P\to K$,
which is surjective. So $\hat P/\overline V$ has the dimension $1$, and a point $[x]$ is in $P_\infty$ if and only if $\omega(x)=0$. In
particular $[\hat p]\notin P_\infty$ for $p\in P$. If $\omega(x)\neq0$, then $x=\omega(x)\hat p$ for some $p\in P$ by the same item, and
$[x]=[\hat p]$. If $[\hat p]=[\hat q]$, then $\hat q=c\hat p$ with $c\in K$. The weights give $c=1$, and $p=q$ by
{prf:ref}`thm-universal-property-of-the-homogenisation`(1).

(2) By {prf:ref}`thm-projective-subspaces-and-linear-subspaces`(3) $\tilde S=\mathbb{P}(U_S)$, where $U_S$ is the linear subspace of
{prf:ref}`prop-affine-subspaces-and-bases-in-the-homogenisation`. By {prf:ref}`thm-projective-subspaces-and-linear-subspaces`(1)
the projective subspaces that are not contained in $P_\infty$ are the sets $\mathbb{P}(U)$ with a linear subspace $U\not\subseteq\overline
V$, and $U$ is determined by $\mathbb{P}(U)$. As $\overline V=\ker\omega$ and $K$ is a field, $U\not\subseteq\overline V$ means that $U$
contains an element of weight $1$. So {prf:ref}`prop-affine-subspaces-and-bases-in-the-homogenisation`(1) gives the bijection and
the first equation. It also gives $U_S\cap\overline V=\overline{\operatorname{dir}(S)}$, and hence the second equation by
{prf:ref}`thm-projective-subspaces-and-linear-subspaces`(3). If $\dim S$ is finite, then $\dim\tilde S=\dim U_S-1=\dim S$ by
{prf:ref}`prop-affine-subspaces-and-bases-in-the-homogenisation`(5). By {prf:ref}`prop-affine-subspaces-and-directions`(4)
$S$ and $T$ are parallel if and only if $\operatorname{dir}(S)=\operatorname{dir}(T)$. As $v\mapsto\bar v$ is injective, this holds if and
only if $\overline{\operatorname{dir}(S)}=\overline{\operatorname{dir}(T)}$, and by
{prf:ref}`thm-projective-subspaces-and-linear-subspaces`(1) if and only if $\tilde S\cap P_\infty=\tilde T\cap P_\infty$.

(3) Let $f\in\operatorname{GA}(P)$. By {prf:ref}`thm-homogenisation-of-affine-maps`(1) and (3) $\hat f\in\operatorname{GL}(\hat P)$ and
$\hat f(\overline V)=\overline{\vec f(V)}=\overline V$. So $\mathbb{P}(\hat f)$ takes $P_\infty$ onto itself by
{prf:ref}`thm-projective-subspaces-and-linear-subspaces`(4). By {prf:ref}`prop-projective-maps`(2) the map
$f\mapsto\mathbb{P}(\hat f)$ is a homomorphism. It is injective by (1), because $\mathbb{P}(\hat f)([\hat p])=[\widehat{f(p)}]$.
Conversely, let $g\in\operatorname{GL}(\hat P)$, and let $\mathbb{P}(g)$ take $P_\infty$ onto itself. Then $g(\overline V)=\overline V$.
Let $o\in P$ and $c=\omega(g(\hat o))$. We have $\hat o\notin\overline V$, so $g(\hat o)\notin\overline V$ and $c\neq0$. The linear maps
$\omega\circ g$ and $c\,\omega$ agree on $\overline V$ and at $\hat o$. So they are equal by
{prf:ref}`thm-universal-property-of-the-homogenisation`(1), and $\omega\circ(c^{-1}g)=\omega$. By
{prf:ref}`thm-homogenisation-of-affine-maps`(3) there is $f\in\operatorname{GA}(P)$ with $\hat f=c^{-1}g$, and
$\mathbb{P}(\hat f)=\mathbb{P}(g)$ by {prf:ref}`prop-projective-maps`(3).

(4) The composition of the quotient map $E\to E/H$ and an isomorphism $E/H\to K$ is a linear map with the kernel $H$. Let $\lambda$ be a
linear map with the kernel $H$. It is not $0$, so it is surjective. By {prf:ref}`thm-homogenisation-of-affine-maps`(4) the set $A$ is
an affine space over $H$, and there is an isomorphism $F\colon\hat A\to E$ with $F(\hat a)=a$ for $a\in A$ and $F(\overline H)=H$. So
$\mathbb{P}(F)$ is a bijection from $\mathbb{P}(\hat A)$ to $\mathbb{P}(E)$ that takes $\mathbb{P}(\overline H)$ to $\mathbb{P}(H)$ and
$[\hat a]$ to $[a]$. By (1) for the affine space $A$ the map $a\mapsto[a]$ is a bijection from $A$ to
$\mathbb{P}(E)\setminus\mathbb{P}(H)$.

Let $\lambda'$ have the kernel $H$ as well, let $a\in A$, and let $c=\lambda'(a)$. Then $c\neq0$, because $a\notin H$. The maps $\lambda'$
and $c\lambda$ agree on $H$ and at $a$, and every $x\in E$ is the sum of $\lambda(x)a$ and an element of $H$. So $\lambda'=c\lambda$. Let
$b\in E$ with $\lambda'(b)=1$, and let $h\in H$. Then $cb\in A$, because $\lambda(cb)=c\lambda(b)=1$. In the affine space of $\lambda'$
the sum of the point $[b]$ and $h$ is $[b+h]=[cb+ch]$. This is the sum of $[cb]=[b]$ and $ch$ in the affine space of $\lambda$. So the
identity map is affine with the linear part $h\mapsto ch$.
:::

For $P=K^2$ the points of the projective completion are the points $[x_1,x_2,1]$ and the points $[v_1,v_2,0]$ of the line at infinity, and
for $K=\mathbb{R}$ this is the example at the beginning of [](#sec-projective-spaces). By (2) the points at infinity correspond to the
classes of parallel lines of $P$: every line $L$ of $P$ has the point $\mathbb{P}(\overline{\operatorname{dir}(L)})$ at infinity. If
$(p_0,\dots,p_n)$ is an affine basis of $P$, then by {prf:ref}`prop-affine-subspaces-and-bases-in-the-homogenisation`(4) the
barycentric coordinates of a point $p$ are homogeneous coordinates of $[\hat p]$ with respect to the basis $(\hat p_0,\dots,\hat p_n)$. Here
$P_\infty$ is the set of the points whose coordinates have the sum $0$.

The affine space in (4) depends on $\lambda$ only by a factor of the vectors. So the affine subspaces of
$\mathbb{P}(E)\setminus\mathbb{P}(H)$, their parallelism, and the affine maps to and from this space do not depend on the choice of
$\lambda$. By {prf:ref}`def-projective-linear-groups` and {prf:ref}`prop-projective-maps`(3) the group in (3) is isomorphic
to the stabiliser of $P_\infty$ in $\operatorname{PGL}(\hat P)$. For example, $\mathbb{P}^2(\mathbb{F}_3)$ has $13$ points, $4$ of them on
the line at infinity. The group $\operatorname{PGL}_3(\mathbb{F}_3)$ has $5616$ elements, and the stabiliser of a line has $9\cdot48=432$
elements, as many as the affine group of the plane $\mathbb{F}_3^2$.

% history

In 1827 Möbius assigned to points $A,B,C,\dots$ with coefficients $a,b,c,\dots$ a point $S$, their centre of gravity, if the sum of the
coefficients is not $0$. It has the property that $a\cdot AA'+b\cdot BB'+\dots=(a+b+\dots)\cdot SS'$ for the segments that a plane cuts
off from parallel lines through these points. If the sum of the coefficients is $0$, then the centre of gravity is infinitely distant in a
certain direction, except when one of the points is the centre of gravity of the others. In this case there is none (Sections 8 to 10, pp. 9–13 of {cite}`Moebius1827`). By {prf:ref}`thm-universal-property-of-the-homogenisation`(3) these are the cases in which the sum in
the homogenisation has a weight $r\neq0$, is a vector $\bar v\neq0$, or is $0$.

Grassmann made such sums into quantities in 1844. The deviation of a system of points with weights from a point $\varrho$ is for him the
sum of the multiples of the vectors from $\varrho$ to the points, and two systems represent the same quantity if their deviations from
every point are equal. He defined the sum of these quantities and their multiples by numbers (Sections 94 to 97, pp. 131–137 of {cite}`Grassmann1844`). This is {prf:ref}`def-homogenisation-of-an-affine-space` with real numbers. He showed that a quantity
is a multiple of a point if its weight is not $0$, and that it can be regarded as a vector if its weight is $0$ (Sections 98 and 99, pp. 137–139 of {cite}`Grassmann1844`). In a footnote he added that his formula represents a quantity of weight $0$ as an infinitely distant element
with the weight $0$, if one admits the division by $0$ (Section 99, p. 139 of {cite}`Grassmann1844`). He remarked that the addition of
multiples of points is in the book of Möbius, but not the sum as one quantity if the weights have the sum $0$ (Section 104, p. 146 of {cite}`Grassmann1844`). In 1862 he treated the points and vectors of space again, now with four units, a point and three vectors
(No. 216, pp. 142–143, and No. 222, pp. 146–147 of {cite}`Grassmann1862`). There a point at infinity is a direction, so that parallel lines
have a point at infinity in common and parallel planes a line at infinity, and all of these points lie in a plane at infinity
(No. 228, pp. 152–153 of {cite}`Grassmann1862`).

In the second volume of the book of Veblen and Young, from 1918, a Euclidean space is defined as a projective space without the points of
one hyperplane, which is called the singular one or the one at infinity (Section 28, p. 58 of {cite}`VeblenYoung1918`). The affine group of a
plane is the group of the projective collineations that take this set to itself (Section 35, pp. 71–72 of {cite}`VeblenYoung1918`). In 1957
Artin deleted a line from the projective plane over a skew field, found the coordinates of the remaining points, and showed that lines which
meet on the deleted line become parallel (pp. 98–99 of {cite}`Artin1957`).

Gallier's book of 1999 constructs the vector space $\hat P$ for a real affine space from translations and dilatations. It proves the
universal property and gives the matrices of affine maps (Sections 10.1 to 10.3, pp. 369–383 of {cite}`Gallier1999`). According to this book
the same space is constructed by Berger with vector fields, where the point $a$ with the weight $\lambda$ is the field
$x\mapsto\lambda(a-x)$, and by Ramshaw with symmetric tensor powers (pp. 370–371 of {cite}`Gallier1999`). The dissertation of Martín Grillo of
2006 calls $\hat P$ the vector hull of $P$ and treats it over every field and in every dimension (Chapter 5, pp. 65–82 of {cite}`MartinGrillo2006`). If $P$ has more than one point, the elements of $\hat P$ are described there as the affine maps from $P$ to
$V$ whose linear part is a multiple of the identity (Section 5.4, pp. 77–79 of {cite}`MartinGrillo2006`). They are the maps $\varphi$ of
{prf:ref}`def-homogenisation-of-an-affine-space`. In the review of the literature the first appearance that is known to the author
is an exercise in the edition of 1962 of the second chapter of Bourbaki's *Algèbre*, where the vector space is a quotient of the
vector space that has the points of $P$ as a basis. According to this review, the constant vector fields and the fields
$x\mapsto\lambda(a-x)$ are also in books of Frenkel from 1973 and of Berger from 1977 (Section 5.5, pp. 80–81 of {cite}`MartinGrillo2006`).

The second edition of another book of Gallier, from 2011, repeats the construction (Chapter 4, pp. 85–101 of {cite}`Gallier2011`) and adds the
projective completion with a universal property of it (Section 5.6, pp. 126–133 of {cite}`Gallier2011`). It says that the affine structure on
the complement of a hyperplane $\mathbb{P}(H)$ depends only on $H$ (Lemma 5.8, p. 128 of {cite}`Gallier2011`). By
{prf:ref}`thm-projective-completion-of-an-affine-space`(4) this is true up to the factor $c$ of the vectors. The text of Gallier and
Quaintance contains the same chapters (Chapter 25, pp. 855–872, and Sections 26.7 and 26.8, pp. 919–927 of {cite}`GallierQuaintance2026`).
Cameron states that the group of the collineations of the affine space over a skew field is the stabiliser of a hyperplane in the group of
the collineations of the projective space (Theorem 1.9, p. 12 of {cite}`Cameron2015`). The text of Gallier and Quaintance is a manuscript, and
Cameron's text consists of lecture notes published by the author on the web. These two texts and the dissertation of Martín Grillo are not
refereed publications.

% formalisation-note

The links to Mathlib for {prf:ref}`def-homogenisation-of-an-affine-space` and the first two theorems go to the file
`Mathlib/LinearAlgebra/AffineSpace/Homogenization.lean` (Attila Gáspár). There the homogenisation of $P$ is the product
$V\times R$ together with an arbitrary point of $P$ that serves as the origin, and later statements use only the maps that are written
$v\mapsto\bar v$ and $p\mapsto\hat p$ on this page. By {prf:ref}`thm-universal-property-of-the-homogenisation`(1) this gives the same
module up to an isomorphism that is compatible with both maps. The file, which also calls the module the vector hull of $P$, contains the
universal property, the weight, and the homogenisation of affine maps. It does not contain that every linear map preserving the weight
comes from an affine map, nor statements on affine subspaces, affine bases, the dimension, or projective spaces. The projective completion
of the affine space $K$ is in the file `Mathlib/Topology/Compactification/OnePoint/ProjectiveLine.lean` (Bjørn Kjos-Hanssen and
Oliver Nash), where the points of $\mathbb{P}^1(K)$ are the elements of $K$ and one further point $\infty$. The links to Tau Ceti go to
`TauCeti/LinearAlgebra/Projectivization/AffineChart.lean` (The Tau Ceti contributors), where the points of a projective space
with a nonzero $i$-th homogeneous coordinate are identified with the points of $K^n$, and to
`TauCeti/Topology/Algebra/ContinuousAffineMap.lean` (Codex, adapted from the library Mei), where a continuous affine map from
$V$ to $W$ is extended to a linear map from $V\times R$ to $W$.
