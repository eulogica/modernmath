(sec-projective-quadrics)=
# Quadrics

A quadric is given by an equation of degree $2$ in the homogeneous coordinates of a projective space. In the plane the quadrics are the
conics, and in a space of dimension $3$ they include the ellipsoids, hyperboloids, paraboloids, cones, and cylinders, together with their
points at infinity.

For example, let $Z$ be the set of the points $[x_0,x_1,x_2,x_3]$ of $\mathbb{P}^3(\mathbb{R})$ with

$$
x_0x_3-x_1x_2=0.
$$

The line through $[1,0,0,1]$ and $[0,1,1,0]$ consists of the points $[s,t,t,s]$. Such a point belongs to $Z$ if $s^2-t^2=0$, and this gives
the two points $[1,1,1,1]$ and $[1,-1,-1,1]$. The line through $[1,0,0,0]$ and $[0,1,0,0]$ consists of the points $[s,t,0,0]$, and it is
contained in $Z$. In the coordinates $x=x_1/x_0$, $y=x_2/x_0$, and $z=x_3/x_0$ the equation is

$$
z=xy,
$$

and this is the equation of a hyperbolic paraboloid. Now put $x_0=y_0+y_1$, $x_3=y_0-y_1$, $x_1=y_2+y_3$, and $x_2=y_2-y_3$. The equation
becomes $y_0^2-y_1^2-y_2^2+y_3^2=0$, and in the coordinates $u=y_1/y_0$, $v=y_2/y_0$, and $w=y_3/y_0$ it is

$$
u^2+v^2-w^2=1,
$$

the equation of a hyperboloid of one sheet. So the two surfaces are parts of the same quadric of the projective space, and they differ in
the plane that is at infinity. The plane $x_0=0$ meets $Z$ in the two lines $x_0=x_1=0$ and $x_0=x_2=0$. The plane $y_0=0$ meets it in the
conic $y_1^2+y_2^2-y_3^2=0$.

In the same way the classification of the quadrics of a projective space is simpler than the one of the quadrics of an affine space. Over an
algebraically closed field the rank is the only invariant, and over the real numbers the signature is needed in addition. An affine quadric
has two such invariants, one of its projective completion and one of its points at infinity.

This page contains:

* {prf:ref}`def-projective-quadric`: quadrics, their rank, and their singular points;
* {prf:ref}`prop-hypersurfaces-and-lines`: the intersection of a hypersurface with a line;
* {prf:ref}`thm-projective-classification-of-quadrics`: the classification of quadrics up to projective maps;
* {prf:ref}`prop-quadrics-and-lines`: the intersection of a quadric with a line, and tangent hyperplanes;
* {prf:ref}`thm-polar-hyperplanes`: polar hyperplanes;
* {prf:ref}`prop-projection-of-a-quadric`: the projection of a quadric from one of its points, and the number of its points over
  a finite field;
* {prf:ref}`thm-quadric-determined-by-its-points`: a quadric is determined by its points;
* {prf:ref}`prop-degenerate-quadrics`: degenerate quadrics;
* {prf:ref}`thm-linear-subspaces-of-quadrics`: the projective subspaces that are contained in a quadric;
* {prf:ref}`thm-rulings-of-a-quadric-surface`: the two families of lines of a quadric surface;
* {prf:ref}`thm-quadric-through-three-skew-lines`: the quadric through three disjoint lines;
* {prf:ref}`prop-dual-quadric`: the dual quadric;
* {prf:ref}`def-affine-quadric`: affine quadrics;
* {prf:ref}`thm-affine-classification-of-quadrics`: their classification up to affine maps;
* {prf:ref}`thm-euclidean-classification-of-quadrics`: their classification up to isometries;
* {prf:ref}`ex-real-quadric-surfaces`: the quadrics of a real affine space of dimension $3$.

**Conventions.** The letter $K$ denotes a field. Its characteristic is different from $2$, except in
{prf:ref}`prop-hypersurfaces-and-lines`. The number $n\geq1$ is an integer, and $V$ is a vector space of dimension $n+1$ over $K$. For a
quadratic form $Q$ on $V$ let $B=\frac12P_Q$ be its symmetric bilinear form, so $Q(v)=B(v,v)$ and

$$
Q(sv+tw)=s^2Q(v)+2stB(v,w)+t^2Q(w)
$$

for $v,w\in V$ and $s,t\in K$. The matrix of $Q$ with respect to a basis of $V$ is the matrix of $B$. Orthogonal complements are formed with
respect to $B$. For a linear form $\varphi\neq0$ on $V$ let $H_\varphi=\mathbb{P}(\ker\varphi)$ be the hyperplane with the equation
$\varphi=0$.

(sec-quadrics-and-their-classification)=
## Quadrics and their classification

:::{prf:definition} Quadrics
:label: def-projective-quadric

Let $K$ be a field of characteristic different from $2$, and let $V$ be a vector space of dimension $n+1\geq2$ over $K$. A *quadric* in
$\mathbb{P}(V)$ is a set $[Q]=\{cQ:c\in K^\times\}$, where $Q\neq0$ is a quadratic form on $V$. Its *points* are the elements of

$$
Z(Q)=\{[v]\in\mathbb{P}(V):Q(v)=0\}.
$$

The *rank* of $[Q]$ is the rank of $Q$, and $[Q]$ is *nondegenerate* if $Q$ is nondegenerate, that is, if the rank is $n+1$. The
*vertex* of $[Q]$ is the projective subspace $\mathbb{P}(\operatorname{rad}Q)$. Its points are the *singular* points of $[Q]$. The
other points of $Z(Q)$ are *nonsingular*. For $n=2$ a quadric is called a *conic*.

Let $V'$ be another vector space over $K$. Quadrics $[Q]$ in $\mathbb{P}(V)$ and $[Q']$ in $\mathbb{P}(V')$ are *projectively
equivalent* if there are a bijective linear map $f\colon V\to V'$ and $c\in K^\times$ with $Q'(f(v))=cQ(v)$ for all $v\in V$.
:::

Since $Q(cv)=c^2Q(v)$, the set $Z(Q)$ is well defined, and it depends only on $[Q]$. It contains the vertex. Let $(b_0,\dots,b_n)$ be a
basis of $V$, and let $G=(a_{ij})$ be the matrix of $Q$. The point $[x_0b_0+\dots+x_nb_n]$ belongs to $Z(Q)$ if and only if

$$
\sum_{i,j=0}^na_{ij}x_ix_j=0,\qquad a_{ij}=a_{ji}.
$$

The rank of $[Q]$ is the rank of $G$. The partial derivative of the left side with respect to $x_i$ is $2\sum_ja_{ij}x_j$. So a point is
singular if and only if all partial derivatives are zero there. In the situation of the last part of the definition the projective map
$\mathbb{P}(f)$ takes $Z(Q)$ onto $Z(Q')$.

A quadric is more than the set of its points. The forms $x_0^2+x_1^2$ and $x_0^2+2x_1^2$ on $\mathbb{R}^2$ define two different quadrics in
$\mathbb{P}^1(\mathbb{R})$, and both have no points.

The quadratic forms on $V$ are a vector space, and by {prf:ref}`prop-quadratic-and-bilinear-forms`(2) its dimension is
$\frac12(n+1)(n+2)$. So the quadrics in $\mathbb{P}(V)$ are the points of a projective space of dimension $\frac12n(n+3)$. For a point
$[v]$ of $\mathbb{P}(V)$ the map $Q\mapsto Q(v)$ is linear and not zero. So the quadrics of which $[v]$ is a point are a hyperplane of this
space.

:::{prf:proposition} Hypersurfaces and lines
:label: prop-hypersurfaces-and-lines

Let $K$ be an arbitrary field, let $n\geq1$, and let $F\in K[X_0,\dots,X_n]$ be homogeneous of degree $d\geq1$. Let $\ell$ be a line of
$\mathbb{P}^n(K)$, let $[a]$ and $[b]$ be different points of $\ell$, and let

$$
f(S,T)=F(Sa+Tb)\in K[S,T].
$$

1. If $f=0$, then $F$ is zero at all points of $\ell$. If $f\neq0$, then $f$ is homogeneous of degree $d$. In this case let $m_p(F,\ell)$,
   for a point $p=[sa+tb]$ of $\ell$, be the largest integer $m\geq0$ such that $(tS-sT)^m$ divides $f$. It does not depend on the choice
   of $a$ and $b$, and it is the *intersection multiplicity* of $\ell$ and the hypersurface $F=0$ at $p$. We have $m_p(F,\ell)\geq1$ if and
   only if $F$ is zero at $p$.
1. If $f\neq0$, then

   $$
   \sum_{p\in\ell}m_p(F,\ell)\leq d.
   $$

   If $K$ is algebraically closed, then the sum is equal to $d$, and $F$ is zero at some point of $\ell$.
1. If $F$ is zero at more than $d$ points of $\ell$, then $F$ is zero at all points of $\ell$.
:::

:::{prf:proof}

(1) The points of $\ell$ are the points $[sa+tb]$ with $(s,t)\neq(0,0)$, and $F(sa+tb)=f(s,t)$. This proves the first statement, and the
second one holds because $F$ is homogeneous. Let $f\neq0$. By {prf:ref}`lem-linear-factors-of-binary-forms`(1) the form $tS-sT$ divides $f$
if and only if $f(s,t)=0$. This is the last statement. Let $[a']$ and $[b']$ also be different points of $\ell$, and let
$f'(S,T)=F(Sa'+Tb')$. There is an invertible matrix $P$ with $sa+tb=s'a'+t'b'$ for $(s',t')^{\mathsf T}=P(s,t)^{\mathsf T}$. The same
substitution is an automorphism of the ring $K[S,T]$ that takes $f'$ to $f$. It takes the linear form $t'S-s'T$ to a linear form that is
not zero and has the value $0$ at $(s,t)$, and this is a multiple of $tS-sT$. So both forms have the same multiplicity in $f'$ and in $f$.

(2) Let $p_1,\dots,p_k$ be different points of $\ell$, let $L_1,\dots,L_k$ be the linear forms that belong to them, and let $m_i$ be the
multiplicity at $p_i$. By {prf:ref}`lem-linear-factors-of-binary-forms`(1) the $L_i$ are prime elements of $K[S,T]$, and no two of them are
associated. The ring $K[S,T]$ is a unique factorisation domain by {prf:ref}`thm-polynomial-rings-over-ufds`(2). So $L_i$ occurs at least
$m_i$ times among the prime factors of $f$, and the product $L_1^{m_1}\cdots L_k^{m_k}$ divides $f$. Its degree is at most $d$, and this is
the inequality. If $K$ is algebraically closed, then $f$ is a product of $d$ linear forms by
{prf:ref}`lem-linear-factors-of-binary-forms`(2). Each of them is a multiple of $tS-sT$ for a point $[sa+tb]$, so the sum is at least $d$.
As $d\geq1$, there is a point with a positive multiplicity.

(3) By (1) and (2) this is not possible for $f\neq0$.
:::

:::{prf:theorem} Projective classification of quadrics
:label: thm-projective-classification-of-quadrics

Let $K$ be a field of characteristic different from $2$, and let $n\geq1$.

1. Let $[Q]$ and $[Q']$ be quadrics in projective spaces of dimension $n$ over $K$, and let $G$ and $G'$ be the matrices of $Q$ and $Q'$
   with respect to bases. The quadrics are projectively equivalent if and only if there are an invertible matrix $P$ and $c\in K^\times$
   with $P^{\mathsf T}G'P=cG$. Projectively equivalent quadrics have the same rank.
1. Every quadric of rank $r$ in a projective space of dimension $n$ over $K$ is projectively equivalent to a quadric in
   $\mathbb{P}^n(K)$ with the equation

   $$
   a_0x_0^2+\dots+a_{r-1}x_{r-1}^2=0,\qquad a_0,\dots,a_{r-1}\in K^\times.
   $$

1. Let $K$ be algebraically closed. Two quadrics in projective spaces of dimension $n$ over $K$ are projectively equivalent if and only
   if they have the same rank. A quadric of rank $r$ is projectively equivalent to the one with the equation $x_0^2+\dots+x_{r-1}^2=0$.
1. Let $K$ be an ordered field in which every positive element is a square, for example $K=\mathbb{R}$. For every quadric $[Q]$ in a
   projective space of dimension $n$ over $K$ there is exactly one pair $(p,q)$ of integers with $p\geq q\geq0$ and $1\leq p+q\leq n+1$ such
   that $[Q]$ is projectively equivalent to the quadric in $\mathbb{P}^n(K)$ with the equation

   $$
   x_0^2+\dots+x_{p-1}^2-x_p^2-\dots-x_{p+q-1}^2=0.
   $$

   It is the *type* of $[Q]$, and $\{p,q\}=\{p(Q),q(Q)\}$ for the signature $(p(Q),q(Q))$. The quadric has no points if and only if its
   type is $(n+1,0)$.
:::

:::{prf:proof}

(1) Let $f\colon V\to V'$ be a bijective linear map with the matrix $P$, and let $B$ and $B'$ be the bilinear forms of $Q$ and $Q'$. By
{prf:ref}`prop-quadratic-and-bilinear-forms`(3) we have $Q'(f(v))=cQ(v)$ for all $v$ if and only if $B'(f(v),f(w))=cB(v,w)$ for all $v$ and
$w$. By {prf:ref}`prop-gram-matrix` this means that $P^{\mathsf T}G'P=cG$. In this case $f(\operatorname{rad}Q)=\operatorname{rad}Q'$, so
the ranks are equal.

(2) This is {prf:ref}`thm-diagonalisation-of-quadratic-forms`, if the coefficients that are not zero come first.

(3) By {prf:ref}`thm-classification-of-quadratic-forms`(1) the form $Q$ is isometric to $x_0^2+\dots+x_{r-1}^2$. So quadrics of the same
rank are projectively equivalent. The converse is in (1).

(4) By {prf:ref}`thm-classification-of-quadratic-forms`(2) the form $Q$ is isometric to the form in the statement, with the numbers
$p=p(Q)$ and $q=q(Q)$. The form $-Q$ has the signature $(q(Q),p(Q))$, and $[-Q]=[Q]$. So we can choose $p\geq q$. Let $[Q]$ and $[Q']$ be
projectively equivalent, and let $Q'(f(v))=cQ(v)$. Then $Q'$ and $cQ$ have the same signature. It is $(p(Q),q(Q))$ for $c>0$ and
$(q(Q),p(Q))$ for $c<0$. So $\{p(Q'),q(Q')\}=\{p(Q),q(Q)\}$, and the pair is unique.

If $(p,q)=(n+1,0)$, then the form in the statement is positive definite, and the quadric has no points. If $q\geq1$, then the point with the
coordinates $x_0=x_p=1$ and $x_i=0$ for the other $i$ is a point of the quadric. If $q=0$ and $p\leq n$, then the point with $x_n=1$ and
$x_i=0$ for $i<n$ is one.
:::

So the real projective plane has five types of conics, namely $(1,0)$, $(2,0)$, $(1,1)$, $(3,0)$, and $(2,1)$. In $\mathbb{P}^3(\mathbb{R})$
there are in addition the types $(4,0)$, $(3,1)$, and $(2,2)$.

(sec-tangent-and-polar-hyperplanes)=
## Tangent and polar hyperplanes

:::{prf:proposition} Quadrics and lines
:label: prop-quadrics-and-lines

Let $K$ be a field of characteristic different from $2$, and let $[Q]$ be a quadric in $\mathbb{P}(V)$ with the bilinear form $B$.

1. Let $[a]$ and $[b]$ be different points of a line $\ell$, and let $\delta=B(a,b)^2-Q(a)Q(b)$. Exactly one of the following holds:

   * $Q(a)=B(a,b)=Q(b)=0$, and $\ell\subseteq Z(Q)$;
   * $\delta=0$, one of the three numbers is not zero, and $\ell$ contains exactly one point of $Z(Q)$;
   * $\delta\neq0$ is a square in $K$, and $\ell$ contains exactly two points of $Z(Q)$;
   * $\delta$ is not a square in $K$, and $\ell$ contains no point of $Z(Q)$.

1. Let $p=[v]$ be a nonsingular point of $[Q]$. The set

   $$
   T_p=\{[w]\in\mathbb{P}(V):B(v,w)=0\}
   $$

   is a hyperplane. It is the *tangent hyperplane* of $[Q]$ at $p$, and it contains $p$ and the vertex. Every line through $p$ that is not
   contained in $T_p$ contains exactly one point of $Z(Q)$ that is different from $p$. Every line $\ell$ through $p$ that is contained in
   $T_p$ is a *tangent* at $p$. It satisfies $\ell\subseteq Z(Q)$ or $\ell\cap Z(Q)=\{p\}$.
1. If $p$ is a singular point of $[Q]$, then every line $\ell$ through $p$ satisfies $\ell\subseteq Z(Q)$ or $\ell\cap Z(Q)=\{p\}$.
:::

:::{prf:proof}

(1) Let $\alpha=Q(a)$, $\beta=B(a,b)$, and $\gamma=Q(b)$. The points of $\ell$ are the points $[sa+tb]$ with $(s,t)\neq(0,0)$, and

$$
Q(sa+tb)=\alpha s^2+2\beta st+\gamma t^2.
$$

If $\alpha=\beta=\gamma=0$, then $\ell\subseteq Z(Q)$. Let $\alpha\neq0$. Then

$$
\alpha Q(sa+tb)=(\alpha s+\beta t)^2-\delta t^2.
$$

If this is zero, then $t\neq0$, since $t=0$ gives $s=0$. So we can take $t=1$, and the points of $Z(Q)$ on $\ell$ belong to the solutions
$s\in K$ of $(\alpha s+\beta)^2=\delta$. There is exactly one for $\delta=0$, there are two if $\delta\neq0$ is a square, because $K$ has a
characteristic different from $2$, and there is none otherwise. The case $\gamma\neq0$ is the same with $a$ and $b$ exchanged. Let
$\alpha=\gamma=0$ and $\beta\neq0$. Then $\delta=\beta^2$ is a square, and $2\beta st$ is zero exactly for the two points $[a]$ and $[b]$.
The four cases exclude each other.

(2) As $v\notin\operatorname{rad}Q$, the linear form $w\mapsto B(v,w)$ is not zero. So $T_p$ is a hyperplane. It contains $p$, since
$B(v,v)=Q(v)=0$, and it contains the vertex. A line through $p$ consists of the points $[sv+tw]$ for some $w$, and

$$
Q(sv+tw)=t\bigl(2sB(v,w)+tQ(w)\bigr).
$$

The line is contained in $T_p$ if and only if $B(v,w)=0$. If $B(v,w)\neq0$, then the only point of $Z(Q)$ with $t\neq0$ is the one with
$s=-Q(w)$ and $t=2B(v,w)$. If $B(v,w)=0$, then $Q(sv+tw)=t^2Q(w)$. For $Q(w)=0$ the line is contained in $Z(Q)$, and for $Q(w)\neq0$ only
the point $p$ belongs to $Z(Q)$.

(3) Here $B(v,w)=0$ for all $w\in V$, and the last argument applies.
:::

For $n=1$ the tangent hyperplane of a nonsingular point $p$ is the point $p$.

:::{prf:theorem} Polar hyperplanes
:label: thm-polar-hyperplanes

Let $K$ be a field of characteristic different from $2$, and let $[Q]$ be a quadric in $\mathbb{P}(V)$ with the bilinear form $B$. For a
point $p=[v]$ that does not belong to the vertex the hyperplane

$$
p^\perp=\{[w]\in\mathbb{P}(V):B(v,w)=0\}
$$

is the *polar hyperplane* of $p$.

1. Let $p$ and $q$ be points that do not belong to the vertex. Then $q\in p^\perp$ if and only if $p\in q^\perp$. We have $p\in p^\perp$
   if and only if $p\in Z(Q)$, and then $p^\perp=T_p$.
1. Let $p\notin Z(Q)$ and $q\in Z(Q)$, and let $\ell$ be the line through $p$ and $q$. If $q\in p^\perp$, then $\ell\cap Z(Q)=\{q\}$. If
   $q\notin p^\perp$, then $\ell$ contains exactly two points of $Z(Q)$.
1. Let $p\notin Z(Q)$, and let $\ell$ be a line through $p$ that contains two different points $a$ and $b$ of $Z(Q)$. Then $\ell$ and
   $p^\perp$ have exactly one common point. It is the harmonic conjugate of $p$ with respect to $a$ and $b$.
1. Let $[Q]$ be nondegenerate. Then $p\mapsto p^\perp$ is a polarity, and every hyperplane of $\mathbb{P}(V)$ is the polar hyperplane of
   exactly one point. This point is called the *pole* of the hyperplane.
:::

:::{prf:proof}

(1) The form $B$ is symmetric, and $B(v,v)=Q(v)$. If $p\in Z(Q)$, then $p$ is nonsingular, and the definitions of $p^\perp$ and $T_p$ are
the same.

(2) Let $q=[w]$. Then $Q(w)=0$, and

$$
Q(sv+tw)=s\bigl(sQ(v)+2tB(v,w)\bigr).
$$

If $B(v,w)=0$, this is zero only for $s=0$, that is, at $q$. If $B(v,w)\neq0$, it is zero at $q$ and at one other point, with
$s=-2B(v,w)$ and $t=Q(v)$.

(3) Let $\ell=\mathbb{P}(W)$. Since $p\notin Z(Q)$, the line is not contained in $Z(Q)$, and by {prf:ref}`prop-quadrics-and-lines`(1)
we have $\delta\neq0$ for two points of $\ell$. As $-\delta$ is the determinant of the matrix of the restriction of $B$ to $W$, this
restriction is nondegenerate. By {prf:ref}`prop-conjugate-points-on-a-line`(1) the point $p$ is conjugate to exactly one point
$\gamma(p)$ of $\ell$, and $\gamma$ is a bijection of $\ell$ with $\gamma(a)=a$ and $\gamma(b)=b$. So $\gamma(p)$ is the only point of
$\ell\cap p^\perp$, and it is different from $a$ and $b$. By {prf:ref}`prop-conjugate-points-on-a-line`(2) the points
$a,b;p,\gamma(p)$ are harmonic.

(4) This is {prf:ref}`thm-correlations-and-bilinear-forms`(1) and (3) for the symmetric form $B$.
:::

Let $p\notin Z(Q)$, and let $q$ be a nonsingular point of $[Q]$. By (1) the line through $p$ and $q$ is a tangent at $q$ if and only if
$q\in p^\perp$. So the tangents that pass through $p$ touch the quadric in the nonsingular points of $Z(Q)\cap p^\perp$.

(sec-points-of-a-quadric)=
## The points of a quadric

:::{prf:proposition} Projection of a quadric from a point
:label: prop-projection-of-a-quadric

Let $K$ be a field of characteristic different from $2$, and let $p=[e]$ be a nonsingular point of a quadric $[Q]$ in $\mathbb{P}(V)$.

1. There are $f\in V$ and a linear subspace $U$ of $V$ with $\dim U=n-1$ such that $V=Ke\oplus Kf\oplus U$ and

   $$
   Q(xe+yf+u)=xy+Q(u)\qquad\text{for all }x,y\in K\text{ and }u\in U.
   $$

   The rank of the restriction of $Q$ to $U$ is the rank of $Q$ minus $2$.
1. Let $H$ be a hyperplane with $p\notin H$. For $q\in Z(Q)\setminus T_p$ let $\pi(q)$ be the common point of $H$ and the line through
   $p$ and $q$. Then $\pi$ is a bijection from $Z(Q)\setminus T_p$ to $H\setminus T_p$. In the situation of (1) let $H$ be the hyperplane
   $x=0$. Then $H\setminus T_p$ consists of the points $[f+u]$ with $u\in U$, and

   $$
   \pi^{-1}([f+u])=[-Q(u)e+f+u].
   $$

1. In the situation of (1) the set $Z(Q)\cap T_p$ consists of $p$ and of the points of the lines that join $p$ to a point $[u]$ with
   $u\in U\setminus\{0\}$ and $Q(u)=0$.
1. Let $K=\mathbb{F}_q$ be a finite field with an odd number $q$ of elements, and let $Q$ be nondegenerate with the matrix $G$. The
   number of the points of $[Q]$ is

   $$
   \frac{q^n-1}{q-1}\quad\text{if }n\text{ is even, and}\quad\frac{q^n-1}{q-1}+\varepsilon q^{(n-1)/2}\quad\text{if }n\text{ is odd.}
   $$

   Here $\varepsilon=1$ if $(-1)^{(n+1)/2}\det G$ is a square in $\mathbb{F}_q$, and $\varepsilon=-1$ otherwise.
:::

:::{prf:proof}

(1) As $p$ is nonsingular, there is a vector $w$ with $B(e,w)=\frac12$. Let $f=w-Q(w)e$. Since $Q(e)=0$, we have $B(e,f)=\frac12$ and

$$
Q(f)=Q(w)-2Q(w)B(e,w)=0.
$$

The matrix of $B$ on $E=Ke+Kf$ has the determinant $-\frac14$. So $B$ is nondegenerate on $E$, and by
{prf:ref}`thm-bilinear-orthogonal-complement`(2) we have $V=E\oplus U$ with $U=E^\perp$. This gives the formula. A vector of $E\oplus U$ is
in the radical of $Q$ if and only if it is in $U$ and in the radical of the restriction of $Q$ to $U$. So the radicals are equal, and the
ranks differ by $2$.

(2) Let $q\in Z(Q)\setminus T_p$. The line $\ell$ through $p$ and $q$ is not contained in $H$, so it has exactly one point $\pi(q)$ in
common with $H$. If $\pi(q)$ were in $T_p$, then $\ell$ would be contained in $T_p$. So $\pi(q)\in H\setminus T_p$. Conversely, let $h\in
H\setminus T_p$. The line through $p$ and $h$ is not contained in $T_p$. By {prf:ref}`prop-quadrics-and-lines`(2) it contains
exactly one point $q\neq p$ of $Z(Q)$, and $q\notin T_p$. So $q$ is the only point with $\pi(q)=h$.

In the situation of (1) we have $B(e,xe+yf+u)=\frac12y$. So $T_p$ is the hyperplane $y=0$, and $H\setminus T_p$ consists of the points
$[yf+u]$ with $y\neq0$. We can take $y=1$. The point $[-Q(u)e+f+u]$ is on the line through $p$ and $[f+u]$, it is different from $p$, and
$Q(-Q(u)e+f+u)=0$.

(3) The points of $T_p$ are the points $[xe+u]$, and $Q(xe+u)=Q(u)$. So such a point belongs to $Z(Q)$ if and only if $Q(u)=0$. For $u=0$ it
is $p$, and for $u\neq0$ it is on the line through $p$ and $[u]$.

(4) We use induction on $n$ and also admit $n=0$. Then $V$ has dimension $1$, the quadric has no points, and $\frac{q^0-1}{q-1}=0$. Let
$n=1$. With the two vectors of a basis, {prf:ref}`prop-quadrics-and-lines`(1) applies with $\delta=-\det G\neq0$. So there are two
points if $-\det G$ is a square, and none otherwise. This is $1+\varepsilon$.

Let $n\geq2$. The form $Q$ is a polynomial of degree $2$ in $n+1\geq3$ variables without a constant term. By
{prf:ref}`thm-chevalley-warning` there is $e\neq0$ with $Q(e)=0$. The point $p=[e]$ is nonsingular, since $Q$ is nondegenerate. By (1) the
restriction of $Q$ to $U$ is nondegenerate. Let $N'$ be the number of the points $[u]$ of $\mathbb{P}(U)$ with $Q(u)=0$. By (2) there are
$q^{n-1}$ points in $Z(Q)\setminus T_p$. By (3) there are $1+qN'$ points in $Z(Q)\cap T_p$, because the lines that join $p$ to different
points of $\mathbb{P}(U)$ have only $p$ in common. So the number of the points is

$$
N=q^{n-1}+1+qN'.
$$

We have $q^{n-1}+1+q\frac{q^{n-2}-1}{q-1}=\frac{q^n-1}{q-1}$. For even $n$ this proves the statement by induction. Let $n$ be odd, let $G'$
be the matrix of the restriction of $Q$ to $U$, and let $\varepsilon'$ be the number that belongs to it. Then $q\varepsilon'q^{(n-3)/2}=
\varepsilon'q^{(n-1)/2}$. With respect to a basis of $V$ that consists of $e$, $f$, and a basis of $U$, the matrix of $Q$ has the
determinant $-\frac14\det G'$. By {prf:ref}`prop-gram-matrix`(2) the determinants of two matrices of $Q$ differ by a factor that is
a square. So $(-1)^{(n+1)/2}\det G$ is a square if and only if $(-1)^{(n-1)/2}\det G'$ is a square, and $\varepsilon=\varepsilon'$.
:::

For example, a nondegenerate conic over $\mathbb{F}_q$ with odd $q$ has $q+1$ points. A nondegenerate quadric of a space of dimension $3$
over $\mathbb{F}_q$ has $(q+1)^2$ points if $\det G$ is a square, and $q^2+1$ points otherwise.

:::{prf:theorem} A quadric is determined by its points
:label: thm-quadric-determined-by-its-points

Let $K$ be a field of characteristic different from $2$ with more than three elements. Let $[Q]$ be a quadric in $\mathbb{P}(V)$ that has a
nonsingular point, and let $[Q']$ be a quadric in $\mathbb{P}(V)$ with $Z(Q)\subseteq Z(Q')$. Then $[Q']=[Q]$.
:::

:::{prf:proof}

By {prf:ref}`prop-projection-of-a-quadric`(1) we can write $V=Ke\oplus Kf\oplus U$ with $Q(xe+yf+u)=xy+Q(u)$. The points $[e]$ and $[f]$
belong to $Z(Q)$, so $Q'(e)=Q'(f)=0$. Let $B'$ be the bilinear form of $Q'$. With $c=2B'(e,f)$, $\lambda(u)=2B'(e,u)$, and
$\mu(u)=2B'(f,u)$ we have

$$
Q'(xe+yf+u)=cxy+x\lambda(u)+y\mu(u)+Q'(u).
$$

Let $u\in U$ and $t\in K^\times$. The vector $te-t^{-1}Q(u)f+u$ is not zero, and $Q$ is zero there. So $Q'$ is zero there, and after a
multiplication by $t$ we get

$$
\lambda(u)t^2+\bigl(Q'(u)-cQ(u)\bigr)t-Q(u)\mu(u)=0.
$$

This holds for all $t\in K^\times$, and $K^\times$ has at least three elements. A polynomial of degree at most $2$ with three different
zeros is $0$. So $\lambda(u)=0$ and $Q'(u)=cQ(u)$. If we exchange $e$ and $f$, we get $\mu(u)=0$ in the same way. So $Q'=cQ$, and $c\neq0$
because $Q'\neq0$.
:::

Both hypotheses are needed. The quadrics $x_0^2+x_1^2=0$ and $x_0^2+2x_1^2=0$ in $\mathbb{P}^1(\mathbb{R})$ have no points. Over
$\mathbb{F}_3$ the nondegenerate conic $x_0x_1+x_2^2=0$ has the four points $[1,0,0]$, $[0,1,0]$, $[1,-1,1]$, and $[1,-1,-1]$. They are also
points of the conic $(x_0+x_1)x_2=0$, which has rank $2$.

:::{prf:proposition} Degenerate quadrics
:label: prop-degenerate-quadrics

Let $K$ be a field of characteristic different from $2$, and let $[Q]$ be a quadric of rank $r$ in $\mathbb{P}(V)$ with the vertex $S$.

1. Let $U$ be a linear subspace with $V=U\oplus\operatorname{rad}Q$. Then $\dim U=r$, and the restriction of $Q$ to $U$ is nondegenerate.
   The set $Z(Q)$ is the union of $S$ and of the projective subspaces $\langle S\cup\{[u]\}\rangle$, where $[u]$ is a point of
   $\mathbb{P}(U)$ with $Q(u)=0$.
1. We have $r=1$ if and only if $Q=c\varphi^2$ with a linear form $\varphi\neq0$ and $c\in K^\times$. Then $Z(Q)=S=H_\varphi$.
1. The form $Q$ is a product $\varphi\psi$ of two linearly independent linear forms if and only if $r=2$ and $[Q]$ has a nonsingular
   point. In this case $Z(Q)=H_\varphi\cup H_\psi$ and $S=H_\varphi\cap H_\psi$. The form $a_0x_0^2+a_1x_1^2$ on $K^{n+1}$ with
   $a_0,a_1\in K^\times$ is such a product if and only if $-a_0a_1$ is a square in $K$.
1. If $r\geq3$, $[Q]$ has a nonsingular point, and $K$ has more than three elements, then $Z(Q)$ is not contained in the union of two
   hyperplanes.
:::

:::{prf:proof}

(1) For $u\in U$ and $w\in\operatorname{rad}Q$ we have $Q(u+w)=Q(u)$. So $[u+w]$ is a point of $[Q]$ if and only if $Q(u)=0$. For $u=0$ this
is a point of $S$, and for $u\neq0$ it is a point of $\langle S\cup\{[u]\}\rangle$. If $u\in U$ is orthogonal to $U$, then it is orthogonal
to $V$, so $u\in U\cap\operatorname{rad}Q=\{0\}$.

(2) If $r=1$, then $Q=a_0x_0^2$ in suitable coordinates by {prf:ref}`thm-diagonalisation-of-quadratic-forms`. Conversely, every linear
form $\varphi\neq0$ is the coordinate $x_0$ for some basis of $V$. Then $c\varphi^2$ has the rank $1$, and its radical is the kernel of
$\varphi$.

(3) Let $Q=\varphi\psi$ with linearly independent $\varphi$ and $\psi$. We choose coordinates with $x_0=\varphi$ and $x_1=\psi$. Then
$Q=x_0x_1$ has the rank $2$, its radical is given by $x_0=x_1=0$, and $[0,1,0,\dots,0]$ is a nonsingular point. Conversely, let $r=2$, and
let $[Q]$ have a nonsingular point. By {prf:ref}`prop-projection-of-a-quadric`(1) we have $Q(xe+yf+u)=xy+Q(u)$, and the restriction
of $Q$ to $U$ has the rank $0$, so it is zero. Thus $Q$ is the product of the coordinates $x$ and $y$.

The vertex of the quadric $a_0x_0^2+a_1x_1^2=0$ is given by $x_0=x_1=0$. So it has a nonsingular point if and only if there is
$(x_0,x_1)\neq(0,0)$ with $a_0x_0^2+a_1x_1^2=0$. By {prf:ref}`prop-quadrics-and-lines`(1) this holds if and only if
$\delta=-a_0a_1$ is a square.

(4) Let $Z(Q)\subseteq H_\varphi\cup H_\psi$, and let $Q'=\varphi\psi$. Then $Z(Q)\subseteq Z(Q')$, and
{prf:ref}`thm-quadric-determined-by-its-points` gives $[Q']=[Q]$. But the rank of $Q'$ is at most $2$ by (2) and (3).
:::

A quadric of rank $1$ is called a *double hyperplane*, and one as in (3) is a *pair of hyperplanes*. For $3\leq r\leq n$ the
quadric is a *cone*: by (1) its points are the points of the vertex $S$ and of the projective subspaces that join $S$ to the points of
a nondegenerate quadric in $\mathbb{P}(U)$.

(sec-subspaces-of-a-quadric)=
## Projective subspaces of a quadric

:::{prf:theorem} Projective subspaces of a quadric
:label: thm-linear-subspaces-of-quadrics

Let $K$ be a field of characteristic different from $2$, and let $[Q]$ be a nondegenerate quadric in $\mathbb{P}(V)$, where $\dim V=n+1$.

1. A projective subspace $\mathbb{P}(W)$ of $\mathbb{P}(V)$ is contained in $Z(Q)$ if and only if $W\subseteq W^\perp$. In this case its
   dimension is at most $\frac{n-1}2$.
1. All projective subspaces that are maximal among the projective subspaces contained in $Z(Q)$ have the same dimension.
1. If $K$ is algebraically closed, then this dimension is the largest integer that is at most $\frac{n-1}2$.
1. If $K$ is an ordered field in which every positive element is a square, and $[Q]$ has the type $(p,q)$, then this dimension is $q-1$.

Here the empty set has the dimension $-1$, and it is the only projective subspace contained in $Z(Q)$ if $[Q]$ has no points.
:::

:::{prf:proof}

(1) The subspace is contained in $Z(Q)$ if and only if the restriction of $Q$ to $W$ is zero. By
{prf:ref}`prop-quadratic-and-bilinear-forms`(3) this means that $B$ is zero on $W$. By {prf:ref}`thm-bilinear-orthogonal-complement`(3) we
have $\dim W^\perp=n+1-\dim W$. So $2\dim W\leq n+1$, and the dimension of $\mathbb{P}(W)$ is $\dim W-1\leq\frac{n-1}2$.

(2) Let $\mathbb{P}(W_1)$ and $\mathbb{P}(W_2)$ be maximal, and suppose that $\dim W_1<\dim W_2$. Let $W_0=W_1\cap W_2$. The linear map
that takes $w\in W_2$ to the linear form $B(w,\cdot)$ on $W_1$ has values in the space of the linear forms on $W_1$ that are zero on $W_0$,
because $B$ is zero on $W_2$. This space has the dimension $\dim W_1-\dim W_0$. So by {prf:ref}`thm-rank-nullity` the kernel $W_2\cap
W_1^\perp$ has at least the dimension

$$
\dim W_2-\dim W_1+\dim W_0>\dim W_0.
$$

So there is $w\in W_2\cap W_1^\perp$ with $w\notin W_0$, and then $w\notin W_1$. As $B(w,w)=0$ and $w\in W_1^\perp$, the form $B$ is zero on
$W_1+Kw$. This contradicts the maximality of $\mathbb{P}(W_1)$.

(3) By {prf:ref}`thm-projective-classification-of-quadrics`(3) we can assume that $Q=x_0^2+\dots+x_n^2$ on $K^{n+1}$. Let $i\in K$ with
$i^2=-1$, let $(e_0,\dots,e_n)$ be the standard basis, and let $k$ be the largest integer with $2k\leq n+1$. The vectors
$e_{2j}+ie_{2j+1}$ with $0\leq j<k$ are linearly independent, and $B$ is zero on their span. So there is a subspace of dimension $k-1$ in
$Z(Q)$, and $k-1$ is the largest integer that is at most $\frac{n-1}2$.

(4) We can assume that $Q$ is the form of {prf:ref}`thm-projective-classification-of-quadrics`(4) with $p+q=n+1$. Let $B$ be zero on $W$.
Then $W$ has the intersection $\{0\}$ with the span $E$ of $e_0,\dots,e_{p-1}$, on which $Q$ is positive definite. So $\dim W\leq n+1-p=q$.
The vectors $e_j+e_{p+j}$ with $0\leq j<q$ span a subspace of dimension $q$ on which $B$ is zero.
:::

:::{prf:theorem} The two families of lines of a quadric surface
:label: thm-rulings-of-a-quadric-surface

Let $K$ be a field of characteristic different from $2$. Let $M_2(K)$ be the space of the matrices with two rows and two columns. It has the
dimension $4$, and $\det$ is a nondegenerate quadratic form on it.

1. Let $[Q]$ be a nondegenerate quadric in a projective space of dimension $3$ over $K$, and let $Z(Q)$ contain a line. Then $[Q]$ is
   projectively equivalent to $[\det]$ in $\mathbb{P}(M_2(K))$.
1. The map

   $$
   \sigma\colon\mathbb{P}^1(K)\times\mathbb{P}^1(K)\to\mathbb{P}(M_2(K)),\qquad([u],[w])\mapsto[uw^{\mathsf T}],
   $$

   where $u$ and $w$ are columns, is a bijection onto $Z(\det)$.
1. For $a,b\in\mathbb{P}^1(K)$ let $A_a=\sigma(\{a\}\times\mathbb{P}^1(K))$ and $B_b=\sigma(\mathbb{P}^1(K)\times\{b\})$. These sets are
   lines, and they are all the lines that are contained in $Z(\det)$. Different lines $A_a$ and $A_{a'}$ are disjoint, and so are different
   lines $B_b$ and $B_{b'}$. The lines $A_a$ and $B_b$ have exactly the point $\sigma(a,b)$ in common.
1. The tangent plane of $[\det]$ at the point $\sigma(a,b)$ meets $Z(\det)$ in $A_a\cup B_b$. Every plane that contains the line $A_a$ or
   the line $B_b$ is the tangent plane at a point of this line.
:::

:::{prf:proof}

In the coordinates $X=\begin{pmatrix}x_0&x_1\\x_2&x_3\end{pmatrix}$ we have $\det X=x_0x_3-x_1x_2$. The bilinear form of $\det$ is

$$
B(X,Y)=\tfrac12(x_0y_3+x_3y_0-x_1y_2-x_2y_1),
$$

and it is nondegenerate.

(1) Let $\mathbb{P}(W)\subseteq Z(Q)$ be a line, and let $(e_1,e_2)$ be a basis of $W$. The bilinear form $B$ of $Q$ is zero on $W$, and
$\dim W^\perp=2$, so $W^\perp=W$. The linear map that takes $v\in V$ to the linear form $B(\cdot,v)$ on $W$ has the kernel $W^\perp$ of
dimension $2$. So it is surjective, and there are $g_1,g_2\in V$ with $B(e_i,g_i)=\frac12$ and $B(e_i,g_j)=0$ for $i\neq j$. Let

$$
f_j=g_j-B(g_j,g_1)e_1-B(g_j,g_2)e_2\qquad(j=1,2).
$$

Then $B(e_i,f_j)=B(e_i,g_j)$, and

$$
B(f_j,f_k)=B(g_j,g_k)-\tfrac12B(g_j,g_k)-\tfrac12B(g_k,g_j)=0
$$

for $j,k\in\{1,2\}$. If $xe_1+ye_2+x'f_1+y'f_2=0$, then the products with $f_1$, $f_2$, $e_1$, and $e_2$ show that all coefficients are
zero. So the four vectors are a basis of $V$, and $Q(xe_1+ye_2+x'f_1+y'f_2)=xx'+yy'$. With $x_0=x$, $x_3=x'$, $x_1=-y$, and $x_2=y'$ this
is the form $\det$.

(2) For columns $u=(u_1,u_2)^{\mathsf T}$ and $w=(w_1,w_2)^{\mathsf T}$ that are not zero the matrix $uw^{\mathsf T}$ is not zero, and its
determinant is $u_1w_1u_2w_2-u_1w_2u_2w_1=0$. Its columns are $w_1u$ and $w_2u$, and its rows are $u_1w^{\mathsf T}$ and $u_2w^{\mathsf T}$.
So $[u]$ and $[w]$ are determined by the point $[uw^{\mathsf T}]$, and $\sigma$ is injective. Let $X\neq0$ with $\det X=0$. Its columns are
linearly dependent, so they are multiples $w_1u$ and $w_2u$ of one column $u\neq0$, and $X=uw^{\mathsf T}$.

(3), (4) For fixed $u$ the map $w\mapsto uw^{\mathsf T}$ is linear and injective. So $A_a$ is a line, and in the same way $B_b$ is a line.
By (2) the lines have the intersections in the statement. Let $q=\sigma(a,b)$ with $a=[u]$ and $b=[w]$. We show that $T_q\cap
Z(\det)=A_a\cup B_b$. Let $g$ and $h$ be invertible matrices with $gu=hw=(1,0)^{\mathsf T}$. The linear map $X\mapsto gXh^{\mathsf T}$
multiplies $\det$ by $\det g\det h$. So it takes $Z(\det)$ to itself and the tangent plane at a point to the tangent plane at the image. It
takes $uw^{\mathsf T}$ to $gu(hw)^{\mathsf T}$, and so it takes $A_{[u]}$ to $A_{[gu]}$ and $B_{[w]}$ to $B_{[hw]}$. So we can assume that
$u=w=(1,0)^{\mathsf T}$. The tangent plane at $[uw^{\mathsf T}]$ is then $x_3=0$. A point of it belongs to $Z(\det)$ if and only if
$x_1x_2=0$. For $x_2=0$ these are the points of $A_a$, and for $x_1=0$ the points of $B_b$.

Let $\ell\subseteq Z(\det)$ be a line, and let $q=\sigma(a,b)$ be a point of $\ell$. By {prf:ref}`prop-quadrics-and-lines`(2) the
line is contained in $T_q$, since otherwise it would contain only two points of $Z(\det)$. So $\ell\subseteq A_a\cup B_b$. A line that is
different from $A_a$ and $B_b$ and contains $q$ has only $q$ in common with both lines. So $\ell=A_a$ or $\ell=B_b$.

Let $\ell=\mathbb{P}(W)$ be one of the lines, and let $E$ be a plane with $\ell\subseteq E$. As $[\det]$ is nondegenerate, $E$ is equal to
$\mathbb{P}((KX)^\perp)$ for some $X\neq0$ by {prf:ref}`thm-polar-hyperplanes`(4). From $W\subseteq(KX)^\perp$ we get $X\in W^\perp$. By
{prf:ref}`thm-linear-subspaces-of-quadrics`(1) and {prf:ref}`thm-bilinear-orthogonal-complement`(3) we have $W^\perp=W$. So $[X]$ is a
point of $\ell$, and $E$ is the tangent plane there.
:::

So through every point of a nondegenerate quadric surface that contains a line pass exactly two lines of the surface, one from each family.
Over an algebraically closed field every nondegenerate quadric surface contains a line by {prf:ref}`thm-linear-subspaces-of-quadrics`(3).
Over $\mathbb{R}$ these are the surfaces of type $(2,2)$. The quadrics of type $(3,1)$ contain points but no lines. An ellipsoid, for
example the sphere $x_1^2+x_2^2+x_3^2-x_0^2=0$, is of this type.

:::{prf:theorem} The quadric through three disjoint lines
:label: thm-quadric-through-three-skew-lines

Let $K$ be a field of characteristic different from $2$, and let $\ell_1$, $\ell_2$, and $\ell_3$ be pairwise disjoint lines of a
projective space of dimension $3$ over $K$. There is exactly one quadric $[Q]$ with $\ell_1\cup\ell_2\cup\ell_3\subseteq Z(Q)$. It is
nondegenerate. The lines $\ell_1$, $\ell_2$, and $\ell_3$ belong to the same of the two families of lines in $Z(Q)$, and the other family
consists of the lines that meet $\ell_1$, $\ell_2$, and $\ell_3$.
:::

:::{prf:proof}

Let the space be $\mathbb{P}(V)$, and let $\ell_i=\mathbb{P}(W_i)$. As $W_1\cap W_2=\{0\}$, we have $V=W_1\oplus W_2$. As $W_3\cap
W_1=W_3\cap W_2=\{0\}$, the projections from $W_3$ to $W_1$ and to $W_2$ are injective, and so they are bijective. So there is a bijective
linear map $g\colon W_1\to W_2$ with $W_3=\{w+g(w):w\in W_1\}$. Let $(b_1,b_2)$ be a basis of $W_1$. We use the coordinates
$(x_1,x_2,y_1,y_2)$ of the vector $x_1b_1+x_2b_2+y_1g(b_1)+y_2g(b_2)$. Then $W_1$ is given by $y=0$, $W_2$ by $x=0$, and $W_3$ by $x=y$.

A quadratic form $Q$ on $V$ is zero on $W_1$ and on $W_2$ if and only if

$$
Q=a_{11}x_1y_1+a_{12}x_1y_2+a_{21}x_2y_1+a_{22}x_2y_2
$$

with $a_{ij}\in K$. It is also zero on $W_3$ if and only if $a_{11}x_1^2+(a_{12}+a_{21})x_1x_2+a_{22}x_2^2$ is the zero form, and by
{prf:ref}`prop-quadratic-and-bilinear-forms`(2) this means that $a_{11}=a_{22}=0$ and $a_{21}=-a_{12}$. So $Q=a(x_1y_2-x_2y_1)$ with
$a\in K$, and there is exactly one quadric. We identify the vector with the matrix with the columns $(x_1,x_2)^{\mathsf T}$ and
$(y_1,y_2)^{\mathsf T}$. Then the quadric is $[\det]$. In the notation of {prf:ref}`thm-rulings-of-a-quadric-surface`, the spaces $W_1$,
$W_2$, and $W_3$ consist of the matrices $uw^{\mathsf T}$, where $u$ is any column and $w^{\mathsf T}$ is $(1,0)$, $(0,1)$, or $(1,1)$. So
the three lines are lines $B_b$. Every line $A_a$ meets them.

Let $m$ be a line that meets $\ell_1$, $\ell_2$, and $\ell_3$. As these lines are disjoint, $m$ contains three different points of $Z(Q)$.
So $m\subseteq Z(Q)$ by {prf:ref}`prop-quadrics-and-lines`(1). If $m$ were a line $B_b$, then it would be equal to $\ell_1$, because
it meets $\ell_1$, and also to $\ell_2$. So $m$ is a line $A_a$.
:::

(sec-dual-quadric)=
## The dual quadric

:::{prf:proposition} The dual quadric
:label: prop-dual-quadric

Let $K$ be a field of characteristic different from $2$, and let $[Q]$ be a nondegenerate quadric in $\mathbb{P}(V)$. Let $f\colon V\to V^*$
be the bijective linear map that takes $v$ to the linear form $w\mapsto B(w,v)$, and let $Q^*(\varphi)=Q(f^{-1}(\varphi))$ for $\varphi\in
V^*$.

1. The form $Q^*$ defines a nondegenerate quadric $[Q^*]$ in $\mathbb{P}(V^*)$, which depends only on $[Q]$. It is the *dual quadric*. If
   $G$ is the matrix of $Q$ with respect to a basis of $V$, then $G^{-1}$ is the matrix of $Q^*$ with respect to the dual basis.
1. A point $[\varphi]$ of $\mathbb{P}(V^*)$ belongs to $Z(Q^*)$ if and only if the hyperplane $H_\varphi$ is the tangent hyperplane of
   $[Q]$ at a point of $Z(Q)$.
1. If $V^{**}$ is identified with $V$, then $[Q^{**}]=[Q]$.
:::

:::{prf:proof}

By {prf:ref}`thm-nondegenerate-bilinear-forms` the map $f$ is bijective.

(1) Let $(b_0,\dots,b_n)$ be a basis of $V$. If $v$ has the coordinate column $\xi$, then $f(v)$ has the value $B(b_i,v)$ at $b_i$. So its
coordinates with respect to the dual basis are the entries of $G\xi$. If $\varphi$ has the coordinate column $\eta$, then

$$
Q^*(\varphi)=(G^{-1}\eta)^{\mathsf T}G(G^{-1}\eta)=\eta^{\mathsf T}G^{-1}\eta,
$$

since $G$ is symmetric. So $G^{-1}$ is the matrix of $Q^*$, and $Q^*$ is nondegenerate. If $Q$ is replaced by $cQ$, then $G^{-1}$ is
replaced by $c^{-1}G^{-1}$.

(2) Let $\varphi=f(v)$. Then $Q^*(\varphi)=Q(v)$, and $H_\varphi$ consists of the points $[w]$ with $B(w,v)=0$. So if $[\varphi]\in Z(Q^*)$,
then $[v]\in Z(Q)$ and $H_\varphi=T_{[v]}$. Conversely, let $H_\varphi=T_{[v']}$ with $[v']\in Z(Q)$. Then $\varphi$ is a multiple of
$f(v')$, and $Q^*(\varphi)=0$.

(3) The matrix of $Q^{**}$ is $(G^{-1})^{-1}=G$.
:::

So a hyperplane $a_0x_0+\dots+a_nx_n=0$ is a tangent hyperplane of a nondegenerate quadric with the matrix $G$ if and only if
$a^{\mathsf T}G^{-1}a=0$ for the column $a$ of its coefficients.

(sec-affine-and-euclidean-quadrics)=
## Affine and Euclidean quadrics

:::{prf:definition} Affine quadrics
:label: def-affine-quadric

Let $K$ be a field of characteristic different from $2$, and let $P$ be an affine space of dimension $n\geq1$ over the vector space $V_0$
over $K$. A *quadratic function* on $P$ is a map $F\colon P\to K$ for which there are $z\in P$, a quadratic form $F_\infty\neq0$ on
$V_0$, a linear form $\lambda$ on $V_0$, and $c\in K$ with

$$
F(z+v)=F_\infty(v)+2\lambda(v)+c\qquad\text{for all }v\in V_0.
$$

An *affine quadric* in $P$ is a set $[F]=\{cF:c\in K^\times\}$, where $F$ is a quadratic function on $P$. Its *points* are the
points $p\in P$ with $F(p)=0$. Affine quadrics $[F]$ in $P$ and $[F']$ in $P'$ are *affinely equivalent* if there are an affine
isomorphism $g\colon P\to P'$ and $c\in K^\times$ with $F'(g(p))=cF(p)$ for all $p\in P$.

The *projective completion* of $[F]$ with respect to $z$ is the quadric $[\hat F]$ in $\mathbb{P}(K\oplus V_0)$ with

$$
\hat F(x_0,v)=F_\infty(v)+2x_0\lambda(v)+cx_0^2.
$$
:::

A point $z+v$ of $P$ is identified with the point $[1,v]$ of $\mathbb{P}(K\oplus V_0)$. The other points of this space are the points
$[0,v]$ of the *hyperplane at infinity* $x_0=0$, and by {prf:ref}`thm-projective-completion-of-an-affine-space`(4) this is the
projective completion of $P$. Since $\hat F(1,v)=F(z+v)$ and $\hat F(0,v)=F_\infty(v)$, the points of $[F]$ are the points of $[\hat F]$
that are not at infinity, and the points of $[\hat F]$ at infinity are the points of the quadric $[F_\infty]$ in $\mathbb{P}(V_0)$.

Let $B_\infty$ be the bilinear form of $F_\infty$. For another point $z'=z+w$ we have

$$
F(z'+v)=F(z+w+v)=F_\infty(v)+2\bigl(\lambda(v)+B_\infty(w,v)\bigr)+F(z').
$$

So every point can take the place of $z$, and $F_\infty$ depends only on $F$. The form $\hat F$ is replaced by $(x_0,v)\mapsto\hat
F(x_0,v+x_0w)$, so its rank does not change. Let $(b_1,\dots,b_n)$ be a basis of $V_0$. The numbers $x_1,\dots,x_n$ are the *affine
coordinates* of the point $z+x_1b_1+\dots+x_nb_n$ with respect to $(z;b_1,\dots,b_n)$. In affine coordinates a quadratic function is given
by a polynomial of degree $2$, and every polynomial of degree $2$ in $n$ variables defines one.

:::{prf:theorem} Affine classification of quadrics
:label: thm-affine-classification-of-quadrics

Let $K$ be a field of characteristic different from $2$, and let $[F]$ be an affine quadric in an affine space $P$ of dimension $n\geq1$
over $K$. Let $s\geq1$ be the rank of $F_\infty$, and let $r$ be the rank of $\hat F$.

1. We have $r\in\{s,s+1,s+2\}$. There are affine coordinates $x_1,\dots,x_n$ of $P$ and $a_1,\dots,a_s\in K^\times$ such that the points
   of $[F]$ are given by the equation

   $$
   a_1x_1^2+\dots+a_sx_s^2=\begin{cases}0&\text{if }r=s,\\1&\text{if }r=s+1,\\x_{s+1}&\text{if }r=s+2,\end{cases}
   $$

   and $F$ is the difference of the two sides, up to a factor in $K^\times$. Affinely equivalent quadrics have the same numbers $s$ and $r$.
1. Let $K$ be algebraically closed. Then we can take $a_1=\dots=a_s=1$. Two affine quadrics in affine spaces of dimension $n$ over $K$
   are affinely equivalent if and only if they have the same numbers $s$ and $r$.
1. Let $K$ be an ordered field in which every positive element is a square, for example $K=\mathbb{R}$. Then we can take

   $$
   a_1=\dots=a_p=1\qquad\text{and}\qquad a_{p+1}=\dots=a_s=-1
   $$

   for some $p$ with $0\leq p\leq s$, and with $2p\geq s$ if $r\neq s+1$. With this condition $p$ is determined by $[F]$. Two affine
   quadrics in affine spaces of dimension $n$ over $K$ are affinely equivalent if and only if they have the same numbers $s$, $r$, and $p$.
1. A point $z$ of $P$ is a *centre* of $[F]$ if $F(z+v)=F(z-v)$ for all $v\in V_0$. If $r=s+2$, then there is no centre. Otherwise
   the centres are an affine subspace of dimension $n-s$. If $s=n$ and $r=n+1$, then there is exactly one centre, and it is the pole of the
   hyperplane at infinity with respect to $[\hat F]$.
:::

:::{prf:proof}

(1) By {prf:ref}`thm-diagonalisation-of-quadratic-forms` there are affine coordinates with

$$
F=a_1x_1^2+\dots+a_sx_s^2+2(b_1x_1+\dots+b_nx_n)+c,\qquad a_1,\dots,a_s\in K^\times.
$$

We replace $x_i$ by $x_i-\frac{b_i}{a_i}$ for $i\leq s$. This is a change of the origin, and it gives the same form with
$b_1=\dots=b_s=0$ and another constant $c$. Let $\mu=-2(b_{s+1}x_{s+1}+\dots+b_nx_n)-c$. So $F=a_1x_1^2+\dots+a_sx_s^2-\mu$.

If $\mu$ is not constant, then it can be taken as the coordinate $x_{s+1}$, together with $x_1,\dots,x_s$ and $n-s-1$ of the other
coordinates. Then $\hat F=a_1x_1^2+\dots+a_sx_s^2-x_0x_{s+1}$ has the rank $s+2$. If $\mu$ is a constant that is not zero, then we divide
$F$ by $\mu$ and get the second equation, with other coefficients $a_i$. Here $\hat F=a_1x_1^2+\dots+a_sx_s^2-x_0^2$ has the rank $s+1$. If
$\mu=0$, then $\hat F$ has the rank $s$.

Let $F'(g(p))=cF(p)$ for an affine isomorphism $g$ with the linear part $g_0$. Let $z\in P$, and take $g(z)$ as the point for $F'$. From
$F'(g(z)+g_0(v))=cF(z+v)$ we get $F'_\infty(g_0(v))=cF_\infty(v)$ and

$$
\hat F'(x_0,g_0(v))=c\hat F(x_0,v).
$$

So both ranks are the same for $[F]$ and $[F']$.

(2) Every $a_i$ is a square, so we can replace $x_i$ by a multiple and get $a_i=1$. So $s$ and $r$ determine the equation. The converse is
in (1).

(3) We can replace $x_i$ by a multiple and get $a_i=\pm1$, and we can change the order of $x_1,\dots,x_s$. If $r=s$, then $F$ can be
replaced by $-F$. If $r=s+2$, then $F$ can be replaced by $-F$ and $x_{s+1}$ by $-x_{s+1}$. In both cases the numbers of the positive and
of the negative $a_i$ are exchanged, and we can reach $2p\geq s$. So two quadrics with the same numbers $s$, $r$, and $p$ are affinely
equivalent.

Conversely, let $[F]$ and $[F']$ with these equations be affinely equivalent, with the numbers $p$ and $p'$. By (1) they have the same $s$
and $r$, and there are a bijective linear map $g_0$ and $c\in K^\times$ with $F'_\infty(g_0(v))=cF_\infty(v)$. The signature of $F_\infty$
is $(p,s-p)$ by {prf:ref}`thm-sylvester-law-of-inertia`. So $p'=p$ for $c>0$ and $p'=s-p$ for $c<0$. If $r\neq s+1$, then $2p\geq s$ and
$2p'\geq s$, and in both cases $p'=p$. Let $r=s+1$. The form $\hat F$ has the signature $(p,s-p+1)$, and $\hat F'$ is isometric to $c\hat
F$. If $c<0$, then $p'=s-p+1$, and this contradicts $p'=s-p$. So $c>0$ and $p'=p$.

(4) We use the equations in (1), and let $z$ have the coordinates $z_1,\dots,z_n$. In the first two cases

$$
F(z+v)-F(z-v)=4(a_1z_1v_1+\dots+a_sz_sv_s),
$$

up to a factor, where $v_1,\dots,v_n$ are the coordinates of $v$. So $z$ is a centre if and only if $z_1=\dots=z_s=0$. In the third case the
difference contains the additional term $-2v_{s+1}$, and it is not zero for all $v$. Let $s=n$ and $r=n+1$. The centre is the point
$[1,0,\dots,0]$, and for $\hat F=a_1x_1^2+\dots+a_nx_n^2-x_0^2$ its polar hyperplane is $x_0=0$.
:::

In the affine plane over an algebraically closed field $s$ is $1$ or $2$, and $r\leq3$. So there are five classes of affine quadrics, with
the equations $x_1^2=0$, $x_1^2=1$, $x_1^2=x_2$, $x_1^2+x_2^2=0$, and $x_1^2+x_2^2=1$. In the real affine plane there are nine classes:
$x_1^2=0$, $x_1^2=1$, $-x_1^2=1$, $x_1^2=x_2$, $x_1^2+x_2^2=0$, $x_1^2-x_2^2=0$, $x_1^2+x_2^2=1$, $x_1^2-x_2^2=1$, and $-x_1^2-x_2^2=1$.

:::{prf:theorem} Euclidean classification of quadrics
:label: thm-euclidean-classification-of-quadrics

Let $[F]$ be an affine quadric in a Euclidean affine space $E$ of dimension $n\geq1$, and let $s$ be the rank of $F_\infty$.

1. There are Cartesian coordinates $x_1,\dots,x_n$ of $E$ and numbers $\lambda_i\in\mathbb{R}^\times$ for $1\leq i\leq s$ such that
   $F$ is, up to a factor in $\mathbb{R}^\times$, one of the functions

   $$
   \sum_{i=1}^s\lambda_ix_i^2,\qquad\sum_{i=1}^s\lambda_ix_i^2-1,\qquad\sum_{i=1}^s\lambda_ix_i^2-x_{s+1}.
   $$

   Here $s\leq n-1$ in the third case.
1. Let $[F]$ and $[F']$ be affine quadrics in Euclidean affine spaces $E$ and $E'$ of dimension $n$, given in Cartesian coordinates as
   in (1), with the numbers $\lambda_1,\dots,\lambda_s$ and $\lambda_1',\dots,\lambda_{s'}'$. There are an isometry $g\colon E\to E'$ and
   $c\in\mathbb{R}^\times$ with $F'(g(p))=cF(p)$ for all $p\in E$ if and only if $s=s'$, both functions are of the same of the three kinds,
   and $\lambda_1',\dots,\lambda_s'$ are in some order the numbers $c'\lambda_1,\dots,c'\lambda_s$, where

   * $c'\in\mathbb{R}^\times$ for the first kind;
   * $c'=1$ for the second kind;
   * $c'\in\{1,-1\}$ for the third kind.
:::

:::{prf:proof}

Let $V_0$ be the space of vectors of $E$, with the inner product $\langle\cdot,\cdot\rangle$.

(1) Let $B_\infty$ be the bilinear form of $F_\infty$. By {prf:ref}`thm-nondegenerate-bilinear-forms`, applied to the inner product,
there is for every $v$ exactly one vector $Tv$ with $B_\infty(v,w)=\langle Tv,w\rangle$ for all $w$. The map $T\colon V_0\to V_0$ is
linear. It is symmetric, since $B_\infty$ is symmetric. By {prf:ref}`thm-finite-dimensional-spectral-theorem`(2) there is an orthonormal
basis of $V_0$ that consists of eigenvectors of $T$. In the Cartesian coordinates of this basis

$$
F_\infty=\lambda_1x_1^2+\dots+\lambda_sx_s^2,
$$

where $\lambda_1,\dots,\lambda_s$ are the eigenvalues of $T$ that are not zero, counted with the dimensions of the eigenspaces. As in the
proof of {prf:ref}`thm-affine-classification-of-quadrics`(1), a change of the origin gives $F=\sum_{i\leq s}\lambda_ix_i^2-\mu$, where
$\mu$ is a polynomial of degree at most $1$ in $x_{s+1},\dots,x_n$. If $\mu$ is constant, then we divide by $\mu$ if $\mu\neq0$. Let $\mu$
not be constant. Then $\mu=m\langle e,v\rangle+d$ at the point with the coordinate vector $v$, where $m>0$, $d\in\mathbb{R}$, and $e$ is a
vector of length $1$ in the span of the last $n-s$ basis vectors. We replace these basis vectors by an orthonormal basis of their span that
begins with $e$. This is possible by {prf:ref}`prop-finite-orthonormal-bases`. Then $\mu=mx_{s+1}+d$. After a translation in the
direction of $e$ we have $\mu=mx_{s+1}$, and then we divide $F$ by $m$.

(2) Let first the conditions on the numbers hold. After a change of the order of the coordinates $\lambda'_i=c'\lambda_i$. For the first
and the second kind let $g$ take every point of $E$ to the point of $E'$ with the same coordinates. Then $F'\circ g=c'F$. For the third
kind and $c'=-1$ let $g$ change the sign of the coordinate $x_{s+1}$. Then $F'\circ g=-F$.

Conversely, let $F'(g(p))=cF(p)$. By {prf:ref}`thm-isometric-maps-affine` the map $g$ is affine, and its linear part $g_0$ preserves the
inner product. So the two quadrics are affinely equivalent, and by {prf:ref}`thm-affine-classification-of-quadrics`(1) they have the
same $s$ and are of the same kind. We have $F'_\infty(g_0(v))=cF_\infty(v)$. So $T'=cg_0Tg_0^{-1}$ for the symmetric maps $T$ and $T'$ that
belong to the two forms, and the numbers $\lambda'_i$ are in some order the numbers $c\lambda_i$. For the first kind this is the statement.

For the second kind let $z$ be a centre of $[F]$. Then $g(z)$ is a centre of $[F']$. By the proof of
{prf:ref}`thm-affine-classification-of-quadrics`(4) the first $s$ coordinates of a centre are zero, so $F(z)=-1$ and $F'(g(z))=-1$. This
gives $c=1$.

For the third kind let $R$ and $R'$ be the radicals of $F_\infty$ and $F'_\infty$. Then $g_0(R)=R'$. Let $e\in R$ and $e'\in R'$ be the
basis vectors that belong to the coordinates $x_{s+1}$. Let $z$ be the origin of the coordinates on $E$. For $v\in R$ we have
$F(z+v)=-\langle e,v\rangle$. As $g_0(v)\in R'$, we also have $F'(g(z)+g_0(v))=F'(g(z))-\langle e',g_0(v)\rangle$. So $\langle
e',g_0(v)\rangle=c\langle e,v\rangle$ for all $v\in R$. Let $v=g_0^{-1}(e')$. This is a vector of length $1$ in $R$, and it is orthogonal
to all vectors of $R$ that are orthogonal to $e$. So $v=\pm e$, and $1=\langle e',e'\rangle=\pm c$.
:::

The axes of Cartesian coordinates as in (1) are called *principal axes* of the quadric.

:::{prf:example} The quadrics of real affine space
:label: ex-real-quadric-surfaces

Let $x$, $y$, and $z$ be the coordinates of $\mathbb{R}^3$. By {prf:ref}`thm-affine-classification-of-quadrics`(3) every affine quadric
in $\mathbb{R}^3$ is affinely equivalent to exactly one of the following $17$. The type is the one of the projective completion.

1. The rank $r$ of the completion is $4$:

   * $x^2+y^2+z^2=1$, an *ellipsoid*, of type $(3,1)$;
   * $x^2+y^2-z^2=1$, a *hyperboloid of one sheet*, of type $(2,2)$;
   * $x^2-y^2-z^2=1$, a *hyperboloid of two sheets*, of type $(3,1)$;
   * $x^2+y^2=z$, an *elliptic paraboloid*, of type $(3,1)$;
   * $x^2-y^2=z$, a *hyperbolic paraboloid*, of type $(2,2)$;
   * $-x^2-y^2-z^2=1$, which has no points, of type $(4,0)$.

1. The rank $r$ is $3$: the *cone* $x^2+y^2-z^2=0$, the *cylinders* $x^2+y^2=1$, $x^2-y^2=1$, and $x^2=y$, which are called elliptic,
   hyperbolic, and parabolic, all of type $(2,1)$, the quadric $x^2+y^2+z^2=0$ with one point, and the quadric $-x^2-y^2=1$ without points,
   both of type $(3,0)$.
1. The rank $r$ is at most $2$: the two planes $x^2-y^2=0$, the two parallel planes $x^2=1$, the line $x^2+y^2=0$, the quadric $-x^2=1$
   without points, and the double plane $x^2=0$.

The ellipsoid has no point at infinity, since $x^2+y^2+z^2=0$ has no point in $\mathbb{P}^2(\mathbb{R})$. The points at infinity of the two
hyperboloids are a conic of type $(2,1)$. The plane at infinity meets the elliptic paraboloid in the single point $[0,0,0,1]$, where
$x_0,x,y,z$ are the homogeneous coordinates, and it meets the hyperbolic paraboloid in the two lines $x_0=x-y=0$ and $x_0=x+y=0$. In both
cases it is the tangent plane at $[0,0,0,1]$.

By {prf:ref}`thm-linear-subspaces-of-quadrics`(4) the quadrics of type $(3,1)$ contain no lines. The hyperboloid of one sheet contains
two families of lines. Its equation is $(x-z)(x+z)=(1-y)(1+y)$, and for every point $[s,t]$ of $\mathbb{P}^1(\mathbb{R})$ it contains the
two lines with the equations

$$
s(x-z)=t(1-y),\quad t(x+z)=s(1+y)
$$

and

$$
s(x-z)=t(1+y),\quad t(x+z)=s(1-y).
$$
:::

% history

In a space of dimension $3$ Veblen and Young start from three lines of which no two meet. The lines that meet all three of them form a
regulus, and the lines that meet all lines of the regulus form a second one, the conjugate regulus (Section 103, pp. 298–299 of
{cite}`VeblenYoung1910`). A quadric surface is for them the set of the points on the lines of a regulus, or a cone. They construct the
polar plane of a point with respect to such a surface, prove that it divides the chords through the point harmonically, and show that the
polars of the points of a line form a pencil of planes (Section 104, pp. 300–304 of {cite}`VeblenYoung1910`). For conics the harmonic
property of the polar is in the book of von Staudt of 1847 (No. 249, pp. 139–140 of {cite}`Staudt1847`). Veblen and Young also give the
condition on the coefficients of a line that it is a tangent of a conic (Section 99, Theorem 10, p. 284 of {cite}`VeblenYoung1910`).

In later books a quadric is given by a quadratic form. Gruenberg and Weir define it by a symmetric bilinear form over a field of
characteristic different from $2$, and observe that the form is not always determined by the points, since a quadric can be empty. They
state that the polarity is determined if there is a point outside the vertex (Section 5.6, pp. 111–113 of {cite}`GruenbergWeir1977`). They
obtain the equations of the affine quadrics from orthogonal bases of the hyperplane at infinity, and those of the Euclidean quadrics from
the simultaneous diagonalisation of two symmetric bilinear forms, one of them positive definite (Section 5.7, pp. 115–119 of
{cite}`GruenbergWeir1977`) (Section 6.3, pp. 137–139 of {cite}`GruenbergWeir1977`). Sernesi, whose fields are subfields of $\mathbb{C}$,
proves the classification for conics over algebraically closed fields and over the real numbers, in the projective, the affine, and the
Euclidean plane, and states it for quadrics of a projective space (Sections 30 and 31, pp. 355–366 of {cite}`Sernesi1989`). Cox, Little, and
O'Shea prove the diagonal form over every field of characteristic different from $2$ and the classification by the rank over algebraically
closed fields. They also show that the image of the map $\sigma$ of {prf:ref}`thm-rulings-of-a-quadric-surface` is a quadric (Chapter 8,
Section 6, pp. 439–443 of {cite}`CoxLittleOShea2015`). The bound for the number of common points of a line and a plane curve is in the book
of Reid (1.8 and 1.9 of {cite}`Reid1988`). In the book of Shafarevich the decomposition of a degenerate quadric into lines through its
vertex is an example for singular points (Chapter 2, Section 1.4, p. 94 of {cite}`Shafarevich2013`).

Artin shows that all maximal isotropic subspaces have the same dimension, by means of an extension theorem for isometries
(Theorems 3.9 and 3.10, pp. 121–122 of {cite}`Artin1957`). The proof on this page uses only dimensions. Harris describes the set of all
projective subspaces of a given dimension on a nondegenerate quadric over an algebraically closed field, and the two families of lines of a
surface (Lecture 22, pp. 283–294 of {cite}`Harris1992`). The numbers of points over finite fields are in the books of Cameron and of Taylor,
together with the corresponding numbers for alternating and Hermitian forms (Section 6.5, pp. 86–88 of {cite}`Cameron2015`) (Theorem 11.5,
pp. 140–141 of {cite}`Taylor1992`).

% formalisation-note

Five files of Mathlib belong to this page. Four of them are in the folder `Mathlib/LinearAlgebra/QuadraticForm`. The file
`IsometryEquiv.lean` (by Kexing Ying and Eric Wieser) has the diagonal form of a quadratic form. The files `AlgClosed.lean` and `Real.lean`
(by Anne Baanen, Kexing Ying, and Eric Wieser) have the classification over algebraically closed fields and over the real numbers. The file
`Signature.lean` (by David Loeffler) has the signature. The fifth file, `Mathlib/Geometry/Euclidean/Sphere/PolePolar.lean` (by Joseph
Myers), has the poles and polars for spheres of a Euclidean space. The library Tau Ceti has the condition for a zero of a diagonal form in
two variables, in the file `TauCeti/LinearAlgebra/QuadraticForm/Binary.lean` (by the Tau Ceti contributors). The files
`TotallyIsotropic.lean` and `Witt/TotallyIsotropic.lean` in the same folder of Tau Ceti have the dimensions of the subspaces on which a
quadratic form is zero. The form on the dual space that belongs to a nondegenerate bilinear form is in
`TauCeti/LinearAlgebra/BilinearForm/Dual/Form.lean`. Quadrics of projective and affine spaces, the polar hyperplanes of other quadrics than
spheres, the lines of a quadric surface, and dual quadrics were not found in Mathlib or in Tau Ceti.
