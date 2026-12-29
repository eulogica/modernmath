---
description: "Morrey's inequality: Sobolev functions on n-dimensional space with exponent p > n are Hölder continuous with exponent 1 − n/p, after a change on a null set."
---

(sec-morrey-inequality)=
# Morrey's inequality

A function in $W^{1,p}(\mathbb{R}^n)$ with $p>n$ is continuous, after a change on a null set, and it satisfies
$$
|u(x)-u(y)|\le C\,\|\nabla u\|_p\,|x-y|^{1-n/p}\qquad\text{for all }x,y\in\mathbb{R}^n.
$$
This is Morrey's inequality. So values at single points, and in particular boundary values, make sense for such functions. The proof compares the value of $u$ at a point with the means of $u$ over balls. It applies more generally to all functions whose gradients have small integrals over small balls,
whatever the exponent $p$.

This page contains:

* bounds for the integrals of a function against a power of the distance ({prf:ref}`lem-riesz-potential-bounds`), a bound of this kind for the distance of a function from its mean ({prf:ref}`lem-potential-mean-value`), and the Poincaré–Wirtinger inequality ({prf:ref}`thm-poincare-wirtinger-inequality`);
* Morrey's Dirichlet growth theorem ({prf:ref}`thm-morrey-dirichlet-growth`) and Morrey's inequality ({prf:ref}`thm-morrey-inequality`), with its consequences for $W^{1,p}_0(\Omega)$ ({prf:ref}`cor-morrey-zero-boundary` and {prf:ref}`cor-morrey-compact-embedding`);
* the functions with bounded gradient, which are the Lipschitz functions if $\Omega$ is convex ({prf:ref}`thm-sobolev-lipschitz`), and the functions of one variable ({prf:ref}`thm-sobolev-one-variable`).

**Conventions.** The conventions are those of [](#sec-sobolev-spaces); in particular $n\ge1$. We write $|E|$ for the Lebesgue measure of a measurable set $E\subseteq\mathbb{R}^n$, and $\omega_n$ for the measure of the unit ball of $\mathbb{R}^n$. For $x\in\mathbb{R}^n$ and $r>0$ let $B(x,r)$ be the open ball
and $\overline B(x,r)$ the closed ball of centre $x$ and radius $r$, both of measure $\omega_nr^n$. If $S$ is a measurable set with $0<|S|<\infty$ and $u$ is integrable on $S$, then
$$
u_S=\frac1{|S|}\int_Su\,dx
$$
is the *mean* of $u$ over $S$. A function that is equal to $u$ almost everywhere and continuous is a *continuous representative* of $u$; on an open set there is at most one.

## Potentials and mean values

:::{prf:lemma} Bounds for Riesz potentials
:label: lem-riesz-potential-bounds

Let $E\subseteq\mathbb{R}^n$ be a measurable set of finite measure.

1. For $0\le b<n$ and $x\in\mathbb{R}^n$ we have $\displaystyle\int_E|x-y|^{-b}\,dy\le\frac n{n-b}\,\omega_n^{b/n}\,|E|^{1-b/n}$.
1. For a measurable function $f\colon E\to[0,\infty]$ let $If(x)=\int_E|x-y|^{1-n}f(y)\,dy$ for $x\in\mathbb{R}^n$. Let $1\le p\le q\le\infty$ be such that $\delta=\frac1p-\frac1q$ satisfies $\delta<\frac1n$. Then
   $$
   \|If\|_{L^q(E)}\le\Bigl(\frac{1-\delta}{\frac1n-\delta}\Bigr)^{1-\delta}\omega_n^{1-1/n}\,|E|^{1/n-\delta}\,\|f\|_{L^p(E)}.
   $$

:::

:::{prf:proof}
(1) We may assume that $|E|>0$. Let $R$ be the radius with $\omega_nR^n=|E|$, and let $B=B(x,R)$. Then $E\setminus B$ and $B\setminus E$ have the same measure. As $|x-y|^{-b}$ is at most $R^{-b}$ on the first set and at least $R^{-b}$ on the second one, the integral over $E$ is at most the integral over $B$. The latter is
$n\omega_n\int_0^Rr^{n-1-b}\,dr=\frac n{n-b}\omega_nR^{n-b}$, and $R=(|E|/\omega_n)^{1/n}$.

(2) Let $h(z)=|z|^{1-n}$, let $r\in[1,\infty)$ be given by $\frac1r=1-\delta$, and let $M$ be the supremum over $x\in\mathbb{R}^n$ of $\int_Eh(x-y)^r\,dy$. By (1) with $b=(n-1)r$, which is smaller than $n$ because $\frac1r>1-\frac1n$, and with $1-\frac bn=r(\frac1n-\delta)$, we have
$$
M^{1/r}\le\Bigl(\frac{\omega_n^{r(1-1/n)}\,|E|^{r(1/n-\delta)}}{r(\frac1n-\delta)}\Bigr)^{1/r}=\Bigl(\frac{1-\delta}{\frac1n-\delta}\Bigr)^{1-\delta}\omega_n^{1-1/n}|E|^{1/n-\delta}.
$$
So we have to show that $\|If\|_{L^q(E)}\le M^{1/r}\|f\|_{L^p(E)}$. If $q=\infty$, then $r=p'$, and this is Hölder's inequality. Let $q<\infty$. We have
$$
hf=\bigl(h^rf^p\bigr)^{1/q}\,\bigl(h^r\bigr)^{1-1/p}\,\bigl(f^p\bigr)^{\delta},
$$
where $h$ stands for $h(x-y)$ and $f$ for $f(y)$, because $\frac rq+r(1-\frac1p)=r(1-\delta)=1$ and $\frac pq+p\delta=1$. The numbers $\frac1q$, $1-\frac1p$, and $\delta$ have sum $1$, so Hölder's inequality for three functions, which follows from the one for two, gives
$$
If(x)^q\le\int_Eh(x-y)^rf(y)^p\,dy\cdot M^{q(1-1/p)}\cdot\|f\|_{L^p(E)}^{pq\delta}.
$$
We integrate over $x\in E$ and exchange the integrals. The first factor becomes at most $M\|f\|_{L^p(E)}^p$. So $\|If\|_{L^q(E)}$ is at most $M^{1/q+1-1/p}\|f\|_{L^p(E)}^{p/q+p\delta}=M^{1/r}\|f\|_{L^p(E)}$.
:::

:::{prf:lemma} Deviation from the mean
:label: lem-potential-mean-value

Let $\Omega$ be bounded and convex with diameter $d$, let $S\subseteq\Omega$ be a measurable set with $|S|>0$, and let $u\in W^{1,1}(\Omega)$. For almost all $x\in\Omega$ we have
$$
|u(x)-u_S|\le\frac{d^n}{n\,|S|}\int_\Omega|x-y|^{1-n}\,|\nabla u(y)|\,dy.
$$
:::

:::{prf:proof}
*Step 1: $u$ is the restriction of a test function on $\mathbb{R}^n$.* Let $x\in\Omega$, and let $V$ be equal to $|\nabla u|$ on $\Omega$ and to $0$ elsewhere. For $y\in\Omega$ with $y\ne x$ the segment from $x$ to $y$ lies in $\Omega$. With $\omega=(y-x)/|y-x|$ we get $|u(x)-u(y)|\le\int_0^{\infty}V(x+\varrho\omega)\,d\varrho$. We
integrate over $y\in S$, enlarge the domain of integration to $B(x,d)$, which contains $\Omega$ up to a null set, and use polar coordinates $y=x+r\omega$ with $0<r<d$ and $|\omega|=1$:
$$
\begin{aligned}
|S|\,|u(x)-u_S|&\le\int_{|\omega|=1}\int_0^d\Bigl(\int_0^\infty V(x+\varrho\omega)\,d\varrho\Bigr)r^{n-1}\,dr\,d\omega\\
&=\frac{d^n}n\int_{|\omega|=1}\int_0^\infty V(x+\varrho\omega)\,d\varrho\,d\omega.
\end{aligned}
$$
The last double integral is $\int_\Omega|x-y|^{1-n}|\nabla u(y)|\,dy$, again by polar coordinates.

*Step 2: the general case.* We may assume that $0\in\Omega$. Let $0<t<1$. The closure of $t\Omega=\{tx:x\in\Omega\}$ is a compact subset of $\Omega$, because $\Omega$ is convex and $0$ is an interior point of it. Let $\zeta$ be a test function on $\Omega$ that is equal to $1$ on $t\Omega$. The function $\zeta u$ belongs to $W^{1,1}(\Omega)$ and
vanishes outside a compact subset of $\Omega$, so it belongs to $W^{1,1}_0(\Omega)$ ({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`(2)), and there are test functions $v_k$ on $\Omega$ with $v_k\to\zeta u$ in $W^{1,1}(\Omega)$. Hence $v_k\to u$ and $|\nabla v_k-\nabla u|\to0$ in
$L^1(t\Omega)$. By {prf:ref}`lem-riesz-potential-bounds`(2) with $p=q=1$ the integrals $\int_{t\Omega}|x-y|^{1-n}|\nabla v_k(y)|\,dy$ converge in $L^1(t\Omega)$ to those with $u$ in place of $v_k$. The set $t\Omega$ is convex with diameter at most $d$. If $S_t=S\cap t\Omega$ has positive measure, Step 1 for $v_k$, $t\Omega$, and
$S_t$ gives in the limit, along a subsequence that converges almost everywhere,
$$
|u(x)-u_{S_t}|\le\frac{d^n}{n\,|S_t|}\int_\Omega|x-y|^{1-n}|\nabla u(y)|\,dy\qquad\text{for almost all }x\in t\Omega.
$$
As $t\to1$ along a sequence, the sets $S_t$ increase to $S$ and the sets $t\Omega$ to $\Omega$, so $|S_t|\to|S|$ and $u_{S_t}\to u_S$. This gives the claim.
:::

:::{prf:theorem} Poincaré–Wirtinger inequality
:label: thm-poincare-wirtinger-inequality

Let $\Omega$ be bounded and convex with diameter $d$, let $S\subseteq\Omega$ be a measurable set with $|S|>0$, and let $1\le p\le\infty$. For all $u\in W^{1,p}(\Omega)$ we have
$$
\|u-u_S\|_p\le\frac{\omega_nd^{n+1}}{|S|}\,\|\nabla u\|_p.
$$
In particular $\|u-u_\Omega\|_p\le2^{n+1}R\,\|\nabla u\|_p$ if $\Omega$ is a ball of radius $R$.
:::

:::{prf:proof}
As $\Omega$ has finite measure, $u\in W^{1,1}(\Omega)$. By {prf:ref}`lem-potential-mean-value` the function $|u-u_S|$ is at most $\frac{d^n}{n|S|}I|\nabla u|$ almost everywhere on $\Omega$, with $E=\Omega$ in the definition of $I$. {prf:ref}`lem-riesz-potential-bounds`(2) with $q=p$ and $\delta=0$ gives
$\|I|\nabla u|\|_p\le n\,\omega_n^{1-1/n}|\Omega|^{1/n}\|\nabla u\|_p$, and $|\Omega|\le\omega_nd^n$, because $\Omega$ is contained in a closed ball of radius $d$. The product of the constants is at most $\omega_nd^{n+1}/|S|$. For a ball of radius $R$ and $S=\Omega$ we have $d=2R$ and $|S|=\omega_nR^n$.
:::

:::{prf:corollary} Functions with gradient zero
:label: cor-zero-weak-gradient

Let $\Omega$ be connected, and let $u$ be a weakly differentiable function on $\Omega$ with $\nabla u=0$ almost everywhere. Then $u$ is equal to a constant almost everywhere on $\Omega$.
:::

:::{prf:proof}
Let $B$ be an open ball whose closure is contained in $\Omega$. Then $u\in W^{1,1}(B)$ ({prf:ref}`prop-weak-derivative-properties`(1)), and {prf:ref}`thm-poincare-wirtinger-inequality` gives $u=u_B$ almost everywhere on $B$. For $c\in\mathbb{R}$ let $\Omega_c$ be the union of the balls of this kind with $u_B=c$. The sets $\Omega_c$ are open and cover $\Omega$. If two balls $B$
and $B'$ meet, then $B\cap B'$ has positive measure, so $u_B=u_{B'}$; hence the sets $\Omega_c$ are pairwise disjoint. As $\Omega$ is connected, $\Omega=\Omega_c$ for some $c$. Countably many of the balls cover $\Omega$, so $u=c$ almost everywhere.
:::

## Hölder continuity

:::{prf:theorem} Morrey's Dirichlet growth theorem
:label: thm-morrey-dirichlet-growth

Let $0<\alpha\le1$ and $M\ge0$, and let $u$ be a weakly differentiable function on $\Omega$ such that
$$
\int_{B(x,r)}|\nabla u|\,dy\le M\,r^{n-1+\alpha}\qquad\text{whenever }\overline B(x,r)\subseteq\Omega.
$$
Then $u$ has a continuous representative $\tilde u$ on $\Omega$, and there is a constant $C$ that depends only on $n$ and $\alpha$ such that $|\tilde u(x)-\tilde u(y)|\le C\,M\,|x-y|^\alpha$ for all $x,y\in\Omega$ with $\overline B(x,2|x-y|)\subseteq\Omega$.
:::

:::{prf:proof}
For $\overline B(x,r)\subseteq\Omega$ we have $u\in W^{1,1}(B(x,r))$. Let $m(x,r)$ be the mean of $u$ over $B(x,r)$. If $B(y,s)\subseteq B(x,r)$ and $s\ge r/2$, {prf:ref}`thm-poincare-wirtinger-inequality` with $p=1$ gives
$$
\begin{aligned}
|m(y,s)-m(x,r)|&\le\frac1{\omega_ns^n}\int_{B(x,r)}|u-m(x,r)|\,dz\\
&\le\frac{2^n}{\omega_nr^n}\,2^{n+1}r\,M\,r^{n-1+\alpha}=K\,r^\alpha\qquad\text{with }K=\frac{2^{2n+1}M}{\omega_n}.
\end{aligned}
$$
For $y=x$ and $0<s\le r$ we choose an integer $j\ge0$ with $2^{-j-1}r<s\le2^{-j}r$, and we go from $r$ to $s$ through the radii $2^{-1}r,\dots,2^{-j}r$. This gives
$$
|m(x,s)-m(x,r)|\le K\sum_{i=0}^\infty(2^{-i}r)^\alpha=K_1r^\alpha\qquad\text{with }K_1=\frac K{1-2^{-\alpha}}.
$$
So the limit $\tilde u(x)=\lim_{s\to0}m(x,s)$ exists for every $x\in\Omega$, and $|\tilde u(x)-m(x,r)|\le K_1r^\alpha$ whenever $\overline B(x,r)\subseteq\Omega$.

Let $x\ne y$ be points of $\Omega$ with $\varrho=|x-y|$ and $\overline B(x,2\varrho)\subseteq\Omega$. Then $B(y,\varrho)\subseteq B(x,2\varrho)$, and
$$
\begin{aligned}
|\tilde u(x)-\tilde u(y)|&\le|\tilde u(x)-m(x,2\varrho)|+|m(x,2\varrho)-m(y,\varrho)|+|m(y,\varrho)-\tilde u(y)|\\
&\le\bigl(2^\alpha K_1+2^\alpha K+K_1\bigr)\varrho^\alpha.
\end{aligned}
$$
This is the inequality of the theorem, and it shows that $\tilde u$ is continuous.

It remains to show that $\tilde u=u$ almost everywhere. Let $\Omega'$ be an open set whose closure is a compact subset of $\Omega$, and let $\zeta$ be a test function on $\Omega$ that is equal to $1$ on a neighbourhood of the closure of $\Omega'$. The function $v=\zeta u$, extended by zero, belongs to $W^{1,1}(\mathbb{R}^n)$
({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`). For small $r$ and all $x\in\Omega'$ we have $m(x,r)-u(x)=\omega_n^{-1}\int_{|z|<1}\bigl(v(x+rz)-v(x)\bigr)\,dz$ up to a null set of points $x$. So {prf:ref}`prop-sobolev-translations` gives
$\int_{\Omega'}|m(x,r)-u(x)|\,dx\le r\|\nabla v\|_1$, which tends to $0$ as $r\to0$. Hence $m(\cdot,r_j)\to u$ almost everywhere on $\Omega'$ for a sequence $r_j\to0$, and $\tilde u=u$ almost everywhere on $\Omega'$. The set $\Omega$ is a countable union of such sets $\Omega'$.
:::

:::{prf:theorem} Morrey's inequality
:label: thm-morrey-inequality

Let $n<p\le\infty$ and $\alpha=1-n/p$, with $\alpha=1$ for $p=\infty$. There is a constant $C$ that depends only on $n$ and $p$ such that the following hold. Every $u\in W^{1,p}(\Omega)$ has a continuous representative on $\Omega$, which we denote by $u$ too.

1. For $u\in W^{1,p}(\Omega)$ and all $x,y\in\Omega$ with $\overline B(x,2|x-y|)\subseteq\Omega$ we have $|u(x)-u(y)|\le C\,\|\nabla u\|_p\,|x-y|^\alpha$.
1. For every compact set $K\subseteq\Omega$ there is a constant $C_K$ such that all $u\in W^{1,p}(\Omega)$ satisfy $|u(x)|\le C_K\|u\|_{1,p}$ and $|u(x)-u(y)|\le C_K\|u\|_{1,p}|x-y|^\alpha$ for all $x,y\in K$.
1. For $u\in W^{1,p}(\mathbb{R}^n)$ and all $x,y\in\mathbb{R}^n$ we have
   $$
   |u(x)-u(y)|\le C\,\|\nabla u\|_p\,|x-y|^\alpha\qquad\text{and}\qquad|u(x)|\le C\,\|u\|_{1,p}.
   $$
   So $u$ is $\alpha$-Hölder with constant $C\,\|\nabla u\|_p$. If $p<\infty$, then $u(x)\to0$ as $|x|\to\infty$.

:::

:::{prf:proof}
(1) If $\overline B(x,r)\subseteq\Omega$, Hölder's inequality gives $\int_{B(x,r)}|\nabla u|\,dy\le(\omega_nr^n)^{1-1/p}\|\nabla u\|_p$. As $n(1-1/p)=n-1+\alpha$, the hypothesis of {prf:ref}`thm-morrey-dirichlet-growth` holds with $M=\omega_n^{1-1/p}\|\nabla u\|_p$. The theorem gives the continuous representative and the inequality. In what follows
$C_0$ is the constant obtained in this way.

(2) Let $0<r\le1$ be such that $\overline B(x,2r)\subseteq\Omega$ for all $x\in K$. For $x\in K$ and $y\in B(x,r)$ we have $|u(x)|\le|u(y)|+C_0\|\nabla u\|_pr^\alpha$ by (1). We take the mean over $y\in B(x,r)$ and use Hölder's inequality:
$$
|u(x)|\le(\omega_nr^n)^{-1/p}\|u\|_p+C_0r^\alpha\|\nabla u\|_p\le\bigl((\omega_nr^n)^{-1/p}+C_0\bigr)\|u\|_{1,p}.
$$
Let $D$ be the last constant. For $x,y\in K$ with $|x-y|\le r$ we apply (1). If $|x-y|>r$, then $|u(x)-u(y)|\le2D\|u\|_{1,p}\le2Dr^{-\alpha}\|u\|_{1,p}|x-y|^\alpha$.

(3) If $\Omega=\mathbb{R}^n$, the condition in (1) holds for all $x$ and $y$, and the argument in (2) with $r=1$ applies to all $x\in\mathbb{R}^n$ and gives a constant that depends only on $n$ and $p$. Let $p<\infty$. By {prf:ref}`prop-sobolev-zero-boundary`(3) there are test functions $u_k$ on $\mathbb{R}^n$ that converge to $u$ in
$W^{1,p}(\mathbb{R}^n)$. The second inequality for $u-u_k$ shows that $u_k\to u$ uniformly on $\mathbb{R}^n$. As the functions $u_k$ have compact support, $u(x)\to0$ as $|x|\to\infty$.
:::

:::{prf:corollary} Boundary values zero are attained
:label: cor-morrey-zero-boundary

Let $n<p<\infty$ and $\alpha=1-n/p$, let $C$ be the constant of {prf:ref}`thm-morrey-inequality`, and let $u\in W^{1,p}_0(\Omega)$. The extension of $u$ by zero to $\mathbb{R}^n$ has a continuous representative, which we denote by $u$ too. It satisfies
$$
|u(x)-u(y)|\le C\,\|\nabla u\|_p\,|x-y|^\alpha\qquad\text{for all }x,y\in\mathbb{R}^n,
$$
and it vanishes at every point of $\mathbb{R}^n\setminus\Omega$. So $|u(x)|\le C\,\|\nabla u\|_p\operatorname{dist}(x,\mathbb{R}^n\setminus\Omega)^\alpha$ for all $x\in\Omega$ if $\Omega\ne\mathbb{R}^n$.
:::

:::{prf:proof}
By {prf:ref}`prop-sobolev-zero-boundary`(1) the extension belongs to $W^{1,p}(\mathbb{R}^n)$, and its gradient is the extension of $\nabla u$ by zero. So {prf:ref}`thm-morrey-inequality`(3) gives the continuous representative and the inequality. Let $(u_k)$ be a sequence of test functions on $\Omega$ that converges to $u$ in
$W^{1,p}(\Omega)$. The extended functions converge in $W^{1,p}(\mathbb{R}^n)$, and hence uniformly on $\mathbb{R}^n$ by {prf:ref}`thm-morrey-inequality`(3). As $u_k(z)=0$ for all $z\in\mathbb{R}^n\setminus\Omega$ and all $k$, also $u(z)=0$. For the last claim let $y$ be a point of the closed set $\mathbb{R}^n\setminus\Omega$ with minimal distance
from $x$.
:::

No regularity of $\Omega$ is needed here. For instance $\Omega$ can be a ball without its centre $z$, and then $u(z)=0$ for all $u\in W^{1,p}_0(\Omega)$. So for $p>n$ single points matter for boundary values.

:::{prf:corollary} Uniformly convergent subsequences
:label: cor-morrey-compact-embedding

Let $\Omega$ be bounded and $n<p<\infty$. Every bounded sequence in $W^{1,p}_0(\Omega)$ has a subsequence whose continuous representatives converge uniformly on $\Omega$.
:::

:::{prf:proof}
Let $(u_k)$ be such a sequence, and extend the continuous representatives by zero as in {prf:ref}`cor-morrey-zero-boundary`. On the closure of $\Omega$, which is compact, these functions satisfy $|u_k(x)-u_k(y)|\le C'|x-y|^\alpha$ and $|u_k(x)|\le C'$ with a constant $C'$ that does not depend on $k$ ({prf:ref}`cor-morrey-zero-boundary` and
{prf:ref}`thm-morrey-inequality`(3)). So the sequence is equicontinuous and pointwise bounded, and it has a subsequence that converges uniformly on the closure of $\Omega$ by {prf:ref}`cor-arzela-ascoli-sequences`(2).
:::

## Lipschitz functions and functions of one variable

For $p=\infty$ the exponent in Morrey's inequality is $1$. On convex sets the best constant and the converse are easy to obtain directly.

:::{prf:theorem} Bounded gradients and Lipschitz functions
:label: thm-sobolev-lipschitz

1. Let $\Omega$ be convex, and let $u$ be a weakly differentiable function on $\Omega$ with $L=\|\nabla u\|_\infty<\infty$. Then $u$ is equal almost everywhere to an $L$-Lipschitz function on $\Omega$.
1. Let $u\colon\Omega\to\mathbb{R}$ be $L$-Lipschitz, where $\Omega$ need not be convex. Then $u$ is weakly differentiable on $\Omega$, and $|\nabla u|\le L$ almost everywhere.
1. If $\Omega$ is convex, a function $u$ belongs to $W^{1,\infty}(\Omega)$ if and only if it is equal almost everywhere to a bounded Lipschitz function $v$ on $\Omega$, and then $\|\nabla u\|_\infty$ is the least Lipschitz constant of $v$.

:::

:::{prf:proof}
(1) For $\varepsilon>0$ let $\Omega_\varepsilon=\{x:\overline B(x,\varepsilon)\subseteq\Omega\}$. This set is open. It is convex, because $\overline B((1-t)x+ty,\varepsilon)=(1-t)\overline B(x,\varepsilon)+t\overline B(y,\varepsilon)$ for $0\le t\le1$. For $x\in\Omega_\varepsilon$ the function $y\mapsto\varrho_\varepsilon(x-y)$ is a test function on $\Omega$, so
$u_\varepsilon(x)=\int_\Omega\varrho_\varepsilon(x-y)u(y)\,dy$ is defined. As in {prf:ref}`lem-mollification`(1) and {prf:ref}`prop-weak-derivative-properties`(5), the function $u_\varepsilon$ is smooth on $\Omega_\varepsilon$, and $\nabla u_\varepsilon(x)=\int_\Omega\varrho_\varepsilon(x-y)\nabla u(y)\,dy$. Hence $|\nabla u_\varepsilon|\le L$, and
$|u_\varepsilon(x)-u_\varepsilon(y)|\le L|x-y|$ for all $x,y\in\Omega_\varepsilon$, since the segment from $x$ to $y$ lies in $\Omega_\varepsilon$. For every compact set $K\subseteq\Omega$ we have $u_\varepsilon\to u$ in $L^1(K)$ as $\varepsilon\to0$, by {prf:ref}`lem-mollification`(3) applied to the function that is equal to $u$ on a compact neighbourhood of $K$ in
$\Omega$ and to $0$ elsewhere. As $\Omega$ is a countable union of compact sets, there are a sequence $\varepsilon_j\to0$ and a null set $N$ with $u_{\varepsilon_j}(x)\to u(x)$ for all $x\in\Omega\setminus N$. So $|u(x)-u(y)|\le L|x-y|$ for all $x,y\in\Omega\setminus N$. The set $\Omega\setminus N$ is dense in $\Omega$, and the
restriction of $u$ to it extends to an $L$-Lipschitz function on $\Omega$.

(2) Let $e\in\mathbb{R}^n$ be a unit vector, and let $\partial_e\varphi=e\cdot\nabla\varphi$. Let $\varphi$ be a test function on $\Omega$. For small $h>0$ a substitution gives
$$
\int_\Omega u(x)\,\frac{\varphi(x+he)-\varphi(x)}h\,dx=\int_\Omega\frac{u(x-he)-u(x)}h\,\varphi(x)\,dx,
$$
where $h$ is so small that $x-he\in\Omega$ for all $x$ in the support of $\varphi$, and $\varphi$ is extended by zero. The right-hand side is at most $L\|\varphi\|_1$ in absolute value. For $h\to0$ we get $\bigl|\int_\Omega u\,\partial_e\varphi\,dx\bigr|\le L\|\varphi\|_1$. As the test functions are dense in $L^1(\Omega)$ ({prf:ref}`lem-mollification`(4)), the map
$\varphi\mapsto-\int_\Omega u\,\partial_e\varphi\,dx$ extends to a bounded linear functional on $L^1(\Omega)$ of norm at most $L$. By {prf:ref}`thm-lp-duals` there is $g_e\in L^\infty(\Omega)$ with $\|g_e\|_\infty\le L$ and $\int_\Omega u\,\partial_e\varphi\,dx=-\int_\Omega g_e\varphi\,dx$ for all test functions $\varphi$. For the vectors
$e$ of the standard basis this shows that $u$ is weakly differentiable. For a general unit vector $e$ it follows that $e\cdot\nabla u=g_e$ almost everywhere ({prf:ref}`lem-fundamental-lemma-calculus-variations`), so $|e\cdot\nabla u|\le L$ almost everywhere. We apply this to the vectors $e$ of a countable dense subset of the unit sphere, and we get $|\nabla u|\le L$ almost
everywhere.

(3) This follows from (1) and (2).
:::

A Lipschitz function also has a derivative in the usual sense at almost every point, and it agrees there with the weak gradient; see also
{prf:ref}`thm-rademacher` and {prf:ref}`prop-gradient-of-lipschitz-functions`.

For $n=1$ Morrey's inequality covers all exponents $p>1$. The functions of one variable are continuous for $p=1$ too, and they are characterised by the fundamental theorem of calculus:

:::{prf:theorem} Sobolev functions of one variable
:label: thm-sobolev-one-variable

Let $n=1$, let $I\subseteq\mathbb{R}$ be an open interval with closure $\overline I$ in $\mathbb{R}$, let $1\le p\le\infty$, and write $u'$ for the weak derivative.

1. Let $g$ be a locally integrable function on $I$, and let $u\colon I\to\mathbb{R}$ satisfy $u(y)-u(x)=\int_x^yg(t)\,dt$ for all $x,y\in I$. Then $u$ is weakly differentiable on $I$ with $u'=g$.
1. Every $u\in W^{1,p}(I)$ has a continuous representative that extends to a continuous function on $\overline I$, which we denote by $u$ too. For all $x,y\in\overline I$ it satisfies
   $$
   u(y)-u(x)=\int_x^yu'(t)\,dt\qquad\text{and}\qquad|u(y)-u(x)|\le|y-x|^{1-1/p}\,\|u'\|_p.
   $$
1. Let $\ell>0$ be a real number that is not greater than the length of $I$. Then $|u(x)|\le\ell^{-1/p}\|u\|_p+\ell^{1-1/p}\|u'\|_p$ for all $u\in W^{1,p}(I)$ and $x\in\overline I$.

:::

:::{prf:proof}
(1) Let $\varphi$ be a test function on $I$, and let $[a,b]\subseteq I$ be a compact interval that contains its support. Then $\int_a^b\varphi'(x)\,dx=0$ and $\int_t^b\varphi'(x)\,dx=-\varphi(t)$ for $a\le t\le b$. So
$$
\begin{aligned}
\int_Iu\varphi'\,dx&=\int_a^b\Bigl(u(a)+\int_a^xg(t)\,dt\Bigr)\varphi'(x)\,dx\\
&=\int_a^bg(t)\int_t^b\varphi'(x)\,dx\,dt=-\int_Ig\varphi\,dt.
\end{aligned}
$$

(2) Let $c\in I$. By Hölder's inequality $u'$ is integrable on the bounded subintervals of $I$, so $v(x)=\int_c^xu'(t)\,dt$ is defined and continuous for $x\in\overline I$. By (1) it is weakly differentiable on $I$ with $v'=u'$. So $u-v$ has weak derivative $0$ ({prf:ref}`prop-weak-derivative-properties`(1)), and it is equal to a constant almost everywhere
({prf:ref}`cor-zero-weak-gradient`). This gives the continuous representative and the first formula. The second one follows by Hölder's inequality.

(3) Let $J\subseteq I$ be an open interval of length $\ell$ whose closure contains $x$. For $y\in J$ we have $|u(x)|\le|u(y)|+\ell^{1-1/p}\|u'\|_p$ by (2). We take the mean over $y\in J$, and $\frac1\ell\int_J|u|\,dy\le\ell^{-1/p}\|u\|_p$ by Hölder's inequality.
:::

% history

Sobolev's paper of 1938 on the integrability of functions with derivatives in $L^p$ recalls that
he and Kondrachov had proved before that functions of $n$ variables with derivatives of
sufficiently high order in $L^p$ have continuous derivatives of lower order {cite:p}`Sobolev1938`.
The Hölder estimates of {prf:ref}`thm-morrey-dirichlet-growth` and
{prf:ref}`thm-morrey-inequality` are due to Morrey. Gilbarg and Trudinger refer for both to a
paper that he published in 1938 on the solutions of quasilinear elliptic equations {cite:p}`GilbargTrudinger2001`, and Hunter
dates the inequality to 1940 {cite:p}`Hunter2014`. The paper of 1938 has the growth theorem for functions of two variables, with
square integrals of the derivatives over circles (§2, Lemma 1, p. 134 of {cite}`Morrey1938`). A paper of 1940 repeats it, with a
remark on the growth condition for more variables (Theorem 15.1, p. 449, and p. 450 of {cite}`Morrey1940`). It also says that
functions of $n$ variables with derivatives in $L^p$ agree almost everywhere with continuous functions if $p>n$, and it gives
examples which show that this fails for $p\le n$ (Section 12, p. 447 of {cite}`Morrey1940`).
Nirenberg sketched an elementary proof for $p>n$ in his lectures, published in 1959, and
attributed it to Morrey {cite:p}`Nirenberg1959`.

The estimates by potentials on this page, and the Poincaré–Wirtinger inequality with its constant,
follow the book of Gilbarg and Trudinger {cite:p}`GilbargTrudinger2001`. They derive the growth
theorem and Morrey's inequality from bounds for the potentials, and the proof given here uses the
means over balls of halved radii instead. The results on functions of one variable are taken from
the book of Brezis {cite:p}`Brezis2011`, and the compactness for $p>n$ is stated as in the lecture
notes of Hunter {cite:p}`Hunter2014`. The description of the functions with bounded gradient as
Lipschitz functions is also in the lectures of Heinonen {cite:p}`Heinonen2005`.

% formalisation-note

The results of this page are formalised in Tau Ceti, in the folder `TauCeti/Analysis/Sobolev`, except where the next sentence says otherwise: the estimates by potentials in `Poincare/Potential.lean` and `Morrey/Basic.lean`, the Poincaré–Wirtinger inequality and the functions with gradient zero in `Poincare/Wirtinger/W1p.lean`, the growth theorem in
`W1p/DirichletGrowth.lean`, Morrey's inequality in `W1p/HolderEmbedding.lean` and `W1p/InteriorMorrey.lean`, the Lipschitz functions in `W1p/LipschitzRepresentative.lean` and `W1p/Lipschitz.lean`, and the functions of one variable in `W1p/Interval/Representative.lean`. These files are by the Tau Ceti contributors.
{prf:ref}`lem-riesz-potential-bounds` for $q<\infty$ and the behaviour at infinity in {prf:ref}`thm-morrey-inequality`(3) are not formalised there, and compactness for $p>n$ is formalised for bounded Lipschitz domains, in `LipschitzDomain/Morrey.lean`.
