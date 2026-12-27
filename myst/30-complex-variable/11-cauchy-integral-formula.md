(sec-cauchy-integral-formula)=
# Cauchy's integral theorem and integral formula

Cauchy's integral theorem says that the integral of a holomorphic function along the boundary of a disc or a rectangle on which the function is defined is zero. The simplest example of an integral that is not zero is $\oint_{|z|=1}\frac{dz}z=2\pi i$, where the function $\frac1z$ is not defined at the centre of the circle. The theorem gives Cauchy's integral formula, which expresses the values of a holomorphic function inside a circle by its values on the circle. The formula implies that a function with one complex derivative on an open set has derivatives of all orders and is locally the sum of its Taylor series.

This page contains:

* the integral along a path ({prf:ref}`def-path-integral` and {prf:ref}`prop-path-integral-properties`), the integrals of powers over a circle ({prf:ref}`prop-circle-integral-powers`), and means over circles ({prf:ref}`def-circle-mean` and {prf:ref}`prop-rules-for-circle-means`);
* Cauchy's integral theorem for rectangles ({prf:ref}`thm-cauchy-goursat-rectangle`), annuli ({prf:ref}`thm-cauchy-annulus`), and discs ({prf:ref}`thm-cauchy-disc`);
* Cauchy's integral formula ({prf:ref}`thm-cauchy-integral-formula`), the mean value property ({prf:ref}`cor-holomorphic-mean-value`), and integrals of Cauchy type ({prf:ref}`prop-cauchy-type-integral`);
* the theorem that holomorphic functions are analytic ({prf:ref}`thm-holomorphic-analytic`), and the integral formula for the derivatives ({prf:ref}`thm-cauchy-formula-derivatives`);
* primitives ({prf:ref}`def-complex-primitive`) on a disc ({prf:ref}`thm-primitive-disc`), and Morera's theorem ({prf:ref}`thm-morera`).

**Conventions.** The conventions of [](#sec-holomorphic-functions) are in force: $U$ is an open subset of $\mathbb{C}$, $E$ is a complex Banach space, of which $E=\mathbb{C}$ is the main case, and $B(c,R)$ and $\overline B(c,R)$ are the open and the closed disc. The integral of a function on a compact interval with values in $E$ is the Bochner integral of [](#sec-bochner-integral). A function on a set that is not open is called holomorphic on an open subset if its restriction to this subset is holomorphic.

## Integrals along paths

:::{prf:definition} Integral along a path
:label: def-path-integral

A *path* is a continuous function $\gamma\colon[a,b]\to\mathbb{C}$ on a compact interval that is *piecewise continuously differentiable*: there are $a=t_0<t_1<\dots<t_m=b$ such that $\gamma$ is continuously differentiable on every interval $[t_{j-1},t_j]$, that is, of class $C^1$ in the sense of {prf:ref}`def-higher-derivatives`. It is *closed* if $\gamma(a)=\gamma(b)$, and its *length* is $\ell(\gamma)=\int_a^b|\gamma'(t)|\,dt$. The *integral* of a continuous function $f\colon\gamma([a,b])\to E$ along $\gamma$ is
$$
\int_\gamma f(z)\,dz=\int_a^bf(\gamma(t))\,\gamma'(t)\,dt.
$$
The integral over the circle with centre $c$ and radius $R>0$ is the integral along the path $t\mapsto c+Re^{it}$ with $0\le t\le2\pi$, that is,
$$
\oint_{|z-c|=R}f(z)\,dz=\int_0^{2\pi}f(c+Re^{it})\,iRe^{it}\,dt.
$$
A *closed rectangle* is a set $Q=\{x+iy:a\le x\le b,\ p\le y\le q\}$ with $a<b$ and $p<q$, so its sides are parallel to the axes. The integral over its boundary is the integral along the four sides, with $Q$ on the left:
$$
\begin{aligned}
\int_{\partial Q}f(z)\,dz={}&\int_a^bf(x+ip)\,dx+i\int_p^qf(b+iy)\,dy\\
&-\int_a^bf(x+iq)\,dx-i\int_p^qf(a+iy)\,dy.
\end{aligned}
$$
:::

The integrand $f(\gamma(t))\,\gamma'(t)$ is bounded, and it is continuous except at finitely many points, so it is Bochner integrable ({prf:ref}`prop-strongly-measurable-operations`(3) and {prf:ref}`thm-bochner-integrability`(2)).

:::{prf:proposition} Properties of path integrals
:label: prop-path-integral-properties

Let $\gamma\colon[a,b]\to\mathbb{C}$ be a path with image $S$.

1. If $f\colon S\to E$ is continuous, then $\bigl\|\int_\gamma f(z)\,dz\bigr\|\le\ell(\gamma)\max_{z\in S}\|f(z)\|$.
1. If continuous functions $f_n\colon S\to E$ converge uniformly to $f$, then $\int_\gamma f_n(z)\,dz\to\int_\gamma f(z)\,dz$. So a uniformly convergent series of continuous functions can be integrated term by term.
1. If $S\subseteq U$ and $F\colon U\to E$ is a holomorphic function with continuous derivative, then $\int_\gamma F'(z)\,dz=F(\gamma(b))-F(\gamma(a))$. In particular the integral is $0$ if $\gamma$ is closed.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-bochner-integrability`(2)
$$
\Bigl\|\int_\gamma f(z)\,dz\Bigr\|\le\int_a^b\|f(\gamma(t))\|\,|\gamma'(t)|\,dt\le\ell(\gamma)\max_{z\in S}\|f(z)\|.
$$

(2) By (1) the norm of the difference of the integrals is at most $\ell(\gamma)\max_S\|f_n-f\|$.

(3) Let $T\in E^*$. On each of the intervals $[t_{j-1},t_j]$ of {prf:ref}`def-path-integral` the function $t\mapsto T(F(\gamma(t)))$ has the continuous derivative $T(F'(\gamma(t)))\,\gamma'(t)$ by {prf:ref}`prop-holomorphic-rules`(3) and (4). By the fundamental theorem of calculus the integral of this derivative over $[t_{j-1},t_j]$ is $T(F(\gamma(t_j)))-T(F(\gamma(t_{j-1})))$. We add these equations. Since $T$ commutes with the integral ({prf:ref}`prop-bochner-integral-properties`(1)), this gives $T\bigl(\int_\gamma F'(z)\,dz\bigr)=T\bigl(F(\gamma(b))-F(\gamma(a))\bigr)$ for all $T\in E^*$, and the claim follows from {prf:ref}`cor-norming-functionals`.
:::

:::{prf:proposition} Integrals of powers over a circle
:label: prop-circle-integral-powers

Let $c\in\mathbb{C}$, $R>0$, and $z\in B(c,R)$. For $n\in\mathbb{Z}$ we have
$$
\oint_{|w-c|=R}(w-z)^n\,dw=\begin{cases}2\pi i&\text{if }n=-1,\\0&\text{if }n\ne-1.\end{cases}
$$
:::

:::{prf:proof}
If $n\ne-1$, then $(w-z)^n$ is the derivative of the holomorphic function $\frac1{n+1}(w-z)^{n+1}$ of $w\in\mathbb{C}\setminus\{z\}$, and the integral is $0$ by {prf:ref}`prop-path-integral-properties`(3). For $n=-1$ and $z=c$ the integral is $\int_0^{2\pi}\frac{iRe^{it}}{Re^{it}}\,dt=2\pi i$. For $n=-1$ and arbitrary $z\in B(c,R)$ we have for $|w-c|=R$ the geometric series
$$
\frac1{w-z}=\frac1{(w-c)-(z-c)}=\sum_{k=0}^\infty\frac{(z-c)^k}{(w-c)^{k+1}},
$$
which converges uniformly in $w$ because $|z-c|<R$. By {prf:ref}`prop-path-integral-properties`(2) it can be integrated term by term. The term with $k=0$ gives $2\pi i$, and the others give $0$.
:::

:::{prf:definition} Mean over a circle
:label: def-circle-mean

Let $F$ be a real Banach space, let $c\in\mathbb{C}$ and $R>0$, and let $f$ be a function with values in $F$ on the circle $\{z:|z-c|=R\}$ such that $t\mapsto f(c+Re^{it})$ is integrable on $[0,2\pi]$. The *mean* of $f$ over the circle is

$$
M_{c,R}(f)=\frac1{2\pi}\int_0^{2\pi}f(c+Re^{it})\,dt.
$$
:::

:::{prf:proposition} Rules for means over circles
:label: prop-rules-for-circle-means

Let $f$ and $g$ be functions as in {prf:ref}`def-circle-mean` on the circle with centre $c$ and radius $R$.

1. The mean is linear in $f$, and the mean of a constant function is its value. We have $\|M_{c,R}(f)\|\le M_{c,R}(\|f\|)$, and $M_{c,R}(Tf)=T(M_{c,R}(f))$ for every bounded real-linear operator $T$ from $F$ to a Banach space. If $F=\mathbb{R}$ and $f\le g$ on the circle, then $M_{c,R}(f)\le M_{c,R}(g)$.
1. For every $s\in\mathbb{R}$ we have $M_{c,R}(f)=\frac1{2\pi}\int_0^{2\pi}f(c+Re^{i(t+s)})\,dt$.
1. If $h(w)=f(c+Rw)$ for $|w|=1$, then $M_{c,R}(f)=M_{0,1}(h)$. If $\bar h(w)=h(\frac1w)$, then $M_{0,1}(\bar h)=M_{0,1}(h)$.
1. If $F$ is a complex Banach space and $f$ is continuous, then $M_{c,R}(f)=\frac1{2\pi i}\oint_{|z-c|=R}\frac{f(z)}{z-c}\,dz$.
1. Let $J\subseteq(0,\infty)$ be a set, and let $f$ be a continuous function on $\{z:|z-c|\in J\}$ with values in $F$. Then $r\mapsto M_{c,r}(f)$ is a continuous function on $J$.
:::

:::{prf:proof}
(1) follows from the corresponding rules for integrals. (2) The function $t\mapsto f(c+Re^{it})$ has the period $2\pi$. By {prf:ref}`prop-integrals-of-periodic-functions`(1) its integrals over $[0,2\pi]$ and over $[s,s+2\pi]$ are equal. (3) The first claim is clear. The integral of $h(e^{-it})$ over $[0,2\pi]$ is the integral of $h(e^{it})$ over $[-2\pi,0]$ ({prf:ref}`prop-rules-for-integrals-between-two-points`(6)), and by (2) this is the integral over $[0,2\pi]$. (4) On the circle $\frac{iRe^{it}}{Re^{it}}=i$. (5) Let $r_k\to r$ in $J$. The union of the circles with centre $c$ and the radii $r,r_1,r_2,\dots$ is compact, and so $\|f\|$ is bounded on it. Since $f(c+r_ke^{it})\to f(c+re^{it})$ for every $t$, the claim follows by dominated convergence ({prf:ref}`prop-bochner-integral-properties`(2)).
:::

## Cauchy's integral theorem

:::{prf:theorem} Cauchy–Goursat theorem for rectangles
:label: thm-cauchy-goursat-rectangle

Let $Q$ be a closed rectangle, and let $f\colon Q\to E$ be a continuous function that is holomorphic on the interior of $Q$ except at finitely many points. Then
$$
\int_{\partial Q}f(z)\,dz=0.
$$
:::

:::{prf:proof}
(a) Assume first that $f$ is the restriction of a holomorphic function on an open set that contains $Q$. Let $I=\bigl\|\int_{\partial Q}f(z)\,dz\bigr\|$. We divide $Q$ into four rectangles by the two lines that halve its sides. The integral over $\partial Q$ is the sum of the integrals over the boundaries of the four rectangles, because the integrals along the common sides cancel. So for one of them, $Q_1$, the integral over $\partial Q_1$ has norm at least $\frac14I$. We continue in this way and get rectangles $Q\supseteq Q_1\supseteq Q_2\supseteq\cdots$ such that $\bigl\|\int_{\partial Q_n}f(z)\,dz\bigr\|\ge4^{-n}I$. If $d$ and $\ell$ are the diameter and the perimeter of $Q$, then those of $Q_n$ are $2^{-n}d$ and $2^{-n}\ell$. By compactness ({prf:ref}`thm-compact-criteria`) there is a point $z_0$ that belongs to all $Q_n$. Since $f$ is complex differentiable at $z_0$, we can write
$$
f(z)=f(z_0)+(z-z_0)f'(z_0)+(z-z_0)\rho(z)\qquad\text{for }z\in Q,
$$
where $\rho(z)\to0$ as $z\to z_0$. The first two terms are together the derivative of the entire function $zf(z_0)+\frac12(z-z_0)^2f'(z_0)$, so their integral over $\partial Q_n$ is $0$ by {prf:ref}`prop-path-integral-properties`(3). By part (1) of the same proposition
$$
4^{-n}I\le\Bigl\|\int_{\partial Q_n}(z-z_0)\rho(z)\,dz\Bigr\|\le2^{-n}\ell\cdot2^{-n}d\cdot\sup_{z\in Q_n}\|\rho(z)\|.
$$
So $I\le\ell d\sup_{z\in Q_n}\|\rho(z)\|$, and the right-hand side tends to $0$ as $n\to\infty$. Hence $I=0$.

(b) Let now $f$ be continuous on $Q$ and holomorphic on the interior of $Q$. Let $m$ be the centre of $Q$. For $0<s<1$ the rectangle $Q_s=\{m+s(z-m):z\in Q\}$ is contained in the interior of $Q$, and by (a)
$$
0=\int_{\partial Q_s}f(z)\,dz=s\int_{\partial Q}f(m+s(z-m))\,dz.
$$
As $f$ is uniformly continuous on the compact set $Q$ ({prf:ref}`thm-heine-cantor`(1)), the functions $z\mapsto f(m+s(z-m))$ converge to $f$ uniformly on $Q$ as $s\to1$. So the integral of $f$ over $\partial Q$ is $0$ by {prf:ref}`prop-path-integral-properties`(2).

(c) In the general case we divide $Q$ into finitely many closed rectangles by the horizontal and the vertical lines through the exceptional points. Then $f$ is holomorphic on the interior of each of them, and the integrals over their boundaries are $0$ by (b). Their sum is the integral over $\partial Q$, because the integrals along the common sides cancel.
:::

The proof uses only that $f$ has a complex derivative, not that the derivative is continuous.

:::{prf:theorem} Cauchy's integral theorem for an annulus
:label: thm-cauchy-annulus

Let $0<r<R$, and let $f\colon\{z\in\mathbb{C}:r\le|z-c|\le R\}\to E$ be a continuous function that is holomorphic on the open annulus $\{z:r<|z-c|<R\}$ except at finitely many points. Then
$$
\oint_{|z-c|=R}f(z)\,dz=\oint_{|z-c|=r}f(z)\,dz.
$$
:::

:::{prf:proof}
We can assume that $c=0$. Let $Q$ be the closed rectangle of the points $x+iy$ with $\log r\le x\le\log R$ and $0\le y\le2\pi$, and let $g(w)=e^wf(e^w)$ for $w\in Q$. Since $|e^{x+iy}|=e^x$, the function $g$ is defined and continuous on $Q$, and $w\mapsto e^w$ maps the interior of $Q$ into the open annulus. This map is injective on the interior of $Q$ ({prf:ref}`prop-complex-exponential`(4)). So $g$ is holomorphic on the interior of $Q$ except at finitely many points, and $\int_{\partial Q}g(w)\,dw=0$ by {prf:ref}`thm-cauchy-goursat-rectangle`. As $g(x+2\pi i)=g(x)$, the integrals along the lower and the upper side of $Q$ cancel. What is left is
$$
\begin{aligned}
0&=\int_0^{2\pi}f(Re^{iy})\,iRe^{iy}\,dy-\int_0^{2\pi}f(re^{iy})\,ire^{iy}\,dy\\
&=\oint_{|z|=R}f(z)\,dz-\oint_{|z|=r}f(z)\,dz.
\end{aligned}
$$
:::

:::{prf:theorem} Cauchy's integral theorem for a disc
:label: thm-cauchy-disc

Let $f\colon\overline B(c,R)\to E$ be a continuous function that is holomorphic on $B(c,R)$ except at finitely many points. Then
$$
\oint_{|z-c|=R}f(z)\,dz=0.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-cauchy-annulus` the integral is equal to the integral over the circle $|z-c|=r$ for every $r\in(0,R)$. By {prf:ref}`prop-path-integral-properties`(1) the norm of this integral is at most $2\pi r\max_{\overline B(c,R)}\|f\|$, which tends to $0$ as $r\to0$.
:::

## Cauchy's integral formula

:::{prf:theorem} Cauchy's integral formula
:label: thm-cauchy-integral-formula

Let $f\colon\overline B(c,R)\to E$ be a continuous function that is holomorphic on $B(c,R)$. Then for every $z\in B(c,R)$
$$
f(z)=\frac1{2\pi i}\oint_{|w-c|=R}\frac{f(w)}{w-z}\,dw.
$$
:::

:::{prf:proof}
Let $g(w)=\frac{f(w)-f(z)}{w-z}$ for $w\in\overline B(c,R)\setminus\{z\}$, and let $g(z)=f'(z)$. Then $g$ is continuous on $\overline B(c,R)$ and holomorphic on $B(c,R)\setminus\{z\}$. By {prf:ref}`thm-cauchy-disc` its integral over the circle is $0$. Therefore
$$
\oint_{|w-c|=R}\frac{f(w)}{w-z}\,dw=\oint_{|w-c|=R}\frac{f(z)}{w-z}\,dw=2\pi i\,f(z)
$$
by {prf:ref}`prop-circle-integral-powers`.
:::

:::{prf:corollary} Mean value property
:label: cor-holomorphic-mean-value

Let $f\colon\overline B(c,R)\to E$ be a continuous function that is holomorphic on $B(c,R)$. Then
$$
f(c)=\frac1{2\pi}\int_0^{2\pi}f(c+Re^{it})\,dt.
$$
:::

:::{prf:proof}
This is {prf:ref}`thm-cauchy-integral-formula` for $z=c$, because $\frac{iRe^{it}}{Re^{it}}=i$.
:::

:::{prf:proposition} Integrals of Cauchy type
:label: prop-cauchy-type-integral

Let $g$ be a continuous function on the circle $\{w:|w-c|=R\}$ with values in $E$, and let
$$
F(z)=\frac1{2\pi i}\oint_{|w-c|=R}\frac{g(w)}{w-z}\,dw\qquad\text{for }z\in B(c,R).
$$
Let $z_0\in B(c,R)$ and $\delta=R-|z_0-c|$. Then for $|z-z_0|<\delta$
$$
F(z)=\sum_{n=0}^\infty(z-z_0)^n\,a_n\qquad\text{with}\qquad a_n=\frac1{2\pi i}\oint_{|w-c|=R}\frac{g(w)}{(w-z_0)^{n+1}}\,dw.
$$
So $F$ is holomorphic on $B(c,R)$, and it has derivatives of all orders with $F^{(n)}(z_0)=n!\,a_n$.
:::

:::{prf:proof}
Let $|z-z_0|<\delta$. For $|w-c|=R$ we have $|w-z_0|\ge\delta$. So the geometric series
$$
\frac1{w-z}=\frac1{(w-z_0)-(z-z_0)}=\sum_{n=0}^\infty\frac{(z-z_0)^n}{(w-z_0)^{n+1}}
$$
converges uniformly in $w$ on the circle. As $g$ is bounded, we can multiply by $g(w)$ and integrate term by term ({prf:ref}`prop-path-integral-properties`(2)). This gives the formula for $F(z)$. By {prf:ref}`thm-cauchy-hadamard`(2) the radius of convergence of the power series is at least $\delta$, and the last claim follows from {prf:ref}`thm-power-series-derivative`.
:::

:::{prf:theorem} Holomorphic functions are analytic
:label: thm-holomorphic-analytic

Let $f\colon U\to E$ be holomorphic.

1. The function $f$ has complex derivatives of all orders on $U$. In particular $f'$ is holomorphic, and hence continuous.
1. If $B(c,R)\subseteq U$ with $0<R\le\infty$, then the Taylor series of $f$ at $c$ converges to $f$ on this disc:
$$
f(z)=\sum_{n=0}^\infty\frac{(z-c)^n}{n!}f^{(n)}(c)\qquad\text{for }z\in B(c,R).
$$

So a function on $U$ is holomorphic if and only if it is analytic.
:::

:::{prf:proof}
Let $B(c,R)\subseteq U$ and $0<r<R$. By {prf:ref}`thm-cauchy-integral-formula`, applied to the closed disc $\overline B(c,r)$, the function $f$ is on $B(c,r)$ an integral of Cauchy type over the circle $|w-c|=r$. So it has derivatives of all orders on $B(c,r)$, and the formula in (2) holds for $|z-c|<r$ by {prf:ref}`prop-cauchy-type-integral` with $z_0=c$. The coefficients do not depend on $r$, and $r<R$ is arbitrary. Every point of $U$ is the centre of a disc in $U$, so this proves (1) and (2). By (2) holomorphic functions are analytic, and analytic functions are holomorphic by {prf:ref}`thm-power-series-derivative`.
:::

In particular every entire function is the sum of a power series that converges on the whole plane. The disc in (2) can be the largest disc with centre $c$ in $U$. For instance, the Taylor series of $\frac1{1+z^2}$ at $0$ has radius of convergence $1$, although the function is infinitely differentiable on the whole real line: the function is holomorphic on $\mathbb{C}\setminus\{i,-i\}$ and unbounded near the points $\pm i$. For a function of a real variable, derivatives of all orders are not enough: {prf:ref}`ex-taylor`(3) gives a function of class $C^\infty$ that is not the sum of its Taylor series.

:::{prf:theorem} Cauchy's integral formula for derivatives
:label: thm-cauchy-formula-derivatives

Let $f\colon\overline B(c,R)\to E$ be a continuous function that is holomorphic on $B(c,R)$. Then for all $n\ge0$ and $z\in B(c,R)$
$$
f^{(n)}(z)=\frac{n!}{2\pi i}\oint_{|w-c|=R}\frac{f(w)}{(w-z)^{n+1}}\,dw.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-cauchy-integral-formula` the function $f$ is on $B(c,R)$ the function $F$ of {prf:ref}`prop-cauchy-type-integral` for $g=f$. The claim is the last statement of this proposition, with $z_0=z$.
:::

## Primitives and Morera's theorem

:::{prf:definition} Primitive
:label: def-complex-primitive

A *primitive* of a function $f\colon U\to E$ is a holomorphic function $F\colon U\to E$ with $F'=f$.
:::

:::{prf:theorem} Primitives on a disc
:label: thm-primitive-disc

Let $B$ be an open disc in $\mathbb{C}$.

1. Let $f\colon B\to E$ be a continuous function with $\int_{\partial Q}f(z)\,dz=0$ for every closed rectangle $Q\subseteq B$. Then $f$ has a primitive on $B$.
1. Every holomorphic function $f\colon B\to E$ has a primitive on $B$, and $\int_\gamma f(z)\,dz=0$ for every closed path $\gamma$ in $B$.

:::

:::{prf:proof}
(1) Let $c=a_0+ib_0$ be the centre of $B$. For $z=x+iy\in B$ let
$$
F(z)=\int_{a_0}^xf(s+ib_0)\,ds+i\int_{b_0}^yf(x+it)\,dt,
$$
where $\int_{a_0}^x=-\int_x^{a_0}$ for $x<a_0$. The points at which $f$ is evaluated are at most as far from $c$ as $z$, so they belong to $B$. Let $z\in B$, and let $h=h_1+ih_2$ be so small that $B(z,2|h|)\subseteq B$. The points $x+ib_0$, $x+h_1+ib_0$, $x+h_1+iy$, and $x+iy$ belong to $B$, and so does the rectangle with these corners, because $B$ is convex. The integral of $f$ over its boundary is $0$, also when the rectangle is degenerate:
$$
\begin{aligned}
&\int_x^{x+h_1}f(s+ib_0)\,ds+i\int_{b_0}^yf(x+h_1+it)\,dt\\
&\qquad=i\int_{b_0}^yf(x+it)\,dt+\int_x^{x+h_1}f(s+iy)\,ds.
\end{aligned}
$$
We use this in the difference of $F(z+h)$ and $F(z)$ and get
$$
F(z+h)-F(z)=\int_x^{x+h_1}f(s+iy)\,ds+i\int_y^{y+h_2}f(x+h_1+it)\,dt.
$$
If $f$ is replaced by the constant $f(z)$, then the right-hand side is $hf(z)$. The points at which $f$ is evaluated have distance at most $|h|$ from $z$. So
$$
\|F(z+h)-F(z)-hf(z)\|\le2|h|\sup_{|\zeta-z|\le|h|}\|f(\zeta)-f(z)\|.
$$
Since $f$ is continuous at $z$, this proves $F'(z)=f(z)$.

(2) By {prf:ref}`thm-cauchy-goursat-rectangle` the function $f$ satisfies the condition of (1), so it has a primitive $F$. The derivative $F'=f$ is continuous, and the claim on the integrals follows from {prf:ref}`prop-path-integral-properties`(3).
:::

On an open set that is not a disc, a holomorphic function need not have a primitive. The function $\frac1z$ on $\mathbb{C}\setminus\{0\}$ has none, because its integral over the circle $|z|=1$ is $2\pi i$.

:::{prf:theorem} Morera's theorem
:label: thm-morera

A continuous function $f\colon U\to E$ is holomorphic if and only if $\int_{\partial Q}f(z)\,dz=0$ for every closed rectangle $Q\subseteq U$.
:::

:::{prf:proof}
If $f$ is holomorphic, then the integrals are $0$ by {prf:ref}`thm-cauchy-goursat-rectangle`. Conversely assume that they are $0$, and let $B\subseteq U$ be an open disc. By {prf:ref}`thm-primitive-disc`(1) the function $f$ has a primitive $F$ on $B$, so $F'=f$. By {prf:ref}`thm-holomorphic-analytic`(1) the derivative of a holomorphic function is holomorphic. So $f$ is holomorphic on $B$, and hence on $U$.
:::

% history

Whittaker and Watson trace the integral theorem to a memoir of Cauchy of 1825 (Section 5.2 of
{cite}`WhittakerWatson1920`). They note that Cauchy assumed that the derivative is continuous, and
that a proof of Riemann made an equivalent assumption. Goursat removed this assumption. In a note
of 1900 he says that his proof of 1884 did not use the continuity of the derivative, and he
supplies, by a repeated subdivision of the region, the lemma that makes the existence of the
derivative sufficient (pp. 14–16 of {cite}`Goursat1900`). According to Whittaker and Watson, his
first proof assumed that the function is uniformly differentiable (p. 85 of
{cite}`WhittakerWatson1920`). Part (a) of the proof of {prf:ref}`thm-cauchy-goursat-rectangle`
also uses a repeated subdivision.

For the converse, that a continuous function whose integrals over closed curves are zero is
analytic (compare {prf:ref}`thm-morera`), Whittaker and Watson refer to Morera, in 1889, and to
Osgood, in 1896 (Section 5.2, p. 87 of {cite}`WhittakerWatson1920`). According to the same book,
the proof of the Taylor expansion by the integral formula is due to Cauchy (Section 5.4 of
{cite}`WhittakerWatson1920`).

For functions with values in a Fréchet space, Rudin deduces the integral theorem and the integral
formula from the case of complex-valued functions by means of continuous linear functionals
(Theorem 3.31 of {cite}`Rudin1991`). Here the proofs are given directly for functions with values
in a Banach space. {prf:ref}`thm-cauchy-annulus` is deduced from
{prf:ref}`thm-cauchy-goursat-rectangle` by means of the exponential function, as in Mathlib. The
textbook of Lebl obtains the integral formula from the integral theorem for star-shaped open sets,
and it also proves the versions for general closed curves in terms of winding numbers and
homotopies (Chapters 3 and 4 of {cite}`Lebl2026`). The version for homotopic curves is
{prf:ref}`cor-homotopy-form-of-cauchy-theorem`.

% formalisation-note

The integral theorem and the integral formula are formalised in Mathlib by Yury Kudryashov, in the files `Mathlib/MeasureTheory/Integral/CircleIntegral.lean` and `Mathlib/Analysis/Complex/CauchyIntegral.lean`. They are proved there from a version of the divergence theorem for functions whose derivative need not be continuous, and they allow a countable set of points at which the function is only continuous. The circle integral of Mathlib is defined for every function, and it has the value $0$ if the function is not integrable over the circle. Primitives and Morera's theorem are in the file `Mathlib/Analysis/Complex/HasPrimitives.lean` by Ian Jauslin, Alex Kontorovich, and Oliver Nash. For differential forms, the integral along a path is defined by Yury Kudryashov in the file `Mathlib/MeasureTheory/Integral/CurveIntegral/Basic.lean`, and these integrals are treated on [](#sec-curve-integrals). Means over circles are in the file `Mathlib/MeasureTheory/Integral/CircleAverage.lean` by Stefan Kebekus. The properties of {prf:ref}`prop-path-integral-properties` for arbitrary paths are in Tau Ceti, in the folder `TauCeti/Analysis/Contour/Curve` by the Tau Ceti contributors, and they include the claim on closed paths in {prf:ref}`thm-primitive-disc`.
