(sec-holder-spaces)=
# Hölder spaces and Campanato's theorem

The Hölder space $C^{k,\alpha}(\overline\Omega)$ consists of the functions on an open set $\Omega\subseteq\mathbb{R}^n$ whose partial derivatives of orders at most $k$ are continuous and bounded, and whose derivatives of order $k$ are Hölder with exponent $\alpha$. For example, let $\Omega=(-1,1)$ and $0<\alpha<1$. The function $|x|^\alpha$ belongs to $C^{0,\alpha}(\overline\Omega)$, and to no space $C^{0,\beta}(\overline\Omega)$ with $\beta>\alpha$.
These spaces are Banach spaces, and they are the natural spaces for the second derivatives of solutions of elliptic equations. For continuous functions without a Hölder condition the corresponding estimates are false.

Campanato's theorem describes Hölder functions by integrals. A function is Hölder with exponent $\alpha$ if and only if its mean oscillation on balls of radius $r$ is at most a constant multiple of $r^\alpha$. So one can prove Hölder continuity with estimates in $L^2$.

This page contains:

* the spaces $C^{k,\alpha}(\overline\Omega)$ ({prf:ref}`def-holder-space`), which are complete ({prf:ref}`prop-holder-space-basic`), and their inclusions, products, and changes of variables on bounded Lipschitz domains ({prf:ref}`prop-holder-space-lipschitz`);
* the compactness of the inclusions ({prf:ref}`thm-holder-compact-inclusion`) and the interpolation inequality ({prf:ref}`cor-holder-interpolation`);
* Campanato's theorem ({prf:ref}`thm-campanato`), with a lemma on the decay of monotone functions that serves to verify its hypothesis ({prf:ref}`lem-decay-iteration`);
* examples on the shape of the set $\Omega$ and on approximation by smooth functions ({prf:ref}`ex-slit-annulus` and {prf:ref}`ex-holder-cusp`).

**Conventions.** In this page $\Omega\subseteq\mathbb{R}^n$ is open and not empty, functions are real-valued, $k\ge0$ is an integer, and $0<\alpha\le1$, unless something else is said. For a function $u$ on a set $E\subseteq\mathbb{R}^n$ we write $[u]_{\alpha;E}$ for its Hölder seminorm ({prf:ref}`def-holder-seminorm`), and $[u]_{\alpha;E}=\infty$ if $u$ is not $\alpha$-Hölder on $E$. We write $\partial^\beta$ for the partial derivatives, where $\beta$ is a multi-index of order $|\beta|$, and $B_r(x)$
for the open ball with centre $x$ and radius $r$. The volume of the unit ball is $\omega_n$. Bounded Lipschitz domains are defined in {prf:ref}`def-lipschitz-domain`. Balls and all bounded convex open sets are examples ({prf:ref}`ex-lipschitz-domains`). In proofs $C$ denotes a constant that depends only on the quantities named in the statement, and that may change from one inequality to the next.

## Hölder spaces

:::{prf:definition} Hölder spaces
:label: def-holder-space

The *Hölder space* $C^{k,\alpha}(\overline\Omega)$ consists of the $k$ times continuously differentiable functions $u$ on $\Omega$ such that $\partial^\beta u$ is bounded for $|\beta|\le k$ and $\alpha$-Hölder for $|\beta|=k$. Its norm is
$$
\|u\|_{C^{k,\alpha}(\overline\Omega)}=\sum_{|\beta|\le k}\,\sup_\Omega|\partial^\beta u|+\sum_{|\beta|=k}[\partial^\beta u]_{\alpha;\Omega}.
$$
The space $C^{k,\alpha}(\Omega)$ consists of the $k$ times continuously differentiable functions on $\Omega$ whose derivatives of order $k$ are $\alpha$-Hölder on every compact subset of $\Omega$. A map with values in $\mathbb{R}^m$ belongs to one of these spaces if its components do.
:::

An $\alpha$-Hölder function on $\Omega$ is uniformly continuous. So it has a unique continuous extension to $\overline\Omega$, which is $\alpha$-Hölder with the same constant, and we denote the extension by the same letter. This explains the notation $C^{k,\alpha}(\overline\Omega)$.

:::{prf:proposition} Basic properties
:label: prop-holder-space-basic

1. The space $C^{k,\alpha}(\overline\Omega)$ is a Banach space.
1. Let $0<\alpha'\le\alpha$. For $u\in C^{0,\alpha}(\overline\Omega)$ we have
   $$
   [u]_{\alpha';\Omega}\le\bigl(2\sup_\Omega|u|\bigr)^{1-\alpha'/\alpha}\,[u]_{\alpha;\Omega}^{\alpha'/\alpha}.
   $$
   So $C^{k,\alpha}(\overline\Omega)\subseteq C^{k,\alpha'}(\overline\Omega)$, and $\|u\|_{C^{k,\alpha'}(\overline\Omega)}\le3\,\|u\|_{C^{k,\alpha}(\overline\Omega)}$.
1. If $u,v\in C^{0,\alpha}(\overline\Omega)$, then $uv\in C^{0,\alpha}(\overline\Omega)$, and $[uv]_{\alpha;\Omega}\le\sup_\Omega|u|\,[v]_{\alpha;\Omega}+\sup_\Omega|v|\,[u]_{\alpha;\Omega}$. If $u\in C^{0,\alpha}(\overline\Omega)$ and $|u|\ge m>0$, then $1/u\in C^{0,\alpha}(\overline\Omega)$, and $[1/u]_{\alpha;\Omega}\le m^{-2}[u]_{\alpha;\Omega}$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-holder-seminorm` we have a norm. Let $(u_i)$ be a Cauchy sequence. For $|\beta|\le k$ the functions $\partial^\beta u_i$ converge uniformly to a bounded continuous function $v_\beta$. A uniform limit of continuously differentiable functions whose partial derivatives converge uniformly is continuously differentiable, and its derivatives are the limits. So $u=v_0$ is $k$ times continuously differentiable, and $\partial^\beta u=v_\beta$. Let $\varepsilon>0$, and let $N$ be such that
$\|u_i-u_j\|_{C^{k,\alpha}(\overline\Omega)}\le\varepsilon$ for $i,j\ge N$. For $|\beta|=k$, $w_{ij}=\partial^\beta(u_i-u_j)$, and $x,y\in\Omega$ we have $|w_{ij}(x)-w_{ij}(y)|\le\varepsilon|x-y|^\alpha$. For $j\to\infty$ we get $[\partial^\beta(u_i-u)]_{\alpha;\Omega}\le\varepsilon$ for $i\ge N$. Hence $u\in C^{k,\alpha}(\overline\Omega)$, and $u_i\to u$ in this space.

(2) Let $\theta=\alpha'/\alpha$ and $x,y\in\Omega$. Then
$$
|u(x)-u(y)|=|u(x)-u(y)|^{1-\theta}\,|u(x)-u(y)|^\theta\le\bigl(2\sup_\Omega|u|\bigr)^{1-\theta}\,\bigl([u]_{\alpha;\Omega}\,|x-y|^\alpha\bigr)^\theta.
$$
As $s^{1-\theta}t^\theta\le\max(s,t)\le s+t$ for $s,t\ge0$, we have $[\partial^\beta u]_{\alpha';\Omega}\le2\sup_\Omega|\partial^\beta u|+[\partial^\beta u]_{\alpha;\Omega}$ for $|\beta|=k$, and the second claim follows.

(3) We have $u(x)v(x)-u(y)v(y)=u(x)\bigl(v(x)-v(y)\bigr)+v(y)\bigl(u(x)-u(y)\bigr)$ and $\bigl|\frac1{u(x)}-\frac1{u(y)}\bigr|=\frac{|u(y)-u(x)|}{|u(x)u(y)|}$.
:::

For $\alpha>1$ the definition would give nothing new: if $\Omega$ is connected, then a function $v$ on $\Omega$ with $|v(x)-v(y)|\le M|x-y|^\alpha$ has the derivative $0$ everywhere, so it is constant.

The derivatives of lower order need a condition on $\Omega$. The next proposition is stated for bounded Lipschitz domains. {prf:ref}`ex-slit-annulus` shows that it is false for some other bounded open sets.

:::{prf:proposition} Hölder spaces on bounded Lipschitz domains
:label: prop-holder-space-lipschitz

Let $\Omega$ be a bounded Lipschitz domain.

1. There is a constant $C$ that depends only on $\Omega$ such that every continuously differentiable function $u$ on $\Omega$ with $|u|\le M$ and $|\nabla u|\le M$ satisfies $|u(x)-u(y)|\le CM\,|x-y|$ for all $x,y\in\Omega$. If $\Omega$ is convex, this holds with $C=1$.
1. Let $0\le j\le k$ and $0<\alpha'\le1$ with $j+\alpha'\le k+\alpha$. Then $C^{k,\alpha}(\overline\Omega)\subseteq C^{j,\alpha'}(\overline\Omega)$, and $\|u\|_{C^{j,\alpha'}(\overline\Omega)}\le C\,\|u\|_{C^{k,\alpha}(\overline\Omega)}$ with a constant $C$ that depends only on $\Omega$, $k$, $\alpha$, and $\alpha'$.
1. If $u,v\in C^{k,\alpha}(\overline\Omega)$, then $uv\in C^{k,\alpha}(\overline\Omega)$, and $\|uv\|_{C^{k,\alpha}(\overline\Omega)}\le C\,\|u\|_{C^{k,\alpha}(\overline\Omega)}\|v\|_{C^{k,\alpha}(\overline\Omega)}$ with a constant $C$ that depends only on $\Omega$, $k$, and $\alpha$.
1. Let $k\ge1$, let $V$ be a bounded Lipschitz domain, and let $\Phi\colon V\to\Omega$ be a map in $C^{k,\alpha}(\overline V)$ whose components have norms at most $M$. Let $0\le j\le k$ and $u\in C^{j,\alpha}(\overline\Omega)$. Then $u\circ\Phi\in C^{j,\alpha}(\overline V)$, and $\|u\circ\Phi\|_{C^{j,\alpha}(\overline V)}\le C\,\|u\|_{C^{j,\alpha}(\overline\Omega)}$ with a constant $C$ that depends only on $\Omega$, $V$, $k$, $\alpha$, and $M$.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-sobolev-embeddings-higher-order`(3) for $j=0$, $k=1$, $p=\infty$, and $\alpha=1$. For convex $\Omega$ it follows from the mean value theorem.

(2) For $j=k$ this is {prf:ref}`prop-holder-space-basic`(2). Let $j<k$ and $|\beta|=j$. The gradient of $\partial^\beta u$ is bounded, so by (1) $\partial^\beta u$ is Lipschitz with a constant $C\|u\|_{C^{k,\alpha}(\overline\Omega)}$. As $\Omega$ is bounded with a diameter $d$, we have $|x-y|\le d^{1-\alpha'}|x-y|^{\alpha'}$ for $x,y\in\Omega$.

(3) By the product rule the derivatives of $uv$ of orders at most $k$ are sums of products of a derivative of $u$ and a derivative of $v$ of orders at most $k$. The norms of these derivatives in $C^{0,\alpha}(\overline\Omega)$ are at most $C\|u\|_{C^{k,\alpha}(\overline\Omega)}$ and $C\|v\|_{C^{k,\alpha}(\overline\Omega)}$ by (2). So the claim follows from {prf:ref}`prop-holder-space-basic`(3).

(4) By (1) the map $\Phi$ is Lipschitz with a constant $CM$. For $j=0$ we get $|u(\Phi(x))-u(\Phi(y))|\le[u]_{\alpha;\Omega}\,(CM|x-y|)^\alpha$. Let $1\le j\le k$, and suppose that the claim holds for $j-1$. By the chain rule
$$
\partial_i(u\circ\Phi)=\sum_{l=1}^n\bigl((\partial_lu)\circ\Phi\bigr)\,\partial_i\Phi_l.
$$
The functions $(\partial_lu)\circ\Phi$ belong to $C^{j-1,\alpha}(\overline V)$ by the assumption, and the functions $\partial_i\Phi_l$ belong to $C^{k-1,\alpha}(\overline V)\subseteq C^{j-1,\alpha}(\overline V)$. By (3) the products belong to $C^{j-1,\alpha}(\overline V)$, with the estimates of the norms.
:::

:::{prf:example} The slit annulus
:label: ex-slit-annulus

Let $\Omega$ be the set of the points $x\in\mathbb{R}^2$ with $1<|x|<2$ that do not lie on the half-line $\{(t,0):t>0\}$, and let $\vartheta(x)\in(0,2\pi)$ be the polar angle of $x$. The gradient of $\vartheta$ is $|x|^{-2}(-x_2,x_1)$. It is the restriction of a function that is infinitely differentiable for $x\ne0$. So $\vartheta$ belongs to $C^{k,\alpha}(\overline\Omega)$ for all $k\ge1$. But for $1<t<2$ and $s\downarrow0$ the points $(t,s)$ and $(t,-s)$ approach each other, while the values of
$\vartheta$ there tend to $0$ and $2\pi$. So $\vartheta$ belongs to no space $C^{0,\alpha}(\overline\Omega)$. The square $\vartheta^2$ has the gradient $2\vartheta\nabla\vartheta$ and does not belong to $C^{1,\alpha}(\overline\Omega)$. Hence none of the parts (1), (2), and (3) of {prf:ref}`prop-holder-space-lipschitz` holds for this set.
:::

## Compactness and interpolation

:::{prf:theorem} Compact inclusions
:label: thm-holder-compact-inclusion

Let $\Omega$ be a bounded Lipschitz domain, let $0\le j\le k$ and $0<\alpha'\le1$, and let $j+\alpha'<k+\alpha$. Then every bounded sequence in $C^{k,\alpha}(\overline\Omega)$ has a subsequence that converges in $C^{j,\alpha'}(\overline\Omega)$ to an element of $C^{k,\alpha}(\overline\Omega)$. So the inclusion $C^{k,\alpha}(\overline\Omega)\to C^{j,\alpha'}(\overline\Omega)$ is a compact operator.
:::

:::{prf:proof}
Let $(u_i)$ be a sequence whose norms in $C^{k,\alpha}(\overline\Omega)$ are at most $M$. By {prf:ref}`prop-holder-space-lipschitz`(2) the functions $\partial^\beta u_i$ with $|\beta|\le k$ are bounded and $\alpha$-Hölder with one constant. Their extensions to the compact set $\overline\Omega$ are equicontinuous. By {prf:ref}`cor-arzela-ascoli-sequences`(2) we can pass to a subsequence such that $\partial^\beta u_i$ converges uniformly for every $|\beta|\le k$. As in the proof of
{prf:ref}`prop-holder-space-basic`(1) the limit $u$ of $(u_i)$ is $k$ times continuously differentiable, $\partial^\beta u_i\to\partial^\beta u$ uniformly, and $\|u\|_{C^{k,\alpha}(\overline\Omega)}\le CM$.

Let $v_i=u_i-u$. If $j=k$, then $\alpha'<\alpha$, and $[\partial^\beta v_i]_{\alpha';\Omega}\to0$ for $|\beta|=k$ by the inequality in {prf:ref}`prop-holder-space-basic`(2). If $j<k$, then for $|\beta|=j$ the functions $\partial^\beta v_i$ and their gradients converge to $0$ uniformly. By {prf:ref}`prop-holder-space-lipschitz`(1) the Lipschitz constants of $\partial^\beta v_i$ tend to $0$, and $[\partial^\beta v_i]_{\alpha';\Omega}\to0$, because $\Omega$ is bounded. In both cases $v_i\to0$ in
$C^{j,\alpha'}(\overline\Omega)$.
:::

:::{prf:corollary} Interpolation inequality
:label: cor-holder-interpolation

Let $\Omega$ be a bounded Lipschitz domain, let $0\le j\le k$ and $0<\alpha'\le1$ with $j+\alpha'<k+\alpha$, and let $\varepsilon>0$. There is a constant $C_\varepsilon$ that depends only on $\Omega$, $j$, $k$, $\alpha$, $\alpha'$, and $\varepsilon$ such that for all $u\in C^{k,\alpha}(\overline\Omega)$
$$
\|u\|_{C^{j,\alpha'}(\overline\Omega)}\le\varepsilon\sum_{|\beta|=k}[\partial^\beta u]_{\alpha;\Omega}+C_\varepsilon\,\sup_\Omega|u|.
$$
:::

:::{prf:proof}
Let $S(u)=\sum_{|\beta|=k}[\partial^\beta u]_{\alpha;\Omega}$ and $N(u)=\sum_{|\beta|\le k}\sup_\Omega|\partial^\beta u|$, so that $S(u)+N(u)$ is the norm in $C^{k,\alpha}(\overline\Omega)$. Suppose that the inequality is false for some $\varepsilon$. Then for every $i\ge1$ there is a function $u_i$ with
$$
\|u_i\|_{C^{j,\alpha'}(\overline\Omega)}=1>\varepsilon\,S(u_i)+i\,\sup_\Omega|u_i|.
$$
So $S(u_i)<\frac1\varepsilon$, and $u_i\to0$ uniformly. If the sequence of the numbers $N(u_i)$ is bounded, then by {prf:ref}`thm-holder-compact-inclusion` a subsequence converges in $C^{j,\alpha'}(\overline\Omega)$. Its limit is $0$, which contradicts $\|u_i\|_{C^{j,\alpha'}(\overline\Omega)}=1$. Otherwise we pass to a subsequence with $N(u_i)\to\infty$. The functions $w_i=u_i/N(u_i)$ satisfy $N(w_i)=1$, $S(w_i)\to0$, and $w_i\to0$ uniformly. By
{prf:ref}`thm-holder-compact-inclusion` and its proof a subsequence converges to $0$ together with all derivatives of orders at most $k$, uniformly on $\Omega$. This contradicts $N(w_i)=1$.
:::

:::{prf:example} Functions that smooth functions do not approximate
:label: ex-holder-cusp

Let $\Omega=(-1,1)$ and $0<\alpha<1$. For $t\in\Omega$ let $u_t(x)=|x-t|^\alpha$. As $\bigl||a|^\alpha-|b|^\alpha\bigr|\le|a-b|^\alpha$ for all real $a$ and $b$, the function $u_t$ belongs to $C^{0,\alpha}(\overline\Omega)$. Let $v$ be a function that is differentiable at the point $t$. Then $|v(x)-v(t)|/|x-t|^\alpha\to0$ for $x\to t$, so
$$
[u_t-v]_{\alpha;\Omega}\ge\lim_{x\to t}\frac{\bigl||x-t|^\alpha-(v(x)-v(t))\bigr|}{|x-t|^\alpha}=1.
$$
So the continuously differentiable functions are not dense in $C^{0,\alpha}(\overline\Omega)$. For $s\ne t$ the function $u_s$ is differentiable at $t$, and $[u_t-u_s]_{\alpha;\Omega}\ge1$. So the uncountable set of the functions $u_t$ is bounded, and any two of its elements have a distance of at least $1$. Hence $C^{0,\alpha}(\overline\Omega)$ is not separable, and {prf:ref}`thm-holder-compact-inclusion` does not hold for $j=k$ and $\alpha'=\alpha$.
:::

## Campanato's theorem

For a measurable set $E\subseteq\mathbb{R}^n$, a point $x\in\mathbb{R}^n$, and $r>0$ let $E_r(x)=E\cap B_r(x)$. If $|E_r(x)|>0$ and $u$ is integrable on $E_r(x)$, let
$$
u_{x,r}=\frac1{|E_r(x)|}\int_{E_r(x)}u\,dy.
$$

:::{prf:definition} Campanato spaces
:label: def-campanato-space

Let $E\subseteq\mathbb{R}^n$ be a bounded measurable set with more than one point and with diameter $d$. The set $E$ satisfies the *interior density condition* with the constant $\kappa>0$ if
$$
|E_r(x)|\ge\kappa\,r^n\qquad\text{for all }x\in E\text{ and }0<r\le2d.
$$
For such a set, for $1\le p<\infty$, and for $\mu\ge0$ the *Campanato space* $\mathcal{L}^{p,\mu}(E)$ consists of the functions $u\in L^p(E)$ for which the number
$$
[u]_{p,\mu;E}=\sup\Bigl\{\Bigl(r^{-\mu}\int_{E_r(x)}|u-u_{x,r}|^p\,dy\Bigr)^{1/p}:x\in E,\ 0<r\le2d\Bigr\}
$$
is finite.
:::

:::{prf:lemma} Sets with the interior density condition
:label: lem-interior-density

1. Let $E$ be a convex open set that is contained in a ball of radius $R$ and that contains a ball of radius $cR$, where $c>0$. Then $|E_r(x)|\ge(c/4)^n\omega_n\,r^n$ for all $x\in\overline E$ and $0<r\le4R$.
1. Every bounded Lipschitz domain satisfies the interior density condition with some constant $\kappa>0$.

:::

:::{prf:proof}
(1) Let $t=\frac r{4R}\le1$. As $E$ is open and convex and $x\in\overline E$, the point $x+t(y-x)$ belongs to $E$ for every $y\in E$. Its distance from $x$ is less than $r$, because $|y-x|\le2R$. So $E_r(x)$ contains the image of $E$ under a dilation with the factor $t$, and the measure of the image is $t^n|E|\ge t^n\omega_n(cR)^n$.

(2) By {prf:ref}`prop-lipschitz-domain-properties`(4) and the compactness of the boundary there are finitely many Lipschitz charts and a number $s_0>0$ such that every $x\in E$ with $\operatorname{dist}(x,\partial E)<s_0$ lies in the cylinder of one of the charts together with $B_{s_0}(x)$. Let $T$, $\gamma$, and $K$ belong to this chart, and let $z=T^{-1}(x)$, so that $z_n>\gamma(z')$. If $|v|<s_0$ and $v_n>K|v'|$, then $z_n+v_n>\gamma(z')+K|v'|\ge\gamma(z'+v')$. So $T(z+v)\in E$.
Hence for $0<r\le s_0$ the set $E_r(x)$ contains a congruent copy of $\{v:|v|<r,\ v_n>K|v'|\}$, whose measure is a positive multiple of $r^n$. If $\operatorname{dist}(x,\partial E)\ge s_0$, then $E_r(x)=B_r(x)$ for $r\le s_0$. For $s_0\le r\le2d$ we use $|E_r(x)|\ge|E_{s_0}(x)|$ and $s_0\ge\frac{s_0}{2d}\,r$.
:::

:::{prf:lemma} Means over concentric balls
:label: lem-campanato-means

Let $\alpha>0$, $\kappa>0$, $M\ge0$, and $R>0$, where $\alpha>1$ is allowed. Let $E\subseteq\mathbb{R}^n$ be measurable, let $u$ be integrable on every bounded subset of $E$, and let $x\in\mathbb{R}^n$ be a point with

$$
|E_r(x)|\ge\kappa\,r^n\quad\text{and}\quad\int_{E_r(x)}|u-u_{x,r}|\,dy\le M\,r^{n+\alpha}\qquad\text{for }0<r\le R.
$$ (eq-campanato-condition-centre)

There is a constant $C$ that depends only on $n$ and $\alpha$ such that the following hold.

1. The limit $\bar u(x)=\lim_{r\to0}u_{x,r}$ exists, and $|\bar u(x)-u_{x,r}|\le\frac{CM}\kappa\,r^\alpha$ for $0<r\le R$.
1. If {eq}`eq-campanato-condition-centre` also holds for a point $y$ in place of $x$, and if $2|x-y|\le R$, then $|\bar u(x)-\bar u(y)|\le\frac{CM}\kappa\,|x-y|^\alpha$.

:::

:::{prf:proof}
(1) Let $0<s\le r\le R$ with $r\le2s$. As $E_s(x)\subseteq E_r(x)$, we have
$$
|u_{x,s}-u_{x,r}|\le\frac1{|E_s(x)|}\int_{E_r(x)}|u-u_{x,r}|\,dy\le\frac{M\,r^{n+\alpha}}{\kappa\,s^n}\le\frac{2^nM}\kappa\,r^\alpha.
$$
For an arbitrary $s\in(0,r]$ we use this inequality for the radii $r,\frac r2,\frac r4,\dots$ until we reach $s$. The sum of the bounds is at most $\frac{2^nM}\kappa\,r^\alpha\sum_{i\ge0}2^{-i\alpha}$. So $|u_{x,s}-u_{x,r}|\le\frac{CM}\kappa\,r^\alpha$ for all $0<s\le r\le R$. Hence the limit exists, and the inequality follows for $s\to0$.

(2) Let $\varrho=|x-y|>0$. As $E_\varrho(y)\subseteq E_{2\varrho}(x)$, we have
$$
|u_{y,\varrho}-u_{x,2\varrho}|\le\frac1{|E_\varrho(y)|}\int_{E_{2\varrho}(x)}|u-u_{x,2\varrho}|\,dz\le\frac{2^{n+\alpha}M}\kappa\,\varrho^\alpha,
$$
and by (1) $|\bar u(x)-u_{x,2\varrho}|$ and $|\bar u(y)-u_{y,\varrho}|$ are at most $\frac{CM}\kappa\,\varrho^\alpha$.
:::

:::{prf:theorem} Campanato's theorem
:label: thm-campanato

Let $E\subseteq\mathbb{R}^n$ be a bounded measurable set that satisfies the interior density condition with the constant $\kappa$, let $d$ be its diameter, and let $1\le p<\infty$. There is a constant $C$ that depends only on $n$, $p$, $\alpha$, and $\kappa$ such that the following hold.

1. If $u$ is $\alpha$-Hölder on $E$, then $u\in\mathcal{L}^{p,n+p\alpha}(E)$, and $[u]_{p,n+p\alpha;E}\le C\,[u]_{\alpha;E}$.
1. If $u\in\mathcal{L}^{p,n+p\alpha}(E)$, then $u$ is equal almost everywhere on $E$ to an $\alpha$-Hölder function $\bar u$ on $E$, and
   $$
   [\bar u]_{\alpha;E}\le C\,[u]_{p,n+p\alpha;E},\qquad\sup_E|\bar u|\le C\,\bigl(d^\alpha\,[u]_{p,n+p\alpha;E}+d^{-n/p}\,\|u\|_{L^p(E)}\bigr).
   $$
1. If $E$ is open and connected and $\mu>n+p$, then the elements of $\mathcal{L}^{p,\mu}(E)$ are equal almost everywhere to constants.

:::

:::{prf:proof}
(1) For $y\in E_r(x)$ the number $|u(y)-u_{x,r}|$ is at most $[u]_{\alpha;E}(2r)^\alpha$, and $|E_r(x)|\le\omega_nr^n$.

(2) and (3) Let $u\in\mathcal{L}^{p,\mu}(E)$ with $\mu>n$, let $\sigma=\frac{\mu-n}p$, and let $M_0=[u]_{p,\mu;E}$. By Hölder's inequality we have for $x\in E$ and $0<r\le2d$
$$
\int_{E_r(x)}|u-u_{x,r}|\,dy\le(\omega_nr^n)^{1-1/p}\,\bigl(r^{n+p\sigma}M_0^p\bigr)^{1/p}=\omega_n^{1-1/p}M_0\,r^{n+\sigma}.
$$
So {prf:ref}`lem-campanato-means` applies to all points $x,y\in E$ with the exponent $\sigma$ and $R=2d$. We get a function $\bar u$ on $E$ with $|\bar u(x)-\bar u(y)|\le CM_0|x-y|^\sigma$ for all $x,y\in E$. The function $\bar u$ is equal to $u$ almost everywhere. For we apply {prf:ref}`thm-bochner-lebesgue-points` to the extension of $u$ by zero to $\mathbb{R}^n$ and to the indicator function of $E$. For almost every $x\in E$ the means of the first function over $B_r(x)$ tend to $u(x)$, and
$|E_r(x)|/|B_r(x)|\to1$. So $u_{x,r}\to u(x)$.

If $\mu=n+p\alpha$, then $\sigma=\alpha$. For $x\in E$ the number $|\bar u(x)-u_{x,2d}|$ is at most $[\bar u]_{\alpha;E}d^\alpha$, since $E_{2d}(x)=E$. By Hölder's inequality $|u_{x,2d}|\le|E|^{-1/p}\|u\|_{L^p(E)}$, and $|E|\ge\kappa(2d)^n$. This proves (2). If $\mu>n+p$, then $\sigma>1$, so on an open set $E$ the function $\bar u$ is differentiable with derivative $0$. If $E$ is moreover connected, $\bar u$ is constant.
:::

In the applications the integrals over balls are often compared for two radii. The following lemma turns such a comparison into a power of the radius.

:::{prf:lemma} Decay of monotone functions
:label: lem-decay-iteration

Let $a>b>0$ and $K\ge1$. There are numbers $\varepsilon_0>0$ and $C$ that depend only on $a$, $b$, and $K$ such that the following holds. Let $R>0$ and $M\ge0$, and let $\varphi\colon(0,R]\to[0,\infty)$ be a nondecreasing function with
$$
\varphi(\varrho)\le K\,\Bigl(\Bigl(\frac\varrho r\Bigr)^a+\varepsilon_0\Bigr)\varphi(r)+M\,r^b\qquad\text{for }0<\varrho\le r\le R.
$$
Then
$$
\varphi(\varrho)\le C\,\Bigl(\Bigl(\frac\varrho r\Bigr)^b\varphi(r)+M\,\varrho^b\Bigr)\qquad\text{for }0<\varrho\le r\le R.
$$
:::

:::{prf:proof}
Let $c=\frac12(a+b)$. We choose $\tau\in(0,1)$ with $2K\tau^a\le\tau^c$, and we let $\varepsilon_0=\tau^a$. Then $\varphi(\tau r)\le\tau^c\varphi(r)+Mr^b$ for $0<r\le R$. By induction we get for all $j\ge0$
$$
\varphi(\tau^jr)\le\tau^{cj}\varphi(r)+M\,r^b\sum_{i=0}^{j-1}\tau^{c(j-1-i)}\,\tau^{bi}\le\tau^{bj}\varphi(r)+M\,r^b\,\tau^{b(j-1)}\sum_{l=0}^\infty\tau^{(c-b)l}.
$$
For $0<\varrho\le r$ we choose $j\ge0$ with $\tau^{j+1}r<\varrho\le\tau^jr$. Then $\varphi(\varrho)\le\varphi(\tau^jr)$ and $\tau^jr<\varrho/\tau$, and the claim follows.
:::

% history

The condition that now bears his name occurs in Hölder's dissertation of 1882, where it ensures
that the potential of a volume has second derivatives {cite:p}`Hoelder1882`. Schauder worked with
norms of this kind in 1934, in his paper on linear elliptic equations of second order
{cite:p}`Schauder1934`. The interpolation inequality and the compactness of the inclusions are
given here as in the book of Gilbarg and Trudinger, but with a proof by compactness in place of
explicit constants {cite:p}`GilbargTrudinger2001`.

Campanato introduced the spaces of functions defined by the decay of their mean oscillation in
1963, and he proved that they consist of Hölder functions if the exponent is larger than the
dimension {cite:p}`Campanato1963`. The open sets in his paper are bounded and connected, and they
satisfy the interior density condition for small radii. In a footnote he remarks that for
exponents larger than $n+p$ the functions are constant. The proof on this page follows his paper.
Gilbarg and Trudinger note that his approach leads from estimates in Hilbert spaces to the
estimates of Schauder without the theory of potentials {cite:p}`GilbargTrudinger2001`.

% formalisation-note

The results are formalised in Tau Ceti (by the Tau Ceti contributors). The spaces $C^{k,\alpha}(\overline\Omega)$ are in the folder `TauCeti/Analysis/Holder`. The definition and the inclusions on convex sets are in `OpenSet/Basic.lean`, the results on Lipschitz domains in `LipschitzDomain.lean`, the compact inclusions in `Inclusion.lean` and `OpenSet/Compact.lean`, and the function $|x|^\alpha$ in `Little/Cusp.lean`. Campanato's theorem is in the file `Campanato.lean` of the folder `TauCeti/MeasureTheory/Function`, and the lemma on monotone functions in `DecayIteration.lean` of the folder `TauCeti/Analysis/SpecificLimits`.
