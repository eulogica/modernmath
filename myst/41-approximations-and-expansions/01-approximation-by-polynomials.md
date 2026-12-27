(sec-approximation-by-polynomials)=
# Approximation by polynomials

The theory of approximation by polynomials asks how closely a continuous function on a compact interval can be approximated by polynomials of a given degree,
and which polynomial is the closest. For example, among the polynomials of degree at most $1$ the constant $\frac12$ is the closest one to the function $x^2$ on $[-1,1]$, if the distance is the
maximum of the absolute value of the difference; this distance is $\frac12$. By the Weierstrass approximation theorem ({prf:ref}`thm-weierstrass-approximation`) the distance tends to $0$ as the degree
tends to infinity. This page gives explicit polynomials, describes the closest ones, and estimates the distance.

This page contains:

- a criterion for sequences of positive operators ({prf:ref}`thm-korovkin`), and the approximation by Bernstein polynomials
   ({prf:ref}`thm-bernstein-approximation`) and by their derivatives ({prf:ref}`thm-bernstein-derivatives`);
- interpolation by polynomials ({prf:ref}`thm-lagrange-interpolation`) and its error ({prf:ref}`thm-interpolation-error`);
- existence of best approximations ({prf:ref}`thm-best-approximation-existence`), and the subspaces of $C([a,b])$ in which they are unique ({prf:ref}`thm-haar-spaces`);
- the alternation theorem for the best approximation by polynomials ({prf:ref}`thm-alternation`), with a lower bound for the distance ({prf:ref}`thm-de-la-vallee-poussin-bound`);
- Chebyshev polynomials ({prf:ref}`def-chebyshev-polynomials`) as the monic polynomials with the least maximum ({prf:ref}`thm-chebyshev-least-deviation`), and as the polynomials of the
   fastest growth ({prf:ref}`thm-chebyshev-growth`);
- Jackson's theorem, which estimates the distance by the smoothness of the function ({prf:ref}`thm-jackson-trigonometric` and {prf:ref}`thm-jackson-algebraic`).

**Conventions.** Let $a<b$ be real numbers. Functions are real-valued. The space $C([a,b])$ of the continuous functions on $[a,b]$ has the norm $\|f\|=\max_{x\in[a,b]}|f(x)|$. For $n\ge0$ let $\mathcal P_n$ be the
vector space of the polynomials with real coefficients of degree at most $n$, including the polynomial $0$. A nonzero polynomial in $\mathcal P_n$ has at most $n$ zeros in $\mathbb{R}$. So a polynomial is determined
by its values on $[a,b]$, and we regard $\mathcal P_n$ as a subspace of $C([a,b])$ of dimension $n+1$. A linear operator $T\colon C([a,b])\to C([a,b])$ is *positive* if $Tf\ge0$ for all $f\ge0$. For such an operator $f\le g$ implies
$Tf\le Tg$. Let $e_j$ be the function $e_j(x)=x^j$. A function $f$ on an interval is *of class $C^k$* if it has continuous derivatives $f',\dots,f^{(k)}$, which are one-sided at the
end points.

(sec-positive-operators-bernstein-polynomials)=
## Positive operators and Bernstein polynomials

:::{prf:definition} Modulus of continuity
:label: def-modulus-of-continuity

Let $I\subseteq\mathbb{R}$ be an interval, and let $f\colon I\to\mathbb{R}$ be uniformly continuous. The *modulus of continuity* of $f$ is the function
$$
\omega_f(\delta)=\sup\{|f(s)-f(t)|:s,t\in I,\ |s-t|\le\delta\}\qquad(\delta\ge0).
$$
:::

For $I=[a,b]$ every continuous function is uniformly continuous, by the Heine–Cantor theorem ({prf:ref}`thm-heine-cantor`).

:::{prf:lemma} Properties of the modulus of continuity
:label: lem-modulus-of-continuity

Let $f\colon I\to\mathbb{R}$ be uniformly continuous on an interval $I$.

1. The function $\omega_f$ is increasing and has finite values, and $\omega_f(\delta)\to0$ as $\delta\to0$.
1. For $\lambda\ge0$ and $\delta\ge0$ we have $\omega_f(\lambda\delta)\le(1+\lambda)\,\omega_f(\delta)$.
1. If $f$ is differentiable on $I$ with $|f'|\le M$, then $\omega_f(\delta)\le M\delta$.
:::

:::{prf:proof}
Clearly $\omega_f$ is increasing, and the limit in (1) is the definition of uniform continuity. For (2) let $s,t\in I$ with $|s-t|\le\lambda\delta$, and let $m$ be the integer with $m\le\lambda<m+1$. We divide the interval between
$s$ and $t$ into $m+1$ intervals of equal length. This length is at most $\delta$, so $|f(s)-f(t)|\le(m+1)\,\omega_f(\delta)\le(1+\lambda)\,\omega_f(\delta)$. There is $\delta>0$ with $\omega_f(\delta)\le1$, so by (2) all values are finite. Part (3)
follows from the mean value theorem ({prf:ref}`thm-mean-value`).
:::

:::{prf:theorem} Korovkin's theorem
:label: thm-korovkin

Let $T_1,T_2,\dots\colon C([a,b])\to C([a,b])$ be positive linear operators such that $T_ne_j\to e_j$ uniformly as $n\to\infty$ for $j=0,1,2$. Then $T_nf\to f$ uniformly for every $f\in C([a,b])$.
:::

:::{prf:proof}
Let $f\in C([a,b])$ and $\varepsilon>0$. By {prf:ref}`thm-heine-cantor` there is $\delta>0$ such that $|f(x)-f(t)|\le\varepsilon$ for all $x,t\in[a,b]$ with $|x-t|\le\delta$. For all $x,t\in[a,b]$
$$
|f(x)-f(t)|\le\varepsilon+\frac{2\|f\|}{\delta^2}(x-t)^2,
$$
because the last term is at least $2\|f\|$ if $|x-t|>\delta$. We fix $t$ and read this as an inequality between functions of $x$, where $(x-t)^2=e_2(x)-2t\,e_1(x)+t^2e_0(x)$. The operator $T_n$ preserves
inequalities. So at the point $t$
$$
\begin{aligned}
&|(T_nf)(t)-f(t)\,(T_ne_0)(t)|\\
&\quad \le\varepsilon\,(T_ne_0)(t)+\frac{2\|f\|}{\delta^2}\bigl((T_ne_2)(t)-2t\,(T_ne_1)(t)+t^2(T_ne_0)(t)\bigr).
\end{aligned}
$$
As $n\to\infty$ the right-hand side tends to $\varepsilon+\frac{2\|f\|}{\delta^2}(t^2-2t^2+t^2)=\varepsilon$, and $f(t)(T_ne_0)(t)$ tends to $f(t)$, both uniformly in $t\in[a,b]$. So $\|T_nf-f\|\le3\varepsilon$ for all large $n$.
:::

:::{prf:definition} Bernstein polynomials
:label: def-bernstein-polynomials

For $n\ge1$ and $0\le k\le n$ let $b_{n,k}(x)=\binom nkx^k(1-x)^{n-k}$. The $n$th *Bernstein polynomial* of a function $f\colon[0,1]\to\mathbb{R}$ is
$$
B_nf(x)=\sum_{k=0}^nf\Bigl(\frac kn\Bigr)\,b_{n,k}(x).
$$
:::

For $x\in[0,1]$ the number $b_{n,k}(x)$ is the probability of exactly $k$ successes in $n$ independent trials with the probability $x$ of success in each. In these terms the next proposition gives the mean and the variance of
the relative frequency of the successes. The proof does not use probability.

:::{prf:proposition} Mean and variance
:label: prop-bernstein-moments

Let $n\ge1$. Then $b_{n,k}\ge0$ on $[0,1]$, and for all $x\in\mathbb{R}$
$$
\sum_{k=0}^nb_{n,k}(x)=1,\qquad\sum_{k=0}^n\frac kn\,b_{n,k}(x)=x,\qquad\sum_{k=0}^n\Bigl(\frac kn-x\Bigr)^2b_{n,k}(x)=\frac{x(1-x)}n.
$$
So $f\mapsto B_nf$ is a positive linear operator on $C([0,1])$ with $B_ne_0=e_0$, $B_ne_1=e_1$, and $B_ne_2=e_2+\frac1n(e_1-e_2)$.
:::

:::{prf:proof}
By the binomial theorem $\sum_k\binom nku^kv^{n-k}=(u+v)^n$. We differentiate once and twice with respect to $u$ and multiply by $u$ and by $u^2$:
$$
\begin{aligned}
&\sum_kk\binom nku^kv^{n-k}=nu(u+v)^{n-1},\\
&\sum_kk(k-1)\binom nku^kv^{n-k}=n(n-1)u^2(u+v)^{n-2}
\end{aligned}
$$
(for $n=1$ both sides of the last equation are $0$). For $u=x$ and $v=1-x$ we get $\sum_kb_{n,k}(x)=1$, $\sum_kk\,b_{n,k}(x)=nx$, and $\sum_kk^2\,b_{n,k}(x)=n(n-1)x^2+nx$. This gives the first two formulas and the formula for $B_ne_2$. The last sum is
$\frac{n(n-1)x^2+nx}{n^2}-2x^2+x^2=\frac{x-x^2}n$.
:::

:::{prf:theorem} Approximation by Bernstein polynomials
:label: thm-bernstein-approximation

Let $f\in C([0,1])$. Then $B_nf\to f$ uniformly on $[0,1]$ as $n\to\infty$. More precisely, for every $n\ge1$
$$
\|B_nf-f\|\le\frac32\,\omega_f\Bigl(\frac1{\sqrt n}\Bigr).
$$
:::

:::{prf:proof}
Let $x\in[0,1]$. By {prf:ref}`prop-bernstein-moments` and the Cauchy–Schwarz inequality ({prf:ref}`thm-hoelder-sums`)
$$
\begin{aligned}
&\sum_{k=0}^n\Bigl|\frac kn-x\Bigr|\,b_{n,k}(x)\le\Bigl(\sum_{k=0}^n\Bigl(\frac kn-x\Bigr)^2b_{n,k}(x)\Bigr)^{1/2}\Bigl(\sum_{k=0}^nb_{n,k}(x)\Bigr)^{1/2}\\
&\quad =\sqrt{\frac{x(1-x)}n}\le\frac1{2\sqrt n}.
\end{aligned}
$$
By {prf:ref}`lem-modulus-of-continuity`(2) with $\delta=1/\sqrt n$ and $\lambda=\sqrt n\,|\frac kn-x|$ we have $|f(\frac kn)-f(x)|\le(1+\sqrt n\,|\frac kn-x|)\,\omega_f(1/\sqrt n)$. So
$$
|B_nf(x)-f(x)|\le\sum_{k=0}^n\Bigl|f\Bigl(\frac kn\Bigr)-f(x)\Bigr|\,b_{n,k}(x)\le\Bigl(1+\sqrt n\cdot\frac1{2\sqrt n}\Bigr)\,\omega_f\Bigl(\frac1{\sqrt n}\Bigr).
$$
The right-hand side tends to $0$ as $n\to\infty$ ({prf:ref}`lem-modulus-of-continuity`(1)).
:::

The uniform convergence also follows from Korovkin's theorem ({prf:ref}`thm-korovkin`) and the formulas for $B_ne_0$, $B_ne_1$, and $B_ne_2$. The convergence is slow even for smooth functions: for $f=e_2$ the
error is $\max_x\frac{x(1-x)}n=\frac1{4n}$. A function $f$ on $[a,b]$ is treated by means of the function $s\mapsto f(a+s(b-a))$ on $[0,1]$.

:::{prf:theorem} Derivatives of Bernstein polynomials
:label: thm-bernstein-derivatives

Let $f\colon[0,1]\to\mathbb{R}$ be a function and $n\ge0$. Then
$$
(B_{n+1}f)'(x)=(n+1)\sum_{k=0}^n\Bigl(f\Bigl(\frac{k+1}{n+1}\Bigr)-f\Bigl(\frac k{n+1}\Bigr)\Bigr)\binom nkx^k(1-x)^{n-k}.
$$
So if $f$ is increasing, then so is $B_{n+1}f$ on $[0,1]$. If $f$ is of class $C^1$, then $(B_nf)'\to f'$ uniformly on $[0,1]$ as $n\to\infty$.
:::

:::{prf:proof}
For $0\le k\le n+1$ we have
$$
\begin{aligned}
&\frac{d}{dx}\binom{n+1}kx^k(1-x)^{n+1-k}\\
&\quad =(n+1)\Bigl(\binom n{k-1}x^{k-1}(1-x)^{n+1-k}-\binom nkx^k(1-x)^{n-k}\Bigr),
\end{aligned}
$$
where $\binom n{-1}=\binom n{n+1}=0$ and the corresponding terms are left out. We multiply by $f(\frac k{n+1})$, take the sum over $k$, and shift the index in the first part. This gives the formula. If $f$ is increasing, the derivative is nonnegative on $[0,1]$, so $B_{n+1}f$ is
increasing ({prf:ref}`thm-derivative-monotone`).

Let $f$ be of class $C^1$ and $n\ge1$. By the mean value theorem ({prf:ref}`thm-mean-value`) the difference in the formula is $\frac1{n+1}f'(\xi_k)$ with a point $\xi_k$ in the interval $[\frac k{n+1},\frac{k+1}{n+1}]$. This interval also contains
$\frac kn$. So for $x\in[0,1]$
$$
|(B_{n+1}f)'(x)-B_n(f')(x)|\le\sum_{k=0}^n\Bigl|f'(\xi_k)-f'\Bigl(\frac kn\Bigr)\Bigr|\,b_{n,k}(x)\le\omega_{f'}\Bigl(\frac1{n+1}\Bigr),
$$
since $b_{n,k}(x)\ge0$ and $\sum_kb_{n,k}(x)=1$ ({prf:ref}`prop-bernstein-moments`). The bound tends to $0$ ({prf:ref}`lem-modulus-of-continuity`(1)). By {prf:ref}`thm-bernstein-approximation` $B_n(f')\to f'$ uniformly. So $(B_{n+1}f)'\to f'$ uniformly.
:::

(sec-polynomial-interpolation)=
## Interpolation

:::{prf:theorem} Lagrange interpolation
:label: thm-lagrange-interpolation

Let $x_0,\dots,x_n$ be distinct real numbers and $y_0,\dots,y_n\in\mathbb{R}$. There is exactly one polynomial $p\in\mathcal P_n$ with $p(x_i)=y_i$ for $i=0,\dots,n$, namely
$$
p=\sum_{k=0}^ny_k\,\ell_k,\qquad\ell_k(x)=\prod_{j\ne k}\frac{x-x_j}{x_k-x_j}.
$$
:::

:::{prf:proof}
The polynomial $\ell_k$ belongs to $\mathcal P_n$, and $\ell_k(x_i)$ is $1$ for $i=k$ and $0$ for $i\ne k$. So the polynomial in the formula has the property. If $p(x)=\sum_{j=0}^nc_jx^j$ satisfies $p(x_i)=0$ for $i=0,\dots,n$, then all $c_j$ are $0$, because the matrix
$(x_i^j)$ is invertible ({prf:ref}`prop-vandermonde-determinant`). So there is at most one such polynomial.
:::

:::{prf:theorem} Error of interpolation
:label: thm-interpolation-error

Let $f\colon[a,b]\to\mathbb{R}$ be of class $C^{n+1}$, let $x_0,\dots,x_n\in[a,b]$ be distinct, and let $p\in\mathcal P_n$ be the polynomial with $p(x_i)=f(x_i)$ for $i=0,\dots,n$. For every $x\in[a,b]$ there is a point $\xi\in(a,b)$ with
$$
f(x)-p(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}\,\prod_{i=0}^n(x-x_i).
$$
:::

:::{prf:proof}
If $x$ is one of the points $x_i$, both sides are $0$ for every $\xi$. Otherwise let $\pi(t)=\prod_i(t-x_i)$ and $c=(f(x)-p(x))/\pi(x)$. The function $g=f-p-c\,\pi$ vanishes at the $n+2$ points $x,x_0,\dots,x_n$. By Rolle's theorem ({prf:ref}`thm-rolle`) $g'$ has a zero in each of the $n+1$ open intervals
between neighbouring points, then $g''$ has at least $n$ zeros in $(a,b)$, and so on, until $g^{(n+1)}$ has a zero $\xi\in(a,b)$. Since $p^{(n+1)}=0$ and $\pi^{(n+1)}=(n+1)!$, we get $f^{(n+1)}(\xi)=c\,(n+1)!$.
:::

(sec-best-uniform-approximation)=
## Best approximation

:::{prf:definition} Best approximation
:label: def-best-approximation

Let $X$ be a real normed space, $V\subseteq X$ a linear subspace, and $f\in X$. An element $v\in V$ is a *best approximation* to $f$ in $V$ if $\|f-v\|\le\|f-w\|$ for all $w\in V$. For $f\in C([a,b])$ and $n\ge0$ let
$$
E_n(f)=\inf_{p\in\mathcal P_n}\|f-p\|.
$$
:::

:::{prf:theorem} Existence of best approximations
:label: thm-best-approximation-existence

Let $V$ be a finite-dimensional subspace of a real normed space $X$. Then every $f\in X$ has a best approximation in $V$.
:::

:::{prf:proof}
The set $K=\{v\in V:\|v\|\le2\|f\|\}$ is compact, because $V$ is finite-dimensional ({prf:ref}`thm-riesz-compact-ball`). So the continuous function $v\mapsto\|f-v\|$ has a minimum on $K$ at a point $v_0$ ({prf:ref}`thm-extreme-values`). For $w\in V\setminus K$ we have
$\|f-w\|\ge\|w\|-\|f\|>\|f\|=\|f-0\|\ge\|f-v_0\|$, since $0\in K$. So $v_0$ is a best approximation.
:::

:::{prf:lemma} Criterion by the points of maximal error
:label: lem-kolmogorov-criterion

Let $V$ be a linear subspace of $C([a,b])$, $f\in C([a,b])$, and $v\in V$. Let $e=f-v$ and $M=\{x\in[a,b]:|e(x)|=\|e\|\}$. Then $v$ is a best approximation to $f$ in $V$ if and only if there is no $w\in V$ with $e(x)\,w(x)>0$ for all $x\in M$.
:::

:::{prf:proof}
If $v$ is not a best approximation, there is $w\in V$ with $\|e-w\|<\|e\|$. For $x\in M$ we have $|e(x)-w(x)|<|e(x)|$, so $w(x)$ is not zero and has the same sign as $e(x)$.

Conversely, let $w\in V$ satisfy $e(x)w(x)>0$ for all $x\in M$. The set $M$ is not empty, so $e\ne0$ and $w\ne0$, and we may assume that $\|w\|=1$. The set $K=\{x\in[a,b]:e(x)w(x)\le0\}$ is compact and disjoint from $M$. Let $d$ be the maximum of $|e|$ on $K$, or $d=0$ if $K=\varnothing$. Then $d<\|e\|$. Let
$\mu=\frac12(\|e\|-d)$. For $x\in K$ we have $|e(x)-\mu w(x)|\le d+\mu<\|e\|$. For $x\notin K$ the numbers $e(x)$ and $\mu w(x)$ are not zero and have the same sign, so
$|e(x)-\mu w(x)|<\max(|e(x)|,\mu|w(x)|)\le\|e\|$. As the maximum of $|e-\mu w|$ is attained, $\|f-(v+\mu w)\|=\|e-\mu w\|<\|e\|$, and $v$ is not a best approximation.
:::

:::{prf:definition} Haar space
:label: def-haar-space

A linear subspace $V\subseteq C([a,b])$ of finite dimension $N\ge1$ is a *Haar space* if every function in $V$ that is not identically zero has at most $N-1$ zeros in $[a,b]$.
:::

For example, $\mathcal P_n$ is a Haar space of dimension $n+1$.

:::{prf:theorem} Haar spaces and unique best approximation
:label: thm-haar-spaces

Let $V$ be a linear subspace of $C([a,b])$ of finite dimension $N\ge1$. The following are equivalent:

- (a) $V$ is a Haar space;
- (b) for all distinct points $x_1,\dots,x_N\in[a,b]$ and all $y_1,\dots,y_N\in\mathbb{R}$ there is exactly one $v\in V$ with $v(x_i)=y_i$ for $i=1,\dots,N$;
- (c) every $f\in C([a,b])$ has exactly one best approximation in $V$.

In particular every $f\in C([a,b])$ has exactly one best approximation in $\mathcal P_n$, for every $n\ge0$.
:::

:::{prf:proof}
For distinct points $x_1,\dots,x_N$ let $L\colon V\to\mathbb{R}^N$ be the linear map $v\mapsto(v(x_1),\dots,v(x_N))$. As the dimensions are equal, $L$ is bijective if and only if it is injective. So (a) and (b) are equivalent.

(a)$\Rightarrow$(c) By {prf:ref}`thm-best-approximation-existence` there is a best approximation. Let $v$ and $w$ be best approximations to $f$, and let $E=\|f-v\|=\|f-w\|$. If $E=0$, then $v=f=w$. Let $E>0$. For $u=\frac12(v+w)$ we have
$\|f-u\|\le\frac12\|f-v\|+\frac12\|f-w\|=E$, so $u$ is a best approximation too. Let $M$ be the set of all $x\in[a,b]$ with $|f(x)-u(x)|=E$. If $M$ has at most $N$ points, then by (b) there is $q\in V$ with $q(x)=f(x)-u(x)$ for all $x\in M$. Then $(f(x)-u(x))q(x)=E^2>0$ on $M$, which contradicts
{prf:ref}`lem-kolmogorov-criterion`. So $M$ has more than $N$ points. For $x\in M$ the number $f(x)-u(x)=\pm E$ is the mean of $f(x)-v(x)$ and $f(x)-w(x)$, whose absolute values are at most $E$. So they are equal, and $v(x)=w(x)$. The function $v-w$ has more than $N$ zeros, so $v=w$ by (a).

(c)$\Rightarrow$(a) Suppose that a function $v_0\in V$ with $\|v_0\|=1$ has $N$ distinct zeros $x_1,\dots,x_N$. The map $L$ for these points is not injective, so it is not surjective, and there are real numbers $c_1,\dots,c_N$, not all zero, with $\sum_ic_iv(x_i)=0$ for all $v\in V$. Let $g\in C([a,b])$ be a function with $|g|\le1$
and $g(x_i)=c_i/|c_i|$ whenever $c_i\ne0$, for example a function that is linear between neighbouring points $x_i$. Let $f=(1-|v_0|)g$. Then $f(x_i)=g(x_i)$ for all $i$.

We have $\|f-v\|\ge1$ for all $v\in V$. Indeed, if $\|f-v\|<1$, then $v(x_i)$ has the same sign as $f(x_i)$ whenever $c_i\ne0$, so $c_iv(x_i)>0$ for these $i$, and $\sum_ic_iv(x_i)>0$, which is impossible. On the other hand, for $0\le\lambda\le1$
$$
|f-\lambda v_0|\le(1-|v_0|)|g|+\lambda|v_0|\le1.
$$
So all functions $\lambda v_0$ with $0\le\lambda\le1$ are best approximations to $f$ in $V$, and (c) does not hold.

The space $\mathcal P_n$ satisfies (b) by {prf:ref}`thm-lagrange-interpolation`.
:::

:::{prf:theorem} Lower bound for the distance
:label: thm-de-la-vallee-poussin-bound

Let $f\in C([a,b])$ and $p\in\mathcal P_n$, and let $a\le x_0<x_1<\dots<x_{n+1}\le b$ be points such that $f-p$ is not zero at these points and has opposite signs at any two neighbouring ones. Then
$$
E_n(f)\ge\min_{0\le i\le n+1}|f(x_i)-p(x_i)|.
$$
:::

:::{prf:proof}
Suppose that there is $q\in\mathcal P_n$ with $\|f-q\|<|f(x_i)-p(x_i)|$ for all $i$. The polynomial $q-p=(f-p)-(f-q)$ is not zero at $x_i$ and has there the sign of $f-p$. By the intermediate value theorem ({prf:ref}`thm-intermediate-value-order`) it has a zero in each of the $n+1$ intervals $(x_i,x_{i+1})$. But
a nonzero polynomial in $\mathcal P_n$ has at most $n$ zeros.
:::

:::{prf:theorem} Alternation theorem
:label: thm-alternation

Let $f\in C([a,b])$ and $n\ge0$. A polynomial $p\in\mathcal P_n$ is the best approximation to $f$ in $\mathcal P_n$ if and only if there are points $a\le x_0<x_1<\dots<x_{n+1}\le b$ and a sign $\varepsilon\in\{1,-1\}$ with
$$
f(x_i)-p(x_i)=\varepsilon(-1)^i\,\|f-p\|\qquad\text{for }i=0,\dots,n+1.
$$
:::

:::{prf:proof}
Let $e=f-p$ and $E=\|e\|$. If $E=0$, both conditions hold. Let $E>0$. If there are such points, then $E_n(f)\ge E$ by {prf:ref}`thm-de-la-vallee-poussin-bound`, so $p$ is a best approximation, and it is the only one by {prf:ref}`thm-haar-spaces`.

Conversely, suppose that there are no such points. Let $M$ be the compact nonempty set of all $x$ with $|e(x)|=E$. We define points of $M$ successively: $y_0$ is the least point of $M$, and $y_{j+1}$ is the least point $x\in M$ with $x>y_j$ and $e(x)=-e(y_j)$, as long as there is such a point. The least point exists, because
$\{x\in M:x\ge y_j,\ e(x)=-e(y_j)\}$ is compact. By our assumption this ends with a point $y_m$, where $m\le n$. For $1\le j\le m$ the points $x\in M$ with $y_{j-1}\le x<y_j$ satisfy $e(x)=e(y_{j-1})$. They form the compact set of all $x\in M\cap[y_{j-1},y_j]$ with $e(x)=e(y_{j-1})$, so there is a number $z_j<y_j$ that is larger than all of them. The points
$x\in M$ with $x\ge y_m$ satisfy $e(x)=e(y_m)$. Let
$$
w(x)=e(y_0)\prod_{j=1}^m(z_j-x),
$$
a polynomial in $\mathcal P_m\subseteq\mathcal P_n$. If $x\in M$ and $y_j\le x$, and also $x<y_{j+1}$ in the case $j<m$, then exactly the $j$ numbers $z_1,\dots,z_j$ are less than $x$. So $w(x)$ has the sign of $(-1)^je(y_0)=e(y_j)=e(x)$. Hence $e(x)w(x)>0$ for all $x\in M$, and $p$ is not a best approximation by
{prf:ref}`lem-kolmogorov-criterion`.
:::

(sec-chebyshev-polynomials)=
## Chebyshev polynomials

:::{prf:definition} Chebyshev polynomials
:label: def-chebyshev-polynomials

The *Chebyshev polynomials* $T_0,T_1,T_2,\dots$ (of the first kind) are defined by $T_0(x)=1$, $T_1(x)=x$, and
$$
T_{n+1}(x)=2x\,T_n(x)-T_{n-1}(x)\qquad(n\ge1).
$$
:::

So $T_2(x)=2x^2-1$ and $T_3(x)=4x^3-3x$.

:::{prf:proposition} Properties of the Chebyshev polynomials
:label: prop-chebyshev-polynomials

The Chebyshev polynomials have the following properties.

1. We have $T_n(\cos\theta)=\cos(n\theta)$ for all $n\ge0$ and $\theta\in\mathbb{R}$. So $|T_n(x)|\le1$ for $x\in[-1,1]$.
1. The degree of $T_n$ is $n$, and for $n\ge1$ its leading coefficient is $2^{n-1}$.
1. For $n\ge1$ we have $T_n(\cos\frac{j\pi}n)=(-1)^j$ for $j=0,\dots,n$, and the zeros of $T_n$ are the $n$ numbers $\cos\frac{(2j+1)\pi}{2n}$ with $j=0,\dots,n-1$.
:::

:::{prf:proof}
(1) This holds for $n=0$ and $n=1$. By the addition theorem $\cos((n+1)\theta)+\cos((n-1)\theta)=2\cos\theta\cos(n\theta)$, so it follows for all $n$ by induction. Every $x\in[-1,1]$ has the form $\cos\theta$. (2) This follows from the recursion by induction. (3) Both
statements follow from (1), because $\cos(j\pi)=(-1)^j$ and $\cos\frac{(2j+1)\pi}2=0$. The function $\cos$ is strictly decreasing on $[0,\pi]$, since its derivative $-\sin$ is negative on $(0,\pi)$ ({prf:ref}`thm-derivative-monotone`). So the $n$ zeros are distinct, and there are no more, since the degree is $n$.
:::

:::{prf:theorem} Monic polynomials with the least maximum
:label: thm-chebyshev-least-deviation

Let $n\ge1$, and let $q$ be a polynomial of degree $n$ with real coefficients and the leading coefficient $1$. Then
$$
\max_{x\in[-1,1]}|q(x)|\ge2^{1-n},
$$
with equality if and only if $q=2^{1-n}T_n$.
:::

:::{prf:proof}
We work in $C([-1,1])$. Let $f(x)=x^n$ and $p=f-2^{1-n}T_n$. By {prf:ref}`prop-chebyshev-polynomials` $p\in\mathcal P_{n-1}$, and $f-p=2^{1-n}T_n$ has the norm $2^{1-n}$ and takes the values $\pm2^{1-n}$ with alternating signs at the $n+1$ points $\cos\frac{j\pi}n$. By
{prf:ref}`thm-alternation` $p$ is the best approximation to $f$ in $\mathcal P_{n-1}$. The polynomials $q$ in the theorem are the functions $f-r$ with $r\in\mathcal P_{n-1}$. So $\|q\|\ge2^{1-n}$, and equality holds only for $r=p$ ({prf:ref}`thm-haar-spaces`).
:::

:::{prf:corollary} Interpolation at the zeros of Chebyshev polynomials
:label: cor-chebyshev-nodes

Let $n\ge0$, let $x_j=\cos\frac{(2j+1)\pi}{2n+2}$ for $j=0,\dots,n$ be the zeros of $T_{n+1}$, let $f\colon[-1,1]\to\mathbb{R}$ be of class $C^{n+1}$, and let $p\in\mathcal P_n$ be the polynomial with $p(x_j)=f(x_j)$ for all $j$. Then
$$
\|f-p\|\le\frac{\|f^{(n+1)}\|}{2^n\,(n+1)!}.
$$
For every choice of points $x_0,\dots,x_n\in[-1,1]$ we have $\max_{x\in[-1,1]}\prod_j|x-x_j|\ge2^{-n}$, with equality for the zeros of $T_{n+1}$.
:::

:::{prf:proof}
For the zeros of $T_{n+1}$ we have $\prod_j(x-x_j)=2^{-n}T_{n+1}(x)$ by {prf:ref}`prop-chebyshev-polynomials`, and the absolute value is at most $2^{-n}$ on $[-1,1]$. So the first statement follows from {prf:ref}`thm-interpolation-error`, and the second one from
{prf:ref}`thm-chebyshev-least-deviation`.
:::

:::{prf:theorem} Growth outside the interval
:label: thm-chebyshev-growth

Let $p\in\mathcal P_n$ satisfy $|p(x)|\le1$ for all $x\in[-1,1]$. Then $|p(x)|\le|T_n(x)|$ for all $x\in\mathbb{R}$ with $|x|\ge1$.
:::

:::{prf:proof}
For $|x|=1$ we have $|T_n(x)|=1$, by {prf:ref}`prop-chebyshev-polynomials`(3) if $n\ge1$. For $n=0$ the statement is clear. Let $n\ge1$, and suppose that $|p(x_0)|>|T_n(x_0)|$ for some $x_0$ with $|x_0|>1$. Let $c=T_n(x_0)/p(x_0)$, so $|c|<1$. The polynomial $q=T_n-c\,p$ belongs to $\mathcal P_n$, and at the point $\cos\frac{j\pi}n$ it
has the sign of $(-1)^j$, because $|c\,p|<1$ there. By the intermediate value theorem it has $n$ zeros in $(-1,1)$. It also vanishes at $x_0$. So $q=0$, which contradicts the signs.
:::

(sec-jackson-theorem)=
## Jackson's theorem

A *trigonometric polynomial* of degree at most $n$ is a function $q\colon\mathbb{R}\to\mathbb{R}$ of the form
$$
q(t)=c_0+\sum_{k=1}^n(c_k\cos kt+d_k\sin kt)
$$
with real coefficients. By the addition theorems the products $\cos t\cos kt$ and $\cos t\sin kt$ are linear combinations of $\cos(k\pm1)t$ and of $\sin(k\pm1)t$. So for $m\le n$ the function $\cos^mt$ is a trigonometric polynomial of degree at most $n$, and
$\sin t\cos^mt$ with $m<n$ is a linear combination of $\sin t,\sin2t,\dots,\sin nt$. In the other direction $\cos kt=T_k(\cos t)$.

:::{prf:lemma} Approximation of the identity function in the mean
:label: lem-jackson-kernel

For every $n\ge0$ there are real numbers $b_1,\dots,b_n$ such that the function $q(t)=\sum_{k=1}^nb_k\sin kt$ satisfies
$$
\int_{-\pi}^\pi|t-q(t)|\,dt=\frac{\pi^2}{n+1}.
$$
:::

:::{prf:proof}
Let $N=n+1$ and $\xi_j=j\pi/N$ for $j=0,\dots,N$. The numbers $\cos\xi_1,\dots,\cos\xi_n$ are distinct, and $\sin\xi_j>0$ for $1\le j\le n$. If $n\ge1$, then by {prf:ref}`thm-lagrange-interpolation` there is $Q\in\mathcal P_{n-1}$ with $Q(\cos\xi_j)=\xi_j/\sin\xi_j$ for $j=1,\dots,n$. The function
$q(t)=\sin t\,Q(\cos t)$ is a linear combination of $\sin t,\dots,\sin nt$ with $q(\xi_j)=\xi_j$. For $n=0$ let $q=0$.

*The sign of $h(t)=t-q(t)$ on $(0,\pi)$.* The derivative $h'(t)=1-\sum_kkb_k\cos kt$ is $R(\cos t)$ with $R=1-\sum_kkb_kT_k\in\mathcal P_n$. It is not identically zero, because its integral over $[0,\pi]$ is $\pi$. The function $h$ vanishes at $\xi_0,\xi_1,\dots,\xi_n$, so by Rolle's theorem $h'$ has a zero $t_j\in(\xi_{j-1},\xi_j)$ for
$j=1,\dots,n$. The polynomial $R$ has at most $n$ zeros and $\cos$ is injective on $[0,\pi]$, so $h'$ has no other zeros in $(0,\pi)$. Since $h'$ is continuous, it has a constant sign between them ({prf:ref}`thm-intermediate-value-order`). Hence, by {prf:ref}`thm-derivative-monotone`, $h$ is strictly monotone on the intervals $[0,t_1],[t_1,t_2],\dots,[t_n,\pi]$ (on $[0,\pi]$ if $n=0$), and its only zero in each of them is $\xi_0,\xi_1,\dots,\xi_n$, respectively. So $h$ changes its sign on $(0,\pi)$ exactly
at the points $\xi_1,\dots,\xi_n$. Let $s(t)=(-1)^j$ for $\xi_j<t<\xi_{j+1}$ and $0\le j\le n$. Then $h\,s$ has a constant sign on $(0,\pi)$ apart from finitely many zeros.

*Orthogonality.* We extend $s$ to an odd function on $(-\pi,\pi)$ and to a function on $\mathbb{R}$ with the period $2\pi$; the values at the multiples of $\pi/N$ do not matter. Then $s(t)$ is the sign of $\sin Nt$ whenever $\sin Nt\ne0$, so $s(t+\pi/N)=-s(t)$. For $1\le k\le n$ let $I=\int_{-\pi}^\pi s(t)e^{ikt}\,dt$. Since the integrand has the period $2\pi$,
$$
I=\int_{-\pi}^\pi s(t+\pi/N)\,e^{ik(t+\pi/N)}\,dt=-e^{ik\pi/N}I.
$$
As $0<k<N$, the number $e^{ik\pi/N}$ is not $-1$, so $I=0$. Because $s$ is odd, $\int_0^\pi s(t)\sin kt\,dt=0$ for $k=1,\dots,n$, and therefore $\int_0^\pi s\,q\,dt=0$.

*Conclusion.* The function $|t-q(t)|$ is even, so
$$
\begin{aligned}
&\int_{-\pi}^\pi|h|\,dt=2\,\Bigl|\int_0^\pi s(t)\,h(t)\,dt\Bigr|=2\,\Bigl|\int_0^\pi s(t)\,t\,dt\Bigr|\\
&\quad =2\,\Bigl|\sum_{j=0}^{N-1}(-1)^j\,\frac{(2j+1)\pi^2}{2N^2}\Bigr|=\frac{\pi^2}N,
\end{aligned}
$$
because $\sum_{j=0}^{N-1}(-1)^j(2j+1)=(-1)^{N-1}N$.
:::

:::{prf:theorem} Jackson's theorem for periodic functions
:label: thm-jackson-trigonometric

Let $f\colon\mathbb{R}\to\mathbb{R}$ be a continuous function with the period $2\pi$, and let $n\ge0$.

1. If $f$ is of class $C^1$ with $|f'|\le M$, there is a trigonometric polynomial $q$ of degree at most $n$ with $|f(x)-q(x)|\le\frac{\pi M}{2(n+1)}$ for all $x\in\mathbb{R}$.
1. There is a trigonometric polynomial $q$ of degree at most $n$ with $|f(x)-q(x)|\le\frac32\,\omega_f\bigl(\frac\pi{n+1}\bigr)$ for all $x\in\mathbb{R}$.
:::

:::{prf:proof}
The function $f$ is uniformly continuous on $[0,4\pi]$ ({prf:ref}`thm-heine-cantor`), and so on $\mathbb{R}$ because of its period. So $\omega_f$ is defined.

(1) Integration by parts gives
$$
\begin{aligned}
&\int_{-\pi}^\pi tf'(t+x+\pi)\,dt=\pi f(x+2\pi)+\pi f(x)-\int_{-\pi}^\pi f(t+x+\pi)\,dt\\
&\quad =2\pi f(x)-\int_{-\pi}^\pi f(t)\,dt.
\end{aligned}
$$
Let $q_0(t)=\sum_{k=1}^nb_k\sin kt$ be the function of {prf:ref}`lem-jackson-kernel`, and let
$$
q(x)=\frac1{2\pi}\int_{-\pi}^\pi f(t)\,dt+\frac1{2\pi}\int_{-\pi}^\pi q_0(t)\,f'(t+x+\pi)\,dt.
$$
The last integral is equal to $\int_{-\pi}^\pi q_0(t-x-\pi)f'(t)\,dt$, because the integrand has the period $2\pi$. By the addition theorem for $\sin(k(t-x-\pi))$ it is a trigonometric polynomial in $x$ of degree at most $n$. So $q$ is such a polynomial too, and
$$
|f(x)-q(x)|=\frac1{2\pi}\Bigl|\int_{-\pi}^\pi(t-q_0(t))\,f'(t+x+\pi)\,dt\Bigr|\le\frac M{2\pi}\cdot\frac{\pi^2}{n+1}=\frac{\pi M}{2(n+1)}.
$$

(2) For $\delta>0$ let $\varphi(x)=\frac1{2\delta}\int_{x-\delta}^{x+\delta}f(t)\,dt$. This function has the period $2\pi$, and it is of class $C^1$ with $\varphi'(x)=\frac1{2\delta}(f(x+\delta)-f(x-\delta))$. So $|\varphi'|\le\frac1{2\delta}\,\omega_f(2\delta)\le\frac1\delta\,\omega_f(\delta)$, since $f(x+\delta)-f(x-\delta)$ is the sum of
$f(x+\delta)-f(x)$ and $f(x)-f(x-\delta)$. Also $|f(x)-\varphi(x)|\le\frac1{2\delta}\int_{x-\delta}^{x+\delta}|f(x)-f(t)|\,dt\le\omega_f(\delta)$. By (1) there is a trigonometric polynomial $q$ of degree at most $n$ with
$$
|f-q|\le|f-\varphi|+|\varphi-q|\le\Bigl(1+\frac\pi{2(n+1)\delta}\Bigr)\,\omega_f(\delta).
$$
For $\delta=\frac\pi{n+1}$ this is the statement.
:::

:::{prf:theorem} Jackson's theorem for polynomials
:label: thm-jackson-algebraic

Let $f\in C([-1,1])$ and $n\ge0$.

1. We have $E_n(f)\le\frac32\,\omega_f\bigl(\frac\pi{n+1}\bigr)$.
1. If $f$ is of class $C^k$ with $1\le k\le n+1$, then
$$
E_n(f)\le\Bigl(\frac\pi2\Bigr)^k\frac{(n+1-k)!}{(n+1)!}\,\|f^{(k)}\|.
$$
:::

:::{prf:proof}
Let $g(t)=f(\cos t)$, an even continuous function with the period $2\pi$. If $q$ is a trigonometric polynomial of degree at most $n$ with $|g-q|\le\eta$, then also $|g(t)-\frac12(q(t)+q(-t))|\le\eta$. The function $\frac12(q(t)+q(-t))$ is a linear combination of $1,\cos t,\dots,\cos nt$, so it has the
form $p(\cos t)$ with $p\in\mathcal P_n$, by {prf:ref}`prop-chebyshev-polynomials`(1). Hence $\|f-p\|\le\eta$ and $E_n(f)\le\eta$.

(1) As $|\cos s-\cos t|\le|s-t|$ ({prf:ref}`thm-mean-value`), we have $\omega_g\le\omega_f$. So the statement follows from {prf:ref}`thm-jackson-trigonometric`(2).

(2) Let $f$ be of class $C^1$. Then $g'(t)=-f'(\cos t)\sin t$, so $|g'|\le\|f'\|$, and {prf:ref}`thm-jackson-trigonometric`(1) gives $E_n(f)\le\frac\pi{2(n+1)}\|f'\|$. This is the statement for $k=1$. If $n\ge1$, let $r\in\mathcal P_{n-1}$ be a best approximation to $f'$, and let $p\in\mathcal P_n$ be a
polynomial with $p'=r$. Then
$$
E_n(f)=E_n(f-p)\le\frac\pi{2(n+1)}\,\|f'-r\|=\frac\pi{2(n+1)}\,E_{n-1}(f').
$$
The statement for $k\ge2$ follows by induction on $k$, applied to $f'$ and $n-1$, because $\frac1{n+1}\cdot\frac{(n+1-k)!}{n!}=\frac{(n+1-k)!}{(n+1)!}$.
:::

So for a function of class $C^k$ on $[-1,1]$ the distance $E_n(f)$ is at most a constant times $n^{-k}$. For a function on $[a,b]$ one applies the theorem to $s\mapsto f(\frac{a+b}2+\frac{b-a}2s)$. Since $\omega_f(\delta)\to0$ as $\delta\to0$, part (1) contains the Weierstrass approximation theorem.

% history

Chebyshev studied best approximation by polynomials in a memoir of 1859. According to Kohlenbach, Kirchberger's dissertation of 1902 was the first to prove, on the basis of this work, that there is a best approximation and that it is unique (p. 71 of {cite}`Kohlenbach1993`), {cite:p}`Chebyshev1859`, {cite:p}`Kirchberger1902`. The
alternation theorem carries the names of Chebyshev and Kirchberger in that paper (Theorem 5.9 of {cite}`Kohlenbach1993`). Powell calls {prf:ref}`thm-alternation` the characterisation theorem (Theorem 7.2 of {cite}`Powell1981`), and Atkinson calls it the Chebyshev equioscillation theorem (Theorem 4.10 of {cite}`Atkinson1989`).

Weierstrass proved in 1885 that polynomials approximate every continuous function (see the History of [](#sec-stone-weierstrass)). In a thesis of 1911 Jackson estimated the error for periodic functions that satisfy a Lipschitz condition (p. 152 of {cite}`Deutsch2001`), {cite:p}`Jackson1911`. The constant
$\frac\pi{2(n+1)}$ in {prf:ref}`thm-jackson-trigonometric`(1) is the best possible; Powell attributes this to a paper of Achieser and Krein
of 1937 and to Favard (p. 321 of {cite}`Powell1981`).

In a note of 1912 Bernstein introduced his polynomials and derived their convergence from Bernoulli's law of large numbers {cite:p}`Bernstein1912`. Billingsley's book on probability has this proof (Theorem 6.2 of {cite}`Billingsley1995`), and Semadeni's book on spaces of continuous functions
deduces the convergence from a lemma on sequences of nonnegative linear functionals (7.3.2 and 7.3.3 of {cite}`Semadeni1971`). In 1953 Korovkin observed that the proof uses only the positivity of the operators and the convergence for the functions $1$, $x$, and $x^2$ (p. 152 of {cite}`Deutsch2001`), {cite:p}`Korovkin1953`. Bohman had
proved similar theorems a year before (pp. 152–153 of {cite}`Deutsch2001`), (p. 3 of {cite}`LukesMalyNetukaSpurny2010`), {cite:p}`Bohman1952`.

Haar characterised the spaces with unique best approximations in 1918 (p. 70 of {cite}`Kohlenbach1993`), {cite:p}`Haar1918`. The most common proof of the uniqueness for polynomials appeared first in the book of de la Vallée Poussin of 1919 (p. 71 of {cite}`Kohlenbach1993`), {cite:p}`ValleePoussin1919`. {prf:ref}`thm-de-la-vallee-poussin-bound` bears
his name in Atkinson's book (Theorem 4.9 of {cite}`Atkinson1989`). Most of the statements and many of the proofs on this page are those of Powell's book {cite:p}`Powell1981`.

% formalisation-note

The formalisation links on this page point to Mathlib and to the Tau Ceti library. Mathlib proves the convergence of the Bernstein polynomials in `Mathlib/Analysis/SpecialFunctions/Bernstein.lean` (by Kim Morrison),
interpolation in `Mathlib/LinearAlgebra/Lagrange.lean` (by Kenny Lau and Wrenna Robson), and the properties of the Chebyshev polynomials in the files `Basic.lean`, `RootsExtrema.lean`, and `Extremal.lean` of the directory
`Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev` (by Johan Commelin and Yuval Filmus). The definition of these polynomials is in `Mathlib/RingTheory/Polynomial/Chebyshev.lean` (by Johan Commelin, Julian Kuelshammer, Heather Macbeth, and Mitchell Lee). Haar spaces are in `TauCeti/Analysis/Approximation/HaarSpace.lean` (by the Tau Ceti contributors), and the error of interpolation is in `TauCeti/Analysis/Polynomial/InterpolationError.lean` (by the same authors). Korovkin's theorem, the alternation theorem, and Jackson's theorem are in neither library at the commits used here.
