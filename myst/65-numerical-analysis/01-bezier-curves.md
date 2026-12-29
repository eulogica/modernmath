(sec-bezier-curves)=
# Bézier curves

A Bézier curve is a polynomial curve that is described by a finite sequence of points, its control points. The curve starts at the first point and ends at the last one, and in between it follows the polygon through the points roughly. The
points of the curve are found by repeated linear interpolation, and the same computation divides the curve into two curves of the same kind.

This page contains:

- Bézier curves and their control polygons ({prf:ref}`def-bezier-curve`), and the Bernstein basis of the polynomials ({prf:ref}`prop-bernstein-basis-identities` and {prf:ref}`thm-bernstein-basis`);
- end points, convex hull, affine invariance ({prf:ref}`prop-bezier-curve-geometry`), and derivatives ({prf:ref}`thm-bezier-curve-derivatives`);
- de Casteljau's algorithm ({prf:ref}`thm-de-casteljau-algorithm`), subdivision ({prf:ref}`thm-bezier-subdivision`), the joining of curves ({prf:ref}`prop-joining-bezier-curves`), and the elevation of the degree
   ({prf:ref}`thm-bezier-degree-elevation`);
- the distance between a curve and its control polygon ({prf:ref}`thm-control-polygon-distance`) and the convergence of control polygons ({prf:ref}`cor-control-polygon-convergence`);
- Descartes' rule of signs ({prf:ref}`lem-descartes-rule-of-signs`), the variation diminishing property ({prf:ref}`thm-bezier-variation-diminishing`), and curves with convex control polygons
   ({prf:ref}`cor-convex-control-polygon`);
- cubic curves with cusps, loops, and inflection points ({prf:ref}`ex-cubic-bezier-curves`).

**Conventions.** Let $d\ge1$, and let $|\cdot|$ be the Euclidean norm on $\mathbb{R}^d$. The space of the real polynomials of degree at most $n$ is $\mathcal P_n$. For $n\ge0$ and $0\le i\le n$ let
$$
B_{i,n}(t)=\binom nit^i(1-t)^{n-i},
$$
and let $B_{i,n}=0$ if $i<0$ or $i>n$. For $n\ge1$ this is the polynomial $b_{n,i}$ of {prf:ref}`def-bernstein-polynomials`. For a sequence $b_0,\dots,b_n$ in $\mathbb{R}^d$ let $\Delta^0b_i=b_i$ and
$\Delta^rb_i=\Delta^{r-1}b_{i+1}-\Delta^{r-1}b_i$ for $1\le r\le n$ and $0\le i\le n-r$. For a function $s\colon X\to\mathbb{R}$ and for numbers $c_0,\dots,c_n$, the numbers of sign changes $S^-(s)$ and $S^-(c_0,\dots,c_n)$ are as in {prf:ref}`def-number-of-sign-changes`.

(sec-bernstein-basis)=
## Control points and the Bernstein basis

:::{prf:definition} Bézier curve
:label: def-bezier-curve

Let $n\ge0$ and $b_0,\dots,b_n\in\mathbb{R}^d$. The *Bézier curve* of degree $n$ with the *control points* $b_0,\dots,b_n$ is the map
$$
b\colon[0,1]\to\mathbb{R}^d,\qquad b(t)=\sum_{i=0}^nB_{i,n}(t)\,b_i .
$$
The *control polygon*, for $n\ge1$, is the continuous map $P\colon[0,1]\to\mathbb{R}^d$ with $P(\frac in)=b_i$ for $0\le i\le n$ that is affine on each interval $[\frac{i-1}n,\frac in]$.
:::

The formula defines $b(t)$ for all $t\in\mathbb{R}$. If $f$ is a function on $[0,1]$ with $f(\frac in)=b_i$, for example $f=P$, then $b$ is the Bernstein polynomial $B_nf$, for each coordinate. For numbers $u<v$ the curve $x\mapsto b(\frac{x-u}{v-u})$ on $[u,v]$ is called the Bézier
curve with the same control points *over the interval* $[u,v]$.

:::{prf:proposition} Identities for the Bernstein basis
:label: prop-bernstein-basis-identities

Let $n\ge0$ and $0\le i\le n$.

1. $B_{i,n}(1-t)=B_{n-i,n}(t)$.
1. If $n\ge1$, then $B_{i,n}(t)=(1-t)\,B_{i,n-1}(t)+t\,B_{i-1,n-1}(t)$.
1. $(1-t)\,B_{i,n}(t)=\dfrac{n+1-i}{n+1}\,B_{i,n+1}(t)$ and $t\,B_{i,n}(t)=\dfrac{i+1}{n+1}\,B_{i+1,n+1}(t)$.
:::

:::{prf:proof}
Part (1) is clear, and (2) follows from $\binom ni=\binom{n-1}i+\binom{n-1}{i-1}$. Part (3) follows from
$$
\frac{n+1-i}{n+1}\binom{n+1}i=\binom ni=\frac{i+1}{n+1}\binom{n+1}{i+1}
$$
if we multiply by the powers of $t$ and $1-t$.
:::

:::{prf:theorem} Bernstein basis
:label: thm-bernstein-basis

Let $n\ge0$. The polynomials $B_{0,n},\dots,B_{n,n}$ are a basis of $\mathcal P_n$. For $0\le j\le n$ and $0\le i\le n$
$$
t^j=\sum_{i=j}^n\frac{\binom ij}{\binom nj}\,B_{i,n}(t),\qquad B_{i,n}(t)=\sum_{j=i}^n(-1)^{j-i}\binom nj\binom ji\,t^j .
$$
:::

:::{prf:proof}
By the binomial theorem
$$
t^j=t^j\bigl(t+(1-t)\bigr)^{n-j}=\sum_{i=j}^n\binom{n-j}{i-j}t^i(1-t)^{n-i},
$$
and $\binom{n-j}{i-j}\binom nj=\binom ni\binom ij$. This is the first formula. So the $n+1$ polynomials $B_{i,n}$ generate the space $\mathcal P_n$ of dimension $n+1$, and they are a basis. We expand $(1-t)^{n-i}$ and use $\binom ni\binom{n-i}{j-i}=\binom nj\binom ji$ to get the second formula.
:::

So every map $\mathbb{R}\to\mathbb{R}^d$ whose coordinates are polynomials of degree at most $n$ is on $[0,1]$ a Bézier curve of degree $n$, and its control points are unique.

:::{prf:proposition} First properties of Bézier curves
:label: prop-bezier-curve-geometry

Let $b$ be the Bézier curve with the control points $b_0,\dots,b_n$.

1. $b(0)=b_0$ and $b(1)=b_n$.
1. For $0\le t\le1$ the point $b(t)$ belongs to the convex hull of $b_0,\dots,b_n$.
1. If $\varphi\colon\mathbb{R}^d\to\mathbb{R}^e$ is an affine map, then $\varphi\circ b$ is the Bézier curve with the control points $\varphi(b_0),\dots,\varphi(b_n)$.
1. The curve $t\mapsto b(1-t)$ is the Bézier curve with the control points $b_n,\dots,b_0$.
:::

:::{prf:proof}
(1) Only $B_{0,n}$ is different from $0$ at $0$, and only $B_{n,n}$ at $1$. The numbers $B_{i,n}(t)$ have the sum $(t+(1-t))^n=1$, and they are at least $0$ for $0\le t\le1$. So $b(t)$ is an affine combination of the control points, and a convex combination for $0\le t\le1$. This proves (2) by
{prf:ref}`thm-convex-hull-combinations` and (3) by {prf:ref}`prop-affine-combinations-and-affine-maps`(5). Part (4) follows from {prf:ref}`prop-bernstein-basis-identities`(1).
:::

:::{prf:theorem} Derivatives of a Bézier curve
:label: thm-bezier-curve-derivatives

Let $b$ be the Bézier curve with the control points $b_0,\dots,b_n$, and let $0\le r\le n$. Then
$$
b^{(r)}(t)=\frac{n!}{(n-r)!}\sum_{i=0}^{n-r}B_{i,n-r}(t)\,\Delta^rb_i .
$$
So $b^{(r)}$ is a Bézier curve of degree $n-r$. In particular, $b^{(r)}(0)=\frac{n!}{(n-r)!}\Delta^rb_0$ and $b^{(r)}(1)=\frac{n!}{(n-r)!}\Delta^rb_{n-r}$.
:::

:::{prf:proof}
For $r=1$ this is {prf:ref}`thm-bernstein-derivatives`, for each coordinate. The general case follows by induction on $r$, and the last claim is {prf:ref}`prop-bezier-curve-geometry`(1).
:::

So if $b_1\ne b_0$, the line through $b_0$ and $b_1$ is the tangent at the initial point, and if $b_{n-1}\ne b_n$, the line through $b_{n-1}$ and $b_n$ is the tangent at the end point.

(sec-de-casteljau)=
## De Casteljau's algorithm

:::{prf:theorem} De Casteljau's algorithm
:label: thm-de-casteljau-algorithm

Let $b$ be the Bézier curve with the control points $b_0,\dots,b_n$, and let $s\in\mathbb{R}$. Let $b_i^0(s)=b_i$ and
$$
b_i^r(s)=(1-s)\,b_i^{r-1}(s)+s\,b_{i+1}^{r-1}(s)\qquad(1\le r\le n,\ 0\le i\le n-r).
$$
Then $b_i^r(s)=\sum_{j=0}^rB_{j,r}(s)\,b_{i+j}$. In particular, $b(s)=b_0^n(s)$, and if $n\ge1$, then $b'(s)=n\,\bigl(b_1^{n-1}(s)-b_0^{n-1}(s)\bigr)$.
:::

:::{prf:proof}
We use induction on $r$. The case $r=0$ is clear. If the formula holds for $r-1$, then
$$
b_i^r(s)=\sum_{j=0}^r\bigl((1-s)\,B_{j,r-1}(s)+s\,B_{j-1,r-1}(s)\bigr)\,b_{i+j}=\sum_{j=0}^rB_{j,r}(s)\,b_{i+j}
$$
by {prf:ref}`prop-bernstein-basis-identities`(2). The formula for $b'(s)$ follows from {prf:ref}`thm-bezier-curve-derivatives` with $r=1$.
:::

For $0\le s\le1$ the algorithm uses only convex combinations of two points. It needs $\frac{n(n+1)}2$ of them. It computes more than a point of the curve: the first and the last points of all steps are the control points of the two parts of the curve.

:::{prf:theorem} Subdivision
:label: thm-bezier-subdivision

Let $b$ be the Bézier curve with the control points $b_0,\dots,b_n$, let $s\in\mathbb{R}$, and let $b_i^r=b_i^r(s)$ be the points of {prf:ref}`thm-de-casteljau-algorithm`.

1. The control points of the curve $t\mapsto b(st)$ are $b_0^0,b_0^1,\dots,b_0^n$.
1. The control points of the curve $t\mapsto b\bigl(s+(1-s)t\bigr)$ are $b_0^n,b_1^{n-1},\dots,b_n^0$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-de-casteljau-algorithm` we have to show that $\sum_{r=j}^nB_{r,n}(t)B_{j,r}(s)=B_{j,n}(st)$ for $0\le j\le n$. Since $\binom nr\binom rj=\binom nj\binom{n-j}{r-j}$, the left-hand side is
$$
\binom nj(st)^j\sum_{r=j}^n\binom{n-j}{r-j}\bigl(t(1-s)\bigr)^{r-j}(1-t)^{n-r}=\binom nj(st)^j\bigl(t(1-s)+1-t\bigr)^{n-j},
$$
and $t(1-s)+1-t=1-st$. (2) Let $\tilde b(t)=b(1-t)$. This curve has the control points $\tilde b_i=b_{n-i}$ ({prf:ref}`prop-bezier-curve-geometry`(4)), and $\tilde b_i^r(1-s)=b_{n-i-r}^r(s)$ by induction on $r$. By (1) the curve $u\mapsto\tilde b((1-s)u)$ has the control points
$\tilde b_0^r(1-s)=b_{n-r}^r$ with $0\le r\le n$. For $u=1-t$ we have $\tilde b((1-s)u)=b(1-(1-s)(1-t))=b(s+(1-s)t)$. So the claim follows from {prf:ref}`prop-bezier-curve-geometry`(4).
:::

:::{prf:proposition} Joining of Bézier curves
:label: prop-joining-bezier-curves

Let $u<v<w$, and let $\gamma\colon[u,w]\to\mathbb{R}^d$ be equal to the Bézier curve with the control points $b_0,\dots,b_n$ over $[u,v]$ and to the one with the control points $c_0,\dots,c_n$ over $[v,w]$, where $b_n=c_0$. Let $\tau=\frac{w-u}{v-u}$ and $0\le r\le n$. The derivatives of
$\gamma$ at $v$ from the left and from the right agree for all orders at most $r$ if and only if
$$
c_j=b_{n-j}^j(\tau)\qquad(0\le j\le r).
$$
For $r=1$ the condition is $c_1-c_0=\frac{w-v}{v-u}\,(b_n-b_{n-1})$.
:::

:::{prf:proof}
Let $b$ and $c$ be the curves with the given control points, and let $b$ be defined on $\mathbb{R}$. For $x=v+t(w-v)$ we have $\frac{x-u}{v-u}=1+(\tau-1)t$. So the condition says that the curves $c$ and $\tilde c(t)=b(1+(\tau-1)t)$ have the same derivatives of the orders at most $r$ at $t=0$. By
{prf:ref}`thm-bezier-curve-derivatives` this means that $\Delta^jc_0=\Delta^j\tilde c_0$ for $0\le j\le r$, where $\tilde c_0,\dots,\tilde c_n$ are the control points of $\tilde c$. This is equivalent to $c_j=\tilde c_j$ for $0\le j\le r$. As in the proof of
{prf:ref}`thm-bezier-subdivision`(2), with $s=\tau$, the curve $y\mapsto b(1-(1-\tau)y)$ has the control points $b_{n-j}^j(\tau)$. So $\tilde c_j=b_{n-j}^j(\tau)$. For $j=1$ this is $(1-\tau)b_{n-1}+\tau b_n=b_n+(\tau-1)(b_n-b_{n-1})$, and $\tau-1=\frac{w-v}{v-u}$.
:::

If the degrees of two curves are different, one can first raise the smaller degree.

:::{prf:theorem} Degree elevation
:label: thm-bezier-degree-elevation

Let $b$ be the Bézier curve with the control points $b_0,\dots,b_n$. Then $b$ is also the Bézier curve of degree $n+1$ with the control points
$$
b_i^+=\frac i{n+1}\,b_{i-1}+\Bigl(1-\frac i{n+1}\Bigr)\,b_i\qquad(0\le i\le n+1),
$$
where the terms with $b_{-1}$ and $b_{n+1}$ are omitted. If $n\ge1$ and $P$ is the control polygon of $b_0,\dots,b_n$, then $b_i^+=P\bigl(\frac i{n+1}\bigr)$.
:::

:::{prf:proof}
By {prf:ref}`prop-bernstein-basis-identities`(3)
$$
\sum_{i=0}^nB_{i,n}\,b_i=\sum_{i=0}^n\Bigl(\frac{n+1-i}{n+1}\,B_{i,n+1}+\frac{i+1}{n+1}\,B_{i+1,n+1}\Bigr)b_i=\sum_{i=0}^{n+1}B_{i,n+1}\,b_i^+ .
$$
For $1\le i\le n$ the number $\frac i{n+1}=\frac1n\bigl(i-\frac i{n+1}\bigr)$ lies in $[\frac{i-1}n,\frac in]$, and the affine function $P$ has there the value $\frac i{n+1}b_{i-1}+(1-\frac i{n+1})b_i$. For $i=0$ and $i=n+1$ the claim is clear.
:::

(sec-control-polygon-distance)=
## Distance to the control polygon

:::{prf:theorem} Distance to the control polygon
:label: thm-control-polygon-distance

Let $n\ge1$, let $b$ and $P$ be the Bézier curve and the control polygon of $b_0,\dots,b_n$, and let $M=\max_{0\le i\le n-2}|\Delta^2b_i|$, with $M=0$ for $n=1$. For $0\le t\le1$
$$
|b(t)-P(t)|\le\frac n2\,t(1-t)\,M\le\frac n8\,M .
$$
:::

:::{prf:proof}
Let $e\in\mathbb{R}^d$ with $|e|=1$, and let $g(t)=\langle e,P(t)\rangle$. Let $Q\colon[0,1]\to\mathbb{R}$ be the continuous function with $Q(\frac in)=\frac12Mi^2$ for $0\le i\le n$ that is affine between these points. The second differences of its values are $M$, and those of the values of $g$ have
absolute values at most $M$. So the slopes of the functions $Q+g$ and $Q-g$ increase, and these functions are convex. Let $h$ be one of them. By Jensen's inequality ({prf:ref}`thm-jensen-ordered-field`) and {prf:ref}`prop-bernstein-moments`
$$
\sum_{i=0}^nB_{i,n}(t)\,h\bigl(\tfrac in\bigr)\ge h\Bigl(\sum_{i=0}^n\tfrac in\,B_{i,n}(t)\Bigr)=h(t).
$$
For $h=Q\pm g$ this gives $|\langle e,b(t)-P(t)\rangle|\le\sum_iB_{i,n}(t)\,Q(\frac in)-Q(t)$. The sum is $\frac12Mn^2\bigl(t^2+\frac{t(1-t)}n\bigr)$ by {prf:ref}`prop-bernstein-moments`. On the other hand, $Q(t)\ge\frac12Mn^2t^2$, because the function $\frac12Mn^2t^2$ is convex and is equal to $Q$ at
the points $\frac in$. So the difference is at most $\frac12Mn\,t(1-t)$. This holds for all $e$, and $t(1-t)\le\frac14$.
:::

:::{prf:corollary} Convergence of control polygons
:label: cor-control-polygon-convergence

Let $b$ be the Bézier curve with the control points $b_0,\dots,b_n$, where $n\ge1$, and let $M$ be as in {prf:ref}`thm-control-polygon-distance`.

1. For $N\ge\max(n,2)$ let $P_N$ be the control polygon of $b$ as a Bézier curve of degree $N$. For $0\le t\le1$
   $$
   |b(t)-P_N(t)|\le\frac{n(n-1)}{8\,(N-1)}\,M .
   $$
1. Let $k\ge0$. For $0\le j<2^k$ let $\Pi_k$ be on $[\frac j{2^k},\frac{j+1}{2^k}]$ the control polygon of the part of $b$ over this interval, that is, $\Pi_k\bigl(\frac{j+t}{2^k}\bigr)$ is the value at $t$ of the control polygon of the curve $t\mapsto b\bigl(\frac{j+t}{2^k}\bigr)$. For
   $0\le t\le1$
   $$
   |b(t)-\Pi_k(t)|\le\frac n8\,4^{-k}\,M .
   $$
:::

:::{prf:proof}
For $n=1$ we have $M=0$, and all control polygons are equal to $b$. Let $n\ge2$. By {prf:ref}`thm-bezier-curve-derivatives` $b''$ is a Bézier curve of degree $n-2$, and its control points have norms at most $n(n-1)M$. The steps of the degree elevation and, for $0\le s\le1$, of de Casteljau's
algorithm are convex combinations, so they do not increase the maximum of the norms.

(1) Let $b_0^*,\dots,b_N^*$ be the control points of $b$ in degree $N$. Then $N(N-1)\Delta^2b_i^*$ are the control points of $b''$ in degree $N-2$. They are unique ({prf:ref}`thm-bernstein-basis`), so they arise from the control points in degree $n-2$ by degree elevation. Hence
$N(N-1)|\Delta^2b_i^*|\le n(n-1)M$, and the claim follows from {prf:ref}`thm-control-polygon-distance`.

(2) Let $b^*(t)=b(\frac{j+t}{2^k})$, with the control points $b_0^*,\dots,b_n^*$. The curve $(b^*)''(t)=4^{-k}\,b''(\frac{j+t}{2^k})$ has the control points $n(n-1)\Delta^2b_i^*$. The curve $t\mapsto b''(\frac{j+t}{2^k})$ arises from $b''$ by $k$ subdivisions with $s=\frac12$. So
$|\Delta^2b_i^*|\le4^{-k}M$, and the claim follows from {prf:ref}`thm-control-polygon-distance`.
:::

So repeated bisection gives good polygons for a drawing of the curve after a few steps, while the convergence under degree elevation is slow.

(sec-bezier-variation-diminishing)=
## Intersections with hyperplanes

:::{prf:lemma} Descartes' rule of signs
:label: lem-descartes-rule-of-signs

Let $p(X)=\sum_{i=0}^na_iX^i$ be a real polynomial that is not $0$. The number of the zeros of $p$ in $(0,\infty)$, counted with their multiplicities, is at most $S^-(a_0,\dots,a_n)$.
:::

:::{prf:proof}
We use induction on $m=S^-(a_0,\dots,a_n)$. If $m=0$, then all $a_i$ that are not $0$ have the same sign, and $p$ has no zero in $(0,\infty)$. Let $m\ge1$. There are $j<l$ with $a_ja_l<0$ and $a_i=0$ for $j<i<l$. Let $\alpha=j+\frac12$ and $q(x)=x^{-\alpha}p(x)$ for $x>0$. The function $q$ has the same zeros
as $p$ with the same multiplicities, and $x^{\alpha+1}q'(x)=\sum_i(i-\alpha)\,a_ix^i$. The coefficients of this polynomial have the signs of $-a_i$ for $i\le j$ and of $a_i$ for $i>j$, so they have $m-1$ sign changes, and one of them is not $0$. By the induction hypothesis $q'$ has at most $m-1$
zeros in $(0,\infty)$ with multiplicities. A zero of $q$ of the multiplicity $\mu$ is a zero of $q'$ of the multiplicity $\mu-1$, and between two neighbouring zeros of $q$ there is a further zero of $q'$ ({prf:ref}`thm-rolle`). So $q$ has at most $m$ zeros with multiplicities.
:::

:::{prf:theorem} Variation diminishing property
:label: thm-bezier-variation-diminishing

Let $n\ge1$, let $b$ and $P$ be the Bézier curve and the control polygon of $b_0,\dots,b_n$, and let $\ell\colon\mathbb{R}^d\to\mathbb{R}$ be an affine function that does not vanish at all points $b_i$.

1. The number of the zeros of the polynomial $\ell\circ b$ in $(0,1)$, counted with their multiplicities, is at most $S^-(\ell(b_0),\dots,\ell(b_n))$. In particular, $S^-(\ell\circ b)\le S^-(\ell(b_0),\dots,\ell(b_n))$.
1. Let $H=\{x:\ell(x)=0\}$. The number of the parameters $t\in[0,1]$ with $b(t)\in H$ is at most the number of the parameters $t\in[0,1]$ with $P(t)\in H$.
:::

:::{prf:proof}
Let $c_i=\ell(b_i)$. By {prf:ref}`prop-bezier-curve-geometry`(3) $\ell(b(t))=\sum_iB_{i,n}(t)c_i$. This polynomial is not $0$ ({prf:ref}`thm-bernstein-basis`), and for $0<t<1$
$$
\ell(b(t))=(1-t)^n\,p\Bigl(\frac t{1-t}\Bigr),\qquad p(X)=\sum_{i=0}^n\binom ni\,c_i\,X^i .
$$
The map $t\mapsto\frac t{1-t}$ is a bijection from $(0,1)$ onto $(0,\infty)$ with a positive derivative, so the multiplicities of the zeros of $\ell\circ b$ in $(0,1)$ and of $p$ in $(0,\infty)$ agree. The first claim of (1) follows from {prf:ref}`lem-descartes-rule-of-signs`. Between two points with different signs of $\ell\circ b$ there
is a zero ({prf:ref}`thm-intermediate-value-order`), and this proves the second claim.

(2) If $c_i$ and $c_l$ are neighbours with different signs, after the zeros are left out, then $\ell\circ P$ has a zero between $\frac in$ and $\frac ln$. These zeros are different and lie in $(0,1)$. So $\ell\circ P$ has at least $S^-(c_0,\dots,c_n)$ zeros in $(0,1)$. At $0$ and $1$ the functions $\ell\circ b$ and
$\ell\circ P$ have the same values. So (2) follows from (1).
:::

:::{prf:corollary} Convex control polygons
:label: cor-convex-control-polygon

Let $n\ge2$, and let $b_0,\dots,b_n\in\mathbb{R}^2$ be the vertices of a convex polygon, without repetition and in the order in which they follow each other on its boundary. Let $b$ be the Bézier curve with these control points.

1. Every line $H$ meets the curve at most twice: there are at most two parameters $t\in[0,1]$ with $b(t)\in H$. In particular, $b$ is injective on $[0,1]$.
1. For $0<t<1$ we have $b'(t)\neq0$, the curve lies on one side of its tangent at $b(t)$, and it meets this tangent only at $b(t)$. So the curve is contained in the boundary of its convex hull.
:::

:::{prf:proof}
Let $H=\{\ell=0\}$ with an affine function $\ell$ that is not constant, and let $c_i=\ell(b_i)$. Not all $c_i$ are $0$, because the vertices are not on one line. We show that $z+S^-(c_0,\dots,c_n)\le2$, where $z$ is the number of the indices $i\in\{0,n\}$ with $c_i=0$. We use that for indices $i<j<k<l$ the
segments $[b_i,b_k]$ and $[b_j,b_l]$ meet, since they are the diagonals of a convex quadrilateral.

If $S^-(c_0,\dots,c_n)\ge3$, there are $i<j<k<l$ such that $c_i$ and $c_k$ have one sign, and $c_j$ and $c_l$ have the other one. Then the two diagonals lie on different sides of $H$, which is impossible. Let $c_0=0$, and suppose that $S^-(c_1,\dots,c_n)\ge2$. Then there are $1\le i<j<k$ such that $c_i$ and
$c_k$ have one sign, and $c_j$ has the other one. The segment $[b_0,b_j]$ meets $H$ only at $b_0$, and the rest of it lies on the other side of $H$ than $[b_i,b_k]$. So the diagonals $[b_0,b_j]$ and $[b_i,b_k]$ do not meet, a contradiction. The case $c_n=0$ is similar. Finally let $c_0=c_n=0$, and suppose that there are
$0<i<j<n$ such that $c_i$ and $c_j$ have different signs. Then $[b_0,b_j]$ and $[b_i,b_n]$ can only meet on $H$, but $b_0\ne b_n$ are their only points there, a contradiction.

By {prf:ref}`thm-bezier-variation-diminishing`(1) and {prf:ref}`prop-bezier-curve-geometry`(1) the number of the parameters $t\in[0,1]$ with $b(t)\in H$ is at most $z+S^-(c_0,\dots,c_n)\le2$, even if the zeros of $\ell\circ b$ in $(0,1)$ are counted with their multiplicities. If $b(t)=b(t')$ with $t\ne t'$, then choose
$t''\in[0,1]$ different from $t$ and $t'$; the line through $b(t)$ and $b(t'')$, or any line through $b(t)$ if these points are equal, meets the curve at least three times. This proves (1).

(2) If $b'(t)=0$, let $H$ be the line through $b(t)$ and $b(0)$. Then $\ell\circ b$ has a zero of multiplicity at least $2$ at $t$ and a zero at $0$, a contradiction. So $b'(t)\ne0$. Let $H$ be the tangent at $b(t)$. Then $\ell\circ b$ has a zero of multiplicity $2$ at $t$ and no other zeros in $[0,1]$. So it does not change its sign.
The curve and its convex hull lie on one side of $H$, and hence $b(t)$ is a boundary point of the convex hull. For $b(0)$ and $b(1)$ this follows by a limit.
:::

:::{prf:example} Cubic curves
:label: ex-cubic-bezier-curves

Let $p,q,v,w\in\mathbb{R}^d$. By {prf:ref}`thm-bezier-curve-derivatives` the Bézier curve with the control points $p$, $p+\frac13v$, $q-\frac13w$, $q$ is the only polynomial curve of degree at most $3$ with $b(0)=p$, $b(1)=q$, $b'(0)=v$, and $b'(1)=w$.

A cubic curve in the plane can have a double point, a cusp, or inflection points. For $\lambda\in\mathbb{R}$ let $b=(x,y)$ be the curve with the control points $(0,0)$, $(\lambda,1)$, $(1-\lambda,1)$, $(1,0)$. With $t=\frac12+u$ we find
$$
x=\tfrac12+\tfrac32(1-\lambda)\,u+(6\lambda-2)\,u^3,\qquad y=\tfrac34-3u^2\qquad\bigl(|u|\le\tfrac12\bigr).
$$

1. If $b$ has the same value at two different parameters, these are $u$ and $-u$ with $u\neq0$, and $x-\frac12$ is an odd function of $u$. So $x=\frac12$, and $u^2=\frac{3(\lambda-1)}{4(3\lambda-1)}$. For $\lambda>1$ this number lies in $(0,\frac14)$, and the curve has a loop with one double point. For $0\le\lambda\le1$
   there is no double point.
1. We have $y'=0$ only for $u=0$, and there $x'=\frac32(1-\lambda)$. So $b'(t)\ne0$ for all $t$ if $\lambda\ne1$. For $\lambda=1$ we get $x=\frac12+4u^3$ and $y=\frac34-3u^2$, a curve with a cusp at $u=0$.
1. The sign of the curvature is that of
   $$
   x'y''-x''y'=9\,\bigl(\lambda-1+(12\lambda-4)\,u^2\bigr).
   $$
   For $\frac12<\lambda<1$ this changes its sign at the two points with $u^2=\frac{1-\lambda}{12\lambda-4}<\frac14$. So the curve has two inflection points. For $0\le\lambda\le\frac12$ it is negative for $|u|<\frac12$, and there are none. For $0\le\lambda<\frac12$ the control points are the vertices of a convex quadrilateral, in agreement with
   {prf:ref}`cor-convex-control-polygon`.
:::

% history

Buss writes that Bézier curves were first developed by automobile designers. They are named after the work of Bézier at Renault in the 1960s, and slightly earlier de Casteljau had developed equivalent methods at Citroën (p. 155 of {cite}`Buss2003`). According to Agoston, Bézier's original coefficient functions were different from the
Bernstein polynomials but related to them (p. 399 of {cite}`Agoston2005`). Bernstein used these polynomials in 1912 for a proof of the approximation theorem of Weierstrass {cite:p}`Bernstein1912`.

Buss proves the properties of the Bernstein polynomials, the formula for the derivative, de Casteljau's algorithm, the subdivision, and the elevation of the degree (Sections VII.6 to VII.9 of {cite}`Buss2003`). He states the variation diminishing property for lines and planes and sketches a proof by repeated subdivision in an
exercise (p. 168 and Exercise VII.9 of {cite}`Buss2003`). De Boor obtains such a property for all splines from the insertion of knots (Section 13 of {cite}`deBoor1993`); the case of Bézier curves is contained in it because of {prf:ref}`ex-bernstein-polynomials-as-b-splines`. The proof on this page uses Descartes' rule of signs.
De Boor deduces from his theorem that a spline function is convex if its control polygon is convex; {prf:ref}`cor-convex-control-polygon` treats control points in the plane that are the vertices of a convex polygon.

For real polynomials a bound for the distance to the control polygon by second differences is in a paper of Nairn, Peters, and Lutterkort of 1999, according to Li, Peters, and Roulier, who deduce from it a bound for curves with the constant
$\frac1{2n}\lfloor\frac n2\rfloor\lceil\frac n2\rceil$ and the factor $4^{-k}$ after $k$ subdivisions (Lemma 6.1, p. 13 of {cite}`LiPetersRoulier2013`; {cite}`NairnPetersLutterkort1999`). For even $n$ this constant is the number $\frac n8$ of {prf:ref}`thm-control-polygon-distance`, and for
odd $n$ it is smaller.

Agoston develops the same theory a second time with multiaffine maps (Section 11.5.2 of {cite}`Agoston2005`); see [](#sec-b-spline-curves).

% formalisation-note

The formalisation links on this page point to Mathlib. The Bernstein polynomials, their derivatives, and their linear independence are in `Mathlib/RingTheory/Polynomial/Bernstein.lean` (by Kim Morrison). Descartes' rule of signs is in
`Mathlib/Algebra/Polynomial/RuleOfSigns.lean` (by Alex Meiburg). In Mathlib a Bézier curve appears as the Bernstein approximation of a continuous map on $[0,1]$ that has the
control points as its values at the points $\frac in$, in `Mathlib/Analysis/SpecialFunctions/Bernstein.lean` (by Kim Morrison). De Casteljau's algorithm was not found in Mathlib or in the Tau Ceti library at the commits used here.
