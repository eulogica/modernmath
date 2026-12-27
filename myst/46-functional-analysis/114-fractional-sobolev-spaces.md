(sec-fractional-sobolev-spaces)=
# Fractional Sobolev spaces

The fractional Sobolev space $W^{s,p}(\Omega)$ with $0<s<1$ lies between $L^p(\Omega)$ and $W^{1,p}(\Omega)$ if $\Omega$ is $\mathbb{R}^n$ or a bounded Lipschitz domain. It is defined without derivatives, by the condition that the $p$-th powers of the quotients $|u(x)-u(y)|/|x-y|^s$ are integrable on $\Omega\times\Omega$ with respect to the measure $|x-y|^{-n}\,dx\,dy$. These spaces describe boundary values: the
traces on a hyperplane of the functions in $W^{1,p}$ of a half-space are the functions in $W^{1-1/p,p}$ of the hyperplane, for $1<p<\infty$. The embedding theorems have the same form as those for $W^{1,p}$, with $s$ in the place of the number of derivatives.

This page contains:

* the spaces $W^{s,p}(\Omega)$ ({prf:ref}`def-fractional-sobolev-space`) and their completeness ({prf:ref}`thm-fractional-sobolev-banach`);
* inequalities between the norms for different orders ({prf:ref}`prop-fractional-sobolev-comparison` and {prf:ref}`prop-sobolev-in-fractional`), the reason why the definition is not used for $s\ge1$ ({prf:ref}`prop-gagliardo-energy-order-one`), and the indicator function of a ball ({prf:ref}`ex-fractional-indicator-ball`);
* the extension of functions from a bounded Lipschitz domain ({prf:ref}`thm-fractional-extension`) and the density of the smooth functions ({prf:ref}`thm-fractional-density`);
* the fractional Sobolev inequality ({prf:ref}`thm-fractional-sobolev-inequality`) and the embeddings into $L^q$ and into spaces of Hölder continuous functions ({prf:ref}`thm-fractional-embeddings`), with their compactness ({prf:ref}`thm-fractional-compactness`);
* the traces of the functions in $W^{1,p}$ of a half-space ({prf:ref}`thm-fractional-trace-space`).

For $p=2$ these spaces have a description by the Fourier transform, and they belong to the family of the Bessel potential spaces ({prf:ref}`thm-bessel-potential-fourier`).

**Conventions.** The conventions of [](#sec-sobolev-spaces) are in force, together with the functions $\varrho_\varepsilon$ fixed there. The word *Lipschitz domain* has the meaning of {prf:ref}`def-lipschitz-domain`. Throughout, $0<s<1$ and $1\le p<\infty$. The open ball with centre $x$ and radius $r$ is $B(x,r)$, and $\omega_n$ is the volume of the unit ball of $\mathbb{R}^n$. In polar coordinates we have for $a>0$ and $\delta>0$
$$
\int_{|z|\ge\delta}|z|^{-n-a}\,dz=\frac{n\,\omega_n}a\,\delta^{-a}\qquad\text{and}\qquad\int_{|z|<\delta}|z|^{a-n}\,dz=\frac{n\,\omega_n}a\,\delta^a.
$$

## The spaces $W^{s,p}(\Omega)$

:::{prf:definition} Fractional Sobolev space
:label: def-fractional-sobolev-space

For a measurable function $u$ on $\Omega$ let
$$
[u]_{s,p}=\Bigl(\int_\Omega\int_\Omega\frac{|u(x)-u(y)|^p}{|x-y|^{n+sp}}\,dx\,dy\Bigr)^{1/p}\in[0,\infty].
$$
The *fractional Sobolev space* $W^{s,p}(\Omega)$ is the vector space of all $u\in L^p(\Omega)$ with $[u]_{s,p}<\infty$, with the norm
$$
\|u\|_{s,p}=\bigl(\|u\|_p^p+[u]_{s,p}^p\bigr)^{1/p}.
$$
The number $[u]_{s,p}$ is the *Gagliardo seminorm* of $u$. We write $H^s(\Omega)=W^{s,2}(\Omega)$. The norm of $H^s(\Omega)$ comes from the inner product
$$
\langle u,v\rangle_{H^s}=\int_\Omega uv\,dx+\int_\Omega\int_\Omega\frac{(u(x)-u(y))(v(x)-v(y))}{|x-y|^{n+2s}}\,dx\,dy.
$$
:::

For $x\ne y$ in $\Omega$ let $D_su(x,y)=|x-y|^{-n/p-s}(u(x)-u(y))$. The set of the points $(x,x)$ is a null set in $\Omega\times\Omega$, and $[u]_{s,p}$ is the norm of $D_su$ in $L^p(\Omega\times\Omega)$. So $[\cdot]_{s,p}$ and $\|\cdot\|_{s,p}$ satisfy the triangle inequality.

:::{prf:theorem} Completeness and reflexivity
:label: thm-fractional-sobolev-banach

The space $W^{s,p}(\Omega)$ is a separable Banach space. It is reflexive for $1<p<\infty$, and $H^s(\Omega)$ is a Hilbert space.
:::

:::{prf:proof}
Let $X$ be the space of the pairs $(f,g)$ with $f\in L^p(\Omega)$ and $g\in L^p(\Omega\times\Omega)$, with the norm $(\|f\|_p^p+\|g\|_p^p)^{1/p}$. This is the space $L^p$ of the disjoint union of $\Omega$ and $\Omega\times\Omega$. So $X$ is a Banach space ({prf:ref}`thm-lp-spaces`), and it is reflexive for $1<p<\infty$ ({prf:ref}`ex-reflexive-spaces`). It is separable, because $L^p(\Omega)=W^{0,p}(\Omega)$ and $L^p(\Omega\times\Omega)=W^{0,p}(\Omega\times\Omega)$ are separable ({prf:ref}`thm-sobolev-higher-order-banach`). The map
$u\mapsto(u,D_su)$ is an isometry of $W^{s,p}(\Omega)$ into $X$. Its image is closed. For if $u_i\to f$ in $L^p(\Omega)$ and $D_su_i\to g$ in $L^p(\Omega\times\Omega)$, a subsequence of $(u_i)$ converges to $f$ almost everywhere. Then the corresponding functions $D_su_i$ converge to $D_sf$ almost everywhere, and so $g=D_sf$. Closed subspaces of separable, complete, or
reflexive spaces have the same property ({prf:ref}`thm-separable-metric-spaces` and {prf:ref}`prop-reflexive-permanence`).
:::

:::{prf:proposition} Comparison of the orders
:label: prop-fractional-sobolev-comparison

1. For every measurable function $u$ on $\mathbb{R}^n$ we have
   $$
   [u]_{s,p}^p=\int_{\mathbb{R}^n}\frac{\|u(\cdot+h)-u\|_p^p}{|h|^{n+sp}}\,dh.
   $$
1. Let $0<r<s$ and $u\in W^{s,p}(\Omega)$. Then $u\in W^{r,p}(\Omega)$ and
   $$
   [u]_{r,p}\le C\,\|u\|_p^{1-r/s}\,[u]_{s,p}^{r/s}
   $$
   with a constant $C$ that depends only on $n$, $r$, and $p$. In particular the inclusion of $W^{s,p}(\Omega)$ in $W^{r,p}(\Omega)$ is bounded.
1. For $u\in W^{s,p}(\mathbb{R}^n)$ and $\varepsilon>0$ we have $\|\varrho_\varepsilon*u-u\|_p\le(\sup\varrho)^{1/p}\,\varepsilon^s\,[u]_{s,p}$.

:::

:::{prf:proof}
(1) We substitute $x=y+h$ in the integral over $x$ and exchange the order of integration.

(2) Let $R>0$. On the set of the pairs $(x,y)$ with $|x-y|<R$ we have $|x-y|^{-n-rp}\le R^{(s-r)p}\,|x-y|^{-n-sp}$. On the set where $|x-y|\ge R$ we use $|u(x)-u(y)|^p\le2^{p-1}(|u(x)|^p+|u(y)|^p)$, and we integrate over the other variable first. This gives
$$
[u]_{r,p}^p\le R^{(s-r)p}\,[u]_{s,p}^p+\frac{2^p\,n\,\omega_n}{rp}\,R^{-rp}\,\|u\|_p^p.
$$
If $[u]_{s,p}=0$ or $u=0$, then $[u]_{r,p}=0$, as we see for $R\to\infty$. Otherwise we choose $R=(\|u\|_p/[u]_{s,p})^{1/s}$, and both terms are multiples of $\|u\|_p^{(1-r/s)p}\,[u]_{s,p}^{rp/s}$. The last claim follows, because $a^{1-\theta}b^\theta\le a+b$ for $a,b\ge0$ and $0<\theta<1$.

(3) We have $(\varrho_\varepsilon*u)(x)-u(x)=\int\varrho_\varepsilon(z)(u(x-z)-u(x))\,dz$, and $\varrho_\varepsilon(z)\,dz$ is a measure of total mass $1$ on the ball of radius $\varepsilon$. As $\varrho_\varepsilon\le\varepsilon^{-n}\sup\varrho$, Hölder's inequality and (1) give
$$
\begin{aligned}
\|\varrho_\varepsilon*u-u\|_p^p&\le\int_{|z|<\varepsilon}\varrho_\varepsilon(z)\,\|u(\cdot-z)-u\|_p^p\,dz\\
&\le\varepsilon^{-n}\sup\varrho\int_{|z|<\varepsilon}\frac{\varepsilon^{n+sp}}{|z|^{n+sp}}\,\|u(\cdot-z)-u\|_p^p\,dz\le\varepsilon^{sp}\,\sup\varrho\;[u]_{s,p}^p.
\end{aligned}
$$
:::

:::{prf:proposition} Operations on fractional Sobolev functions
:label: prop-fractional-sobolev-operations

Let $u\in W^{s,p}(\Omega)$.

1. If $G\colon\mathbb{R}\to\mathbb{R}$ is $L$-Lipschitz, then $[G\circ u]_{s,p}\le L\,[u]_{s,p}$.
1. If $\zeta\colon\Omega\to\mathbb{R}$ is $L$-Lipschitz with $|\zeta|\le M$, then $\zeta u\in W^{s,p}(\Omega)$ and $\|\zeta u\|_{s,p}\le C\,(L+M)\,\|u\|_{s,p}$ with a constant $C$ that depends only on $n$, $s$, and $p$.
1. Let $N\subseteq\mathbb{R}^n$ be open, $\delta>0$, and $v\in W^{s,p}(\Omega\cap N)$. Let $v$ vanish almost everywhere outside a set $A\subseteq\Omega\cap N$ such that $|x-y|\ge\delta$ for all $x\in A$ and $y\in\Omega\setminus N$. The extension $\overline v$ of $v$ by zero to $\Omega$ belongs to $W^{s,p}(\Omega)$, and
   $$
   [\overline v]_{s,p}^p\le[v]_{s,p}^p+\frac{2\,n\,\omega_n}{sp}\,\delta^{-sp}\,\|v\|_p^p.
   $$
1. Let $U\subseteq\mathbb{R}^n$ be open, and let $\Phi\colon U\to\Omega$ be a $K$-Lipschitz bijection that preserves Lebesgue measure. Then $u\circ\Phi\in W^{s,p}(U)$, with $\|u\circ\Phi\|_p=\|u\|_p$ and $[u\circ\Phi]_{s,p}\le K^{n/p+s}\,[u]_{s,p}$.
1. If $\Omega$ is the half-space $H=\{x\in\mathbb{R}^n:x_n>0\}$ and $(Ru)(x)=u(x',|x_n|)$ for $x=(x',x_n)$ with $x_n\ne0$, then $Ru\in W^{s,p}(\mathbb{R}^n)$, with $\|Ru\|_p^p=2\,\|u\|_p^p$ and $[Ru]_{s,p}^p\le4\,[u]_{s,p}^p$.

:::

:::{prf:proof}
(1) This is clear from $|G(u(x))-G(u(y))|\le L\,|u(x)-u(y)|$.

(2) We have $|(\zeta u)(x)-(\zeta u)(y)|\le M\,|u(x)-u(y)|+|u(y)|\,\min(2M,L\,|x-y|)$. By the triangle inequality in $L^p(\Omega\times\Omega)$ it follows that
$$
[\zeta u]_{s,p}\le M\,[u]_{s,p}+\|u\|_p\Bigl(\int_{\mathbb{R}^n}\frac{\min(2M,L\,|z|)^p}{|z|^{n+sp}}\,dz\Bigr)^{1/p}.
$$
The integral is at most $n\,\omega_n\bigl(\frac{L^p}{(1-s)p}+\frac{(2M)^p}{sp}\bigr)$, as we see from the parts with $|z|<1$ and $|z|\ge1$.

(3) The function $\overline v(x)-\overline v(y)$ vanishes if neither $x$ nor $y$ belongs to $\Omega\cap N$. For the pairs with $x\in\Omega\cap N$ and $y\in\Omega\setminus N$ we get the integral of $|v(x)|^p\,|x-y|^{-n-sp}$ over $x\in A$ and $y\in\Omega\setminus N$. For these pairs $|x-y|\ge\delta$, so the integral is at most $\frac{n\,\omega_n}{sp}\,\delta^{-sp}\,\|v\|_p^p$. The pairs with the
roles of $x$ and $y$ exchanged give the same.

(4) From $|\Phi(x)-\Phi(y)|\le K\,|x-y|$ we get $|x-y|^{-n-sp}\le K^{n+sp}\,|\Phi(x)-\Phi(y)|^{-n-sp}$. We insert this in the integral for $u\circ\Phi$. As $\Phi$ preserves Lebesgue measure, the resulting integral is $K^{n+sp}\,[u]_{s,p}^p$.

(5) The map $(x',x_n)\mapsto(x',|x_n|)$ is $1$-Lipschitz. So we can argue as in (4) on each of the four products of the half-spaces $\{x_n>0\}$ and $\{x_n<0\}$, and each of them contributes at most $[u]_{s,p}^p$.
:::

## Comparison with first derivatives

:::{prf:proposition} Functions with weak derivatives of first order
:label: prop-sobolev-in-fractional

Every $u\in W^{1,p}(\mathbb{R}^n)$ belongs to $W^{s,p}(\mathbb{R}^n)$, and
$$
[u]_{s,p}^p\le\frac{n\,\omega_n}{s(1-s)p}\,\bigl(2\,\|u\|_p\bigr)^{(1-s)p}\,\|\nabla u\|_p^{sp}.
$$
If $\Omega$ is a bounded Lipschitz domain, then $W^{1,p}(\Omega)\subseteq W^{s,p}(\Omega)$, and the inclusion is bounded.
:::

:::{prf:proof}
Let $a=2\,\|u\|_p$ and $b=\|\nabla u\|_p$. By the triangle inequality and {prf:ref}`prop-sobolev-translations` we have $\|u(\cdot+h)-u\|_p\le\min(a,b\,|h|)$ for $h\in\mathbb{R}^n$. If $a=0$ or $b=0$, then $[u]_{s,p}=0$ by {prf:ref}`prop-fractional-sobolev-comparison`(1). Otherwise let $R=a/b$. The same formula gives
$$
\begin{aligned}
{}[u]_{s,p}^p&\le\int_{|h|<R}\frac{b^p\,|h|^p}{|h|^{n+sp}}\,dh+\int_{|h|\ge R}\frac{a^p}{|h|^{n+sp}}\,dh\\
&=n\,\omega_n\Bigl(\frac{b^p\,R^{(1-s)p}}{(1-s)p}+\frac{a^p\,R^{-sp}}{sp}\Bigr)=\frac{n\,\omega_n}{s(1-s)p}\,a^{(1-s)p}\,b^{sp}.
\end{aligned}
$$
For a bounded Lipschitz domain we apply this to the function $Eu$, where $E$ is the extension operator of {prf:ref}`thm-sobolev-extension`. Then $\|u\|_{s,p}\le\|Eu\|_{s,p}\le C\,\|Eu\|_{1,p}\le C'\,\|u\|_{1,p}$.
:::

For $s=1$ the integral in {prf:ref}`def-fractional-sobolev-space` does not define the space $W^{1,p}(\Omega)$. If $\Omega$ is connected, it is finite only for the functions that are constant almost everywhere.

:::{prf:proposition} Finite energy of order one
:label: prop-gagliardo-energy-order-one

Let $\Omega$ be connected, and let $u\in L^p(\Omega)$ be such that
$$
\int_\Omega\int_\Omega\frac{|u(x)-u(y)|^p}{|x-y|^{n+p}}\,dx\,dy<\infty.
$$
Then $u$ is equal almost everywhere to a constant.
:::

:::{prf:proof}
Let $B$ be an open ball whose closure is contained in $\Omega$, and let $\varepsilon>0$ be smaller than the distance from $B$ to $\mathbb{R}^n\setminus\Omega$. Let $v=\varrho_\varepsilon*u$ on $B$, where $u$ is extended by zero. This function is infinitely differentiable ({prf:ref}`lem-mollification`(1)). By Hölder's inequality ({prf:ref}`thm-lp-spaces`) $|v(x)-v(y)|^p\le\int\varrho_\varepsilon(z)\,|u(x-z)-u(y-z)|^p\,dz$ for $x,y\in B$. So the double integral
of the proposition for $v$ on $B$ is at most the one for $u$ on $\Omega$, and it is finite.

Suppose that there is $x_0\in B$ with $\nabla v(x_0)\ne0$. Let $\lambda=|\nabla v(x_0)|$ and $e=\lambda^{-1}\nabla v(x_0)$. There is $r>0$ such that $B(x_0,2r)\subseteq B$ and $|\nabla v(y)-\nabla v(x_0)|\le\frac\lambda4$ for all $y\in B(x_0,2r)$. For $x\in B(x_0,r)$ and $|z|<r$ with $e\cdot z\ge\frac12|z|$ we have
$$
v(x+z)-v(x)=\int_0^1\nabla v(x+tz)\cdot z\,dt\ge\lambda\,e\cdot z-\tfrac\lambda4\,|z|\ge\tfrac\lambda4\,|z|.
$$
So the double integral for $v$ is at least $(\lambda/4)^p\,|B(x_0,r)|$ times the integral of $|z|^{-n}$ over the set of the points $z$ with $|z|<r$ and $e\cdot z\ge\frac12|z|$. This integral is infinite, a contradiction. Hence $v$ is constant on $B$. For $\varepsilon\to0$ we have $\varrho_\varepsilon*u\to u$ in $L^p(B)$ by {prf:ref}`lem-mollification`(3), so $u$ is equal
almost everywhere on $B$ to a constant $c_B$. If two such balls meet, their constants agree. So the function that is equal to $c_B$ on $B$ is well defined and locally constant on $\Omega$, and it is constant because $\Omega$ is connected.
:::

:::{prf:example} Indicator function of a ball
:label: ex-fractional-indicator-ball

Let $u$ be the indicator function of the unit ball $B$ of $\mathbb{R}^n$. Then $u\in W^{s,p}(\mathbb{R}^n)$ if and only if $sp<1$. For we have
$$
[u]_{s,p}^p=2\int_B\int_{\mathbb{R}^n\setminus B}|x-y|^{-n-sp}\,dy\,dx.
$$
Let $0<|x|<1$ and $d=1-|x|$. All points outside $B$ have at least the distance $d$ from $x$, so the inner integral is at most $\frac{n\,\omega_n}{sp}\,d^{-sp}$. On the other hand, with $e=x/|x|$ the half-space of the points $y$ with $e\cdot y\ge1$ is contained in $\mathbb{R}^n\setminus B$. It consists of the points $x+z$ with $e\cdot z\ge d$. By the substitution $z=dw$ the
inner integral is therefore at least $c\,d^{-sp}$, where $c>0$ is the integral of $|w|^{-n-sp}$ over the set $\{w:e\cdot w\ge1\}$, which does not depend on $e$. So $[u]_{s,p}$ is finite if and only if
$$
\int_B(1-|x|)^{-sp}\,dx=n\,\omega_n\int_0^1t^{n-1}\,(1-t)^{-sp}\,dt<\infty,
$$
and this is the case if and only if $sp<1$. So the functions in $W^{s,p}(\mathbb{R}^n)$ can jump along a hypersurface if $sp<1$.
:::

## Extension and approximation

:::{prf:theorem} Extension of fractional Sobolev functions
:label: thm-fractional-extension

Let $\Omega$ be a bounded Lipschitz domain. There are a linear map $E\colon L^1(\Omega)\to L^1(\mathbb{R}^n)$ and a compact set $L\subseteq\mathbb{R}^n$, both independent of $s$ and $p$, and a constant $C$ such that for all $u\in L^1(\Omega)$ we have $Eu=u$ almost everywhere on $\Omega$ and $Eu=0$ almost everywhere on $\mathbb{R}^n\setminus L$, and such that
$$
\|Eu\|_p\le C\,\|u\|_p\quad\text{for }u\in L^p(\Omega)\qquad\text{and}\qquad\|Eu\|_{s,p}\le C\,\|u\|_{s,p}\quad\text{for }u\in W^{s,p}(\Omega).
$$
:::

:::{prf:proof}
We use the construction in the proof of {prf:ref}`thm-sobolev-extension`. There are finitely many Lipschitz charts of $\Omega$ with rigid motions $T_j$, cylinders $Z_j$, and Lipschitz functions $\gamma_j$, where $1\le j\le m$, and test functions $\zeta_0$ on $\Omega$ and $\zeta_j$ on $N_j=T_j(Z_j)$ with $\sum_j\zeta_j=1$ on $\overline\Omega$. Let
$\Phi_j(x)=(x',x_n+\gamma_j(x'))$ and $G_j=\Phi_j(H)$, and let $\theta_j$ be a test function on $Z_j$ that is equal to $1$ on the compact set $L_j=T_j^{-1}(\operatorname{supp}\zeta_j)$. For $u\in L^1(\Omega)$ let $E_0u$ be the extension of $\zeta_0u$ by zero to $\mathbb{R}^n$. For $j\ge1$ let $v_j$ be the extension by zero to $G_j$ of the function $(\zeta_ju)\circ T_j$ on
$T_j^{-1}(\Omega)\cap Z_j=G_j\cap Z_j$, and let
$$
w_j=R(v_j\circ\Phi_j)\circ\Phi_j^{-1},\qquad E_ju=(\theta_jw_j)\circ T_j^{-1},\qquad Eu=E_0u+E_1u+\dots+E_mu,
$$
where $\theta_jw_j$ is extended by zero outside $Z_j$. As shown there, $Eu=u$ almost everywhere on $\Omega$, and $Eu$ vanishes outside a compact set $L$ that does not depend on $u$.

Every step in this construction is bounded in the norms of $L^p$ and of $W^{s,p}$, by {prf:ref}`prop-fractional-sobolev-operations`. The multiplications with the test functions $\zeta_j$ and $\theta_j$, which are bounded and Lipschitz, are covered by its item (2). The extensions by zero of $\zeta_0u$ from $\Omega$ to $\mathbb{R}^n$ and of $(\zeta_ju)\circ T_j$ from
$G_j\cap Z_j$ to $G_j$ are covered by item (3), because the compact sets $\operatorname{supp}\zeta_0\subseteq\Omega$ and $L_j\subseteq Z_j$ have positive distances from the complements of these open sets. The maps $T_j$, $\Phi_j$, and their inverses are Lipschitz and preserve Lebesgue measure ({prf:ref}`lem-graph-flattening`), so item (4) applies to them, and
item (5) applies to the reflection $R$.
:::

:::{prf:theorem} Density of smooth functions
:label: thm-fractional-density

The test functions on $\mathbb{R}^n$ are dense in $W^{s,p}(\mathbb{R}^n)$. If $\Omega$ is a bounded Lipschitz domain, their restrictions to $\Omega$ are dense in $W^{s,p}(\Omega)$.
:::

:::{prf:proof}
Let $u\in W^{s,p}(\mathbb{R}^n)$. Let $\zeta$ be a test function on $\mathbb{R}^n$ with values in $[0,1]$ that is equal to $1$ on the unit ball ({prf:ref}`lem-smooth-partition-of-unity`), let $L$ be a Lipschitz constant of $\zeta$, and let $\zeta_R(x)=\zeta(x/R)$ for $R\ge1$. We have
$$
|(u-\zeta_Ru)(x)-(u-\zeta_Ru)(y)|\le(1-\zeta_R(x))\,|u(x)-u(y)|+|u(y)|\,\min(1,L\,|x-y|/R).
$$
For $R\to\infty$ the function $(1-\zeta_R(x))\,|D_su(x,y)|$ tends to $0$ in $L^p(\mathbb{R}^n\times\mathbb{R}^n)$ by dominated convergence. The second term contributes at most
$$
\|u\|_p\Bigl(\int_{\mathbb{R}^n}\frac{\min(1,L\,|z|/R)^p}{|z|^{n+sp}}\,dz\Bigr)^{1/p}=R^{-s}\,\|u\|_p\Bigl(\int_{\mathbb{R}^n}\frac{\min(1,L\,|w|)^p}{|w|^{n+sp}}\,dw\Bigr)^{1/p}
$$
to the norm, by the substitution $z=Rw$, and this tends to $0$ too. So $\zeta_Ru\to u$ in $W^{s,p}(\mathbb{R}^n)$, and we can assume that $u$ vanishes outside a compact set. Then $\varrho_\varepsilon*u$ is a test function, and $\varrho_\varepsilon*u\to u$ in $L^p(\mathbb{R}^n)$ for $\varepsilon\to0$ ({prf:ref}`lem-mollification`). For $x\ne y$ we have
$$
D_s(\varrho_\varepsilon*u)(x,y)-D_su(x,y)=\int_{\mathbb{R}^n}\varrho_\varepsilon(z)\,\bigl(D_su(x-z,y-z)-D_su(x,y)\bigr)\,dz.
$$
Hence $[\varrho_\varepsilon*u-u]_{s,p}$ is at most the supremum over $|z|<\varepsilon$ of the norm of $D_su(\cdot-(z,z))-D_su$ in $L^p(\mathbb{R}^n\times\mathbb{R}^n)$. This tends to $0$, because translations are continuous in $L^p(\mathbb{R}^{2n})$: this is clear for test functions, and these are dense by {prf:ref}`lem-mollification`(4).

For a bounded Lipschitz domain $\Omega$ and $u\in W^{s,p}(\Omega)$ we approximate the function $Eu$ of {prf:ref}`thm-fractional-extension` by test functions on $\mathbb{R}^n$. Their restrictions to $\Omega$ converge to $u$ in $W^{s,p}(\Omega)$.
:::

## Embeddings

For $sp<n$ let $p_s^*=\frac{np}{n-sp}$, so that $\frac1{p_s^*}=\frac1p-\frac sn$.

:::{prf:theorem} Fractional Sobolev inequality
:label: thm-fractional-sobolev-inequality

Let $sp<n$. There is a constant $C$ that depends only on $n$, $s$, and $p$ such that $W^{s,p}(\mathbb{R}^n)\subseteq L^{p_s^*}(\mathbb{R}^n)$ and
$$
\|u\|_{p_s^*}\le C\,[u]_{s,p}\qquad\text{for all }u\in W^{s,p}(\mathbb{R}^n).
$$
:::

:::{prf:proof}
Let $q=p_s^*$. First let $u$ be bounded. As $u\in L^p(\mathbb{R}^n)$ and $p<q$, the number $N=\|u\|_q$ is finite. We can assume that $N>0$. For $x\in\mathbb{R}^n$ let
$$
g(x)=\Bigl(\int_{\mathbb{R}^n}\frac{|u(x)-u(y)|^p}{|x-y|^{n+sp}}\,dy\Bigr)^{1/p},
$$
so that $\|g\|_p=[u]_{s,p}$. Let $r>0$ and $B=B(x,r)$. We take the mean value over $y\in B$ in $|u(x)|\le|u(x)-u(y)|+|u(y)|$ and use Hölder's inequality for the exponents $p$ and $q$. As $|x-y|<r$ for $y\in B$, this gives
$$
\begin{aligned}
|u(x)|&\le\Bigl(\frac1{|B|}\int_B|u(x)-u(y)|^p\,dy\Bigr)^{1/p}+\Bigl(\frac1{|B|}\int_B|u(y)|^q\,dy\Bigr)^{1/q}\\
&\le\omega_n^{-1/p}\,r^s\,g(x)+\omega_n^{-1/q}\,r^{-n/q}\,N.
\end{aligned}
$$
Suppose that $0<g(x)<\infty$. We choose $r$ with $r^{n/p}=N/g(x)$. As $\frac nq=\frac np-s$, both terms are multiples of $g(x)^{1-sp/n}\,N^{sp/n}$, and so
$$
|u(x)|^q\le C\,g(x)^p\,N^{q-p},
$$
because $q\,(1-\frac{sp}n)=p$ and $q\,\frac{sp}n=q-p$. Here and below $C$ depends only on $n$, $s$, and $p$. The inequality is trivial for $g(x)=\infty$. For $g(x)=0$ it follows with $r\to\infty$ that $u(x)=0$. We integrate over $x$ and get $N^q\le C\,[u]_{s,p}^p\,N^{q-p}$, hence $N^p\le C\,[u]_{s,p}^p$.

For general $u$ let $u_k=\max(-k,\min(u,k))$. By {prf:ref}`prop-fractional-sobolev-operations`(1) we have $[u_k]_{s,p}\le[u]_{s,p}$, so $\|u_k\|_q\le C^{1/p}\,[u]_{s,p}$ for all $k$, and the claim follows for $k\to\infty$ by monotone convergence.
:::

:::{prf:theorem} Embeddings of fractional Sobolev spaces
:label: thm-fractional-embeddings

Let $\Omega$ be $\mathbb{R}^n$ or a bounded Lipschitz domain.

1. If $sp<n$ and $p\le q\le p_s^*$, then $W^{s,p}(\Omega)\subseteq L^q(\Omega)$, and there is a constant $C$ with $\|u\|_q\le C\,\|u\|_{s,p}$ for all $u\in W^{s,p}(\Omega)$.
1. If $sp=n$ and $p\le q<\infty$, the same holds.
1. If $sp>n$, let $\alpha=s-n/p$. There is a constant $C$ such that every $u\in W^{s,p}(\Omega)$ is equal almost everywhere to a continuous function, which we denote by $u$ too, with
   $$
   |u(x)|\le C\,\|u\|_{s,p}\quad\text{and}\quad|u(x)-u(y)|\le C\,\|u\|_{s,p}\,|x-y|^\alpha\quad\text{for }x,y\in\Omega.
   $$
   If $\Omega=\mathbb{R}^n$, then $|u(x)-u(y)|\le C\,[u]_{s,p}\,|x-y|^\alpha$, and $u(x)\to0$ for $|x|\to\infty$.

:::

:::{prf:proof}
Let $\Omega$ be a bounded Lipschitz domain and $E$ the extension operator of {prf:ref}`thm-fractional-extension`. The claims for $u\in W^{s,p}(\Omega)$ follow from those for $Eu\in W^{s,p}(\mathbb{R}^n)$. So let $\Omega=\mathbb{R}^n$.

(1) This follows from {prf:ref}`thm-fractional-sobolev-inequality`, because $\|u\|_q\le\max(\|u\|_p,\|u\|_{p_s^*})$ by Hölder's inequality.

(2) For $0<r<s$ we have $rp<n$, and $p_r^*=\frac{np}{n-rp}$ tends to $\infty$ for $r\to s$. We choose $r$ with $p_r^*\ge q$ and apply (1) to $W^{r,p}(\mathbb{R}^n)$, which contains $W^{s,p}(\mathbb{R}^n)$ by {prf:ref}`prop-fractional-sobolev-comparison`(2).

(3) Let $\varphi$ be a test function on $\mathbb{R}^n$. For a ball $B$ we write $\varphi_B$ for the mean value of $\varphi$ on $B$. If $B$ and $B'$ are balls such that $|y-z|\le D$ for all $y\in B$ and $z\in B'$, then by Hölder's inequality
$$
|\varphi_B-\varphi_{B'}|^p\le\frac1{|B|\,|B'|}\int_B\int_{B'}|\varphi(y)-\varphi(z)|^p\,dz\,dy\le\frac{D^{n+sp}}{|B|\,|B'|}\,[\varphi]_{s,p}^p.
$$
Let $x\in\mathbb{R}^n$, $R>0$, and $B_i=B(x,2^{-i}R)$ for $i\ge0$. The inequality for $B_i$ and $B_{i+1}$ with $D=2^{1-i}R$ gives $|\varphi_{B_i}-\varphi_{B_{i+1}}|\le C\,(2^{-i}R)^\alpha\,[\varphi]_{s,p}$, because $\frac1p(n+sp-2n)=\alpha$. As $\varphi_{B_i}\to\varphi(x)$, we can sum over $i$ and get
$$
|\varphi(x)-\varphi_{B(x,R)}|\le C\,R^\alpha\,[\varphi]_{s,p}.
$$
For $y\ne x$ let $R=|x-y|$. The inequality for the balls $B(x,R)$ and $B(y,R)$ with $D=3R$ bounds the difference of the mean values in the same way, and so $|\varphi(x)-\varphi(y)|\le C\,[\varphi]_{s,p}\,|x-y|^\alpha$. With $R=1$ we also get $|\varphi(x)|\le C\,[\varphi]_{s,p}+\omega_n^{-1/p}\,\|\varphi\|_p$.

Now let $u\in W^{s,p}(\mathbb{R}^n)$, and let $(\varphi_i)$ be a sequence of test functions that converges to $u$ in $W^{s,p}(\mathbb{R}^n)$ ({prf:ref}`thm-fractional-density`). By the last inequality for $\varphi_i-\varphi_l$ it is a Cauchy sequence for uniform convergence. Its uniform limit is continuous, tends to $0$ at infinity, and is equal to $u$ almost
everywhere. The inequalities for $\varphi_i$ give those for $u$.
:::

:::{prf:theorem} Compact embeddings of fractional Sobolev spaces
:label: thm-fractional-compactness

Let $\Omega$ be a bounded Lipschitz domain.

1. If $sp<n$ and $1\le q<p_s^*$, or if $sp\ge n$ and $1\le q<\infty$, the inclusion of $W^{s,p}(\Omega)$ in $L^q(\Omega)$ is a compact operator.
1. For $0<r<s$ the inclusion of $W^{s,p}(\Omega)$ in $W^{r,p}(\Omega)$ is a compact operator.
1. If $sp>n$, every bounded sequence in $W^{s,p}(\Omega)$ has a subsequence whose continuous representatives converge uniformly on $\Omega$.

:::

:::{prf:proof}
An operator between Banach spaces is compact if the images of every bounded sequence have a convergent subsequence ({prf:ref}`thm-totally-bounded-criteria` and {prf:ref}`cor-compact-closure-complete`). First we show that every bounded sequence in $W^{s,p}(\Omega)$ has a subsequence that converges in $L^p(\Omega)$. Let $A$ be the set of the functions $Eu$ for the functions $u$ of the sequence, where $E$ is the operator of {prf:ref}`thm-fractional-extension`. It is bounded in $W^{s,p}(\mathbb{R}^n)$, and its elements vanish outside a compact set $L$. For $0<\varepsilon\le1$ let
$A_\varepsilon=\{\varrho_\varepsilon*v:v\in A\}$. By {prf:ref}`lem-mollification`(1) and (2) the functions in $A_\varepsilon$ are smooth, they vanish outside the compact set $L'$ of the points at distance at most $1$ from $L$, and they and their gradients $(\nabla\varrho_\varepsilon)*v$ are bounded by a constant that depends on $\varepsilon$ but not on $v$. So $A_\varepsilon$ is
bounded and equicontinuous, and every sequence in $A_\varepsilon$ has a subsequence that converges uniformly on $L'$ ({prf:ref}`cor-arzela-ascoli-sequences`), and hence in $L^p(\mathbb{R}^n)$. So $A_\varepsilon$ is totally bounded in $L^p(\mathbb{R}^n)$ ({prf:ref}`thm-totally-bounded-criteria`). By {prf:ref}`prop-fractional-sobolev-comparison`(3) every
$v\in A$ has a distance of at most $C\,\varepsilon^s$ from $A_\varepsilon$, with a constant $C$ that does not depend on $v$ and $\varepsilon$. Hence $A$ is totally bounded in $L^p(\mathbb{R}^n)$, and the claim follows because $L^p(\Omega)$ is complete.

(1) Let $(u_i)$ be a sequence that is bounded in $W^{s,p}(\Omega)$ and converges in $L^p(\Omega)$. For $q\le p$ it converges in $L^q(\Omega)$, because $\Omega$ is bounded. Let $q>p$. By {prf:ref}`thm-fractional-embeddings` there is a real number $m>q$ such that the sequence is bounded in $L^m(\Omega)$; for $sp>n$ this holds because it is bounded in $L^\infty(\Omega)$. Let
$\theta\in(0,1)$ with $\frac1q=\frac{1-\theta}p+\frac\theta m$. By Hölder's inequality $\|u_i-u_l\|_q\le\|u_i-u_l\|_p^{1-\theta}\,\|u_i-u_l\|_m^\theta$. So $(u_i)$ is a Cauchy sequence in $L^q(\Omega)$.

(2) By {prf:ref}`prop-fractional-sobolev-comparison`(2) we have $[u_i-u_l]_{r,p}\le C\,\|u_i-u_l\|_p^{1-r/s}\,[u_i-u_l]_{s,p}^{r/s}$. So a sequence that is bounded in $W^{s,p}(\Omega)$ and converges in $L^p(\Omega)$ is a Cauchy sequence in $W^{r,p}(\Omega)$, which is complete by {prf:ref}`thm-fractional-sobolev-banach`.

(3) By {prf:ref}`thm-fractional-embeddings`(3) the continuous representatives are uniformly bounded and Hölder continuous with the same exponent and a common constant. So they extend to an equicontinuous sequence of functions on the compact set $\overline\Omega$, and {prf:ref}`cor-arzela-ascoli-sequences` gives the subsequence.
:::

## Traces on a hyperplane

Let $n\ge2$ and $H=\{x\in\mathbb{R}^n:x_n>0\}$, and let $T_H\colon W^{1,p}(H)\to L^p(\mathbb{R}^{n-1})$ be the trace operator of {prf:ref}`thm-half-space-trace`. For $1<p<\infty$ its image is not the whole space $L^p(\mathbb{R}^{n-1})$.

:::{prf:theorem} Traces of Sobolev functions on a half-space
:label: thm-fractional-trace-space

Let $n\ge2$ and $1<p<\infty$. The image of the trace operator $T_H$ of $W^{1,p}(H)$ is $W^{1-1/p,p}(\mathbb{R}^{n-1})$. There is a constant $C$ that depends only on $n$ and $p$ with
$$
[T_Hu]_{1-1/p,p}\le C\,\|\nabla u\|_p\qquad\text{for all }u\in W^{1,p}(H),
$$
and there is a bounded linear operator $S\colon W^{1-1/p,p}(\mathbb{R}^{n-1})\to W^{1,p}(H)$ with $T_HSf=f$ for all $f$.
:::

:::{prf:proof}
Let $m=n-1$ and $\sigma=1-\frac1p$, so that $m+\sigma p=n+p-2$.

First let $\varphi$ be a test function on $\mathbb{R}^n$ and $f=\varphi(\cdot,0)$. For $t>0$ let $a(t)$ be the norm of $\nabla\varphi(\cdot,t)$ in $L^p(\mathbb{R}^m)$. Let $h\in\mathbb{R}^m$ and $t=|h|>0$. We have
$$
\begin{aligned}
f(x'+h)-f(x')={}&-\int_0^t\partial_n\varphi(x'+h,\tau)\,d\tau+\int_0^1\nabla\varphi(x'+\lambda h,t)\cdot(h,0)\,d\lambda\\
&+\int_0^t\partial_n\varphi(x',\tau)\,d\tau.
\end{aligned}
$$
By Minkowski's inequality for integrals $\|f(\cdot+h)-f\|_p\le2\int_0^ta(\tau)\,d\tau+t\,a(t)$. We insert this in {prf:ref}`prop-fractional-sobolev-comparison`(1) and use polar coordinates in $\mathbb{R}^m$. As $m-1-(n+p-2)=-p$, the result is
$$
\begin{aligned}
{}[f]_{\sigma,p}^p&\le m\,\omega_m\int_0^\infty t^{-p}\Bigl(2\int_0^ta(\tau)\,d\tau+t\,a(t)\Bigr)^p\,dt\\
&=m\,\omega_m\int_0^\infty\Bigl(2\int_0^1a(\lambda t)\,d\lambda+a(t)\Bigr)^p\,dt.
\end{aligned}
$$
The norm of $t\mapsto a(\lambda t)$ in $L^p(0,\infty)$ is $\lambda^{-1/p}\,\|a\|_p$, and $\int_0^1\lambda^{-1/p}\,d\lambda=p'$. So Minkowski's inequality for integrals gives
$$
[f]_{\sigma,p}\le(m\,\omega_m)^{1/p}\,(2p'+1)\,\|a\|_p,\qquad\text{where }\|a\|_p=\Bigl(\int_H|\nabla\varphi|^p\,dx\Bigr)^{1/p}.
$$
Let $u\in W^{1,p}(H)$. The restrictions to $H$ of the test functions on $\mathbb{R}^n$ are dense in $W^{1,p}(H)$, because the reflection of $u$ belongs to $W^{1,p}(\mathbb{R}^n)$ ({prf:ref}`lem-reflection-extension`) and is a limit of test functions ({prf:ref}`prop-sobolev-zero-boundary`(3)). So let $(\varphi_i)$ be a sequence of test functions with $\varphi_i\to u$ in $W^{1,p}(H)$. Then
$T_H\varphi_i\to T_Hu$ in $L^p(\mathbb{R}^m)$, and by the inequality for $\varphi_i-\varphi_l$ the sequence $(T_H\varphi_i)$ is a Cauchy sequence in the Banach space $W^{\sigma,p}(\mathbb{R}^m)$ ({prf:ref}`thm-fractional-sobolev-banach`). So $T_Hu\in W^{\sigma,p}(\mathbb{R}^m)$, and the inequality holds for $u$.

Now let $f\in W^{\sigma,p}(\mathbb{R}^m)$. We use the functions $\varrho_t$ of $\mathbb{R}^m$ and define
$$
F(x',t)=(\varrho_t*f)(x')=\int_{\mathbb{R}^m}t^{-m}\varrho(z/t)\,f(x'-z)\,dz\qquad\text{for }x'\in\mathbb{R}^m\text{ and }t>0.
$$
This function is infinitely differentiable on $H$. Each of its first partial derivatives is of the form $\int k(z,t)\,f(x'-z)\,dz$, where $k(\cdot,t)$ is the corresponding derivative of $t^{-m}\varrho(z/t)$ with respect to a coordinate of $z$ or to $t$. We have $k(z,t)=0$ for $|z|\ge t$ and $|k(z,t)|\le C\,t^{-m-1}=C\,t^{-n}$, and $\int k(z,t)\,dz=0$, because the integral of a partial derivative of a test
function is $0$ and $\int t^{-m}\varrho(z/t)\,dz=1$ for all $t$. Hence, by Hölder's inequality,
$$
\begin{aligned}
|\nabla F(x',t)|^p&\le C\,\Bigl(t^{-n}\int_{|z|<t}|f(x'-z)-f(x')|\,dz\Bigr)^p\\
&\le C\,t^{-np+m(p-1)}\int_{|z|<t}|f(x'-z)-f(x')|^p\,dz.
\end{aligned}
$$
The exponent of $t$ is $-(n+p-1)$. We integrate over $x'$ and over $t$, first over $t>|z|$, and get
$$
\int_H|\nabla F|^p\,dx\le C\int_{\mathbb{R}^m}\|f(\cdot-z)-f\|_p^p\int_{|z|}^\infty t^{-(n+p-1)}\,dt\,dz=\frac C{n+p-2}\,[f]_{\sigma,p}^p
$$
by {prf:ref}`prop-fractional-sobolev-comparison`(1). Let $\eta$ be an infinitely differentiable function on $\mathbb{R}$ with values in $[0,1]$ such that $\eta(t)=1$ for $t\le\frac12$ and $\eta(t)=0$ for $t\ge1$, and let $(Sf)(x)=\eta(x_n)\,F(x)$. As $\|F(\cdot,t)\|_p\le\|f\|_p$ for all $t$ ({prf:ref}`lem-mollification`(2)), the function $Sf$ and its classical derivatives belong to $L^p(H)$, with
norms at most $C\,\|f\|_{\sigma,p}$. The classical derivatives are the weak ones, so $S$ is a bounded linear operator into $W^{1,p}(H)$.

It remains to show that $T_HSf=f$. Let $v=Sf$, and let $\varphi$ be a test function on $\mathbb{R}^n$. For $0<t<\frac12$ the fundamental theorem of calculus gives
$$
\int_{\{x_n>t\}}(v\,\partial_n\varphi+\varphi\,\partial_nv)\,dx=-\int_{\mathbb{R}^m}(\varrho_t*f)(x')\,\varphi(x',t)\,dx'.
$$
For $t\to0$ the left-hand side tends to the integral over $H$, which is $-\int(T_Hv)(x')\,\varphi(x',0)\,dx'$ by {prf:ref}`thm-half-space-trace`. On the right-hand side $\varrho_t*f\to f$ in $L^p(\mathbb{R}^m)$ ({prf:ref}`lem-mollification`(3)), and $\varphi(\cdot,t)\to\varphi(\cdot,0)$ uniformly, where all these functions vanish outside a common compact set. Hence
$\int(T_Hv-f)\,\varphi(\cdot,0)\,dx'=0$. Every test function on $\mathbb{R}^m$ is of the form $\varphi(\cdot,0)$, so $T_Hv=f$ almost everywhere by {prf:ref}`lem-fundamental-lemma-calculus-variations`.
:::

So the image of $T_H$ is a proper subspace of $L^p(\mathbb{R}^{n-1})$ for $1<p<\infty$. For by {prf:ref}`thm-fractional-embeddings` there is $q>p$ with $W^{1-1/p,p}(\mathbb{R}^{n-1})\subseteq L^q(\mathbb{R}^{n-1})$, and the function that is equal to $|x'|^{-(n-1)/q}$ for $|x'|<1$ and to $0$ elsewhere
belongs to $L^p(\mathbb{R}^{n-1})$, but not to $L^q(\mathbb{R}^{n-1})$. For $p\ge2$ the indicator function of a ball in $\mathbb{R}^{n-1}$ is another example, by {prf:ref}`ex-fractional-indicator-ball`, because $\bigl(1-\frac1p\bigr)p=p-1\ge1$.

% history

The spaces $W^{s,p}(\Omega)$ are named after Aronszajn, Gagliardo, and Slobodeckij, who introduced
them almost at the same time {cite:p}`DiNezzaPalatucciValdinoci2012`. Gagliardo's paper of 1957
characterises the traces of the functions in $W^{1,p}(\Omega)$ on the boundary of a bounded
Lipschitz domain. He names Aronszajn, Slobodeckij and Babich, and Prodi for the case $p=2$, and he
proves that for $p>1$ the traces are the functions on the boundary for which the double integral
of {prf:ref}`def-fractional-sobolev-space` with $s=1-1/p$ is finite. For $p=1$ he proves that
every integrable function on the boundary is a trace {cite:p}`Gagliardo1957`.

Di Nezza, Palatucci, and Valdinoci gave in 2012 an introduction to these spaces that avoids Besov
spaces and interpolation theory. They give a bounded open set on which not every function in
$W^{1,p}$ belongs to $W^{s,p}$ for $sp>1$, and another one for which the inclusion of $W^{s,2}$ in
$L^2$ is not compact. So the condition on the boundary cannot be omitted. They also state that for
$u\in W^{1,p}(\Omega)$ the numbers $(1-s)\,[u]_{s,p}^p$ converge to a multiple of $\|\nabla
u\|_p^p$ for $s\to1$, with a reference to Bourgain, Brezis, and Mironescu. They name no condition
on the boundary of $\Omega$ there, but the first of these examples shows that one is needed. They
credit {prf:ref}`prop-gagliardo-energy-order-one` to Brezis
{cite:p}`DiNezzaPalatucciValdinoci2012`.

% formalisation-note

The space of {prf:ref}`def-fractional-sobolev-space`, its completeness, and {prf:ref}`prop-fractional-sobolev-comparison`(1) are formalised in Tau Ceti by the Tau Ceti contributors, in the file `Fractional/Basic.lean` of the folder `TauCeti/Analysis/Sobolev`. There Lebesgue measure on an open set is replaced by a measure on a normed space, and the functions have
values in a normed space. The other results of this page are not formalised there. The file `Fractional/RealInterpolation.lean` proves another way to obtain functions in $W^{s,p}$, from the spaces between $L^p$ and $W^{1,p}$ that are defined by real interpolation.
