(sec-b-spline-curves)=
# B-spline curves

A B-spline curve is a curve that consists of polynomial pieces and is described by a sequence of control points and a sequence of knots. A change of one control point changes only a few of the pieces, and the pieces fit together smoothly
without further conditions. Bézier curves are a special case, and every B-spline curve can be divided into Bézier curves.

This page contains:

- B-spline curves ({prf:ref}`def-b-spline-curve`) and their first properties ({prf:ref}`prop-b-spline-curve-geometry`);
- polar forms of polynomials ({prf:ref}`def-polar-form-of-a-polynomial` and {prf:ref}`thm-polar-form-of-a-polynomial`), and the control points as values of polar forms ({prf:ref}`thm-control-points-as-polar-values`);
- de Boor's algorithm ({prf:ref}`thm-de-boor-algorithm`), the curve at a knot of full multiplicity ({prf:ref}`prop-b-spline-curve-full-knots`), and the Bézier form of the segments
   ({prf:ref}`cor-bezier-form-of-b-spline-segments`);
- the variation diminishing property ({prf:ref}`cor-b-spline-curve-variation-diminishing`) and the elevation of the degree ({prf:ref}`prop-b-spline-degree-elevation`);
- curves with equally spaced knots: the distance to the control polygon ({prf:ref}`prop-uniform-control-polygon-distance`), subdivision ({prf:ref}`thm-uniform-subdivision`), and cubic curves
   ({prf:ref}`ex-uniform-cubic-b-spline-curves`).

**Conventions.** Let $d\ge1$ and $k\ge1$, and let $|\cdot|$ be the Euclidean norm on $\mathbb{R}^d$. The letter $t=(t_i)_{i\in\mathbb{Z}}$ denotes a knot sequence, and $N_{i,k}$ are its B-splines of degree $k$ ({prf:ref}`def-b-spline`). The space of the real
polynomials of degree at most $k$ is $\mathcal P_k$. A map $p\colon\mathbb{R}\to\mathbb{R}^d$ is called a polynomial map of degree at most $k$ if its coordinates belong to $\mathcal P_k$. We write $e_0=1,e_1,\dots,e_k$ for the elementary symmetric polynomials in $x_1,\dots,x_k$. In a list
of arguments $x^{\langle r\rangle}$ means that $x$ appears $r$ times.

(sec-b-spline-curves-definition)=
## Curves with control points and knots

:::{prf:definition} B-spline curve
:label: def-b-spline-curve

Let $(d_i)_{i\in\mathbb{Z}}$ be points of $\mathbb{R}^d$. The *B-spline curve* of degree $k$ with the knots $t_i$ and the *control points* $d_i$ is the map
$$
c\colon\mathbb{R}\to\mathbb{R}^d,\qquad c(x)=\sum_{i\in\mathbb{Z}}N_{i,k}(x)\,d_i .
$$
If $t_j<t_{j+1}$, the restriction of $c$ to $[t_j,t_{j+1})$ is called a *segment* of $c$. A B-spline curve *with the control points* $d_0,\dots,d_n$, where $n\ge k$, is the restriction of $c$ to an interval $[t_k,t_{n+1}]$ with $t_k<t_{k+1}$ and $t_n<t_{n+1}$. Its value at $t_{n+1}$ is
understood as the limit of $c$ from the left. The curve $c$ is *closed* if there are $m\ge1$ and $T>0$ with $t_{i+m}=t_i+T$ and $d_{i+m}=d_i$ for all $i$.
:::

On $[t_k,t_{n+1})$ the curve depends only on $d_0,\dots,d_n$, by {prf:ref}`prop-b-spline-support`. For a closed curve $N_{i+m,k}(x+T)=N_{i,k}(x)$, so $c(x+T)=c(x)$ for all $x$. By {prf:ref}`ex-bernstein-polynomials-as-b-splines` the B-spline curve on $[0,1]$ with the knots
$t_0=\dots=t_k=0$ and $t_{k+1}=\dots=t_{2k+1}=1$ is the Bézier curve with the same control points.

:::{prf:proposition} Local control, convex hull, and smoothness
:label: prop-b-spline-curve-geometry

Let $c$ be the B-spline curve with the control points $d_i$.

1. If the point $d_i$ is replaced by another one, then $c$ changes only on $[t_i,t_{i+k+1})$.
1. For $t_j\le x<t_{j+1}$ the point $c(x)$ belongs to the convex hull of the $k+1$ points $d_{j-k},\dots,d_j$.
1. If $\varphi\colon\mathbb{R}^d\to\mathbb{R}^e$ is an affine map, then $\varphi\circ c$ is the B-spline curve with the same knots and the control points $\varphi(d_i)$.
1. If $z\in\mathbb{R}$ appears exactly $m$ times among the knots, with $1\le m\le k$, then $c$ is $k-m$ times continuously differentiable near $z$.
:::

:::{prf:proof}
Part (1) follows from {prf:ref}`prop-b-spline-support`(2). By the same proposition only $N_{j-k,k},\dots,N_{j,k}$ can be different from $0$ on $[t_j,t_{j+1})$, and all B-splines are at least $0$. Their sum is $1$ ({prf:ref}`cor-b-spline-partition-of-unity`). So $c(x)$ is a convex combination of
$d_{j-k},\dots,d_j$, and (2) and (3) follow from {prf:ref}`thm-convex-hull-combinations` and {prf:ref}`prop-affine-combinations-and-affine-maps`(5). (4) Near $z$ only finitely many $N_{i,k}$ are not $0$. If $z$ is one of the knots of $N_{i,k}$, it appears at most $m$ times among them, and
$N_{i,k}$ is $k-m$ times continuously differentiable near $z$ by {prf:ref}`cor-b-spline-smoothness`(2). Otherwise $N_{i,k}$ is a polynomial near $z$.
:::

(sec-polar-forms-of-curves)=
## Polar forms

:::{prf:definition} Polar form
:label: def-polar-form-of-a-polynomial

Let $p\colon\mathbb{R}\to\mathbb{R}^d$ be a polynomial map of degree at most $k$. A *polar form* or *blossom* of $p$ of degree $k$ is a map $F\colon\mathbb{R}^k\to\mathbb{R}^d$ that is symmetric in its $k$ variables, is affine in each variable if the other ones are fixed, and
satisfies $F(x,\dots,x)=p(x)$ for all $x\in\mathbb{R}$.
:::

:::{prf:theorem} Existence and uniqueness of the polar form
:label: thm-polar-form-of-a-polynomial

Let $p\colon\mathbb{R}\to\mathbb{R}^d$ be a polynomial map of degree at most $k$.

1. The map $p$ has exactly one polar form $F$ of degree $k$. If $p(x)=\sum_{j=0}^k\binom kjx^ja_j$ with $a_0,\dots,a_k\in\mathbb{R}^d$, then
   $$
   F(x_1,\dots,x_k)=\sum_{j=0}^ke_j(x_1,\dots,x_k)\,a_j .
   $$
1. For $x\ne y$ we have $p'(x)=\dfrac k{y-x}\,\bigl(F(x^{\langle k-1\rangle},y)-F(x^{\langle k\rangle})\bigr)$.
1. The polar form of $p$ of degree $k+1$ is
   $$
   G(x_1,\dots,x_{k+1})=\frac1{k+1}\sum_{r=1}^{k+1}F(x_1,\dots,x_{r-1},x_{r+1},\dots,x_{k+1}).
   $$
:::

:::{prf:proof}
(1) The polynomials $e_j$ are symmetric and affine in each variable, and $e_j(x,\dots,x)=\binom kjx^j$. So the given map is a polar form. Let $F$ be any polar form. By induction on the number of variables a map that is affine in each variable has the form $\sum_S\bigl(\prod_{r\in S}x_r\bigr)a_S$, where $S$ runs
over the subsets of $\{1,\dots,k\}$, and the coefficients $a_S\in\mathbb{R}^d$ are determined by the map. Since $F$ is symmetric, $a_S$ depends only on the number $j$ of the elements of $S$. So $F=\sum_je_ja_j$, and $p(x)=\sum_j\binom kjx^ja_j$ determines the coefficients $a_j$.

(2) Since $F$ is affine in the last variable, the difference on the right-hand side is $(y-x)$ times the partial derivative of $F$ with respect to the last variable at $(x,\dots,x)$. By symmetry all $k$ partial derivatives of $F$ at this point are equal, and their sum is $p'(x)$ by the chain rule. (3) The map $G$ is
symmetric and affine in each variable, and $G(x,\dots,x)=p(x)$. So the claim follows from (1), for the degree $k+1$.
:::

:::{prf:theorem} Control points as values of the polar form
:label: thm-control-points-as-polar-values

1. If $p$ is a polynomial map of degree at most $k$ with the polar form $F$, then for all $x\in\mathbb{R}$
   $$
   p(x)=\sum_{i\in\mathbb{Z}}N_{i,k}(x)\,F(t_{i+1},\dots,t_{i+k}).
   $$
1. Let $c$ be the B-spline curve with the control points $d_i$, let $t_j<t_{j+1}$, and let $F_j$ be the polar form of the polynomial map that is equal to $c$ on $[t_j,t_{j+1})$. Then
   $$
   d_i=F_j(t_{i+1},\dots,t_{i+k})\qquad(j-k\le i\le j).
   $$
1. Let $p$ be as in (1), and let $u<v$. The control points of $p$ as a Bézier curve of degree $k$ over $[u,v]$ are $F(u^{\langle k-i\rangle},v^{\langle i\rangle})$ for $0\le i\le k$.
:::

:::{prf:proof}
(1) We compare the coefficients of $y^{k-j}$ in Marsden's identity ({prf:ref}`thm-marsden-identity`) and get
$$
\binom kjx^j=\sum_{i\in\mathbb{Z}}e_j(t_{i+1},\dots,t_{i+k})\,N_{i,k}(x)\qquad(0\le j\le k).
$$
So the claim follows from {prf:ref}`thm-polar-form-of-a-polynomial`(1). (2) By (1) $\sum_iN_{i,k}(x)\,d_i=\sum_iN_{i,k}(x)\,F_j(t_{i+1},\dots,t_{i+k})$ for $t_j\le x<t_{j+1}$. Only the terms with $j-k\le i\le j$ contribute, and their coefficients are unique ({prf:ref}`cor-b-spline-smoothness`(1)).
(3) Let $\tilde p(x)=p(u+x(v-u))$. Its polar form is $F(u+x_1(v-u),\dots,u+x_k(v-u))$. We apply (1) to $\tilde p$ and to the knots $t_0=\dots=t_k=0$ and $t_{k+1}=\dots=t_{2k+1}=1$. For $0\le x<1$ the B-splines $N_{0,k},\dots,N_{k,k}$ are the polynomials $B_{0,k},\dots,B_{k,k}$ ({prf:ref}`ex-bernstein-polynomials-as-b-splines`), and
$t_{i+1},\dots,t_{i+k}$ are $k-i$ zeros and $i$ ones. So the points $F(u^{\langle k-i\rangle},v^{\langle i\rangle})$ are the control points, which are unique ({prf:ref}`thm-bernstein-basis`).
:::

:::{prf:theorem} De Boor's algorithm
:label: thm-de-boor-algorithm

Let $c$ be the B-spline curve with the control points $d_i$, and let $t_j\le x<t_{j+1}$. Let $d_i^0=d_i$ for $j-k\le i\le j$, and for $1\le r\le k$ and $j-k+r\le i\le j$ let
$$
d_i^r=(1-\alpha_i^r)\,d_{i-1}^{r-1}+\alpha_i^r\,d_i^{r-1},\qquad\alpha_i^r=\frac{x-t_i}{t_{i+k+1-r}-t_i}.
$$
Then $0\le\alpha_i^r\le1$, and $d_i^r=F_j(t_{i+1},\dots,t_{i+k-r},x^{\langle r\rangle})$ with the polar form $F_j$ of {prf:ref}`thm-control-points-as-polar-values`(2). In particular, $c(x)=d_j^k$.
:::

:::{prf:proof}
For the given indices $t_i\le t_j\le x<t_{j+1}\le t_{i+k+1-r}$, so $\alpha_i^r$ is defined and lies in $[0,1]$. The formula for $d_i^r$ holds for $r=0$ by {prf:ref}`thm-control-points-as-polar-values`(2). Let it hold for $r-1$. Then
$$
\begin{aligned}
d_{i-1}^{r-1}&=F_j(t_i,t_{i+1},\dots,t_{i+k-r},x^{\langle r-1\rangle}),\\
d_i^{r-1}&=F_j(t_{i+1},\dots,t_{i+k-r},t_{i+k+1-r},x^{\langle r-1\rangle}).
\end{aligned}
$$
The arguments differ only in $t_i$ and $t_{i+k+1-r}$, and $x=(1-\alpha_i^r)\,t_i+\alpha_i^r\,t_{i+k+1-r}$. Since $F_j$ is symmetric and affine in each variable, the formula for $d_i^r$ follows. For $r=k$ and $i=j$ it is $d_j^k=F_j(x,\dots,x)=c(x)$.
:::

For the knots $t_0=\dots=t_k=0$ and $t_{k+1}=\dots=t_{2k+1}=1$ and $j=k$ all numbers $\alpha_i^r$ are equal to $x$, and this is de Casteljau's algorithm ({prf:ref}`thm-de-casteljau-algorithm`).

(sec-bezier-segments)=
## Knots of full multiplicity and Bézier segments

:::{prf:proposition} Knots of full multiplicity
:label: prop-b-spline-curve-full-knots

Let $c$ be the B-spline curve with the control points $d_i$, and let $t_{i+1}=\dots=t_{i+k}=z$.

1. If $z<t_{i+k+1}$, then $c(z)=d_i$, and the derivative of $c$ from the right at $z$ is $\dfrac k{t_{i+k+1}-z}\,(d_{i+1}-d_i)$.
1. If $t_i<z$, then $c(x)\to d_i$ and $c'(x)\to\dfrac k{z-t_i}\,(d_i-d_{i-1})$ as $x\to z$ from the left.
:::

:::{prf:proof}
(1) Let $j=i+k$, so that $t_j=z<t_{j+1}$. By {prf:ref}`thm-control-points-as-polar-values`(2) $d_i=F_j(z^{\langle k\rangle})$ and $d_{i+1}=F_j(z^{\langle k-1\rangle},t_{i+k+1})$. So the claim follows from {prf:ref}`thm-polar-form-of-a-polynomial`(2) with $x=z$ and $y=t_{i+k+1}$. (2) Here we use the segment on
$[t_i,t_{i+1})$, that is, $j=i$. We have $d_i=F_i(z^{\langle k\rangle})$ and $d_{i-1}=F_i(t_i,z^{\langle k-1\rangle})$, and the claim follows in the same way with $y=t_i$.
:::

So a B-spline curve with the control points $d_0,\dots,d_n$ on $[t_k,t_{n+1}]$, for which $t_1=\dots=t_k$ and $t_{n+1}=\dots=t_{n+k}$, begins at $d_0$ and ends at $d_n$, and its tangents there are the first and the last edge of the control polygon, if these points are different.

:::{prf:corollary} Bézier form of the segments
:label: cor-bezier-form-of-b-spline-segments

Let $c$ be the B-spline curve with the control points $d_i$, let $t_j<t_{j+1}$, and let $u=t_j$ and $v=t_{j+1}$.

1. The segment of $c$ on $[u,v)$ is the Bézier curve over $[u,v]$ with the control points $F_j(u^{\langle k-i\rangle},v^{\langle i\rangle})$ for $0\le i\le k$, where $F_j$ is as in {prf:ref}`thm-control-points-as-polar-values`(2).
1. If $t_{j-k+1}=u$ and $t_{j+k}=v$, these are the points $d_{j-k},\dots,d_j$.
1. In the general case one obtains the situation of (2) from the given knots and control points, without a change of $c$, if $u$ and $v$ are inserted as knots by {prf:ref}`thm-knot-insertion` until each of them appears at least $k$ times. The control points after the insertion of a knot are points on the segments
   $[d_{i-1},d_i]$ that join neighbouring control points before the insertion.
:::

:::{prf:proof}
Part (1) is {prf:ref}`thm-control-points-as-polar-values`(3) for the segment. (2) Let $0\le i\le k$. The knots $t_{j-k+i+1},\dots,t_{j+i}$ are $k-i$ times $u$ and $i$ times $v$. So $d_{j-k+i}=F_j(u^{\langle k-i\rangle},v^{\langle i\rangle})$ by {prf:ref}`thm-control-points-as-polar-values`(2). Part (3) follows from
{prf:ref}`thm-knot-insertion`, applied to the coordinates of $c$, because the numbers $\omega_i$ in that theorem lie in $[0,1]$.
:::

:::{prf:corollary} Variation diminishing property
:label: cor-b-spline-curve-variation-diminishing

Let $c$ be the B-spline curve with the control points $d_i$, and let $\ell\colon\mathbb{R}^d\to\mathbb{R}$ be an affine function. Then $S^-(\ell\circ c)\le S^-\bigl((\ell(d_i))_{i\in\mathbb{Z}}\bigr)$. For a curve with the control points $d_0,\dots,d_n$ on $[t_k,t_{n+1}]$ we have
$S^-(\ell\circ c)\le S^-(\ell(d_0),\dots,\ell(d_n))$.
:::

:::{prf:proof}
By {prf:ref}`prop-b-spline-curve-geometry`(3) $\ell\circ c=\sum_i\ell(d_i)N_{i,k}$, so the first claim is {prf:ref}`thm-spline-sign-changes`. For the second one we replace $\ell(d_i)$ by $0$ for $i<0$ and for $i>n$. This does not change the function on $[t_k,t_{n+1})$, and the value at $t_{n+1}$ is a limit
from the left.
:::

So a hyperplane is crossed by the curve at most as often as by the control polygon.

:::{prf:proposition} Degree elevation
:label: prop-b-spline-degree-elevation

Let $c$ be a B-spline curve of degree $k$ with the knot sequence $t$ in which no knot appears more than $k$ times. Let $\hat t$ be the knot sequence in which every knot of $t$ appears once more than in $t$, and let $\hat N_{i,k+1}$ be the B-splines of degree $k+1$ for $\hat t$. There are unique points $\hat d_i$ with
$c=\sum_i\hat N_{i,k+1}\,\hat d_i$. If $\hat t_j<\hat t_{j+1}$, if $F$ is the polar form of degree $k$ of the polynomial map that is equal to $c$ on $[\hat t_j,\hat t_{j+1})$, and if $j-k-1\le i\le j$, then
$$
\hat d_i=\frac1{k+1}\sum_{r=1}^{k+1}F(\hat t_{i+1},\dots,\hat t_{i+r-1},\hat t_{i+r+1},\dots,\hat t_{i+k+1}).
$$
:::

:::{prf:proof}
Let $z$ be a knot that appears $m$ times in $t$. Near $z$ the curve $c$ is $k-m=(k+1)-(m+1)$ times continuously differentiable ({prf:ref}`prop-b-spline-curve-geometry`(4)). So on an interval $[\hat t_l,\hat t_{n+1}]$ with $\hat t_l<\hat t_{l+1}$, $\hat t_n<\hat t_{n+1}$, and $n\ge l$ the coordinates of $c$ are splines of degree
$k+1$ with the inner knots of $\hat t$ and their multiplicities, which are at most $k+1$. By {prf:ref}`thm-curry-schoenberg` for the degree $k+1$ they are on $[\hat t_l,\hat t_{n+1})$ unique linear combinations of $\hat N_{l-k-1,k+1},\dots,\hat N_{n,k+1}$. If the interval becomes larger, the coefficients do not change, because they
are determined on each interval $[\hat t_j,\hat t_{j+1})$ ({prf:ref}`cor-b-spline-smoothness`(1)). So the points $\hat d_i$ exist and are unique. The formula is {prf:ref}`thm-control-points-as-polar-values`(2) for the degree $k+1$, with the polar form of {prf:ref}`thm-polar-form-of-a-polynomial`(3).
:::

(sec-uniform-b-spline-curves)=
## Equally spaced knots

:::{prf:proposition} Distance to the control polygon
:label: prop-uniform-control-polygon-distance

Let $h>0$ and $t_i=hi$ for all $i$, and let $\tau_i=h\bigl(i+\frac{k+1}2\bigr)$. Let $c$ be the B-spline curve with the control points $d_i$, let $P\colon\mathbb{R}\to\mathbb{R}^d$ be the continuous map with $P(\tau_i)=d_i$ that is affine on each interval $[\tau_{i-1},\tau_i]$, and let
$M=\sup_i|d_{i+1}-2d_i+d_{i-1}|<\infty$. Then
$$
|c(x)-P(x)|\le\frac{k+1}{24}\,M\qquad(x\in\mathbb{R}).
$$
:::

:::{prf:proof}
We may assume $h=1$. The number $\tau_i$ is the mean of $t_{i+1},\dots,t_{i+k}$, so $\sum_i\tau_iN_{i,k}(x)=x$ by {prf:ref}`cor-b-spline-partition-of-unity`. For $k=1$ we have $\tau_i=t_{i+1}$ and $c(\tau_i)=d_i$, and $c$ is affine between the knots, so $c=P$. Let $k\ge2$. Then
$$
\sum_{r=1}^kt_{i+r}^2=k\tau_i^2+\sum_{r=1}^k\Bigl(r-\frac{k+1}2\Bigr)^2=k\tau_i^2+\frac{k(k^2-1)}{12}
$$
and hence
$$
e_2(t_{i+1},\dots,t_{i+k})=\frac12\Bigl(k^2\tau_i^2-\sum_{r=1}^kt_{i+r}^2\Bigr)=\binom k2\Bigl(\tau_i^2-\frac{k+1}{12}\Bigr).
$$
The polar form of $x^2$ is $\binom k2^{-1}e_2$. So $\sum_i\tau_i^2N_{i,k}(x)=x^2+\frac{k+1}{12}$ by {prf:ref}`thm-control-points-as-polar-values`(1).

Let $e\in\mathbb{R}^d$ with $|e|=1$, and let $g(x)=\langle e,P(x)\rangle$. Let $Q\colon\mathbb{R}\to\mathbb{R}$ be the continuous function with $Q(\tau_i)=\frac12M\tau_i^2$ that is affine between these points. The second differences of its values are $M$. So the functions $H=Q+g$ and $H=Q-g$ are convex, and
$\sum_iN_{i,k}(x)H(\tau_i)\ge H(x)$ by Jensen's inequality ({prf:ref}`thm-jensen-ordered-field`). This gives
$$
\begin{aligned}
|\langle e,c(x)-P(x)\rangle|&\le\sum_iN_{i,k}(x)\,Q(\tau_i)-Q(x)\\
&\le\frac M2\Bigl(x^2+\frac{k+1}{12}\Bigr)-\frac M2\,x^2=\frac{k+1}{24}\,M,
\end{aligned}
$$
since $Q(x)\ge\frac12Mx^2$. The claim follows because $e$ is arbitrary.
:::

:::{prf:theorem} Subdivision for equally spaced knots
:label: thm-uniform-subdivision

Let $h>0$, and let $c$ be the B-spline curve with the knots $t_i=hi$ and the control points $d_i$.

1. The curve $c$ is also the B-spline curve with the knots $\frac h2i$ and the control points
   $$
   d'_l=2^{-k}\sum_{i\in\mathbb{Z}}\binom{k+1}{l-2i}\,d_i\qquad(l\in\mathbb{Z}),
   $$
   where $\binom{k+1}r=0$ if $r<0$ or $r>k+1$.
1. Let $q_{2i}^0=q_{2i+1}^0=d_i$ and $q_l^r=\frac12(q_{l-1}^{r-1}+q_l^{r-1})$ for $1\le r\le k$. Then $d'_l=q_l^k$.
1. Let $k\ge2$, and let $M=\sup_i|d_{i+1}-2d_i+d_{i-1}|<\infty$. Then $|d'_{l+1}-2d'_l+d'_{l-1}|\le\frac M4$ for all $l$. If the step from $(d_i)$ to $(d'_l)$ is repeated $m$ times, and if $P_m$ is the map $P$ of {prf:ref}`prop-uniform-control-polygon-distance` for the control points that result and the knots $2^{-m}hi$, then
   $$
   |c(x)-P_m(x)|\le\frac{k+1}{24}\,4^{-m}\,M\qquad(x\in\mathbb{R}).
   $$
:::

:::{prf:proof}
(1) Let $M_k$ be the B-spline with the knots $0,1,\dots,k+1$ of {prf:ref}`ex-cardinal-b-splines`, also for $k=0$. We show that
$$
M_k(x)=2^{-k}\sum_{r=0}^{k+1}\binom{k+1}r\,M_k(2x-r).
$$
For $k=0$ this is clear. Let the formula hold for $k-1$. By the integral formula of that example
$$
\begin{aligned}
M_k(x)&=\int_{x-1}^xM_{k-1}(u)\,du=2^{1-k}\sum_{r=0}^k\binom kr\int_{x-1}^xM_{k-1}(2u-r)\,du\\
&=2^{-k}\sum_{r=0}^k\binom kr\int_{2x-r-2}^{2x-r}M_{k-1}(v)\,dv\\
&=2^{-k}\sum_{r=0}^k\binom kr\bigl(M_k(2x-r)+M_k(2x-r-1)\bigr),
\end{aligned}
$$
and the formula for $k$ follows from $\binom kr+\binom k{r-1}=\binom{k+1}r$. The B-splines for the knots $hi$ and $\frac h2i$ are $M_k(\frac xh-i)$ and $M_k(\frac{2x}h-i)$. So
$$
c(x)=\sum_iM_k\bigl(\tfrac xh-i\bigr)\,d_i=2^{-k}\sum_i\sum_{r=0}^{k+1}\binom{k+1}r\,M_k\bigl(\tfrac{2x}h-2i-r\bigr)\,d_i,
$$
and we collect the terms with $2i+r=l$.

(2) By induction on $r$ we get $q_l^r=2^{-r}\sum_i\binom{r+1}{l-2i}d_i$: for $r=0$ only the index $i$ with $l-2i\in\{0,1\}$ contributes, and the step is the same identity for the binomial coefficients.

(3) We have $(1-X)^2(1+X)^{k+1}=(1+X)^{k-1}(1-X^2)^2$. So the coefficients satisfy
$$
\binom{k+1}r-2\binom{k+1}{r-1}+\binom{k+1}{r-2}=\binom{k-1}r-2\binom{k-1}{r-2}+\binom{k-1}{r-4},
$$
and with $r=l-2i$ we get
$$
d'_l-2d'_{l-1}+d'_{l-2}=2^{-k}\sum_{i\in\mathbb{Z}}\binom{k-1}{l-2i}\,(d_i-2d_{i-1}+d_{i-2}).
$$
Since $k\ge2$, the sum of the numbers $\binom{k-1}r$ over all even $r$, or over all odd $r$, is $2^{k-2}$. So the norm of the right-hand side is at most $2^{-k}\,2^{k-2}M=\frac M4$. The last claim follows from (1) and {prf:ref}`prop-uniform-control-polygon-distance`.
:::

For $k=2$ the new points are $d'_{2i}=\frac34d_{i-1}+\frac14d_i$ and $d'_{2i+1}=\frac14d_{i-1}+\frac34d_i$. They divide every edge $[d_{i-1},d_i]$ of the polygon in the ratios $1:3$ and $3:1$. So the corners of the polygon are cut off. This is *Chaikin's algorithm*, and by (3) its polygons converge to the quadratic B-spline curve. For
$k=3$ we get $d'_{2i}=\frac18(d_{i-2}+6d_{i-1}+d_i)$ and $d'_{2i+1}=\frac12(d_{i-1}+d_i)$.

:::{prf:example} Cubic curves with the integers as knots
:label: ex-uniform-cubic-b-spline-curves

Let $k=3$ and $t_i=i$ for all $i$. On $[j,j+1)$ the curve depends on the points $q_r=d_{j-3+r}$ with $0\le r\le3$. We have $q_0=F_j(j-2,j-1,j)$, $q_1=F_j(j-1,j,j+1)$, $q_2=F_j(j,j+1,j+2)$, and $q_3=F_j(j+1,j+2,j+3)$. Since $F_j$ is affine in each variable, the control points of the segment as a Bézier curve are
$$
\begin{aligned}
F_j(j,j,j)&=\tfrac16(q_0+4q_1+q_2),\\
F_j(j,j,j+1)&=\tfrac13(2q_1+q_2),\\
F_j(j,j+1,j+1)&=\tfrac13(q_1+2q_2),\\
F_j(j+1,j+1,j+1)&=\tfrac16(q_1+4q_2+q_3).
\end{aligned}
$$
For example, $F_j(j,j,j+1)$ is the value at $\frac13$ of the affine map $[0,1]\to\mathbb{R}^d$ from $F_j(j-1,j,j+1)$ to $F_j(j+2,j,j+1)$, and $F_j(j,j,j)$ is the midpoint of $F_j(j-1,j,j)=\frac13(q_0+2q_1)$ and $F_j(j+1,j,j)$. In terms of $s=x-j$ this means
$$
c(j+s)=\tfrac16\bigl((1-s)^3q_0+(3s^3-6s^2+4)\,q_1+(-3s^3+3s^2+3s+1)\,q_2+s^3q_3\bigr).
$$

Let points $p_0,\dots,p_{m-1}$ with $m\ge1$ be given, and let $p_{i+m}=p_i$ for all $i\in\mathbb{Z}$. There is exactly one closed curve of this kind, with $d_{i+m}=d_i$, that satisfies $c(i)=p_i$ for all $i$. Indeed, the conditions are
$$
d_{i-3}+4d_{i-2}+d_{i-1}=6p_i\qquad(0\le i<m)
$$
with indices modulo $m$, and the matrix of this system of $m$ equations for $m$ points is strictly diagonally dominant for $m\ge3$ ({prf:ref}`thm-strictly-diagonally-dominant-matrices`(1)). For $m=2$ its diagonal entries are $4$ and the others $2$, and for $m=1$ it is the number $6$.

Let $d=2$ and $m=4$, and let the control points be $(1,0)$, $(0,1)$, $(-1,0)$, $(0,-1)$ in turn. The two neighbours of each point have the sum $0$. So $c(j)=\frac23d_{j-2}$ and
$$
c\bigl(j+\tfrac12\bigr)=\tfrac1{48}(d_{j-3}+23d_{j-2}+23d_{j-1}+d_j)=\tfrac{11}{24}(d_{j-2}+d_{j-1}).
$$
These points have the distances $\frac23=0.666\ldots$ and $\frac{11}{24}\sqrt2=0.648\ldots$ from the origin. So the closed curve is close to a circle about the origin, but it does not lie on one.
:::

% history

B-splines became popular after their recurrence was found, according to Buss, who names de Boor, Cox, and Mansfield (p. 200 of {cite}`Buss2003`; {cite}`deBoor1972`; {cite}`Cox1972`). Buss and Agoston present B-spline curves with a view to computer graphics
(Chapter VIII of {cite}`Buss2003`; Section 11.5 of {cite}`Agoston2005`).

The word “blossom” for the polar form was introduced by Ramshaw in a paper of 1988, according to Agoston (p. 420 of {cite}`Agoston2005`; {cite}`Ramshaw1988`). For the computation of the polar form by de Casteljau's algorithm Agoston refers to a later paper of Ramshaw (p. 469 of {cite}`Agoston2005`; {cite}`Ramshaw1989`). Buss writes that the use of blossoms by Seidel is based on the work of de Casteljau and of Ramshaw (pp. 220–221 of {cite}`Buss2003`). Buss proves that the control points are values of the
blossom with the help of de Boor's algorithm (Theorem VIII.6 of {cite}`Buss2003`); here it is deduced from Marsden's identity, and the algorithm follows from it.

Agoston states the variation diminishing property with a reference to a paper of Lane and Riesenfeld (p. 430 of {cite}`Agoston2005`; {cite}`LaneRiesenfeld1983`). De Boor proves it by the insertion of knots (Section 13 of {cite}`deBoor1993`).

The algorithm that cuts off the corners of a polygon was proposed by Chaikin, and Riesenfeld observed that the limit curves are quadratic B-spline curves, according to Agoston (pp. 464–465 of {cite}`Agoston2005`; {cite}`Chaikin1974`). De Boor describes the subdivision by repeated averages for every degree
(Algorithm 12 of {cite}`deBoor1993`).

For general knots de Boor bounds the distance between a spline and its control polygon by the supremum of the second derivative times the square of the largest distance of two neighbouring knots, with a constant that he does not specify (Section 11, Corollary (11.2) of {cite}`deBoor1993`). A
draft of a book by Lyche and Mørken has a similar estimate (Theorem 9.18 of {cite}`LycheMorken2026`).

% formalisation-note

B-spline curves, polar forms of polynomials of one variable, and de Boor's algorithm were not found in Mathlib or in the Tau Ceti library at the commits used here. So this page has no formalisation links.
