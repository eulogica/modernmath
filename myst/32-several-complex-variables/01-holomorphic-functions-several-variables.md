(sec-holomorphic-functions-several-variables)=
# Holomorphic functions of several complex variables

A holomorphic function of several complex variables is a function on an open subset of $\mathbb{C}^n$ that has a
complex-linear derivative at every point. Polynomials in the coordinates $z_1,\dots,z_n$ are examples, and so is the function
$1/z_1$ on the set where $z_1\ne0$. Such a function is locally the sum of a power series, as in one variable. For $n\ge2$ there
are new phenomena: a function that is holomorphic on a ball without its centre extends to the whole ball, so
isolated singularities do not exist, and a zero of a holomorphic function is never isolated.

This page contains:

- holomorphic functions and their elementary rules ({prf:ref}`def-holomorphic-several-variables` and
   {prf:ref}`prop-holomorphic-several-variables-rules`);
- integrals over tori ({prf:ref}`def-torus-integral` and {prf:ref}`prop-rules-for-torus-integrals`),
  Cauchy's formula on a polydisc ({prf:ref}`thm-cauchy-formula-polydisc`), power series in several variables
   ({prf:ref}`lem-power-series-several-variables` and {prf:ref}`thm-power-series-polydisc`), and the equivalent forms of
   the definition, with Osgood's lemma ({prf:ref}`thm-osgood-lemma`);
- partial derivatives and Cauchy's inequalities ({prf:ref}`thm-cauchy-inequalities-polydisc`), locally uniform limits
   ({prf:ref}`thm-limits-holomorphic-several-variables`), and Montel's theorem ({prf:ref}`thm-montel-several-variables`);
- the identity theorem ({prf:ref}`thm-identity-theorem-several-variables`), the maximum modulus principle
   ({prf:ref}`thm-maximum-modulus-several-variables`), and the open mapping theorem and Liouville's theorem
   ({prf:ref}`cor-open-mapping-liouville-several-variables`);
- Hartogs's theorem that a function is holomorphic if it is holomorphic in each variable
   ({prf:ref}`thm-hartogs-separate-holomorphy`);
- Hartogs's extension theorem ({prf:ref}`thm-hartogs-extension`) and its consequences for isolated singularities and zeros
   ({prf:ref}`cor-isolated-singularities-several-variables`);
- Riemann's extension theorem ({prf:ref}`thm-riemann-extension-several-variables`) and the connectedness of the
   complement of a thin set ({prf:ref}`cor-complement-of-thin-set`);
- Cartan's uniqueness theorem ({prf:ref}`thm-cartan-uniqueness`), and what it says on biholomorphic maps ({prf:ref}`cor-cartan-uniqueness-biholomorphic`).

**Conventions.** Throughout, $n\ge1$ and $\Omega$ is an open subset of $\mathbb{C}^n$. The norm on $\mathbb{C}^n$ is
$|z|=\max_j|z_j|$, and $e_1,\dots,e_n$ is the standard basis. The space $\mathbb{C}^n$ is identified with $\mathbb{R}^{2n}$ by
means of $z_j=x_j+iy_j$. For $a\in\mathbb{C}^n$ and $r=(r_1,\dots,r_n)$ with $0<r_j<\infty$ let
$$
P(a,r)=\{z\in\mathbb{C}^n:|z_j-a_j|<r_j\text{ for all }j\}
$$
be the open *polydisc* with centre $a$ and polyradius $r$, and let $\overline P(a,r)$ be its closure. For a number $s>0$ we
write $P(a,s)$ for the polydisc with all radii equal to $s$. The set $\{z:|z_j-a_j|=r_j\text{ for all }j\}$ is the
*distinguished boundary* of $P(a,r)$. For a multi-index $\alpha=(\alpha_1,\dots,\alpha_n)$ of integers $\alpha_j\ge0$ let
$|\alpha|=\alpha_1+\dots+\alpha_n$, $\alpha!=\alpha_1!\cdots\alpha_n!$, and $z^\alpha=z_1^{\alpha_1}\cdots z_n^{\alpha_n}$. A
series over all multi-indices is said to converge if it converges absolutely. A function on a set that is not
open is called holomorphic on an open subset if its restriction to this subset is holomorphic. Functions of one complex
variable are as on [](#sec-holomorphic-functions), with values in $\mathbb{C}$.

(sec-holomorphic-several-variables-definition)=
## Holomorphic functions

:::{prf:definition} Holomorphic function of several variables
:label: def-holomorphic-several-variables

Let $\Omega\subseteq\mathbb{C}^n$ be open. A map $f\colon\Omega\to\mathbb{C}^m$ is *holomorphic* if for every $a\in\Omega$ it
is differentiable at $a$ as a map between real normed spaces, and its derivative $Df(a)\colon\mathbb{C}^n\to\mathbb{C}^m$ is
complex linear. It is *biholomorphic* onto an open set $\Omega'\subseteq\mathbb{C}^m$ if it is a bijection from $\Omega$ to
$\Omega'$, and $f$ and $f^{-1}\colon\Omega'\to\Omega$ are holomorphic.

A function $f\colon\Omega\to\mathbb{C}$ is *holomorphic in each variable* if for every $a\in\Omega$ and every $j$ the function
$$
\zeta\mapsto f(a_1,\dots,a_{j-1},\zeta,a_{j+1},\dots,a_n)
$$
is a holomorphic function of one variable on the open set of those $\zeta\in\mathbb{C}$ for which the point belongs to $\Omega$. Its
derivative at $\zeta=a_j$ is the *partial derivative* $\partial_jf(a)$. For a multi-index $\alpha$ we write
$\partial^\alpha=\partial_1^{\alpha_1}\cdots\partial_n^{\alpha_n}$ if these derivatives exist.
:::

For $n=m=1$ this is the definition of a holomorphic function of one variable, by {prf:ref}`thm-cauchy-riemann`.

:::{prf:proposition} Rules for holomorphic maps
:label: prop-holomorphic-several-variables-rules

Let $\Omega\subseteq\mathbb{C}^n$ be open.

1. A map $f=(f_1,\dots,f_m)\colon\Omega\to\mathbb{C}^m$ is holomorphic if and only if $f_1,\dots,f_m$ are holomorphic.
1. A holomorphic function $f\colon\Omega\to\mathbb{C}$ is continuous and holomorphic in each variable, and
   $Df(a)h=\sum_{j=1}^n\partial_jf(a)\,h_j$ for $a\in\Omega$ and $h\in\mathbb{C}^n$.
1. Let $\Omega'\subseteq\mathbb{C}^m$ be open, and let $f\colon\Omega\to\mathbb{C}^m$ and $g\colon\Omega'\to\mathbb{C}^k$ be
   holomorphic with $f(\Omega)\subseteq\Omega'$. Then $g\circ f$ is holomorphic, and $D(g\circ f)(a)=Dg(f(a))\circ Df(a)$ for
   $a\in\Omega$. In particular, for $a,b\in\mathbb{C}^n$ the function $\zeta\mapsto g(a+\zeta b)$ is holomorphic on the open set
   $\{\zeta\in\mathbb{C}:a+\zeta b\in\Omega'\}$ if $m=n$ and $k=1$.
1. If $f,g\colon\Omega\to\mathbb{C}$ are holomorphic, then so are $f+g$ and $fg$, and so is $1/f$ on the open set $\{f\ne0\}$.
   Polynomials in $z_1,\dots,z_n$ are holomorphic on $\mathbb{C}^n$.
:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-derivative-linear-bilinear`(3), because a map into $\mathbb{C}^m$ is complex linear if and only if its
components are.

(2) A differentiable map is continuous ({prf:ref}`prop-frechet-derivative-basic`(2)). By {prf:ref}`thm-partial-derivatives`(1) the function
$\zeta\mapsto f(a_1,\dots,\zeta,\dots,a_n)$ is differentiable at $a_j$ with the derivative $t\mapsto Df(a)(te_j)=t\,Df(a)e_j$. So it is complex
differentiable with $\partial_jf(a)=Df(a)e_j$ ({prf:ref}`thm-cauchy-riemann`), and the formula follows since $Df(a)$ is complex linear.

(3) This is the chain rule ({prf:ref}`thm-chain-rule-normed`), because the composition of complex-linear maps is complex linear. The map
$\zeta\mapsto a+\zeta b$ is holomorphic.

(4) The coordinate functions are complex linear, so they are holomorphic. The maps $(u,v)\mapsto u+v$ and $(u,v)\mapsto uv$ from $\mathbb{C}^2$ to
$\mathbb{C}$ are holomorphic by {prf:ref}`prop-derivative-linear-bilinear`, and $u\mapsto1/u$ is holomorphic for $u\ne0$
({prf:ref}`prop-holomorphic-rules`). So (4) follows from (1) and (3).
:::

(sec-cauchy-formula-power-series-polydisc)=
## Cauchy's formula and power series

:::{prf:definition} Integral over a torus
:label: def-torus-integral

Let $E$ be a complex Banach space, let $T=\{w\in\mathbb{C}^n:|w_j-a_j|=r_j\text{ for all }j\}$ be the distinguished boundary of the polydisc
$P(a,r)$, and for $t\in[0,2\pi]^n$ let $w(t)=(a_1+r_1e^{it_1},\dots,a_n+r_ne^{it_n})$. Let $f\colon T\to E$ be a function such that
$t\mapsto f(w(t))$ is integrable on $[0,2\pi]^n$. The *integral* of $f$ over the torus $T$ is

$$
\int_Tf(w)\,dw=\int_{[0,2\pi]^n}f(w(t))\,\prod_{j=1}^n\bigl(ir_je^{it_j}\bigr)\,dt .
$$
:::

:::{prf:proposition} Rules for integrals over tori
:label: prop-rules-for-torus-integrals

Let $T$ and $f$ be as in {prf:ref}`def-torus-integral`.

1. The integral over $T$ is linear in $f$. If $\|f(w)\|\leq C$ for all $w\in T$, then $\big\|\int_Tf(w)\,dw\big\|\leq(2\pi)^nr_1\cdots r_n\,C$.
1. Let $f$ be continuous, let $n\geq2$ and $1\leq j\leq n$, and let $T_j\subseteq\mathbb{C}^{n-1}$ be the torus of the points $w'$ that arise from
   the points of $T$ when the $j$-th coordinate is left out. Then

   $$
   \int_Tf(w)\,dw=\oint_{|w_j-a_j|=r_j}\Big(\int_{T_j}f(w)\,dw'\Big)\,dw_j .
   $$

   So $\int_Tf(w)\,dw$ is the iterated integral of $f$ over the $n$ circles, in every order.
:::

:::{prf:proof}
(1) The product in {prf:ref}`def-torus-integral` has the absolute value $r_1\cdots r_n$, and the measure of $[0,2\pi]^n$ is $(2\pi)^n$. (2) This is
Fubini's theorem ({prf:ref}`thm-bochner-fubini`) on $[0,2\pi]\times[0,2\pi]^{n-1}$. The last claim follows by induction on $n$.
:::

:::{prf:theorem} Cauchy's formula on a polydisc
:label: thm-cauchy-formula-polydisc

Let $P=P(a,r)$ be a polydisc in $\mathbb{C}^n$, and let $f\colon\overline P\to\mathbb{C}$ be a continuous function that is holomorphic in each variable on
$P$. Then for every $z\in P$
$$
f(z)=\frac1{(2\pi i)^n}\oint_{|w_1-a_1|=r_1}\!\cdots\oint_{|w_n-a_n|=r_n}\frac{f(w_1,\dots,w_n)}{(w_1-z_1)\cdots(w_n-z_n)}\,dw_n\cdots dw_1.
$$
The order of the integrations does not matter.
:::

:::{prf:proof}
Let $D_k$ be the open disc with centre $a_k$ and radius $r_k$. We first show that for all $j$ and all $z_k\in\overline D_k$ with $k\ne j$ the function
$g(\zeta)=f(z_1,\dots,\zeta,\dots,z_n)$ of $\zeta\in\overline D_j$ is holomorphic on $D_j$. This is the hypothesis if $z_k\in D_k$ for all $k\ne j$. In
general let $z_k^{(l)}\in D_k$ be points that converge to $z_k$ as $l\to\infty$. Since $f$ is uniformly continuous on the compact set $\overline P$
({prf:ref}`thm-heine-cantor`), the functions $\zeta\mapsto f(z_1^{(l)},\dots,\zeta,\dots,z_n^{(l)})$ converge to $g$ uniformly on $D_j$, and $g$ is
holomorphic on $D_j$ by {prf:ref}`thm-weierstrass-convergence`. It is also continuous on $\overline D_j$.

By Cauchy's integral formula in the first variable ({prf:ref}`thm-cauchy-integral-formula`),
$$
f(z)=\frac1{2\pi i}\oint_{|w_1-a_1|=r_1}\frac{f(w_1,z_2,\dots,z_n)}{w_1-z_1}\,dw_1.
$$
For each $w_1$ on the circle we apply the formula to the function that sends $\zeta$ to $f(w_1,\zeta,z_3,\dots,z_n)$, and so on. After $n$ steps the formula of the theorem is
obtained. The function under the integral is continuous on the torus $T$ of {prf:ref}`def-torus-integral`, and by
{prf:ref}`prop-rules-for-torus-integrals`(2) the iterated integral is the integral over $T$. So the order of the integrations does not matter.
:::

:::{prf:lemma} Power series in several variables
:label: lem-power-series-several-variables

Let $a\in\mathbb{C}^n$ and $r\in(0,\infty)^n$, and let $c_\alpha\in\mathbb{C}$ be numbers, for all multi-indices $\alpha$, such that for every
$s\in(0,\infty)^n$ with $s_j<r_j$ for all $j$ the numbers $|c_\alpha|s^\alpha$ are bounded.

1. The series $g(z)=\sum_\alpha c_\alpha(z-a)^\alpha$ converges for $z\in P(a,r)$, and it converges uniformly on $\overline P(a,s)$ if $s_j<r_j$ for all $j$.
1. The function $g$ is holomorphic on $P(a,r)$. All its partial derivatives $\partial^\beta g$ exist and are holomorphic on $P(a,r)$. They do not depend on
   the order of the differentiations, and they are obtained by differentiating the series term by term. In particular $c_\alpha=\partial^\alpha g(a)/\alpha!$.
:::

:::{prf:proof}
(1) Let $s_j<\sigma_j<r_j$ and $|c_\alpha|\sigma^\alpha\le M$ for all $\alpha$. For $z\in\overline P(a,s)$ we have
$|c_\alpha(z-a)^\alpha|\le M\prod_j(s_j/\sigma_j)^{\alpha_j}$, and the sum of these bounds over all $\alpha$ is $M\prod_j(1-s_j/\sigma_j)^{-1}$, a product of geometric
series. So the series converges uniformly on $\overline P(a,s)$, and its sum is continuous there.

(2) Fix $j$. The termwise derivative of the series with respect to $z_j$ is $\sum_\beta c'_\beta(z-a)^\beta$ with $c'_\beta=(\beta_j+1)c_{\beta+e_j}$, where $e_j$
also denotes the multi-index with $1$ at the place $j$ and $0$ elsewhere. If $s_j<\sigma_j<r_j$ and $M$ are as in (1), then
$$
|c'_\beta|s^\beta\le(\beta_j+1)\frac M{\sigma_j}\prod_k\Bigl(\frac{s_k}{\sigma_k}\Bigr)^{\beta_k},
$$
which is bounded. So by (1) this series converges uniformly on the polydiscs $\overline P(a,s)$, and its sum $g_j$ is continuous on $P(a,r)$. When the other
variables are fixed, $g$ is a locally uniform limit of finite partial sums, which are polynomials in $z_j$ and so holomorphic ({prf:ref}`prop-holomorphic-several-variables-rules`(4)). By
{prf:ref}`thm-weierstrass-convergence` the function $g$ is holomorphic in $z_j$, and its derivative is the limit of the derivatives of the partial sums. So
$\partial_jg=g_j$.

Hence $g$ has the continuous partial derivatives $t\mapsto t\,\partial_jg(z)$ with respect to the variables $z_j\in\mathbb{C}$. By {prf:ref}`thm-partial-derivatives`
it is differentiable, with the derivative $h\mapsto\sum_j\partial_jg(z)h_j$, which is complex linear. So $g$ is holomorphic. The functions $\partial_jg$ are again sums of series as in
the lemma, so the same argument applies to them, and the statements on $\partial^\beta g$ follow by induction. Termwise differentiation does not depend on the
order, and at the point $a$ only the term with $\beta=\alpha$ of the series for $\partial^\alpha g$ is not zero. Its value is $\alpha!\,c_\alpha$.
:::

:::{prf:theorem} Power series on a polydisc
:label: thm-power-series-polydisc

Let $P=P(a,r)$ be a polydisc in $\mathbb{C}^n$, and let $f\colon\overline P\to\mathbb{C}$ be a continuous function that is holomorphic in each variable on
$P$. For a multi-index $\alpha$ let
$$
\begin{aligned}
&c_\alpha=\frac1{(2\pi i)^n}\\
&\quad\cdot\oint_{|w_1-a_1|=r_1}\!\cdots\oint_{|w_n-a_n|=r_n}\frac{f(w)}{(w_1-a_1)^{\alpha_1+1}\cdots(w_n-a_n)^{\alpha_n+1}}\,dw_n\cdots dw_1.
\end{aligned}
$$
Then $f$ is holomorphic on $P$, all its partial derivatives exist on $P$, $c_\alpha=\partial^\alpha f(a)/\alpha!$, and
$$
f(z)=\sum_\alpha c_\alpha(z-a)^\alpha\qquad\text{for }z\in P.
$$
If $|f|\le M$ on the distinguished boundary of $P$, then $|c_\alpha|\le M/r^\alpha$.
:::

:::{prf:proof}
In the formula for $c_\alpha$ the absolute value of the integrand is at most $M/(r^\alpha r_1\cdots r_n)$, and the product of the lengths of the circles is
$(2\pi)^nr_1\cdots r_n$. This gives the last statement. Let $z\in P$. For $w$ in the distinguished boundary
$$
\frac1{(w_1-z_1)\cdots(w_n-z_n)}=\sum_\alpha\frac{(z-a)^\alpha}{(w_1-a_1)^{\alpha_1+1}\cdots(w_n-a_n)^{\alpha_n+1}},
$$
as a product of geometric series, and the convergence is uniform in $w$, because $|z_j-a_j|/|w_j-a_j|=|z_j-a_j|/r_j<1$. We insert this in
Cauchy's formula ({prf:ref}`thm-cauchy-formula-polydisc`) and integrate term by term. So $f(z)=\sum_\alpha c_\alpha(z-a)^\alpha$ for $z\in P$. By the bound for
$|c_\alpha|$ the numbers $|c_\alpha|s^\alpha$ are bounded if $s_j<r_j$ for all $j$. The other statements follow from {prf:ref}`lem-power-series-several-variables`.
:::

:::{prf:theorem} Osgood's lemma and equivalent definitions
:label: thm-osgood-lemma

Let $\Omega\subseteq\mathbb{C}^n$ be open. The following conditions on a function $f\colon\Omega\to\mathbb{C}$ are equivalent.

- (a) The function $f$ is holomorphic.
- (b) The function $f$ is continuous and holomorphic in each variable.
- (c) The function $f$ is analytic: every $a\in\Omega$ is the centre of a polydisc $P(a,r)\subseteq\Omega$ on which $f$ is the sum of a convergent
  power series $\sum_\alpha c_\alpha(z-a)^\alpha$.
- (d) The function $f$ is differentiable as a function of $2n$ real variables, and it satisfies the Cauchy–Riemann equations
  $$
  \frac{\partial f}{\partial y_j}=i\,\frac{\partial f}{\partial x_j}\qquad(j=1,\dots,n).
  $$
:::

:::{prf:proof}
(a)$\Rightarrow$(b) is {prf:ref}`prop-holomorphic-several-variables-rules`(2). (b)$\Rightarrow$(c) follows from
{prf:ref}`thm-power-series-polydisc`, applied to a polydisc with $\overline P(a,r)\subseteq\Omega$.

(c)$\Rightarrow$(a) Let $s_j<r_j$ for all $j$. The series converges at the point $a+s$, so its terms $c_\alpha s^\alpha$ are bounded, and $f$ is holomorphic on $P(a,r)$ by
{prf:ref}`lem-power-series-several-variables`.

(a)$\Leftrightarrow$(d) Both conditions require that $f$ is differentiable as a function of $2n$ real variables. By {prf:ref}`prop-frechet-derivative-basic`(1) its derivative
$L=Df(a)$ at a point $a$ satisfies $\frac{\partial f}{\partial x_j}(a)=L(e_j)$ and $\frac{\partial f}{\partial y_j}(a)=L(ie_j)$. So the equations in (d) say that $L(ie_j)=iL(e_j)$ for all $j$. As
$L$ is real linear and the vectors $e_j$ and $ie_j$ span $\mathbb{C}^n$ over $\mathbb{R}$, this holds if and only if $L$ is complex linear.
:::

In terms of the operators
$$
\frac{\partial}{\partial\overline z_j}=\frac12\Bigl(\frac{\partial}{\partial x_j}+i\,\frac{\partial}{\partial y_j}\Bigr)
$$
the Cauchy–Riemann equations are $\partial f/\partial\overline z_j=0$ for $j=1,\dots,n$. By the next theorem a holomorphic function is infinitely differentiable as a
function of $2n$ real variables, since $\partial f/\partial x_j=\partial_jf$ and $\partial f/\partial y_j=i\,\partial_jf$.

:::{prf:theorem} Partial derivatives and Cauchy's inequalities
:label: thm-cauchy-inequalities-polydisc

Let $\Omega\subseteq\mathbb{C}^n$ be open, and let $f\colon\Omega\to\mathbb{C}$ be holomorphic.

1. All partial derivatives $\partial^\alpha f$ exist, they are holomorphic, and they do not depend on the order of the differentiations.
1. If $P(a,r)\subseteq\Omega$, then the Taylor series of $f$ at $a$ converges to $f$ on this polydisc:
   $$
   f(z)=\sum_\alpha\frac{\partial^\alpha f(a)}{\alpha!}(z-a)^\alpha\qquad\text{for }z\in P(a,r).
   $$
1. (Cauchy's inequalities) If $P(a,r)\subseteq\Omega$ and $|f|\le M$ on $P(a,r)$, then $|\partial^\alpha f(a)|\le\alpha!\,M/r^\alpha$ for every
   multi-index $\alpha$.
:::

:::{prf:proof}
A holomorphic function is continuous and holomorphic in each variable ({prf:ref}`prop-holomorphic-several-variables-rules`(2)). Let $P(a,r)\subseteq\Omega$, and let $s_j<r_j$ for all
$j$. By {prf:ref}`thm-power-series-polydisc`, applied to the polydisc $P(a,s)$, the function $f$ has all partial derivatives at $a$, its Taylor series converges to $f$ on $P(a,s)$, and
$|\partial^\alpha f(a)|\le\alpha!\,M/s^\alpha$ in the situation of (3). As $s$ is arbitrary, (2) and (3) follow. By {prf:ref}`lem-power-series-several-variables`(2) the partial derivatives
of $f$ are holomorphic near $a$ and do not depend on the order.
:::

:::{prf:theorem} Locally uniform limits
:label: thm-limits-holomorphic-several-variables

Let $\Omega\subseteq\mathbb{C}^n$ be open, and let $f_1,f_2,\dots\colon\Omega\to\mathbb{C}$ be holomorphic functions that converge uniformly on every compact subset of $\Omega$ to
a function $f$. Then $f$ is holomorphic, and for every multi-index $\alpha$ the functions $\partial^\alpha f_k$ converge to $\partial^\alpha f$ uniformly on every compact subset of $\Omega$.
:::

:::{prf:proof}
The function $f$ is continuous, and by {prf:ref}`thm-weierstrass-convergence` it is holomorphic in each variable. So it is holomorphic by {prf:ref}`thm-osgood-lemma`. Let $K\subseteq\Omega$ be
compact and not empty. There is $s>0$ such that the compact set $K_s=\{z:|z-a|\le s\text{ for some }a\in K\}$ is contained in $\Omega$. Cauchy's inequalities
({prf:ref}`thm-cauchy-inequalities-polydisc`(3)) on the polydiscs $P(a,s)$ with $a\in K$ give
$$
\sup_K|\partial^\alpha f_k-\partial^\alpha f|\le\frac{\alpha!}{s^{|\alpha|}}\sup_{K_s}|f_k-f|,
$$
and the right-hand side tends to $0$ as $k\to\infty$.
:::

:::{prf:theorem} Montel's theorem
:label: thm-montel-several-variables

Let $\Omega\subseteq\mathbb{C}^n$ be open, and let $f_1,f_2,\dots\colon\Omega\to\mathbb{C}$ be holomorphic functions such that $\sup_k\sup_K|f_k|<\infty$ for every compact set
$K\subseteq\Omega$. Then a subsequence converges uniformly on every compact subset of $\Omega$ to a holomorphic function.
:::

:::{prf:proof}
Let $a\in\Omega$, let $s>0$ be such that $\overline P(a,2s)\subseteq\Omega$, and let $|f_k|\le M$ on $\overline P(a,2s)$ for all $k$. For $z\in P(a,s)$ the polydisc $P(z,s)$ is contained in
$P(a,2s)$, so $|\partial_jf_k(z)|\le M/s$ by Cauchy's inequalities, and the norm of the derivative $h\mapsto\sum_j\partial_jf_k(z)h_j$ is at most $nM/s$. The polydisc $P(a,s)$ is convex, so
$|f_k(z)-f_k(w)|\le(nM/s)|z-w|$ for $z,w\in P(a,s)$ by the mean value inequality ({prf:ref}`thm-mean-value-inequality-normed`(3)). Hence the sequence is equicontinuous. The space $\Omega$ is locally compact and
$\sigma$-compact, and the sequence $(f_k(z))_k$ is bounded for every $z\in\Omega$. By {prf:ref}`cor-arzela-ascoli-sequences`(1) a subsequence converges uniformly on every compact subset of
$\Omega$, and the limit is holomorphic by {prf:ref}`thm-limits-holomorphic-several-variables`.
:::

(sec-identity-maximum-several-variables)=
## Identity theorem and maximum modulus principle

:::{prf:theorem} Identity theorem in several variables
:label: thm-identity-theorem-several-variables

Let $\Omega\subseteq\mathbb{C}^n$ be open, connected, and not empty, and let $f\colon\Omega\to\mathbb{C}$ be holomorphic. The following are equivalent:

- (a) $f=0$ on $\Omega$;
- (b) $f=0$ on a nonempty open subset of $\Omega$;
- (c) there is a point $a\in\Omega$ with $\partial^\alpha f(a)=0$ for every multi-index $\alpha$.

So two holomorphic functions on $\Omega$ that agree on a nonempty open subset are equal.
:::

:::{prf:proof}
Clearly (a) implies (b), and (b) implies (c). Assume (c), and let $E$ be the set of all $a\in\Omega$ with $\partial^\alpha f(a)=0$ for every
$\alpha$. It is closed in $\Omega$, because the functions $\partial^\alpha f$ are continuous ({prf:ref}`thm-cauchy-inequalities-polydisc`(1)). If $a\in E$ and $P(a,r)\subseteq\Omega$, then $f=0$ on $P(a,r)$ by
{prf:ref}`thm-cauchy-inequalities-polydisc`(2), so $P(a,r)\subseteq E$. So $E$ is open and closed and not empty. Since $\Omega$ is connected, $E=\Omega$. The last statement follows, because the difference of two holomorphic functions is holomorphic ({prf:ref}`prop-holomorphic-several-variables-rules`(4)).
:::

For $n\ge2$ it is not enough that the zeros of $f$ have an accumulation point in $\Omega$: the function $z_1$ vanishes on the hyperplane $z_1=0$.

:::{prf:theorem} Maximum modulus principle in several variables
:label: thm-maximum-modulus-several-variables

Let $\Omega\subseteq\mathbb{C}^n$ be open and not empty.

1. Let $\Omega$ be connected, and let $f\colon\Omega\to\mathbb{C}$ be holomorphic. If there is a point $c\in\Omega$ such that $|f(z)|\le|f(c)|$ for all $z$ in a neighbourhood of
   $c$, then $f$ is constant.
1. Let $\Omega$ be bounded, and let $f\colon\overline\Omega\to\mathbb{C}$ be a continuous function that is holomorphic on $\Omega$. Then there is a point $c$ in the boundary of $\Omega$ with
   $|f(z)|\le|f(c)|$ for all $z\in\overline\Omega$.
:::

:::{prf:proof}
(1) Let the inequality hold on the polydisc $P(c,s)\subseteq\Omega$, and let $b\in P(c,s)$. The function $g(\zeta)=f(c+\zeta(b-c))$ is holomorphic on an open disc with centre $0$ and a radius
larger than $1$, on which $|g|\le|g(0)|$ ({prf:ref}`prop-holomorphic-several-variables-rules`(3)). By {prf:ref}`thm-maximum-modulus`(3) it is constant, so $f(b)=g(1)=g(0)=f(c)$. So the
function $f-f(c)$ vanishes on $P(c,s)$, and it is zero by {prf:ref}`thm-identity-theorem-several-variables`.

(2) The continuous function $|f|$ has a maximum on the compact set $\overline\Omega$, at a point $c$. If $c\in\Omega$, let $\Omega'$ be the connected component of $\Omega$ that contains $c$. It is
open, and $f$ is constant on $\Omega'$ by (1), and so on its closure. Since $\Omega'$ is bounded and not empty, it is not closed in the connected space $\mathbb{C}^n$, so it has a boundary point $c'$. The point $c'$ is
not in $\Omega$, since otherwise the component of $\Omega$ that contains $c'$ is an open set that meets $\Omega'$, hence is equal to $\Omega'$, and $c'\in\Omega'$. So $c'\in\overline\Omega\setminus\Omega$, and
$|f(c')|=|f(c)|$ is the maximum.
:::

:::{prf:corollary} Open mapping theorem and Liouville's theorem
:label: cor-open-mapping-liouville-several-variables

The following statements hold.

1. Let $\Omega\subseteq\mathbb{C}^n$ be open and connected, and let $f\colon\Omega\to\mathbb{C}$ be holomorphic and not constant. Then $f(V)$ is open in $\mathbb{C}$ for every open set $V\subseteq\Omega$.
1. Every bounded holomorphic function $f\colon\mathbb{C}^n\to\mathbb{C}$ is constant.
:::

:::{prf:proof}
(1) Let $c\in V$ and $P(c,s)\subseteq V$. By {prf:ref}`thm-identity-theorem-several-variables` the function $f$ is not constant on $P(c,s)$, so there is $b\in P(c,s)$ with $f(b)\ne f(c)$. The function
$g(\zeta)=f(c+\zeta(b-c))$ is holomorphic on the connected open set $\{\zeta:c+\zeta(b-c)\in P(c,s)\}$, which contains $0$ and $1$, and it is not constant. By
{prf:ref}`thm-open-mapping-holomorphic` its image is an open subset of $f(V)$ that contains $f(c)$.

(2) For $a,b\in\mathbb{C}^n$ the function $\zeta\mapsto f(a+\zeta(b-a))$ is a bounded entire function. It is constant by {prf:ref}`thm-liouville`, so $f(a)=f(b)$.
:::

(sec-separate-holomorphy)=
## Functions holomorphic in each variable

Osgood's lemma assumes that the function is continuous. The next theorem shows that this follows from the holomorphy in each variable. There is no such result
for real variables: the function on $\mathbb{R}^2$ with the value $xy/(x^2+y^2)$ for $(x,y)\ne(0,0)$ and the value $0$ at the origin is real analytic in each variable when the other one is fixed, but it
is not continuous at the origin.

:::{prf:lemma} Locally bounded functions
:label: lem-bounded-separate-holomorphy

Let $\Omega\subseteq\mathbb{C}^n$ be open, and let $f\colon\Omega\to\mathbb{C}$ be a function that is holomorphic in each variable and bounded in a neighbourhood of every point of $\Omega$. Then $f$ is
holomorphic.
:::

:::{prf:proof}
Let $a\in\Omega$, and let $|f|\le M$ on a polydisc $P(a,2s)\subseteq\Omega$. By Cauchy's estimates in one variable ({prf:ref}`thm-cauchy-estimates`) on discs with radii less than $s$ we have
$|\partial_jf|\le M/s$ on $P(a,s)$ for every $j$. So a change of the $j$th coordinate alone from $w_j$ to $z_j$, within $P(a,s)$, changes the value of $f$ by at most $(M/s)|z_j-w_j|$, by the mean value
inequality on the segment from $w_j$ to $z_j$ ({prf:ref}`thm-mean-value-inequality`). We change the coordinates one after the other and get
$$
|f(z)-f(w)|\le\frac Ms\sum_{j=1}^n|z_j-w_j|\qquad\text{for }z,w\in P(a,s).
$$
So $f$ is continuous, and it is holomorphic by {prf:ref}`thm-osgood-lemma`.
:::

:::{prf:lemma} Hartogs's lemma for bounded sequences
:label: lem-hartogs-subharmonic

Let $R>0$, let $c\le C$ be real numbers, and let $u_1,u_2,\dots$ be continuous subharmonic functions on the disc $\{\zeta\in\mathbb{C}:|\zeta|<R\}$ with $c\le u_k\le C$. If $u_k(\zeta)\to c$ as
$k\to\infty$ for every $\zeta$, then for every $s\in(0,R)$ the convergence is uniform on $\{\zeta:|\zeta|\le s\}$.
:::

:::{prf:proof}
Let $0<\varrho<R-s$, let $D$ be the disc with centre $0$ and radius $R$, and let $\lambda$ be the Lebesgue measure on $\mathbb{C}$. By {prf:ref}`prop-subharmonic-characterisations` the value of a
subharmonic function at the centre of a closed disc in $D$ is at most its mean over the disc. So for $|\zeta|\le s$
$$
0\le u_k(\zeta)-c\le\frac1{\pi\varrho^2}\int_{\{\eta:|\eta-\zeta|<\varrho\}}(u_k-c)\,d\lambda\le\frac1{\pi\varrho^2}\int_D(u_k-c)\,d\lambda.
$$
The last integral does not depend on $\zeta$, and it tends to $0$ by dominated convergence ({prf:ref}`thm-dominated-convergence`).
:::

:::{prf:theorem} Hartogs's theorem on separate holomorphy
:label: thm-hartogs-separate-holomorphy

Let $\Omega\subseteq\mathbb{C}^n$ be open. Every function $f\colon\Omega\to\mathbb{C}$ that is holomorphic in each variable is holomorphic.
:::

:::{prf:proof}
We use induction on $n$. For $n=1$ there is nothing to prove. Let $n\ge2$, and assume the theorem for functions of $n-1$ variables. We write $z=(z',z_n)$ with $z'\in\mathbb{C}^{n-1}$.

*Step 1. Let $a\in\Omega$ and $R>0$ with $\overline P(a,2R)\subseteq\Omega$. There are a point $b'\in P(a',R)$ and a number $\varrho\in(0,R)$ such that $f$ is bounded on the set of the points $(z',z_n)$ with
$|z'-b'|<\varrho$ and $|z_n-a_n|<R$.* For $M=1,2,\dots$ let $E_M$ be the set of the points $z'$ in the closed polydisc $\overline P(a',R/2)$ with $|f(z',z_n)|\le M$ for all $z_n$ with $|z_n-a_n|\le R$. For fixed
$z_n$ the function $z'\mapsto f(z',z_n)$ is holomorphic by the induction hypothesis, hence continuous. So $E_M$ is closed. For fixed $z'$ the function $z_n\mapsto f(z',z_n)$ is continuous, hence bounded on the
compact disc. So the sets $E_M$ cover $\overline P(a',R/2)$. This polydisc is a complete metric space, so by the Baire category theorem ({prf:ref}`thm-baire-category`) some set $E_M$ has a nonempty interior in it, and hence
contains a polydisc $P(b',\varrho)$ with $b'\in P(a',R)$ and $\varrho<R$.

*Step 2.* With $b=(b',a_n)$ let $Q=P(b,R)$. Then $a\in Q\subseteq P(a,2R)\subseteq\Omega$. We show that $f$ is holomorphic on $Q$. We may assume that $b=0$. Let
$Q_0=\{z:|z'|<\varrho,\ |z_n|<R\}$, and let $|f|\le M$ on $Q_0$ with $M\ge1$. By {prf:ref}`lem-bounded-separate-holomorphy` the function $f$ is holomorphic on $Q_0$. For a multi-index $\alpha$ with $n-1$ places let
$a_\alpha(z_n)=\partial^{(\alpha,0)}f(0,z_n)/\alpha!$. This is a holomorphic function of $z_n$ on $\{|z_n|<R\}$, because the partial derivatives of $f$ are holomorphic on $Q_0$
({prf:ref}`thm-cauchy-inequalities-polydisc`(1)). For fixed $z_n$ the function $z'\mapsto f(z',z_n)$ is holomorphic on $P(0,R)\subseteq\mathbb{C}^{n-1}$ by the induction hypothesis, so
$$
f(z',z_n)=\sum_\alpha a_\alpha(z_n)\,z'^\alpha\qquad\text{for }|z'|<R,\ |z_n|<R.
$$

Let $0<t<R$. The function $f(\,\cdot\,,z_n)$ is bounded on $P(0,t')$ for $t<t'<R$, so Cauchy's inequalities show that $|a_\alpha(z_n)|\,t^{|\alpha|}\to0$ as $|\alpha|\to\infty$, for every fixed $z_n$ with $|z_n|<R$. On the
other hand, Cauchy's inequalities on $Q_0$ give $|a_\alpha(z_n)|\,\varrho^{|\alpha|}\le M$ for all $z_n$ with $|z_n|<R$. Put $c=\log(1/t)$, and for $|\alpha|\ge1$ let
$$
u_\alpha(z_n)=\max\Bigl(c,\ \frac1{|\alpha|}\log|a_\alpha(z_n)|\Bigr),
$$
where the logarithm of $0$ is $-\infty$. Then $c\le u_\alpha\le C$ with $C=\max(c,\log M+\log(1/\varrho))$, and for every fixed $z_n$ we have $u_\alpha(z_n)=c$ for all but finitely many $\alpha$.

The function $u_\alpha$ is continuous, and we show that it is subharmonic. At a point $\zeta$ with $u_\alpha(\zeta)=c$ the value of $u_\alpha$ is at most the mean of $u_\alpha$ over every closed disc with centre $\zeta$. At a point $\zeta$ with
$u_\alpha(\zeta)>c$ we have $a_\alpha\ne0$ near $\zeta$, the function $\frac1{|\alpha|}\log|a_\alpha|$ is harmonic near $\zeta$ ({prf:ref}`prop-harmonic-real-part`(1)), and its value at $\zeta$ is its
mean over small discs with centre $\zeta$ ({prf:ref}`thm-mean-value-property`(2)). This is at most the mean of $u_\alpha$. So the condition of {prf:ref}`def-subharmonic-function` holds.

Let $0<\tau<t$ and $0<s<R$. We enumerate the multi-indices and apply {prf:ref}`lem-hartogs-subharmonic`. For all but finitely many $\alpha$ we get $u_\alpha(z_n)\le\log(1/\tau)$, that is, $|a_\alpha(z_n)|\,\tau^{|\alpha|}\le1$, for all $z_n$ with
$|z_n|\le s$. So for $0<\sigma<\tau$ the terms $a_\alpha(z_n)z'^\alpha$ with $|z'|\le\sigma$ and $|z_n|\le s$ are bounded by $(\sigma/\tau)^{|\alpha|}$, up to finitely many $\alpha$. The sum of these bounds over all $\alpha$ is
$(1-\sigma/\tau)^{-(n-1)}$. Hence the series for $f$ converges uniformly on this set. Its terms are holomorphic functions of $z$, so $f$ is holomorphic for $|z'|<\sigma$ and $|z_n|<s$ by
{prf:ref}`thm-limits-holomorphic-several-variables`. As $t$, $\tau$, $\sigma$, and $s$ can be chosen arbitrarily close to $R$, the function $f$ is holomorphic on $Q$.

So $f$ is holomorphic in a neighbourhood of every point $a\in\Omega$.
:::

(sec-hartogs-extension)=
## Hartogs's extension theorem

In one variable the function $1/z$ on $\mathbb{C}\setminus\{0\}$ has no holomorphic extension to $\mathbb{C}$. For $n\ge2$ a compact set with a connected complement is never an obstacle to an extension. The reason is that the
Cauchy–Riemann equations with a right-hand side of compact support have a solution of compact support.

:::{prf:lemma} Solutions with compact support
:label: lem-dbar-compact-support

Let $n\ge2$, and let $g_1,\dots,g_n\colon\mathbb{C}^n\to\mathbb{C}$ be infinitely differentiable functions with compact support such that $\partial g_j/\partial\overline z_k=\partial g_k/\partial\overline z_j$ for
all $j$ and $k$. Then there is an infinitely differentiable function $u\colon\mathbb{C}^n\to\mathbb{C}$ with compact support such that $\partial u/\partial\overline z_j=g_j$ for all $j$.
:::

:::{prf:proof}
We write $z=(z_1,z')$, and $\lambda$ for the Lebesgue measure on $\mathbb{C}$. Let
$$
u(z)=\frac1\pi\int_{\mathbb{C}}\frac{g_1(z_1-\zeta,z')}\zeta\,d\lambda(\zeta).
$$
In polar coordinates ({prf:ref}`ex-polar-coordinates`) $\int_{\{|\zeta|<\varrho\}}|\zeta|^{-1}\,d\lambda=2\pi\varrho$, so $1/|\zeta|$ is integrable on bounded sets. Let $R>0$ be such that $g_1(z)=0$ for $|z|>R$. For $|z|<N$ the integrand and its partial derivatives with respect
to the real coordinates of $z$ are $0$ if $|\zeta|>N+R$, and otherwise they are bounded by a constant times $|\zeta|^{-1}$, where the constant depends only on the order of the derivative. So we can differentiate under the integral sign as often as
we like ({prf:ref}`thm-integrals-with-parameter`), and $u$ is infinitely differentiable ({prf:ref}`thm-partial-derivatives`).

Let $g$ be one of the functions $g_1,\dots,g_n$. We show that
$$
\frac1\pi\int_{\mathbb{C}}\frac1\zeta\,\frac{\partial g}{\partial\overline z_1}(z_1-\zeta,z')\,d\lambda(\zeta)=g(z).
$$
Let $F(\zeta)=g(z_1-\zeta,z')$, which has compact support. Then $\frac{\partial g}{\partial\overline z_1}(z_1-\zeta,z')=-\frac{\partial F}{\partial\overline\zeta}(\zeta)$. For $\zeta=\varrho e^{i\theta}$ the chain rule gives
$$
\frac{\partial F}{\partial\overline\zeta}=\frac{e^{i\theta}}2\Bigl(\frac{\partial F}{\partial\varrho}+\frac i\varrho\,\frac{\partial F}{\partial\theta}\Bigr),
\qquad\text{so}\qquad
\frac1\zeta\,\frac{\partial F}{\partial\overline\zeta}\,\varrho=\frac12\Bigl(\frac{\partial F}{\partial\varrho}+\frac i\varrho\,\frac{\partial F}{\partial\theta}\Bigr).
$$
For fixed $\varrho>0$ the integral of $\partial F/\partial\theta$ over $[0,2\pi]$ is $0$. So by Fubini's theorem ({prf:ref}`thm-fubini`) for $\varepsilon>0$
$$
\int_{\{|\zeta|>\varepsilon\}}\frac1\zeta\,\frac{\partial F}{\partial\overline\zeta}\,d\lambda(\zeta)=\frac12\int_0^{2\pi}\int_\varepsilon^\infty\frac{\partial F}{\partial\varrho}(\varrho e^{i\theta})\,d\varrho\,d\theta
=-\frac12\int_0^{2\pi}F(\varepsilon e^{i\theta})\,d\theta,
$$
and this tends to $-\pi F(0)=-\pi g(z)$ as $\varepsilon\to0$. The left-hand side tends to the integral over $\mathbb{C}$, because $1/|\zeta|$ is integrable on bounded sets ({prf:ref}`thm-dominated-convergence`). The claim follows.

For $g=g_1$ the claim says that $\partial u/\partial\overline z_1=g_1$. For $k\ge2$ we differentiate under the integral sign, and use $\partial g_1/\partial\overline z_k=\partial g_k/\partial\overline z_1$ and the claim for $g=g_k$:
$$
\frac{\partial u}{\partial\overline z_k}(z)=\frac1\pi\int_{\mathbb{C}}\frac1\zeta\,\frac{\partial g_k}{\partial\overline z_1}(z_1-\zeta,z')\,d\lambda(\zeta)=g_k(z).
$$

It remains to show that $u$ has compact support. Let $\varrho>0$ be such that $g_1,\dots,g_n$ vanish on the open set $V=\{z:|z|>\varrho\}$. Then $u$ satisfies the Cauchy–Riemann equations on $V$, so it is holomorphic there
({prf:ref}`thm-osgood-lemma`). The set $V_2=\{z:|z_2|>\varrho\}$ is connected, as a product of connected sets, and $u=0$ on $V_2$, because $g_1(z_1-\zeta,z')=0$ for all $\zeta$ if $|z_2|>\varrho$. The set $V$ is connected too: if
$z\in V$ and $|z_j|>\varrho$ with $j\ne2$, then the segment along which only the second coordinate changes, from $z_2$ to $\varrho+1$, joins $z$ to a point of $V_2$ in $V$. So $u=0$ on $V$ by the identity theorem
({prf:ref}`thm-identity-theorem-several-variables`).
:::

:::{prf:theorem} Hartogs's extension theorem
:label: thm-hartogs-extension

Let $n\ge2$, let $\Omega\subseteq\mathbb{C}^n$ be open, and let $K\subseteq\Omega$ be a compact set such that $\Omega\setminus K$ is connected. Every holomorphic function $f\colon\Omega\setminus K\to\mathbb{C}$ is the restriction of
exactly one holomorphic function $\Omega\to\mathbb{C}$.
:::

:::{prf:proof}
We may assume that $K$ is not empty.

*Uniqueness.* Let $\Omega'$ be a connected component of $\Omega$. It is not contained in $K$: otherwise $\Omega'$, which is closed in $\Omega$, is closed in $K$, so it is a nonempty subset of $\mathbb{C}^n$ that is compact and open, but
$\mathbb{C}^n$ is connected and not compact. So $\Omega'\setminus K$ is a nonempty open set, and two holomorphic functions on $\Omega$ that agree on $\Omega\setminus K$ agree on $\Omega'$ by
{prf:ref}`thm-identity-theorem-several-variables`.

*Existence.* There is an infinitely differentiable function $\varphi\colon\mathbb{C}^n\to[0,1]$ whose support $S$ is a compact subset of $\Omega$ and that is $1$ on a neighbourhood of $K$. Such a function is
the convolution $\varrho_\varepsilon*1_E$ of {prf:ref}`lem-mollification`, where $E$ is the set of the points with distance at most $2\varepsilon$ from $K$, and $\varepsilon>0$ is so small that the points with distance at most $3\varepsilon$ from $K$ form a subset of $\Omega$. The function $f_0=(1-\varphi)f$, with the value $0$
on $K$, is infinitely differentiable on $\Omega$, since a holomorphic function has holomorphic partial derivatives of all orders ({prf:ref}`thm-cauchy-inequalities-polydisc`(1)). The functions
$g_j=\partial f_0/\partial\overline z_j$ on $\Omega$ vanish outside $S$, because $f_0=f$ is holomorphic there. We extend them by $0$ to infinitely differentiable functions on $\mathbb{C}^n$ with compact support. They satisfy $\partial g_j/\partial\overline z_k=\partial g_k/\partial\overline z_j$, by the symmetry
of the second derivatives ({prf:ref}`thm-symmetric-second-derivative`). Let $u$ be the function that {prf:ref}`lem-dbar-compact-support` gives, and let $F=f_0-u$ on $\Omega$. Then
$\partial F/\partial\overline z_j=0$ for all $j$, so $F$ is holomorphic on $\Omega$ ({prf:ref}`thm-osgood-lemma`).

We show that $F=f$ on $\Omega\setminus K$. The function $u$ is holomorphic on the open set $\mathbb{C}^n\setminus S$, because $g_1,\dots,g_n$ vanish there. Let $V$ be the connected component of $\mathbb{C}^n\setminus S$ that contains the points $z$ with large $|z|$;
these points form a connected set. As $u$ has compact support, $u=0$ on $V$ by the identity theorem. The set $V$ is open, and it is not $\mathbb{C}^n$, because $S\ne\varnothing$. So it has a boundary point $p$. If $p\notin S$, the component of $\mathbb{C}^n\setminus S$ that
contains $p$ is open and meets $V$, so it is $V$, and $p\in V$, which is impossible for a boundary point of an open set. So $p\in S\subseteq\Omega$, and the open set $\Omega\cap V$ is not empty. On this set $\varphi=0$ and $u=0$, so $F=f_0=f$. Since
$\Omega\cap V\subseteq\Omega\setminus K$ and $\Omega\setminus K$ is connected, $F=f$ on $\Omega\setminus K$ by {prf:ref}`thm-identity-theorem-several-variables`.
:::

:::{prf:corollary} Isolated singularities and isolated zeros
:label: cor-isolated-singularities-several-variables

Let $n\ge2$, let $\Omega\subseteq\mathbb{C}^n$ be open, and let $a\in\Omega$.

1. Every holomorphic function on $\Omega\setminus\{a\}$ is the restriction of a holomorphic function on $\Omega$.
1. If $f\colon\Omega\to\mathbb{C}$ is holomorphic and $f(a)=0$, then every neighbourhood of $a$ contains a point $z\ne a$ with $f(z)=0$.
:::

:::{prf:proof}
(1) Let $P=P(a,s)\subseteq\Omega$. The set $P\setminus\{a\}$ is connected, since $\mathbb{C}^n$ has real dimension at least $2$. By {prf:ref}`thm-hartogs-extension` the function extends from $P\setminus\{a\}$ to a holomorphic function on $P$, and together with the given function this is a holomorphic function on $\Omega$.

(2) Suppose that $f(z)\ne0$ for all $z\in P\setminus\{a\}$, where $P=P(a,s)\subseteq\Omega$. Then $1/f$ is holomorphic on $P\setminus\{a\}$, and by (1) there is a holomorphic function $g$ on $P$ with $fg=1$ on $P\setminus\{a\}$. By continuity
$f(a)g(a)=1$, which contradicts $f(a)=0$.
:::

(sec-riemann-extension-several-variables)=
## Riemann's extension theorem

:::{prf:definition} Thin set
:label: def-thin-set

Let $\Omega\subseteq\mathbb{C}^n$ be open. A set $A\subseteq\Omega$ is *thin* in $\Omega$ if every point of $\Omega$ is the centre of a polydisc $P\subseteq\Omega$ on which there is a holomorphic function
$g\colon P\to\mathbb{C}$ that is not identically zero and vanishes on $A\cap P$.
:::

For example, if $\Omega$ is connected and $g\colon\Omega\to\mathbb{C}$ is holomorphic and not identically zero, then the set of the zeros of $g$, and every subset of it, is thin, by the identity theorem. A thin set has no interior points: if it contains a
nonempty open subset of a polydisc $P$ as in the definition, then $g=0$ on $P$. So $\Omega\setminus A$ is dense in $\Omega$ if $A$ is thin.

:::{prf:theorem} Riemann's extension theorem
:label: thm-riemann-extension-several-variables

Let $\Omega\subseteq\mathbb{C}^n$ be open, let $A$ be a closed subset of $\Omega$ that is thin in $\Omega$, and let $f\colon\Omega\setminus A\to\mathbb{C}$ be a holomorphic function such that every point of $A$ has a neighbourhood $W\subseteq\Omega$ for
which $f$ is bounded on $W\setminus A$. Then $f$ is the restriction of exactly one holomorphic function $\Omega\to\mathbb{C}$.
:::

:::{prf:proof}
Since $\Omega\setminus A$ is dense in $\Omega$, there is at most one continuous extension, and extensions to neighbourhoods of the points of $A$ agree where they are both defined. So it is enough to extend $f$ to a
neighbourhood of a given point $a\in A$. Let $P$ be a polydisc with centre $a$ on which there is a function $g$ as in {prf:ref}`def-thin-set`, and so small that $f$ is bounded on $P\setminus A$; the function $g$ is not identically zero on a smaller
polydisc, by the identity theorem. There is a vector $b$ with $a+b\in P$ and $g(a+b)\ne0$. Here $b\ne0$, because $a\in A$ and so $g(a)=0$. We apply a translation and an invertible complex-linear map, which preserve holomorphic functions
({prf:ref}`prop-holomorphic-several-variables-rules`(3)), and assume that $a=0$ and $b=e_n$. Then $P$ is replaced by a convex open set $W$ that contains $0$ and $e_n$.

We write $z=(z',z_n)$. The function $\zeta\mapsto g(0,\zeta)$ is holomorphic on the convex open set $\{\zeta\in\mathbb{C}:(0,\zeta)\in W\}$, and it is not identically zero, since $g(e_n)\ne0$. So its zeros are isolated
({prf:ref}`thm-identity-theorem`), and there is $\varrho>0$ such that $(0,\zeta)\in W$ for $|\zeta|\le\varrho$ and $g(0,\zeta)\ne0$ for $|\zeta|=\varrho$. By compactness there is $\delta>0$ such that for $|z'|<\delta$ we have
$(z',\zeta)\in W$ for $|\zeta|\le\varrho$ and $g(z',\zeta)\ne0$ for $|\zeta|=\varrho$. In particular $(z',\zeta)\notin A$ if $|z'|<\delta$ and $|\zeta|=\varrho$. On the polydisc $Q=\{z:|z'|<\delta,\ |z_n|<\varrho\}$ let
$$
F(z',z_n)=\frac1{2\pi i}\oint_{|\zeta|=\varrho}\frac{f(z',\zeta)}{\zeta-z_n}\,d\zeta.
$$
The integrand is a continuous function of $(z,\zeta)$, and it is holomorphic in each of the variables $z_1,\dots,z_n$. Its derivatives with respect to these variables are also continuous functions of $(z,\zeta)$, because the partial derivatives of $f$ are continuous ({prf:ref}`thm-cauchy-inequalities-polydisc`(1)). So all these functions are bounded if $z$ is in a compact subset of $Q$ and $|\zeta|=\varrho$. Hence $F$ is continuous and holomorphic in each variable ({prf:ref}`thm-integrals-with-parameter`), and it is
holomorphic by {prf:ref}`thm-osgood-lemma`.

We show that $F=f$ on $Q\setminus A$. Let $|z'|<\delta$. The holomorphic function $\zeta\mapsto g(z',\zeta)$ is defined on a convex open set that contains the closed disc $\{|\zeta|\le\varrho\}$, and it has no zeros on the circle
$\{|\zeta|=\varrho\}$. So it has only finitely many zeros in the closed disc. The function $\zeta\mapsto f(z',\zeta)$ is holomorphic and bounded on the closed disc without these zeros. By Riemann's theorem in one variable
({prf:ref}`thm-removable-singularity-holomorphic`) it extends to a function $h$ that is holomorphic on a neighbourhood of the closed disc. By Cauchy's integral formula ({prf:ref}`thm-cauchy-integral-formula`) $h(z_n)=F(z',z_n)$ for $|z_n|<\varrho$. If
$(z',z_n)\in Q\setminus A$, then $f(z',\cdot)$ is defined and continuous near $z_n$, so $f(z',z_n)=h(z_n)=F(z',z_n)$, also when $z_n$ is one of the zeros.
:::

:::{prf:corollary} Complement of a thin set
:label: cor-complement-of-thin-set

Let $\Omega\subseteq\mathbb{C}^n$ be open and connected, and let $A$ be a closed subset of $\Omega$ that is thin in $\Omega$. Then $\Omega\setminus A$ is connected and dense in $\Omega$.
:::

:::{prf:proof}
A thin set has no interior points, by {prf:ref}`thm-identity-theorem-several-variables`, so $\Omega\setminus A$ is dense. Suppose that $\Omega\setminus A=U_0\cup U_1$ with disjoint open sets $U_0$ and $U_1$. The function that is $0$ on $U_0$ and $1$ on $U_1$ is holomorphic
and bounded, so by {prf:ref}`thm-riemann-extension-several-variables` it is the restriction of a holomorphic function $F$ on $\Omega$. The continuous function $F(F-1)$ vanishes on a dense set, so $F$ takes only the values $0$ and $1$. Since $\Omega$ is connected, $F$ is constant, and one of
the sets $U_0$ and $U_1$ is empty.
:::

:::{prf:example} Hypotheses of the extension theorems
:label: ex-extension-hypotheses

The hypotheses of the two extension theorems cannot be left out.

1. The hyperplane $A=\{z\in\mathbb{C}^n:z_1=0\}$ is thin in $\mathbb{C}^n$, and $1/z_1$ is holomorphic on $\mathbb{C}^n\setminus A$. It has no continuous extension to $\mathbb{C}^n$, so the hypothesis of boundedness in
   {prf:ref}`thm-riemann-extension-several-variables` cannot be left out. For $n\ge2$ this does not contradict {prf:ref}`thm-hartogs-extension`, because $A$ is not compact.
1. Let $\Omega=\mathbb{C}^n$ and $K=\{z:|z|=1\}$. The function on $\Omega\setminus K$ that is $1$ for $|z|<1$ and $0$ for $|z|>1$ is holomorphic, and it has no continuous extension to $\mathbb{C}^n$. So in {prf:ref}`thm-hartogs-extension` the hypothesis that $\Omega\setminus K$ is connected
   cannot be left out.
:::

(sec-cartan-uniqueness)=
## Cartan's uniqueness theorem

:::{prf:theorem} Cartan's uniqueness theorem
:label: thm-cartan-uniqueness

Let $\Omega\subseteq\mathbb{C}^n$ be open, connected, and bounded, let $f\colon\Omega\to\Omega$ be holomorphic, and let $p\in\Omega$ be a point with $f(p)=p$. If $Df(p)$ is the identity of $\mathbb{C}^n$, then $f(z)=z$ for all
$z\in\Omega$.
:::

:::{prf:proof}
We may assume that $p=0$. Suppose that $f$ is not the identity near $0$. The Taylor series of the components of $f$ at $0$ give
$$
f(z)=z+q(z)+O(|z|^{m+1})\qquad\text{as }z\to0,
$$
where $m\ge2$ and $q\colon\mathbb{C}^n\to\mathbb{C}^n$ is a map that is not zero and whose components are homogeneous polynomials of degree $m$ ({prf:ref}`thm-cauchy-inequalities-polydisc`(2)). Let $f^{k}$ be the $k$-fold composition of $f$ with itself, a holomorphic map
$\Omega\to\Omega$. We show by induction that
$$
f^{k}(z)=z+k\,q(z)+O(|z|^{m+1})\qquad\text{as }z\to0.
$$
If this holds for $k$, then
$$
f^{k+1}(z)=f^k(f(z))=f(z)+k\,q(f(z))+O(|f(z)|^{m+1}).
$$
Here $|f(z)|=O(|z|)$, and $q(f(z))=q(z)+O(|z|^{m+1})$, by the mean value inequality ({prf:ref}`thm-mean-value-inequality`(2)) on the segment from $z$ to $f(z)$, because $f(z)-z=O(|z|^2)$ and $\|Dq(w)\|=O(|w|^{m-1})$. So $f^{k+1}(z)=z+(k+1)q(z)+O(|z|^{m+1})$.

A polynomial $p$ of degree at most $m$ with $p(z)=O(|z|^{m+1})$ is zero, because for fixed $z$ the polynomial $t\mapsto p(tz)$ in one variable has degree at most $m$ and is $O(|t|^{m+1})$. So $z+k\,q(z)$ is the sum of the terms of degree at most $m$ in the Taylor series of $f^k$ at $0$. Let $P(0,r)\subseteq\Omega$ with a number $r>0$, and let $|z|\le M$ for $z\in\Omega$. By Cauchy's inequalities
({prf:ref}`thm-cauchy-inequalities-polydisc`(3)) for the components of $f^k$, every coefficient $c$ of a component of $q$ satisfies $k|c|\le M/r^m$ for all $k\ge1$. So $c=0$ and $q=0$, a contradiction. Hence $f(z)=z$ near $0$, and by the identity theorem
({prf:ref}`thm-identity-theorem-several-variables`) $f(z)=z$ on $\Omega$.
:::

:::{prf:corollary} Uniqueness of biholomorphic maps
:label: cor-cartan-uniqueness-biholomorphic

Let $\Omega\subseteq\mathbb{C}^n$ be open, connected, and bounded, let $\Omega'\subseteq\mathbb{C}^n$ be open, let $f\colon\Omega\to\Omega'$ be biholomorphic, and let $g\colon\Omega\to\Omega'$ be holomorphic. If there is a point $p\in\Omega$ with
$f(p)=g(p)$ and $Df(p)=Dg(p)$, then $f=g$.
:::

:::{prf:proof}
The map $h=f^{-1}\circ g\colon\Omega\to\Omega$ is holomorphic with $h(p)=p$. By the chain rule $D(f^{-1})(f(p))$ is the inverse of $Df(p)$, so $Dh(p)=Df(p)^{-1}Dg(p)$ is the identity. By {prf:ref}`thm-cartan-uniqueness` $h(z)=z$ for all $z\in\Omega$, that
is, $g=f$.
:::

The hypothesis that $\Omega$ is bounded cannot be left out in {prf:ref}`thm-cartan-uniqueness`: the entire function $f(z)=z+z^2$ satisfies $f(0)=0$ and $f'(0)=1$.

% history

Gunning and Rossi write that a basic foundation of the theory of functions of several complex variables was laid late in the nineteenth century by Weierstrass, and around
the turn of the century by Cousin, Hartogs, and Poincaré (Preface, p. vii of {cite}`GunningRossi1965`). In their view most of the elementary results of the first
sections of their book, among them the power series, the identity theorem, the maximum principle, and Riemann's extension theorem, were known by the time of Riemann and Weierstrass
(Notes to Chapter I, p. 63 of {cite}`GunningRossi1965`). They call the theorem on continuous functions that are holomorphic in each variable Osgood's lemma
(Chapter I, Section A, Theorem 2 of {cite}`GunningRossi1965`).

Hörmander writes that the results of his section on power series, with the theorem on separate holomorphy, are classical, and that most of them are in Osgood's
textbook (Notes to Chapter II, p. 59 of {cite}`Hormander1973`), {cite:p}`Osgood1924`. He attributes to Hartogs the theorem on sequences of subharmonic functions
(Theorem 1.6.13 of {cite}`Hormander1973`), of which {prf:ref}`lem-hartogs-subharmonic` is a special case.

For the extension theorem Gunning and Rossi refer to a paper that Hartogs published in 1906 (p. 226 of {cite}`GunningRossi1965`), {cite:p}`Hartogs1906`. They call a proof that Bochner gave in 1943 very simple
(p. 227 of {cite}`GunningRossi1965`), {cite:p}`Bochner1943`. According to Hörmander the usual proofs
deform a curve to which Cauchy's formula is applied, and Ehrenpreis pointed out in 1961 that the theorem rests on the existence of solutions of the Cauchy–Riemann equations with
compact support (Notes to Chapter II, p. 59 of {cite}`Hormander1973`), {cite:p}`Ehrenpreis1961`. The proof above is the one of Hörmander's book (Section 2.3 of {cite}`Hormander1973`).

According to Chu, Henri Cartan first proved the uniqueness theorem for two variables, in a paper of 1931 (p. 88 of {cite}`Chu2012`), {cite:p}`Cartan1931`. In the books
of Upmeier and Chu it is stated for domains in complex Banach spaces (Corollary 13.10 of {cite}`Upmeier1985`), (p. 88 of {cite}`Chu2012`).

% formalisation-note

The formalisation links on this page point to Mathlib and to the Tau Ceti library. Mathlib proves the results on differentiable maps for functions on open subsets of complex normed spaces, among them the maximum modulus principle,
in `Mathlib/Analysis/Complex/AbsMax.lean` (by Yury Kudryashov). Integrals over tori are in
`Mathlib/MeasureTheory/Integral/TorusIntegral.lean` (by Cuma Kökmen and Yury Kudryashov). Tau Ceti contains the theorems on removable singularities, on extension, and on uniqueness, in the files
`Hartogs.lean`, `RiemannExtension.lean`, and `CartanUniqueness.lean` of the directory `TauCeti/Analysis/Complex` (by the Tau Ceti contributors).
Its version of the extension theorem is for a product of a ball and a disc, and not for a general compact set.
