---
description: "The beta function B(u, v) is an integral over the unit interval, equal to Γ(u)Γ(v)/Γ(u + v) for complex u and v with positive real parts."
---

(sec-beta-function)=
# The beta function

The beta function is the integral $B(u,v)=\int_0^1x^{u-1}(1-x)^{v-1}\,dx$ for complex numbers $u$ and $v$ with positive real parts. It is expressed in terms of the gamma function: $B(u,v)=\Gamma(u)\Gamma(v)/\Gamma(u+v)$.

For example, $B(\frac12,\frac12)=\Gamma(\frac12)^2/\Gamma(1)=\pi$, and $B(2,3)=\frac{1!\,2!}{4!}=\frac1{12}$.

This page contains

* the integrability of the integrand ({prf:ref}`prop-beta-integral-converges`) and the definition of $B$ ({prf:ref}`def-beta-integral`);
* the formula $\Gamma(s)\Gamma(t)=\Gamma(s+t)B(s,t)$ ({prf:ref}`thm-beta-gamma`);
* the values $B(u,n+1)=n!/(u(u+1)\cdots(u+n))$ for $n\in\mathbb{N}$ ({prf:ref}`prop-beta-positive-integer`).

The gamma function $\Gamma$ is that of {prf:ref}`def-gamma-integral`. The values at the positive integers give the limit formula for the gamma function ({prf:ref}`thm-gamma-limit`). Integrals are Lebesgue integrals ({prf:ref}`def-integrable-function`), and the powers with complex exponents are those of {prf:ref}`lem-exponential-logarithm`.

:::{prf:proposition} Convergence of the beta integral
:label: prop-beta-integral-converges

Let $u,v\in\mathbb{C}$ with $\operatorname{Re}u>0$ and $\operatorname{Re}v>0$. Then the function $x\mapsto x^{u-1}(1-x)^{v-1}$ is integrable on $(0,1)$.
:::

:::{prf:proof}
Let $\sigma=\operatorname{Re}u$ and $\tau=\operatorname{Re}v$. The function is continuous, and its absolute value is $x^{\sigma-1}(1-x)^{\tau-1}$ by {prf:ref}`lem-exponential-logarithm` (1). On $(0,\frac12]$ the second factor is bounded, and $x^{\sigma-1}$ is integrable, because it is the derivative of $\frac1\sigma x^\sigma$ and $x^\sigma\to0$ as $x\to0$. The substitution of $1-x$ for $x$ exchanges $u$ and $v$, so the function is also integrable on $[\frac12,1)$.
:::

:::{prf:definition} The beta function
:label: def-beta-integral

Let $u,v\in\mathbb{C}$ with $\operatorname{Re}u>0$ and $\operatorname{Re}v>0$. The *beta function* has at $(u,v)$ the value
$$
B(u,v)=\int_0^1x^{u-1}(1-x)^{v-1}\,dx.
$$
:::

The substitution of $1-x$ for $x$ shows that $B(u,v)=B(v,u)$.

:::{prf:theorem} Beta and gamma functions
:label: thm-beta-gamma

Let $s,t\in\mathbb{C}$ with $\operatorname{Re}s>0$ and $\operatorname{Re}t>0$. Then $\Gamma(s)\Gamma(t)=\Gamma(s+t)B(s,t)$, and $\Gamma(s+t)\neq0$, so
$$
B(s,t)=\frac{\Gamma(s)\Gamma(t)}{\Gamma(s+t)}.
$$
:::

:::{prf:proof}
We write the product $\Gamma(s)\Gamma(t)$ as an iterated integral, substitute $z-x$ for the second variable, and exchange the integrals:

$$
\begin{aligned}
\Gamma(s)\Gamma(t)&=\int_0^\infty\int_0^\infty e^{-x-y}x^{s-1}y^{t-1}\,dy\,dx=\int_0^\infty\int_x^\infty e^{-z}x^{s-1}(z-x)^{t-1}\,dz\,dx\\
&=\int_0^\infty e^{-z}\int_0^zx^{s-1}(z-x)^{t-1}\,dx\,dz.
\end{aligned}
$$
Fubini's theorem ({prf:ref}`thm-fubini`) allows the exchange. Indeed, the absolute value of the integrand arises when $s$ and $t$ are replaced by $\operatorname{Re}s$ and $\operatorname{Re}t$ ({prf:ref}`lem-exponential-logarithm` (1)), and the first two integrals are then equal to $\Gamma(\operatorname{Re}s)\Gamma(\operatorname{Re}t)$, which is finite. In the inner integral on the right-hand side we substitute $x=zw$. It becomes
$$
\int_0^zx^{s-1}(z-x)^{t-1}\,dx=z^{s+t-1}\int_0^1w^{s-1}(1-w)^{t-1}\,dw=z^{s+t-1}B(s,t).
$$
So $\Gamma(s)\Gamma(t)=B(s,t)\int_0^\infty e^{-z}z^{s+t-1}\,dz=B(s,t)\Gamma(s+t)$. The gamma function has no zeros by {prf:ref}`thm-gamma-reflection`, so $\Gamma(s+t)\neq0$.
:::

:::{prf:proposition} Values at the positive integers
:label: prop-beta-positive-integer

Let $u\in\mathbb{C}$ with $\operatorname{Re}u>0$, and let $n\in\mathbb{N}$. Then
$$
B(u,n+1)=\frac{n!}{u(u+1)\cdots(u+n)}.
$$
:::

:::{prf:proof}
We use induction on $n$, for all $u$ at the same time. Since $\frac1ux^u$ has the derivative $x^{u-1}$ and tends to $0$ as $x\to0$ ({prf:ref}`lem-exponential-logarithm`), we have $B(u,1)=\frac1u$. Now let $n\geq1$. The function $x^u(1-x)^n$ tends to $0$ as $x\to0$ and as $x\to1$, and its derivative is $ux^{u-1}(1-x)^n-nx^u(1-x)^{n-1}$. So the integral of the derivative over $(0,1)$ is $0$, which means $uB(u,n+1)=nB(u+1,n)$. By the induction hypothesis
$$
B(u,n+1)=\frac nu\cdot\frac{(n-1)!}{(u+1)(u+2)\cdots(u+n)}=\frac{n!}{u(u+1)\cdots(u+n)}.
$$
:::

% history

Euler starts from the values of {prf:ref}`prop-beta-positive-integer` in the paper that contains the integral for the factorial (Section 1.2.1.1 of {cite}`Aycock2019`). The formula of {prf:ref}`thm-beta-gamma` is stated in Euler's paper of 1772 with the reflection formula, and proved there for positive integers. The first rigorous proofs are those of Jacobi, of 1834, and of Dirichlet, of 1839, and both use double integrals (Section 1.5.3.5 of {cite}`Aycock2019`). Aycock reproduces the three arguments (Section 1.9.2 of {cite}`Aycock2019`). Rudin gives a proof by the theorem of Bohr and Mollerup (Theorem 8.20 of {cite}`Rudin1976`). The page follows Jacobi's proof, but changes the two variables one after the other.

% formalisation-note

The statements are formalised in Mathlib, in the file `Beta.lean` (David Loeffler) of the folder `Analysis/SpecialFunctions/Gamma`.
