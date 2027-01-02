(sec-gaussian-quadrature)=
# Gaussian quadrature

A quadrature formula approximates an integral by a finite sum of values of the function, each multiplied by a number that is called its
weight. The midpoint rule, the trapezoidal rule, and Simpson's rule use equally spaced points. The Gaussian quadrature formula chooses the
points in the best way: with $n$ points it is exact for all polynomials of degree at most $2n-1$, and no formula with $n$ points is exact
for all polynomials of degree $2n$.

For example, $f(-1/\sqrt3)+f(1/\sqrt3)$ is the Gaussian formula with two points for the integral $\int_{-1}^1f(x)\,dx$. For $f=1$, $x$,
$x^2$, and $x^3$ it gives $2$, $0$, $\frac23$, and $0$, which are the integrals. For $f(x)=e^x$ it gives $2.3427$, where the integral is
$e-e^{-1}=2.3504$. The trapezoidal rule, which also uses two values, gives $e+e^{-1}=3.0862$.

This page contains:

* quadrature formulas, their degree of exactness, and the formulas that come from interpolation ({prf:ref}`def-quadrature-formula`
  and {prf:ref}`prop-interpolatory-quadrature`);
* the formulas with equally spaced points: the midpoint rule, Simpson's rule, and the Newton–Cotes formulas
  ({prf:ref}`def-newton-cotes-formulas` and {prf:ref}`prop-newton-cotes-formulas`), and the errors of the first two
  ({prf:ref}`thm-error-of-the-midpoint-and-simpson-rules`);
* the Gaussian formulas: existence, uniqueness, and weights ({prf:ref}`thm-gaussian-quadrature`), the error
  ({prf:ref}`thm-error-of-gaussian-quadrature`), convergence ({prf:ref}`thm-convergence-of-gaussian-quadrature`), and the computation from
  a symmetric matrix ({prf:ref}`prop-gaussian-quadrature-jacobi-matrix`);
* the formulas for the weight $(1-x^2)^{-1/2}$ ({prf:ref}`thm-gauss-chebyshev-quadrature`) and the formulas that use one end point or both
  end points ({prf:ref}`thm-gauss-radau-lobatto-quadrature`);
* the formulas with few points on $[-1,1]$ ({prf:ref}`ex-gauss-legendre-quadrature`).

**Conventions.** As on [](#sec-orthogonal-polynomials), $\mu$ is a measure on the Borel sets of $\mathbb{R}$ with
$\int|x|^n\,d\mu(x)<\infty$ for all $n\ge0$, and $\mu(\mathbb{R}\setminus F)>0$ for every finite set $F$. So $0<\mu(\mathbb{R})<\infty$. Let $I$ be the
smallest closed interval with $\mu(\mathbb{R}\setminus I)=0$, and for $n\ge0$ let $\mathcal P_n$ be the space of the polynomials of degree at most $n$ with
complex coefficients. Let $\mathcal P_{-1}=\{0\}$. We write $p_n$ for the monic orthogonal polynomial of degree $n$ for $\mu$, and $\varphi_n=p_n/\|p_n\|$
for the orthonormal one ({prf:ref}`thm-existence-orthogonal-polynomials`). Both have real coefficients. The most important case is the
*Lebesgue measure on* $[a,b]$, where $a<b$ are real numbers and $\int f\,d\mu=\int_a^bf(x)\,dx$. A function on $[a,b]$ is of class $C^k$ if it has
continuous derivatives up to the order $k$, which are one-sided at the end points.

(sec-quadrature-formulas)=
## Quadrature formulas and interpolation

:::{prf:definition} Quadrature formula
:label: def-quadrature-formula

Let $n\ge1$. A *quadrature formula* with $n$ *nodes* is a pair of a sequence $x_1<x_2<\dots<x_n$ of real numbers, the nodes, and a sequence
$w_1,\dots,w_n$ of real numbers, the *weights*. We write

$$
Q(f)=\sum_{i=1}^nw_i\,f(x_i)
$$

for every function $f$ that is defined at the nodes, and $Q$ also for the formula.

The formula has *degree of exactness* at least $m$ for $\mu$, where $m\ge0$, if $Q(p)=\int p\,d\mu$ for all $p\in\mathcal P_m$. The largest such number
$m$ is its degree of exactness. The formula is *interpolatory* for $\mu$ if

$$
w_i=\int\ell_i\,d\mu\quad(1\le i\le n),\qquad\ell_i(x)=\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}.
$$
:::

So for all given nodes there is exactly one interpolatory formula.

:::{prf:proposition} Degree of exactness and orthogonality
:label: prop-interpolatory-quadrature

Let $Q$ be a quadrature formula with the nodes $x_1,\dots,x_n$, and let $\omega(x)=(x-x_1)\dotsm(x-x_n)$.

1. $Q$ is interpolatory for $\mu$ if and only if its degree of exactness is at least $n-1$. Then $Q(f)=\int p\,d\mu$ for every function $f$ that is
   defined at the nodes, where $p\in\mathcal P_{n-1}$ is the polynomial with $p(x_i)=f(x_i)$ for all $i$.
1. Let $k\ge0$. The degree of exactness of $Q$ is at least $n-1+k$ if and only if $Q$ is interpolatory and $\int\omega q\,d\mu=0$ for all
   $q\in\mathcal P_{k-1}$.
1. The degree of exactness of $Q$ is at most $2n-1$.
:::

:::{prf:proof}
(1) We have $\ell_i(x_j)=0$ for $j\ne i$ and $\ell_i(x_i)=1$, so $Q(\ell_i)=w_i$. The polynomial $\ell_i$ has the degree $n-1$. So if $Q$ has degree of
exactness at least $n-1$, then $w_i=\int\ell_i\,d\mu$. Conversely, let $Q$ be interpolatory, let $f$ be defined at the nodes, and let
$p=\sum_if(x_i)\,\ell_i$. This is the polynomial in $\mathcal P_{n-1}$ with the values $f(x_i)$ at the nodes ({prf:ref}`thm-lagrange-interpolation`,
applied to the real and imaginary parts), and $\int p\,d\mu=\sum_if(x_i)\,w_i=Q(f)$. If $f\in\mathcal P_{n-1}$, then $p=f$, and so $Q(f)=\int f\,d\mu$.

(2) Suppose that the degree is at least $n-1+k$. Then $Q$ is interpolatory by (1), and for $q\in\mathcal P_{k-1}$ we have $\omega q\in\mathcal P_{n+k-1}$ and
$\int\omega q\,d\mu=Q(\omega q)=0$, because $\omega$ vanishes at the nodes. Conversely, let $Q$ be interpolatory with the stated property, and let
$p\in\mathcal P_{n-1+k}$. Division by $\omega$ gives $p=\omega q+r$ with $q\in\mathcal P_{k-1}$ and $r\in\mathcal P_{n-1}$. So by (1)

$$
\int p\,d\mu=\int r\,d\mu=Q(r)=Q(p),
$$

because $p$ and $r$ have the same values at the nodes.

(3) The polynomial $\omega^2$ has the degree $2n$, and $Q(\omega^2)=0$. But $\omega^2>0$ outside of the finite set of the nodes, so $\int\omega^2\,d\mu>0$.
:::

(sec-newton-cotes)=
## Formulas with equally spaced nodes

The trapezoidal sums $T_N(f)$ and their error are the subject of [](#sec-trapezoidal-rule).

:::{prf:definition} Newton–Cotes formulas, midpoint rule, and Simpson's rule
:label: def-newton-cotes-formulas

Let $a<b$ be real numbers.

1. Let $m\ge1$. The *Newton–Cotes formula* with $m+1$ nodes on $[a,b]$ is the interpolatory quadrature formula for the Lebesgue measure on
   $[a,b]$ with the nodes $a+\frac im(b-a)$ for $0\le i\le m$. It is also called the *closed* Newton–Cotes formula, because it uses the end points.
1. Let $N\ge1$ be an integer, let $h=\frac{b-a}N$, and let $x_k=a+kh$ for $0\le k\le N$. For a function $f$ on $[a,b]$ the *composite midpoint
   rule* and the *composite Simpson rule* with $N$ parts are

   $$
   \begin{aligned}
   M_N(f)&=h\sum_{k=1}^Nf\Bigl(\frac{x_{k-1}+x_k}2\Bigr),\\
   S_N(f)&=\frac h6\sum_{k=1}^N\Bigl(f(x_{k-1})+4f\Bigl(\frac{x_{k-1}+x_k}2\Bigr)+f(x_k)\Bigr).
   \end{aligned}
   $$

   For $N=1$ they are the *midpoint rule* $M_1(f)=(b-a)\,f\bigl(\frac{a+b}2\bigr)$ and *Simpson's rule*, or the *Cavalieri–Simpson rule*,

   $$
   S_1(f)=\frac{b-a}6\Bigl(f(a)+4f\Bigl(\frac{a+b}2\Bigr)+f(b)\Bigr).
   $$
:::

:::{prf:proposition} Newton–Cotes formulas
:label: prop-newton-cotes-formulas

Let $m\ge1$.

1. The Newton–Cotes formula with $m+1$ nodes on $[a,b]$ is

   $$
   Q(f)=(b-a)\sum_{i=0}^mc_i\,f\Bigl(a+\frac im(b-a)\Bigr),\qquad c_i=\frac1m\int_0^m\prod_{j\ne i}\frac{t-j}{i-j}\,dt .
   $$

   The numbers $c_i$ are rational and do not depend on $a$ and $b$. We have $c_{m-i}=c_i$ and $c_0+\dots+c_m=1$.
1. Its degree of exactness is at least $m$, and at least $m+1$ if $m$ is even.
1. The numbers $c_0,\dots,c_m$ are

   $$
   \begin{aligned}
   &\tfrac12,\tfrac12\ \ (m=1),&&\tfrac16,\tfrac23,\tfrac16\ \ (m=2),\\
   &\tfrac18,\tfrac38,\tfrac38,\tfrac18\ \ (m=3),\qquad&&\tfrac7{90},\tfrac{16}{45},\tfrac2{15},\tfrac{16}{45},\tfrac7{90}\ \ (m=4).
   \end{aligned}
   $$

   So the formula is the trapezoidal rule $T_1$ for $m=1$ and Simpson's rule $S_1$ for $m=2$. For $m=8$ the number $c_2$ is negative.
1. Let $N\ge1$. For every function on $[a,b]$ the values $T_N$, $M_N$, and $S_N$ of the composite rules satisfy

   $$
   T_{2N}=\frac{T_N+M_N}2,\qquad S_N=\frac{T_N+2M_N}3=\frac{4T_{2N}-T_N}3.
   $$
:::

:::{prf:proof}
(1) The formula for $c_i$ follows from the definition of the weights by the substitution $x=a+\frac tm(b-a)$. The product is a polynomial in $t$ with
rational coefficients, so $c_i$ is rational. The substitution $t=m-s$ changes the factor with the index $j$ for $c_{m-i}$ into the factor with
the index $m-j$ for $c_i$, so $c_{m-i}=c_i$. The formula is exact for the constant $1$, so the sum is $1$.

(2) The degree is at least $m$ by {prf:ref}`prop-interpolatory-quadrature`(1), because there are $m+1$ nodes. Let $m$ be even, let
$c=\frac{a+b}2$, and let $g(x)=(x-c)^{m+1}$. Then $g(2c-x)=-g(x)$, and so $\int_a^bg(x)\,dx=0$. The nodes and the weights are symmetric with respect to
$c$ by (1), so $Q(g)=0$ as well. Since $\mathcal P_{m+1}$ is spanned by $\mathcal P_m$ and $g$, the formula is exact on $\mathcal P_{m+1}$.

(3) For $m\le4$ let $c_0,\dots,c_m$ be the given numbers. By (1) and by uniqueness of the interpolatory formula it suffices that the formula with these numbers is exact on
$\mathcal P_m$. For this we take $[a,b]=[-1,1]$ and divide by $2$. By symmetry only the powers $x^k$ with $k\le m$ even have to be considered, whose mean over
$[-1,1]$ is $\frac1{k+1}$. The sums are $1$ for $k=0$. For $k=2$ they are $\frac16+\frac16=\frac13$ if $m=2$, $\frac28+\frac68\cdot\frac19=\frac13$ if $m=3$,
and $\frac{14}{90}+\frac{32}{45}\cdot\frac14=\frac13$ if $m=4$. For $k=4$ and $m=4$ the sum is $\frac{14}{90}+\frac{32}{45}\cdot\frac1{16}=\frac15$.

For $m=8$ we have $\prod_{j\ne2}(2-j)=2\cdot1\cdot(-1)(-2)\dotsm(-6)=1440$. With $s=t-4$ the product of the factors $t-j$ for $j\ne2$ is

$$
s(s-2)(s^2-1)(s^2-9)(s^2-16).
$$

The part that is odd in $s$ has the integral $0$ over $[-4,4]$, so

$$
c_2=\frac2{8\cdot1440}\int_0^4(s^8-26s^6+169s^4-144s^2)\,ds=-\frac{464}{14175}.
$$

(4) The first formula is {prf:ref}`prop-rules-for-trapezoidal-sums`(3). In $S_N(f)$ the values at the points $x_k$ together give
$\frac13T_N(f)$, and those at the midpoints give $\frac23M_N(f)$. The last formula follows from the first one.
:::

:::{prf:theorem} Errors of the midpoint rule and of Simpson's rule
:label: thm-error-of-the-midpoint-and-simpson-rules

Let $f\colon[a,b]\to\mathbb{R}$, let $N\ge1$, and let $h=\frac{b-a}N$.

1. If $f$ is of class $C^2$, then there is $\eta\in[a,b]$ with

   $$
   \int_a^bf(x)\,dx-M_N(f)=\frac{b-a}{24}\,h^2f''(\eta)=\frac{(b-a)^3}{24N^2}\,f''(\eta).
   $$

1. If $f$ is of class $C^4$, then there is $\eta\in[a,b]$ with

   $$
   \int_a^bf(x)\,dx-S_N(f)=-\frac{b-a}{2880}\,h^4f^{(4)}(\eta)=-\frac{(b-a)^5}{2880N^4}\,f^{(4)}(\eta).
   $$
:::

:::{prf:proof}
First let $N=1$, so that $h=b-a$, and let $c=\frac{a+b}2$.

(1) Let $p(x)=f(c)+f'(c)(x-c)$. Then $\int_a^bp(x)\,dx=(b-a)f(c)=M_1(f)$. Let $u$ and $v$ be the minimum and the maximum of $f''$. By
{prf:ref}`thm-hermite-interpolation-error` for the nodes $c,c$ we have $\frac u2(x-c)^2\le f(x)-p(x)\le\frac v2(x-c)^2$ for all $x\in[a,b]$. As
$\int_a^b(x-c)^2\,dx=\frac{h^3}{12}$, integration gives

$$
\frac{h^3}{24}\,u\le\int_a^bf(x)\,dx-M_1(f)\le\frac{h^3}{24}\,v.
$$

(2) Let $p\in\mathcal P_3$ be the polynomial with $p(a)=f(a)$, $p(c)=f(c)$, $p'(c)=f'(c)$, and $p(b)=f(b)$ ({prf:ref}`thm-hermite-interpolation`). By
{prf:ref}`prop-newton-cotes-formulas`(2) Simpson's rule is exact for $p$, so $S_1(f)=S_1(p)=\int_a^bp(x)\,dx$. Let $u$ and $v$ be the
minimum and the maximum of $f^{(4)}$, and let $g(x)=(x-a)(b-x)(x-c)^2\ge0$. By {prf:ref}`thm-hermite-interpolation-error` for the nodes $a,c,c,b$ we have
$-\frac v{24}g\le f-p\le-\frac u{24}g$ on $[a,b]$. With $x=c+s$ and $l=\frac h2$ we get

$$
\int_a^bg(x)\,dx=\int_{-l}^l(l^2-s^2)\,s^2\,ds=\frac{4l^5}{15}=\frac{h^5}{120},
$$

and so

$$
-\frac{h^5}{2880}\,v\le\int_a^bf(x)\,dx-S_1(f)\le-\frac{h^5}{2880}\,u .
$$

For general $N$ we add these inequalities for the intervals $[x_{k-1},x_k]$, where $u$ and $v$ may be replaced by the minimum and the maximum on
$[a,b]$. So the error of $M_N$ lies between $\frac{Nh^3}{24}u$ and $\frac{Nh^3}{24}v$, and that of $S_N$ between $-\frac{Nh^5}{2880}v$ and
$-\frac{Nh^5}{2880}u$. Since $Nh=b-a$, and since $f''$ and $f^{(4)}$ take all values between their minimum and their maximum
({prf:ref}`thm-intermediate-value-order`), the two formulas follow.
:::

By {prf:ref}`thm-error-of-the-trapezoidal-rule` the error of the trapezoidal rule is $-\frac{b-a}{12}h^2f''(\eta)$. So for a function whose second
derivative is nearly constant the midpoint rule has half of this error, with the other sign. The combination $S_N=\frac13(T_N+2M_N)$ removes both.

(sec-gaussian-formulas)=
## The Gaussian formulas

:::{prf:theorem} Gaussian quadrature
:label: thm-gaussian-quadrature

Let $n\ge1$. There is exactly one quadrature formula $G_n$ with $n$ nodes whose degree of exactness for $\mu$ is $2n-1$. It is called the
*Gaussian quadrature formula* with $n$ nodes for $\mu$. Its nodes $x_1,\dots,x_n$ are the zeros of the orthogonal polynomial $p_n$. They are interior
points of $I$. Its weights are

$$
w_i=\int\ell_i\,d\mu=\int\ell_i^2\,d\mu=\Bigl(\sum_{k=0}^{n-1}\varphi_k(x_i)^2\Bigr)^{-1}>0,\qquad\text{and}\qquad\sum_{i=1}^nw_i=\mu(\mathbb{R}).
$$
:::

:::{prf:proof}
Let $Q$ be a quadrature formula with the nodes $x_1,\dots,x_n$, and let $\omega=(x-x_1)\dotsm(x-x_n)$. By
{prf:ref}`prop-interpolatory-quadrature`, the degree of exactness of $Q$ is $2n-1$ if and only if $Q$ is interpolatory and
$\int\omega q\,d\mu=0$ for all $q\in\mathcal P_{n-1}$. As $\omega$ is monic of degree $n$, the second condition means that $\omega=p_n$
({prf:ref}`thm-existence-orthogonal-polynomials`(2) and (3)). So the nodes have to be the zeros of $p_n$, and the weights are then determined. This
proves uniqueness. By {prf:ref}`thm-zeros-orthogonal-polynomials` the polynomial $p_n$ has $n$ different real zeros, which are interior points of $I$, so the
formula exists.

Since $\ell_i^2\in\mathcal P_{2n-2}$, we have $\int\ell_i^2\,d\mu=G_n(\ell_i^2)=w_i$, and this is positive because $\ell_i$ has only finitely many zeros. Let
$K=\sum_{k=0}^{n-1}\varphi_k(x_i)\,\varphi_k$. By {prf:ref}`thm-existence-orthogonal-polynomials`(2) the polynomial $\ell_i\in\mathcal P_{n-1}$ is
$\sum_{k<n}c_k\varphi_k$ with $c_k=\int\ell_i\varphi_k\,d\mu$. So

$$
\int\ell_iK\,d\mu=\sum_{k=0}^{n-1}c_k\,\varphi_k(x_i)=\ell_i(x_i)=1 .
$$

But $\ell_iK\in\mathcal P_{2n-2}$, so the integral is also $G_n(\ell_iK)=w_iK(x_i)$. Hence $w_iK(x_i)=1$. Finally $\sum_iw_i=G_n(1)=\mu(\mathbb{R})$.
:::

For the Lebesgue measure on $[-1,1]$ the nodes are the zeros of the Legendre polynomial $P_n$ ({prf:ref}`thm-legendre-polynomials`), and $G_n$ is
called the *Gauss–Legendre formula*.

:::{prf:theorem} Error of Gaussian quadrature
:label: thm-error-of-gaussian-quadrature

1. Let $[a,b]$ be a compact interval with $I\subseteq[a,b]$, and let $f\colon[a,b]\to\mathbb{R}$ be of class $C^{2n}$. Then there is $\eta\in[a,b]$ with

   $$
   \int f\,d\mu-G_n(f)=\frac{f^{(2n)}(\eta)}{(2n)!}\int p_n^2\,d\mu .
   $$

1. Let $x_1,\dots,x_n$ and $w_1,\dots,w_n$ be the nodes and the weights of the Gauss–Legendre formula on $[-1,1]$, and let $a<b$. The Gaussian
   quadrature formula for the Lebesgue measure on $[a,b]$ has the nodes $\frac{a+b}2+\frac{b-a}2x_i$ and the weights $\frac{b-a}2w_i$. For
   $f\colon[a,b]\to\mathbb{R}$ of class $C^{2n}$ its error is

   $$
   \frac{(b-a)^{2n+1}\,(n!)^4}{(2n+1)\,\bigl((2n)!\bigr)^3}\,f^{(2n)}(\eta)\qquad\text{with }\eta\in[a,b].
   $$
:::

:::{prf:proof}
(1) The nodes $x_1,\dots,x_n$ of $G_n$ lie in $I$. Let $p\in\mathcal P_{2n-1}$ be the real polynomial with $p(x_i)=f(x_i)$ and $p'(x_i)=f'(x_i)$ for all $i$
({prf:ref}`thm-hermite-interpolation`). Then $G_n(f)=G_n(p)=\int p\,d\mu$. Let $u$ and $v$ be the minimum and the maximum of $f^{(2n)}$ on $[a,b]$. By
{prf:ref}`thm-hermite-interpolation-error` for the nodes $x_1,x_1,\dots,x_n,x_n$ we have

$$
\frac u{(2n)!}\,p_n^2\le f-p\le\frac v{(2n)!}\,p_n^2\qquad\text{on }[a,b].
$$

So $\int(f-p)\,d\mu=\int f\,d\mu-G_n(f)$ is the product of $\frac1{(2n)!}\int p_n^2\,d\mu$ and a number in $[u,v]$, and this number is a value of
$f^{(2n)}$ by {prf:ref}`thm-intermediate-value-order`.

(2) The substitution $x=\frac{a+b}2+\frac{b-a}2t$ maps $\mathcal P_{2n-1}$ onto itself and gives $\int_a^bf(x)\,dx=\frac{b-a}2\int_{-1}^1f\bigl(\frac{a+b}2+\frac{b-a}2t\bigr)\,dt$.
So the formula with the stated nodes and weights has degree of exactness $2n-1$, and it is the Gaussian formula by uniqueness. By
{prf:ref}`thm-legendre-polynomials`(1) the monic orthogonal polynomial on $[-1,1]$ is $\frac{2^n(n!)^2}{(2n)!}P_n$, and the integral of its square is
$\frac{2^{2n}(n!)^4}{((2n)!)^2}\cdot\frac2{2n+1}$. For $[a,b]$ this integral is multiplied by $\bigl(\frac{b-a}2\bigr)^{2n+1}$, because the monic polynomial is
multiplied by $\bigl(\frac{b-a}2\bigr)^n$. Now (1) gives the formula.
:::

The next result uses the distance $E_m(f)=\min_{p}\max_{x\in[a,b]}|f(x)-p(x)|$ of a continuous function $f\colon[a,b]\to\mathbb{R}$ to the real polynomials $p$ of degree at
most $m$ ({prf:ref}`def-best-approximation` and {prf:ref}`thm-best-approximation-existence`).

:::{prf:theorem} Convergence for continuous functions
:label: thm-convergence-of-gaussian-quadrature

Let $[a,b]$ be a compact interval with $I\subseteq[a,b]$, and let $f\colon[a,b]\to\mathbb{R}$ be continuous.

1. Let $Q$ be a quadrature formula with nodes in $[a,b]$, with weights $w_i\ge0$, and with degree of exactness at least $m\ge0$ for $\mu$. Then

   $$
   \Bigl|\int f\,d\mu-Q(f)\Bigr|\le2\,\mu(\mathbb{R})\,E_m(f).
   $$

1. $G_n(f)\to\int f\,d\mu$ for $n\to\infty$.
1. Let $[a,b]=[-1,1]$, and let $f$ be of class $C^k$ with $k\ge1$. If $2n\ge k$, then

   $$
   \Bigl|\int f\,d\mu-G_n(f)\Bigr|\le2\,\mu(\mathbb{R})\Bigl(\frac\pi2\Bigr)^k\frac{(2n-k)!}{(2n)!}\,\max_{|x|\le1}|f^{(k)}(x)|.
   $$
:::

:::{prf:proof}
(1) Let $p\in\mathcal P_m$ be a real polynomial with $|f-p|\le E_m(f)$ on $[a,b]$. Then $\int p\,d\mu=Q(p)$, and so

$$
\Bigl|\int f\,d\mu-Q(f)\Bigr|\le\int|f-p|\,d\mu+\sum_iw_i\,|f(x_i)-p(x_i)|\le\Bigl(\mu(\mathbb{R})+\sum_iw_i\Bigr)E_m(f),
$$

and $\sum_iw_i=Q(1)=\mu(\mathbb{R})$.

(2) By {prf:ref}`thm-gaussian-quadrature` we can apply (1) to $G_n$ with $m=2n-1$, and $E_{2n-1}(f)\to0$ by {prf:ref}`thm-weierstrass-approximation`.

(3) This follows from (1) with $m=2n-1$ and {prf:ref}`thm-jackson-algebraic`(2).
:::

So for functions of class $C^k$ on $[-1,1]$ the error is at most a constant times $n^{-k}$, for every $k$, with the same formula.

:::{prf:proposition} Gaussian quadrature from the Jacobi matrix
:label: prop-gaussian-quadrature-jacobi-matrix

Let $n\ge1$, and let $J_n$ be the symmetric matrix of {prf:ref}`prop-jacobi-matrix-orthogonal-polynomials`, with the entries
$a_0,\dots,a_{n-1}$ on the diagonal and $\sqrt{b_1},\dots,\sqrt{b_{n-1}}$ next to it. The nodes of $G_n$ are the eigenvalues of $J_n$. If
$v=(v_1,\dots,v_n)^{\mathsf T}\in\mathbb{R}^n$ is an eigenvector for the node $x_i$ with $v_1^2+\dots+v_n^2=1$, then the weight is $w_i=\mu(\mathbb{R})\,v_1^2$.
:::

:::{prf:proof}
The eigenvalues of $J_n$ are the zeros of $p_n$, and $u=(\varphi_0(x_i),\dots,\varphi_{n-1}(x_i))^{\mathsf T}$ is an eigenvector for $x_i$
({prf:ref}`prop-jacobi-matrix-orthogonal-polynomials`). The matrix has $n$ different eigenvalues, so its eigenspaces have dimension $1$, and $v=cu$ with
$c\in\mathbb{R}$. By {prf:ref}`thm-gaussian-quadrature` we have $1=c^2\sum_{k<n}\varphi_k(x_i)^2=c^2/w_i$. So $w_i=c^2$, and $v_1^2=c^2\varphi_0^2=w_i/\mu(\mathbb{R})$,
because $\varphi_0$ is the constant $\mu(\mathbb{R})^{-1/2}$.
:::

:::{prf:theorem} Gauss–Chebyshev formula
:label: thm-gauss-chebyshev-quadrature

Let $n\ge1$, and let $x_i=\cos\frac{(2i-1)\pi}{2n}$ for $1\le i\le n$. For every polynomial $f$ of degree at most $2n-1$ we have

$$
\int_{-1}^1\frac{f(x)}{\sqrt{1-x^2}}\,dx=\frac\pi n\sum_{i=1}^nf(x_i).
$$

So the sum on the right, with the nodes in the opposite order, is the Gaussian quadrature formula for the weight $(1-x^2)^{-1/2}$ on $(-1,1)$. All its weights are equal.
:::

:::{prf:proof}
The Chebyshev polynomials $T_0,\dots,T_{2n-1}$ are a basis of $\mathcal P_{2n-1}$, so it is enough to take $f=T_k$ with $0\le k<2n$. For $k=0$ both sides are
$\pi$. Let $k\ge1$. The left side is $0$, because $T_k$ is orthogonal to $T_0=1$ ({prf:ref}`thm-chebyshev-polynomials-orthogonal`(1)). Let
$\theta=\frac{k\pi}{2n}$, so that $0<\theta<\pi$. Then $T_k(x_i)=\cos((2i-1)\theta)$ ({prf:ref}`prop-chebyshev-polynomials`). From
$2\sin\theta\cos((2i-1)\theta)=\sin(2i\theta)-\sin((2i-2)\theta)$ we get

$$
2\sin\theta\sum_{i=1}^n\cos((2i-1)\theta)=\sin(2n\theta)=\sin(k\pi)=0,
$$

and $\sin\theta\ne0$. So the right side is $0$, too. The points $x_i$ are $n$ different numbers, and so the formula is the Gaussian one by
{prf:ref}`thm-gaussian-quadrature`.
:::

:::{prf:theorem} Gauss–Radau and Gauss–Lobatto formulas
:label: thm-gauss-radau-lobatto-quadrature

Let $a$ and $b$ be real numbers.

1. Let $n\ge1$ and $I\subseteq[a,\infty)$. There is exactly one quadrature formula with $n$ nodes, one of which is $a$, whose degree of exactness for $\mu$
   is at least $2n-2$. Its other nodes are the zeros of the orthogonal polynomial of degree $n-1$ for the measure $(x-a)\,d\mu(x)$. It is called the
   *Gauss–Radau formula* with the node $a$. If $I\subseteq(-\infty,b]$, the same holds for a formula with the node $b$ and for the measure $(b-x)\,d\mu(x)$.
1. Let $n\ge2$ and $I\subseteq[a,b]$. There is exactly one quadrature formula with $n$ nodes, two of which are $a$ and $b$, whose degree of exactness for
   $\mu$ is at least $2n-3$. Its other nodes are the zeros of the orthogonal polynomial of degree $n-2$ for the measure $(x-a)(b-x)\,d\mu(x)$. It is called the
   *Gauss–Lobatto formula*.

The nodes of these formulas lie in the smallest closed interval that contains $I$ and the prescribed nodes, and all their weights are positive.
:::

:::{prf:proof}
(1) Let $\nu$ be the measure $(x-a)\,d\mu(x)$. Since $x-a>0$ on $I\setminus\{a\}$, it satisfies the conventions of this page: it has finite moments, and $\nu(\mathbb{R}\setminus F)>0$
for every finite set $F$. Let $Q$ be a formula with the nodes $a=x_1$ and $x_2,\dots,x_n$, in any order, and let $\omega=(x-a)\,\omega_1$ with
$\omega_1=(x-x_2)\dotsm(x-x_n)$. By {prf:ref}`prop-interpolatory-quadrature`(2) with $k=n-1$, its degree of exactness is at least $2n-2$ if and only if it
is interpolatory and $\int\omega_1q\,d\nu=0$ for all $q\in\mathcal P_{n-2}$. This means that $\omega_1$ is the monic orthogonal polynomial of degree $n-1$ for $\nu$
({prf:ref}`thm-existence-orthogonal-polynomials`). By {prf:ref}`thm-zeros-orthogonal-polynomials` its zeros are $n-1$ different real numbers in the
interior of an interval that is contained in $I$, and so they are different from $a$. This proves existence and uniqueness. For the node $b$ we take $(b-x)\,d\mu(x)$.

The weight of $a$ is positive because of the polynomial $q=\omega_1^2$ of degree $2n-2$: we have $w_1q(a)=Q(q)=\int q\,d\mu>0$ and $q(a)>0$. For a node $x_i\ne a$ let
$q(x)=(x-a)\prod_{j\ne1,i}(x-x_j)^2$. Its degree is $2n-3$, it is positive on $I$ outside of a finite set, and it vanishes at all nodes except $x_i$. So
$w_iq(x_i)=\int q\,d\mu>0$, and $q(x_i)>0$.

(2) Here $\nu$ is the measure $(x-a)(b-x)\,d\mu(x)$, the nodes are $a$, $b$, and $x_3,\dots,x_n$, and $\omega=(x-a)(x-b)\,\omega_2$ with
$\omega_2=(x-x_3)\dotsm(x-x_n)$. By {prf:ref}`prop-interpolatory-quadrature`(2) with $k=n-2$ the degree of exactness is at least $2n-3$ if and only
if $Q$ is interpolatory and $\int\omega_2q\,d\nu=0$ for all $q\in\mathcal P_{n-3}$, and the proof of existence and uniqueness is the same as in (1). The
polynomials $(b-x)\,\omega_2^2$ and $(x-a)\,\omega_2^2$ of degree $2n-3$ show that the weights of $a$ and $b$ are positive. For $x_i\ne a,b$ we take
$(x-a)(b-x)\prod_{j\ge3,\,j\ne i}(x-x_j)^2$, which has the degree $2n-4$.
:::

:::{prf:example} Few nodes on the interval from $-1$ to $1$
:label: ex-gauss-legendre-quadrature

Let $\mu$ be the Lebesgue measure on $[-1,1]$. By {prf:ref}`thm-legendre-polynomials` the orthonormal polynomials are $\varphi_k=\sqrt{k+\frac12}\,P_k$ with
$P_0=1$, $P_1=x$, $P_2=\frac12(3x^2-1)$, and $P_3=\frac12(5x^3-3x)$.

1. For $n=1$ the node is $0$, and the weight is $2$. This is the midpoint rule.
1. For $n=2$ the nodes are $\pm1/\sqrt3$. At both nodes $\varphi_0^2+\varphi_1^2=\frac12+\frac32\cdot\frac13=1$, so both weights are $1$.
1. For $n=3$ the nodes are $0$ and $\pm\sqrt{3/5}$. At $0$ we have $\varphi_0^2+\varphi_1^2+\varphi_2^2=\frac12+0+\frac52\cdot\frac14=\frac98$, and at $\pm\sqrt{3/5}$ the sum is
   $\frac12+\frac32\cdot\frac35+\frac52\cdot\frac4{25}=\frac95$. So

   $$
   G_3(f)=\frac59\,f\bigl(-\sqrt{3/5}\bigr)+\frac89\,f(0)+\frac59\,f\bigl(\sqrt{3/5}\bigr).
   $$

1. The Gauss–Lobatto formula with two nodes is the trapezoidal rule, and with three nodes it is Simpson's rule $\frac13f(-1)+\frac43f(0)+\frac13f(1)$, because these have degrees of
   exactness at least $1$ and $3$. The Gauss–Radau formula with the nodes $-1$ and $x_2$ has $\int_{-1}^1(x+1)(x-x_2)\,dx=\frac23-2x_2=0$, so $x_2=\frac13$. It is
   $\frac12f(-1)+\frac32f\bigl(\frac13\bigr)$, with degree of exactness $2$.
1. For $f(x)=e^x$ the integral is $e-e^{-1}=2.350402\dots$ The values of the formulas, rounded to six decimals, are

   $$
   G_1(f)=2,\ \ G_2(f)=2.342696,\ \ G_3(f)=2.350337,\ \ S_1(f)=2.362054 .
   $$

   By {prf:ref}`thm-error-of-gaussian-quadrature`(2) the errors of $G_2$ and $G_3$ are $\frac{1}{135}e^\eta$ and $\frac1{15750}e^\eta$ with $|\eta|\le1$. Simpson's
   rule also uses three values, and its error is $-\frac1{90}e^\eta$.
:::

% history

Gauss's formula for the integral over an interval is older than its theory for general weights,
which Heine presented in his treatise on spherical harmonics. Stieltjes names this treatise as the
source of the first part of his paper of 1884 (p. 410 of {cite}`Stieltjes1884`). He considered a
weight on a bounded interval, showed that the weights of the formula are positive (Section 5, p.
416 of {cite}`Stieltjes1884`), and asked a question that according to him had not been treated
before: whether the formulas approximate the integral as closely as one likes (p. 409 of
{cite}`Stieltjes1884`). He answered it, for bounded integrable functions, for Gauss's own formula
and for the weights whose integral over every subinterval is positive (Sections 6 and 8, pp.
420–426 of {cite}`Stieltjes1884`). Szegő has the convergence for an arbitrary distribution on a
bounded interval (Theorem 15.2.3, p. 342 of {cite}`Szego1939`). Gautschi attributes the positivity
of the weights to Stieltjes, and the derivation of the formula from Hermite interpolation to
Markov (pp. 23–24 of {cite}`Gautschi2004`).

The theory is part of the book of Szegő on orthogonal polynomials {cite:p}`Szego1939`, and the
textbook of Atkinson treats it together with the trapezoidal rule, Simpson's rule, and the
Newton–Cotes formulas (Sections 5.1–5.3 of {cite}`Atkinson1989`). Atkinson also points out that
the Newton–Cotes formulas with $m\to\infty$ need not converge for a smooth function, with the
numerical example of $1/(1+x^2)$ on $[-4,4]$ (pp. 266–268 of {cite}`Atkinson1989`). The textbook
of Quarteroni, Sacco, and Saleri {cite:p}`QuarteroniSaccoSaleri2000` uses the name
Cavalieri–Simpson formula. The computation of the nodes and the weights from the eigenvalues and
eigenvectors of a symmetric matrix, and its variants for the formulas with prescribed end points,
are in the book of Gautschi (Section 3.1 of {cite}`Gautschi2004`).

% formalisation-note

The composite Simpson rule, its exactness for the polynomials of degree at most $3$, and the formula for its error are in
`TauCeti/MeasureTheory/Integral/IntervalIntegral/SimpsonRule.lean`. The exactness of the interpolatory formula with $n$ nodes on an interval for the
polynomials of degree less than $n$ is in `TauCeti/Analysis/Polynomial/Integral.lean`, and a formula for the error of an arbitrary quadrature formula on an
interval is in the file `PeanoKernel.lean` next to the one on Simpson's rule. The bound for the error of the midpoint rule is in `TauCeti/Analysis/Calculus/Taylor/LipschitzDeriv.lean`, and the
convergence of the Gaussian formulas for the weight $(1-x^2)^{-1/2}$ and continuous functions is in the file `Arcsine.lean` of the folder on the Chebyshev polynomials. These files are by the Tau Ceti
contributors. Mathlib has the Gauss–Chebyshev formula in the file `ChebyshevGauss.lean` of its folder on the Chebyshev polynomials. No declaration was found for the Gaussian formula of a general measure, for
the weights of the Newton–Cotes formulas with more than three nodes, or for the formulas with prescribed end points.
