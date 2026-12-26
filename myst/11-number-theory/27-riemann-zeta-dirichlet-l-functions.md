---
description: "The Riemann zeta function and the Dirichlet L-functions, with Euler products, the pole at 1, the continuation to the complex plane, the functional equation, and the trivial zeros."
---

(sec-riemann-zeta-dirichlet-l-functions)=
# The Riemann zeta function and Dirichlet $L$-functions

The Riemann zeta function is the sum of the series $\zeta(s)=\sum_{n=1}^\infty n^{-s}$, and the
Dirichlet $L$-function of a Dirichlet character $\chi$ is the sum of the series
$L(s,\chi)=\sum_{n=1}^\infty\chi(n)n^{-s}$, for complex numbers $s$ with a real part greater than
$1$. The zeta function is the case of the constant character $1$. These functions extend to the
whole complex plane, and only the $L$-functions of principal characters, among them the zeta
function, have a pole, at the point $1$. A functional equation relates the values $\zeta(s)$ and
$\zeta(1-s)$, and for a primitive character $\chi$ the values $L(s,\chi)$ and
$L(1-s,\overline\chi)$.

For example, for the character $\chi$ modulo $4$ that is not principal, $L(1,\chi)=1-\frac13+\frac15-\frac17+\cdots=\frac\pi4$.

This page contains the following statements.

- {prf:ref}`def-dirichlet-l-function`: Dirichlet $L$-functions.
- {prf:ref}`prop-dirichlet-l-function-half-plane`: Euler product, reciprocal, and logarithmic derivative for $\operatorname{Re}s>1$.
- {prf:ref}`thm-dirichlet-l-function-continuation`: continuation to the half-plane $\operatorname{Re}s>0$ and the pole at $1$.
- {prf:ref}`lem-theta-poisson`: Poisson's formula for Gaussian functions.
- {prf:ref}`lem-theta-dirichlet-character`: theta functions of primitive characters.
- {prf:ref}`thm-l-function-functional-equation`: continuation to the complex plane and the functional equation.
- {prf:ref}`cor-zeta-functional-equation`: the functional equation of the Riemann zeta function.
- {prf:ref}`cor-trivial-zeros`: trivial zeros.
- {prf:ref}`ex-zeta-at-two`: the value $\zeta(2)=\frac{\pi^2}6$.

Throughout, $N$ is a positive integer, $\chi$ is a Dirichlet character modulo $N$ ({prf:ref}`def-dirichlet-character`), and $\chi_0$ is
the principal character modulo $N$. The letter $p$ denotes prime numbers. Let $U$ be an open subset of
$\mathbb{C}$, let $c\in U$, and let $g$ be a holomorphic function on $U\setminus\{c\}$. The function $g$ has a *simple pole* at $c$ with the
*residue* $a\neq0$ if the function $(s-c)g(s)$ has a holomorphic extension $h$ to $U$ with $h(c)=a$. A function is *entire* if it is holomorphic on $\mathbb{C}$.

:::{prf:definition} Dirichlet $L$-function
:label: def-dirichlet-l-function

For $\operatorname{Re}s>1$ let
$$
L(s,\chi)=\sum_{n=1}^\infty\chi(n)\,n^{-s}.
$$
This function, together with its extensions to larger domains (see also {prf:ref}`thm-dirichlet-l-function-continuation`
and {prf:ref}`thm-l-function-functional-equation`), is the *Dirichlet $L$-function* of $\chi$. For $N=1$ it is the *Riemann zeta function*
$\zeta(s)=\sum_{n=1}^\infty n^{-s}$.
:::

:::{prf:proposition} Dirichlet $L$-functions for $\operatorname{Re}s>1$
:label: prop-dirichlet-l-function-half-plane

Let $\chi$ be a Dirichlet character modulo $N$.

1. The series $\sum_n\chi(n)n^{-s}$ converges absolutely for $\operatorname{Re}s>1$ and for no other $s$. The function $L(s,\chi)$ is
   holomorphic on this half-plane.
1. For $\operatorname{Re}s>1$ we have $L(s,\chi)\neq0$ and
   $$
   L(s,\chi)=\prod_p\frac1{1-\chi(p)p^{-s}},\qquad\frac1{L(s,\chi)}=\sum_{n=1}^\infty\frac{\mu(n)\chi(n)}{n^s},
   $$
   $$
   -\frac{L'(s,\chi)}{L(s,\chi)}=\sum_{n=1}^\infty\frac{\Lambda(n)\chi(n)}{n^s}.
   $$
1. Let $\chi$ be induced by a Dirichlet character $\psi$ modulo a divisor of $N$. For $\operatorname{Re}s>1$,
   $$
   L(s,\chi)=L(s,\psi)\prod_{p\mid N}\bigl(1-\psi(p)p^{-s}\bigr).
   $$
   In particular $L(s,\chi_0)=\zeta(s)\prod_{p\mid N}(1-p^{-s})$.

:::

:::{prf:proof}
(1) Since $|\chi(n)|\leq1$, the series converges absolutely for $\operatorname{Re}s>1$ by
{prf:ref}`prop-dirichlet-series-convergence`(2). Now let $\operatorname{Re}s\leq1$. For $k\geq0$ and $n=1+kN$ we have
$\chi(n)=1$, and $|n^{-s}|\geq\frac1n\geq\frac1{N(k+1)}$. So $\sum_n|\chi(n)n^{-s}|\geq\frac1N\sum_{k\geq1}\frac1k=\infty$. The holomorphy is
{prf:ref}`thm-dirichlet-series-holomorphic`.

(2) The function $n\mapsto\chi(n)$ is completely multiplicative. So this is {prf:ref}`thm-euler-product`(2) and
{prf:ref}`prop-dirichlet-series-completely-multiplicative`.

(3) If $p\nmid N$, then $\chi(p)=\psi(p)$, and if $p\mid N$, then $\chi(p)=0$. So the Euler product of $L(s,\chi)$ arises from the one of
$L(s,\psi)$ when the finitely many factors with $p\mid N$ are left out. The principal character $\chi_0$ is induced by the character modulo
$1$.
:::

:::{prf:theorem} Continuation to $\operatorname{Re}s>0$
:label: thm-dirichlet-l-function-continuation

Let $H$ be the half-plane $\operatorname{Re}s>0$. For a real number $x$ let $\{x\}=x-\lfloor x\rfloor$.

1. The function $\zeta$ has a holomorphic extension to $H\setminus\{1\}$. It has a simple pole at $1$ with the residue $1$. For all
   $s\in H\setminus\{1\}$,
   $$
   \zeta(s)=\frac s{s-1}-s\int_1^\infty\{x\}\,x^{-s-1}\,dx.
   $$
1. The function $L(s,\chi_0)=\zeta(s)\prod_{p\mid N}(1-p^{-s})$ is holomorphic on $H\setminus\{1\}$. It has a simple pole at $1$ with the
   residue $\frac{\varphi(N)}N$.
1. Let $\chi\neq\chi_0$. The series $\sum_n\chi(n)n^{-s}$ converges for all $s\in H$, and its sum is a holomorphic function $L(s,\chi)$ on
   $H$ with
   $$
   |L(s,\chi)|\leq\frac{\varphi(N)}2\cdot\frac{|s|}{\operatorname{Re}s}.
   $$
1. The equation $L(s,\chi)=L(s,\psi)\prod_{p\mid N}(1-\psi(p)p^{-s})$ of {prf:ref}`prop-dirichlet-l-function-half-plane`(3) holds on
   $H$, for $s\neq1$ if $\chi=\chi_0$.

:::

:::{prf:proof}
(1) For $\operatorname{Re}s>1$ we apply {prf:ref}`thm-dirichlet-series-partial-sums` to the constant function $f=1$ with
$A(x)=\lfloor x\rfloor\leq x$. This gives
$$
\zeta(s)=s\int_1^\infty\lfloor x\rfloor\,x^{-s-1}\,dx=s\int_1^\infty x^{-s}\,dx-s\int_1^\infty\{x\}\,x^{-s-1}\,dx,
$$
and the first integral on the right-hand side is $\frac1{s-1}$.
For $X\geq1$ the function $I_X(s)=\int_1^X\{x\}x^{-s-1}\,dx$ is entire: we have $x^{-s-1}=\sum_{k\geq0}\frac{(-s-1)^k(\log x)^k}{k!}$, and
the series converges uniformly for $1\leq x\leq X$, so $I_X$ is the sum of a power series in $s+1$ that converges on $\mathbb{C}$. For
$\operatorname{Re}s\geq\delta>0$ and $Y>X$ we have $|I_Y(s)-I_X(s)|\leq\int_X^\infty x^{-\delta-1}\,dx=\frac1\delta X^{-\delta}$. So the
integral over $[1,\infty)$ is a holomorphic function on $H$ by {prf:ref}`thm-weierstrass-convergence`. The right-hand side of the
formula is the holomorphic extension of $\zeta$, and $(s-1)\zeta(s)$ has the value $1$ at $s=1$.

(2) By (1) the right-hand side is the holomorphic extension of the function in
{prf:ref}`prop-dirichlet-l-function-half-plane`(3), and the residue is $\prod_{p\mid N}(1-\frac1p)$. This is $\frac{\varphi(N)}N$ by
{prf:ref}`prop-totient-values`(2) and (3).

(3) By {prf:ref}`thm-dirichlet-character-orthogonality`(3) the partial sums $\sum_{n\leq x}\chi(n)$ have absolute values of at most
$\frac{\varphi(N)}2$. So the claim is {prf:ref}`thm-dirichlet-series-partial-sums` with $r=0$ and $C=\frac{\varphi(N)}2$.

(4) Both sides are holomorphic on $H$ or $H\setminus\{1\}$, because $\psi$ is principal if and only if $\chi$ is. They agree for
$\operatorname{Re}s>1$, and so everywhere by {prf:ref}`thm-identity-theorem`.
:::

In particular $L(1,\chi)=\sum_{n=1}^\infty\frac{\chi(n)}n$ for $\chi\neq\chi_0$, with the terms in their natural order. The results on
prime numbers in arithmetic progressions on [](#sec-primes-arithmetic-progressions) need only this theorem, and not the
continuation to the whole complex plane.

:::{prf:lemma} Poisson's formula for Gaussian functions
:label: lem-theta-poisson

Let $t>0$ and $x$ be real numbers.

1. We have $\displaystyle\sum_{n\in\mathbb{Z}}e^{-\pi(n+x)^2t}=t^{-1/2}\sum_{k\in\mathbb{Z}}e^{-\pi k^2/t}\,e^{2\pi ikx}$.
1. We have $\displaystyle\sum_{n\in\mathbb{Z}}(n+x)\,e^{-\pi(n+x)^2t}=-i\,t^{-3/2}\sum_{k\in\mathbb{Z}}k\,e^{-\pi k^2/t}\,e^{2\pi ikx}$.

All series converge absolutely.
:::

:::{prf:proof}
(1) Let $F(x)$ be the left-hand side. For $|x|\leq R$ and $|n|\geq2R$ we have $|n+x|\geq\frac{|n|}2$. So the series and the series of the derivatives of its terms converge
absolutely and uniformly on bounded intervals. Hence $F$ is continuously differentiable, its derivative can be computed term by term, and $F(x+1)=F(x)$. For an
integer $k$ the $k$-th Fourier coefficient of $F$ is
$$
\int_0^1F(x)\,e^{-2\pi ikx}\,dx=\sum_{n\in\mathbb{Z}}\int_0^1e^{-\pi(n+x)^2t}\,e^{-2\pi ik(n+x)}\,dx,
$$
which is the integral over the whole line
$$
\int_{-\infty}^\infty e^{-\pi tx^2}\,e^{-2\pi ikx}\,dx.
$$
Its value is $t^{-1/2}e^{-\pi k^2/t}$ by {prf:ref}`lem-fourier-gaussian` in dimension $1$, with $\pi t$ in place of $t$ and with $\xi=2\pi k$; the value of
the Fourier transform there is multiplied by $(2\pi)^{1/2}$, because of its normalisation. The function $G(x)$ on the right-hand side
of (1) is given by an absolutely and uniformly convergent series. So it is continuous with $G(x+1)=G(x)$, and it has the same Fourier
coefficients as $F$. Let $h=F-G$. All Fourier coefficients of $h$ are $0$, so $\int_0^1h(x)\overline{q(x)}\,dx=0$ for all
trigonometric polynomials $q(x)=\sum_{|k|\leq K}c_ke^{2\pi ikx}$. These are dense in the space of the continuous functions with period $1$, with
the supremum norm, by {prf:ref}`thm-stone-weierstrass-complex`. So $\int_0^1|h(x)|^2\,dx=0$ and $h=0$.

(2) We differentiate (1) with respect to $x$. The series on the right-hand side can be differentiated term by term, because $\sum_k|k|e^{-\pi k^2/t}$
converges. This gives
$$
-2\pi t\sum_{n\in\mathbb{Z}}(n+x)\,e^{-\pi(n+x)^2t}=t^{-1/2}\sum_{k\in\mathbb{Z}}2\pi ik\,e^{-\pi k^2/t}\,e^{2\pi ikx}.
$$
We divide by $-2\pi t$.
:::

:::{prf:lemma} Theta functions of primitive characters
:label: lem-theta-dirichlet-character

Let $\chi$ be primitive. Let $\kappa=0$ if $\chi$ is even, and let $\kappa=1$ if $\chi$ is odd. For $t>0$ let
$$
\theta_\chi(t)=\sum_{n\in\mathbb{Z}}n^\kappa\,\chi(n)\,e^{-\pi n^2t/N},
$$
where $0^0=1$. Then
$$
\theta_\chi\Bigl(\frac1t\Bigr)=W(\chi)\,t^{\kappa+\frac12}\,\theta_{\overline\chi}(t)
\qquad\text{with}\qquad
W(\chi)=\frac{\tau(\chi)}{i^\kappa\sqrt N}.
$$
We have $|W(\chi)|=1$ and $W(\chi)W(\overline\chi)=1$.
:::

:::{prf:proof}
We write $n=a+Nm$ with $1\leq a\leq N$ and $m\in\mathbb{Z}$, and we apply {prf:ref}`lem-theta-poisson` with $\frac aN$ and $Nt$ in place of $x$
and $t$. In both cases, $\kappa=0$ and $\kappa=1$, we get
$$
\begin{aligned}
\theta_\chi(t)&=N^\kappa\sum_{a=1}^N\chi(a)\sum_{m\in\mathbb{Z}}\Bigl(m+\frac aN\Bigr)^\kappa e^{-\pi(m+\frac aN)^2Nt}\\
&=N^\kappa(-i)^\kappa(Nt)^{-\kappa-\frac12}\sum_{k\in\mathbb{Z}}k^\kappa e^{-\pi k^2/(Nt)}\sum_{a=1}^N\chi(a)\,e^{2\pi iak/N}.
\end{aligned}
$$
The last sum is $\tau(\chi,k)=\overline{\chi(k)}\,\tau(\chi)$ by {prf:ref}`thm-gauss-sum-primitive`(1). Since $(-i)^\kappa=i^{-\kappa}$, it
follows that
$$
\theta_\chi(t)=\frac{\tau(\chi)}{i^\kappa\sqrt N}\,t^{-\kappa-\frac12}\,\theta_{\overline\chi}\Bigl(\frac1t\Bigr),
$$
and we replace $t$ by $\frac1t$. By {prf:ref}`thm-gauss-sum-primitive`(2), $|W(\chi)|=1$ and
$W(\chi)W(\overline\chi)=\frac{\tau(\chi)\tau(\overline\chi)}{(-1)^\kappa N}=\frac{\chi(-1)}{(-1)^\kappa}=1$; the characters $\chi$ and
$\overline\chi$ have the same $\kappa$.
:::

The next theorem uses the gamma function ({prf:ref}`def-gamma-integral`). For $\operatorname{Re}s>0$ it is $\Gamma(s)=\int_0^\infty e^{-t}t^{s-1}\,dt$. It is
holomorphic on $\mathbb{C}\setminus\{0,-1,-2,\dots\}$ and has simple poles at the points $0,-1,-2,\dots$ ({prf:ref}`thm-gamma-poles`). It has no
zeros, and $\Gamma(\frac12)=\sqrt\pi$ ({prf:ref}`thm-gamma-reflection`). So $\frac1\Gamma$ is an entire function whose zeros are the points $0,-1,-2,\dots$, and
they are simple zeros.

:::{prf:theorem} Functional equation
:label: thm-l-function-functional-equation

Let $\chi$ be a primitive Dirichlet character modulo $N$, and let $\kappa$ and $W(\chi)$ be as in
{prf:ref}`lem-theta-dirichlet-character`. For $\operatorname{Re}s>1$ let
$$
\Lambda(s,\chi)=\Bigl(\frac N\pi\Bigr)^{\frac{s+\kappa}2}\,\Gamma\Bigl(\frac{s+\kappa}2\Bigr)\,L(s,\chi).
$$

1. If $N\geq2$, then $\Lambda(s,\chi)$ and $L(s,\chi)$ extend to entire functions.
1. If $N=1$, then $\Lambda(s,\chi)=\pi^{-s/2}\Gamma(\frac s2)\zeta(s)$ extends to a holomorphic function on $\mathbb{C}\setminus\{0,1\}$, and
   $\Lambda(s,\chi)+\frac1s+\frac1{1-s}$ extends to an entire function. The function $\zeta(s)$ extends to a holomorphic function on
   $\mathbb{C}\setminus\{1\}$.
1. For all $s\in\mathbb{C}$, with $s\notin\{0,1\}$ if $N=1$,
   $$
   \Lambda(s,\chi)=W(\chi)\,\Lambda(1-s,\overline\chi).
   $$

:::

:::{prf:proof}
Let $\sigma=\operatorname{Re}s>1$. For $n\geq1$ we substitute $u=\pi n^2t/N$ in the integral of the gamma function and get
$$
\int_0^\infty n^\kappa e^{-\pi n^2t/N}\,t^{\frac{s+\kappa}2-1}\,dt=n^\kappa\Bigl(\frac N{\pi n^2}\Bigr)^{\frac{s+\kappa}2}\Gamma\Bigl(\frac{s+\kappa}2\Bigr)
=\Bigl(\frac N\pi\Bigr)^{\frac{s+\kappa}2}\Gamma\Bigl(\frac{s+\kappa}2\Bigr)n^{-s}.
$$
We multiply by $\chi(n)$ and sum over $n\geq1$. Sum and integral can be interchanged, because the same formula for $\sigma$ in place of $s$
shows that the sum of the integrals of the absolute values is finite. The function $n\mapsto n^\kappa\chi(n)$ on $\mathbb{Z}$ is even. Let $\delta=1$
if $N=1$, and let $\delta=0$ if $N\geq2$. This is the term with $n=0$ in the series $\theta_\chi(t)$, because $\chi(0)=0$ for $N\geq2$, and
$\kappa=0$ for $N=1$. So
$$
2\Lambda(s,\chi)=\int_0^\infty(\theta_\chi(t)-\delta)\,t^{\frac{s+\kappa}2-1}\,dt.
$$
For $s\in\mathbb{C}$ let
$$
I(s,\chi)=\int_1^\infty(\theta_\chi(t)-\delta)\,t^{\frac{s+\kappa}2-1}\,dt.
$$
For $t\geq1$ we have $|\theta_\chi(t)-\delta|\leq2\sum_{n\geq1}n\,e^{-\pi n^2t/N}\leq Ce^{-\pi t/N}$ with
$C=2\sum_{n\geq1}n\,e^{-\pi(n^2-1)/N}$. So the integral converges for all $s$, and it is an entire function of $s$: the integrals over
$[1,X]$ are power series in $s$, as in the proof of {prf:ref}`thm-dirichlet-l-function-continuation`(1), and they converge locally
uniformly for $X\to\infty$.

In the integral over $(0,1]$ we replace $t$ by $\frac1t$ and use {prf:ref}`lem-theta-dirichlet-character`. It becomes
$$
\int_1^\infty\Bigl(\theta_\chi\Bigl(\frac1t\Bigr)-\delta\Bigr)t^{-\frac{s+\kappa}2-1}\,dt
=\int_1^\infty\bigl(W(\chi)\,t^{\kappa+\frac12}\,\theta_{\overline\chi}(t)-\delta\bigr)\,t^{-\frac{s+\kappa}2-1}\,dt.
$$
The exponents satisfy $\kappa+\frac12-\frac{s+\kappa}2-1=\frac{(1-s)+\kappa}2-1$. If $N\geq2$, then $\delta=0$, and we get

$$
2\Lambda(s,\chi)=I(s,\chi)+W(\chi)\,I(1-s,\overline\chi).
$$ (eq-l-function-two-integrals)
If $N=1$, then $\delta=1$, $\kappa=0$, and $W(\chi)=1$. We write
$t^{\frac12}\theta_\chi(t)-1=t^{\frac12}(\theta_\chi(t)-1)+t^{\frac12}-1$ and use
$\int_1^\infty(t^{\frac12}-1)\,t^{-\frac s2-1}\,dt=\frac2{s-1}-\frac2s$. Then

$$
2\Lambda(s,\chi)=I(s,\chi)+I(1-s,\chi)-\frac2s-\frac2{1-s}.
$$ (eq-zeta-two-integrals)
The right-hand sides of {eq}`eq-l-function-two-integrals` and {eq}`eq-zeta-two-integrals` are defined on $\mathbb{C}$ and on
$\mathbb{C}\setminus\{0,1\}$. They are the extensions of $2\Lambda(s,\chi)$. The right-hand side of {eq}`eq-zeta-two-integrals` does not
change if $s$ is replaced by $1-s$. For $N\geq2$ we get from {eq}`eq-l-function-two-integrals`, applied to $\overline\chi$ and $1-s$, and from
$W(\chi)W(\overline\chi)=1$ that
$$
2W(\chi)\Lambda(1-s,\overline\chi)=W(\chi)\,I(1-s,\overline\chi)+I(s,\chi)=2\Lambda(s,\chi).
$$
This proves (3).

The function $\Gamma(\frac{s+\kappa}2)^{-1}$ is entire. So $L(s,\chi)=\bigl(\frac N\pi\bigr)^{-\frac{s+\kappa}2}\Gamma(\frac{s+\kappa}2)^{-1}\Lambda(s,\chi)$ is entire if
$N\geq2$. For $N=1$ the function $\zeta(s)=\pi^{s/2}\,\Gamma(\frac s2)^{-1}\Lambda(s,\chi)$ is holomorphic on $\mathbb{C}\setminus\{0,1\}$. At
the point $0$ the function $\Gamma(\frac s2)^{-1}$ has a zero, and $s\Lambda(s,\chi)$ is bounded near $0$. So $\zeta(s)$ is bounded near $0$,
and it has a holomorphic extension to this point by {prf:ref}`thm-removable-singularity-holomorphic`. By
{prf:ref}`thm-identity-theorem` the extensions agree with those of {prf:ref}`thm-dirichlet-l-function-continuation`.
:::

If $\chi$ is not primitive, let $\chi^*$ be the primitive character that induces $\chi$ ({prf:ref}`thm-primitive-character`). The equation
$L(s,\chi)=L(s,\chi^*)\prod_{p\mid N}(1-\chi^*(p)p^{-s})$ gives the extension of $L(s,\chi)$ to $\mathbb{C}$, or to $\mathbb{C}\setminus\{1\}$ if
$\chi$ is principal.

:::{prf:corollary} Functional equation of the Riemann zeta function
:label: cor-zeta-functional-equation

The function $\pi^{-s/2}\,\Gamma(\frac s2)\,\zeta(s)$ does not change if $s$ is replaced by $1-s$. For all $s\in\mathbb{C}\setminus\{1\}$ that are not
one of the integers $0,-1,-2,\dots$ we have
$$
\zeta(1-s)=2(2\pi)^{-s}\cos\Bigl(\frac{\pi s}2\Bigr)\Gamma(s)\,\zeta(s).
$$
Moreover $\zeta(0)=-\frac12$.
:::

:::{prf:proof}
The first claim is {prf:ref}`thm-l-function-functional-equation`(3) for $N=1$. For the second one, let $s$ first also be different from the
integers. We use the formulas
$$
\Gamma\Bigl(\frac{1-s}2\Bigr)\Gamma\Bigl(\frac{1+s}2\Bigr)=\frac\pi{\cos(\pi s/2)}
\qquad\text{and}\qquad
\Gamma\Bigl(\frac s2\Bigr)\Gamma\Bigl(\frac{1+s}2\Bigr)=2^{1-s}\sqrt\pi\,\Gamma(s)
$$
of the gamma function. The first one is the reflection formula $\Gamma(z)\Gamma(1-z)=\frac\pi{\sin(\pi z)}$ for $z=\frac{1+s}2$ ({prf:ref}`thm-gamma-reflection`), and the second
one is the duplication formula ({prf:ref}`thm-legendre-duplication`). Their quotient is
$\Gamma(\frac s2)\,\Gamma(\frac{1-s}2)^{-1}=2^{1-s}\pi^{-1/2}\cos(\frac{\pi s}2)\,\Gamma(s)$. So the functional equation gives
$$
\zeta(1-s)=\pi^{\frac{1-s}2-\frac s2}\,\frac{\Gamma(\frac s2)}{\Gamma(\frac{1-s}2)}\,\zeta(s)
=\pi^{\frac12-s}\,2^{1-s}\,\pi^{-\frac12}\cos\Bigl(\frac{\pi s}2\Bigr)\Gamma(s)\,\zeta(s),
$$
which is the claim. For integers $s\geq2$ it follows by continuity.

By {prf:ref}`thm-l-function-functional-equation`(2) the function $s\,\Lambda(s,\chi)$ tends to $-1$ for $s\to0$. Since $\Gamma(z+1)=z\Gamma(z)$,
we have $s\,\Gamma(\frac s2)=2\Gamma(\frac s2+1)\to2\Gamma(1)=2$. So $\zeta(0)=\lim_{s\to0}\pi^{s/2}\frac{s\Lambda(s,\chi)}{s\Gamma(s/2)}=-\frac12$.
:::

:::{prf:corollary} Trivial zeros
:label: cor-trivial-zeros

The zeros outside the strip $0\leq\operatorname{Re}s\leq1$ are as follows.

1. The zeros of $\zeta$ in the half-plane $\operatorname{Re}s<0$ are the points $-2,-4,-6,\dots$, and they are simple. All other zeros $s$
   satisfy $0\leq\operatorname{Re}s\leq1$.
1. Let $\chi$ be primitive with $N\geq2$. If $\chi$ is even, then the zeros of $L(s,\chi)$ in the half-plane $\operatorname{Re}s<0$ are the points
   $-2,-4,-6,\dots$, and $L(0,\chi)=0$. If $\chi$ is odd, then these zeros are the points $-1,-3,-5,\dots$. In both cases the zeros with
   $\operatorname{Re}s<0$ are simple. All other zeros $s$ satisfy $0\leq\operatorname{Re}s\leq1$.

:::

:::{prf:proof}
Let $\chi$ be primitive and $N\geq1$. By {prf:ref}`prop-dirichlet-l-function-half-plane`(2) there are no zeros with
$\operatorname{Re}s>1$. Let $\operatorname{Re}s<0$. Then $\operatorname{Re}(1-s)>1$, so $L(1-s,\overline\chi)\neq0$. The gamma function is
holomorphic and not $0$ at $\frac{(1-s)+\kappa}2$, so $\Lambda(1-s,\overline\chi)\neq0$. By the functional equation the function $\Lambda(s,\chi)$ is
holomorphic without zeros for $\operatorname{Re}s<0$. So the zeros of $L(s,\chi)=\bigl(\frac N\pi\bigr)^{-\frac{s+\kappa}2}\Gamma(\frac{s+\kappa}2)^{-1}\Lambda(s,\chi)$ in this
half-plane are the zeros of $\Gamma(\frac{s+\kappa}2)^{-1}$, with the same orders. These are the points $s$ with
$\frac{s+\kappa}2\in\{0,-1,-2,\dots\}$, and they are simple zeros. If $\chi$ is even and $N\geq2$, then $\Lambda(s,\chi)$ is holomorphic at $0$, and $\Gamma(\frac s2)^{-1}$ has a zero
there, so $L(0,\chi)=0$.
:::

The points $-2,-4,\dots$ are the *trivial zeros* of $\zeta$. By {prf:ref}`thm-l-function-line-one` there are also no zeros with real
part $1$, and hence, by the functional equation, none with real part $0$. The Riemann hypothesis is the conjecture that all other zeros of
$\zeta$ have the real part $\frac12$.

:::{prf:example} The value at $2$
:label: ex-zeta-at-two

We have
$$
\zeta(2)=\sum_{n=1}^\infty\frac1{n^2}=\frac{\pi^2}6.
$$
:::

:::{prf:proof}
Let $m\geq1$ be an integer, and let $x_k=\frac{k\pi}{2m+1}$ for $k=1,\dots,m$. We compare the imaginary parts in the formula
$e^{i(2m+1)x}=(\cos x+i\sin x)^{2m+1}$ for $x=x_k$ and divide by $(\sin x_k)^{2m+1}$. Since $\sin((2m+1)x_k)=0$,
$$
0=\sum_{j=0}^m(-1)^j\binom{2m+1}{2j+1}(\cot x_k)^{2(m-j)}.
$$
So the $m$ numbers $\cot^2x_k$ are roots of the polynomial $\sum_{j=0}^m(-1)^j\binom{2m+1}{2j+1}X^{m-j}$. They are pairwise different,
because the cotangent is positive and strictly decreasing on $(0,\frac\pi2)$. So they are all its roots, and their sum is
$\binom{2m+1}3/\binom{2m+1}1=\frac{m(2m-1)}3$. For $0<x<\frac\pi2$ we have $\sin x<x<\tan x$, and so $\cot^2x<\frac1{x^2}<1+\cot^2x$. We
sum over $x=x_1,\dots,x_m$ and get
$$
\frac{m(2m-1)}3<\frac{(2m+1)^2}{\pi^2}\sum_{k=1}^m\frac1{k^2}<m+\frac{m(2m-1)}3.
$$
We divide by $\frac{(2m+1)^2}{\pi^2}$. For $m\to\infty$ both bounds tend to $\frac{\pi^2}6$.
:::

% history

Riemann's paper of 1859 treats $\zeta(s)$ as a function of the complex variable $s$. Riemann
extends it to all $s\neq1$ by a contour integral, notes the zeros at the negative even integers,
and proves that $\pi^{-s/2}\Gamma(\frac s2)\zeta(s)$ does not change if $s$ is replaced by $1-s$.
He gives two proofs. The first one evaluates the contour integral by residues, and the second one
uses the transformation formula of the theta function, for which he refers to Jacobi. He also says
that it is very probable that all zeros of the function $\xi(t)$, which correspond to the zeros of
$\zeta$ with $0\leq\operatorname{Re}s\leq1$, are real; this is the Riemann hypothesis
{cite:p}`Riemann1859`.

Dirichlet studied the series $L(s,\chi)$ in 1837 for real $s>1$ and their limits for $s\to1$, and
he used them for his theorem on prime numbers in arithmetic progressions {cite:p}`Dirichlet1837`.
Their functional equation was given by Hurwitz in 1882, for real characters. The proof with theta
functions, which extends Riemann's second proof, is due to de la Vallée Poussin, in 1896 (Chapter
9, p. 65 of {cite}`Davenport1980`).

The presentation here follows Davenport's and Neukirch's books. The continuation to the half-plane
$\operatorname{Re}s>0$ by partial summation is the one in Davenport's book (Chapter 4, pp. 32–33
of {cite}`Davenport1980`), and Serre's book also treats it as a step in the proof of Dirichlet's
theorem (Chapter VI, Sections 3.2 and 3.3 of {cite}`Serre1973`). The formulas of
{prf:ref}`prop-dirichlet-l-function-half-plane`(2) are in the book of Iwaniec and Kowalski
(Section 3.2 of {cite}`IwaniecKowalski2004`). Neukirch's book treats both functional equations as
cases of one theorem on Mellin transforms (Chapter VII, Sections 1 and 2 of {cite}`Neukirch1999`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The Riemann zeta function of Mathlib is in
`Mathlib/NumberTheory/LSeries/RiemannZeta.lean` (by David Loeffler), and the $L$-functions of Dirichlet characters are in
`Mathlib/NumberTheory/LSeries/DirichletContinuation.lean` (by David Loeffler and Michael Stoll). Both are defined on the whole
plane from the start, as Hurwitz zeta functions and linear combinations of these. The Hurwitz zeta functions are Mellin transforms of theta
functions, in `Mathlib/NumberTheory/LSeries/HurwitzZetaEven.lean` and `Mathlib/NumberTheory/LSeries/HurwitzZetaOdd.lean`
(by David Loeffler), where {prf:ref}`lem-theta-poisson` is proved. So the proof of the functional equation there uses the same functions as
the one on this page. The zeros with $\operatorname{Re}s\leq0$ are in `Mathlib/NumberTheory/LSeries/Nonvanishing.lean` (by Michael
Stoll, David Loeffler, and Terence Tao). Tau Ceti (by the Tau Ceti contributors) has the integral formulas and bounds in the half-plane
$\operatorname{Re}s>0$, in `TauCeti/NumberTheory/LSeries/RiemannZeta/EulerMaclaurin.lean` and
`TauCeti/NumberTheory/DirichletCharacter/LFunction/Bounds.lean`, the theta functions of primitive characters, in
`TauCeti/NumberTheory/LSeries/ThetaInversion.lean`, and the theorem that the trivial zeros are simple, in
`TauCeti/NumberTheory/DirichletCharacter/LFunction/TrivialZeros/Order.lean`.
