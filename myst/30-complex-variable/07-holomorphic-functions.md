(sec-holomorphic-functions)=
# Holomorphic functions

A holomorphic function is a function of a complex variable, defined on an open set, that has a complex derivative at every point. The condition is much stronger than the existence of partial derivatives, because the difference quotient must have the same limit from all directions. For a function that is real differentiable, the condition is equivalent to a pair of partial differential equations, the Cauchy–Riemann equations. For instance, polynomials and the exponential function are holomorphic on the whole plane, but $z\mapsto\overline z$ has no complex derivative at any point. The sum of a convergent power series is holomorphic in the disc of convergence, and [](#sec-cauchy-integral-formula) shows that, conversely, every holomorphic function is locally the sum of a power series.

This page contains:

* the definition of holomorphic functions ({prf:ref}`def-holomorphic-function`) and the rules for complex derivatives ({prf:ref}`prop-holomorphic-rules`);
* the Cauchy–Riemann equations ({prf:ref}`thm-cauchy-riemann`), functions that are not holomorphic ({prf:ref}`ex-conjugation-not-holomorphic`), and the relation with conformal maps ({prf:ref}`def-conformal-at-point` and {prf:ref}`prop-conformal-holomorphic`);
* the functions with derivative zero ({prf:ref}`prop-zero-derivative-constant`);
* the radius of convergence of a power series ({prf:ref}`def-radius-of-convergence` and {prf:ref}`thm-cauchy-hadamard`), differentiation term by term ({prf:ref}`thm-power-series-derivative`), and analytic functions ({prf:ref}`def-complex-analytic-function`);
* the complex exponential function ({prf:ref}`prop-complex-exponential`).

**Conventions.** Throughout, $U$ is an open subset of $\mathbb{C}$, and $E$ is a complex Banach space with norm $\|\cdot\|$. The main case is $E=\mathbb{C}$ with $\|w\|=|w|$, and the reader may think of this case everywhere. For $c\in\mathbb{C}$ and $R>0$ let $B(c,R)=\{z\in\mathbb{C}:|z-c|<R\}$ and $\overline B(c,R)=\{z\in\mathbb{C}:|z-c|\le R\}$ be the open and the closed disc with centre $c$ and radius $R$, and let $B(c,\infty)=\mathbb{C}$. We identify $\mathbb{C}$ with $\mathbb{R}^2$, so that $x+iy$ is the point $(x,y)$.

## Complex derivatives

:::{prf:definition} Holomorphic function
:label: def-holomorphic-function

A function $f\colon U\to E$ is *complex differentiable* at $z\in U$ if the limit
$$
f'(z)=\lim_{h\to0}\frac{f(z+h)-f(z)}h
$$
exists in $E$, where $h$ runs through the nonzero complex numbers with $z+h\in U$. Then $f'(z)$ is the *derivative* of $f$ at $z$. The function $f$ is *holomorphic* if it is complex differentiable at every point of $U$. An *entire* function is a holomorphic function on $\mathbb{C}$. If $f$ is holomorphic and $f'\colon U\to E$ is holomorphic too, then $f''=(f')'$ is the second derivative of $f$. The higher derivatives $f^{(n)}$, with $f^{(0)}=f$, are defined in the same way as long as they exist.
:::

Every linear map from $\mathbb{C}$ to $E$ is of the form $h\mapsto hv$ with $v\in E$. So $f$ is complex differentiable at $z$ if and only if it is Fréchet differentiable at $z$ in the sense of {prf:ref}`def-frechet-derivative`, for normed spaces over $\mathbb{C}$, and then $Df(z)h=hf'(z)$. The derivative of a function on an interval of $\mathbb{R}$ ({prf:ref}`def-derivative`) is the limit of the same quotients for real $h$.

:::{prf:proposition} Rules for complex derivatives
:label: prop-holomorphic-rules

1. If $f\colon U\to E$ is complex differentiable at $z$, then $f$ is continuous at $z$.
1. Let $f,g\colon U\to E$ and $\varphi\colon U\to\mathbb{C}$ be complex differentiable at $z$, and let $a,b\in\mathbb{C}$. Then $af+bg$ and $\varphi f$ are complex differentiable at $z$, with derivatives $af'(z)+bg'(z)$ and $\varphi'(z)f(z)+\varphi(z)f'(z)$. If $\varphi(z)\ne0$, then $1/\varphi$ is complex differentiable at $z$ with derivative $-\varphi'(z)/\varphi(z)^2$.
1. (Chain rule) Let $V\subseteq\mathbb{C}$ be open, let $\varphi\colon V\to U$ be complex differentiable at $w$, and let $f\colon U\to E$ be complex differentiable at $\varphi(w)$. Then $(f\circ\varphi)'(w)=\varphi'(w)f'(\varphi(w))$. The same holds if $\varphi$ is a function from an interval of $\mathbb{R}$ to $U$ that is differentiable at the point $w$ of the interval ({prf:ref}`def-derivative`).
1. If $T$ is a bounded linear map from $E$ to a complex Banach space $F$ and $f\colon U\to E$ is complex differentiable at $z$, then $(Tf)'(z)=T(f'(z))$.
1. For $n\ge1$ the function $z\mapsto z^n$ is entire with derivative $nz^{n-1}$. So every polynomial is an entire function, and the quotient $P/Q$ of two polynomials is holomorphic on the set where $Q$ is not zero.

:::

:::{prf:proof}
(1) We have $f(z+h)-f(z)=h\cdot\frac{f(z+h)-f(z)}h\to0\cdot f'(z)=0$ as $h\to0$.

(2) The claim for $af+bg$ is clear. For the product we write
$$
\begin{aligned}
&\frac{\varphi(z+h)f(z+h)-\varphi(z)f(z)}h\\
&\qquad=\frac{\varphi(z+h)-\varphi(z)}h\,f(z+h)+\varphi(z)\,\frac{f(z+h)-f(z)}h
\end{aligned}
$$
and use that $f$ is continuous at $z$. If $\varphi(z)\ne0$, then $\varphi$ is not zero near $z$ by (1), and
$$
\frac1h\Bigl(\frac1{\varphi(z+h)}-\frac1{\varphi(z)}\Bigr)=-\frac{\varphi(z+h)-\varphi(z)}h\cdot\frac1{\varphi(z+h)\varphi(z)}\to-\frac{\varphi'(z)}{\varphi(z)^2}.
$$

(3) Let $z=\varphi(w)$. Let $\rho(\zeta)=\frac{f(\zeta)-f(z)}{\zeta-z}-f'(z)$ for $\zeta\in U\setminus\{z\}$, and let $\rho(z)=0$. Then $\rho$ is continuous at $z$, and $f(\zeta)-f(z)=(\zeta-z)(f'(z)+\rho(\zeta))$ for all $\zeta\in U$. With $\zeta=\varphi(w+h)$ we get
$$
\frac{f(\varphi(w+h))-f(\varphi(w))}h=\frac{\varphi(w+h)-\varphi(w)}h\bigl(f'(z)+\rho(\varphi(w+h))\bigr).
$$
Since $\varphi$ is continuous at $w$, the right-hand side tends to $\varphi'(w)f'(z)$. The argument is the same for a function $\varphi$ on an interval.

(4) This follows from $\frac{Tf(z+h)-Tf(z)}h=T\bigl(\frac{f(z+h)-f(z)}h\bigr)$ and the continuity of $T$ ({prf:ref}`prop-bounded-operators`).

(5) The function $z\mapsto z$ has derivative $1$, and the claim for $z^n$ follows from the product rule by induction on $n$. The rest follows from (2).
:::

## The Cauchy–Riemann equations

:::{prf:theorem} Cauchy–Riemann equations
:label: thm-cauchy-riemann

Let $f\colon U\to E$ be a function, and let $z\in U$. The function $f$ is *real differentiable* at $z$ if it is differentiable as a function of two real variables ({prf:ref}`def-differentiability-normed-spaces`), that is, if there is a real-linear map $L\colon\mathbb{C}\to E$ with $\|f(z+h)-f(z)-L(h)\|/|h|\to0$ as $h\to0$. In this case $L$ is unique. It is the *real derivative* of $f$ at $z$, and $\partial_xf(z)=L(1)$ and $\partial_yf(z)=L(i)$ are the partial derivatives of $f$ at $z$. The function $f$ is complex differentiable at $z$ if and only if it is real differentiable at $z$ and
$$
\partial_yf(z)=i\,\partial_xf(z).
$$
Then $f'(z)=\partial_xf(z)=-i\,\partial_yf(z)$. For a complex-valued function $f=u+iv$ with real-valued $u$ and $v$, the condition is the pair of equations
$$
\partial_xu(z)=\partial_yv(z),\qquad\partial_yu(z)=-\partial_xv(z).
$$
:::

:::{prf:proof}
If $f$ is real differentiable at $z$ with the map $L$, then $L(h)=\lim_{t\to0}\frac{f(z+th)-f(z)}t$ for all $h\in\mathbb{C}$, where $t$ is real. So $L$ is unique.

Let $f$ be complex differentiable at $z$, and let $L(h)=hf'(z)$. This map is real-linear, and $\|f(z+h)-f(z)-L(h)\|/|h|\to0$ as $h\to0$. So $f$ is real differentiable at $z$, with $\partial_xf(z)=L(1)=f'(z)$ and $\partial_yf(z)=L(i)=if'(z)$. This proves the equation and the formulas for $f'(z)$.

Conversely let $f$ be real differentiable at $z$ with $L(i)=iL(1)$. For $h=s+it$ with real $s$ and $t$ we get $L(h)=sL(1)+tL(i)=hL(1)$. So
$$
\Bigl\|\frac{f(z+h)-f(z)}h-L(1)\Bigr\|=\frac{\|f(z+h)-f(z)-L(h)\|}{|h|}\to0
$$
as $h\to0$, and $f$ is complex differentiable at $z$ with $f'(z)=L(1)$.

If $f=u+iv$, then $\partial_yf(z)=\partial_yu(z)+i\,\partial_yv(z)$ and $i\,\partial_xf(z)=-\partial_xv(z)+i\,\partial_xu(z)$. We compare the real and the imaginary parts.
:::

So for a holomorphic function $f=u+iv$ we have $f'=\partial_xu+i\,\partial_xv$, and the Jacobian determinant of $f$ at $z$ is $\partial_xu\,\partial_yv-\partial_yu\,\partial_xv=|f'(z)|^2$.

:::{prf:example} Functions that are not holomorphic
:label: ex-conjugation-not-holomorphic

1. The function $f(z)=\overline z$ is real differentiable at every point, but $\partial_xf=1$ and $\partial_yf=-i\ne i\,\partial_xf$. So it is not complex differentiable at any point.
1. Let $f(z)=|z|^2=x^2+y^2$. Here $\partial_xf(z)=2x$ and $\partial_yf(z)=2y$ are real numbers, and the equation $\partial_yf(z)=i\,\partial_xf(z)$ holds only if $x=y=0$. The function $f$ is complex differentiable at $0$ and at no other point, and there is no open set on which it is holomorphic.

:::

:::{prf:definition} Conformal at a point
:label: def-conformal-at-point

A function $f\colon U\to\mathbb{C}$ is *conformal* at $z\in U$ if there are a number $\lambda>0$ and a real-linear isometry $A\colon\mathbb{C}\to\mathbb{C}$ with
$$
\frac{|f(z+h)-f(z)-\lambda A(h)|}{|h|}\to0\qquad\text{as }h\to0,
$$
that is, if $f$ is real differentiable at $z$ and its real derivative at $z$ is $\lambda A$.
:::

The maps $\lambda A$ are the linear similarities of the Euclidean plane $\mathbb{C}=\mathbb{R}^2$. They are the injective real-linear maps that preserve the size of angles.

:::{prf:proposition} Conformal maps
:label: prop-conformal-holomorphic

Let $f\colon U\to\mathbb{C}$ be a function, and let $z\in U$. Then $f$ is conformal at $z$ if and only if $f$ or its complex conjugate $\overline f$ is complex differentiable at $z$ with a derivative that is not zero.
:::

:::{prf:proof}
Assume first that $f$ or $\overline f$ is complex differentiable at $z$, with derivative $a\ne0$. Then $f$ is real differentiable at $z$, and its real derivative is $h\mapsto ah$ or $h\mapsto\overline{ah}$. Both maps are $|a|$ times a linear isometry, so $f$ is conformal at $z$.

Conversely let the real derivative of $f$ at $z$ be $L=\lambda A$ with $\lambda>0$ and a linear isometry $A$. Then $a=A(1)$ and $b=A(i)$ satisfy $|a|=|b|=1$ and $|a+b|^2=|A(1+i)|^2=2$. Since $|a+b|^2=2+2\operatorname{Re}(b\overline a)$, the number $b\overline a$ has absolute value $1$ and real part $0$, so $b=ia$ or $b=-ia$. In the first case $L(i)=iL(1)$, and $f$ is complex differentiable at $z$ with derivative $\lambda a\ne0$ by {prf:ref}`thm-cauchy-riemann`. In the second case the real derivative $h\mapsto\overline{L(h)}$ of $\overline f$ maps $i$ to $\overline{-iL(1)}=i\,\overline{L(1)}$, and the same argument applies to $\overline f$.
:::

:::{prf:proposition} Functions with derivative zero
:label: prop-zero-derivative-constant

Let $U$ be connected, and let $f\colon U\to E$ be a holomorphic function with $f'(z)=0$ for all $z\in U$. Then $f$ is constant.
:::

:::{prf:proof}
Let $B(c,r)\subseteq U$ and $z\in B(c,r)$, and let $T\in E^*$ be a continuous linear functional. By {prf:ref}`prop-holomorphic-rules`(3) and (4) the function $t\mapsto T(f(c+t(z-c)))$ on $[0,1]$ has derivative $0$. Its real and imaginary parts are constant by the mean value theorem ({prf:ref}`thm-mean-value`(1)), so $T(f(z)-f(c))=0$. This holds for all $T\in E^*$, and therefore $f(z)=f(c)$ ({prf:ref}`cor-norming-functionals`).

So $f$ is constant on every disc in $U$. For $c\in U$ the set $\{z\in U:f(z)=f(c)\}$ is therefore open, and its complement in $U$ is open too. Since $U$ is connected, this set is $U$.
:::

{prf:ref}`cor-zero-derivative`(2) is the analogue for differentiable maps on connected open subsets of real normed spaces.

## Power series

:::{prf:definition} Power series and radius of convergence
:label: def-radius-of-convergence

Let $a_0,a_1,a_2,\ldots\in E$ and $c\in\mathbb{C}$. The series
$$
\sum_{n=0}^\infty(z-c)^n\,a_n
$$
is the *power series* with centre $c$ and coefficients $a_n$. Its *radius of convergence* $R\in[0,\infty]$ is the supremum of the numbers $r\ge0$ for which the sequence $(\|a_n\|r^n)_{n\ge0}$ is bounded.
:::

:::{prf:theorem} Cauchy–Hadamard theorem
:label: thm-cauchy-hadamard

Let $R$ be the radius of convergence of the power series $\sum_n(z-c)^na_n$.

1. If $0\le r<R$, then $\sum_n\|a_n\|r^n<\infty$. So the power series converges absolutely for $|z-c|<R$, and it converges uniformly on $\overline B(c,r)$ for every $r$ with $0<r<R$.
1. If $|z-c|>R$, then the terms $(z-c)^na_n$ are unbounded, and the power series diverges.
1. We have
   $$
   \frac1R=\limsup_{n\to\infty}\|a_n\|^{1/n},
   $$
   where $\frac10=\infty$ and $\frac1\infty=0$.

:::

:::{prf:proof}
(1) There is a number $s$ with $r<s$ for which $\|a_n\|s^n\le M$ for all $n$, with a constant $M$. Then $\|a_n\|r^n\le M(r/s)^n$, and the geometric series converges. For $|z-c|\le r$ the terms of the power series have norm at most $\|a_n\|r^n$. Since $E$ is complete, the power series converges, uniformly on $\overline B(c,r)$.

(2) This is the definition of $R$.

(3) Let $q=\limsup_n\|a_n\|^{1/n}$. If $r>0$ and the sequence $\|a_n\|r^n$ is bounded by $M\ge1$, then $\|a_n\|^{1/n}\le M^{1/n}/r$, and hence $q\le\frac1r$. So $q\le\frac1R$. Conversely let $r>0$ with $q<\frac1r$. Then $\|a_n\|^{1/n}\le\frac1r$ for all large $n$, so $\|a_n\|r^n\le1$ for these $n$, and $r\le R$. So $\frac1R\le q$.
:::

The series $\sum_nz^n$, $\sum_n\frac{z^n}n$, and $\sum_n\frac{z^n}{n^2}$ have radius of convergence $1$. At the points $z$ with $|z|=1$ the first one diverges, the third one converges, and the second one diverges for $z=1$ and converges for $z=-1$. So the behaviour on the circle $|z-c|=R$ depends on the series.

:::{prf:theorem} Termwise differentiation of power series
:label: thm-power-series-derivative

Let the power series $\sum_n(z-c)^na_n$ have the radius of convergence $R>0$, and let $f(z)$ be its sum for $z\in B(c,R)$.

1. The power series $\sum_{n\ge1}n(z-c)^{n-1}a_n$ has the radius of convergence $R$. The function $f\colon B(c,R)\to E$ is holomorphic, and $f'(z)=\sum_{n\ge1}n(z-c)^{n-1}a_n$.
1. The function $f$ has derivatives of all orders in $B(c,R)$, and $a_n=\frac1{n!}f^{(n)}(c)$ for all $n\ge0$.
1. If two power series with centre $c$ converge and have the same sum in a disc $B(c,r)$ with $r>0$, then they have the same coefficients.

:::

:::{prf:proof}
We can assume that $c=0$. Let $R'$ be the radius of convergence of the derived series. For $n\ge1$ and $r>0$ we have $\|a_n\|r^n\le r\cdot n\|a_n\|r^{n-1}$, so $R'\le R$. If $0<r<s<R$ and $\|a_n\|s^n\le M$ for all $n$, then $n\|a_n\|r^{n-1}\le\frac Mr\,n(\frac rs)^n$, and the right-hand side is bounded in $n$. So $R'\ge R$.

Let $|z|<r<R$, and let $0<|h|\le r-|z|$. By the binomial formula, and since $\binom nk\le\binom n2\binom{n-2}{k-2}$ for $2\le k\le n$,
$$
\begin{aligned}
\bigl|(z+h)^n-z^n-nhz^{n-1}\bigr|&\le\sum_{k=2}^n\binom nk|h|^k|z|^{n-k}\\
&\le\binom n2|h|^2(|z|+|h|)^{n-2}\le\binom n2|h|^2r^{n-2}
\end{aligned}
$$
for $n\ge2$. Therefore
$$
\Bigl\|\frac{f(z+h)-f(z)}h-\sum_{n\ge1}nz^{n-1}a_n\Bigr\|\le|h|\sum_{n\ge2}\binom n2\|a_n\|r^{n-2}.
$$
By the first step, used twice, the power series $\sum_{n\ge2}n(n-1)z^{n-2}a_n$ has the radius of convergence $R$, so the sum on the right is finite by {prf:ref}`thm-cauchy-hadamard`(1). The right-hand side tends to $0$ as $h\to0$. This proves (1).

By induction $f$ has derivatives of all orders, and $f^{(n)}(z)=\sum_{k\ge n}k(k-1)\cdots(k-n+1)z^{k-n}a_k$. At $z=0$ only the term with $k=n$ is left, and $f^{(n)}(0)=n!\,a_n$. This proves (2), and (3) follows, because the derivatives at $c$ depend only on the values of the function in $B(c,r)$.
:::

:::{prf:definition} Analytic function of a complex variable
:label: def-complex-analytic-function

A function $f\colon U\to E$ is *analytic* if for every $c\in U$ there are a number $r>0$ with $B(c,r)\subseteq U$ and a power series $\sum_n(z-c)^na_n$ that converges to $f(z)$ for every $z\in B(c,r)$. By {prf:ref}`thm-power-series-derivative` the coefficients are $a_n=\frac1{n!}f^{(n)}(c)$, and the power series is the *Taylor series* of $f$ at $c$.
:::

So analytic functions are holomorphic. The converse is true ({prf:ref}`thm-holomorphic-analytic`). In particular the sum of a power series is analytic in its disc of convergence.

## The exponential function

:::{prf:proposition} Complex exponential function
:label: prop-complex-exponential

For $z\in\mathbb{C}$ let $\exp(z)=e^z=\sum_{n=0}^\infty\frac{z^n}{n!}$. This is the exponential of {prf:ref}`def-banach-exponential` in the Banach algebra $\mathbb{C}$.

1. The series converges for every $z\in\mathbb{C}$. The function $\exp$ is entire, and $\exp'=\exp$.
1. For $z,w\in\mathbb{C}$ we have $e^{z+w}=e^ze^w$. In particular $e^z\ne0$.
1. For $x,y\in\mathbb{R}$ we have $e^{x+iy}=e^x(\cos y+i\sin y)$. So $|e^z|=e^{\operatorname{Re}z}$ for every $z\in\mathbb{C}$.
1. We have $e^z=e^w$ if and only if $z-w=2\pi ik$ for an integer $k$. Every complex number that is not $0$ is equal to $e^z$ for some $z\in\mathbb{C}$.

:::

:::{prf:proof}
(1) For every $r\ge0$ the sequence $r^n/n!$ is bounded. So the radius of convergence is $\infty$, and the claim follows from {prf:ref}`thm-cauchy-hadamard` and {prf:ref}`thm-power-series-derivative`(1).

(2) Let $a\in\mathbb{C}$, and let $g(\zeta)=e^\zeta e^{a-\zeta}$. By {prf:ref}`prop-holomorphic-rules` the function $g$ is entire, and $g'(\zeta)=e^\zeta e^{a-\zeta}-e^\zeta e^{a-\zeta}=0$. By {prf:ref}`prop-zero-derivative-constant` $g$ is constant, and its value is $g(0)=e^a$. For $a=z+w$ and $\zeta=z$ we get $e^ze^w=e^{z+w}$. For $w=-z$ the product is $1$, so $e^z\ne0$.

(3) By (2) $e^{x+iy}=e^xe^{iy}$. The terms of the series of $e^{iy}$ with even $n$ are $(-1)^ky^{2k}/(2k)!$, and those with odd $n$ are $i(-1)^ky^{2k+1}/(2k+1)!$. Their sums are $\cos y$ and $i\sin y$. As $|\cos y+i\sin y|=1$ and $e^x>0$ ({prf:ref}`prop-exponential-logarithm-powers`(4) and (1)), we get $|e^{x+iy}|=e^x$.

(4) By (2) the equation $e^z=e^w$ means $e^{z-w}=1$, and by {prf:ref}`prop-exponential-logarithm-powers`(5) this is the case if and only if $z-w=2\pi ik$ for an integer $k$. Let $\zeta\ne0$. By {prf:ref}`prop-exponential-logarithm-powers`(1) we have $|\zeta|=e^x$ for some $x\in\mathbb{R}$, and by part (6) $\zeta/|\zeta|=e^{iy}$ for some $y\in\mathbb{R}$. So $\zeta=e^{x+iy}$.
:::

% history

Whittaker and Watson attribute the definition of an analytic function by the difference quotient
to Cauchy, and the pair of equations of {prf:ref}`thm-cauchy-riemann` to Riemann (Section 5.12 of
{cite}`WhittakerWatson1920`). According to Lebl, the equations first appeared in the work of
d'Alembert, and Euler was the first to connect them with analytic functions (Section 2.1, p. 28 of
{cite}`Lebl2026`). In his dissertation of 1851 Riemann defines a function of a complex variable by
the condition that the differential quotient does not depend on the direction. He shows that the
corresponding map is then a similarity in the smallest parts, with exceptions where the derivative
is zero or infinite, and that the pair of equations is necessary and sufficient for the condition
(Articles 1, 3, and 4 of {cite}`Riemann1851`).

Whittaker and Watson mention *regular* and *holomorphic* as other words for *analytic*. They
report that Borel, for functions with infinitely many singularities, distinguished monogenic
functions, which have a complex derivative, from analytic ones (p. 84 and Section 5.51, p. 99 of
{cite}`WhittakerWatson1920`). On an open set the two notions agree by
{prf:ref}`thm-holomorphic-analytic`.

In 1821 Cauchy determined where a power series in a complex variable converges (compare
{prf:ref}`thm-cauchy-hadamard`): if $A$ is the largest limit of the $n$th root of the absolute
value of the $n$th coefficient, then the series converges for $|x|<\frac1A$ and diverges for
$|x|>\frac1A$ (Chapter IX, §2, Theorem 1 of {cite}`Cauchy1821`). He treats real coefficients.
According to Cartwright, the thesis of Hadamard on Taylor series begins with a proof of this test
and a clear definition of the upper limit, with only vague references to Abel and Cauchy (p. 732
of {cite}`Cartwright1965`).

Rudin treats functions with values in a topological vector space (Chapter 3 of {cite}`Rudin1991`).
He calls the functions of {prf:ref}`def-holomorphic-function` strongly holomorphic, and a function
$f$ weakly holomorphic if $T\circ f$ is holomorphic for every continuous linear functional $T$.
For values in a Banach space the two notions agree, and Rudin attributes this result to a paper of
Dunford of 1938 (Appendix B, p. 401 of {cite}`Rudin1991`).

For complex-valued functions the page follows the textbook of Lebl {cite:p}`Lebl2026`. Most proofs
are the same for functions with values in a Banach space; {prf:ref}`prop-zero-derivative-constant`
is reduced to the case of complex-valued functions by means of continuous linear functionals.

% formalisation-note

These results are formalised in Mathlib. The Cauchy–Riemann equations and conformal maps are in the file `Mathlib/Analysis/Complex/Conformal.lean` by Yourong Zang and Stefan Kebekus, and the real derivative of a complex differentiable function is in `Mathlib/Analysis/Complex/RealDeriv.lean` by Sébastien Gouëzel and Yourong Zang. Power series are treated in the folder `Mathlib/Analysis/Analytic`, whose files on the radius of convergence are by Sébastien Gouëzel and Yury Kudryashov. There a power series is a formal multilinear series between normed spaces, so that functions of several variables are included, and the coefficient $a_n$ is replaced by the multilinear map $(h_1,\dots,h_n)\mapsto h_1\cdots h_n\,a_n$. Complex differentiability is differentiability over the field $\mathbb{C}$, and a holomorphic function on an open set is a function that is differentiable on this set over $\mathbb{C}$. That the conjugation $z\mapsto\overline z$ has no complex derivative at any point was not found in Mathlib, but it is in Tau Ceti, in the file `TauCeti/Analysis/Complex/RealDeriv.lean` by the Tau Ceti contributors.
