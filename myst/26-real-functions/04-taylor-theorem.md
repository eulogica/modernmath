(sec-taylor-theorem)=
# Taylor's theorem

Taylor's theorem approximates a function that has $n$ derivatives near a point by a polynomial of degree at most $n$ and describes the
error. The coefficients of the polynomial are given by the derivatives of the function at the point. For example, near $0$ the function
$\sin t$ is approximated by $t-\frac{t^3}6$, with an error of at most $\frac{|t|^5}{120}$. The theorem yields the usual test for maxima and
minima by means of the second derivative, and it shows that many functions are the sums of their Taylor series.

This page contains the following statements.

* {prf:ref}`def-higher-derivatives` and {prf:ref}`def-taylor-polynomial`: higher derivatives and Taylor polynomials.
* {prf:ref}`prop-taylor-polynomial-derivatives`: the derivatives of the Taylor polynomial, also with respect to the centre.
* {prf:ref}`thm-taylor-peano`: the error is of smaller order than the $n$-th power of the distance from the point, if the
  function is $n$ times differentiable there.
* {prf:ref}`thm-taylor-lagrange`: Lagrange's form and Cauchy's form of the remainder, for real functions.
* {prf:ref}`thm-taylor-bound`: a bound for the remainder, for functions with values in a normed space, and a condition under
  which the Taylor series converges to the function.
* {prf:ref}`thm-higher-derivative-test`: local extrema and higher derivatives.
* {prf:ref}`ex-taylor`: the series of sine and logarithm, and a function that is not the sum of its Taylor series.

As on [](#sec-derivatives-one-variable), $I$ is an interval of $\mathbb{R}$ with more than one point, and $Y$ is a real normed space. A
*polynomial of degree at most $n$ with coefficients in $Y$* is a function $t\mapsto\sum_{k=0}^nt^kc_k$ from $\mathbb{R}$ to $Y$ with $c_k\in Y$. For
every $x_0\in\mathbb{R}$ it can be written as $\sum_{k=0}^n(t-x_0)^kd_k$ with $d_k\in Y$.

:::{prf:definition} Higher derivatives
:label: def-higher-derivatives

Let $f\colon I\to Y$ be a function, and let $f^{(0)}=f$. Every function is $0$ times differentiable, at every point of $I$. For $n\ge1$ the function $f$ is *$n$ times differentiable* if it is $n-1$ times
differentiable and $f^{(n-1)}$ is differentiable, and then its *$n$-th derivative* is $f^{(n)}=(f^{(n-1)})'$. It is *$n$ times
differentiable at* $x\in I$ if there is $\delta>0$ such that $f$ is $n-1$ times differentiable on the interval $I\cap(x-\delta,x+\delta)$ and
$f^{(n-1)}$ is differentiable at $x$; the derivative of $f^{(n-1)}$ at $x$ is $f^{(n)}(x)$. We write $f''$ for $f^{(2)}$.

The function $f$ is of *class $C^n$* if it is $n$ times differentiable and $f^{(n)}$ is continuous, and of *class $C^\infty$* if it is
of class $C^n$ for all $n$.
:::

:::{prf:definition} Taylor polynomial
:label: def-taylor-polynomial

Let $f\colon I\to Y$ be $n$ times differentiable at $x_0\in I$. The *Taylor polynomial* of $f$ of order $n$ at $x_0$ is

$$
T_{n,x_0}f(t)=\sum_{k=0}^n\frac{(t-x_0)^k}{k!}\,f^{(k)}(x_0),\qquad t\in\mathbb{R}.
$$

The difference $f(t)-T_{n,x_0}f(t)$, for $t\in I$, is the *remainder*.
:::

:::{prf:proposition} Derivatives of Taylor polynomials
:label: prop-taylor-polynomial-derivatives

Let $f\colon I\to Y$ be a function and $n\ge0$.

1. Let $f$ be $n$ times differentiable at $x_0\in I$, and let $P=T_{n,x_0}f$. If $n\ge2$, then $f'$ is defined at the points of $I$ near $x_0$, and $P'$ is its Taylor polynomial $T_{n-1,x_0}(f')$. For $0\le k\le n$ we have
   $P^{(k)}(x_0)=f^{(k)}(x_0)$, and $P$ is the only polynomial of degree at most $n$ with coefficients in $Y$ that has this property.
1. Let $f$ be $n+1$ times differentiable at $x\in I$, and let $t\in\mathbb{R}$. The function $s\mapsto T_{n,s}f(t)$, which is defined for
   $s\in I$ near $x$, is differentiable at $x$ with the derivative

   $$
   \frac{(t-x)^n}{n!}\,f^{(n+1)}(x).
   $$
:::

:::{prf:proof}
(1) For $k\ge1$ the derivative of $\frac{(t-x_0)^k}{k!}$ is $\frac{(t-x_0)^{k-1}}{(k-1)!}$, so

$$
P'(t)=\sum_{k=1}^n\frac{(t-x_0)^{k-1}}{(k-1)!}\,f^{(k)}(x_0)=\sum_{j=0}^{n-1}\frac{(t-x_0)^j}{j!}\,f^{(j+1)}(x_0).
$$

For $n\ge2$ this is $T_{n-1,x_0}(f')(t)$. By induction $P^{(k)}(t)=\sum_{j=0}^{n-k}\frac{(t-x_0)^j}{j!}f^{(j+k)}(x_0)$ for $0\le k\le n$, and the value at $t=x_0$ is $f^{(k)}(x_0)$. A polynomial
$\sum_{k=0}^n(t-x_0)^kd_k$ has at $x_0$ the $k$-th derivative $k!\,d_k$. So its derivatives at $x_0$ up to the order $n$ determine it.

(2) By {prf:ref}`prop-derivative-rules`(2) the summand $\frac{(t-s)^k}{k!}f^{(k)}(s)$ has at $s=x$ the derivative

$$
\frac{(t-x)^k}{k!}\,f^{(k+1)}(x)-\frac{(t-x)^{k-1}}{(k-1)!}\,f^{(k)}(x)
$$

if $1\le k\le n$, and $f'(x)$ if $k=0$. In the sum over $k$ all terms cancel except $\frac{(t-x)^n}{n!}f^{(n+1)}(x)$.
:::

:::{prf:theorem} Taylor's theorem with Peano's remainder
:label: thm-taylor-peano

Let $n\ge1$, and let $f\colon I\to Y$ be $n$ times differentiable at $x_0\in I$. Then

$$
\frac{f(t)-T_{n,x_0}f(t)}{(t-x_0)^n}\longrightarrow0\qquad\text{as }t\to x_0,\ t\in I\setminus\{x_0\},
$$

and $T_{n,x_0}f$ is the only polynomial of degree at most $n$ with coefficients in $Y$ that has this property.
:::

:::{prf:proof}
Let $h=f-T_{n,x_0}f$ on $I$. By {prf:ref}`prop-taylor-polynomial-derivatives`(1) we have $h^{(k)}(x_0)=0$ for $0\le k\le n$. We show by induction on
$n$ that every function $h\colon I\to Y$ that is $n$ times differentiable at $x_0$ with these derivatives satisfies $h(t)/(t-x_0)^n\to0$. For
$n=1$ the quotient is the difference quotient of $h$ at $x_0$, and its limit is $h'(x_0)=0$. Suppose that the claim holds for $n$, and let
$h$ be $n+1$ times differentiable at $x_0$ with $h^{(k)}(x_0)=0$ for $0\le k\le n+1$. The claim for $n$ holds for $h'$, which is defined near $x_0$.
Let $\varepsilon>0$. There is $\delta>0$ with $\|h'(s)\|\le\varepsilon|s-x_0|^n$ for all $s\in I$ with $|s-x_0|<\delta$. Let $t\in I$ with
$0<|t-x_0|<\delta$. On the interval between $x_0$ and $t$ the norm of $h'$ is at most $\varepsilon|t-x_0|^n$, so
$\|h(t)\|\le\varepsilon|t-x_0|^{n+1}$ by {prf:ref}`thm-mean-value-inequality`(2). This proves the claim for $n+1$.

For the uniqueness, let $Q$ be the difference of two such polynomials, and suppose that $Q\neq0$. Then $Q(t)=\sum_{k=m}^n(t-x_0)^kd_k$ with
$m\le n$ and $d_m\ne0$, and $Q(t)/(t-x_0)^m$ tends to $d_m$ as $t\to x_0$. But $Q(t)/(t-x_0)^n$ tends to $0$, and so does
$Q(t)/(t-x_0)^m=(t-x_0)^{n-m}\,Q(t)/(t-x_0)^n$. This is a contradiction.
:::

:::{prf:theorem} Taylor's theorem with Lagrange's remainder and Cauchy's remainder
:label: thm-taylor-lagrange

Let $n\ge0$, let $f\colon I\to\mathbb{R}$ be of class $C^n$, let $x_0\neq x$ be points of $I$, and let $f^{(n)}$ be differentiable at every
point strictly between $x_0$ and $x$.

1. There is a point $\xi$ strictly between $x_0$ and $x$ with

   $$
   f(x)=T_{n,x_0}f(x)+\frac{f^{(n+1)}(\xi)}{(n+1)!}\,(x-x_0)^{n+1}.
   $$

1. There is a point $\eta$ strictly between $x_0$ and $x$ with

   $$
   f(x)=T_{n,x_0}f(x)+\frac{f^{(n+1)}(\eta)}{n!}\,(x-\eta)^n(x-x_0).
   $$
:::

:::{prf:proof}
Let $F(s)=T_{n,s}f(x)$ for $s$ in the closed interval with the end points $x_0$ and $x$. The function $F$ is continuous, because $f^{(0)},\dots,f^{(n)}$ are, and
$F(x)=f(x)$. By {prf:ref}`prop-taylor-polynomial-derivatives`(2), $F'(s)=\frac{(x-s)^n}{n!}f^{(n+1)}(s)$ for $s$ strictly between $x_0$ and $x$.

(1) Let $G(s)=-(x-s)^{n+1}$, so that $G'(s)=(n+1)(x-s)^n$. By {prf:ref}`thm-mean-value`(2) there is $\xi$ strictly between $x_0$ and $x$ with
$(F(x)-F(x_0))\,G'(\xi)=(G(x)-G(x_0))\,F'(\xi)$, that is,

$$
\bigl(f(x)-T_{n,x_0}f(x)\bigr)\,(n+1)(x-\xi)^n=(x-x_0)^{n+1}\,\frac{(x-\xi)^n}{n!}\,f^{(n+1)}(\xi).
$$

Now divide by $(n+1)(x-\xi)^n\ne0$.

(2) By {prf:ref}`thm-mean-value`(1) there is $\eta$ strictly between $x_0$ and $x$ with $F(x)-F(x_0)=F'(\eta)(x-x_0)$.
:::

:::{prf:theorem} Bound for the remainder
:label: thm-taylor-bound

Let $f\colon I\to Y$ be a function and $x_0\ne x$ points of $I$.

1. Let $n\ge0$, let $f$ be of class $C^n$, and let $f^{(n)}$ be differentiable at every point $s$ strictly between $x_0$ and $x$, with
   $\|f^{(n+1)}(s)\|\le C$. Then

   $$
   \|f(x)-T_{n,x_0}f(x)\|\le\frac{C\,|x-x_0|^{n+1}}{(n+1)!}.
   $$

1. Let $f$ be of class $C^\infty$, and suppose that there are $M,R\ge0$ with $\|f^{(n)}(s)\|\le MR^n$ for all $n\geq1$ and all $s$ strictly between $x_0$ and $x$. Then

   $$
   f(x)=\sum_{k=0}^\infty\frac{(x-x_0)^k}{k!}\,f^{(k)}(x_0).
   $$
:::

:::{prf:proof}
(1) Let $x_0<x$. The function $F(s)=T_{n,s}f(x)$ on $[x_0,x]$ is continuous, because $f^{(0)},\dots,f^{(n)}$ are, and by
{prf:ref}`prop-taylor-polynomial-derivatives`(2) we have $\|F'(s)\|\le C\frac{(x-s)^n}{n!}=g'(s)$ for $s\in(x_0,x)$, where $g(s)=-C\frac{(x-s)^{n+1}}{(n+1)!}$. So
{prf:ref}`thm-mean-value-inequality`(1) gives

$$
\|f(x)-T_{n,x_0}f(x)\|=\|F(x)-F(x_0)\|\le g(x)-g(x_0)=C\,\frac{(x-x_0)^{n+1}}{(n+1)!}.
$$

If $x<x_0$, apply this to the function $\tilde f(t)=f(-t)$ and the points $-x_0<-x$. We have $\tilde f^{(k)}(t)=(-1)^kf^{(k)}(-t)$, and so
$T_{n,-x_0}\tilde f(-x)=T_{n,x_0}f(x)$.

(2) By (1) the distance of $f(x)$ from the $n$-th partial sum is at most $M\frac{(R|x-x_0|)^{n+1}}{(n+1)!}$. This tends to $0$ as $n\to\infty$, because it
is a multiple of a term of the exponential series, which converges ({prf:ref}`def-banach-exponential`).
:::

:::{prf:theorem} Local extrema and higher derivatives
:label: thm-higher-derivative-test

Let $x_0$ be an interior point of $I$ and $f\colon I\to\mathbb{R}$ a function.

1. Let $n\ge1$, and let $f$ be $n$ times differentiable at $x_0$ with $f^{(k)}(x_0)=0$ for $1\le k<n$ and $f^{(n)}(x_0)\neq0$. If $n$ is even, then $f$ has a strict local
   minimum at $x_0$ if $f^{(n)}(x_0)>0$, and a strict local maximum if $f^{(n)}(x_0)<0$. If $n$ is odd, then $f$ has no local extremum at $x_0$.
1. In particular, if $f'(x_0)=0$ and $f''(x_0)>0$, then $f$ has a strict local minimum at $x_0$, and if $f'(x_0)=0$ and $f''(x_0)<0$, a strict local maximum.
1. If $f$ is twice differentiable at $x_0$ and has a local minimum there, then $f'(x_0)=0$ and $f''(x_0)\ge0$.
:::

:::{prf:proof}
(1) Here $T_{n,x_0}f(t)=f(x_0)+\frac{f^{(n)}(x_0)}{n!}(t-x_0)^n$, so $\frac{f(t)-f(x_0)}{(t-x_0)^n}$ tends to $\frac{f^{(n)}(x_0)}{n!}$ as $t\to x_0$ by
{prf:ref}`thm-taylor-peano`. Hence for all $t\neq x_0$ near $x_0$ the number $f(t)-f(x_0)$ is not $0$ and has the sign of $f^{(n)}(x_0)(t-x_0)^n$. If $n$ is even, this is the sign
of $f^{(n)}(x_0)$. If $n$ is odd, it is different on the two sides of $x_0$.

(2) is the case $n=2$ of (1).

(3) By {prf:ref}`prop-derivative-local-extremum` we have $f'(x_0)=0$. If $f''(x_0)<0$, then $f$ has a strict local maximum at $x_0$ by (2), so it does
not have a local minimum there.
:::

:::{prf:example}
:label: ex-taylor

1. The derivatives of $\sin$ are $\pm\sin$ and $\pm\cos$, and their absolute values are at most $1$. By {prf:ref}`thm-taylor-bound`(2),

   $$
   \sin t=\sum_{k=0}^\infty\frac{(-1)^k}{(2k+1)!}\,t^{2k+1}\qquad\text{for all }t\in\mathbb{R}.
   $$

   The Taylor polynomial of order $4$ at $0$ is $t-\frac{t^3}6$, so $|\sin t-t+\frac{t^3}6|\le\frac{|t|^5}{120}$ by {prf:ref}`thm-taylor-bound`(1).
1. Let $f(t)=\log(1+t)$ for $t>-1$. For $n\ge1$ we have $f^{(n)}(t)=(-1)^{n-1}(n-1)!\,(1+t)^{-n}$. For $0<t\le1$ the remainder of order $n$ at $0$ in
   {prf:ref}`thm-taylor-lagrange`(1) has at most the absolute value $\frac{t^{n+1}}{n+1}$, so
   $\log(1+t)=\sum_{n=1}^\infty\frac{(-1)^{n-1}}nt^n$. For $t=1$ this is $\log2=1-\frac12+\frac13-\frac14+\cdots$.
1. Let $f(t)=\exp(-1/t)$ for $t>0$ and $f(t)=0$ for $t\le0$. Then $f$ is of class $C^\infty$, and $f^{(n)}(0)=0$ for all $n$. To see this, note
   that by induction $f^{(n)}(t)=p_n(1/t)\exp(-1/t)$ for $t>0$, with a polynomial $p_n$. By {prf:ref}`ex-derivatives`(5) this tends to $0$ as $t$ tends to $0$. So if $f^{(n)}$ exists on $\mathbb{R}$
   with $f^{(n)}(0)=0$, then it is continuous, and by {prf:ref}`cor-limit-of-derivatives` it is differentiable at $0$ with $f^{(n+1)}(0)=0$. All Taylor
   polynomials of $f$ at $0$ are $0$, but $f(t)>0$ for $t>0$. So a function of class $C^\infty$ need not be the sum of its Taylor series, even if the
   series converges everywhere.
1. Let $f(t)=t^3\sin\frac1t$ for $t\ne0$ and $f(0)=0$. Then $f(t)/t^2$ tends to $0$ as $t$ tends to $0$. For $t\neq0$ we have $f'(t)=3t^2\sin\frac1t-t\cos\frac1t$, and
   $f'(0)=0$, so $f'(t)/t$ has no limit, and $f$ is not twice differentiable at $0$. So the approximation in {prf:ref}`thm-taylor-peano` does not imply that $f$ is $n$ times
   differentiable.
1. The function $t^4$ has a strict local minimum at $0$, although its second derivative is $0$ there, and $t^3$ has no local extremum at $0$. The
   function $f$ in (3) has a local minimum at $0$, and all its derivatives vanish there. So {prf:ref}`thm-higher-derivative-test`(1) does not decide every
   case.
:::

% history

Lagrange made the expansion of a function in a power series the foundation of the differential calculus. In the second edition of his theory of analytic functions
he derived formulas for the error that is made when the series is stopped; they contain the derivative of the next order at an unknown intermediate
point (Part I, no. 40 of {cite}`Lagrange1813`). Cauchy, who defined derivatives by limits, proved such formulas in an addition to
his lectures of 1823. He obtained them from the mean value theorem for two functions (Addition of {cite}`Cauchy1823`).

The form of the remainder in {prf:ref}`thm-taylor-peano` is commonly named after Peano. In his tract of 1910 Young gives this approximation for real functions, with the same
hypothesis that the $n$-th derivative exists at the point (Article 13 of {cite}`Young1910`). He deduces from it the test for maxima and minima that uses the derivative of lowest order that is
not zero (Article 14 of {cite}`Young1910`). He also proves a form of the remainder with a parameter, which he names after Schlömilch and Roche, and obtains from it the forms due to Cauchy and to
Lagrange (Article 28 of {cite}`Young1910`).

In the textbook of Rudin the theorem with Lagrange's remainder has the hypotheses of this page (Theorem 5.15 of {cite}`Rudin1976`). Beals states it for complex-valued functions with continuous
derivatives and remarks that the continuity of the last derivative is not needed; his proof is valid for real functions (Theorem 8.23 and the Remark after it of {cite}`Beals2004`). He also shows
that the Taylor polynomial is determined by its derivatives at the point (Proposition 8.22 of {cite}`Beals2004`).

% formalisation-note

In Mathlib, Taylor polynomials are treated in the file `Taylor.lean` of the folder `Mathlib/Analysis/Calculus`, by Moritz Doll. They are defined there with derivatives relative to a set, which are $0$ at the
points where they do not exist. The file contains the theorem with the three remainders and a bound for functions with values in a normed space, with the
constant $\frac C{n!}$ in place of $\frac C{(n+1)!}$. The test with the second derivative is in the file `DerivativeTest.lean` in the same folder. The function in
{prf:ref}`ex-taylor`(3) is studied in the file `SmoothTransition.lean` on special functions.

Some parts of this page were not found in Mathlib, but they are in Tau Ceti, in the folder `TauCeti/Analysis/Calculus`. The bound for functions of class $C^{n+1}$ with values in a normed space and with the constant $\frac C{(n+1)!}$ is in the
files `Taylor/Basic.lean` and `Taylor/Integral.lean`, and the case $n=2$ of {prf:ref}`thm-taylor-peano` is in `SecondOrderExpansion.lean`, by the Tau Ceti contributors. The test with the second derivative for strict extrema is in
`DerivativeTest.lean` by the Tau Ceti contributors, Axel Delaval, Zhiyuan Zhang, Leheng Chen, Giada Franz, and Riccardo Brasca. The test with derivatives of order $n>2$ was found in neither library.
