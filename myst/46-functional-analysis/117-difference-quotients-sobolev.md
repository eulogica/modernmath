(sec-difference-quotients)=
# Difference quotients of Sobolev functions

The difference quotients of a function in $W^{1,p}(\Omega)$ are bounded in $L^p$ by its weak derivatives. For $p>1$ the converse holds: a function in $L^p(\Omega)$ whose difference quotients are bounded in $L^p$ has weak derivatives in $L^p(\Omega)$. So one can prove that a function is weakly differentiable by an estimate that contains no derivatives. This is
the main tool for the regularity of weak solutions of elliptic equations ([](#sec-interior-regularity) and [](#sec-boundary-regularity)).

This page contains:

* difference quotients and the rules for them ({prf:ref}`def-difference-quotient` and {prf:ref}`prop-difference-quotient-rules`);
* the increments of a weakly differentiable function as integrals ({prf:ref}`lem-weak-derivative-increments`), and the estimate and convergence of the difference quotients ({prf:ref}`thm-difference-quotient-bound`);
* the criterion for weak derivatives ({prf:ref}`thm-difference-quotient-criterion`), its form for translations ({prf:ref}`cor-sobolev-translation-criterion`), its form for higher order ({prf:ref}`cor-difference-quotients-higher-order`), and its failure for $p=1$ ({prf:ref}`ex-difference-quotients-l1`);
* products with functions that have bounded weak derivatives ({prf:ref}`prop-bounded-derivative-multiplication`).

**Conventions.** The conventions of [](#sec-sobolev-spaces) and [](#sec-sobolev-spaces-higher-order) are in force. In particular $\Omega\subseteq\mathbb{R}^n$ is open and not empty, and $\varrho_\varepsilon$ are the functions fixed on the first of these pages. The vectors of the standard basis of $\mathbb{R}^n$ are $e_1,\dots,e_n$. For $h\in\mathbb{R}^n$ let
$$
\Omega^h=\{x\in\Omega:x+th\in\Omega\text{ for all }t\in[0,1]\}.
$$
This set is open, because the segments from $x$ to $x+h$ are compact, and it contains all points of $\Omega$ whose distance to $\mathbb{R}^n\setminus\Omega$ is greater than $|h|$. Here the distance to the empty set is $\infty$. A set $\omega$ is *compactly contained* in $\Omega$, written $\omega\Subset\Omega$, if its closure in $\mathbb{R}^n$ is a compact subset of $\Omega$. So for $\omega\Subset\Omega$ we have
$\omega\subseteq\Omega^h$ if $|h|$ is small enough. For $\Omega=\mathbb{R}^n$ we have $\Omega^h=\mathbb{R}^n$ for all $h$.

## Rules for difference quotients

:::{prf:definition} Difference quotient
:label: def-difference-quotient

Let $u\colon\Omega\to\mathbb{R}$ be a function, $1\le i\le n$, and let $h\ne0$ be a real number. The *difference quotient* of $u$ in the direction $e_i$ with step $h$ is the function
$$
D_i^hu(x)=\frac{u(x+he_i)-u(x)}h\qquad\text{on }\Omega^{he_i}.
$$
:::

:::{prf:proposition} Rules for difference quotients
:label: prop-difference-quotient-rules

Let $1\le i\le n$ and let $h\ne0$ be a real number.

1. For $u,v\colon\Omega\to\mathbb{R}$ and $x\in\Omega^{he_i}$ we have $D_i^h(uv)(x)=u(x+he_i)\,D_i^hv(x)+D_i^hu(x)\,v(x)$.
1. (Summation by parts) Let $1\le p\le\infty$, let $u\in L^p(\Omega)$, and let $\varphi\in L^{p'}(\mathbb{R}^n)$ vanish outside $\Omega^{he_i}$. Then $D_i^{-h}\varphi$ vanishes outside $\Omega$, and
   $$
   \int_{\Omega^{he_i}}(D_i^hu)\,\varphi\,dx=-\int_\Omega u\,D_i^{-h}\varphi\,dx.
   $$
1. If a locally integrable function $u$ on $\Omega$ has an $\alpha$-th weak derivative, then $D_i^h(\partial^\alpha u)$ is the $\alpha$-th weak derivative of $D_i^hu$ on $\Omega^{he_i}$.

:::

:::{prf:proof}
(1) We have $u(x+he_i)v(x+he_i)-u(x)v(x)=u(x+he_i)\bigl(v(x+he_i)-v(x)\bigr)+\bigl(u(x+he_i)-u(x)\bigr)v(x)$.

(2) If $\varphi(x-he_i)\ne0$, then $x-he_i\in\Omega^{he_i}$ and so $x\in\Omega$. This shows the first claim. All products below are integrable by Hölder's inequality. We substitute $x-he_i$ for $x$ and get $\int_{\Omega^{he_i}}u(x+he_i)\,\varphi(x)\,dx=\int_\Omega u(x)\,\varphi(x-he_i)\,dx$. So the left-hand side of the claim is
$$
\frac1h\int_\Omega u(x)\,\bigl(\varphi(x-he_i)-\varphi(x)\bigr)\,dx=-\int_\Omega u\,D_i^{-h}\varphi\,dx.
$$

(3) By the same substitution in the definition of the weak derivative $x\mapsto(\partial^\alpha u)(x+he_i)$ is the $\alpha$-th weak derivative of $x\mapsto u(x+he_i)$ on $\Omega^{he_i}$. So the claim follows from {prf:ref}`prop-higher-weak-derivative-properties`(1).
:::

## Increments and weak derivatives

:::{prf:lemma} Increments as integrals
:label: lem-weak-derivative-increments

Let $h\in\mathbb{R}^n$, and let $u$ and $g$ be locally integrable functions on $\Omega$ with
$$
\int_\Omega u\,(h\cdot\nabla\varphi)\,dx=-\int_\Omega g\,\varphi\,dx\qquad\text{for all }\varphi\in C_c^\infty(\Omega).
$$
Then for almost every $x\in\Omega^h$ the function $t\mapsto g(x+th)$ is integrable on $[0,1]$, and
$$
u(x+h)-u(x)=\int_0^1g(x+th)\,dt.
$$
:::

If $u$ is weakly differentiable, the hypothesis holds for every $h$ with $g=h\cdot\nabla u$. If $u$ has only an $i$-th weak partial derivative, it holds for $h=se_i$ with $s\in\mathbb{R}$ and $g=s\,\partial_iu$.

:::{prf:proof}
Let $K\subseteq\Omega^h$ be compact. It is enough to prove the claim for almost every $x\in K$, because $\Omega^h$ is a countable union of compact sets. The set $L=\{x+th:x\in K,\ 0\le t\le1\}$ is a compact subset of $\Omega$. We choose a compact set $L'\subseteq\Omega$ and $\varepsilon_0>0$ such that $L'$ contains all points at distance at most $\varepsilon_0$ from $L$. Let $\bar u$ and $\bar g$ be
the functions on $\mathbb{R}^n$ that agree with $u$ and $g$ on $L'$ and vanish outside $L'$; they are integrable. For $0<\varepsilon<\varepsilon_0$ let $u_\varepsilon=\varrho_\varepsilon*\bar u$ and $g_\varepsilon=\varrho_\varepsilon*\bar g$. For $x$ in a neighbourhood of $L$ the function $\varphi(y)=\varrho_\varepsilon(x-y)$ is a test function on $\Omega$ that vanishes
outside $L'$, with $h\cdot\nabla\varphi(y)=-(h\cdot\nabla\varrho_\varepsilon)(x-y)$. So the hypothesis and {prf:ref}`lem-mollification`(1) give $h\cdot\nabla u_\varepsilon(x)=g_\varepsilon(x)$. Hence for all $x\in K$
$$
u_\varepsilon(x+h)-u_\varepsilon(x)=\int_0^1\frac{d}{dt}\,u_\varepsilon(x+th)\,dt=\int_0^1g_\varepsilon(x+th)\,dt.
$$
For $\varepsilon\to0$ we have $u_\varepsilon\to\bar u$ and $g_\varepsilon\to\bar g$ in $L^1(\mathbb{R}^n)$ by {prf:ref}`lem-mollification`(3). So the left-hand side tends to $u(x+h)-u(x)$ in $L^1(K)$. By an exchange of the integrals
$$
\int_K\int_0^1|g_\varepsilon(x+th)-g(x+th)|\,dt\,dx\le\int_0^1\int_L|g_\varepsilon-g|\,dy\,dt\to0.
$$
In particular $t\mapsto g(x+th)$ is integrable on $[0,1]$ for almost every $x\in K$, and the right-hand side tends to $\int_0^1g(x+th)\,dt$ in $L^1(K)$.
:::

:::{prf:theorem} Estimate and convergence of difference quotients
:label: thm-difference-quotient-bound

Let $1\le p\le\infty$, and let $u$ be a locally integrable function on $\Omega$ that has an $i$-th weak partial derivative $\partial_iu\in L^p(\Omega)$.

1. We have $\|D_i^hu\|_{L^p(\Omega^{he_i})}\le\|\partial_iu\|_{L^p(\Omega)}$ for all real numbers $h\ne0$.
1. If $p<\infty$, then $\|D_i^hu-\partial_iu\|_{L^p(\Omega^{he_i})}\to0$ for $h\to0$.

:::

:::{prf:proof}
Let $g$ be the function on $\mathbb{R}^n$ that is equal to $\partial_iu$ on $\Omega$ and to $0$ elsewhere. By {prf:ref}`lem-weak-derivative-increments` for the vector $he_i$ we have
$$
D_i^hu(x)=\int_0^1g(x+the_i)\,dt\qquad\text{for almost every }x\in\Omega^{he_i}.
$$

(1) By Minkowski's inequality for integrals the norm of the right-hand side in $L^p(\Omega^{he_i})$ is at most $\int_0^1\|g(\cdot+the_i)\|_p\,dt=\|g\|_p$.

(2) In the same way
$$
\|D_i^hu-\partial_iu\|_{L^p(\Omega^{he_i})}\le\int_0^1\|g(\cdot+the_i)-g\|_p\,dt\le\sup_{|y|\le|h|}\|g(\cdot+y)-g\|_p.
$$
The right-hand side tends to $0$ for $h\to0$. This is clear if $g$ is replaced by a test function $\psi$ on $\mathbb{R}^n$, because $\psi$ is uniformly continuous with compact support. For $\delta>0$ there is a test function $\psi$ with $\|g-\psi\|_p\le\delta$ ({prf:ref}`lem-mollification`(4)), and then $\|g(\cdot+y)-g\|_p\le2\delta+\|\psi(\cdot+y)-\psi\|_p$.
:::

## The criterion for weak derivatives

:::{prf:theorem} Bounded difference quotients
:label: thm-difference-quotient-criterion

Let $1<p\le\infty$, $u\in L^p(\Omega)$, $1\le i\le n$, and $M\ge0$. Let $(h_k)$ be a sequence of real numbers $h_k\ne0$ with $h_k\to0$ such that for every open set $\omega\Subset\Omega$
$$
\|D_i^{h_k}u\|_{L^p(\omega)}\le M\qquad\text{for all sufficiently large }k.
$$
Then $u$ has an $i$-th weak partial derivative on $\Omega$, and $\|\partial_iu\|_{L^p(\Omega)}\le M$.
:::

:::{prf:proof}
Let $\varphi\in C_c^\infty(\Omega)$, and let $\omega\Subset\Omega$ be an open set that contains the support of $\varphi$. For large $k$ we have $\omega\subseteq\Omega^{h_ke_i}$, and by {prf:ref}`prop-difference-quotient-rules`(2) and Hölder's inequality
$$
\Bigl|\int_\Omega u\,D_i^{-h_k}\varphi\,dx\Bigr|=\Bigl|\int_\omega(D_i^{h_k}u)\,\varphi\,dx\Bigr|\le M\,\|\varphi\|_{p'}.
$$
For $k\to\infty$ the functions $D_i^{-h_k}\varphi$ converge uniformly to $\partial_i\varphi$, and for large $k$ they vanish outside a common compact subset of $\Omega$. So $|\int_\Omega u\,\partial_i\varphi\,dx|\le M\,\|\varphi\|_{p'}$. As $p'<\infty$, the test functions are dense in $L^{p'}(\Omega)$ ({prf:ref}`lem-mollification`(4)), so the linear functional $\varphi\mapsto-\int_\Omega u\,\partial_i\varphi\,dx$
extends to a bounded linear functional on $L^{p'}(\Omega)$ of norm at most $M$. By {prf:ref}`thm-lp-duals` there is $g\in L^p(\Omega)$ with $\|g\|_p\le M$ and $-\int_\Omega u\,\partial_i\varphi\,dx=\int_\Omega g\,\varphi\,dx$ for all $\varphi\in C_c^\infty(\Omega)$. This means that $g=\partial_iu$.
:::

Together with {prf:ref}`thm-difference-quotient-bound`(1) this shows that for $1<p\le\infty$ a function $u\in L^p(\Omega)$ belongs to $W^{1,p}(\Omega)$ if and only if the norms $\|D_i^hu\|_{L^p(\Omega^{he_i})}$ are bounded for $i=1,\dots,n$ and all $h\ne0$. For such a function $u$ and $1\le i\le n$
$$
\|\partial_iu\|_p=\sup_{h\ne0}\|D_i^hu\|_{L^p(\Omega^{he_i})}=\lim_{h\to0}\|D_i^hu\|_{L^p(\Omega^{he_i})}.
$$
For {prf:ref}`thm-difference-quotient-criterion` applies with every number $M$ that is greater than the limit inferior of the norms for $h\to0$.

:::{prf:corollary} Translations
:label: cor-sobolev-translation-criterion

Let $1\le p\le\infty$ and $u\in L^p(\Omega)$.

1. If $u\in W^{1,p}(\Omega)$, then $\|u(\cdot+h)-u\|_{L^p(\Omega^h)}\le|h|\,\|\nabla u\|_p$ for all $h\in\mathbb{R}^n$.
1. Let $p>1$, and suppose that there is a constant $C$ with $\|u(\cdot+h)-u\|_{L^p(\omega)}\le C\,|h|$ for all open sets $\omega\Subset\Omega$ and all $h\in\mathbb{R}^n$ with $|h|<\operatorname{dist}(\omega,\mathbb{R}^n\setminus\Omega)$. Then $u\in W^{1,p}(\Omega)$, and $\|\partial_iu\|_p\le C$ for all $i$.

:::

:::{prf:proof}
(1) By {prf:ref}`lem-weak-derivative-increments` with $g=h\cdot\nabla u$ and by Minkowski's inequality for integrals the left-hand side is at most $\|h\cdot\nabla u\|_p\le|h|\,\|\nabla u\|_p$.

(2) This is {prf:ref}`thm-difference-quotient-criterion` for $M=C$.
:::

:::{prf:corollary} Difference quotients in Sobolev spaces of higher order
:label: cor-difference-quotients-higher-order

Let $k\ge0$ and $1<p\le\infty$. A function $u\in W^{k,p}(\Omega)$ belongs to $W^{k+1,p}(\Omega)$ if and only if there is a constant $M$ with $\|D_i^hu\|_{W^{k,p}(\Omega^{he_i})}\le M$ for $i=1,\dots,n$ and all real numbers $h\ne0$ for which $\Omega^{he_i}$ is not empty.
:::

:::{prf:proof}
For $|\alpha|\le k$ we have $\partial^\alpha D_i^hu=D_i^h\partial^\alpha u$ by {prf:ref}`prop-difference-quotient-rules`(3). If $u\in W^{k+1,p}(\Omega)$, then $\|D_i^h\partial^\alpha u\|_p\le\|\partial_i\partial^\alpha u\|_p$ by {prf:ref}`thm-difference-quotient-bound`(1). Conversely, if the constant $M$ exists, then by
{prf:ref}`thm-difference-quotient-criterion` the functions $\partial^\alpha u$ with $|\alpha|\le k$ have weak partial derivatives in $L^p(\Omega)$. So $u\in W^{k+1,p}(\Omega)$ by {prf:ref}`prop-higher-weak-derivative-properties`(2).
:::

:::{prf:example} The case $p=1$
:label: ex-difference-quotients-l1

{prf:ref}`thm-difference-quotient-criterion` does not hold for $p=1$. Let $u$ be the indicator function of $[0,1]$ on $\mathbb{R}$. For $0<|h|\le1$ the function $|D_1^hu|$ is equal to $1/|h|$ on two intervals of length $|h|$ and to $0$ elsewhere, up to a null set. So $\|D_1^hu\|_1=2$. If $u$ had a weak derivative $g$, then $g$ would vanish almost everywhere, because $u$ is constant on
each of the three intervals of $\mathbb{R}\setminus\{0,1\}$. So $u$ would be constant almost everywhere by {prf:ref}`cor-zero-weak-gradient`, which is not the case.
:::

## Products with functions that have bounded derivatives

The coefficients of a differential equation often have only finitely many derivatives. The following rule generalises {prf:ref}`prop-sobolev-smooth-multiplication`.

:::{prf:proposition} Products with functions in $W^{k,\infty}(\Omega)$
:label: prop-bounded-derivative-multiplication

Let $1\le p\le\infty$.

1. Let $a\in L^\infty(\Omega)$ and $u\in L^p(\Omega)$ have $i$-th weak partial derivatives $\partial_ia\in L^\infty(\Omega)$ and $\partial_iu\in L^p(\Omega)$. Then $a\,\partial_iu+u\,\partial_ia$ is the $i$-th weak partial derivative of $au$.
1. Let $k\ge0$, $a\in W^{k,\infty}(\Omega)$, and $u\in W^{k,p}(\Omega)$. Then $au\in W^{k,p}(\Omega)$, and $\|au\|_{k,p}\le C\,\|a\|_{k,\infty}\,\|u\|_{k,p}$ with a constant $C$ that depends only on $n$ and $k$.
1. Let $k\ge0$, and let $a\in W^{k,\infty}(\Omega)$ satisfy $a\ge\lambda$ almost everywhere for a number $\lambda>0$. Then $1/a\in W^{k,\infty}(\Omega)$, and $\|1/a\|_{k,\infty}$ is bounded by a constant that depends only on $n$, $k$, $\lambda$, and $\|a\|_{k,\infty}$.

:::

:::{prf:proof}
(1) Let $\varphi\in C_c^\infty(\Omega)$, and let $\zeta$ be a test function on $\Omega$ that is equal to $1$ on a neighbourhood of the support of $\varphi$. The function $\zeta a$, extended by zero, has the $i$-th weak partial derivative $\zeta\,\partial_ia+a\,\partial_i\zeta$ on $\mathbb{R}^n$. For if $\psi$ is a test function on $\mathbb{R}^n$, then
$$
\int_\Omega\zeta a\,\partial_i\psi\,dx=\int_\Omega a\,\bigl(\partial_i(\zeta\psi)-\psi\,\partial_i\zeta\bigr)\,dx=-\int_\Omega(\zeta\,\partial_ia+a\,\partial_i\zeta)\,\psi\,dx.
$$
Let $a_\varepsilon=\varrho_\varepsilon*(\zeta a)$. This function is infinitely differentiable, and $\partial_ia_\varepsilon=\varrho_\varepsilon*(\zeta\,\partial_ia+a\,\partial_i\zeta)$ ({prf:ref}`prop-higher-weak-derivative-properties`(6)). By {prf:ref}`lem-mollification`(2) and (3) the functions $a_\varepsilon$ and $\partial_ia_\varepsilon$ are bounded by a constant that does not depend on
$\varepsilon$, and for a sequence of numbers $\varepsilon\to0$ they converge almost everywhere to $\zeta a$ and to $\zeta\,\partial_ia+a\,\partial_i\zeta$, that is, to $a$ and $\partial_ia$ on the support of $\varphi$. The function $a_\varepsilon\varphi$ is a test function on $\Omega$, so by the definition of $\partial_iu$
$$
\int_\Omega a_\varepsilon u\,\partial_i\varphi\,dx=\int_\Omega u\,\bigl(\partial_i(a_\varepsilon\varphi)-\varphi\,\partial_ia_\varepsilon\bigr)\,dx=-\int_\Omega(a_\varepsilon\,\partial_iu+u\,\partial_ia_\varepsilon)\,\varphi\,dx.
$$
By dominated convergence the same holds with $a$ and $\partial_ia$ in the place of $a_\varepsilon$ and $\partial_ia_\varepsilon$.

(2) For $k=0$ this is clear. Let $k\ge1$, and let the claim hold for $k-1$. By (1) $au\in W^{1,p}(\Omega)$ with $\partial_i(au)=a\,\partial_iu+u\,\partial_ia$. By the claim for $k-1$ both terms belong to $W^{k-1,p}(\Omega)$ with a norm of at most $C\,\|a\|_{k,\infty}\,\|u\|_{k,p}$. So $au\in W^{k,p}(\Omega)$ with the estimate, by
{prf:ref}`prop-sobolev-higher-order-recursion`.

(3) For $k=0$ this is clear, because $0\le1/a\le1/\lambda$. Let $k\ge1$, and let the claim hold for $k-1$. Let $G(s)=1/s$ for $s\ge\lambda$ and $G(s)=2/\lambda-s/\lambda^2$ for $s<\lambda$. This function on $\mathbb{R}$ is continuously differentiable with bounded derivative. By {prf:ref}`lem-weak-chain-rule` the function $1/a=G\circ a$ is weakly differentiable with $\partial_i(1/a)=-(1/a)^2\,\partial_ia$. By the claim for
$k-1$ and by (2) this belongs to $W^{k-1,\infty}(\Omega)$ with a bound for the norm as claimed. So $1/a\in W^{k,\infty}(\Omega)$ by {prf:ref}`prop-sobolev-higher-order-recursion`.
:::

A bounded Lipschitz function on $\Omega$ belongs to $W^{1,\infty}(\Omega)$ ({prf:ref}`thm-sobolev-lipschitz`(2)). More generally $W^{k,\infty}(\Omega)$ contains the functions that are $k-1$ times continuously differentiable, such that all derivatives of orders at most $k-1$ are bounded and Lipschitz.

% history

Nirenberg used difference quotients in his lectures on elliptic equations, given in 1958 and
published in 1959. For periodic functions he shows by Fourier series that a bound for the
difference quotients in a Sobolev space, for all steps, gives one more derivative in $L^2$, and he
derives from this the differentiability of weak solutions {cite:p}`Nirenberg1959`. Brezis
attributes this method, which he calls the method of translations, to Nirenberg
{cite:p}`Brezis2011`.

In the book of Gilbarg and Trudinger the estimate of the difference quotients and the criterion
for $1<p<\infty$ are two lemmas, and the criterion is proved by weak compactness
{cite:p}`GilbargTrudinger2001`. Brezis states the criterion for translations and for
$1<p\le\infty$, with the proof by duality that is given here. He remarks that for $p=1$ the
condition describes the functions of bounded variation {cite:p}`Brezis2011`.

% formalisation-note

Several results of this page are formalised in Tau Ceti by the Tau Ceti contributors, in the folder `TauCeti/Analysis/Sobolev`: {prf:ref}`lem-weak-derivative-increments` and the estimate of {prf:ref}`thm-difference-quotient-bound` in `WeakDeriv/Translation/DifferenceQuotient.lean` and `W1p/DifferenceQuotient.lean`,
{prf:ref}`thm-difference-quotient-criterion` for $p=2$ in `DifferenceQuotient.lean`, and the products with functions whose weak derivatives are bounded in `Wkp/InfinityMultiplication.lean`.
