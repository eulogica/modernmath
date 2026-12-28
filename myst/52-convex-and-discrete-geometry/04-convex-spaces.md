(sec-convex-spaces)=
# Convex spaces

A convex space is a set in which every finite family of points has a weighted mean for all nonnegative weights with the sum $1$, and in
which these means satisfy the equations that hold for the points of a convex set in a vector space. A surrounding vector space is not part
of the structure, and there may be none. For example, let $S=\{0,1\}$, and let the mean of $x$ and $y$ with positive weights $a$ and $b$ be
$\max\{x,y\}$. This convex space arises from the interval $[0,1]$ if all its points except $0$ are identified. It is not a convex subset of
a vector space: there the mean $ax+bz$ with $a>0$ and the point $z$ determine the point $x$, but in $S$ the point $1$ is the mean of $0$ and
$1$ and also of $1$ and $1$.

This page contains convex spaces over an ordered ring or semiring, with their affine maps and convex subsets
({prf:ref}`def-convex-space`); the rules for convex combinations, with the description of convex spaces as the algebras of a monad and
with the free convex spaces, which are simplices ({prf:ref}`prop-rules-for-convex-combinations`); semimodules and affine spaces as
convex spaces, with a comparison of the new notions of affine maps and convex sets with those for vector spaces
({prf:ref}`prop-semimodules-and-affine-spaces-as-convex-spaces`); and, over an ordered field, the description of convex spaces by
means of two points, with the cone over a convex space ({prf:ref}`thm-convex-spaces-by-binary-operations`), the theorem that a convex
space is a convex subset of a vector space if and only if it is cancellative ({prf:ref}`thm-embedding-of-cancellative-convex-spaces`),
and the semilattices, for which cancellation fails ({prf:ref}`ex-semilattices-as-convex-spaces`).

**Conventions.** Semirings have a unit element $1\neq0$, as in {prf:ref}`def-semiring`, and semimodules are left semimodules
({prf:ref}`def-semimodule`). The multiplication need not be commutative. The letter $K$ stands for an ordered field
({prf:ref}`def-ordered-field`). Affine spaces and the notation $p+v$ and $q-p$ are those of [](#sec-affine-spaces). The symbol
$\oplus$ denotes convex combinations on this page, and not direct sums.

(sec-convex-combinations-as-operations)=
## Convex combinations as operations

:::{prf:definition} Convex space, affine map, and convex subset
:label: def-convex-space

A *strictly ordered semiring* is a semiring $R$ with a partial order such that $0\leq1$ and such that for all $a,b,c\in R$ we have
$a\leq b$ if and only if $a+c\leq b+c$, and $a<b$ and $c>0$ imply $ac<bc$ and $ca<cb$. Let $R$ be a strictly ordered semiring, and let
$R_{\geq0}=\{a\in R:a\geq0\}$. For a set $X$ let $\Delta_R(X)$ be the set of all maps $w\colon X\to R_{\geq0}$ with $w(x)=0$ for all but
finitely many $x\in X$ and with $\sum_{x\in X}w(x)=1$.

* For $x\in X$ let $\delta_x\in\Delta_R(X)$ be the map with $\delta_x(x)=1$ and $\delta_x(y)=0$ for $y\neq x$.
* For a map $f\colon X\to Y$ and $w\in\Delta_R(X)$ let $f_*w\in\Delta_R(Y)$ be the map $y\mapsto\sum_{x\in X,\,f(x)=y}w(x)$.
* For $W\in\Delta_R(\Delta_R(X))$ let $\mu(W)\in\Delta_R(X)$ be the map $x\mapsto\sum_{w\in\Delta_R(X)}W(w)w(x)$.

A *convex space* over $R$ is a set $X$ with a map $c\colon\Delta_R(X)\to X$ such that

$$
c(\delta_x)=x\quad\text{for all }x\in X\qquad\text{and}\qquad c(c_*W)=c(\mu(W))\quad\text{for all }W\in\Delta_R(\Delta_R(X)).
$$

Let $(x_i)_{i\in I}$ be a family of points of a convex space $X$, let $w\in\Delta_R(I)$, and let $p\colon I\to X$ be the map $p(i)=x_i$.
The *convex combination* of the points $x_i$ with the weights $w(i)$ is the point

$$
\bigoplus_{i\in I}w(i)x_i=c(p_*w).
$$

For $x,y\in X$ and $a,b\in R_{\geq0}$ with $a+b=1$ we write $ax\oplus by$ for the convex combination $c(a\delta_x+b\delta_y)$.

Let $X$ and $Y$ be convex spaces over $R$ with the maps $c_X$ and $c_Y$. A map $f\colon X\to Y$ is *affine* if
$f(c_X(w))=c_Y(f_*w)$ for all $w\in\Delta_R(X)$. An *isomorphism* of convex spaces is a bijective affine map. A subset $C$ of $X$ is
*convex* if $c_X(w)\in C$ for all $w\in\Delta_R(X)$ that vanish outside $C$.
:::

The set $R_{\geq0}$ is a semiring with the operations of $R$, because $a+b\geq a\geq0$ and $ab\geq0$ for $a,b\geq0$. The sum of the values
of $f_*w$ is that of the values of $w$, and $\sum_x\sum_wW(w)w(x)=\sum_wW(w)=1$. So $f_*w$ and $\mu(W)$ are in $\Delta_R(Y)$ and
$\Delta_R(X)$. The element $\mu(W)$ is the mean of the elements $w$ with the weights $W(w)$, and $c(c_*W)$ is the convex combination of the
points $c(w)$ with the same weights. So the second condition says that a convex combination of convex combinations can be computed in one
step.

Ordered fields, the ring $\mathbb{Z}$, and the semiring $\mathbb{N}$ are strictly ordered semirings. A partially ordered ring in which
$0\leq1$ and $0\neq1$ is one if and only if its order is strict in the sense of {prf:ref}`lem-strict-order`. The set $\Delta_R(X)$ depends
only on $R_{\geq0}$. As $1\neq0$, the set $\Delta_R(\emptyset)$ is empty, and the empty set is a convex space. A set with one point $x$ is a
convex space in exactly one way, because $\Delta_R(\{x\})=\{\delta_x\}$.

:::{prf:proposition} Rules for convex combinations
:label: prop-rules-for-convex-combinations

Let $R$ be a strictly ordered semiring, let $X$ and $Y$ be convex spaces over $R$, and let $I$ and $J$ be sets.

1. The assignments $X\mapsto\Delta_R(X)$ and $f\mapsto f_*$ form a functor on the category of sets. It is a monad with the unit
   $x\mapsto\delta_x$ and the multiplication $\mu$. Its algebras are the convex spaces over $R$, and the morphisms of the algebras are the
   affine maps. So $\Delta_R(I)$ with the map $\mu$ is a convex space. For every family $(x_i)_{i\in I}$ in $X$ the map
   $\Delta_R(I)\to X$, $w\mapsto\bigoplus_{i\in I}w(i)x_i$, is the only affine map that takes $\delta_i$ to $x_i$ for all $i\in I$.
1. A map $f\colon X\to Y$ is affine if and only if $f\bigl(\bigoplus_{k\in L}w(k)x_k\bigr)=\bigoplus_{k\in L}w(k)f(x_k)$ for every family
   $(x_k)_{k\in L}$ in $X$ and all $w\in\Delta_R(L)$. Identity maps, compositions of affine maps, and the inverse maps of bijective affine
   maps are affine.
1. Let $C$ be a convex subset of $X$. Then $C$ is a convex space with the convex combinations of $X$, that is, there is exactly one
   structure of a convex space on $C$ for which the inclusion $C\to X$ is affine. If $f\colon X\to Y$ is affine, then $f(C)$ is a convex
   subset of $Y$, and $f^{-1}(D)$ is a convex subset of $X$ for every convex subset $D$ of $Y$.
1. Let $w\in\Delta_R(I)$, let $v_i\in\Delta_R(J)$ for $i\in I$, and let $(x_j)_{j\in J}$ be a family in $X$. Then

   $$
   \bigoplus_{i\in I}w(i)\Bigl(\bigoplus_{j\in J}v_i(j)x_j\Bigr)=\bigoplus_{j\in J}\Bigl(\sum_{i\in I}w(i)v_i(j)\Bigr)x_j .
   $$
1. Let $x,y,z\in X$, and let $a,b,a',b'\in R_{\geq0}$ with $a+b=1$ and $a'+b'=1$. Then

   $$
   1x\oplus0y=x,\qquad ax\oplus bx=x,\qquad ax\oplus by=by\oplus ax .
   $$

   If $s,t\in R_{\geq0}$ satisfy $s+t=1$, $(ab'+b)s=ab'$, and $(ab'+b)t=b$, then

   $$
   a(a'x\oplus b'y)\oplus bz=(aa')x\oplus(ab'+b)(sy\oplus tz).
   $$
1. Suppose that the multiplication of $R$ is commutative. For $w\in\Delta_R(I)$, $v\in\Delta_R(J)$, and points $x_{ij}\in X$ with
   $i\in I$ and $j\in J$ we have

   $$
   \bigoplus_{i\in I}w(i)\Bigl(\bigoplus_{j\in J}v(j)x_{ij}\Bigr)=\bigoplus_{j\in J}v(j)\Bigl(\bigoplus_{i\in I}w(i)x_{ij}\Bigr).
   $$

   In particular the map $X\to X$, $x\mapsto ax\oplus bz$, is affine for all $z\in X$ and $a,b\in R_{\geq0}$ with $a+b=1$.
1. Suppose that $R$ is an ordered field. A subset $C$ of $X$ is convex if and only if $ax\oplus by\in C$ for all $x,y\in C$ and
   $a,b\in R_{\geq0}$ with $a+b=1$. A map $f\colon X\to Y$ is affine if and only if $f(ax\oplus by)=af(x)\oplus bf(y)$ for all $x,y\in X$ and
   $a,b\in R_{\geq0}$ with $a+b=1$.
:::

:::{prf:proof}
(1) For maps $f\colon X\to Y$ and $g\colon Y\to Z$ of sets we have $(g\circ f)_*=g_*\circ f_*$ and $f_*\delta_x=\delta_{f(x)}$. For
$W\in\Delta_R(\Delta_R(X))$ we have $f_*\mu(W)=\mu((f_*)_*W)$, because both sides have the value $\sum_wW(w)(f_*w)(y)$ at $y\in Y$. So
$\Delta_R$ is a functor, and $x\mapsto\delta_x$ and $\mu$ are natural. Let $d\colon X\to\Delta_R(X)$ be the map $d(x)=\delta_x$. Then
$\mu(\delta_w)=w=\mu(d_*w)$ for $w\in\Delta_R(X)$. For $T\in\Delta_R(\Delta_R(\Delta_R(X)))$ both $\mu(\mu_*T)$ and $\mu(\mu(T))$ have the
value $\sum_W\sum_wT(W)W(w)w(x)$ at $x\in X$. So $\Delta_R$ is a monad. The conditions for its algebras are those for convex spaces, and
the condition for a morphism is that for an affine map. The set $\Delta_R(I)$ with the map $\mu$ is the free algebra.

Let $p\colon I\to X$, $p(i)=x_i$, and let $h\colon\Delta_R(I)\to X$, $h(w)=c(p_*w)$. Then $h(\delta_i)=c(\delta_{x_i})=x_i$. For
$W\in\Delta_R(\Delta_R(I))$ we have

$$
h(\mu(W))=c(p_*\mu(W))=c(\mu((p_*)_*W))=c(c_*(p_*)_*W)=c(h_*W),
$$

so $h$ is affine. Let $g\colon\Delta_R(I)\to X$ be an affine map with $g(\delta_i)=x_i$ for all $i\in I$, and let
$d\colon I\to\Delta_R(I)$ be the map $d(i)=\delta_i$. Then $g\circ d=p$, and $g(w)=g(\mu(d_*w))=c(g_*d_*w)=c(p_*w)=h(w)$.

(2) Let $p\colon L\to X$ be the map $p(k)=x_k$. The condition says that $f(c_X(p_*w))=c_Y((f\circ p)_*w)=c_Y(f_*p_*w)$. So it holds if $f$
is affine. Conversely, for $L=X$ and $p=\mathrm{id}_X$ it says that $f$ is affine. Identity maps and compositions of affine maps are affine
because $\Delta_R$ is a functor. If $f$ is affine and bijective, then for $w\in\Delta_R(Y)$ and $v=(f^{-1})_*w$ we have $f_*v=w$ and
$f(c_X(v))=c_Y(w)$, so $f^{-1}(c_Y(w))=c_X((f^{-1})_*w)$.

(3) Let $j\colon C\to X$ be the inclusion. The maps $j_*v$ with $v\in\Delta_R(C)$ are the elements of $\Delta_R(X)$ that vanish outside
$C$. As $C$ is convex, there is exactly one map $c_C\colon\Delta_R(C)\to C$ with $j\circ c_C=c_X\circ j_*$. We have $c_C(\delta_x)=x$ for
$x\in C$. For $W\in\Delta_R(\Delta_R(C))$ we have

$$
j(c_C((c_C)_*W))=c_X(j_*(c_C)_*W)=c_X((c_X)_*(j_*)_*W)=c_X(\mu((j_*)_*W))=c_X(j_*\mu(W))=j(c_C(\mu(W))).
$$

As $j$ is injective, $C$ is a convex space with the map $c_C$.

Let $f$ be affine. Let $w\in\Delta_R(Y)$ vanish outside $f(C)$. For every $y\in f(C)$ choose $x_y\in C$ with $f(x_y)=y$. The map
$v=\sum_{y\in f(C)}w(y)\delta_{x_y}$ is in $\Delta_R(X)$ and vanishes outside $C$, and $f_*v=w$. So $c_Y(w)=f(c_X(v))\in f(C)$. If
$w\in\Delta_R(X)$ vanishes outside $f^{-1}(D)$, then $f_*w$ vanishes outside $D$. So $f(c_X(w))=c_Y(f_*w)\in D$.

(4) By (1) the map $h\colon\Delta_R(J)\to X$, $h(v)=\bigoplus_jv(j)x_j$, is affine. Let $q\colon I\to\Delta_R(J)$ be the map $q(i)=v_i$.
Then $\mu(q_*w)$ is the map $j\mapsto\sum_iw(i)v_i(j)$, and the left side is $c(h_*q_*w)=h(\mu(q_*w))$, which is the right side.

(5) The first three equations hold because $1\delta_x+0\delta_y=\delta_x$, $a\delta_x+b\delta_x=\delta_x$, and
$a\delta_x+b\delta_y=b\delta_y+a\delta_x$. By (4) both sides of the last one are convex combinations of the family $(x,y,z)$. The left
side has the weights $aa',ab',b$, and the right side has the weights $aa',(ab'+b)s,(ab'+b)t$, which are the same.

(6) The point $\bigoplus_jv(j)x_{ij}$ is also the convex combination of the family $(x_{kj})_{(k,j)\in I\times J}$ in which $x_{kj}$ has the
weight $v(j)$ for $k=i$ and the weight $0$ for $k\neq i$, and the same holds with $I$ and $J$ exchanged. So by (4) the two sides are the
convex combinations of the family $(x_{ij})$ with the weights $w(i)v(j)$ and $v(j)w(i)$. For the last statement let $x=\bigoplus_jv(j)x_j$.
As $z=\bigoplus_jv(j)z$, the equation gives $ax\oplus bz=\bigoplus_jv(j)(ax_j\oplus bz)$, and (2) applies.

(7) A convex set satisfies the condition for two points, and so does an affine map, by (2). For the converse we show how a convex
combination is composed of convex combinations of two points. Let $w\in\Delta_R(X)$, and let $n\geq1$ be the number of the points $x$ with
$w(x)\neq0$. If $n=1$, then $w=\delta_x$ for a point $x$, and $c_X(w)=x$. Let $n\geq2$, choose $x$ with $w(x)\neq0$, and let $a=w(x)$ and
$b=1-a$. As $b$ is the sum of the other values of $w$, we have $b>0$. So $v=b^{-1}(w-a\delta_x)$ is in $\Delta_R(X)$ and has $n-1$ values
that are not $0$. By (4), for $\delta_x$ and $v$ with the weights $a$ and $b$, we have $c_X(w)=ax\oplus bc_X(v)$.

If $C$ satisfies the condition for two points and $w$ vanishes outside $C$, then so does $v$, and $c_X(w)\in C$ follows by induction on $n$.
Similarly, let $f$ satisfy the condition for two points. We show that $f(c_X(w))=c_Y(f_*w)$ by induction on $n$. For $n=1$ both sides are
$f(x)$. For $n\geq2$ we have

$$
f(c_X(w))=af(x)\oplus bf(c_X(v))=af(x)\oplus bc_Y(f_*v)=c_Y(a\delta_{f(x)}+bf_*v)=c_Y(f_*w),
$$

where the third equation is a case of (4).
:::

By (1) the convex space $\Delta_R(I)$ is free over the set $I$. If $I$ has $n$ elements and $R=\mathbb{R}$, it is the standard simplex in
$\mathbb{R}^n$, with the unit vectors $\delta_i$ as its vertices. So every convex space is the image of a simplex, possibly with infinitely
many vertices, under an affine map. The Giry monad of {prf:ref}`thm-giry-monad` is an analogue of the monad in (1) for measurable spaces
and all their probability measures.

(sec-semimodules-and-affine-spaces-as-convex-spaces)=
## Semimodules and affine spaces

:::{prf:proposition} Semimodules and affine spaces as convex spaces
:label: prop-semimodules-and-affine-spaces-as-convex-spaces

Let $R$ be a strictly ordered semiring, and let $R_{\geq0}$ be the semiring of the elements $a\geq0$ of $R$.

1. Let $M$ be a semimodule over $R_{\geq0}$, for example a module over $R$ if $R$ is a ring. Then $M$ is a convex space over $R$ with the
   map $c(w)=\sum_{x\in M}w(x)x$, and $\bigoplus_{i\in I}w(i)x_i=\sum_{i\in I}w(i)x_i$ for every family $(x_i)_{i\in I}$ in $M$ and all
   $w\in\Delta_R(I)$. A map $g\colon M\to N$ of semimodules over $R_{\geq0}$ is *linear* if $g(x+y)=g(x)+g(y)$ and $g(ax)=ag(x)$ for all
   $x,y\in M$ and $a\in R_{\geq0}$. Linear maps are affine maps of convex spaces.
1. Let $R$ be a ring, and let $P$ be an affine space over an $R$-module $V$. Then $P$ is a convex space over $R$ in which $c(w)$ is the
   affine combination of the points $p\in P$ with the weights $w(p)$. For every $o\in P$ the map $V\to P$, $v\mapsto o+v$, is an isomorphism
   of convex spaces.
1. Let $R$ be a ring, and let $P$ and $P'$ be affine spaces over $R$-modules. Every map $f\colon P\to P'$ that is affine in the sense of
   {prf:ref}`def-affine-map` is an affine map of convex spaces. The converse holds if $R$ is an ordered field.
1. Let $M$ be a semimodule over $R_{\geq0}$. Every convex subset of the convex space $M$ is convex in the sense of
   {prf:ref}`def-convex-set`, that is, it contains $ax+by$ for all its elements $x,y$ and all $a,b\in R_{\geq0}$ with $a+b=1$. The
   converse holds if $R$ is an ordered field.
:::

:::{prf:proof}
(1) We have $c(\delta_x)=1x=x$. For $W\in\Delta_R(\Delta_R(M))$ we have

$$
c(c_*W)=\sum_wW(w)c(w)=\sum_w\sum_xW(w)w(x)x=\sum_x\mu(W)(x)x=c(\mu(W)).
$$

If $p\colon I\to M$ is the map $p(i)=x_i$, then $c(p_*w)=\sum_x\sum_{p(i)=x}w(i)x=\sum_iw(i)x_i$. A linear map $g$ satisfies
$g(0)=g(0\cdot0)=0g(0)=0$ and $g(\sum_iw(i)x_i)=\sum_iw(i)g(x_i)$, so it is affine by
{prf:ref}`prop-rules-for-convex-combinations`(2).

(2) Let $c_V$ be the map of (1) for $V$, let $c_P(w)$ be the affine combination for $w\in\Delta_R(P)$, let $o\in P$, and let
$\varphi\colon V\to P$ be the bijection $\varphi(v)=o+v$. For $w\in\Delta_R(V)$ we have

$$
c_P(\varphi_*w)=o+\sum_{p\in P}(\varphi_*w)(p)(p-o)=o+\sum_{v\in V}w(v)v=\varphi(c_V(w)).
$$

So $c_P$ is the map that corresponds to $c_V$ under the bijection $\varphi$. Therefore $P$ with $c_P$ is a convex space, and $\varphi$ is
affine.

(3) Let $f$ be affine in the sense of {prf:ref}`def-affine-map`, and let $w\in\Delta_R(P)$. By
{prf:ref}`prop-affine-combinations-and-affine-maps`(5) the map $f$ takes the affine combination of the points $p$ with the weights
$w(p)$ to that of the points $f(p)$ with the same weights. If we collect the points $p$ with the same image, the latter is the affine
combination of the points $q\in P'$ with the weights $(f_*w)(q)$. So $f$ is an affine map of convex spaces. Conversely, let $R$ be an
ordered field, and let $f$ be an affine map of convex spaces. Let $o\in P$, and let $g(v)=f(o+v)-f(o)$ for $v\in V$. By (2) the maps
$v\mapsto o+v$ and $q\mapsto q-f(o)$ are affine maps of convex spaces, and so is $g$. We have $g(0)=0$. For $0\leq a\leq1$ we have
$g(av)=g(av+(1-a)0)=ag(v)$. For $a>1$ we have $0<a^{-1}<1$ and $g(v)=g(a^{-1}av)=a^{-1}g(av)$, so $g(av)=ag(v)$ also in this case. Hence

$$
g(u+v)=2g\bigl(\tfrac12u+\tfrac12v\bigr)=2\bigl(\tfrac12g(u)+\tfrac12g(v)\bigr)=g(u)+g(v)\qquad(u,v\in V).
$$

This gives $g(-v)=-g(v)$, and therefore $g(-av)=-ag(v)$ for $a\geq0$. So $g$ is linear over $R$. For $p\in P$ and $v\in V$ we have
$f(p+v)=f(o)+g((p-o)+v)=f(p)+g(v)$, so $f$ is affine in the sense of {prf:ref}`def-affine-map`.

(4) The map $a\delta_x+b\delta_y$ vanishes outside $\{x,y\}$, and $c(a\delta_x+b\delta_y)=ax+by$. This gives the first statement, and the
second one is contained in {prf:ref}`prop-rules-for-convex-combinations`(7).
:::

So for vector spaces over an ordered field $K$ there are no new affine maps and no new convex sets. If $E$ is such a vector space, the
point $c(w)$ is the convex combination of {prf:ref}`def-convex-combination`, and by {prf:ref}`thm-convex-hull-combinations` the
convex hull of a subset $s$ consists of the points $c(w)$ for which $w$ vanishes outside $s$. By
{prf:ref}`prop-rules-for-convex-combinations`(7) the affine functions of {prf:ref}`def-affine-functions` are the affine maps to
$\mathbb{R}$ on the compact convex sets that are considered there.

For other ordered rings the converses in (3) and (4) may fail. Nonnegative integers with the sum $1$ are all $0$ except for one of them,
which is $1$. So $\Delta_{\mathbb{Z}}(X)=\{\delta_x:x\in X\}$. Hence every set is a convex space over $\mathbb{Z}$ in exactly one way, and
all maps between such spaces are affine. But the map $x\mapsto x^2$ from $\mathbb{Z}$ to $\mathbb{Z}$ is not affine in the sense of
{prf:ref}`def-affine-map`. For (4) let $R=\mathbb{Z}[\frac13]$, with the order of $\mathbb{Q}$, and let
$\varphi\colon R\to\mathbb{F}_2$ be the homomorphism of rings to the field with two elements. It takes $\frac13$ to $1$. Let

$$
s=\{(x_1,x_2)\in R^2:(\varphi(x_1),\varphi(x_2))\neq(1,1)\}.
$$

If $a+b=1$ in $R$, then one of $\varphi(a)$ and $\varphi(b)$ is $1$ and the other one is $0$, so $\varphi$ takes the coordinates of $ax+by$
to those of $x$ or to those of $y$. Therefore $s$ is convex in the sense of {prf:ref}`def-convex-set`. But it is not a convex subset
of the convex space $R^2$, because it contains $(0,0)$, $(1,0)$, and $(0,1)$ but not their mean $(\frac13,\frac13)$.

(sec-convex-spaces-over-an-ordered-field)=
## Convex spaces over an ordered field

:::{prf:theorem} Convex spaces by binary operations, and the cone over a convex space
:label: thm-convex-spaces-by-binary-operations

Let $K$ be an ordered field, and let $K_{\geq0}$ be the semiring of its elements $a\geq0$.

1. Let $X$ be a set. For every $a\in K$ with $0\leq a\leq1$ let an operation $X\times X\to X$, $(x,y)\mapsto x+_ay$, be given, such that

   $$
   \begin{gathered}
   x+_1y=x,\qquad x+_ax=x,\qquad x+_ay=y+_{1-a}x,\\
   (x+_ay)+_bz=x+_{ab}(y+_dz)\quad\text{with }d=\frac{b(1-a)}{1-ab},\ \text{if }ab\neq1,
   \end{gathered}
   $$

   for all $x,y,z\in X$ and all $a,b\in K$ with $0\leq a\leq1$ and $0\leq b\leq1$. (We have $0\leq d\leq1$, because
   $1-d=\frac{1-b}{1-ab}$.) Then there is exactly one structure of a convex space over $K$ on $X$ with $ax\oplus(1-a)y=x+_ay$ for all
   $x,y\in X$ and $0\leq a\leq1$. Conversely, in every convex space over $K$ the operations $x+_ay=ax\oplus(1-a)y$ satisfy these equations.
1. Let $X$ be a convex space over $K$. The *cone* over $X$ is the set $C(X)$ that consists of an element $0$ and of the pairs
   $(s,x)$ with $s\in K$, $s>0$, and $x\in X$. It is a semimodule over $K_{\geq0}$ with the neutral element $0$ and with

   $$
   (s,x)+(t,y)=\Bigl(s+t,\ \frac s{s+t}x\oplus\frac t{s+t}y\Bigr),\qquad r(s,x)=(rs,x)\ \text{ if }r>0,\qquad 0(s,x)=0,\qquad r0=0 .
   $$

   The set $\{1\}\times X$ is a convex subset of the convex space $C(X)$, and $x\mapsto(1,x)$ is an isomorphism of convex spaces from $X$ to
   $\{1\}\times X$. For every affine map $g$ from $X$ to a semimodule $E$ over $K_{\geq0}$ there is exactly one linear map
   $\bar g\colon C(X)\to E$ with $\bar g(1,x)=g(x)$ for all $x\in X$.
:::

:::{prf:proof}
In every convex space over $K$ the operations $x+_ay=ax\oplus(1-a)y$ satisfy the equations in (1). For the last one we apply
{prf:ref}`prop-rules-for-convex-combinations`(5) to $b(ax\oplus(1-a)y)\oplus(1-b)z$, with $d$ and $1-d$ in the place of $s$ and
$t$. This is possible because $b(1-a)+(1-b)=1-ab$, $(1-ab)d=b(1-a)$, and $(1-ab)(1-d)=1-b$.

Now let $X$ be a set with operations $+_a$ that satisfy the equations. Define $C(X)$ as in (2), with
$(s,x)+(t,y)=(s+t,x+_ay)$ for $a=\frac s{s+t}$. We show that $C(X)$ is a semimodule over $K_{\geq0}$. As $1-\frac s{s+t}=\frac t{s+t}$, the
addition is commutative. For the associative law let $(s,x)$, $(t,y)$, and $(u,z)$ be given, and let $a=\frac s{s+t}$ and
$b=\frac{s+t}{s+t+u}$. Then

$$
ab=\frac s{s+t+u}<1,\qquad b(1-a)=\frac t{s+t+u},\qquad 1-ab=\frac{t+u}{s+t+u},\qquad d=\frac{b(1-a)}{1-ab}=\frac t{t+u}.
$$

So the last equation in (1) gives

$$
((s,x)+(t,y))+(u,z)=(s+t+u,(x+_ay)+_bz)=(s+t+u,x+_{ab}(y+_dz))=(s,x)+((t,y)+(u,z)).
$$

If one of the summands is $0$, the associative law holds as well. For $m,m'\in C(X)$ and $r,r'\in K_{\geq0}$ we have $(rr')m=r(r'm)$ and
$1m=m$. We have $r(m+m')=rm+rm'$, because $\frac{rs}{rs+rt}=\frac s{s+t}$ for $r>0$. Finally $(r+r')(s,x)=r(s,x)+r'(s,x)$ holds for
$r,r'>0$ because $x+_ax=x$, and it holds if $r=0$ or $r'=0$.

So $C(X)$ is a convex space by {prf:ref}`prop-semimodules-and-affine-spaces-as-convex-spaces`(1). The map
$\ell\colon C(X)\to K_{\geq0}$ with $\ell(0)=0$ and $\ell(s,x)=s$ is linear, hence affine, and $\{1\}\times X=\ell^{-1}(\{1\})$. The set
$\{1\}$ is convex. Therefore $\{1\}\times X$ is a convex subset of $C(X)$ by {prf:ref}`prop-rules-for-convex-combinations`(3), and it
is a convex space. In this space we have

$$
a(1,x)\oplus(1-a)(1,y)=(1,x+_ay)\qquad(x,y\in X,\ 0\leq a\leq1).
$$

For $0<a<1$ this is the definition of the addition. For $a=1$ it holds as $x+_1y=x$, and for $a=0$ as $x+_0y=y+_1x=y$. So the bijection
$x\mapsto(1,x)$ gives $X$ a structure of a convex space with $ax\oplus(1-a)y=x+_ay$. For two structures with this property the identity map
of $X$ is affine by {prf:ref}`prop-rules-for-convex-combinations`(7), so they are equal. This proves (1).

If $X$ is a convex space and $x+_ay=ax\oplus(1-a)y$, then we have shown that $C(X)$ is a semimodule and that $\{1\}\times X$ is convex. By
the last displayed formula and {prf:ref}`prop-rules-for-convex-combinations`(7) the map $x\mapsto(1,x)$ is an isomorphism. Let $g$ be
given. As $(s,x)=s(1,x)$, the only possibility for $\bar g$ is $\bar g(0)=0$ and $\bar g(s,x)=sg(x)$. This map is compatible with the
multiplication by scalars, and

$$
\bar g((s,x)+(t,y))=(s+t)g\Bigl(\frac s{s+t}x\oplus\frac t{s+t}y\Bigr)=sg(x)+tg(y),
$$

because $g$ is affine. So $\bar g$ is linear, and (2) is proved.
:::

If $X$ is a convex subset of a vector space $E$, then item (2) of the theorem for the affine map $g\colon X\to K\times E$, $g(x)=(1,x)$,
gives the linear map $\bar g(s,x)=(s,sx)$. It is injective, so $C(X)$ is isomorphic to the cone in $K\times E$ that consists of $0$ and
the positive multiples of the points $(1,x)$. By item (1) one can verify that a set is a convex space with convex combinations of two
points, and by item (2) one can calculate in a convex space as in a semimodule.

:::{prf:theorem} Embedding of cancellative convex spaces
:label: thm-embedding-of-cancellative-convex-spaces

Let $X$ be a convex space over an ordered field $K$. The following conditions are equivalent.

1. There are a vector space $E$ over $K$ and an injective affine map $X\to E$.
1. The space $X$ is isomorphic to a convex subset of a vector space over $K$.
1. The space $X$ is *cancellative*: if $x,y,z\in X$ and $a\in K$ with $0<a<1$ satisfy $ax\oplus(1-a)z=ay\oplus(1-a)z$, then $x=y$.
:::

:::{prf:proof}
If (1) holds with the map $f$, then $f(X)$ is a convex subset of $E$ by {prf:ref}`prop-rules-for-convex-combinations`(3), and $f$ is
an isomorphism from $X$ to $f(X)$. So (2) holds. A convex subset of a vector space is cancellative, because $ax+(1-a)z=ay+(1-a)z$ implies
$a(x-y)=0$ and hence $x=y$. As isomorphisms preserve convex combinations, (2) implies (3).

Let $X$ be cancellative, and let $C=C(X)$ be the semimodule of {prf:ref}`thm-convex-spaces-by-binary-operations`(2). We show that the
monoid $(C,+)$ is cancellative. Let $m+n=m'+n$ with $m,m',n\in C$. If $n=0$, then $m=m'$. Let $n=(u,z)$. The map $\ell$ with $\ell(0)=0$
and $\ell(s,x)=s$ is linear, so $\ell(m)=\ell(m')$ by cancellation in $K$. If $\ell(m)=0$, then $m=0=m'$. Otherwise $m=(s,x)$ and
$m'=(s,y)$ with $s>0$. With $a=\frac s{s+u}$ we have $0<a<1$ and $ax\oplus(1-a)z=ay\oplus(1-a)z$. So $x=y$ and $m=m'$.

Let $G$ be the group completion of $(C,+)$. By {prf:ref}`cor-embedding-of-a-cancellative-monoid` the map $C\to G$, $m\mapsto[m]$, is
injective. For $r\in K_{\geq0}$ the map $m\mapsto rm$ is an endomorphism of $(C,+)$, so by
{prf:ref}`thm-universal-property-of-the-group-completion`(3) there is exactly one endomorphism $\lambda_r$ of $G$ with
$\lambda_r([m])=[rm]$ for all $m\in C$. The elements $[m]$ generate $G$, so

$$
\lambda_{r+r'}=\lambda_r+\lambda_{r'},\qquad\lambda_{rr'}=\lambda_r\circ\lambda_{r'},\qquad\lambda_1=\mathrm{id}_G\qquad(r,r'\in K_{\geq0}).
$$

Every element of $K$ is a difference $r-r'$ with $r,r'\in K_{\geq0}$. If $r-r'=q-q'$, then $r+q'=q+r'$, and
$\lambda_r-\lambda_{r'}=\lambda_q-\lambda_{q'}$. So $(r-r')g=\lambda_r(g)-\lambda_{r'}(g)$ is well defined for $g\in G$. It is additive in
$g$ and in the scalar, and $1g=g$. As

$$
(\lambda_r-\lambda_{r'})\circ(\lambda_q-\lambda_{q'})=\lambda_{rq+r'q'}-\lambda_{rq'+r'q}
$$

and $(r-r')(q-q')=(rq+r'q')-(rq'+r'q)$, it is also associative. So $G$ is a vector space over $K$, and $m\mapsto[m]$ is an injective linear
map from $C$ to $G$. The composition with the map $x\mapsto(1,x)$ from $X$ to $C$ is injective and affine, and (1) holds.
:::

:::{prf:example} Semilattices
:label: ex-semilattices-as-convex-spaces

Let $R$ be a strictly ordered semiring, and let $S$ be a join-semilattice, with least upper bounds $x\vee y$. For $w\in\Delta_R(S)$ let
$c(w)$ be the least upper bound of the finite nonempty set $\{x\in S:w(x)\neq0\}$.

1. With the map $c$ the set $S$ is a convex space over $R$. We have $ax\oplus by=x\vee y$ for all $x,y\in S$ and all $a,b\in R$ with
   $a>0$, $b>0$, and $a+b=1$. A map $f\colon S\to S'$ of join-semilattices with $f(x\vee y)=f(x)\vee f(y)$ for all $x,y\in S$ is affine.
1. Let $R$ be an ordered field. Every affine map from $S$ to a vector space over $R$ is constant. If $S$ has at least two elements, then
   $S$ is not cancellative.
:::

:::{prf:proof}
(1) For $w\in\Delta_R(X)$ let $\operatorname{supp}w$ be the set of all $x\in X$ with $w(x)\neq0$. It is finite, and it is not empty because
$1\neq0$. We have $\operatorname{supp}\delta_x=\{x\}$. In $R$ products of positive elements are positive, and so is a sum of elements
$a\geq0$ if one of them is positive. Hence $\operatorname{supp}f_*w=f(\operatorname{supp}w)$ for every map $f$ on $X$, and
$\operatorname{supp}\mu(W)$ is the union of the sets $\operatorname{supp}w$ with $w\in\operatorname{supp}W$. By induction every finite
nonempty subset of $S$ has a least upper bound. So $c(\delta_x)=x$. For $W\in\Delta_R(\Delta_R(S))$ the point $c(c_*W)$ is the least upper
bound of the points $c(w)$ with $w\in\operatorname{supp}W$. This is the least upper bound of the union of the sets $\operatorname{supp}w$
with $w\in\operatorname{supp}W$, which is $c(\mu(W))$. For $a,b>0$ the map $a\delta_x+b\delta_y$ is not $0$ exactly at $x$ and $y$. If $f$
preserves least upper bounds of two elements, then by induction it preserves those of finite nonempty sets. So $f(c(w))$ is the least upper
bound of $f(\operatorname{supp}w)=\operatorname{supp}f_*w$, which is $c(f_*w)$.

(2) Let $f$ be an affine map from $S$ to a vector space, let $x,y\in S$, and let $z=x\vee y$. By (1) we have
$\frac12x\oplus\frac12z=x\vee z=z$. So $\frac12f(x)+\frac12f(z)=f(z)$ and $f(x)=f(z)$. In the same way $f(y)=f(z)$, and hence $f(x)=f(y)$.
If $x\neq y$, then $\frac12x\oplus\frac12z=z=\frac12y\oplus\frac12z$ shows that $S$ is not cancellative.
:::

A meet-semilattice is a join-semilattice for the opposite order, so it is a convex space with $ax\oplus by=x\wedge y$ for $a,b>0$. The
convex space $\{0,1\}$ at the beginning of this page is the join-semilattice with $0<1$. The map $f\colon[0,1]\to\{0,1\}$ with $f(0)=0$ and
$f(t)=1$ for $t>0$ is affine, because for $a,b>0$ and $t,t'\in[0,1]$ the number $at+bt'$ is $0$ only if $t=t'=0$. So an affine image of a
cancellative convex space need not be cancellative. The product of the semilattice $\{0,1\}$ and the interval $[0,1]$, with convex
combinations formed in each factor, is a convex space over $\mathbb{R}$ that is neither cancellative nor one of the spaces of the example.

% history

According to Keimel and Plotkin, the first axioms for the convex sets in vector spaces seem to be those of Stone {cite:p}`Stone1949`, and
Kneser {cite:p}`Kneser1952` gave similar ones independently, with the work of von Neumann and Morgenstern on game theory as his motivation.
Both admit vector spaces over totally ordered skew fields, and cancellation has to be required in addition to equations
(Remarks 2.9(1), p. 11 of {cite}`KeimelPlotkin2017`). Capraro and Fritz attribute {prf:ref}`thm-embedding-of-cancellative-convex-spaces` for
real vector spaces to Stone, and they adapt his proof: they take the vector space with the points of $X$ as a basis and divide by the
relations that the convex combinations give (Theorem 4, pp. 4–5 of {cite}`CapraroFritz2013`). They also show for real weights that the equation
in {prf:ref}`thm-embedding-of-cancellative-convex-spaces`(3) holds for all $a$ with $0<a<1$ if it holds for one of them
(Lemma 5, p. 6 of {cite}`CapraroFritz2013`). In a note that was added after the publication they say that Neumann {cite:p}`Neumann1970` had both
results before (p. 1 of {cite}`CapraroFritz2013`). According to Flood, a preprint of Świrszcz from 1973 contains the embedding theorem and the
description of the free convex spaces as simplices (1.2, p. 498 of {cite}`Flood1981`).

Keimel and Plotkin report that Neumann seems to be the first who looked at the equations that hold in all convex sets, that he noticed the
semilattices among the examples and described the free algebras, and that the equations in
{prf:ref}`thm-convex-spaces-by-binary-operations`(1) are due to Świrszcz {cite:p}`Swirszcz1974`
(Remarks 2.9(3), p. 11 of {cite}`KeimelPlotkin2017`). According to the same authors, Świrszcz also characterised these algebras as the algebras
of the monad of the probability distributions with finite support, and Gudder {cite:p}`Gudder1973` gave other axioms, with convex combinations
of two and of three points (Remarks 2.9(5) and (6), p. 12 of {cite}`KeimelPlotkin2017`). According to Fritz, Gudder was the first to use such
spaces for an operational approach to the foundations of quantum mechanics (p. 2 of {cite}`Fritz2009`). Fritz lists many examples, among them the
free convex spaces and the space with two points from the beginning of this page
(Example 4.2, p. 13, and Example 5.1, p. 20 of {cite}`Fritz2009`).

In 1981 Flood studied these spaces under the name of semiconvex sets. He constructed the cone $C(X)$ and, for a semimodule $C$ over
$\mathbb{R}_{\geq0}$, a vector space that is a quotient of $C\times C$, and he gave the meet-semilattices as examples without cancellation
(1.1–1.4, pp. 497–499, and 2.5, p. 500 of {cite}`Flood1981`). Keimel and Plotkin use the same cone
(Standard Construction 2.4, p. 9 of {cite}`KeimelPlotkin2017`). They define the spaces by the four equations of
{prf:ref}`thm-convex-spaces-by-binary-operations`(1), with the names barycentric algebra and abstract convex set, and they give the
equation of {prf:ref}`prop-rules-for-convex-combinations`(6) for two points at a time as the entropic identity
(Definition 2.2 and p. 8 of {cite}`KeimelPlotkin2017`). Jacobs proves that the cone gives a left adjoint of the functor from the semimodules over
$\mathbb{R}_{\geq0}$ to the convex spaces, and he sketches a proof of the equivalence between the binary operations and the algebras of the
monad (Proposition 2, pp. 4–5, and Theorem 4, p. 6 of {cite}`Jacobs2010`). Capraro and Fritz prove for real weights that axioms for the binary
operations are equivalent to axioms for operations with finite families of weights (Theorem 3, pp. 3–4 of {cite}`CapraroFritz2013`).

These works disagree about the origin of the cone. Keimel and Plotkin attribute the embedding in the cone to Flood, and they say that Gudder
constructed such an embedding without introducing the notion of an abstract cone
(Remarks 2.9(4) and (5), p. 12 of {cite}`KeimelPlotkin2017`). According to Jacobs the construction goes back to Stone
(p. 4 of {cite}`Jacobs2010`). Flood refers to a book of Semadeni {cite:p}`Semadeni1971` for the case with cancellation
(1.4, p. 499 of {cite}`Flood1981`).

Jacobs also proposed the algebras of the monad of {prf:ref}`prop-rules-for-convex-combinations`(1) as a definition of convex sets
over an arbitrary semiring, and he considered their subsets that are closed under all convex combinations, under the name of subalgebras
(Example 2, pp. 3–4, and p. 10 of {cite}`Jacobs2009`). He constructed the cone for weights in a semifield, such as $K_{\geq0}$, and he described
the semilattices as convex spaces for semirings without zero divisors in which a sum is $0$ only if both summands are $0$
(pp. 6–8 of {cite}`Jacobs2009`). The definition on this page, with weights $w\geq0$ in a strictly ordered semiring, is that of the library
Mathlib. The texts {cite:p}`Jacobs2009` and {cite:p}`Fritz2009` are preprints that have not been refereed.

% formalisation-note

The links go to the files on convex spaces in Mathlib: `Mathlib/Geometry/Convex/ConvexSpace/Defs.lean` (Kim Morrison, Andrew Yang,
and Yaël Dillies), `Mathlib/Geometry/Convex/ConvexSpace/AffineMap.lean` (Joël Riou and Yaël Dillies),
`Mathlib/Geometry/Convex/ConvexSpace/Module.lean` and `Mathlib/Geometry/Convex/Set.lean` (Yaël Dillies), and
`Mathlib/Geometry/Convex/ConvexSpace/AffineSpace.lean` (Kim Morrison). The definitions agree with those of this page. A structure
of a convex space on a module or on an affine space is not fixed there: separate assumptions say that the convex combinations are the sums
or the affine combinations. The scalars of a module are there the elements of $R$, and here those of $R_{\geq0}$, which is a strictly
ordered semiring itself. The word monad occurs only in comments, and the laws of the monad in
{prf:ref}`prop-rules-for-convex-combinations`(1) are separate lemmas. The description by binary operations, the cone $C(X)$, the
embedding theorem, and the example of the semilattices were found neither in Mathlib nor in Tau Ceti.
