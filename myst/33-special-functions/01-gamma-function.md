(sec-gamma-function)=
# The gamma function

The gamma function extends the factorial to the complex numbers: it satisfies $\Gamma(n+1)=n!$ for $n\in\mathbb{N}$ and the functional equation $\Gamma(s+1)=s\Gamma(s)$. For $\operatorname{Re}s>0$ it is Euler's integral $\int_0^\infty e^{-x}x^{s-1}\,dx$, and the functional equation determines its other values. It is holomorphic except at the non-positive integers, where it has simple poles.

For example, $\Gamma(\frac12)=\sqrt\pi$ by the reflection formula, and the functional equation gives $\Gamma(\frac32)=\frac12\Gamma(\frac12)=\frac12\sqrt\pi$ and $\Gamma(-\frac12)=-2\Gamma(\frac12)=-2\sqrt\pi$.

This page contains

* the powers $x^s$ of a positive number $x$ with complex exponents $s$ ({prf:ref}`lem-exponential-logarithm`);
* the integrability of the integrand of Euler's integral ({prf:ref}`prop-gamma-integral-converges`), the definition of $\Gamma$ ({prf:ref}`def-gamma-integral`), the functional equation ({prf:ref}`thm-gamma-functional-equation`), and the values at the positive integers ({prf:ref}`prop-gamma-factorial`);
* the poles of $\Gamma$ and their residues ({prf:ref}`thm-gamma-poles`);
* $\Gamma(s)$ as the limit of the numbers $n^sn!/(s(s+1)\cdots(s+n))$ ({prf:ref}`thm-gamma-limit`);
* Euler's product for the sine ({prf:ref}`prop-sine-product`) and the formula $\Gamma(z)\Gamma(1-z)=\pi/\sin(\pi z)$, which shows that $\Gamma$ has no zeros ({prf:ref}`thm-gamma-reflection`);
* the Bohr–Mollerup theorem, by which the functional equation, the value $1$ at $1$, and the convexity of the logarithm determine $\Gamma$ on $(0,\infty)$ ({prf:ref}`thm-bohr-mollerup`);
* the duplication formula, which expresses $\Gamma(s)\Gamma(s+\frac12)$ in terms of $\Gamma(2s)$ ({prf:ref}`thm-legendre-duplication`);
* the integrals of $x^qe^{-bx^p}$ over $(0,\infty)$ ({prf:ref}`prop-integrals-of-exponentials-of-powers`).

The gamma function is used on [](#sec-beta-function) to evaluate the beta function.

**Conventions.** Integrals are Lebesgue integrals ({prf:ref}`def-integrable-function`). The *non-positive integers* are $0,-1,-2,\dots$. The exponential function is that of {prf:ref}`def-banach-exponential` for the Banach algebra $\mathbb{C}$, and we also write $e^z$ for $\exp(z)$. The logarithm $\ln$ is its inverse function on $(0,\infty)$, and the number $\pi$ is that of {prf:ref}`prop-exponential-logarithm-powers`. An empty product is $1$.

:::{prf:lemma} Powers with complex exponents
:label: lem-exponential-logarithm

For a real number $x>0$ and $s\in\mathbb{C}$ let $x^s=\exp(s\ln x)$. Let $x,y>0$ and $s,t\in\mathbb{C}$.

1. We have $|x^s|=x^{\operatorname{Re}s}$, $x^{s+t}=x^sx^t$, and $(xy)^s=x^sy^s$. If $s$ is an integer, then $x^s$ is the usual power.
1. The function $(x,s)\mapsto x^s$ is continuous on $(0,\infty)\times\mathbb{C}$. For fixed $s$ the function $x\mapsto x^s$ has the derivative $sx^{s-1}$, and for fixed $x$ the function $s\mapsto x^s$ is holomorphic with the derivative $x^s\ln x$.
1. If $\operatorname{Re}s>0$, then $x^s\to0$ as $x\to0$. For every $s\in\mathbb{C}$ and every real $c>0$ we have $x^se^{-cx}\to0$ as $x\to\infty$.

:::

:::{prf:proof}
(1) The last two equalities follow from {prf:ref}`thm-exponential-sum` (1) and $\ln(xy)=\ln x+\ln y$ ({prf:ref}`prop-exponential-logarithm-powers` (2)), and with $x^1=x$ the second one gives the claim on integers. For $w\in\mathbb{C}$ we have $|\exp(w)|=\exp(\operatorname{Re}w)$ by {prf:ref}`prop-complex-exponential` (3). This is the first equality for $w=s\ln x$.

(2) The logarithm is differentiable with the derivative $\frac1x$ ({prf:ref}`prop-exponential-logarithm-powers` (2)), and the exponential function is continuous ({prf:ref}`prop-exponential-continuous`) and is its own derivative ({prf:ref}`prop-complex-exponential` (1)). So the claims follow from the chain rule ({prf:ref}`prop-holomorphic-rules` (3)), because $\exp(s\ln x)\cdot\frac sx=sx^{s-1}$.

(3) If $\operatorname{Re}s>0$, then $|x^s|=\exp(\operatorname{Re}s\cdot\ln x)\to0$ as $x\to0$, because $\ln x\to-\infty$. Now let $s$ be arbitrary, and let $n\in\mathbb{N}$ with $n>\operatorname{Re}s$. The exponential series gives $e^{cx}\geq(cx)^n/n!$. So $|x^se^{-cx}|\leq n!\,c^{-n}x^{\operatorname{Re}s-n}$, and this tends to $0$ as $x\to\infty$.
:::

:::{prf:proposition} Convergence of Euler's integral
:label: prop-gamma-integral-converges

Let $s\in\mathbb{C}$ with $\operatorname{Re}s>0$. Then the function $x\mapsto e^{-x}x^{s-1}$ is integrable on $(0,\infty)$. If $s$ is real, its integral is a positive real number.
:::

:::{prf:proof}
Let $\sigma=\operatorname{Re}s$. The function is continuous, and $|e^{-x}x^{s-1}|=e^{-x}x^{\sigma-1}$ by {prf:ref}`lem-exponential-logarithm` (1). On $(0,1]$ this is at most $x^{\sigma-1}$, which is the derivative of $\frac1\sigma x^\sigma$. Since $x^\sigma\to0$ as $x\to0$, the integral of $x^{\sigma-1}$ over $(0,1]$ is $\frac1\sigma$. On $[1,\infty)$ the continuous function $e^{-x/2}x^{\sigma-1}$ tends to $0$ as $x\to\infty$ by {prf:ref}`lem-exponential-logarithm` (3), so it is bounded by a constant $M$. Then $e^{-x}x^{\sigma-1}\leq Me^{-x/2}$, and $e^{-x/2}$ is integrable on $[1,\infty)$. If $s$ is real, the integrand is positive, and so is the integral.
:::

:::{prf:definition} The gamma function
:label: def-gamma-integral

Let $s\in\mathbb{C}$ not be a non-positive integer, and let $m$ be the least natural number with $\operatorname{Re}s+m>0$. The *gamma function* has at $s$ the value
$$
\Gamma(s)=\frac1{s(s+1)\cdots(s+m-1)}\int_0^\infty e^{-x}x^{s+m-1}\,dx.
$$
:::

The integral exists by {prf:ref}`prop-gamma-integral-converges`, and the denominator is not $0$ because $s$ is not a non-positive integer. For $\operatorname{Re}s>0$ we have $m=0$, and $\Gamma(s)$ is Euler's integral $\int_0^\infty e^{-x}x^{s-1}\,dx$.

:::{prf:theorem} Functional equation
:label: thm-gamma-functional-equation

Let $s\in\mathbb{C}$ not be a non-positive integer. Then $\Gamma(s+1)=s\Gamma(s)$. Moreover $\Gamma(1)=1$. If $s$ is real, then $\Gamma(s)$ is real, and if $s>0$, then $\Gamma(s)>0$.
:::

:::{prf:proof}
For $\operatorname{Re}b>0$ let $I(b)=\int_0^\infty e^{-x}x^{b-1}\,dx$. First let $\operatorname{Re}s>0$. The function $e^{-x}x^s$ has the derivative $-e^{-x}x^s+se^{-x}x^{s-1}$, and it tends to $0$ as $x\to0$ and as $x\to\infty$ ({prf:ref}`lem-exponential-logarithm`). So the integral of the derivative over $(0,\infty)$ is $0$, which means $I(s+1)=sI(s)$. This is the functional equation for $\operatorname{Re}s>0$.

Now let $\operatorname{Re}s\leq0$. The number $m$ of {prf:ref}`def-gamma-integral` is at least $1$, and the corresponding number for $s+1$ is $m-1$. So
$$
\Gamma(s+1)=\frac{I(s+m)}{(s+1)(s+2)\cdots(s+m-1)}=s\,\frac{I(s+m)}{s(s+1)\cdots(s+m-1)}=s\Gamma(s).
$$
We have $\Gamma(1)=\int_0^\infty e^{-x}\,dx=1$. If $s$ is real, then $I(s+m)$ is a positive real number by {prf:ref}`prop-gamma-integral-converges`. So $\Gamma(s)$ is real, and it is positive for $s>0$, where $m=0$.
:::

:::{prf:proposition} Values at the positive integers
:label: prop-gamma-factorial

We have $\Gamma(n+1)=n!$ for every $n\in\mathbb{N}$.
:::

:::{prf:proof}
By {prf:ref}`thm-gamma-functional-equation` we have $\Gamma(1)=1=0!$ and $\Gamma(n+2)=(n+1)\Gamma(n+1)$, so the claim follows by induction.
:::

:::{prf:theorem} Poles of the gamma function
:label: thm-gamma-poles

The gamma function is holomorphic on the set of the complex numbers that are not non-positive integers. For every $n\in\mathbb{N}$ we have
$$
\lim_{s\to-n}(s+n)\Gamma(s)=\frac{(-1)^n}{n!}.
$$
So $\Gamma$ has a simple pole with residue $(-1)^n/n!$ at $-n$, and $|\Gamma(s)|\to\infty$ as $s\to-n$.
:::

:::{prf:proof}
We first show that $\Gamma$ is holomorphic for $\operatorname{Re}s>0$. Let $0<a<b$, and let $a<\operatorname{Re}s<b$. The derivative of $e^{-x}x^{s-1}$ with respect to $s$ is $e^{-x}x^{s-1}\ln x$. Let $c=\frac a2$. For $x>0$ we have $|\ln x|\leq\frac1c(x^c+x^{-c})$, because $r\leq e^r$ for every real number $r$, in particular for $r=\pm c\ln x$. So
$$
\bigl|e^{-x}x^{s-1}\ln x\bigr|\leq\frac1c\,e^{-x}(x^{a-1}+x^{b-1})(x^c+x^{-c}).
$$
The right-hand side does not depend on $s$. It is a sum of four functions $\frac1ce^{-x}x^{r-1}$ with $r\geq a-c>0$, so it is integrable by {prf:ref}`prop-gamma-integral-converges`. By {prf:ref}`thm-integrals-with-parameter` (2), applied to the open discs in the strip $a<\operatorname{Re}s<b$, we can differentiate Euler's integral under the integral sign. So $\Gamma$ is holomorphic for $a<\operatorname{Re}s<b$.

Let $k\in\mathbb{N}$. We apply the functional equation ({prf:ref}`thm-gamma-functional-equation`) $k$ times and get
$$
\Gamma(s)=\frac{\Gamma(s+k)}{s(s+1)\cdots(s+k-1)}
$$
for every $s\in\mathbb{C}$ that is not a non-positive integer. For $\operatorname{Re}s>-k$ the numerator is holomorphic by the first part, so $\Gamma$ is holomorphic at the points $s$ with $\operatorname{Re}s>-k$ that are not non-positive integers. Since $k$ is arbitrary, the first claim follows. For $k=n+1$ we get
$$
(s+n)\Gamma(s)=\frac{\Gamma(s+n+1)}{s(s+1)\cdots(s+n-1)}.
$$
For $s\to-n$ the numerator tends to $\Gamma(1)=1$, and the denominator tends to $(-n)(-n+1)\cdots(-1)=(-1)^nn!$. The other claims follow from this limit.
:::

:::{prf:theorem} Euler's limit formula
:label: thm-gamma-limit

Let $s\in\mathbb{C}$ not be a non-positive integer. Then
$$
\Gamma(s)=\lim_{n\to\infty}\frac{n^s\,n!}{s(s+1)\cdots(s+n)}.
$$
:::

:::{prf:proof}
For $n\geq1$ let $a_n(s)=n^sn!/(s(s+1)\cdots(s+n))$. First let $\operatorname{Re}s>0$, and let $\sigma=\operatorname{Re}s$. By {prf:ref}`prop-beta-positive-integer`, whose proof does not use the gamma function, and with the substitution $x=nu$ we have
$$
a_n(s)=n^s\int_0^1u^{s-1}(1-u)^n\,du=\int_0^n\Bigl(1-\frac xn\Bigr)^nx^{s-1}\,dx.
$$
For $0\leq y<1$ we have $\ln(1-y)\leq-y$, so $(1-\frac xn)^n\leq e^{-x}$ for $0\leq x\leq n$. For fixed $x$ we have $n\ln(1-\frac xn)\to-x$, because the derivative of the logarithm at $1$ is $1$, so $(1-\frac xn)^n\to e^{-x}$ as $n\to\infty$. The function $e^{-x}x^{\sigma-1}$ is integrable by {prf:ref}`prop-gamma-integral-converges`. So $a_n(s)\to\int_0^\infty e^{-x}x^{s-1}\,dx=\Gamma(s)$ by the dominated convergence theorem ({prf:ref}`thm-dominated-convergence`).

For the other $s$ we use induction on the number $m$ of {prf:ref}`def-gamma-integral`. Let $m\geq1$. The definition of $a_n$ gives
$$
a_n(s)=a_n(s+1)\,\frac{s+n+1}{ns}.
$$
The number that corresponds to $s+1$ is $m-1$, so $a_n(s+1)\to\Gamma(s+1)$ by the induction hypothesis. Hence $a_n(s)\to\frac1s\Gamma(s+1)=\Gamma(s)$ by {prf:ref}`thm-gamma-functional-equation`.
:::

:::{prf:proposition} Euler's product for the sine
:label: prop-sine-product

For $z\in\mathbb{C}$ let $\sin z=\frac1{2i}(e^{iz}-e^{-iz})$ and $\cos z=\frac12(e^{iz}+e^{-iz})$. For every $z\in\mathbb{C}$ we have
$$
\sin(\pi z)=\pi z\lim_{n\to\infty}\prod_{k=1}^n\Bigl(1-\frac{z^2}{k^2}\Bigr).
$$
:::

:::{prf:proof}
Both sides are $0$ for $z=0$, so let $z\neq0$. For $n\in\mathbb{N}$ let
$$
C_n=\int_0^{\pi/2}\cos(2zx)\cos^nx\,dx,\qquad I_n=\int_0^{\pi/2}\cos^nx\,dx.
$$
Then $C_0=\frac{\sin(\pi z)}{2z}$, $I_0=\frac\pi2$, and $I_n>0$. Let $n\geq2$. We integrate by parts twice. The boundary terms vanish, because $\sin0=0$ and $\cos\frac\pi2=0$, and the derivative of $\sin x\cos^{n-1}x$ is $n\cos^nx-(n-1)\cos^{n-2}x$. So
$$
C_n=\frac n{2z}\int_0^{\pi/2}\sin(2zx)\sin x\cos^{n-1}x\,dx=\frac n{4z^2}\bigl(nC_n-(n-1)C_{n-2}\bigr),
$$
which means
$$
\Bigl(1-\frac{4z^2}{n^2}\Bigr)C_n=\frac{n-1}nC_{n-2}.
$$
Similarly $I_n=\frac{n-1}nI_{n-2}$, because one integration by parts gives $I_n=(n-1)\int_0^{\pi/2}\sin^2x\cos^{n-2}x\,dx=(n-1)(I_{n-2}-I_n)$. We divide the first equation by the second one, for $n=2k$. The numbers $q_k=C_{2k}/I_{2k}$ satisfy $(1-\frac{z^2}{k^2})q_k=q_{k-1}$ for $k\geq1$, so
$$
\frac{\sin(\pi z)}{\pi z}=q_0=q_n\prod_{k=1}^n\Bigl(1-\frac{z^2}{k^2}\Bigr)
$$
for every $n$. It remains to show that $q_n\to1$. Let $\varepsilon>0$. There is $\delta\in(0,\frac\pi2)$ with $|\cos(2zx)-1|\leq\varepsilon$ for $0\leq x\leq\delta$. Let $M$ be an upper bound of $|\cos(2zx)-1|$ on $[0,\frac\pi2]$. Since $\cos$ is decreasing on this interval, we have
$$
|q_n-1|\leq\frac1{I_{2n}}\int_0^{\pi/2}|\cos(2zx)-1|\cos^{2n}x\,dx\leq\varepsilon+\frac{M\frac\pi2\cos^{2n}\delta}{\frac\delta2\cos^{2n}\frac\delta2}.
$$
The last fraction tends to $0$ as $n\to\infty$, because $\cos\delta<\cos\frac\delta2$. So $q_n\to1$.
:::

:::{prf:theorem} Euler's reflection formula
:label: thm-gamma-reflection

Let $z\in\mathbb{C}$ not be an integer. Then
$$
\Gamma(z)\Gamma(1-z)=\frac\pi{\sin(\pi z)}.
$$
In particular $\Gamma(\frac12)=\sqrt\pi$. Moreover $\Gamma(s)\neq0$ for every $s\in\mathbb{C}$ that is not a non-positive integer.
:::

:::{prf:proof}
Let $a_n(s)=n^sn!/(s(s+1)\cdots(s+n))$ as in {prf:ref}`thm-gamma-limit`. The product of the denominators of $a_n(z)$ and $a_n(1-z)$ is

$$
\begin{aligned}
\prod_{j=0}^n(z+j)\cdot\prod_{j=0}^n(1-z+j)&=z(n+1-z)\prod_{k=1}^n(k+z)(k-z)\\
&=z(n+1-z)(n!)^2\prod_{k=1}^n\Bigl(1-\frac{z^2}{k^2}\Bigr),
\end{aligned}
$$
and the product of the numerators is $n(n!)^2$. So
$$
a_n(z)a_n(1-z)=\frac n{n+1-z}\cdot\frac1{z\prod_{k=1}^n\bigl(1-\frac{z^2}{k^2}\bigr)}.
$$
As $n\to\infty$, the left-hand side tends to $\Gamma(z)\Gamma(1-z)$ by {prf:ref}`thm-gamma-limit`. We have $\sin(\pi z)\neq0$, because $z$ is not an integer and so $e^{2\pi iz}\neq1$ ({prf:ref}`prop-complex-exponential` (4)). So the right-hand side tends to $\pi/\sin(\pi z)$ by {prf:ref}`prop-sine-product`.

For $z=\frac12$ we get $\Gamma(\frac12)^2=\pi$, and $\Gamma(\frac12)>0$ by {prf:ref}`thm-gamma-functional-equation`. The formula also shows that $\Gamma(s)\neq0$ if $s$ is not an integer, and for a positive integer $s$ we have $\Gamma(s)=(s-1)!\neq0$ by {prf:ref}`prop-gamma-factorial`.
:::

:::{prf:theorem} Bohr–Mollerup theorem
:label: thm-bohr-mollerup

1. The function $\ln\Gamma$ is convex on $(0,\infty)$.
1. Let $f\colon(0,\infty)\to(0,\infty)$ be a function such that $f(1)=1$, $f(x+1)=xf(x)$ for every $x>0$, and $\ln f$ is convex. Then $f(x)=\Gamma(x)$ for every $x>0$.

:::

:::{prf:proof}
(1) Let $x,y>0$ and $a,b>0$ with $a+b=1$. We have
$$
e^{-r}r^{ax+by-1}=\bigl(e^{-r}r^{x-1}\bigr)^a\bigl(e^{-r}r^{y-1}\bigr)^b
$$
for $r>0$. So Hölder's inequality ({prf:ref}`thm-lp-spaces`) for the exponents $\frac1a$ and $\frac1b$ gives $\Gamma(ax+by)\leq\Gamma(x)^a\Gamma(y)^b$, and the claim follows by taking logarithms.

(2) Let $0<x\leq1$, and let $n\geq2$ be an integer. The functional equation of $f$ gives $f(n)=(n-1)!$ and
$$
f(n+x)=x(x+1)\cdots(x+n-1)f(x).
$$
Let $g=\ln f$. The number $n+x$ is the convex combination $(1-x)n+x(n+1)$, and $n$ is the convex combination $\frac x{1+x}(n-1)+\frac1{1+x}(n+x)$. Since $g$ is convex, we get
$$
x\bigl(g(n)-g(n-1)\bigr)\leq g(n+x)-g(n)\leq x\bigl(g(n+1)-g(n)\bigr).
$$
Here $g(n)-g(n-1)=\ln(n-1)$ and $g(n+1)-g(n)=\ln n$. So

$$
\begin{aligned}
\frac{(n-1)^x(n-1)!}{x(x+1)\cdots(x+n-1)}\leq f(x)&\leq\frac{n^x(n-1)!}{x(x+1)\cdots(x+n-1)}\\
&=\frac{n^xn!}{x(x+1)\cdots(x+n)}\cdot\frac{x+n}n.
\end{aligned}
$$
As $n\to\infty$, the left-hand side and the right-hand side tend to $\Gamma(x)$ by {prf:ref}`thm-gamma-limit`, so $f(x)=\Gamma(x)$. This holds for $0<x\leq1$. If $f(x)=\Gamma(x)$ for some $x>0$, then $f(x+1)=xf(x)=x\Gamma(x)=\Gamma(x+1)$. So the claim follows for all $x>0$ by induction.
:::

:::{prf:theorem} Legendre's duplication formula
:label: thm-legendre-duplication

Let $s\in\mathbb{C}$ be such that $2s$ is not a non-positive integer. Then
$$
\Gamma(s)\Gamma\bigl(s+\tfrac12\bigr)=2^{1-2s}\sqrt\pi\,\Gamma(2s).
$$
:::

:::{prf:proof}
For $x>0$ let
$$
\varphi(x)=\frac{2^{x-1}}{\sqrt\pi}\,\Gamma\Bigl(\frac x2\Bigr)\Gamma\Bigl(\frac{x+1}2\Bigr).
$$
Then $\varphi(x)>0$, and $\varphi(1)=\frac1{\sqrt\pi}\Gamma(\frac12)\Gamma(1)=1$ by {prf:ref}`thm-gamma-reflection`. The functional equation $\Gamma(\frac x2+1)=\frac x2\Gamma(\frac x2)$ gives
$$
\varphi(x+1)=\frac{2^x}{\sqrt\pi}\,\Gamma\Bigl(\frac{x+1}2\Bigr)\Gamma\Bigl(\frac x2+1\Bigr)=x\varphi(x).
$$
The function $\ln\varphi$ is the sum of $\ln\Gamma(\frac x2)$, $\ln\Gamma(\frac{x+1}2)$, and a function of the form $\alpha x+\beta$. The first two are convex by {prf:ref}`thm-bohr-mollerup` (1), because $\frac x2$ and $\frac{x+1}2$ are affine functions of $x$, and the third one is affine. A sum of convex functions is convex, so $\ln\varphi$ is convex. Hence $\varphi=\Gamma$ by {prf:ref}`thm-bohr-mollerup` (2). For $x=2s$ this is the claim for real $s>0$.

Let $D$ be the set of all $s\in\mathbb{C}$ for which $2s$ is not a non-positive integer. This is a connected open set, and none of the numbers $s$, $s+\frac12$, and $2s$ with $s\in D$ is a non-positive integer. So both sides of the claim are holomorphic functions on $D$ by {prf:ref}`thm-gamma-poles`. They agree on $(0,\infty)$, hence on $D$ by the identity theorem ({prf:ref}`thm-identity-theorem`).
:::

:::{prf:proposition} Exponentials of powers
:label: prop-integrals-of-exponentials-of-powers

Let $p>0$ and $b>0$ be real numbers.

1. For every real number $q>-1$ we have

   $$
   \int_0^\infty x^qe^{-bx^p}\,dx=\frac1p\,b^{-(q+1)/p}\,\Gamma\Bigl(\frac{q+1}p\Bigr).
   $$

   In particular $\int_0^\infty e^{-bx^p}\,dx=b^{-1/p}\,\Gamma\bigl(1+\frac1p\bigr)$ and $\int_{-\infty}^\infty e^{-bx^2}\,dx=\sqrt{\pi/b}$.
1. For every real number $q>-2$ we have

   $$
   \int_{\mathbb{C}}|z|^qe^{-b|z|^p}\,d\lambda_2(z)=\frac{2\pi}p\,b^{-(q+2)/p}\,\Gamma\Bigl(\frac{q+2}p\Bigr),
   $$

   where $\lambda_2$ is Lebesgue measure on $\mathbb{C}=\mathbb{R}^2$. In particular $\int_{\mathbb{C}}e^{-b|z|^p}\,d\lambda_2(z)=\pi\,b^{-2/p}\,\Gamma\bigl(1+\frac2p\bigr)$.
:::

:::{prf:proof}
(1) Let $s=\frac{q+1}p$. {prf:ref}`cor-substitution-by-powers-and-exponentials`(1) for $g(y)=e^{-y}y^{s-1}$ gives

$$
\Gamma(s)=\int_0^\infty e^{-y}y^{s-1}\,dy=p\int_0^\infty x^{p-1}e^{-x^p}x^{p(s-1)}\,dx=p\int_0^\infty x^qe^{-x^p}\,dx,
$$

because $p-1+p(s-1)=q$. This is the claim for $b=1$. For $b>0$ let $c=b^{1/p}$. By part (2) of the same corollary the integral of $(cx)^qe^{-(cx)^p}=c^qx^qe^{-bx^p}$ is the integral of $x^qe^{-x^p}$, divided by $c$. So $\int_0^\infty x^qe^{-bx^p}\,dx=c^{-q-1}\int_0^\infty x^qe^{-x^p}\,dx$. For $q=0$ the functional equation gives $\frac1p\Gamma(\frac1p)=\Gamma(1+\frac1p)$, and for $p=2$ we have $\Gamma(\frac12)=\sqrt\pi$ by {prf:ref}`thm-gamma-reflection`.

(2) In polar coordinates ({prf:ref}`ex-polar-coordinates`) the integral is $2\pi\int_0^\infty r^{q+1}e^{-br^p}\,dr$. So the claim follows from (1) for $q+1$ in place of $q$, and for $q=0$ from $\frac2p\Gamma(\frac2p)=\Gamma(1+\frac2p)$.
:::

% history

In October 1729 Daniel Bernoulli and, one week later, Euler wrote to Goldbach about the interpolation of the factorial. Bernoulli gave a limit without an explanation, and Euler gave an infinite product and a limit that is equivalent to {prf:ref}`thm-gamma-limit`. Euler's paper on the subject, the first one in print, also has the integral $n!=\int_0^1(-\ln x)^n\,dx$, which is derived there from the integral of $x^e(1-x)^n$ over $[0,1]$. With the substitution $x=e^{-y}$ it is the integral of {prf:ref}`def-gamma-integral`. We follow the account of Aycock, who describes these texts in detail (Sections 1.2.1.1 and 1.2.2 of {cite}`Aycock2019`). The notation $\Gamma$ is from the second volume of Legendre's treatise on elliptic functions and Eulerian integrals, of 1826 (Section 1.1.3.2 of {cite}`Aycock2019`).

Euler found the product for the sine when he summed the reciprocals of the squares, and later gave a proof (Section 1.9.4.1 of {cite}`Aycock2019`). In a paper of 1772 he deduced the reflection formula from this product and his product for the factorial (Section 1.9.4.2 of {cite}`Aycock2019`). Gauss started from the limit formula in 1812, in his work on the hypergeometric series, and proved the multiplication formula, which expresses the product of the numbers $\Gamma(\frac xn),\Gamma(\frac{x+1}n),\dots,\Gamma(\frac{x+n-1}n)$ in terms of $\Gamma(x)$ (Section 1.2.1.2 of {cite}`Aycock2019`). Its case $n=2$ is the duplication formula, which is usually ascribed to Legendre (Section 1.9.6 of {cite}`Aycock2019`).

Bohr and Mollerup proved their theorem in a Danish textbook of 1922 (Section 1.3.2.2 of {cite}`Aycock2019`). It is also called the Bohr–Mollerup–Artin theorem (Section 1 of {cite}`BorweinCorless2018`). Rudin derives the duplication formula and the relation with the beta function from it (Sections 8.18–8.21 of {cite}`Rudin1976`).

The page follows Euler for the reflection formula, with partial products in the place of infinite ones, and Rudin for the theorem of Bohr and Mollerup and for the duplication formula. The proof of the product for the sine is the one of Mathlib.

% formalisation-note

The statements on the gamma function are formalised in Mathlib, in the folder `Analysis/SpecialFunctions`: in the files `Basic.lean`, `Beta.lean`, `BohrMollerup.lean`, and `Deriv.lean` (David Loeffler) of its folder `Gamma`, with the value at $\frac12$ in the file `GaussianIntegral.lean` (Sébastien Gouëzel) of its folder `Gaussian`. The product for the sine is in the file `EulerSineProd.lean` (David Loeffler) of its folder `Trigonometric`. The integrals of $x^qe^{-bx^p}$ are in the file `MeasureTheory/Integral/Gamma.lean` (Xavier Roblot). In Mathlib the gamma function is defined on all of $\mathbb{C}$, with the value $0$ at the non-positive integers.
