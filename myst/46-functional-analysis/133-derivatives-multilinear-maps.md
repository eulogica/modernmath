(sec-derivatives-multilinear-maps)=
# Derivatives of multilinear maps

The Fréchet derivative of a map between normed spaces at a point is the operator that approximates the map there to first order. Bounded
multilinear maps are smooth, and their derivatives of all orders are given by explicit sums. This page defines the derivatives of a map
between normed spaces, proves the rules that are needed here, and computes the derivatives of bounded multilinear maps and of the
homogeneous polynomials that they define. A symmetric multilinear map is determined by its polynomial, by the polarization formula.

This page contains the following statements.

* {prf:ref}`def-frechet-derivative`: the Fréchet derivative, and derivatives of higher order.
* {prf:ref}`prop-frechet-derivative-rules`: uniqueness, continuity, and the chain rule.
* {prf:ref}`thm-derivative-multilinear-map`: the derivative of a bounded multilinear map.
* {prf:ref}`thm-higher-derivatives-multilinear`: its derivatives of higher order.
* {prf:ref}`cor-derivatives-homogeneous-polynomial`: homogeneous polynomials.
* {prf:ref}`prop-multilinear-polarization`: the polarization formula.

Throughout, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and all spaces are normed spaces over $\mathbb{F}$. A finite product of normed
spaces has the maximum norm. The spaces $L(E_1,\dots,E_n;F)$ and $L^n(E;F)$ of bounded multilinear maps and their norms are those of
{prf:ref}`def-bounded-multilinear-map`, and $L^0(E;F)=F$. We set $0^0=1$.

:::{prf:definition} Fréchet derivative
:label: def-frechet-derivative

Let $E$ and $F$ be normed spaces, $W\subseteq E$ an open set, $g\colon W\to F$ a map, and $x\in W$. The map $g$ is *Fréchet
differentiable* at $x$ if there is an operator $T\in B(E,F)$ such that

$$
\lim_{h\to0,\,h\neq0}\frac{\|g(x+h)-g(x)-Th\|}{\|h\|}=0.
$$

There is at most one such $T$. It is the *Fréchet derivative* of $g$ at $x$, and it is denoted by $Dg(x)$.

The derivatives of higher order are defined by induction. Let $D^0g=g$. If $D^kg\colon W\to L^k(E;F)$ is defined and Fréchet
differentiable at every point of $W$, then $D^{k+1}g\colon W\to L^{k+1}(E;F)$ is the map with

$$
D^{k+1}g(x)(h_0,h_1,\dots,h_k)=\bigl(D(D^kg)(x)h_0\bigr)(h_1,\dots,h_k).
$$

This uses the isometric isomorphism of $B(E,L^k(E;F))$ and $L^{k+1}(E;F)$ in {prf:ref}`thm-multilinear-currying`. The map $g$ is
*smooth* if $D^kg$ is defined for all $k$.
:::

That $T$ is unique is shown in {prf:ref}`prop-frechet-derivative-rules`(1).

:::{prf:proposition} Rules for the derivative
:label: prop-frechet-derivative-rules

Let $E$, $F$, $G$, and $X$ be normed spaces, $W\subseteq E$ an open set, $g\colon W\to F$ a map, and $x\in W$.

1. There is at most one operator $T$ as in {prf:ref}`def-frechet-derivative`. If $g$ is Fréchet differentiable at $x$, then
   $\frac1t(g(x+th)-g(x))\to Dg(x)h$ as $t\to0$, $t\neq0$, for every $h\in E$.
1. If $g$ is Fréchet differentiable at $x$, then $g$ is continuous at $x$.
1. An operator $T\in B(E,F)$ is smooth, with $DT(x)=T$ for all $x\in E$ and $D^kT=0$ for $k\geq2$. If $g_1$ and $g_2$ are Fréchet
   differentiable at $x$, then so is $g_1+g_2$, and $D(g_1+g_2)(x)=Dg_1(x)+Dg_2(x)$.
1. Let $V\subseteq F$ be an open set with $g(W)\subseteq V$, and let $p\colon V\to G$ be a map. If $g$ is Fréchet differentiable at $x$
   and $p$ is Fréchet differentiable at $g(x)$, then $p\circ g$ is Fréchet differentiable at $x$, and $D(p\circ g)(x)=Dp(g(x))\,Dg(x)$.
1. Let $W=E$, let $g$ be smooth, and let $u\in B(X,E)$. Then $g\circ u$ is smooth, and
   $D^k(g\circ u)(y)(h_1,\dots,h_k)=D^kg(uy)(uh_1,\dots,uh_k)$ for all $k\geq1$ and $y,h_1,\dots,h_k\in X$.
:::

:::{prf:proof}
(1) Let $T$ be as in {prf:ref}`def-frechet-derivative`, and let $h\neq0$. For $t\to0$ we have
$\|\frac1t(g(x+th)-g(x))-Th\|=\|h\|\cdot\|g(x+th)-g(x)-T(th)\|/\|th\|\to0$. So $Th$ is determined by $g$. (2) For $h$ near $0$ we have
$\|g(x+h)-g(x)\|\leq\|Dg(x)h\|+\|h\|\leq(\|Dg(x)\|+1)\|h\|$. (3) We have $T(x+h)-T(x)-Th=0$, so $DT(x)=T$. The map $DT$ is constant, and
constant maps have the derivative $0$. The claim on sums follows from the triangle inequality.

(4) Let $T=Dg(x)$ and $S=Dp(g(x))$. Write $g(x+h)=g(x)+Th+r(h)$ and $p(g(x)+v)=p(g(x))+Sv+s(v)$, where $\|r(h)\|/\|h\|\to0$ as $h\to0$ and
$\|s(v)\|\leq\varepsilon(\|v\|)\|v\|$ with a nondecreasing function $\varepsilon$ such that $\varepsilon(t)\to0$ as $t\to0$. With
$v=Th+r(h)$ we obtain

$$
p(g(x+h))-p(g(x))-STh=Sr(h)+s(v).
$$

For $h$ near $0$ we have $\|v\|\leq(\|T\|+1)\|h\|$. So the norm of the right-hand side is at most
$\|S\|\,\|r(h)\|+\varepsilon((\|T\|+1)\|h\|)(\|T\|+1)\|h\|$, and its quotient by $\|h\|$ tends to $0$.

(5) For $f\in L^k(E;F)$ let $u^*f(h_1,\dots,h_k)=f(uh_1,\dots,uh_k)$. By {prf:ref}`prop-multilinear-composition` this defines an
operator $u^*\colon L^k(E;F)\to L^k(X;F)$, and the claim is that $D^k(g\circ u)=u^*\circ D^kg\circ u$. This is clear for $k=0$. If it
holds for $k$, then by (3) and (4) the derivative of $D^k(g\circ u)$ at $y$ is $h_0\mapsto u^*\bigl(D(D^kg)(uy)(uh_0)\bigr)$. So the claim
holds for $k+1$.
:::

By (1) the Fréchet derivative is also the Gâteaux derivative ({prf:ref}`def-gateaux-derivative`) if the scalars are real and the
spaces are complete.

:::{prf:theorem} The derivative of a multilinear map
:label: thm-derivative-multilinear-map

Let $f\in L(E_1,\dots,E_n;F)$, and let $E=E_1\times\dots\times E_n$ with the maximum norm. Then $f\colon E\to F$ is Fréchet differentiable
at every point $x\in E$, with

$$
Df(x)h=\sum_{i=1}^nf(x_1,\dots,x_{i-1},h_i,x_{i+1},\dots,x_n)\qquad(h\in E),
$$

and $\|Df(x)\|\leq n\|f\|\,\|x\|^{n-1}$. For all $x,h\in E$

$$
\|f(x+h)-f(x)-Df(x)h\|\leq\|f\|\sum_{k=2}^n\binom nk\|x\|^{n-k}\|h\|^k .
$$
:::

:::{prf:proof}
Let $Th$ be the sum in the first formula. The map $T$ is linear, and $\|Th\|\leq n\|f\|\,\|x\|^{n-1}\|h\|$. Since $f$ is linear in each
variable, $f(x+h)=\sum_Sf(z^S)$, where $S$ runs over the subsets of $\{1,\dots,n\}$, and $z^S_i=h_i$ for $i\in S$ and $z^S_i=x_i$ for
$i\notin S$. The term for $S=\emptyset$ is $f(x)$, and the terms for the sets with one element have the sum $Th$. If $S$ has $k$ elements,
then $\|f(z^S)\|\leq\|f\|\,\|x\|^{n-k}\|h\|^k$. This gives the last inequality. Its right-hand side divided by $\|h\|$ tends to $0$ as
$h\to0$. So $Df(x)=T$.
:::

For example, a bounded bilinear map $b\colon E\times G\to F$ has the derivative $Db(x,y)(h,k)=b(h,y)+b(x,k)$. If $g_1$ and $g_2$ are maps
into $E$ and $G$ that are Fréchet differentiable at $x$, the chain rule gives the product rule
$D\bigl(b(g_1,g_2)\bigr)(x)h=b(Dg_1(x)h,g_2(x))+b(g_1(x),Dg_2(x)h)$.

:::{prf:theorem} Derivatives of higher order
:label: thm-higher-derivatives-multilinear

Let $f\in L(E_1,\dots,E_n;F)$ and $E=E_1\times\dots\times E_n$. The map $f\colon E\to F$ is smooth. For $1\leq k\leq n$ and
$x,h^1,\dots,h^k\in E$

$$
D^kf(x)(h^1,\dots,h^k)=\sum_\tau f(z^\tau),
$$

where $\tau$ runs over the injective maps from $\{1,\dots,k\}$ to $\{1,\dots,n\}$, and $z^\tau\in E$ has the coordinates
$z^\tau_{\tau(a)}=h^a_{\tau(a)}$ for $1\leq a\leq k$ and $z^\tau_i=x_i$ for all $i$ that are not values of $\tau$. Moreover

$$
\|D^kf(x)\|\leq\frac{n!}{(n-k)!}\,\|f\|\,\|x\|^{n-k},
$$

and $D^kf=0$ for $k>n$.
:::

:::{prf:proof}
For an injective map $\tau$ let $f_\tau(x)(h^1,\dots,h^k)=f(z^\tau)$. Let $J$ be the set of all $i$ that are not values of $\tau$; it has
$n-k$ elements. The value $f_\tau(x)$ depends only on the $x_j$ with $j\in J$, and it is linear in each of them. By
{prf:ref}`thm-multilinear-currying` and {prf:ref}`prop-multilinear-composition`(2), applied to the coordinate projections
$E\to E_{\tau(a)}$, this defines a bounded multilinear map from $\prod_{j\in J}E_j$ to $L^k(E;F)$ of norm at most $\|f\|$. If
$J=\emptyset$, it is a constant.

We prove the formula by induction on $k$. For $k=1$ it is {prf:ref}`thm-derivative-multilinear-map`. Assume it for some $k<n$. By
{prf:ref}`thm-derivative-multilinear-map` and the chain rule for the coordinate projection $E\to\prod_{j\in J}E_j$, the map $f_\tau$ is
Fréchet differentiable, and $Df_\tau(x)h^0$ is the sum over all $j\in J$ of the maps that arise from $f_\tau(x)$ when $x_j$ is replaced by
$h^0_j$. The pairs $(\tau,j)$ with $j\in J$ correspond to the injective maps from $\{0,1,\dots,k\}$ to $\{1,\dots,n\}$, where $0$ is
mapped to $j$. So the sum over all $\tau$ gives the formula for $k+1$, with $h^0,\dots,h^k$ in place of $h^1,\dots,h^{k+1}$. For $k=n$ the
formula shows that $D^nf$ is constant, and hence $D^kf=0$ for $k>n$. There are $n!/(n-k)!$ injective maps $\tau$, and
$\|f(z^\tau)\|\leq\|f\|\,\|x\|^{n-k}\|h^1\|\cdots\|h^k\|$. This proves the inequality.
:::

:::{prf:corollary} Homogeneous polynomials
:label: cor-derivatives-homogeneous-polynomial

Let $f\in L^n(E;F)$ with $n\geq1$, and let $p(x)=f(x,\dots,x)$ for $x\in E$. The map $p\colon E\to F$ is smooth, $D^kp=0$ for $k>n$, and

$$
D^np(x)(h_1,\dots,h_n)=\sum_\sigma f(h_{\sigma(1)},\dots,h_{\sigma(n)})\qquad(x,h_1,\dots,h_n\in E),
$$

where $\sigma$ runs over the permutations of $\{1,\dots,n\}$. If $f$ is symmetric and $1\leq k\leq n$, then

$$
D^kp(x)(h_1,\dots,h_k)=\frac{n!}{(n-k)!}\,f(x,\dots,x,h_1,\dots,h_k),
$$

where $x$ occurs $n-k$ times.
:::

:::{prf:proof}
We have $p=f\circ u$ for the operator $u\colon E\to E^n$ with $u(x)=(x,\dots,x)$. By {prf:ref}`prop-frechet-derivative-rules`(5)
and {prf:ref}`thm-higher-derivatives-multilinear` the map $p$ is smooth, and $D^kp(x)(h_1,\dots,h_k)=\sum_\tau f(z^\tau)$, where
$z^\tau_{\tau(a)}=h_a$ and the other coordinates of $z^\tau$ are $x$. For $k=n$ the maps $\tau$ are the permutations, and
$z^\tau_i=h_{\tau^{-1}(i)}$. If $f$ is symmetric, all terms are equal to $f(x,\dots,x,h_1,\dots,h_k)$, and their number is $n!/(n-k)!$.
:::

A map $p$ of this form is a *continuous homogeneous polynomial* of degree $n$ from $E$ to $F$. The map $f$ can be replaced by the
symmetric map $\frac1{n!}\sum_\sigma\sigma f$ ({prf:ref}`prop-multilinear-permutation`), which defines the same $p$.

:::{prf:proposition} Polarization formula
:label: prop-multilinear-polarization

Let $f\in L^n(E;F)$ be symmetric with $n\geq1$, let $p(x)=f(x,\dots,x)$, and let $\|p\|=\sup\{\|p(x)\|:x\in E,\ \|x\|\leq1\}$. For all
$x_1,\dots,x_n\in E$

$$
f(x_1,\dots,x_n)=\frac1{2^nn!}\sum_\varepsilon\varepsilon_1\cdots\varepsilon_n\,p(\varepsilon_1x_1+\dots+\varepsilon_nx_n),
$$

where $\varepsilon=(\varepsilon_1,\dots,\varepsilon_n)$ runs over $\{1,-1\}^n$. So $f$ is determined by $p$, and

$$
\|p\|\leq\|f\|\leq\frac{n^n}{n!}\,\|p\| .
$$
:::

:::{prf:proof}
Since $f$ is linear in each variable,

$$
p(\varepsilon_1x_1+\dots+\varepsilon_nx_n)=\sum_\alpha\varepsilon_{\alpha(1)}\cdots\varepsilon_{\alpha(n)}f(x_{\alpha(1)},\dots,x_{\alpha(n)}),
$$

where $\alpha$ runs over all maps from $\{1,\dots,n\}$ to itself. For a fixed $\alpha$ let $m_i$ be the number of $a$ with $\alpha(a)=i$.
Then
$\sum_\varepsilon\varepsilon_1\cdots\varepsilon_n\varepsilon_{\alpha(1)}\cdots\varepsilon_{\alpha(n)} =\prod_{i=1}^n\bigl(1+(-1)^{1+m_i}\bigr)$.
This is $0$ if some $m_i$ is even, and in particular if some $m_i$ is $0$. Since $m_1+\dots+m_n=n$, the only other case is $m_i=1$ for all
$i$. Then $\alpha$ is a permutation, and the product is $2^n$. So

$$
\sum_\varepsilon\varepsilon_1\cdots\varepsilon_n\,p(\varepsilon_1x_1+\dots+\varepsilon_nx_n)
=2^n\sum_\alpha f(x_{\alpha(1)},\dots,x_{\alpha(n)})=2^nn!\,f(x_1,\dots,x_n),
$$

where $\alpha$ runs over the permutations in the second sum. Clearly $\|p\|\leq\|f\|$. If $\|x_i\|\leq1$ for all $i$, then
$\|\varepsilon_1x_1+\dots+\varepsilon_nx_n\|\leq n$, and the values of $p$ in the formula have norm at most $n^n\|p\|$. There are $2^n$ of
them, so $\|f(x_1,\dots,x_n)\|\leq\frac{n^n}{n!}\|p\|$.
:::

% history

In the paper of 1938 on polynomials in normed spaces Taylor refers for the differential to a paper of Fréchet of 1925 (p. 308,
footnote of {cite}`Taylor1938Polynomials`). He states there that a homogeneous polynomial has Fréchet differentials of all orders
(Theorem 2.7 of {cite}`Taylor1938Polynomials`). The symmetric multilinear map of a homogeneous polynomial is called its polar, and its values
are obtained from successive differences of the polynomial (Theorem 2.5 of {cite}`Taylor1938Polynomials`). For the formula Taylor refers to the
paper of Mazur and Orlicz of 1934. The inequality with the constant $n^n/n!$ is (Theorem 2.6 of {cite}`Taylor1938Polynomials`). Taylor mentions
a statement of Banach by which the two norms are equal for real homogeneous polynomials on real Euclidean spaces and on the real sequence
space $\ell^2$ (p. 307, footnote of {cite}`Taylor1938Polynomials`). For the space $\ell^1$ the constant $n^n/n!$ is the best possible one
(2.1 of {cite}`Floret1997`). In the book of Upmeier homogeneous polynomials are the constituents of analytic maps between Banach spaces, and
the polarization formula is stated for them (Section 1 of {cite}`Upmeier1985`).

In the book of Loomis and Sternberg the derivatives of higher order of a map between normed spaces are also regarded as multilinear maps
(Chapter 3, Section 17 of {cite}`LoomisSternberg1990`). The formulas for the derivatives of multilinear maps are in
Proposition 23.2.4 of {cite}`VelazquezSandovalDiaz2026`. The first derivative is also in Example A.2.7 of {cite}`Walter2013`, and in
Chapter 3, Lemma 8.3 of {cite}`LoomisSternberg1990` for bilinear maps.

% formalisation-note

In Mathlib, the derivatives of bounded multilinear maps are in `Mathlib/Analysis/Calculus/FDeriv/Analytic.lean` by Yury Kudryashov.
The multilinear map that gives the derivative of order $k$ is defined in `Mathlib/Analysis/Normed/Module/Multilinear/Basic.lean` by
Sébastien Gouëzel, Sophie Morel, and Yury Kudryashov. The derivative of order $n$ of a homogeneous polynomial is in
`Mathlib/Analysis/Analytic/IteratedFDeriv.lean` by Sébastien Gouëzel. That the derivatives
of higher order are zero is linked to Tau Ceti, to the file
`TauCeti/Analysis/Calculus/IteratedFDeriv/Polynomial.lean`.
