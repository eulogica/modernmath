(sec-cross-ratio)=
# The cross-ratio

The cross-ratio is a number that belongs to four points of a projective line. It does not change under projective maps, and four different
points can be taken to four others by such a map if and only if the two numbers are equal.

For example, let us regard the points $0$, $1$, $2$, and $3$ of the real line as the points $(0,0)$, $(1,0)$, $(2,0)$, and $(3,0)$ of the
plane, and let us project them from the point $(0,1)$ to the line $y=x$. The line through $(0,1)$ and $(x,0)$ meets this line in the point
with both coordinates equal to $\frac{x}{x+1}$. So the images have the coordinates $0$, $\frac12$, $\frac23$, and $\frac34$. The distances
$1,1,1$ between consecutive points become proportional to $\frac12,\frac16,\frac1{12}$. So the projection changes the ratios of distances:
the point $1$ is the midpoint of $0$ and $2$, and $\frac12$ is not the midpoint of $0$ and $\frac23$. But the quotient of two such ratios

$$
\frac{(c-a)(d-b)}{(c-b)(d-a)}
$$

is the same for $a,b,c,d=0,1,2,3$ and for their images. In the first case it is $\frac{2\cdot2}{1\cdot3}=\frac43$, and in the second case
it is $\frac{2/3\cdot1/4}{1/6\cdot3/4}=\frac43$.

If this number is $-1$, the four points are harmonic. This relation can be described with points and lines only. Over the real
numbers the bijections of a projective line that preserve it are the projective maps.

This page contains:

* {prf:ref}`def-cross-ratio`: the cross-ratio of four points of a projective line;
* {prf:ref}`prop-cross-ratio-formulas`: formulas in homogeneous and in affine coordinates;
* {prf:ref}`thm-cross-ratio-invariance`: its invariance, and the classification of four points up to projectivities;
* {prf:ref}`prop-cross-ratio-permutations`: the six values that belong to the orders of four points;
* {prf:ref}`ex-cross-ratios-over-small-fields`: the values over fields with few elements;
* {prf:ref}`def-perspectivity`: pencils of lines and perspectivities;
* {prf:ref}`prop-cross-ratio-of-four-lines`: the cross-ratio of four lines through a point;
* {prf:ref}`thm-projectivities-and-perspectivities`: projectivities as compositions of perspectivities;
* {prf:ref}`def-harmonic-points`: harmonic points;
* {prf:ref}`prop-harmonic-conjugates`: harmonic conjugates, midpoints, and symmetry;
* {prf:ref}`thm-complete-quadrangle`: the complete quadrangle, and the harmonic points on its lines;
* {prf:ref}`thm-involutions-of-a-projective-line`: involutions, their fixed points, and the involution with two given pairs;
* {prf:ref}`thm-von-staudt-harmonic`: the bijections of a projective line that preserve harmonic points;
* {prf:ref}`cor-cross-ratio-and-circles`: four points of a circle or of a line in the complex plane.

**Conventions.** The letter $K$ denotes a field. A projective line over $K$ is a projective space $\mathbb{P}(W)$ with $\dim W=2$,
as in {prf:ref}`def-projective-space`. In particular every line of a projective space $\mathbb{P}(V)$ over $K$ is a projective line.
A *projectivity* from a projective line $\mathbb{P}(W)$ to a projective line $\mathbb{P}(W')$ is a map of the form $\mathbb{P}(f)$
with a bijective linear map $f\colon W\to W'$ ({prf:ref}`prop-projective-maps`). Compositions and inverses of projectivities are
projectivities. Any two different points of a projective line are independent, so any three different points form a frame. By
{prf:ref}`thm-projective-linear-group-on-frames`(3) there is exactly one projectivity that takes three given different points to three
given different points of a projective line.

As in {prf:ref}`ex-small-projective-spaces`(3) we write $\mathbb{P}^1(K)=K\cup\{\infty\}$, where $y\in K$ is the point $[y,1]$ and
$\infty$ is the point $[1,0]$. Every projective line has at least three points. The condition that there are four different points excludes
only the field with two elements.

(sec-cross-ratio-of-four-points)=
## The cross-ratio of four points

:::{prf:definition} Cross-ratio
:label: def-cross-ratio

Let $L$ be a projective line over $K$, let $p_1$, $p_2$, and $p_3$ be three different points of $L$, and let $p_4$ be a point of $L$. Let
$\gamma\colon L\to\mathbb{P}^1(K)$ be the projectivity with

$$
\gamma(p_1)=\infty,\qquad\gamma(p_2)=0,\qquad\gamma(p_3)=1.
$$

The *cross-ratio* of the four points is

$$
(p_1,p_2;p_3,p_4)=\gamma(p_4)\in K\cup\{\infty\}.
$$
:::

So the cross-ratio is the coordinate of $p_4$ in the coordinate system of $L$ for which the first three points have the coordinates
$\infty$, $0$, and $1$. In other texts the first three points are taken to $0$, $1$, and $\infty$ in another order, and then another of the
six values in {prf:ref}`prop-cross-ratio-permutations` is called the cross-ratio.

:::{prf:proposition} Formulas for the cross-ratio
:label: prop-cross-ratio-formulas

Let $L=\mathbb{P}(W)$ be a projective line over $K$, and let $p_1$, $p_2$, and $p_3$ be different points of $L$.

1. The map $p\mapsto(p_1,p_2;p_3,p)$ is a bijection from $L$ to $K\cup\{\infty\}$. Its value is $\infty$ for $p=p_1$, it is $0$ for
   $p=p_2$, and it is $1$ for $p=p_3$.
1. There are vectors $v,w\in W$ with $p_1=[v]$, $p_2=[w]$, and $p_3=[v+w]$. If $p_4=[xv+yw]$ with $(x,y)\neq(0,0)$, then
   $(p_1,p_2;p_3,p_4)=\frac xy$ if $y\neq0$, and it is $\infty$ if $y=0$.
1. Let $[x_i,y_i]$ be homogeneous coordinates of $p_i$ with respect to a basis of $W$, for $1\leq i\leq4$, and let $d_{ij}=x_iy_j-x_jy_i$.
   Then

   $$
   (p_1,p_2;p_3,p_4)=\frac{d_{13}\,d_{24}}{d_{23}\,d_{14}}\quad\text{if }p_4\neq p_1.
   $$

1. For $L=K\cup\{\infty\}$, three different elements $a,b,c\in K$, and $d\in K$ with $d\neq a$ we have

   $$
   (a,b;c,d)=\frac{(c-a)(d-b)}{(c-b)(d-a)},\qquad(a,b;c,\infty)=\frac{c-a}{c-b}.
   $$

   For different elements $a,b,c\in K$ and for $d\in K$ we have

   $$
   (\infty,b;c,d)=\frac{d-b}{c-b},\qquad(a,\infty;c,d)=\frac{c-a}{d-a},\qquad(a,b;\infty,d)=\frac{d-b}{d-a},
   $$

   where $d\neq a$ in the second and in the third formula.
:::

:::{prf:proof}

(1) This holds because the map is the projectivity $\gamma$ of {prf:ref}`def-cross-ratio`, which is bijective.

(2) The three points form a frame of $L$. So $v$ and $w$ exist by {prf:ref}`thm-projective-linear-group-on-frames`(2), and they form a
basis of $W$. Let $f\colon W\to K^2$ be the linear map with $f(v)=(1,0)$ and $f(w)=(0,1)$. Then $\mathbb{P}(f)$ takes $p_1$, $p_2$, and
$p_3$ to $[1,0]=\infty$, $[0,1]=0$, and $[1,1]=1$. So it is $\gamma$, and $\gamma(p_4)=[x,y]$.

(3) We identify $W$ with $K^2$ by the coordinates. For $u=(x,y)$ let $\delta_i(u)=x_iy-xy_i$. This is a linear map with the kernel
$K(x_i,y_i)$, and $\delta_i(x_j,y_j)=d_{ij}$. The linear map

$$
f\colon K^2\to K^2,\qquad f(u)=\bigl(d_{13}\,\delta_2(u),\,d_{23}\,\delta_1(u)\bigr)
$$

is injective, because $d_{13}\neq0$, $d_{23}\neq0$, and the kernels of $\delta_1$ and $\delta_2$ have the intersection $\{0\}$. The points
$p_1$ and $p_2$ are taken to $\infty$ and $0$, and $p_3$ is taken to $[d_{13}d_{23},d_{23}d_{13}]=1$. So $\mathbb{P}(f)=\gamma$ and
$\gamma(p_4)=[d_{13}d_{24},d_{23}d_{14}]$. If $p_4\neq p_1$, then $d_{14}\neq0$, and this is the asserted element of $K$.

(4) For $y,z\in K$ with the coordinates $[y,1]$ and $[z,1]$ the expression $d$ in (3) is $y-z$. If one of the points is $\infty=[1,0]$ in
the first or in the second place, it is $1$ or $-1$. So the formulas follow from (3). For example, for $p_4=\infty$ we get
$\frac{(a-c)(-1)}{(b-c)(-1)}=\frac{c-a}{c-b}$.
:::

The formulas with $\infty$ in (4) arise from the first one if the two factors that contain $\infty$ are left out. In particular
$(\infty,0;1,d)=d$. If $a$, $b$, $c$, and $d$ are points of an affine line over $K$, then $\frac{c-a}{c-b}$ is the ratio in which $c$
divides the points $a$ and $b$, up to the sign, and the cross-ratio is the quotient of the ratios for $c$ and for $d$. It is also denoted
by $(a,b;c,d)$ for points on a line of an affine space over $K$, where the line is completed by its point at infinity.

:::{prf:theorem} Invariance of the cross-ratio
:label: thm-cross-ratio-invariance

Let $L$ and $L'$ be projective lines over $K$.

1. Let $\gamma\colon L\to L'$ be a projectivity. Then

   $$
   (\gamma(p_1),\gamma(p_2);\gamma(p_3),\gamma(p_4))=(p_1,p_2;p_3,p_4)
   $$

   for all $p_1,p_2,p_3,p_4\in L$ of which the first three are different.
1. Let $p_1,\dots,p_4$ be points of $L$, and let $p_1',\dots,p_4'$ be points of $L'$, and let the first three be different in both cases.
   There is a projectivity $\gamma\colon L\to L'$ with $\gamma(p_i)=p_i'$ for $1\leq i\leq4$ if and only if
   $(p_1,p_2;p_3,p_4)=(p'_1,p'_2;p'_3,p'_4)$.
1. A bijection from $L$ to $L'$ is a projectivity if and only if it preserves the cross-ratio of any four different points.
1. Let $f\colon V\to V'$ be an injective linear map of vector spaces over $K$. Then $\mathbb{P}(f)$ preserves the cross-ratio of any
   four points of a line of $\mathbb{P}(V)$ of which the first three are different.
:::

:::{prf:proof}

(1) Let $\delta\colon L'\to\mathbb{P}^1(K)$ be the projectivity that takes $\gamma(p_1)$, $\gamma(p_2)$, and $\gamma(p_3)$ to $\infty$,
$0$, and $1$. Then $\delta\gamma$ takes $p_1$, $p_2$, and $p_3$ to $\infty$, $0$, and $1$. So both sides are equal to
$\delta(\gamma(p_4))$.

(2) By (1) the condition is necessary. Suppose that it holds. Let $\gamma\colon L\to L'$ be the projectivity that takes $p_i$ to $p_i'$ for
$1\leq i\leq3$. By (1) we have $(p'_1,p'_2;p'_3,\gamma(p_4))=(p_1,p_2;p_3,p_4)=(p'_1,p'_2;p'_3,p'_4)$, and so $\gamma(p_4)=p_4'$ by
{prf:ref}`prop-cross-ratio-formulas`(1).

(3) By (1) projectivities have this property. Let $g$ be a bijection that has it, and let $p_1$, $p_2$, and $p_3$ be different points of
$L$. Let $\gamma$ be the projectivity with $\gamma(p_i)=g(p_i)$ for $1\leq i\leq3$. If $p$ is a fourth point, then

$$
(g(p_1),g(p_2);g(p_3),g(p))=(p_1,p_2;p_3,p)=(g(p_1),g(p_2);g(p_3),\gamma(p)),
$$

and so $g(p)=\gamma(p)$. So $g=\gamma$.

(4) Let the line be $\mathbb{P}(U)$. The restriction of $f$ to a map $U\to f(U)$ is linear and bijective. So the restriction of
$\mathbb{P}(f)$ is a projectivity from $\mathbb{P}(U)$ to the line $\mathbb{P}(f(U))$, and (1) applies.
:::

:::{prf:proposition} Permutations of four points
:label: prop-cross-ratio-permutations

Let $p_1$, $p_2$, $p_3$, and $p_4$ be four different points of a projective line over $K$, and let $\lambda=(p_1,p_2;p_3,p_4)$. Then
$\lambda\in K\setminus\{0,1\}$.

1. We have $(p_2,p_1;p_4,p_3)=(p_3,p_4;p_1,p_2)=(p_4,p_3;p_2,p_1)=\lambda$.
1. We have $(p_2,p_1;p_3,p_4)=(p_1,p_2;p_4,p_3)=\frac1\lambda$ and $(p_1,p_3;p_2,p_4)=1-\lambda$.
1. The cross-ratios of the four points in the $24$ possible orders are

   $$
   \lambda,\quad\frac1\lambda,\quad1-\lambda,\quad\frac1{1-\lambda},\quad\frac{\lambda-1}\lambda,\quad\frac\lambda{\lambda-1},
   $$

   and each of these expressions belongs to four of the orders.
1. The six elements in (3) are different from each other, except in the following cases. If $K$ has characteristic $3$ and $\lambda=-1$,
   all of them are equal to $-1$. If the characteristic is not $2$ or $3$ and $\lambda\in\{-1,2,\frac12\}$, they are the three elements
   $-1$, $2$, and $\frac12$. If the characteristic is not $3$ and $\lambda^2-\lambda+1=0$, they are the two elements $\lambda$ and
   $\frac1\lambda=1-\lambda$.
:::

:::{prf:proof}

By {prf:ref}`prop-cross-ratio-formulas`(1) we have $\lambda\in K\setminus\{0,1\}$. By item (3) of the same proposition
$\lambda=\frac{d_{13}d_{24}}{d_{23}d_{14}}$, where $d_{ij}=-d_{ji}$ is not $0$ for $i\neq j$.

(1) If $1$ is exchanged with $2$ and $3$ with $4$, we get $\frac{d_{24}d_{13}}{d_{14}d_{23}}=\lambda$. If $1$ is exchanged with $3$ and $2$
with $4$, we get $\frac{d_{31}d_{42}}{d_{41}d_{32}}=\lambda$. The third permutation is the product of these two.

(2) If $1$ is exchanged with $2$, we get $\frac{d_{23}d_{14}}{d_{13}d_{24}}=\frac1\lambda$, and by (1) the exchange of $3$ and $4$ gives
the same value. By multiplying out one sees that $d_{12}d_{34}-d_{13}d_{24}+d_{14}d_{23}=0$. So

$$
1-\lambda=\frac{d_{23}d_{14}-d_{13}d_{24}}{d_{23}d_{14}}=\frac{-d_{12}d_{34}}{d_{23}d_{14}}=\frac{d_{12}d_{34}}{d_{32}d_{14}}
=(p_1,p_3;p_2,p_4).
$$

(3) The identity and the three permutations in (1) form a normal subgroup $N$ of the symmetric group $S_4$. Every coset of $N$ contains
exactly one permutation that fixes $4$, since the elements of $N$ take $4$ to the four different places. So the cross-ratio takes at most
six values, and each of them belongs to the four orders in a coset. The permutations of $1$, $2$, and $3$ are generated by the exchange of
$1$ and $2$ and the exchange of $2$ and $3$. By (2) these replace every cross-ratio $\mu$ by $\frac1\mu$ and by $1-\mu$. If these two
operations are applied to $\lambda$ repeatedly, one gets exactly the six expressions, in the order $\lambda$, $\frac1\lambda$,
$1-\frac1\lambda=\frac{\lambda-1}\lambda$, $\frac\lambda{\lambda-1}$, $1-\frac\lambda{\lambda-1}=\frac1{1-\lambda}$, and $1-\lambda$.

(4) The group of the permutations of $1$, $2$, and $3$ acts on the set of the cross-ratios of the four points, and the six expressions are
the images of $\lambda$ under its six elements. So every value belongs to the same number of the six expressions, and this is the number of
the expressions that are equal to $\lambda$. Since $\lambda$ is not $0$ or $1$, we have $\lambda=\frac1\lambda$ if and only if $\lambda=-1$
and $2\neq0$. We have $\lambda=1-\lambda$ if and only if $2\lambda=1$, and $\lambda=\frac\lambda{\lambda-1}$ if and only if $\lambda=2$ and
$2\neq0$. Both $\lambda=\frac1{1-\lambda}$ and $\lambda=\frac{\lambda-1}\lambda$ are equivalent to $\lambda^2-\lambda+1=0$.

Let $K$ have the characteristic $3$. Then $-1=2=\frac12$ and $\lambda^2-\lambda+1=(\lambda+1)^2$. So all expressions are equal if
$\lambda=-1$, and otherwise they are different. Let the characteristic not be $3$. The elements $-1$, $2$, and $\frac12$, which are to be
considered only if $2\neq0$, are different from each other, and $\lambda^2-\lambda+1$ has for them the values $3$, $3$, and $\frac34$,
which are not $0$. So for each of them exactly two of the expressions are equal to $\lambda$, and there are three values. If
$\lambda^2-\lambda+1=0$, exactly three of the expressions are equal to $\lambda$, and there are two values. In all other cases there are
six values.
:::

:::{prf:example} Cross-ratios over small fields
:label: ex-cross-ratios-over-small-fields

The cross-ratio of four different points is an element of $K\setminus\{0,1\}$. A projective line over $\mathbb{F}_2$ has only three points.

1. Let $K=\mathbb{F}_3$. Then the cross-ratio of any four different points is $-1$. By {prf:ref}`thm-cross-ratio-invariance`(3) every
   permutation of the four points of a projective line over $\mathbb{F}_3$ is a projectivity.
1. Let $K=\mathbb{F}_4=\{0,1,\omega,\omega+1\}$ with $\omega^2=\omega+1$. Both elements of $K\setminus\{0,1\}$ satisfy
   $\lambda^2-\lambda+1=0$. So four different points have the cross-ratio $\omega$ in $12$ orders and the cross-ratio $\omega+1$ in the
   other $12$. By {prf:ref}`thm-cross-ratio-invariance`(2) and (3) a permutation of the five points of a projective line over
   $\mathbb{F}_4$ need not be a projectivity. For example, the permutation that exchanges $\omega$ and $\omega+1$ and fixes the other points
   is not one.
1. Let $K=\mathbb{F}_5$. Then $K\setminus\{0,1\}=\{2,3,4\}$ consists of $2$, $\frac12=3$, and $-1=4$. So any four different points of a
   projective line over $\mathbb{F}_5$ have the cross-ratio $-1$ in a suitable order, and by {prf:ref}`thm-cross-ratio-invariance`(2) any
   two sets of four points are taken to each other by a projectivity.
1. Let $K=\mathbb{F}_7$. Then $K\setminus\{0,1\}$ is the union of $\{2,4,6\}$, where $4=\frac12$ and $6=-1$, and of $\{3,5\}$, where
   $3^2-3+1=7=0$. So there are exactly two sets of four points up to projectivities. Examples are $\{\infty,0,1,2\}$ and $\{\infty,0,1,3\}$.
:::

(sec-pencils-and-perspectivities)=
## Pencils and perspectivities

:::{prf:definition} Pencils of lines and perspectivities
:label: def-perspectivity

Let $\mathbb{P}(E)$ be a projective plane over $K$, and let $O=[o]$ be a point of it.

1. The *pencil* $\Lambda_O$ of lines with the centre $O$ is the set of the lines of $\mathbb{P}(E)$ that pass through $O$.
1. Let $\ell$ and $m$ be lines that do not pass through $O$. The *perspectivity* from $\ell$ to $m$ with the centre $O$ is the map
   that takes a point $p\in\ell$ to the common point of $m$ and the line through $O$ and $p$.
:::

:::{prf:proposition} Cross-ratio of four lines
:label: prop-cross-ratio-of-four-lines

Let $\mathbb{P}(E)$ be a projective plane over $K$, and let $O=[o]$ be a point of it.

1. The map that takes the line $\mathbb{P}(F)$ through $O$ to the point $F/O$ of $\mathbb{P}(E/O)$ is a bijection from $\Lambda_O$ to
   the projective line $\mathbb{P}(E/O)$. We regard $\Lambda_O$ as a projective line in this way. So for four lines $g_1$, $g_2$, $g_3$, and
   $g_4$ through $O$ of which the first three are different we have the *cross-ratio* $(g_1,g_2;g_3,g_4)$.
1. Let $\ell$ be a line that does not pass through $O$. The map from $\ell$ to $\Lambda_O$ that takes $p$ to the line through $O$ and
   $p$ is a projectivity. So if $g_1,\dots,g_4$ are lines through $O$ of which the first three are different, and if they meet $\ell$ in
   $p_1,\dots,p_4$, then

   $$
   (g_1,g_2;g_3,g_4)=(p_1,p_2;p_3,p_4).
   $$

   In particular the right-hand side is the same for all lines $\ell$ that do not pass through $O$.
1. Every perspectivity is a projectivity. It fixes the common point of the two lines if they are different.
1. Let $E=K^3$ and $O=[0,0,1]$. For $m\in K$ let $g_m$ be the line through $O$ with the equation $x_1=mx_0$, and let $g_\infty$ be the line
   $x_0=0$. For $m_1,\dots,m_4\in K\cup\{\infty\}$ of which the first three are different we have
   $(g_{m_1},g_{m_2};g_{m_3},g_{m_4})=(m_1,m_2;m_3,m_4)$.
:::

:::{prf:proof}

(1) The lines through $O$ are the sets $\mathbb{P}(F)$ with $O\subseteq F\subseteq E$ and $\dim F=2$. The map $F\mapsto F/O$ is a bijection
from the set of these subspaces $F$ to the set of the one-dimensional subspaces of $E/O$, and $\dim(E/O)=2$.

(2) Let $\ell=\mathbb{P}(U)$. Since $O$ is not on $\ell$, we have $U\cap O=\{0\}$. So the composition $f\colon U\to E/O$ of the inclusion
and the quotient map is injective, and it is bijective because both spaces have dimension $2$. For $p=[u]$ the line through $O$ and $p$ is
$\mathbb{P}(O+p)$, and it belongs to the point $(O+p)/O=[f(u)]$. So the map is $\mathbb{P}(f)$. The rest follows from
{prf:ref}`thm-cross-ratio-invariance`(1).

(3) The perspectivity from $\ell$ to $m$ is the composition of the projectivity $\ell\to\Lambda_O$ in (2) and the inverse of
$m\to\Lambda_O$. If $\ell\neq m$, the common point of the lines is taken to itself.

(4) We use (2) for the line $\ell$ with the equation $x_2=0$. The line $g_m$ meets it in $[1,m,0]$, and $g_\infty$ meets it in $[0,1,0]$.
The linear map $(x_0,x_1,0)\mapsto(x_1,x_0)$ gives a projectivity from $\ell$ to $\mathbb{P}^1(K)$, which takes these points to $m$ and
$\infty$.
:::

Item (4) says that the cross-ratio of four lines through the origin of an affine plane is the cross-ratio of their slopes.

:::{prf:theorem} Projectivities as compositions of perspectivities
:label: thm-projectivities-and-perspectivities

Let $\ell$ and $m$ be lines of a projective plane $\mathbb{P}(E)$ over $K$.

1. Let $\ell\neq m$. A projectivity from $\ell$ to $m$ is a perspectivity if and only if it fixes the common point of $\ell$ and $m$.
1. Let $\ell\neq m$. Every projectivity from $\ell$ to $m$ is a perspectivity or a composition of two perspectivities.
1. Every projectivity from $\ell$ to $\ell$ is a composition of at most three perspectivities.
:::

:::{prf:proof}

We write $pq$ for the line through different points $p$ and $q$. By {prf:ref}`prop-cross-ratio-of-four-lines`(3) perspectivities are
projectivities. So two compositions of perspectivities are equal if they have the same values at three different points. Every line has at
least three points.

(1) By {prf:ref}`prop-cross-ratio-of-four-lines`(3) the condition is necessary. Let $S$ be the common point, and let
$\gamma\colon\ell\to m$ be a projectivity with $\gamma(S)=S$. Let $p$ and $q$ be different points of $\ell$ that are different from $S$.
Then $\gamma(p)$ and $\gamma(q)$ are different from each other and not on $\ell$. So the lines $p\gamma(p)$ and $q\gamma(q)$ meet $\ell$
only in $p$ and in $q$, and they meet $m$ only in $\gamma(p)$ and in $\gamma(q)$. So they are different, and their common point $O$ is not
on $\ell$ and not on $m$. The perspectivity from $\ell$ to $m$ with the centre $O$ has the same values at $S$, $p$, and $q$ as $\gamma$. So
it is $\gamma$.

(2) Let $\gamma\colon\ell\to m$ be a projectivity, and let $S$ be the common point of $\ell$ and $m$. Since $\ell$ has at least three
points, there is $p\in\ell$ with $p\neq S$ and $p'=\gamma(p)\neq S$. Let $q$ and $r$ be two other points of $\ell$, and let $q'=\gamma(q)$
and $r'=\gamma(r)$. The point $p$ is not on $m$, and $p'$ is not on $\ell$. So $pq'$ and $qp'$ are different lines, since otherwise this
line contains $p$ and $q$ and is $\ell$, and $p'\in\ell$. Let $a$ be their common point. In the same way let $b$ be the common point of
$pr'$ and $rp'$. The line $pq'$ does not contain $p'$, since otherwise it is $m$ and contains $p$. The line $qp'$ does not contain $p$,
since otherwise it is $\ell$. So $a\neq p'$ and $a\neq p$, and in the same way $b\neq p'$ and $b\neq p$. If $a=b$, then this point is on
the lines $qp'$ and $rp'$, which are different since $p'$ is not on $\ell$. So it is $p'$, which is false. Hence $a\neq b$. Let $n$ be the
line $ab$. If $p'$ were on $n$, then $n=p'a=p'q$ and $n=p'b=p'r$, and $p'$ would be on $\ell$. If $p$ were on $n$, then $n=pa=pq'$ and
$n=pb=pr'$, and $p$ would be on $m$. So neither $p$ nor $p'$ is on $n$.

Let $\alpha\colon\ell\to n$ be the perspectivity with the centre $p'$, and let $\beta\colon n\to m$ be the perspectivity with the centre
$p$. Then $\alpha(q)=a$ and $\alpha(r)=b$, and $\beta(a)=q'$ and $\beta(b)=r'$. The point $\alpha(p)$ is on $pp'$ and different from $p$,
so $\beta(\alpha(p))$ is the common point $p'$ of $pp'$ and $m$. So $\beta\alpha$ has the same values at $p$, $q$, and $r$ as $\gamma$, and
$\beta\alpha=\gamma$.

(3) Let $\gamma$ be a projectivity from $\ell$ to $\ell$. Let $m\neq\ell$ be a line, and let $S$ be the common point. The line through a
point of $\ell\setminus\{S\}$ and a point of $m\setminus\{S\}$ has a third point $O$, which is not on $\ell$ or $m$. Let
$\delta\colon\ell\to m$ be the perspectivity with the centre $O$. By (2) the projectivity $\gamma\delta^{-1}$ from $m$ to $\ell$ is a
composition of at most two perspectivities, and $\gamma=(\gamma\delta^{-1})\delta$.
:::

(sec-harmonic-points)=
## Harmonic points

:::{prf:definition} Harmonic points
:label: def-harmonic-points

Let $K$ have a characteristic different from $2$, and let $p_1$, $p_2$, $p_3$, and $p_4$ be points of a projective line over $K$ of which
the first three are different. The points $p_1,p_2;p_3,p_4$ are *harmonic* if $(p_1,p_2;p_3,p_4)=-1$. Then $p_4$ is called the
*harmonic conjugate* of $p_3$ with respect to $p_1$ and $p_2$.
:::

By {prf:ref}`prop-cross-ratio-formulas`(1) the harmonic conjugate of $p_3$ exists and is unique, and it is different from $p_1$,
$p_2$, and $p_3$, because $-1$ is not $\infty$, $0$, or $1$. In characteristic $2$ we have $-1=1$, and the condition would mean that
$p_4=p_3$.

:::{prf:proposition} Harmonic conjugates
:label: prop-harmonic-conjugates

Let $K$ have a characteristic different from $2$, and let $L=\mathbb{P}(W)$ be a projective line over $K$.

1. Let $p_1=[v]$ and $p_2=[w]$ be different points of $L$. The harmonic conjugate of $[xv+yw]$ with respect to $p_1$ and $p_2$ is
   $[xv-yw]$, for all $x,y\in K^\times$.
1. If $p_1,p_2;p_3,p_4$ are harmonic, then $p_2,p_1;p_3,p_4$, and $p_1,p_2;p_4,p_3$, and $p_3,p_4;p_1,p_2$ are also harmonic.
1. Let $L=K\cup\{\infty\}$, and let $a,b\in K$ with $a\neq b$. The harmonic conjugate of $\infty$ with respect to $a$ and $b$ is the
   midpoint $\frac{a+b}2$. If $a,b,c,d\in K$ and $a$, $b$, and $c$ are different, then $a,b;c,d$ are harmonic if and only if

   $$
   (a+b)(c+d)=2(ab+cd).
   $$
:::

:::{prf:proof}

(1) We have $p_1=[xv]$ and $p_2=[yw]$. So by {prf:ref}`prop-cross-ratio-formulas`(2) the cross-ratio $(p_1,p_2;[xv+yw],[xv-yw])$ is
$\frac1{-1}=-1$.

(2) This follows from {prf:ref}`prop-cross-ratio-permutations`(1) and (2), since $\frac1{-1}=-1$.

(3) By {prf:ref}`prop-cross-ratio-formulas`(4) we have $(a,b;\infty,d)=\frac{d-b}{d-a}$ for $d\neq a$, and this is $-1$ if and only
if $2d=a+b$. For $d\neq a$ the points $a,b;c,d$ are harmonic if and only if $(c-a)(d-b)+(c-b)(d-a)=0$, and the left-hand side is
$2(ab+cd)-(a+b)(c+d)$. For $d=a$ they are not harmonic, and $2(ab+ca)-(a+b)(c+a)=-(a-b)(a-c)\neq0$.
:::

For example, the harmonic conjugate of $2$ with respect to $0$ and $3$ is the number $d$ with $3(2+d)=4d$, that is, $d=6$. The lengths $2$,
$3$, and $6$ satisfy $\frac23=\frac12+\frac16$, which means that $3$ is the harmonic mean of $2$ and $6$. In general, for $a=0$ and
$b,c,d\neq0$ the condition in (3) is $\frac2b=\frac1c+\frac1d$.

:::{prf:theorem} Complete quadrangle
:label: thm-complete-quadrangle

Let $\mathbb{P}(E)$ be a projective plane over $K$, and let $A$, $B$, $C$, and $D$ be four points of which no three are collinear. Let $X$,
$Y$, and $Z$ be the common points of $AB$ and $CD$, of $AC$ and $BD$, and of $AD$ and $BC$. They are called the *diagonal points* of
the *complete quadrangle* $ABCD$.

1. The points $X$, $Y$, and $Z$ are collinear if and only if $K$ has the characteristic $2$.
1. Let the characteristic of $K$ not be $2$. Let $S$ and $T$ be the points in which the line $YZ$ meets $AB$ and $CD$. Then $A,B;X,S$
   are harmonic, $C,D;X,T$ are harmonic, and $Y,Z;S,T$ are harmonic.
:::

:::{prf:proof}

The points $A$, $B$, $C$, and $D$ form a frame. By {prf:ref}`thm-projective-linear-group-on-frames`(2) there is a basis $a,b,c$ of $E$
with $A=[a]$, $B=[b]$, $C=[c]$, and $D=[a+b+c]$. So

$$
X=[a+b],\qquad Y=[a+c],\qquad Z=[b+c],
$$

because $a+b=(a+b+c)-c$ and so on.

(1) The determinant of the coordinates of $X$, $Y$, and $Z$ is

$$
\det\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix}=-2.
$$

So the three vectors are linearly dependent if and only if $2=0$ in $K$.

(2) The vector $(a+c)-(b+c)=a-b$ gives a common point of $YZ$ and $AB$, so $S=[a-b]$. The vector $(a+c)+(b+c)=(a+b+c)+c$ gives a common
point of $YZ$ and $CD$, so $T=[a+b+2c]$. By {prf:ref}`prop-harmonic-conjugates`(1) the points $[a+b]$ and $[a-b]$ are harmonic
conjugates with respect to $A$ and $B$. The points $X=[(a+b+c)-c]$ and $T=[(a+b+c)+c]$ are harmonic conjugates with respect to $D$ and $C$,
and $S$ and $T$ are harmonic conjugates with respect to $Y$ and $Z$.
:::

So the harmonic conjugate $S$ of a point $X$ of the line $AB$ with $X\neq A$ and $X\neq B$ can be constructed with lines only. One chooses
a line through $X$ different from $AB$ and two different points $C$ and $D$ on it that are different from $X$. Then no three of the points
$A$, $B$, $C$, and $D$ are collinear, and $S$ is the common point of $AB$ with the line through the two other diagonal points. The result
does not depend on the choice.

(sec-involutions-of-a-projective-line)=
## Involutions and maps that preserve harmonic points

:::{prf:theorem} Involutions of a projective line
:label: thm-involutions-of-a-projective-line

Let $L=\mathbb{P}(W)$ be a projective line over $K$. An *involution* of $L$ is a projectivity $\gamma$ from $L$ to $L$ that is not the
identity and for which $\gamma^2$ is the identity.

1. Let $f\colon W\to W$ be linear and bijective, and let $f$ not be a multiple of the identity. Then $\mathbb{P}(f)$ is an involution if
   and only if the trace of $f$ is $0$.
1. If a projectivity from $L$ to $L$ exchanges two different points, then it is an involution.
1. If $p$, $q$, $p'$, and $q'$ are four different points of $L$, then there is exactly one involution that exchanges $p$ with $q$ and
   $p'$ with $q'$.
1. Let $K$ have a characteristic different from $2$. An involution has no fixed point or exactly two fixed points. If $p_1$ and $p_2$
   are different points, then exactly one involution fixes $p_1$ and $p_2$. It takes every other point to its harmonic conjugate with
   respect to $p_1$ and $p_2$.
1. Let $K$ have the characteristic $2$. Then an involution has at most one fixed point.
1. Every projectivity from $L$ to $L$ is an involution or a composition of two involutions.

In (4) and (5) the involution $\mathbb{P}(f)$ has a fixed point if and only if $-\det f$ is a square in $K$.
:::

:::{prf:proof}

(1) Let $t$ be the trace of $f$. By {prf:ref}`thm-cayley-hamilton` we have $f^2=tf-\det(f)\,\mathrm{id}$. By
{prf:ref}`prop-projective-maps`(3) the map $\mathbb{P}(f)$ is not the identity, and $\mathbb{P}(f)^2=\mathbb{P}(f^2)$ is the identity if
and only if $f^2$ is a multiple of the identity. Since $f$ is not such a multiple, this is the case if and only if $t=0$.

(2) Let $\mathbb{P}(f)$ exchange $[v]$ and $[w]$. Then $f(v)=xw$ and $f(w)=yv$ with $x,y\in K$. With respect to the basis $(v,w)$ the
matrix of $f$ has the diagonal entries $0$. So $f$ has the trace $0$ and is not a multiple of the identity, and (1) applies.

(3) Let $\gamma$ be the projectivity with $\gamma(p)=q$, $\gamma(q)=p$, and $\gamma(p')=q'$. By (2) it is an involution, and so
$\gamma(q')=p'$. Every involution with the required property has the same values at $p$, $q$, and $p'$, and so it is equal to $\gamma$.

Let $\mathbb{P}(f)$ be an involution. By (1) we have $f^2=e\,\mathrm{id}$ with $e=-\det f\neq0$. The point $[v]$ is fixed if and only if
$f(v)=\mu v$ for some $\mu\in K$, and then $\mu^2=e$. Conversely let $e=\mu^2$ with $\mu\in K$. Since $f\neq-\mu\,\mathrm{id}$, there is a
vector $u$ with $v=f(u)+\mu u\neq0$, and $f(v)=\mu^2u+\mu f(u)=\mu v$. So $[v]$ is a fixed point. This proves the last statement.

(4) Let an involution $\mathbb{P}(f)$ have a fixed point, and let $\mu$ be as above. Then $\mu\neq-\mu$, and by the last argument, for
$\mu$ and for $-\mu$, there are vectors $v\neq0$ and $w\neq0$ with $f(v)=\mu v$ and $f(w)=-\mu w$. They form a basis of $W$. We have
$f(xv+yw)=\mu(xv-yw)$. So the fixed points are $[v]$ and $[w]$, and by {prf:ref}`prop-harmonic-conjugates`(1) every other point is
taken to its harmonic conjugate with respect to them. So the involution is determined by its two fixed points. Conversely, for different
points $[v]$ and $[w]$ the linear map with $v\mapsto v$ and $w\mapsto-w$ has the trace $0$ and is not a multiple of the identity, and it
gives an involution that fixes $[v]$ and $[w]$.

(5) Let $[v]$ and $[w]$ be different fixed points of the involution $\mathbb{P}(f)$, with $f(v)=\mu v$ and $f(w)=\nu w$. Then
$\mu^2=\nu^2$, and so $(\mu-\nu)^2=0$ and $\mu=\nu$. So $f$ is a multiple of the identity, which is false.

(6) The identity is the composition of an involution with itself. Let $\gamma$ be a projectivity that is not the identity and not an
involution. Let $p$ be a point with $q=\gamma(p)\neq p$, and let $r=\gamma(q)$. Then $r\neq q$, and $r\neq p$ by (2). Let $\alpha$ be the
projectivity with $\alpha(p)=r$, $\alpha(r)=p$, and $\alpha(q)=q$. By (2) it is an involution. The projectivity $\alpha\gamma$ takes $p$ to
$\alpha(q)=q$ and $q$ to $\alpha(r)=p$. By (2) it is an involution $\beta$, and $\gamma=\alpha\beta$.
:::

For the involution $y\mapsto-\frac1y$ of $\mathbb{P}^1(K)$ we can take $f(x,y)=(-y,x)$, with $-\det f=-1$. So it has no fixed point over
$\mathbb{R}$, it has the fixed points $i$ and $-i$ over $\mathbb{C}$, and it has the one fixed point $1$ over $\mathbb{F}_2$.

:::{prf:theorem} Von Staudt's theorem on harmonic points
:label: thm-von-staudt-harmonic

Let $K$ have a characteristic different from $2$, and let $g\colon\mathbb{P}^1(K)\to\mathbb{P}^1(K)$ be a bijection. The following are
equivalent.

1. If $p_1,p_2;p_3,p_4$ are harmonic, then $g(p_1),g(p_2);g(p_3),g(p_4)$ are harmonic.
1. There are a projectivity $\gamma$ and an automorphism $\sigma$ of the field $K$ with $g([x,y])=\gamma([\sigma(x),\sigma(y)])$ for all
   $[x,y]\in\mathbb{P}^1(K)$.

In particular, a bijection of a projective line over $\mathbb{R}$ to a projective line over $\mathbb{R}$ is a projectivity if and only if
it takes harmonic points to harmonic points.
:::

:::{prf:proof}

For an automorphism $\sigma$ of $K$ let $\hat\sigma([x,y])=[\sigma(x),\sigma(y)]$. This is a well-defined bijection with
$\hat\sigma(\infty)=\infty$ and $\hat\sigma(y)=\sigma(y)$ for $y\in K$.

Suppose that (2) holds. Let $p_4\neq p_1$. By {prf:ref}`prop-cross-ratio-formulas`(3) the cross-ratio of the points $\hat\sigma(p_1)$,
$\hat\sigma(p_2)$, $\hat\sigma(p_3)$, and $\hat\sigma(p_4)$ is the image of $(p_1,p_2;p_3,p_4)$ under $\sigma$. Moreover $\sigma(-1)=-1$.
So $\hat\sigma$ takes harmonic points to harmonic points, and $\gamma$ does so by {prf:ref}`thm-cross-ratio-invariance`(1). So (1) holds.

Suppose that (1) holds. Let $\gamma$ be the projectivity that takes $\infty$, $0$, and $1$ to $g(\infty)$, $g(0)$, and $g(1)$. Then
$\gamma^{-1}g$ also has the property in (1), and it fixes $\infty$, $0$, and $1$. So it gives a bijection $\sigma\colon K\to K$ with
$\sigma(0)=0$ and $\sigma(1)=1$, and we have to show that $\sigma$ is an automorphism. Let $a,b\in K$ with $a\neq b$. By
{prf:ref}`prop-harmonic-conjugates`(3) the points $a,b;\infty,\frac{a+b}2$ are harmonic, and so
$\sigma(a),\sigma(b);\infty,\sigma(\frac{a+b}2)$ are harmonic. So

$$
\sigma\Bigl(\frac{a+b}2\Bigr)=\frac{\sigma(a)+\sigma(b)}2,
$$

and this is also true for $a=b$. For $b=0$ we get $\sigma(\frac a2)=\frac{\sigma(a)}2$. So
$\sigma(a+b)=2\sigma(\frac{a+b}2)=\sigma(a)+\sigma(b)$ for all $a,b\in K$. In particular $\sigma(-a)=-\sigma(a)$.

Let $a\in K$ with $a\notin\{0,1,-1\}$. By {prf:ref}`prop-harmonic-conjugates`(3) the points $a,-a;1,a^2$ are harmonic, because
$a+(-a)=0$ and $a(-a)+1\cdot a^2=0$. So $\sigma(a),-\sigma(a);1,\sigma(a^2)$ are harmonic. As $\sigma(a)\notin\{0,1,-1\}$, the points
$\sigma(a),-\sigma(a);1,\sigma(a)^2$ are harmonic for the same reason. So $\sigma(a^2)=\sigma(a)^2$. This is also true for
$a\in\{0,1,-1\}$. Hence

$$
2\sigma(ab)=\sigma\bigl((a+b)^2-a^2-b^2\bigr)=(\sigma(a)+\sigma(b))^2-\sigma(a)^2-\sigma(b)^2=2\sigma(a)\sigma(b)
$$

for all $a,b\in K$, and $\sigma$ is an automorphism of $K$.

Finally let $K=\mathbb{R}$. An automorphism $\sigma$ of $\mathbb{R}$ fixes the rational numbers. It takes squares to squares, so it takes
positive numbers to positive numbers, and it is increasing. So $\sigma(x)$ lies between the same rational numbers as $x$, and $\sigma(x)=x$
for every $x\in\mathbb{R}$. So (2) says that $g$ is a projectivity. Every projective line over $\mathbb{R}$ is the image of
$\mathbb{P}^1(\mathbb{R})$ under a projectivity, and so the last statement follows.
:::

Over $\mathbb{C}$ the map $z\mapsto\overline z$ with $\infty\mapsto\infty$ takes harmonic points to harmonic points, and it is not a
projectivity.

:::{prf:corollary} Four points of a circle or of a line
:label: cor-cross-ratio-and-circles

We regard the circles in the plane $\mathbb{C}$ with a positive radius, and the sets $\ell\cup\{\infty\}$ with a line $\ell$ of the plane
$\mathbb{C}$, as subsets of $\mathbb{P}^1(\mathbb{C})=\mathbb{C}\cup\{\infty\}$, and we call them *generalised circles*.
Projectivities of $\mathbb{P}^1(\mathbb{C})$ take generalised circles to generalised circles. Through three different points of
$\mathbb{C}\cup\{\infty\}$ passes exactly one generalised circle. Four different points $z_1$, $z_2$, $z_3$, and $z_4$ lie on a generalised
circle if and only if $(z_1,z_2;z_3,z_4)$ is a real number.
:::

:::{prf:proof}

For real numbers $a$ and $c$ and a complex number $b$ with $|b|^2-ac>0$ let $Z(a,b,c)$ be the set of the points
$[x,y]\in\mathbb{P}^1(\mathbb{C})$ with

$$
a|x|^2+\overline bx\overline y+b\overline xy+c|y|^2=0.
$$

We show that these sets are the generalised circles. If $a\neq0$, then $\infty=[1,0]$ is not in $Z(a,b,c)$, and for $z=[z,1]$ the equation
is

$$
\Bigl|z+\frac ba\Bigr|^2=\frac{|b|^2-ac}{a^2}.
$$

This is an arbitrary circle. If $a=0$, then $b\neq0$, the point $\infty$ is in the set, and the equation for $z$ is
$\overline bz+b\overline z+c=0$, which is the equation of an arbitrary line.

Let $H=\bigl(\begin{smallmatrix}a&b\\\overline b&c\end{smallmatrix}\bigr)$. Then $H$ is equal to its conjugate transpose $H^*$, its
determinant is negative, and the left-hand side of the equation is $u^*Hu$ for the column $u$ with the entries $x$ and $y$. If
$g\in\operatorname{GL}_2(\mathbb{C})$, then $u$ satisfies the equation that belongs to $g^*Hg$ if and only if $gu$ satisfies the one that
belongs to $H$. We have $(g^*Hg)^*=g^*Hg$ and $\det(g^*Hg)=|\det g|^2\det H<0$. So preimages of generalised circles under projectivities
are generalised circles, and since the inverse of a projectivity is a projectivity, images are so as well.

Let $z_1$, $z_2$, and $z_3$ be different points, and let $\gamma$ be the projectivity that takes them to $\infty$, $0$, and $1$. If
$Z(a,b,c)$ contains $\infty$ and $0$, then $a=0$ and $c=0$. If it also contains $1$, then $b+\overline b=0$. So $\mathbb{R}\cup\{\infty\}$
is the only generalised circle through $\infty$, $0$, and $1$, and $\gamma^{-1}(\mathbb{R}\cup\{\infty\})$ is the only one through $z_1$,
$z_2$, and $z_3$. It contains $z_4$ if and only if $\gamma(z_4)=(z_1,z_2;z_3,z_4)$ is in $\mathbb{R}\cup\{\infty\}$. This number is not
$\infty$, since $z_4\neq z_1$.
:::

For example, $(1,-1;i,-i)=\frac{(i-1)(-i+1)}{(i+1)(-i-1)}=\frac{2i}{-2i}=-1$. This is real, as the four points lie on the circle $|z|=1$.
But $(0,1;i,2)=\frac{i\cdot1}{(i-1)\cdot2}=\frac{1-i}4$ is not real, and the points $0$, $1$, and $2$ lie on a line that does not contain
$i$.

% history

Möbius introduced the cross-ratio in his book of 1827 under the name *Doppelschnittsverhältniss*. He defined it for four points of a line as
the quotient of the ratios in which two of them divide the segment between the two others, and he counted segments with signs. So his number
for the points $A$, $B$, $C$, and $D$ is the number $(A,B;C,D)$ of this page. He computed the values for all orders of the points, and he
showed that the number for the points in which a line meets four lines through a point does not depend on the line. He also noted that it is
$-1$ for harmonic points (Sections 182 to 184, 189, and 198 of {cite}`Moebius1827`). Agoston reports that Chasles found the cross-ratio
independently, and that the English name is due to Clifford, in 1878 (p. 130 of {cite}`Agoston2005Mathematics`).

Von Staudt avoided measurement in his book of 1847. He defined harmonic points by the complete quadrangle, proved that the fourth point does
not depend on the quadrangle, and called a relation between two lines projective if it takes harmonic points to harmonic points (Nos. 93,
96, and 103, pp. 43–49 of {cite}`Staudt1847`). He then stated that such a relation of a line to itself that fixes three points fixes every
point (No. 106, pp. 50–51 of {cite}`Staudt1847`). This is the statement on real projective lines in {prf:ref}`thm-von-staudt-harmonic`. The
form for other fields, with an automorphism of the field, is in the books of Artin and of Berger (Theorem 2.25, pp. 84–85 of
{cite}`Artin1957`) (Proposition 6.4.10, p. 130 of {cite}`BergerM1987`). Artin treats the points of an affine line over a skew field, where
antiautomorphisms occur as well.

Veblen and Young use perspectivities. In their book a projectivity is defined as a composition of perspectivities, and the theorem that it
is determined by the images of three points is derived from an axiom (Sections 22, 23, and 35, pp. 56–59 and 95 of
{cite}`VeblenYoung1910`). They define the cross-ratio of four points as the coordinate of the fourth point if the others have the
coordinates $\infty$, $0$, and $1$ (Section 56, pp. 159–161 of {cite}`VeblenYoung1910`). {prf:ref}`def-cross-ratio` is the same, as is the
definition of Berger (Definition 6.1.2, p. 123 of {cite}`BergerM1987`). They also treat involutions, and prove that every projectivity of a
line is a product of two of them, if $1\neq-1$ in the field (Section 78, pp. 221–224 of {cite}`VeblenYoung1910`). The proof of
{prf:ref}`thm-projectivities-and-perspectivities` is the usual one with the axis of the projectivity; compare the sketch of Cameron for
planes that satisfy the theorem of Pappus (Section 2.3, pp. 24–26 of {cite}`Cameron2015`).

The computation for the complete quadrangle is in the book of Gruenberg and Weir (Theorems 10 and 11, p. 40 of {cite}`GruenbergWeir1977`).
Sernesi classifies sets of four points by a rational function of the cross-ratio that has the same value for the six numbers of
{prf:ref}`prop-cross-ratio-permutations`(3) (Lemma 27.8 and Theorem 27.9, pp. 326–328 of {cite}`Sernesi1989`). The criterion for four points
of a circle is in the book of Beardon (Section 4.4, pp. 75–78 of {cite}`Beardon1983`).

% formalisation-note

The library Tau Ceti has the cross-ratio of four elements of a field in the file `TauCeti/Algebra/Field/CrossRatio.lean`, and the
cross-ratio of four points of $\mathbb{P}^1(K)$ in the file `TauCeti/LinearAlgebra/Projectivization/CrossRatio.lean` (both by the Tau Ceti
contributors). The second file contains the formula with determinants, the invariance under invertible matrices, and the classification of
four different points. Its number for the points $a$, $b$, $c$, and $d$ is the number $(b,a;c,d)$ of this page. A third file,
`CrossRatio/Basic.lean` in the folder `TauCeti/Topology/Compactification/OnePoint`, treats the points of $K\cup\{\infty\}$, with $\infty$ as
a possible value. There the number is $(c,a;b,d)$, and the file also has the bijection of {prf:ref}`prop-cross-ratio-formulas`(1) and the
values after an exchange of two points. A fourth file, `CrossRatio/Scalar.lean` in the same folder, has a number in $K$ that is $(a,b;c,d)$
for four different points, with the formulas and the permutations of this page. The criterion of
{prf:ref}`thm-involutions-of-a-projective-line`(1) is there for $W=K^2$, in the file `KleinFour.lean` of the folder
`TauCeti/LinearAlgebra/Matrix/GeneralLinearGroup/ProjGenLinGroup`. Pencils of lines and perspectivities, harmonic points, the complete
quadrangle, the other statements on involutions, von Staudt's theorem, and the criterion for four points of a circle were not found in
Mathlib or in Tau Ceti.
