(sec-ceva-and-varignon)=
# Midpoints, centroids, and the theorems of Ceva and Varignon

The midpoint of two points and the centroid of finitely many points are affine combinations with equal weights, so they exist in every
affine space in which one can divide by the number of the points. In a triangle in the Euclidean plane the three medians, which are the
lines from the vertices to the midpoints of the opposite sides, meet in the centroid of the vertices. Ceva's theorem says when three other
lines from the vertices to points of the opposite sides meet in one point. For example, consider in the plane the triangle with the vertices
$(0,0)$, $(1,0)$, $(0,1)$ and, on the sides opposite these vertices, the points

$$
q_0=\bigl(\tfrac12,\tfrac12\bigr),\qquad q_1=\bigl(0,\tfrac23\bigr),\qquad q_2=\bigl(\tfrac23,0\bigr).
$$

They divide the sides, taken in the cyclic order, in the ratios $1:1$, $1:2$, and $2:1$. The product $1\cdot\frac12\cdot2$ of the ratios
is $1$, and the three lines from the vertices to these points meet in $\bigl(\tfrac25,\tfrac25\bigr)$.

This page contains midpoints and centroids ({prf:ref}`def-midpoint-and-centroid`) with their characterisation and their behaviour
under affine maps and under partitions of the family ({prf:ref}`prop-properties-of-centroids`); the medians of a simplex, which over
a field meet in the centroid or are parallel ({prf:ref}`thm-medians-of-a-simplex`); the points on lines through the vertices of a simplex
({prf:ref}`prop-lines-through-the-vertices-of-a-simplex`); Ceva's theorem with its converse
({prf:ref}`thm-concurrent-lines-in-a-triangle`); examples of parallel lines and of small characteristics
({prf:ref}`ex-parallel-lines-through-the-vertices`); and Varignon's theorem on the midpoints of the sides of a quadrilateral
({prf:ref}`thm-midpoints-of-the-sides-of-a-quadrilateral`).

**Conventions.** On this page $R$ is a ring with unit element, which need not be commutative, and $K$ is a field. Modules are left
modules over $R$. The notation for affine spaces, affine subspaces $S$ with their directions $\operatorname{dir}(S)$, and affine spans
$\operatorname{aff}(X)$ is that of [](#sec-affine-spaces). The notation $\sum_iw_ip_i$ for weights with the sum $1$, which is a point,
and with the sum $0$, which is a vector, is that of [](#sec-affine-independence-and-barycentric-coordinates). An integer $n$ is also
regarded as the element $n\cdot1$ of $R$. It commutes with all elements of $R$, and if it is a unit of $R$, then so does its inverse
$\frac1n$. In a field $K$ the number $n$ is a unit if and only if the characteristic of $K$ does not divide $n$.

(sec-midpoints-and-centroids)=
## Midpoints and centroids

:::{prf:definition} Midpoint and centroid
:label: def-midpoint-and-centroid

Let $P$ be an affine space, and let $(p_i)_{i\in I}$ be a finite nonempty family of points of $P$ such that the number $n=|I|$ of its
members is a unit of $R$. The *centroid* of the family is the affine combination

$$
\sum_{i\in I}\tfrac1n\,p_i
$$

with equal weights. If $2$ is a unit of $R$, the centroid of the family $(p,q)$ of two points is the *midpoint* of $p$ and $q$. It is
$\frac12p+\frac12q=p+\frac12(q-p)$.
:::

A point that occurs several times in the family is counted as often as it occurs. The midpoint of $p$ and $q$ is also the midpoint of $q$
and $p$, and the midpoint of $p$ and $p$ is $p$. In a Euclidean affine space the midpoint is that of {prf:ref}`def-euclidean-lines`,
and the centroid of the vertices of a simplex is the point $G$ of {prf:ref}`thm-centroid`.

:::{prf:proposition} Properties of centroids and midpoints
:label: prop-properties-of-centroids

Let $P$ be an affine space, let $(p_i)_{i\in I}$ be a finite nonempty family of points of $P$ such that $n=|I|$ is a unit of $R$, and let
$g$ be its centroid.

1. For every $o\in P$ we have $n(g-o)=\sum_{i\in I}(p_i-o)$. The centroid $g$ is the only point $x$ of $P$ with
   $\sum_{i\in I}(p_i-x)=0$.
1. If $f$ is an affine map from $P$ to an affine space, then $f(g)$ is the centroid of the family $(f(p_i))_{i\in I}$.
1. Let $I$ be the union of two disjoint nonempty sets $J$ and $J'$ whose numbers of elements $m$ and $m'$ are units of $R$, and let $h$
   and $h'$ be the centroids of $(p_i)_{i\in J}$ and $(p_i)_{i\in J'}$. Then $g=\frac mnh+\frac{m'}nh'$. In particular $g$ is the midpoint
   of $h$ and $h'$ if $m=m'$.
1. Let $2$ be a unit of $R$, and let $p,q,p',q'\in P$. A point $x\in P$ is the midpoint of $p$ and $q$ if and only if $x-p=q-x$. If $x$
   is the midpoint of $p$ and $q$, and $x'$ is that of $p'$ and $q'$, then $x'-x=\frac12(p'-p)+\frac12(q'-q)$. So $x=x'$ if and only if
   $p'-p=q-q'$.
:::

:::{prf:proof}
(1) By {prf:ref}`def-affine-combination` we have $g=o+\sum_i\frac1n(p_i-o)$, which is the equation. For $x\in P$ the equation with
$o=x$ says that $\sum_i(p_i-x)=n(g-x)$. As $n$ is a unit, this vector is $0$ if and only if $x=g$.

(2) An affine map preserves affine combinations by {prf:ref}`prop-affine-combinations-and-affine-maps`(5).

(3) By (1) for the three families, $n(g-o)=m(h-o)+m'(h'-o)$ for every $o\in P$. Since $\frac mn+\frac{m'}n=1$, the point $g$ is the affine
combination in the statement. If $m=m'$, then $n=2m$, so $2$ is a unit, and $\frac mn=\frac12$.

(4) By (1) the midpoint is the only point $x$ with $(p-x)+(q-x)=0$. For $o\in P$ we have $x-o=\frac12(p-o)+\frac12(q-o)$ and
$x'-o=\frac12(p'-o)+\frac12(q'-o)$, and the difference is the formula for $x'-x$. This vector is $0$ if and only if $(p'-p)+(q'-q)=0$.
:::

If $2$ is a unit, then by (4) the diagonals of a quadrilateral with the vertices $a,b,c,d$ have the same midpoint if and only if
$b-a=c-d$. If $2$ is not a unit, the condition $x-p=q-x$ can have no solution or several solutions $x$. In the module
$\mathbb{Z}/4\mathbb{Z}$ over the ring $\mathbb{Z}/4\mathbb{Z}$ the points $1$ and $3$ both satisfy it for $p=0$ and $q=2$, and no point
satisfies it for $p=0$ and $q=1$.

(sec-medians-of-a-simplex)=
## The medians of a simplex

:::{prf:theorem} Medians of a simplex
:label: thm-medians-of-a-simplex

Let $P$ be an affine space over the module $V$, let $n\geq1$ be an integer that is a unit of $R$, and let $(p_0,\dots,p_n)$ be an
$n$-simplex in $P$. For each $i$ let $g_i$ be the centroid of the vertices of the face opposite $p_i$. The affine span
$M_i=\operatorname{aff}(\{p_i,g_i\})$ is the *median* through $p_i$.

1. Suppose that $n+1$ is a unit of $R$, and let $g$ be the centroid of $(p_0,\dots,p_n)$. Then for every $i$

   $$
   g=\tfrac1{n+1}\,p_i+\tfrac n{n+1}\,g_i\qquad\text{and}\qquad p_i-g=n(g-g_i).
   $$

   So all medians contain $g$. If $n\geq2$, then $M_i\cap M_k=\{g\}$ for all $i\neq k$.
1. Suppose that $n+1=0$ in $R$. Then the vector $u=g_i-p_i$ is the same for all $i$. So $M_i=\{p_i+ru:r\in R\}$, and the medians are
   parallel. If $n\geq2$ and $R\neq0$, then $M_i\cap M_k=\emptyset$ for all $i\neq k$.
1. For all $i$ and $k$ we have $g_i-g_k=\frac1n(p_k-p_i)$. The family $(g_0,\dots,g_n)$ is an $n$-simplex with the same affine span as
   $(p_0,\dots,p_n)$. If $n+1$ is a unit, then $g$ is also the centroid of $(g_0,\dots,g_n)$, and the affine map $P\to P$,
   $x\mapsto g-\frac1n(x-g)$, takes $p_i$ to $g_i$ for every $i$.
:::

:::{prf:proof}
Fix $o\in P$ and let $s=\sum_{j=0}^n(p_j-o)$. By {prf:ref}`prop-properties-of-centroids`(1) for the face opposite $p_i$,

$$
n(g_i-o)=s-(p_i-o)\qquad\text{for every }i.
$$

By {prf:ref}`prop-affine-combinations-and-affine-maps`(3) the points of $M_i$ are $(1-r)p_i+rg_i=p_i+r(g_i-p_i)$ with $r\in R$. We
use the following remark. Let $n\geq2$, $i\neq k$, and $x\in M_i\cap M_k$. Then $x$ is an affine combination $\sum_jx_jp_j$ in which all
$x_j$ with $j\neq i$ are equal, and also one in which all weights with $j\neq k$ are equal. By
{prf:ref}`prop-criteria-for-affine-independence`(2) these are the same weights. Since there is an index different from $i$ and $k$,
all $x_j$ are equal to an element $c\in R$ with $(n+1)c=1$.

(1) By {prf:ref}`prop-properties-of-centroids`(1) for the whole family, $(n+1)(g-o)=s=(p_i-o)+n(g_i-o)$. This is the first equation,
and for $o=g$ it gives $0=(p_i-g)+n(g_i-g)$, which is the second. In the remark $c=\frac1{n+1}$, so $x=g$.

(2) Here $n=-1$ in $R$, so $-(g_i-o)=s-(p_i-o)$ and $g_i-p_i=-s$ for all $i$. Hence $M_k$ is the image of $M_i$ under the translation by
$p_k-p_i$. An element $c$ as in the remark would give $1=(n+1)c=0$.

(3) The displayed equations for $i$ and $k$ give $n(g_i-g_k)=p_k-p_i$. The vectors $p_i-p_0$ with $i\geq1$ are linearly independent by
{prf:ref}`prop-criteria-for-affine-independence`(1), and hence so are the vectors $g_i-g_0=-\frac1n(p_i-p_0)$, since $-\frac1n$ is a
unit that commutes with all elements of $R$. So $(g_0,\dots,g_n)$ is affinely independent. Both families of vectors generate the same
submodule of $V$, so the affine spans of $(p_0,\dots,p_n)$ and of $(g_0,\dots,g_n)$ have the same direction by
{prf:ref}`prop-affine-span`(1). Since $g_0$ is in both, they are equal by
{prf:ref}`prop-affine-subspaces-and-directions`(2). Let $n+1$ be a unit. The map $v\mapsto-\frac1nv$ of $V$ is linear, because
$-\frac1n$ commutes with all elements of $R$, so the map in the statement is affine by
{prf:ref}`prop-linear-parts-of-affine-maps`(1). By (1) we have $g_i-g=-\frac1n(p_i-g)$, so it takes $p_i$ to $g_i$, and
$\sum_i(g_i-g)=-\frac1n\sum_i(p_i-g)=0$. By {prf:ref}`prop-properties-of-centroids`(1) the point $g$ is the centroid of
$(g_0,\dots,g_n)$.
:::

Over a field $n+1$ is a unit or $0$, so either (1) or (2) applies. Over a ring it can be neither. If $n\geq2$ and $n+1$ is not a unit, then
no two medians have a common point, by the remark at the beginning of the proof, but they need not be parallel. For example, let
$R=\mathbb{Z}/9\mathbb{Z}$, and let $p_0=(0,0)$, $p_1=(1,0)$, and $p_2=(0,1)$ in $R^2$. The directions of $M_0$ and $M_1$ are generated by
$(1,1)$ and by $(-2,1)$, and they are different, because $-2\neq1$ in $R$.

For $n=2$ the point $g_i$ is the midpoint of the side opposite $p_i$, and if $3$ is a unit, then $p_i-g=2(g-g_i)$, so the centroid divides
the median from $p_i$ to $g_i$ in the ratio $2:1$. For $n=3$ the ratio is $3:1$, if $4$ is a unit. In {prf:ref}`thm-centroid` a median is
the segment between $p_i$ and $g_i$, and here it is the whole affine span, because a segment needs an order of the scalars. The simplex
$(g_0,g_1,g_2)$ for $n=2$ consists of the midpoints of the sides, whose barycentric coordinates are computed after
{prf:ref}`thm-matrices-of-barycentric-coordinates`.

(sec-lines-through-the-vertices)=
## Lines through the vertices

:::{prf:proposition} Lines through the vertices of a simplex
:label: prop-lines-through-the-vertices-of-a-simplex

Let $(p_j)_{j\in I}$ be an affinely independent family of points of an affine space, and let $x=\sum_jx_jp_j$ be an affine combination of
the family.

1. Let $i\in I$, and let $q=\sum_jw_jp_j$ be an affine combination of the family. Then $x\in\operatorname{aff}(\{p_i,q\})$ if and only if
   there is an element $r\in R$ with $x_j=rw_j$ for all $j\neq i$.
1. Let $J$ be a subset of $I$, and for each $i\in J$ let $q_i=\sum_jw_{ij}p_j$ be an affine combination of the family. Then $x$ is a
   common point of the affine subspaces $\operatorname{aff}(\{p_i,q_i\})$ with $i\in J$ if and only if there are elements $r_i\in R$ with
   $x_j=r_iw_{ij}$ for all $i\in J$ and all $j\neq i$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-affine-combinations-and-affine-maps`(3) the points of $\operatorname{aff}(\{p_i,q\})$ are $(1-r)p_i+rq$ with
$r\in R$. By item (2) of the same proposition this is the affine combination of the family in which $p_j$ has the weight $rw_j$ for
$j\neq i$ and $p_i$ has the weight $1-r+rw_i$. By {prf:ref}`prop-criteria-for-affine-independence`(2) it is equal to $x$ if and only
if $x_j=rw_j$ for all $j\neq i$ and $x_i=1-r+rw_i$. The last equation follows from the others, because both families of weights have the
sum $1$.

(2) This is (1) for all $i\in J$.
:::

If $J$ is not empty, every common point is an affine combination of the family, so that (2) describes all common points. In
{prf:ref}`thm-medians-of-a-simplex` the weights $w_{ij}$ with $j\neq i$ are all equal to $\frac1n$, and (2) says that the weights $x_j$
with $j\neq i$ are equal for every $i$.

:::{prf:theorem} Ceva's theorem with its converse
:label: thm-concurrent-lines-in-a-triangle

Let $P$ be an affine space over a vector space over the field $K$, let $(p_0,p_1,p_2)$ be a $2$-simplex in $P$, let $r_0,r_1,r_2\in K$, and
let

$$
q_0=(1-r_0)p_1+r_0p_2,\qquad q_1=(1-r_1)p_2+r_1p_0,\qquad q_2=(1-r_2)p_0+r_2p_1.
$$

For $i=0,1,2$ let $L_i=\operatorname{aff}(\{p_i,q_i\})$, which is a line.

1. The lines $L_0,L_1,L_2$ have a common point or are parallel if and only if

   $$
   r_0r_1r_2=(1-r_0)(1-r_1)(1-r_2).
   $$

   If none of $r_0,r_1,r_2$ is $1$, this equation is $\dfrac{r_0}{1-r_0}\cdot\dfrac{r_1}{1-r_1}\cdot\dfrac{r_2}{1-r_2}=1$.
1. The lines have at most one common point, and if they are parallel, they have none. Let the equation in (1) hold, and let
   $\sigma=1-r_1+r_0r_1$. If $\sigma\neq0$, then the common point is

   $$
   \sigma^{-1}r_0r_1\,p_0+\sigma^{-1}(1-r_0)(1-r_1)\,p_1+\sigma^{-1}r_0(1-r_1)\,p_2.
   $$

   If $\sigma=0$ and $r_1\neq1$, then the lines are parallel. If $\sigma=0$ and $r_1=1$, then $r_0=0$, and the common point is $q_2$.
1. Let $K$ be an ordered field, and let $0<r_i<1$ for $i=0,1,2$. Then the lines have a common point if and only if the equation in (1)
   holds, and in this case the common point is in the open simplex $[p_0,p_1,p_2]^\circ$.
:::

:::{prf:proof}
By {prf:ref}`prop-criteria-for-affine-independence`(4) the point $p_i$ is not in the affine span of the other two vertices. So
$q_i\neq p_i$, and $L_i$ is a line. For $x=(x_0,x_1,x_2)\in K^3$ we consider the system of equations

$$
r_0x_1=(1-r_0)x_2,\qquad r_1x_2=(1-r_1)x_0,\qquad r_2x_0=(1-r_2)x_1.
$$

Let $x_0+x_1+x_2=1$. By {prf:ref}`prop-lines-through-the-vertices-of-a-simplex`(1) the point $\sum_jx_jp_j$ is in $L_0$ if and only
if there is $t\in K$ with $x_1=t(1-r_0)$ and $x_2=tr_0$. This implies the first equation. Conversely, if the first equation holds, then
$t=x_1+x_2$ has this property, since $t(1-r_0)=x_1+x_2-r_0x_1-r_0x_2=x_1$ and $tr_0=r_0x_1+r_0x_2=x_2$.

Now let $x_0+x_1+x_2=0$. The direction of $L_0$ consists of the vectors $t(q_0-p_0)$ with $t\in K$, and
$q_0-p_0=-p_0+(1-r_0)p_1+r_0p_2$. Since the vertices are affinely independent, the vector $\sum_jx_jp_j$ is equal to $t(q_0-p_0)$ if and
only if $x_1=t(1-r_0)$ and $x_2=tr_0$; the equation $x_0=-t$ follows from these two. As before, such an element $t$ exists if and only if
the first equation holds.

By cyclic permutation of the indices, the other two equations describe $L_1$ and $L_2$ in the same way. Every common point of the lines is
an affine combination of the vertices by {prf:ref}`prop-affine-combinations-and-affine-maps`(3). So the lines have a common point if
and only if the system has a solution $x$ with the sum $1$. The directions of the lines have the dimension $1$, so by
{prf:ref}`prop-affine-subspaces-and-directions`(4) the lines are parallel if and only if some nonzero vector is in all three
directions, that is, if and only if the system has a solution $x\neq0$ with the sum $0$. A solution whose sum is not $0$ has a multiple with
the sum $1$. Therefore the lines have a common point or are parallel if and only if the system has a solution $x\neq0$. By
{prf:ref}`cor-invertible-matrices`(2) this means that

$$
\det\begin{pmatrix}0&r_0&-(1-r_0)\\-(1-r_1)&0&r_1\\r_2&-(1-r_2)&0\end{pmatrix}=r_0r_1r_2-(1-r_0)(1-r_1)(1-r_2)
$$

is $0$. This proves (1), and the second form of the equation follows by division.

(2) Suppose that the lines have two common points, or a common point although they are parallel. Then $L_0=L_1=L_2$ by
{prf:ref}`prop-affine-independence-and-dimension`(4) and {prf:ref}`prop-affine-subspaces-and-directions`(4), and this line contains the
three vertices. But these are not collinear, by {prf:ref}`prop-affine-independence-and-dimension`(4). Now let the equation in (1)
hold. Then

$$
x=\bigl(r_0r_1,\ (1-r_0)(1-r_1),\ r_0(1-r_1)\bigr)
$$

is a solution of the system: the first two equations are clear, and the third is the equation in (1). The sum of its coordinates is
$r_0r_1+(1-r_1)=\sigma$. If $\sigma\neq0$, then $\sigma^{-1}x$ gives the common point. If $r_1\neq1$, then $x\neq0$, because
$x_1+x_2=1-r_1$. So for $\sigma=0$ and $r_1\neq1$ the lines are parallel. If $r_1=1$ and $\sigma=0$, then $r_0=0$, so $q_0=p_1$ and
$q_1=p_0$. Then $L_0$ and $L_1$ are the line through $p_0$ and $p_1$, which contains $q_2$.

(3) If the lines have a common point, the equation holds by (1). If it holds, then $\sigma=(1-r_1)+r_0r_1$ and the coordinates of $x$ in
the proof of (2) are positive, so by (2) the common point exists and has positive weights.
:::

Since $q_0-p_1=r_0(p_2-p_1)$ and $p_2-q_0=(1-r_0)(p_2-p_1)$, the quotient $\frac{r_0}{1-r_0}$ is the ratio in which $q_0$ divides the side
from $p_1$ to $p_2$, if $r_0\neq1$. If $K$ is an ordered field, it is negative for a point of the line that is outside the side. In the
Euclidean plane, and for points inside the sides, it is the quotient of the distances of $q_0$ from $p_1$ and from $p_2$. If the
characteristic of $K$ is not $2$, then for $r_0=r_1=r_2=\frac12$ the lines are the medians.

A common point implies the equation in (1) over every commutative ring $R$ in place of $K$, with the affine spans $L_i$. The first two steps
of the proof hold there, and if $x$ is a solution of the system with the sum $1$ and $d$ is the determinant, then $dx_j=0$ for all $j$ by
{prf:ref}`thm-adjugate-inverse`, so that $d=d(x_0+x_1+x_2)=0$.

:::{prf:example} Parallel lines and small characteristics
:label: ex-parallel-lines-through-the-vertices

Let $P=K^2$ and $p_0=(0,0)$, $p_1=(1,0)$, $p_2=(0,1)$.

1. Let $K=\mathbb{Q}$, $r_0=\frac12$, $r_1=2$, and $r_2=-1$. Then $q_0=\bigl(\frac12,\frac12\bigr)$, $q_1=(0,-1)$, and $q_2=(-1,0)$, and
   both sides of the equation in {prf:ref}`thm-concurrent-lines-in-a-triangle`(1) are $-1$. The lines $L_0,L_1,L_2$ have the direction
   that is generated by $(1,1)$, so they are parallel, and they have no common point. Hence the parallel case cannot be left out of the
   theorem.
1. Let $K$ be a field of characteristic $3$. Then $\frac12=-1$, and the midpoints of the sides are $(-1,-1)$, $(0,-1)$, and $(-1,0)$. The
   three medians have the direction that is generated by $(1,1)$. They are parallel, and the family $(p_0,p_1,p_2)$ has no centroid.
1. Let $K$ be a field of characteristic $2$. Then two points have no midpoint, and the triangle has no medians. But the family
   $(p_0,p_1,p_2)$ has the centroid $g=(1,1)$, since $3=1$ in $K$. The line through $p_i$ and $g$ is parallel to the line through the other
   two vertices: the differences $g-p_0=(1,1)$, $g-p_1=(0,1)$, and $g-p_2=(1,0)$ are equal to $p_2-p_1$, $p_2-p_0$, and $p_1-p_0$.
:::

:::{prf:proof}
(1) The vectors $q_0-p_0=\bigl(\frac12,\frac12\bigr)$, $q_1-p_1=(-1,-1)$, and $q_2-p_2=(-1,-1)$ are multiples of $(1,1)$, and
$\frac12\cdot2\cdot(-1)=-1=\frac12\cdot(-1)\cdot2$. There is no common point by
{prf:ref}`thm-concurrent-lines-in-a-triangle`(2).

(2) The vector $u$ of {prf:ref}`thm-medians-of-a-simplex`(2) is $(-1,-1)$. A centroid is not defined because $3$ is not a unit of $K$.

(3) In characteristic $2$ we have $-1=1$, and the equations are seen from the coordinates.
:::

(sec-midpoints-of-a-quadrilateral)=
## The midpoints of the sides of a quadrilateral

The next theorem is for any four points of an affine space, also if some of them are equal or all of them are on one line. The equation
$b-a=c-d$ in it is equivalent to $d-a=c-b$, so it is a condition on both pairs of opposite sides.

:::{prf:theorem} Varignon's theorem on the midpoints of the sides
:label: thm-midpoints-of-the-sides-of-a-quadrilateral

We say that four points $a,b,c,d$ of an affine space, in this order, form a *parallelogram* if $b-a=c-d$; they need not be distinct,
and they can be collinear. Let $2$ be a unit of $R$, let $p_1,p_2,p_3,p_4$ be four points of an affine space $P$, and let
$m_1,m_2,m_3,m_4$ be the midpoints of $p_1$ and $p_2$, of $p_2$ and $p_3$, of $p_3$ and $p_4$, and of $p_4$ and $p_1$.

1. We have

   $$
   m_2-m_1=m_3-m_4=\tfrac12(p_3-p_1)\qquad\text{and}\qquad m_4-m_1=m_3-m_2=\tfrac12(p_4-p_2).
   $$

   So $m_1,m_2,m_3,m_4$ form a parallelogram, whose sides are given by the halves of the diagonals $p_3-p_1$ and $p_4-p_2$.
1. The centroid of $(p_1,p_2,p_3,p_4)$ is the midpoint of $m_1$ and $m_3$, the midpoint of $m_2$ and $m_4$, and the midpoint of the
   midpoints of $p_1,p_3$ and of $p_2,p_4$.
1. Let $R=K$ be a field. The points $m_1,m_2,m_3$ are not collinear if and only if $p_3-p_1$ and $p_4-p_2$ are linearly independent. In
   this case $\operatorname{aff}(\{m_1,m_2\})$ and $\operatorname{aff}(\{m_4,m_3\})$ are different parallel lines, and so are
   $\operatorname{aff}(\{m_2,m_3\})$ and $\operatorname{aff}(\{m_1,m_4\})$.
1. Let $a,b,c,d\in P$ form a parallelogram, and let $p\in P$. Then there are unique points $p_1,p_2,p_3,p_4\in P$ with $p_1=p$ such that
   $m_1,m_2,m_3,m_4$ are $a,b,c,d$.
:::

:::{prf:proof}
(1) The formula in {prf:ref}`prop-properties-of-centroids`(4) for the pairs $(p_1,p_2)$ and $(p_2,p_3)$ is
$m_2-m_1=\frac12(p_2-p_1)+\frac12(p_3-p_2)=\frac12(p_3-p_1)$. For the pairs $(p_4,p_1)$ and $(p_3,p_4)$ it is
$m_3-m_4=\frac12(p_3-p_4)+\frac12(p_4-p_1)=\frac12(p_3-p_1)$. Since the order of the two points of a pair is not relevant for the midpoint,
the pairs $(p_1,p_2)$ and $(p_1,p_4)$ give $m_4-m_1=\frac12(p_4-p_2)$, and the pairs $(p_3,p_2)$ and $(p_3,p_4)$ give
$m_3-m_2=\frac12(p_4-p_2)$.

(2) The number $4=2\cdot2$ is a unit. The three statements are {prf:ref}`prop-properties-of-centroids`(3) for the partitions of
$\{1,2,3,4\}$ into $\{1,2\}$ and $\{3,4\}$, into $\{2,3\}$ and $\{4,1\}$, and into $\{1,3\}$ and $\{2,4\}$.

(3) Let $u=\frac12(p_3-p_1)$ and $v=\frac12(p_4-p_2)$. By (1), $m_2-m_1=u$ and $m_3-m_1=(m_3-m_2)+(m_2-m_1)=u+v$. By
{prf:ref}`prop-affine-independence-and-dimension`(4) and {prf:ref}`prop-criteria-for-affine-independence`(1) the points $m_1,m_2,m_3$
are not collinear if and only if $u$ and $u+v$ are linearly independent, that is, if and only if $u$ and $v$ are. In this case the first two
lines have the direction $Ku$, so they are parallel, and they are different because $m_4-m_1=v$ is not in $Ku$. The other two have the
direction $Kv$, and they are different because $m_2-m_1=u$ is not in $Kv$.

(4) By {prf:ref}`prop-properties-of-centroids`(4) the points $a,b,c$ are the midpoints $m_1,m_2,m_3$ if and only if $p_2-a=a-p_1$,
$p_3-b=b-p_2$, and $p_4-c=c-p_3$. For $p_1=p$ these equations determine $p_2,p_3,p_4$, one after the other, and they give

$$
p_2-p=2(a-p),\qquad p_3-p=2(b-p)-2(a-p)=2(b-a),\qquad p_4-p=2(c-p)-2(b-a).
$$

The midpoint $m_4$ of $p_4$ and $p$ satisfies $m_4-p=\frac12(p_4-p)=(c-p)-(b-a)$. Since $b-a=c-d$, this is $d-p$, so $m_4=d$.
:::

The four points need not be in a plane. For four points of a three-dimensional space over a field whose characteristic is not $2$ that are
not coplanar the vectors $p_3-p_1$ and $p_4-p_2$ are linearly independent, so by (3) the midpoints are the vertices of a parallelogram that
is not degenerate. If $2$ is a unit and the four points themselves form a parallelogram, then its diagonals have the same midpoint, which is
the centroid in (2). In a vector space over a field of characteristic $2$ there are no midpoints, and the diagonals of the parallelogram
$p,\ p+u,\ p+u+v,\ p+v$ have the directions that are generated by $u+v$ and $v-u=u+v$. So they are parallel if $u$ and $v$ are linearly
independent.

% history

Archimedes proved that the centre of gravity of a triangle is on the line from a vertex to the midpoint of the opposite side, and concluded
that it is the intersection of two such lines
(On the equilibrium of planes, Book I, Propositions 13 and 14, pp. 198–201 of {cite}`Archimedes1897`). The pages are those of Heath's English
edition, which is in modern notation. In these propositions the triangle is a surface with a weight. In 1565 Commandino called the line from
the vertex of a pyramid to the centre of gravity of the base the axis of the pyramid. He showed that the axes of a pyramid with a triangular
base meet in its centre of gravity, and that this point divides the axis of every pyramid in the ratio $3:1$
(Propositions XVII and XXII, leaves 22 and 27–29 of {cite}`Commandino1565`). In 1844 Grassmann considered the point whose vector from an
arbitrary point is the $n$-th part of the sum of the vectors to $n$ given points. He remarked that it is usually called the point of mean
distance, and he observed that the vectors from it to the given points form a closed polygon
(Section 101, pp. 140–141 of {cite}`Grassmann1844`), as in {prf:ref}`prop-properties-of-centroids`(1). For a triangle in the Euclidean
plane the medians and the ratio $2:1$ are in Petrunin's book (Theorem 8.6, p. 60 of {cite}`Petrunin2025`), and the centroid of three points as an
affine combination is in a problem of Gallier's book (Problem 13, p. 54 of {cite}`Gallier1999`).

Ceva's theorem with its converse is older than the work from which it has its name. It is in the *Book of Perfection* of
al-Mu'taman ibn Hud, a king of Zaragoza who died in 1085. By the account of Hogendijk it is stated and proved there in the margin, as a
numbered proposition for points on the three sides, with two applications of the theorem of Menelaus. Hogendijk leaves open whether
al-Mu'taman found it himself or took it from another work (pp. 1570–1571 of {cite}`Hogendijk1995Spain`). Samet names him as the first who stated
and proved it (p. 435 of {cite}`Samet2021`). The Arabic text was not read for this page.

In 1678 Ceva considered lines from the vertices of a triangle through a point inside it. He attached weights to the vertices so that the
given point is their centre of gravity, and read the ratios on the sides from the weights (Book I, Proposition II, pp. 3–4 of {cite}`Ceva1678`).
In this way he found the ratio on one side as the product of ratios on the other two, and he added a second proof with the areas of
triangles, which he credited to Pietro Paolo Caravaggio the younger (Book I, Proposition X, pp. 15–16 of {cite}`Ceva1678`). The computation with
weights is close to the proof of {prf:ref}`prop-lines-through-the-vertices-of-a-simplex`. In 1827 Möbius obtained the points in which
the lines from the vertices of a triangle through a given point meet the sides from the barycentric expression of that point, and he
described a line through a vertex by an expression in which only the coefficient of this vertex varies
(Section 24(d), p. 28, and Section 44, pp. 51–52 of {cite}`Moebius1827`). For a triangle in the real plane these are one direction of
{prf:ref}`prop-lines-through-the-vertices-of-a-simplex`(2) and the points of the line in its item (1). For a point inside a simplex
of any dimension the points on the opposite faces are in Samet's article (Proposition 1, p. 439 of {cite}`Samet2021`). Möbius also computed the
common point of two lines from their barycentric expressions, and showed that the lines are parallel if and only if the sum of the
coefficients that he obtains is $0$ (Section 41, pp. 49–50 of {cite}`Moebius1827`). For three lines he found the equation between their
coefficients that holds if they have a common point (Section 42, p. 50 of {cite}`Moebius1827`). It says that a determinant is $0$.
The theorem with its converse and with the case of parallel lines is an exercise in Gallier's book, after an exercise on the determinant of
the equations of three lines (Problems 7 and 8, pp. 50–52 of {cite}`Gallier1999`). In Petrunin's book the equation for lines with a common
point is an exercise on Menelaus's theorem (Exercise 14.20, p. 120 of {cite}`Petrunin2025`).

The theorem on the midpoints of the sides of a quadrilateral is a corollary in Varignon's elements of mathematics, which were printed after
his death. The privilege for a bookseller in Paris is of 1731, and the edition that was read for this page appeared in Amsterdam in 1734. In
the proof each side of the inner quadrilateral is parallel to a diagonal
(Elemens de geometrie, Theorem XXIX, Corollary IV, pp. 62–63 of {cite}`Varignon1734`), as in
{prf:ref}`thm-midpoints-of-the-sides-of-a-quadrilateral`(1). It is an exercise in Petrunin's book
(Exercise 8.7, p. 60 of {cite}`Petrunin2025`). That book is cited here in its version on the arXiv, which has not been refereed, and
Gallier's book by the pages of the author's electronic version.

% formalisation-note

Mathlib has midpoints in `Mathlib/LinearAlgebra/AffineSpace/Midpoint.lean` (Yury Kudryashov), over rings in which $2$ is
invertible. Centroids of finite families are in `Mathlib/LinearAlgebra/AffineSpace/Centroid.lean` (Joseph Myers), and centroids
and medians of simplices in `Mathlib/LinearAlgebra/AffineSpace/Simplex/Centroid.lean` (Joseph Myers and Chu Zheng). Both are over
division rings, and most theorems on the medians are for characteristic $0$. There the centroid is defined for every finite set of indices,
also if its number of elements is $0$ in the division ring, and then the sum of the weights is not $1$. The file
`Mathlib/LinearAlgebra/AffineSpace/Ceva.lean` (Joseph Myers) has the points on lines through the vertices of an affinely
independent family and the equation of Ceva's theorem for lines with a common point. The converse, with the case of parallel lines, was not
found there. The version with distances is in `Mathlib/Analysis/Normed/Affine/Ceva.lean`, by the same author. Varignon's theorem
is in the form that the diagonals of the quadrilateral of the midpoints have the same midpoint. The file on midpoints also shows that this
point is the midpoint of the midpoints of the two diagonals of the given quadrilateral, and it has the formula for the difference of the
midpoints of two sides with a common vertex. A formula for the centroid relative to any point is in
`TauCeti/LinearAlgebra/AffineSpace/Centroid.lean` in Tau Ceti.
