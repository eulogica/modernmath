(sec-polynomial-approximation-sobolev)=
# Approximation by polynomials in Sobolev spaces

A function on a connected open set whose derivatives of order $k$ vanish is a polynomial of degree less than $k$. If the derivatives of order $k$ are small in $L^p$, the function is close to such a polynomial, in the norm of $W^{k,p}(\Omega)$, provided that $\Omega$ is bounded, connected, and regular enough. For $k=1$ this is the Poincaré–Wirtinger inequality, in which the
polynomial is a mean value. For a ball or a cube of diameter $d$ the error in $L^p$ is at most a constant times $d^k$ times the norm of the derivatives of order $k$. This is the reason why functions with many derivatives can be approximated well by piecewise polynomial functions on fine subdivisions, and estimates of this kind are used for this purpose in numerical analysis.

This page contains:

* the functions whose derivatives of order $k$ vanish ({prf:ref}`prop-vanishing-higher-derivatives`);
* the polynomial whose derivatives have the same means as those of a given function ({prf:ref}`lem-polynomial-prescribed-means`);
* the approximation theorem for convex sets and for Lipschitz domains, and its form for operators that vanish on polynomials ({prf:ref}`thm-polynomial-approximation-sobolev`), with the error of linear interpolation as an example ({prf:ref}`ex-linear-interpolation-error`).

**Conventions.** The conventions are those of [](#sec-sobolev-spaces) and [](#sec-sobolev-spaces-higher-order). For $k\ge1$ let $\mathcal P_{<k}$ be the vector space of the polynomial functions on $\mathbb{R}^n$ of degree less than $k$. The functions $x^\alpha$ with $|\alpha|<k$ form a basis of it. As in [](#sec-morrey-inequality), $\omega_n$ is the
measure of the unit ball of $\mathbb{R}^n$, $|S|$ is the measure of a set $S$, and $u_S$ is the mean of $u$ over $S$.

:::{prf:proposition} Vanishing derivatives of order $k$
:label: prop-vanishing-higher-derivatives

Let $\Omega$ be connected, let $k\ge1$, and let $u$ be a $k$ times weakly differentiable function on $\Omega$ with $\partial^\alpha u=0$ almost everywhere for all $|\alpha|=k$. Then $u$ is equal almost everywhere on $\Omega$ to a polynomial of degree less than $k$.
:::

:::{prf:proof}
We use induction on $k$. For $k=1$ this is {prf:ref}`cor-zero-weak-gradient`. Let $k\ge2$. For $|\alpha|=k-1$ the function $\partial^\alpha u$ has weak gradient $0$ ({prf:ref}`prop-higher-weak-derivative-properties`(2)), so it is equal almost everywhere to a constant $c_\alpha$. Let $Q(x)=\sum_{|\alpha|=k-1}c_\alpha x^\alpha/\alpha!$. For $|\alpha|=|\beta|=k-1$
the derivative $\partial^\beta(x^\alpha/\alpha!)$ is $1$ if $\alpha=\beta$ and $0$ otherwise. So $\partial^\beta(u-Q)=0$ almost everywhere for all $|\beta|=k-1$. By the induction hypothesis $u-Q$ is equal almost everywhere to a polynomial of degree less than $k-1$.
:::

:::{prf:lemma} Polynomials with prescribed means of the derivatives
:label: lem-polynomial-prescribed-means

Let $S\subseteq\Omega$ be a bounded measurable set with $|S|>0$, let $k\ge1$, and let $u$ be a $k-1$ times weakly differentiable function on $\Omega$ whose derivatives $\partial^\beta u$ with $|\beta|<k$ are integrable on $S$.

1. There is exactly one polynomial $P_ku\in\mathcal P_{<k}$ with
   $$
   \int_S\partial^\beta(u-P_ku)\,dx=0\qquad\text{for all }|\beta|<k.
   $$
1. The polynomial $P_ku$ depends linearly on $u$. If $u\in\mathcal P_{<k}$, then $P_ku=u$. For $|\beta|<k$ we have $\partial^\beta(P_ku)=P_{k-|\beta|}(\partial^\beta u)$.

:::

:::{prf:proof}
(1) Let $M$ be the number of multi-indices of order less than $k$. The linear map $\mathcal P_{<k}\to\mathbb{R}^M$ with $P\mapsto\bigl(\int_S\partial^\beta P\,dx\bigr)_{|\beta|<k}$ is a map between spaces of the same dimension. It is injective. For let $P\ne0$ have the degree $l<k$. Then $P$ contains a monomial $x^\beta$ with $|\beta|=l$ and a coefficient $c\ne0$,
and $\partial^\beta P$ is the constant $c\,\beta!$, so $\int_S\partial^\beta P\,dx=c\,\beta!\,|S|\ne0$. Hence the map is bijective, and $P_ku$ is the polynomial that is mapped to $\bigl(\int_S\partial^\beta u\,dx\bigr)_{|\beta|<k}$.

(2) The first two claims are clear from (1). For the last one let $Q=\partial^\beta(P_ku)$, which has degree less than $k-|\beta|$. For $|\gamma|<k-|\beta|$ we have $\int_S\partial^\gamma(\partial^\beta u-Q)\,dx=\int_S\partial^{\beta+\gamma}(u-P_ku)\,dx=0$ ({prf:ref}`prop-higher-weak-derivative-properties`(2)), so $Q=P_{k-|\beta|}(\partial^\beta u)$ by the uniqueness in (1).
:::

:::{prf:theorem} Approximation by polynomials
:label: thm-polynomial-approximation-sobolev

Let $\Omega$ be bounded, let $S\subseteq\Omega$ be a measurable set with $|S|>0$, let $k\ge1$ and $1\le p\le\infty$, and let $P_ku$ be the polynomial of {prf:ref}`lem-polynomial-prescribed-means` for the set $S$.

1. Let $\Omega$ be convex with diameter $d$, and let $\kappa=\omega_nd^n/|S|$. There is a constant $C$ that depends only on $n$ and $k$ such that
   $$
   |u-P_ku|_{j,p}\le C\,(\kappa d)^{k-j}\,|u|_{k,p}\qquad\text{for all }u\in W^{k,p}(\Omega)\text{ and }0\le j\le k.
   $$
1. Let $\Omega$ be a connected Lipschitz domain. There is a constant $C$ such that
   $$
   \|u-P_ku\|_{k,p}\le C\,|u|_{k,p}\qquad\text{for all }u\in W^{k,p}(\Omega).
   $$
1. Let $\Omega$ and $C$ be as in (2), let $Y$ be a normed space, and let $T\colon W^{k,p}(\Omega)\to Y$ be a bounded operator with $TP=0$ for all $P\in\mathcal P_{<k}$. Then $\|Tu\|\le C\,\|T\|\,|u|_{k,p}$ for all $u\in W^{k,p}(\Omega)$.

:::

:::{prf:proof}
As $\Omega$ is bounded, the functions in $L^p(\Omega)$ are integrable on $S$, and polynomials belong to $W^{k,p}(\Omega)$. Let $w=u-P_ku$. For $|\beta|=j<k$ the function $\partial^\beta w$ belongs to $W^{1,p}(\Omega)$ ({prf:ref}`prop-sobolev-higher-order-recursion`), and its mean over $S$ is $0$. So the Poincaré–Wirtinger inequality gives
$$
\|\partial^\beta w\|_p\le C_0\,\|\nabla\partial^\beta w\|_p\le C_0\,|w|_{j+1,p}.
$$
In (1) we can take $C_0=\omega_nd^{n+1}/|S|=\kappa d$ ({prf:ref}`thm-poincare-wirtinger-inequality`), and in (2) there is such a constant by {prf:ref}`thm-poincare-wirtinger-lipschitz`. We sum over the multi-indices $\beta$ of order $j$ and get $|w|_{j,p}\le N_jC_0\,|w|_{j+1,p}$, where $N_j$ is their number. By applying this for $j,j+1,\dots,k-1$ we get
$|w|_{j,p}\le N_j\cdots N_{k-1}\,C_0^{k-j}\,|w|_{k,p}$. The derivatives of order $k$ of $P_ku$ vanish, so $|w|_{k,p}=|u|_{k,p}$. This proves (1), and (2) follows from $\|w\|_{k,p}\le\sum_{j\le k}|w|_{j,p}$.

(3) As $T$ vanishes on $P_ku$, we have $\|Tu\|=\|T(u-P_ku)\|\le\|T\|\,\|u-P_ku\|_{k,p}$.
:::

If $\Omega$ is a ball or a cube and $S=\Omega$, the number $\kappa$ depends only on $n$. So the distance from $u$ to the polynomials of degree less than $k$ in $L^p(\Omega)$ is at most $C\,d^k\,|u|_{k,p}$, with a constant that depends only on $n$ and $k$. By (2) the seminorm $|\cdot|_{k,p}$ defines a norm on the quotient space
$W^{k,p}(\Omega)/\mathcal P_{<k}$ that is equivalent to the quotient norm.

:::{prf:example} Error of linear interpolation
:label: ex-linear-interpolation-error

Let $1\le p\le\infty$. A function $u\in W^{2,p}(a,b)$ on a bounded interval has a continuous representative on $[a,b]$ ({prf:ref}`thm-sobolev-one-variable`(2)). Let $Lu$ be the polynomial of degree at most $1$ with the same values as $u$ at $a$ and $b$. There is a constant $C$ that depends only on $p$ such that
$$
\|u-Lu\|_p\le C\,(b-a)^2\,\|u''\|_p\qquad\text{and}\qquad\|u'-(Lu)'\|_p\le C\,(b-a)\,\|u''\|_p.
$$
For the interval $(0,1)$ the values at $0$ and $1$ are bounded functionals on $W^{1,p}(0,1)$ by {prf:ref}`thm-sobolev-one-variable`(3). So the maps $u\mapsto u-Lu$ and $u\mapsto u'-(Lu)'$ from $W^{2,p}(0,1)$ to $L^p(0,1)$ are bounded operators. They vanish on the polynomials of degree at most $1$, and the claim is
{prf:ref}`thm-polynomial-approximation-sobolev`(3) for $k=2$. For a general interval let $h=b-a$ and $v(t)=u(a+ht)$ for $0<t<1$. Then $(Lv)(t)=(Lu)(a+ht)$, $v'(t)=h\,u'(a+ht)$, and $v''(t)=h^2\,u''(a+ht)$. We insert this into the inequalities for $v$, in which every norm is $h^{-1/p}$ times the norm of the corresponding function on $(a,b)$.

If $[a,b]$ is divided into intervals of length at most $h$, the piecewise linear function that agrees with $u\in W^{2,p}(a,b)$ at the points of division therefore differs from $u$ in $L^p(a,b)$ by at most $C\,h^2\,\|u''\|_p$.
:::

% history

Deny and Lions considered in 1954, for a connected open set and an integer $m$, the space of the
distributions whose derivatives of order $m$ belong to a given space. They observed that the
distributions whose derivatives of order $m$ vanish are the polynomials of degree at most $m-1$,
and they proved that the quotient of the space by these polynomials is complete
{cite:p}`DenyLions1954`.

Bramble and Hilbert showed in 1970 that, on a bounded domain with a strong cone property, the seminorm $|u|_{k,p}$ is equivalent
to the norm of the quotient of $W^{k,p}(\Omega)$ by the polynomials of degree less than $k$. For this they used the polynomial of
{prf:ref}`lem-polynomial-prescribed-means`, which they quoted from a book of Morrey. They deduced a bound for the linear
functionals that vanish on these polynomials, in order to estimate errors of approximation (p. 114 of {cite}`BrambleHilbert1970`).
The polynomial and the proof of
{prf:ref}`thm-polynomial-approximation-sobolev`(1) by repeated use of an inequality for functions
with mean value zero are taken from a note of Verfürth. He constructed the polynomial by a
recursion that begins with the terms of highest degree. His aim was to obtain explicit constants
that do not depend on the shape of a convex set, for use in error estimates for the finite element
method, and he treated also sets that are star-shaped with respect to a point
{cite:p}`Verfurth1999`.

% formalisation-note

The vanishing derivatives of order $k$ and forms of the approximation theorem are formalised in Tau Ceti, in the folder `TauCeti/Analysis/Sobolev`, by the Tau Ceti contributors. The functions whose derivatives of order $k$ vanish are in `Wkp/Kernel.lean` and `Wkp/Polynomial.lean`. The approximation on bounded connected Lipschitz domains is in `LipschitzDomain/Wkp/DenyLions.lean`, under the
names of Deny and Lions. The approximation on bounded open sets that are star-shaped with respect to the points of a ball is in `Wkp/BrambleHilbert.lean`, under the names of Bramble and Hilbert and with averaged Taylor polynomials in the place of the polynomials $P_ku$. The last file contains the form for operators that vanish on polynomials.
