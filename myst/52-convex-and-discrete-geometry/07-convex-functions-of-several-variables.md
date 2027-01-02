(sec-convex-functions-of-several-variables)=
# Convex functions of several variables

A differentiable function on an open convex subset of $\mathbb{R}^n$ is convex if and only if its graph lies above each of its tangent hyperplanes, and
a function of class $C^2$ is convex if and only if its Hessian matrix is positive semidefinite at every point. For example, the function
$\log(e^{x_1}+\dots+e^{x_n})$ is convex on $\mathbb{R}^n$. These criteria reduce the convexity of a function of several variables to a computation of derivatives.

Convexity has strong consequences for the minimisation of functions. A point at which the derivative of a convex function vanishes is a
minimiser, and a strongly convex function on a closed convex set has exactly one minimiser. Moreover, the gradient of a convex function satisfies
sharper inequalities than an arbitrary Lipschitz map.

This page contains the following statements.

* {prf:ref}`def-gradient-on-a-hilbert-space`: the gradient and the Hessian matrix.
* {prf:ref}`thm-first-order-criterion-for-convexity`: tangent hyperplanes and monotone gradients.
* {prf:ref}`thm-second-order-criterion-for-convexity`: the second derivative of a convex function.
* {prf:ref}`def-strongly-convex-function`: strongly convex functions.
* {prf:ref}`thm-criteria-for-strong-convexity`: strong convexity in terms of derivatives.
* {prf:ref}`thm-minimiser-of-a-strongly-convex-function`: existence, uniqueness, and stability of the minimiser.
* {prf:ref}`def-uniformly-convex-function`, {prf:ref}`prop-uniformly-convex-functions`, and
  {prf:ref}`ex-uniformly-convex-functions`: uniformly convex functions on normed spaces.
* {prf:ref}`thm-minimiser-of-a-uniformly-convex-function`: the minimiser of a uniformly convex function.
* {prf:ref}`lem-descent-lemma`: functions with a Lipschitz gradient.
* {prf:ref}`thm-baillon-haddad`: the Baillon–Haddad theorem on convex functions with a Lipschitz gradient.
* {prf:ref}`prop-operations-on-convex-functions`: suprema, compositions, and partial minimisation.
* {prf:ref}`thm-convex-functions-are-locally-lipschitz`: convex functions on open subsets of $\mathbb{R}^n$ are locally Lipschitz.
* {prf:ref}`prop-differentiable-quasiconvex-functions`: a criterion for quasiconvex functions.
* {prf:ref}`ex-convex-functions-of-several-variables`: quadratic functions and the logarithm of a sum of exponentials.
* {prf:ref}`ex-convexity-of-the-log-determinant`: the logarithm of the determinant.

Throughout, $E$ is a real Hilbert space ({prf:ref}`def-hilbert-space`), for example $\mathbb{R}^n$ with the inner product
$\langle x,y\rangle=x\cdot y=\sum_ix_iy_i$. Convex functions have values in $\mathbb{R}$, and a function $f$ on a convex set $C$ is called convex or strictly convex if it is
so on $C$ in the sense of {prf:ref}`def-convex-function` and {prf:ref}`def-strictly-convex-function`. The one-dimensional theory is on
[](#sec-convex-functions-line), and Jensen's inequality is on [](#sec-convex-functions).

:::{prf:definition} Gradient and Hessian matrix
:label: def-gradient-on-a-hilbert-space

Let $U\subseteq E$ be open, and let $f\colon U\to\mathbb{R}$ be differentiable at $x\in U$. The *gradient* of $f$ at $x$ is the vector $\nabla f(x)\in E$ with

$$
Df(x)h=\langle\nabla f(x),h\rangle\qquad\text{for all }h\in E.
$$

It exists and is unique by {prf:ref}`thm-riesz-frechet`. If $E=\mathbb{R}^n$, then $\nabla f(x)$ is the vector of the partial derivatives $\partial_1f(x),\dots,\partial_nf(x)$. If moreover $f$
is twice differentiable at $x$, then the *Hessian matrix* $\nabla^2f(x)$ is the matrix with the entries $\partial_i\partial_jf(x)$, and
$D^2f(x)(h,k)=h\cdot\nabla^2f(x)k$ for all $h,k\in\mathbb{R}^n$.
:::

The Hessian matrix is symmetric by {prf:ref}`thm-symmetric-second-derivative`. For the function $q(x)=\frac12\|x\|^2$ on $E$ we have $\nabla q(x)=x$ and
$D^2q(x)(h,k)=\langle h,k\rangle$.

:::{prf:theorem} First-order criterion for convexity
:label: thm-first-order-criterion-for-convexity

Let $U\subseteq E$ be open and convex, and let $f\colon U\to\mathbb{R}$ be differentiable. The following are equivalent.

- (a) The function $f$ is convex.
- (b) We have $f(y)\ge f(x)+\langle\nabla f(x),y-x\rangle$ for all $x,y\in U$.
- (c) We have $\langle\nabla f(y)-\nabla f(x),y-x\rangle\ge0$ for all $x,y\in U$.

The function $f$ is strictly convex if and only if the inequality in (b) is strict for all $x\ne y$, and if and only if the inequality in (c) is
strict for all $x\ne y$.
:::

:::{prf:proof}
Let $x,y\in U$ with $x\ne y$. The set $J$ of the $t\in\mathbb{R}$ with $x_t=x+t(y-x)\in U$ is an open interval that contains $[0,1]$. By the chain rule the function
$\varphi(t)=f(x_t)$ on $J$ has the derivative $\varphi'(t)=\langle\nabla f(x_t),y-x\rangle$.

(a) implies (c). If $f$ is convex, then so is $\varphi$. By {prf:ref}`thm-convex-derivative`, $\varphi'$ is increasing, and so
$\langle\nabla f(y)-\nabla f(x),y-x\rangle=\varphi'(1)-\varphi'(0)\ge0$.

(c) implies (b). By the mean value theorem there is $s\in(0,1)$ with $f(y)-f(x)=\varphi(1)-\varphi(0)=\varphi'(s)$, and

$$
\varphi'(s)-\varphi'(0)=\tfrac1s\langle\nabla f(x_s)-\nabla f(x),x_s-x\rangle\ge0.
$$

So $f(y)-f(x)\ge\varphi'(0)=\langle\nabla f(x),y-x\rangle$.

(b) implies (a). Let $0<t<1$ and $z=x_t=(1-t)x+ty$. By (b), $f(x)\ge f(z)+\langle\nabla f(z),x-z\rangle$ and $f(y)\ge f(z)+\langle\nabla f(z),y-z\rangle$. We multiply the
inequalities by $1-t$ and $t$ and add them. Since $(1-t)(x-z)+t(y-z)=0$, we obtain $(1-t)f(x)+tf(y)\ge f(z)$.

The same three steps, with strict inequalities for $x\ne y$, prove the claims on strict convexity. In the first step $\varphi'$ is then strictly increasing by
{prf:ref}`thm-convex-derivative`(2).
:::

If $f$ is convex and $\nabla f(x)=0$, then (b) shows that $f(x)$ is the least value of $f$ on $U$. More generally, a point $x$ of a convex set
$C\subseteq U$ is a minimiser of $f$ on $C$ if and only if $\langle\nabla f(x),y-x\rangle\ge0$ for all $y\in C$ ({prf:ref}`prop-convex-variational-inequality`).

:::{prf:theorem} Second-order criterion for convexity
:label: thm-second-order-criterion-for-convexity

Let $U\subseteq E$ be open and convex, and let $f\colon U\to\mathbb{R}$ be twice differentiable at every point of $U$.

1. The function $f$ is convex if and only if $D^2f(x)(h,h)\ge0$ for all $x\in U$ and $h\in E$.
1. If $D^2f(x)(h,h)>0$ for all $x\in U$ and all $h\ne0$ in $E$, then $f$ is strictly convex.

In particular, for $E=\mathbb{R}^n$ the function $f$ is convex if and only if the matrix $\nabla^2f(x)$ is positive semidefinite for all $x\in U$, and it is strictly convex if
these matrices are positive definite.
:::

:::{prf:proof}
Let $x\in U$ and $h\in E$ with $h\ne0$, let $J$ be the open interval of the $t\in\mathbb{R}$ with $x+th\in U$, and let $\varphi(t)=f(x+th)$ for $t\in J$. By the chain rule,
$\varphi'(t)=Df(x+th)h$ and $\varphi''(t)=D^2f(x+th)(h,h)$.

If $f$ is convex, then so is $\varphi$, and $D^2f(x)(h,h)=\varphi''(0)\ge0$ by {prf:ref}`thm-convex-derivative`(3). Conversely, let $x,y\in U$ with $x\ne y$,
and take $h=y-x$, so that $[0,1]\subseteq J$. If $\varphi''\ge0$, then $\varphi$ is convex by the same theorem, and so
$f((1-t)x+ty)=\varphi(t)\le(1-t)\varphi(0)+t\varphi(1)=(1-t)f(x)+tf(y)$ for $0<t<1$. If $\varphi''>0$, then $\varphi$ is strictly convex, and the inequality is strict.
:::

The converse of (2) is false. The function $x\mapsto x^4$ on $\mathbb{R}$ is strictly convex, and its second derivative at $0$ is $0$.

:::{prf:definition} Strongly convex function
:label: def-strongly-convex-function

Let $C\subseteq E$ be convex and $\mu\ge0$. A function $f\colon C\to\mathbb{R}$ is *$\mu$-strongly convex* if

$$
f((1-t)x+ty)\le(1-t)f(x)+tf(y)-\tfrac\mu2\,t(1-t)\|x-y\|^2
$$

for all $x,y\in C$ and $0<t<1$. It is *strongly convex* if it is $\mu$-strongly convex for some $\mu>0$.
:::

For $\mu=0$ this is convexity. A strongly convex function is strictly convex. The function $e^x$ on $\mathbb{R}$ is strictly convex and not strongly convex, by the next theorem.

:::{prf:theorem} Criteria for strong convexity
:label: thm-criteria-for-strong-convexity

Let $C\subseteq E$ be convex, $f\colon C\to\mathbb{R}$ a function, and $\mu\ge0$.

1. The function $f$ is $\mu$-strongly convex if and only if the function $f-\frac\mu2\|\cdot\|^2$ is convex on $C$.
1. Let $C$ be open and $f$ differentiable on $C$. Each of the following conditions is equivalent to the $\mu$-strong convexity of $f$.
   - (a) We have $f(y)\ge f(x)+\langle\nabla f(x),y-x\rangle+\frac\mu2\|y-x\|^2$ for all $x,y\in C$.
   - (b) We have $\langle\nabla f(y)-\nabla f(x),y-x\rangle\ge\mu\|y-x\|^2$ for all $x,y\in C$.
1. Let $C$ be open and $f$ twice differentiable at every point of $C$. Then $f$ is $\mu$-strongly convex if and only if $D^2f(x)(h,h)\ge\mu\|h\|^2$ for all $x\in C$ and
   $h\in E$.
1. Let $C$ be open, $f$ differentiable on $C$ and $\mu$-strongly convex, and $\mu>0$. Then $f(x)-f(y)\le\frac1{2\mu}\|\nabla f(x)\|^2$ for all $x,y\in C$.
:::

:::{prf:proof}
(1) For $x,y\in E$ and $t\in\mathbb{R}$ an expansion of the squares gives

$$
\|(1-t)x+ty\|^2=(1-t)\|x\|^2+t\|y\|^2-t(1-t)\|x-y\|^2.
$$

So the inequality in {prf:ref}`def-strongly-convex-function` is the inequality of convexity for $g=f-\frac\mu2\|\cdot\|^2$.

(2) The function $g$ has the gradient $\nabla g(x)=\nabla f(x)-\mu x$. Hence

$$
g(y)-g(x)-\langle\nabla g(x),y-x\rangle=f(y)-f(x)-\langle\nabla f(x),y-x\rangle-\tfrac\mu2\|y-x\|^2
$$

and $\langle\nabla g(y)-\nabla g(x),y-x\rangle=\langle\nabla f(y)-\nabla f(x),y-x\rangle-\mu\|y-x\|^2$. So the claim follows from (1) and
{prf:ref}`thm-first-order-criterion-for-convexity`.

(3) We have $D^2g(x)(h,h)=D^2f(x)(h,h)-\mu\|h\|^2$, and the claim follows from (1) and {prf:ref}`thm-second-order-criterion-for-convexity`.

(4) Let $h=y-x$ and $v=\nabla f(x)$. By (2)(a) and the Cauchy–Schwarz inequality,

$$
f(x)-f(y)\le-\langle v,h\rangle-\tfrac\mu2\|h\|^2\le\|v\|\,\|h\|-\tfrac\mu2\|h\|^2=\tfrac1{2\mu}\|v\|^2-\tfrac\mu2\bigl(\|h\|-\tfrac1\mu\|v\|\bigr)^2.
$$
:::

:::{prf:theorem} Minimiser of a strongly convex function
:label: thm-minimiser-of-a-strongly-convex-function

Let $C\subseteq E$ be nonempty, closed, and convex, let $\mu>0$, and let $f\colon C\to\mathbb{R}$ be lower semicontinuous and $\mu$-strongly convex. Then $f$ has exactly one minimiser $\bar x$ on $C$, and

$$
f(x)\ge f(\bar x)+\tfrac\mu2\|x-\bar x\|^2\qquad\text{for all }x\in C.
$$

In particular, if $x_1,x_2,\dots\in C$ and $f(x_k)\to\inf f$, then $x_k\to\bar x$.
:::

:::{prf:proof}
First we show that $f$ is bounded below. Let $x_0\in C$. Since $f$ is lower semicontinuous, there is $r>0$ with $f(z)\ge f(x_0)-1$ for all $z\in C$ with
$\|z-x_0\|\le r$. Let $x\in C$ with $\rho=\|x-x_0\|>r$, and let $t=r/(2\rho)<\frac12$ and $z=(1-t)x_0+tx$. Then $\|z-x_0\|=\frac r2$, and so

$$
f(x_0)-1\le f(z)\le(1-t)f(x_0)+tf(x)-\tfrac\mu2t(1-t)\rho^2.
$$

We subtract $(1-t)f(x_0)$ and divide by $t$. This gives

$$
f(x)\ge f(x_0)-\tfrac1t+\tfrac\mu2(1-t)\rho^2\ge f(x_0)-\tfrac{2\rho}r+\tfrac\mu4\rho^2.
$$

The right-hand side is bounded below as a function of $\rho$. So $m=\inf f$ is a real number.

Let $x_k\in C$ with $f(x_k)\to m$. By the strong convexity for $t=\frac12$,

$$
m\le f\bigl(\tfrac12(x_k+x_l)\bigr)\le\tfrac12f(x_k)+\tfrac12f(x_l)-\tfrac\mu8\|x_k-x_l\|^2 .
$$

So $\|x_k-x_l\|\to0$ for $k,l\to\infty$. Since $E$ is complete and $C$ is closed, the sequence has a limit $\bar x\in C$, and $f(\bar x)\le m$, because $f$ is lower semicontinuous. So
$\bar x$ is a minimiser. For $x\in C$ and $0<t<1$ we have

$$
m\le f((1-t)\bar x+tx)\le(1-t)m+tf(x)-\tfrac\mu2t(1-t)\|x-\bar x\|^2,
$$

and so $f(x)\ge m+\frac\mu2(1-t)\|x-\bar x\|^2$. For $t\to0$ this is the inequality in the statement. It shows that $\bar x$ is the only minimiser, and that $f(x_k)\to m$ implies
$x_k\to\bar x$.
:::

For $a\in E$ the function $\frac12\|x-a\|^2$ is $1$-strongly convex. Its minimiser on $C$ is the point of $C$ that is nearest to $a$. So the theorem contains the
existence of the projection onto a closed convex set ({prf:ref}`thm-closed-convex-projection`).

The next notion replaces the square of the distance by another function of the distance. It does not refer to an inner product, and it is used in normed spaces.

:::{prf:definition} Uniformly convex function
:label: def-uniformly-convex-function

Let $X$ be a real normed space, $C\subseteq X$ a convex set, and $\omega\colon[0,\infty)\to[0,\infty)$ a function. A function $f\colon C\to\mathbb{R}$ is *uniformly convex with the modulus $\omega$* if

$$
f((1-t)x+ty)\le(1-t)f(x)+tf(y)-t(1-t)\,\omega(\|x-y\|)
$$

for all $x,y\in C$ and $0<t<1$. It is *uniformly convex* if it is so with a modulus $\omega$ that satisfies $\omega(r)>0$ for all $r>0$.
:::

A function is convex if and only if it is uniformly convex with the modulus $0$. In a Hilbert space a function is $\mu$-strongly convex if and only if it is uniformly convex with the modulus $\omega(r)=\frac\mu2r^2$. In a normed space this can be taken as the definition of strong convexity.

:::{prf:proposition} Rules for uniformly convex functions
:label: prop-uniformly-convex-functions

Let $C$ be a convex subset of a real normed space $X$, and let $f,g\colon C\to\mathbb{R}$ be functions.

1. A uniformly convex function is strictly convex. If $f$ is uniformly convex with the modulus $\omega$ and $0\le\omega'\le\omega$, then $f$ is uniformly convex with the modulus $\omega'$.
1. If $f$ and $g$ are uniformly convex with the moduli $\omega$ and $\omega'$, and $a\ge0$, then $f+g$ and $af$ are uniformly convex with the moduli $\omega+\omega'$ and $a\omega$.
1. Let $f$ be convex, let $\delta\colon[0,\infty)\to[0,\infty)$ be a function, and suppose that

   $$
   f\bigl(\tfrac12(x+y)\bigr)\le\tfrac12f(x)+\tfrac12f(y)-\delta(\|x-y\|)\qquad\text{for all }x,y\in C.
   $$

   Then $f$ is uniformly convex with the modulus $2\delta$. Conversely, a function that is uniformly convex with the modulus $\omega$ satisfies this inequality with $\delta=\frac14\omega$.
1. Let $f$ be convex. For $r>0$ let $\omega_f(r)\in[0,\infty]$ be the infimum of the numbers

   $$
   \frac{(1-t)f(x)+tf(y)-f((1-t)x+ty)}{t(1-t)},
   $$

   where $x,y\in C$ with $\|x-y\|=r$ and $0<t<1$.
   Then $\omega_f(cr)\ge c^2\omega_f(r)$ for all $r>0$ and $c\ge1$. The function $f$ is uniformly convex if and only if $\omega_f(r)>0$ for all $r>0$.
:::

:::{prf:proof}
(1) and (2) follow from the definitions.

(3) Let $x,y\in C$ and $0<t\le\frac12$, and let $z=\frac12(x+y)$. Then $(1-t)x+ty=(1-2t)x+2tz$. Since $f$ is convex,

$$
f((1-t)x+ty)\le(1-2t)f(x)+2tf(z)\le(1-t)f(x)+tf(y)-2t\,\delta(\|x-y\|),
$$

and $2t\ge2t(1-t)$. The case $t>\frac12$ follows by exchanging $x$ and $y$. The converse is the case $t=\frac12$ of the definition.

(4) Let first $1<c<2$. We may assume that $\omega_f(cr)<\infty$. Let $\varepsilon>0$. By the definition of the infimum, and by exchanging the two points if necessary, there are $x,y\in C$ with $\|x-y\|=cr$ and $0<t\le\frac12$ with

$$
f((1-t)x+ty)\ge(1-t)f(x)+tf(y)-t(1-t)(\omega_f(cr)+\varepsilon).
$$

Let $u=(1-\frac1c)x+\frac1cy$. Then $\|u-x\|=r$, and $(1-t)x+ty=(1-ct)x+ctu$ with $0<ct<1$. So

$$
\begin{aligned}
f((1-t)x+ty)&\le(1-ct)f(x)+ctf(u)-ct(1-ct)\,\omega_f(r),\\
f(u)&\le\bigl(1-\tfrac1c\bigr)f(x)+\tfrac1cf(y)-\tfrac1c\bigl(1-\tfrac1c\bigr)\omega_f(cr).
\end{aligned}
$$

We insert the last inequality in the second one, compare the result with the first one, and divide by $t$. This gives

$$
\bigl(1-\tfrac1c\bigr)\omega_f(cr)+c(1-ct)\,\omega_f(r)\le(1-t)(\omega_f(cr)+\varepsilon),
$$

that is, $c(1-ct)\,\omega_f(r)\le\frac{1-ct}c\,\omega_f(cr)+(1-t)\varepsilon$. Since $1-ct\ge1-\frac c2>0$, it follows for $\varepsilon\to0$ that $c^2\omega_f(r)\le\omega_f(cr)$. For $c\ge2$ we apply this $n$ times to the number $c^{1/n}$, where $c^{1/n}<2$.

If $f$ is uniformly convex with a modulus $\omega$, then $\omega_f\ge\omega$. Conversely, if $\omega_f(r)>0$ for all $r>0$, then $f$ is uniformly convex with the modulus $\omega$ given by $\omega(0)=0$ and $\omega(r)=\min(\omega_f(r),1)$ for $r>0$.
:::

:::{prf:example} Functions of one variable
:label: ex-uniformly-convex-functions

1. The function $f(s)=s^4$ on $\mathbb{R}$ is uniformly convex with the modulus $\omega(r)=\frac18r^4$. It is convex, because $f''(s)=12s^2\ge0$ ({prf:ref}`thm-second-order-criterion-for-convexity`). Now let $m=\frac12(x+y)$ and $h=\frac12(x-y)$. Then $\frac12x^4+\frac12y^4-m^4=6m^2h^2+h^4\ge\frac1{16}|x-y|^4$, and {prf:ref}`prop-uniformly-convex-functions`(3) applies. But $f$ is not strongly convex, because for $x=-y$ and $t=\frac12$ the difference of the two sides of the convexity inequality is $x^4$, which is not at least $\frac\mu8|2x|^2$ for small $x\ne0$ if $\mu>0$.
1. The function $f(s)=e^s$ on $\mathbb{R}$ is strictly convex. It is not uniformly convex, because $f(s)$ and $f(s+r)$ tend to $0$ for $s\to-\infty$, and so $\omega_f(r)=0$ for all $r>0$.
:::

:::{prf:theorem} Minimiser of a uniformly convex function
:label: thm-minimiser-of-a-uniformly-convex-function

Let $C$ be a nonempty closed convex subset of a real Banach space $X$, and let $f\colon C\to\mathbb{R}$ be lower semicontinuous and uniformly convex with a modulus $\omega$ that satisfies $\omega(r)>0$ for all $r>0$. Then $f$ has exactly one minimiser $\bar x$ on $C$, and

$$
f(x)\ge f(\bar x)+\omega(\|x-\bar x\|)\qquad\text{for all }x\in C\text{ with }x\ne\bar x.
$$

If $x_1,x_2,\dots\in C$ and $f(x_k)\to\inf f$, then $x_k\to\bar x$.
:::

:::{prf:proof}
Let $\omega_f$ be the function of {prf:ref}`prop-uniformly-convex-functions`(4). It is positive and nondecreasing on $(0,\infty)$, and $\omega_f\ge\omega$ there.

First we show that $f$ is bounded below. Let $x_0\in C$, and let $r>0$ be such that $f(z)\ge f(x_0)-1$ for all $z\in C$ with $\|z-x_0\|\le r$. Let $x\in C$ with $\rho=\|x-x_0\|>r$, and let $t=r/(2\rho)<\frac12$ and $z=(1-t)x_0+tx$. Then $\|z-x_0\|=\frac r2$, and so

$$
f(x_0)-1\le f(z)\le(1-t)f(x_0)+tf(x)-t(1-t)\,\omega_f(\rho).
$$

We subtract $(1-t)f(x_0)$ and divide by $t$. Since $\omega_f(\rho)\ge(\rho/r)^2\omega_f(r)$, this gives

$$
f(x)\ge f(x_0)-\tfrac1t+(1-t)\,\omega_f(\rho)\ge f(x_0)-\tfrac{2\rho}r+\tfrac{\rho^2}{2r^2}\,\omega_f(r).
$$

The right-hand side is bounded below as a function of $\rho$. So $m=\inf f$ is a real number.

Let $x_k\in C$ with $f(x_k)\to m$. Then $m\le f(\frac12(x_k+x_l))\le\frac12f(x_k)+\frac12f(x_l)-\frac14\omega_f(\|x_k-x_l\|)$ if $x_k\ne x_l$. So for every $s>0$ we have $\omega_f(\|x_k-x_l\|)<\omega_f(s)$ or $x_k=x_l$ if $k$ and $l$ are large enough, and then $\|x_k-x_l\|<s$. Hence $(x_k)$ converges to a point $\bar x\in C$, and $f(\bar x)\le m$, because $f$ is lower semicontinuous. For $x\ne\bar x$ in $C$ and $0<t<1$ we have

$$
m\le f((1-t)\bar x+tx)\le(1-t)m+tf(x)-t(1-t)\,\omega(\|x-\bar x\|),
$$

and so $f(x)\ge m+(1-t)\,\omega(\|x-\bar x\|)$. For $t\to0$ this is the inequality in the statement. It shows that $\bar x$ is the only minimiser. So the limit of $(x_k)$ does not depend on the sequence.
:::

:::{prf:lemma} Functions with a Lipschitz gradient
:label: lem-descent-lemma

Let $U\subseteq E$ be open and convex, and let $f\colon U\to\mathbb{R}$ be differentiable. If $\nabla f$ is $L$-Lipschitz on $U$, then

$$
\bigl|f(y)-f(x)-\langle\nabla f(x),y-x\rangle\bigr|\le\tfrac L2\|y-x\|^2\qquad\text{for all }x,y\in U.
$$
:::

:::{prf:proof}
Let $h=y-x$, and let $\varphi(t)=f(x+th)$ for $t\in[0,1]$. By the Cauchy–Schwarz inequality,

$$
|\varphi'(t)-\varphi'(0)|=|\langle\nabla f(x+th)-\nabla f(x),h\rangle|\le Lt\|h\|^2 .
$$

So the function $\psi(t)=\varphi(t)-\varphi(0)-t\varphi'(0)-\frac L2t^2\|h\|^2$ has a derivative $\le0$ on $[0,1]$, and $\psi(1)\le\psi(0)=0$. The other inequality
follows if we replace $f$ by $-f$.
:::

:::{prf:theorem} Baillon–Haddad theorem
:label: thm-baillon-haddad

Let $f\colon E\to\mathbb{R}$ be convex and differentiable, and let $L>0$. The following are equivalent.

- (a) The gradient $\nabla f$ is $L$-Lipschitz on $E$.
- (b) We have $f(y)\le f(x)+\langle\nabla f(x),y-x\rangle+\frac L2\|y-x\|^2$ for all $x,y\in E$.
- (c) The function $\frac L2\|\cdot\|^2-f$ is convex.
- (d) We have $f(y)\ge f(x)+\langle\nabla f(x),y-x\rangle+\frac1{2L}\|\nabla f(y)-\nabla f(x)\|^2$ for all $x,y\in E$.
- (e) We have $\langle\nabla f(y)-\nabla f(x),y-x\rangle\ge\frac1L\|\nabla f(y)-\nabla f(x)\|^2$ for all $x,y\in E$.
:::

:::{prf:proof}
(a) implies (b) by {prf:ref}`lem-descent-lemma`.

(b) and (c) are equivalent. The function $g=\frac L2\|\cdot\|^2-f$ has the gradient $Lx-\nabla f(x)$, and

$$
g(y)-g(x)-\langle\nabla g(x),y-x\rangle=\tfrac L2\|y-x\|^2-\bigl(f(y)-f(x)-\langle\nabla f(x),y-x\rangle\bigr).
$$

So the claim follows from {prf:ref}`thm-first-order-criterion-for-convexity` for $g$.

(b) implies (d). Fix $x\in E$, and let $k(z)=f(z)-\langle\nabla f(x),z\rangle$. This function is convex, $\nabla k(z)=\nabla f(z)-\nabla f(x)$, and (b) holds for $k$ as well. Since
$\nabla k(x)=0$, $k(x)$ is the least value of $k$. We apply (b) to $k$ and to the points $y$ and $z=y-\frac1L\nabla k(y)$ and obtain

$$
k(x)\le k(z)\le k(y)-\tfrac1L\|\nabla k(y)\|^2+\tfrac1{2L}\|\nabla k(y)\|^2=k(y)-\tfrac1{2L}\|\nabla k(y)\|^2 .
$$

This is (d).

(d) implies (e): we add the inequality (d) and the same inequality with $x$ and $y$ exchanged. Finally (e) and the Cauchy–Schwarz inequality give
$\|\nabla f(y)-\nabla f(x)\|^2\le L\|\nabla f(y)-\nabla f(x)\|\,\|y-x\|$, which implies (a).
:::

The hypothesis that $f$ is convex cannot be omitted. The function $f(x)=-\frac12\|x\|^2$ has the $1$-Lipschitz gradient $-x$, and (e) fails for it if $E\ne\{0\}$.

:::{prf:proposition} Operations that preserve convexity
:label: prop-operations-on-convex-functions

Let $C$ be a convex subset of a real vector space $V$, and let $V'$ be a real vector space.

1. If $f$ and $g$ are convex on $C$ and $\alpha,\beta\ge0$, then $\alpha f+\beta g$ is convex on $C$. If $(f_i)_{i\in I}$ is a nonempty family of convex functions on $C$ and
   $f(x)=\sup_if_i(x)$ is finite for all $x\in C$, then $f$ is convex on $C$.
1. If $T\colon V'\to V$ is an affine map and $f$ is convex on $C$, then $f\circ T$ is convex on $T^{-1}(C)$.
1. Let $f_1,\dots,f_k$ be convex on $C$, and let $D\subseteq\mathbb{R}^k$ be a convex set that contains all points $F(x)=(f_1(x),\dots,f_k(x))$ with $x\in C$. Let $g\colon D\to\mathbb{R}$ be convex, and let
   $g(u)\le g(v)$ for all $u,v\in D$ with $u\le v$. Then $g\circ F$ is convex on $C$.
1. Let $M\subseteq V\times V'$ be convex, let $f$ be convex on $M$, and let $M_1$ be the image of $M$ in $V$. If $h(x)=\inf\{f(x,y):(x,y)\in M\}$ is not
   $-\infty$ for any $x\in M_1$, then $h$ is convex on $M_1$.
1. If $f$ is convex on $C$, then the function $(x,s)\mapsto sf(x/s)$ is convex on the set of all $(x,s)\in V\times\mathbb{R}$ with $s>0$ and $x/s\in C$.
:::

:::{prf:proof}
Let $0<t<1$.

(1) The first claim is clear. For the second one, $f_i((1-t)x+ty)\le(1-t)f_i(x)+tf_i(y)\le(1-t)f(x)+tf(y)$ for all $i\in I$.

(2) This holds because $T((1-t)x+ty)=(1-t)T(x)+tT(y)$.

(3) Let $x,y\in C$. We have $F((1-t)x+ty)\le(1-t)F(x)+tF(y)$ in $D$. So
$g(F((1-t)x+ty))\le g((1-t)F(x)+tF(y))\le(1-t)g(F(x))+tg(F(y))$.

(4) Let $x_0,x_1\in M_1$ and $\varepsilon>0$. There are $y_0,y_1$ with $(x_i,y_i)\in M$ and $f(x_i,y_i)\le h(x_i)+\varepsilon$ for $i=0,1$. The point $(1-t)(x_0,y_0)+t(x_1,y_1)$ belongs to $M$, so
$(1-t)x_0+tx_1\in M_1$ and

$$
h((1-t)x_0+tx_1)\le(1-t)f(x_0,y_0)+tf(x_1,y_1)\le(1-t)h(x_0)+th(x_1)+\varepsilon .
$$

(5) Let $(x,s)$ and $(y,r)$ belong to the set, and let $q=(1-t)s+tr>0$ and $z=(1-t)x+ty$. Then

$$
\frac zq=\frac{(1-t)s}q\cdot\frac xs+\frac{tr}q\cdot\frac yr
$$

is a convex combination of points of $C$. So $z/q\in C$, and $qf(z/q)\le(1-t)sf(x/s)+trf(y/r)$.
:::

By (4) the distance $\inf_{y\in C}\|x-y\|$ from a nonempty convex set $C$ is a convex function of $x$, and by (1) the largest eigenvalue $\sup_{\|h\|=1}h\cdot Xh$ of a symmetric
matrix $X$ is a convex function of $X$.

:::{prf:theorem} Convex functions are locally Lipschitz
:label: thm-convex-functions-are-locally-lipschitz

Let $X$ be a real normed space, $U\subseteq X$ an open convex set, and $f\colon U\to\mathbb{R}$ a convex function.

1. If $r>0$ and $f\le M$ on the open ball $B(a,2r)\subseteq U$, then $f$ is Lipschitz on $B(a,r)$ with the constant $\frac2r(M-f(a))$.
1. If $f$ is bounded above on some nonempty open subset of $U$, then $f$ is locally Lipschitz on $U$, and in particular continuous.
1. If $X$ has finite dimension, then $f$ is locally Lipschitz on $U$.
:::

:::{prf:proof}
(1) Let $N=M-f(a)\ge0$. For $x\in B(a,2r)$ the point $2a-x$ belongs to $B(a,2r)$ as well, and $f(a)\le\frac12f(x)+\frac12f(2a-x)$. So
$f(x)\ge2f(a)-M=f(a)-N$. Hence $|f(x)-f(x')|\le2N$ for all $x,x'\in B(a,2r)$. Now let $x,y\in B(a,r)$ with $\rho=\|y-x\|>0$. The point
$z=y+\frac r\rho(y-x)$ belongs to $B(a,2r)$, since $\|y-a\|<r$, and $y=(1-s)x+sz$ with $s=\rho/(\rho+r)$. So

$$
f(y)-f(x)\le s(f(z)-f(x))\le\frac{2N\rho}{\rho+r}\le\frac{2N}r\|y-x\| ,
$$

and we may exchange $x$ and $y$.

(2) Let $f\le M$ on $B(a,\rho)\subseteq U$, and let $x\in U$. Since $U$ is open, there is $\varepsilon>0$ with $y=x+\varepsilon(x-a)\in U$. Then
$x=\frac1{1+\varepsilon}y+\frac\varepsilon{1+\varepsilon}a$. So every point of the ball with the centre $x$ and the radius $\rho\varepsilon/(1+\varepsilon)$ is of the form
$\frac1{1+\varepsilon}y+\frac\varepsilon{1+\varepsilon}a'$ with $a'\in B(a,\rho)$, and $f\le\max\{f(y),M\}$ on this ball. By (1), $f$ is Lipschitz on a neighbourhood of $x$.

(3) Let $U\ne\emptyset$. We may assume that $X=\mathbb{R}^n$, since all norms on a space of finite dimension are equivalent by {prf:ref}`thm-finite-dimensional-norms`. There are $a\in U$ and $\delta>0$ such that the
$2^n$ points $a+\delta\sigma$ with $\sigma\in\{-1,1\}^n$ belong to $U$. The convex hull of these points is a cube with interior points, and by
{prf:ref}`thm-convex-maximum-principle` $f$ is bounded above on this cube by its greatest value at these points. So the claim follows from (2).
:::

In a normed space of infinite dimension there are linear functionals that are not continuous. They are convex functions, and they are not bounded above on any nonempty
open set.

:::{prf:proposition} Differentiable quasiconvex functions
:label: prop-differentiable-quasiconvex-functions

Let $U\subseteq E$ be open and convex, and let $f\colon U\to\mathbb{R}$ be differentiable. The function $f$ is quasiconvex if and only if

$$
\langle\nabla f(x),y-x\rangle\le0\qquad\text{for all }x,y\in U\text{ with }f(y)\le f(x).
$$
:::

:::{prf:proof}
Let $x,y\in U$ with $f(y)\le f(x)$, and let $\varphi(t)=f(x+t(y-x))$ for $0\le t\le1$. If $f$ is quasiconvex, then $\varphi(t)\le\varphi(0)$ for all $t$, and so
$\langle\nabla f(x),y-x\rangle=\varphi'(0)\le0$.

Conversely, suppose that the condition holds. We show that $\varphi\le\varphi(0)$, which means that $f$ is quasiconvex. Suppose that $\varphi(t_0)>\varphi(0)$ for some $t_0$. Let $s$ be the
greatest number in $[0,t_0]$ with $\varphi(s)\le\varphi(0)$. By the mean value theorem there is $t_1\in(s,t_0)$ with $\varphi'(t_1)>0$, and $\varphi(t_1)>\varphi(0)\ge\varphi(1)$ by the choice of $s$. So the point
$x_1=x+t_1(y-x)$ satisfies $f(y)\le f(x_1)$, and the condition gives $0\ge\langle\nabla f(x_1),y-x_1\rangle=(1-t_1)\varphi'(t_1)>0$, a contradiction.
:::

Every convex function is quasiconvex, and so is every increasing function of a quasiconvex function. At a critical point a quasiconvex function need not have a local minimum. The
function $x^3$ on $\mathbb{R}$ is quasiconvex, and its derivative vanishes at $0$.

:::{prf:example} Quadratic functions and the logarithm of a sum of exponentials
:label: ex-convex-functions-of-several-variables

We consider functions on $\mathbb{R}^n$.

1. Let $Q\in\mathbb{R}^{n\times n}$ be symmetric, let $b\in\mathbb{R}^n$, and let $q(x)=\frac12x\cdot Qx-b\cdot x$. Then $\nabla q(x)=Qx-b$ and $\nabla^2q(x)=Q$. So $q$ is convex if and only if
   $Q$ is positive semidefinite, and $q$ is $\mu$-strongly convex if and only if $\mu$ is at most the least eigenvalue of $Q$. If $Q$ is positive definite, then
   $Q^{-1}b$ is the only minimiser. If $Q$ is positive semidefinite, then the minimisers are the solutions of $Qx=b$.
1. Let $\ell(x)=\log(e^{x_1}+\dots+e^{x_n})$ for $x\in\mathbb{R}^n$, with $n\ge1$. The gradient is the vector $p(x)$ with the coordinates $p_i=e^{x_i}/\sum_je^{x_j}$, which are positive and have the
   sum $1$. The derivative of $p_i$ in the direction of $h$ is $p_i(h_i-\bar h)$ with $\bar h=\sum_jp_jh_j$. Hence

   $$
   h\cdot\nabla^2\ell(x)h=\sum_ip_ih_i(h_i-\bar h)=\sum_ip_i(h_i-\bar h)^2\ge0 .
   $$

   So $\ell$ is convex. It is not strictly convex, because $\ell(x_1+s,\dots,x_n+s)=\ell(x)+s$. Moreover $\max_ix_i\le\ell(x)\le\max_ix_i+\log n$.
1. In (2) we also have $h\cdot\nabla^2\ell(x)h\le\sum_ip_ih_i^2\le\|h\|^2$. So the function $\frac12\|\cdot\|^2-\ell$ is convex, and by
   {prf:ref}`thm-baillon-haddad` the map $x\mapsto p(x)$ is $1$-Lipschitz on $\mathbb{R}^n$.
:::

:::{prf:example} The logarithm of the determinant
:label: ex-convexity-of-the-log-determinant

Let $P$ be the set of the positive definite matrices in the space of the real symmetric $n\times n$ matrices, with $n\ge1$. It is convex. It is also open: if $X\in P$ and
$c>0$ is the least value of $h\cdot Xh$ for $\|h\|=1$, then $X+H\in P$ for all symmetric $H$ with $|h\cdot Hh|<c$ for $\|h\|=1$. The function
$f(X)=-\log\det X$ is strictly convex on $P$. In fact, let $X,Y\in P$ with $X\ne Y$, let $H=Y-X$, and let $R$ be the square root of $X$. The matrix $M=R^{-1}HR^{-1}$ is symmetric
and not $0$. Let $\lambda_1,\dots,\lambda_n$ be its eigenvalues. For all $t$ in the open interval $J$ of the $t\in\mathbb{R}$ with $X+tH\in P$, the matrix $1+tM=R^{-1}(X+tH)R^{-1}$ is positive definite, and so

$$
f(X+tH)=-\log\bigl(\det R\,\det(1+tM)\det R\bigr)=f(X)-\sum_{i=1}^n\log(1+t\lambda_i).
$$

The second derivative of this function of $t$ is $\sum_i\lambda_i^2(1+t\lambda_i)^{-2}>0$. So it is strictly convex on $J\supseteq[0,1]$ by
{prf:ref}`thm-convex-derivative`(3). It follows that

$$
\det((1-t)X+tY)\ge(\det X)^{1-t}(\det Y)^t\qquad\text{for }X,Y\in P\text{ and }0\le t\le1,
$$

and for $0<t<1$ equality holds only if $X=Y$.
:::

% history

The criteria for convexity by derivatives are in the textbooks of Boyd and Vandenberghe and of
Nesterov for functions on $\mathbb{R}^n$ (Section 3.1 of {cite}`BoydVandenberghe2004`; Section
2.1.1 of {cite}`Nesterov2004`), and in that of Bauschke and Combettes for functions on Hilbert
spaces that are differentiable in a weaker sense (Section 17.2 of {cite}`BauschkeCombettes2017`).
Nesterov takes the inequality of {prf:ref}`thm-first-order-criterion-for-convexity`(b) as the
definition of a convex function of class $C^1$, and he derives it from three requirements that a
class of functions should satisfy if a point with vanishing gradient is to be a minimiser (pp.
51–53 of {cite}`Nesterov2004`).

Polyak defined strongly convex functions on Banach spaces in a note of 1966, by an inequality for midpoints, and stated without proof the equivalence with the inequality for all convex
combinations and the existence of a unique minimiser to which every minimising sequence converges (Lemma and Theorem 5, p. 288 of {cite}`Polyak1966`). In the same year Levitin and Polyak
replaced the multiple of the square in the inequality by a function $\delta$, which gives the uniformly convex functions, and remarked that these grow at least as fast as a multiple of the square
of the norm (p. 997 of {cite}`LevitinPolyak1966Convergence`). A longer paper from that year states, again without proof, that minimising sequences converge in norm to the only minimiser
(§1, p. 789, and Theorem 1.5 of {cite}`LevitinPolyak1966`). Zălinescu attributes the inequality $\omega_f(cr)\ge c^2\omega_f(r)$ to a paper of Vladimirov, Nesterov, and Chekanov
from 1978 (Remark 2.7, p. 352 of {cite}`Zalinescu1983`).

Moreau proved in 1965 that a lower semicontinuous convex function on a Hilbert space has a
gradient that does not increase distances if and only if its difference from $\frac12\|\cdot\|^2$
is convex (Propositions 9.b and 10.b, pp. 289–292 of {cite}`Moreau1965`). This is the equivalence
of (a) and (c) in {prf:ref}`thm-baillon-haddad` for $L=1$. According to Bauschke and Combettes,
Baillon and Haddad proved in 1977 that a Lipschitz gradient satisfies the stronger inequality (e).
Bauschke and Combettes gave a short proof in 2010, with further equivalent conditions, and
compared the theorem with the one of Moreau (Theorem 2.1 and Remark 2.2 of
{cite}`BauschkeCombettes2010`). The proof on this page is the one of Nesterov (Theorem 2.1.5 of
{cite}`Nesterov2004`).

% formalisation-note

Mathlib has the gradient in `Mathlib/Analysis/Calculus/Gradient/Basic.lean` (by Ziyu Wang, Chenyi Li, Sébastien Gouëzel, Penghao Yu, and Zhipeng Cao), and several files on convex functions in the directory
`Mathlib/Analysis/Convex`: strongly and uniformly convex functions are in `Strong.lean` (by Chenyi Li, Ziyu Wang, and Yaël Dillies), the operations on convex functions in
`Function.lean` (by Alexander Bentkamp and François Dupuis), and their continuity in `Continuous.lean` (by Yaël Dillies and Zichen Wang). Criteria for convexity by derivatives were
found there only for functions of one variable, in `Deriv.lean` (by Sébastien Gouëzel, Yury Kudryashov, and David Loeffler).

The library Tau Ceti has parts of the criteria for functions of several variables, in the directory `TauCeti/Analysis/Convex`. The inequalities that follow from strong
convexity, for derivatives of the first and of the second order, are in `Strong.lean`. The strict inequality for strictly convex functions is in the file `StrictTangent.lean`,
and the convexity of a function with a positive semidefinite second derivative is in `Hessian.lean`. The derivative of the gradient is called the Hessian operator in
`TauCeti/Analysis/Calculus/Morse/Linearization.lean`. The file `Cocoercive.lean` contains one half of {prf:ref}`lem-descent-lemma` and two of the
implications of {prf:ref}`thm-baillon-haddad`. The minimiser of a strongly convex function is treated in the directory `Function`, for complete convex subsets of normed spaces.

The function in {prf:ref}`ex-convex-functions-of-several-variables`(2) is called soft maximum in Tau Ceti. The concavity of $(\det X)^{1/n}$ on the positive semidefinite matrices is there as
well, in `TauCeti/Analysis/Matrix/MinkowskiDeterminant.lean`. A criterion for quasiconvex functions by the derivative, and the strict convexity of $-\log\det$, were not found in either
library.
