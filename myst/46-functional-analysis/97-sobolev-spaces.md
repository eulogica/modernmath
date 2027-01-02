(sec-sobolev-spaces)=
# Sobolev spaces

The Sobolev space $W^{1,p}(\Omega)$ of an open set $\Omega\subseteq\mathbb{R}^n$ consists of the functions in $L^p(\Omega)$ whose first partial derivatives are also functions
in $L^p(\Omega)$, where derivatives are understood in the weak sense, through integration by parts. For example $|x|$ is not differentiable at $0$, but it belongs to $W^{1,p}(-1,1)$ for
every $p$, and its weak derivative is the sign of $x$. Sobolev spaces are complete, and they are reflexive for $1<p<\infty$. For these reasons the problems of the calculus of
variations and the boundary value problems for elliptic equations are solved in them ([](#sec-direct-method) and [](#sec-dirichlet-problem)).

This page contains:

* weak derivatives ({prf:ref}`def-weak-derivative`) with their properties ({prf:ref}`prop-weak-derivative-properties`), mollification ({prf:ref}`lem-mollification`), and the fundamental lemma of the calculus of variations ({prf:ref}`lem-fundamental-lemma-calculus-variations`);
* the spaces $W^{1,p}(\Omega)$ and $H^1(\Omega)$ ({prf:ref}`def-sobolev-space`), their completeness and reflexivity ({prf:ref}`thm-sobolev-space-banach`), and their weak limits ({prf:ref}`prop-sobolev-weak-limits`);
* the spaces $W^{1,p}_0(\Omega)$ of the functions with boundary values zero ({prf:ref}`def-sobolev-zero-boundary`), and functions with prescribed boundary values;
* the Poincaré inequality ({prf:ref}`thm-poincare-inequality`) and the Rellich–Kondrachov theorem ({prf:ref}`thm-rellich-kondrachov`), which turns bounds of the gradients into convergence in $L^p(\Omega)$.

**Conventions.** Throughout, $n\ge1$, the set $\Omega\subseteq\mathbb{R}^n$ is open and not empty, and functions are real-valued. Integrals and null sets refer to Lebesgue measure, and functions that
are equal almost everywhere are identified. We write $|x|$ for the Euclidean norm and $x\cdot y$ for the inner product of $\mathbb{R}^n$. The spaces $L^p(\Omega)$ are those of {prf:ref}`thm-lp-spaces`, and
$p'$ is the conjugate exponent of $p$. For a measurable map $U\colon\Omega\to\mathbb{R}^m$ we write $\|U\|_p$ for the norm of $|U|$ in $L^p(\Omega)$, and $L^p(\Omega;\mathbb{R}^m)$ for the space of the maps for which it is
finite. A *test function* on $\Omega$ is an infinitely differentiable function $\Omega\to\mathbb{R}$ with compact support contained in $\Omega$. The test functions form the vector space $C_c^\infty(\Omega)$, and we extend them by
zero to $\mathbb{R}^n$. A measurable function is *locally integrable* on $\Omega$ if it is integrable on every compact subset of $\Omega$. By Hölder's inequality the functions in $L^p(\Omega)$ are locally integrable.
Only derivatives of first order are treated here; those of higher order are the subject of [](#sec-sobolev-spaces-higher-order). No regularity of the boundary of $\Omega$ is assumed.

## Weak derivatives

:::{prf:definition} Weak derivative
:label: def-weak-derivative

Let $u$ be a locally integrable function on $\Omega$ and $1\le i\le n$. A locally integrable function $g$ on $\Omega$ is the $i$-th *weak partial derivative* of $u$, written $g=\partial_iu$, if
$$
\int_\Omega u\,\partial_i\varphi\,dx=-\int_\Omega g\,\varphi\,dx\qquad\text{for all }\varphi\in C_c^\infty(\Omega).
$$
If $u$ has weak partial derivatives $\partial_1u,\dots,\partial_nu$ on $\Omega$, the map $\nabla u=(\partial_1u,\dots,\partial_nu)$ is its *weak gradient*, and we say that $u$ is *weakly differentiable* on $\Omega$.
:::

Weak derivatives are unique, and they agree with the classical ones for continuously differentiable functions ({prf:ref}`prop-weak-derivative-properties`). Functions are approximated by smooth ones as follows.
We fix a test function $\varrho\ge0$ on $\mathbb{R}^n$ with $\int\varrho\,dx=1$ that vanishes outside the unit ball, for instance a multiple of the function equal to $\exp(1/(|x|^2-1))$ for $|x|<1$ and to $0$ for $|x|\ge1$. For
$\varepsilon>0$ let $\varrho_\varepsilon(x)=\varepsilon^{-n}\varrho(x/\varepsilon)$, and for a locally integrable function $u$ on $\mathbb{R}^n$ let
$$
(\varrho_\varepsilon*u)(x)=\int_{\mathbb{R}^n}\varrho_\varepsilon(x-y)\,u(y)\,dy=\int_{\mathbb{R}^n}\varrho_\varepsilon(z)\,u(x-z)\,dz.
$$

:::{prf:lemma} Mollification
:label: lem-mollification

Let $1\le p\le\infty$ and $\varepsilon>0$.

1. If $u$ is locally integrable on $\mathbb{R}^n$, then $\varrho_\varepsilon*u$ is infinitely differentiable, and $\partial_i(\varrho_\varepsilon*u)=(\partial_i\varrho_\varepsilon)*u$ for all $i$. If $u$ vanishes almost everywhere outside a compact set
   $K$, then $\varrho_\varepsilon*u$ vanishes outside $\{x:\operatorname{dist}(x,K)\le\varepsilon\}$.
1. If $u\in L^p(\mathbb{R}^n)$, then $\|\varrho_\varepsilon*u\|_p\le\|u\|_p$ and $|(\varrho_\varepsilon*u)(x)|\le\|\varrho_\varepsilon\|_{p'}\|u\|_p$ for all $x\in\mathbb{R}^n$.
1. If $u\in L^p(\mathbb{R}^n)$ and $p<\infty$, then $\varrho_\varepsilon*u\to u$ in $L^p(\mathbb{R}^n)$ as $\varepsilon\to0$.
1. If $p<\infty$, the test functions on $\Omega$ are dense in $L^p(\Omega)$.

:::

:::{prf:proof}
(1) For $x$ in a bounded set only the values of $u$ on a compact set enter in the integral, and the difference quotients of $\varrho_\varepsilon$ in the direction of the $i$-th coordinate converge uniformly to
$\partial_i\varrho_\varepsilon$. So one can differentiate under the integral, and one can repeat this with $\partial_i\varrho_\varepsilon$ in place of $\varrho_\varepsilon$. If $\operatorname{dist}(x,K)>\varepsilon$, then $\varrho_\varepsilon(x-y)=0$ for all $y\in K$.

(2) The second inequality is Hölder's inequality. The first one is clear for $p=\infty$. Let $p<\infty$. The measure $\varrho_\varepsilon(x-y)\,dy$ has total mass $1$, so Hölder's inequality for this measure gives
$|(\varrho_\varepsilon*u)(x)|^p\le\int\varrho_\varepsilon(x-y)|u(y)|^p\,dy$. We integrate over $x$ and exchange the integrals.

(3) First let $v$ be continuous with compact support $K$. Then $|(\varrho_\varepsilon*v)(x)-v(x)|\le\sup_{|z|\le\varepsilon}|v(x-z)-v(x)|$ for all $x$, so $\varrho_\varepsilon*v\to v$ uniformly, because $v$ is uniformly continuous. For
$\varepsilon\le1$ these functions vanish outside $\{x:\operatorname{dist}(x,K)\le1\}$, so the convergence holds in $L^p(\mathbb{R}^n)$ too. Now let $u\in L^p(\mathbb{R}^n)$ and $\delta>0$. There is a continuous function $v$ with compact support and
$\|u-v\|_p<\delta$. By (2) we have $\|\varrho_\varepsilon*u-u\|_p\le\|\varrho_\varepsilon*(u-v)\|_p+\|\varrho_\varepsilon*v-v\|_p+\|v-u\|_p\le2\delta+\|\varrho_\varepsilon*v-v\|_p$, and the last term tends to $0$.

(4) Let $u\in L^p(\Omega)$, extended by zero. For $j\ge1$ let $K_j$ be the compact set of all $x\in\Omega$ with $|x|\le j$ whose distance from $\mathbb{R}^n\setminus\Omega$ is at least $2/j$, and let $u_j$ be equal to $u$ on $K_j$ and
to $0$ elsewhere. As $\Omega=\bigcup_jK_j$, we have $u_j\to u$ in $L^p$ by dominated convergence. If $\varepsilon\le1/j$, then $\varrho_\varepsilon*u_j$ is a test function on $\Omega$ by (1), and it converges to $u_j$ as $\varepsilon\to0$ by (3).
:::

:::{prf:lemma} Fundamental lemma of the calculus of variations
:label: lem-fundamental-lemma-calculus-variations

Let $u$ be a locally integrable function on $\Omega$ with $\int_\Omega u\varphi\,dx=0$ for all $\varphi\in C_c^\infty(\Omega)$. Then $u=0$ almost everywhere.
:::

:::{prf:proof}
Let $K\subseteq\Omega$ be compact, and let $v$ be equal to the sign of $u$ on $K$ and to $0$ elsewhere. Let $r>0$ be such that $K'=\{x:\operatorname{dist}(x,K)\le r\}$ is contained in $\Omega$. For $\varepsilon\le r$ the function
$\varrho_\varepsilon*v$ is a test function on $\Omega$ that vanishes outside $K'$, and $|\varrho_\varepsilon*v|\le1$ ({prf:ref}`lem-mollification`). As $\varrho_\varepsilon*v\to v$ in $L^1(\mathbb{R}^n)$, there is a sequence $\varepsilon_j\to0$ with
$\varrho_{\varepsilon_j}*v\to v$ almost everywhere. Dominated convergence, with the bound $|u|$ on $K'$, gives $0=\int_\Omega u\,(\varrho_{\varepsilon_j}*v)\,dx\to\int_\Omega uv\,dx=\int_K|u|\,dx$. So $u=0$ almost everywhere on $K$, and $\Omega$ is a
countable union of compact sets.
:::

:::{prf:proposition} Properties of weak derivatives
:label: prop-weak-derivative-properties

1. A locally integrable function on $\Omega$ has at most one weak gradient, up to equality almost everywhere. If $u$ and $v$ are weakly differentiable on $\Omega$ and $a,b\in\mathbb{R}$, then $au+bv$ is weakly differentiable with
   $\nabla(au+bv)=a\nabla u+b\nabla v$, and the restriction of $u$ to an open subset $\Omega'$ of $\Omega$ is weakly differentiable on $\Omega'$ with weak gradient the restriction of $\nabla u$.
1. If $u$ is continuously differentiable on $\Omega$, its gradient is its weak gradient.
1. If $u$ is weakly differentiable on $\Omega$ and $\zeta\colon\Omega\to\mathbb{R}$ is infinitely differentiable, then $\zeta u$ is weakly differentiable, and $\nabla(\zeta u)=\zeta\nabla u+u\nabla\zeta$.
1. Let $(u_k)$ be a sequence of weakly differentiable functions on $\Omega$, and let $u$ and $U_1,\dots,U_n$ be locally integrable functions on $\Omega$ such that $\int_K|u_k-u|\,dx\to0$ and $\int_K|\partial_iu_k-U_i|\,dx\to0$ for every compact set $K\subseteq\Omega$ and all $i$. Then
   $u$ is weakly differentiable, and $\nabla u=(U_1,\dots,U_n)$.
1. If $u$ is weakly differentiable on $\mathbb{R}^n$, then $\partial_i(\varrho_\varepsilon*u)=\varrho_\varepsilon*\partial_iu$ for all $\varepsilon>0$ and all $i$.

:::

:::{prf:proof}
(1) If $g$ and $h$ are $i$-th weak derivatives of $u$, then $\int_\Omega(g-h)\varphi\,dx=0$ for all test functions $\varphi$, so $g=h$ almost everywhere by {prf:ref}`lem-fundamental-lemma-calculus-variations`. The other claims are clear from the definition, because
test functions on $\Omega'$ are test functions on $\Omega$.

(2) Let $\varphi$ be a test function on $\Omega$. The function $u\varphi$, extended by zero, is continuously differentiable on $\mathbb{R}^n$ and has compact support, so $\int\partial_i(u\varphi)\,dx=0$, as one sees by integrating first over the
$i$-th coordinate. As $\partial_i(u\varphi)=u\,\partial_i\varphi+\varphi\,\partial_iu$, this is the claim.

(3) If $\varphi$ is a test function, so is $\zeta\varphi$, and $\int\zeta u\,\partial_i\varphi\,dx=\int u\,\partial_i(\zeta\varphi)\,dx-\int u\varphi\,\partial_i\zeta\,dx=-\int(\zeta\,\partial_iu+u\,\partial_i\zeta)\varphi\,dx$.

(4) Let $\varphi$ be a test function with support $K$. As $\varphi$ and $\partial_i\varphi$ are bounded and vanish outside $K$, both sides of $\int u_k\,\partial_i\varphi\,dx=-\int\partial_iu_k\,\varphi\,dx$ converge, and the limits give
$\int u\,\partial_i\varphi\,dx=-\int U_i\varphi\,dx$.

(5) For $x\in\mathbb{R}^n$ the function $y\mapsto\varrho_\varepsilon(x-y)$ is a test function whose $i$-th derivative is $-(\partial_i\varrho_\varepsilon)(x-y)$. So {prf:ref}`lem-mollification`(1) gives
$\partial_i(\varrho_\varepsilon*u)(x)=\int(\partial_i\varrho_\varepsilon)(x-y)\,u(y)\,dy=\int\varrho_\varepsilon(x-y)\,\partial_iu(y)\,dy$.
:::

A locally integrable function $u$ on $\Omega$ defines the distribution $\varphi\mapsto\int_\Omega u\varphi\,dx$, and $g$ is the $i$-th weak derivative of $u$ if and only if the distribution of $g$ is the $i$-th derivative of the distribution of $u$
({prf:ref}`prop-operations-distributions`(4)). A distribution on a connected open set whose first derivatives are all equal to $0$ is a constant function ({prf:ref}`thm-vanishing-derivatives-distributions`). So if $\Omega$ is connected, a weakly differentiable function on $\Omega$ with
weak gradient $0$ is equal to a constant almost everywhere. If $\Omega$ is an open interval and $x_0\in\Omega$, a locally integrable function $u$ has the weak derivative $g$ if and only if there is $c\in\mathbb{R}$ with $u(x)=c+\int_{x_0}^xg(t)\,dt$ for almost every $x$
({prf:ref}`prop-distributions-interval`(2)).

:::{prf:example} A kink, a jump, and a pole
:label: ex-weak-derivatives

1. The function $|x|$ on $\mathbb{R}$ is weakly differentiable, and its weak derivative is the sign of $x$. This follows by integrating $|x|\varphi'(x)$ by parts on the two half-lines.
1. The function $u$ on $\mathbb{R}$ with $u(x)=1$ for $x>0$ and $u(x)=0$ for $x\le0$ is not weakly differentiable, although it is differentiable at every point except $0$. If $g$ were its weak derivative, then
   $\int g\varphi\,dx=-\int_0^\infty\varphi'\,dx=\varphi(0)$ for all test functions $\varphi$. So $g=0$ almost everywhere on $\mathbb{R}\setminus\{0\}$ by {prf:ref}`lem-fundamental-lemma-calculus-variations`, and hence $\varphi(0)=0$ for all test functions $\varphi$, which is false.
1. Let $n\ge2$, let $B$ be the open unit ball of $\mathbb{R}^n$, and let $0<a<n-1$. The function $u(x)=|x|^{-a}$ is weakly differentiable on $B$ with $\nabla u(x)=-a|x|^{-a-2}x$. In fact the functions $u_\delta(x)=(|x|^2+\delta^2)^{-a/2}$ with $\delta>0$ are
   smooth and satisfy $0\le u_\delta\le|x|^{-a}$ and $|\nabla u_\delta|\le a|x|^{-a-1}$. These bounds are integrable on $B$, because $a+1<n$. For $\delta\to0$ dominated convergence gives the convergence of $u_\delta$ and $\nabla u_\delta$ in $L^1(B)$, and
   {prf:ref}`prop-weak-derivative-properties`(4) applies. If $1\le p<n$ and $(a+1)p<n$, then $u$ and $|\nabla u|$ belong to $L^p(B)$, so an unbounded function can have weak derivatives in $L^p$.

:::

## Sobolev spaces

:::{prf:definition} Sobolev space
:label: def-sobolev-space

Let $1\le p\le\infty$. The *Sobolev space* $W^{1,p}(\Omega)$ is the vector space of all $u\in L^p(\Omega)$ that are weakly differentiable on $\Omega$ with $|\nabla u|\in L^p(\Omega)$, with the norm
$$
\|u\|_{1,p}=\bigl\|(|u|^2+|\nabla u|^2)^{1/2}\bigr\|_p.
$$
We write $H^1(\Omega)=W^{1,2}(\Omega)$. The norm of $H^1(\Omega)$ comes from the inner product
$$
\langle u,v\rangle_{H^1}=\int_\Omega(uv+\nabla u\cdot\nabla v)\,dx,\qquad\text{so}\qquad\|u\|_{1,2}^2=\|u\|_2^2+\|\nabla u\|_2^2.
$$
:::

For every $u\in W^{1,p}(\Omega)$ we have
$$
\max(\|u\|_p,\|\nabla u\|_p)\le\|u\|_{1,p}\le\|u\|_p+\|\nabla u\|_p,
$$
so the norm is equivalent to the others in use, such as $\|u\|_p+\sum_i\|\partial_iu\|_p$. The maps $u\mapsto u$ and $u\mapsto\partial_iu$ from $W^{1,p}(\Omega)$ to $L^p(\Omega)$ are linear and bounded with norm at most $1$.

:::{prf:theorem} Completeness, separability, and reflexivity
:label: thm-sobolev-space-banach

The Sobolev space $W^{1,p}(\Omega)$ is a Banach space for $1\le p\le\infty$, it is separable for $1\le p<\infty$, and it is reflexive for $1<p<\infty$. The space $H^1(\Omega)$ is a separable Hilbert space.
:::

:::{prf:proof}
The space $L^p(\Omega;\mathbb{R}^{n+1})$ is isomorphic to the space $L^p(\Omega\times\{0,\dots,n\})$ for the product of Lebesgue measure and counting measure, because all norms on $\mathbb{R}^{n+1}$ are equivalent. So it is a
Banach space, separable for $p<\infty$, and reflexive for $1<p<\infty$ ({prf:ref}`ex-reflexive-spaces`). The map $u\mapsto(u,\nabla u)$ is a linear isometry of $W^{1,p}(\Omega)$ onto a subspace $G$ of it. The subspace $G$ is
closed: if $u_k\to u$ and $\nabla u_k\to U$ in $L^p$, then these sequences converge in $L^1(K)$ for every compact $K\subseteq\Omega$ by Hölder's inequality, so $\nabla u=U$ by {prf:ref}`prop-weak-derivative-properties`(4). Closed subspaces of
Banach spaces are Banach spaces, subsets of separable metric spaces are separable ({prf:ref}`thm-separable-metric-spaces`), and closed subspaces of reflexive spaces are reflexive ({prf:ref}`prop-reflexive-permanence`).
:::

:::{prf:proposition} Weak convergence in Sobolev spaces
:label: prop-sobolev-weak-limits

Let $1\le p\le\infty$ and let $(u_k)$ be a sequence in $W^{1,p}(\Omega)$.

1. If $u_k\rightharpoonup u$ and $\partial_iu_k\rightharpoonup U_i$ in $L^p(\Omega)$ for all $i$, then $u\in W^{1,p}(\Omega)$, $\nabla u=(U_1,\dots,U_n)$, and $u_k\rightharpoonup u$ in $W^{1,p}(\Omega)$. Conversely, if $u_k\rightharpoonup u$ in $W^{1,p}(\Omega)$, then $u_k\rightharpoonup u$ and
   $\partial_iu_k\rightharpoonup\partial_iu$ in $L^p(\Omega)$ for all $i$.
1. Let $1<p<\infty$, let the sequence $(\nabla u_k)$ be bounded in $L^p$, and let $u_k\rightharpoonup u$ in $L^p(\Omega)$, for instance $u_k\to u$ in $L^p(\Omega)$. Then $u\in W^{1,p}(\Omega)$, $u_k\rightharpoonup u$ in $W^{1,p}(\Omega)$, and
   $\|\nabla u\|_p\le\liminf_k\|\nabla u_k\|_p$.

:::

:::{prf:proof}
(1) Bounded operators are continuous for the weak topologies ({prf:ref}`prop-weak-continuity-operators`), so the converse holds. Assume that $u_k\rightharpoonup u$ and $\partial_iu_k\rightharpoonup U_i$ for all $i$. A bounded functional on
$L^p(\Omega;\mathbb{R}^{n+1})$ is a sum of bounded functionals of the components, so $(u_k,\nabla u_k)\rightharpoonup(u,U)$ in this space. By the proof of {prf:ref}`thm-sobolev-space-banach` the pairs $(v,\nabla v)$ with $v\in W^{1,p}(\Omega)$ form a closed subspace. It is weakly closed by Mazur's
theorem ({prf:ref}`thm-mazur`), so $U=\nabla u$. By the Hahn–Banach theorem ({prf:ref}`thm-hahn-banach`) every bounded functional on this subspace is the restriction of a bounded functional on $L^p(\Omega;\mathbb{R}^{n+1})$, so $u_k\rightharpoonup u$ in $W^{1,p}(\Omega)$.

(2) The sequence $(u_k)$ is bounded in $L^p(\Omega)$ ({prf:ref}`prop-weak-convergence`), so it is bounded in $W^{1,p}(\Omega)$. As this space is reflexive, every subsequence has a further subsequence that converges weakly in $W^{1,p}(\Omega)$ ({prf:ref}`thm-eberlein-smulian`). Its limit is $u$ by (1),
because weak limits in $L^p(\Omega)$ are unique. Hence $u\in W^{1,p}(\Omega)$ and $u_k\rightharpoonup u$ in $W^{1,p}(\Omega)$. So $\nabla u_k\rightharpoonup\nabla u$ in $L^p(\Omega;\mathbb{R}^n)$, and the norm of the weak limit is at most $\liminf_k\|\nabla u_k\|_p$ ({prf:ref}`prop-weak-convergence`).
:::

## Boundary values

A function in $L^p(\Omega)$ has no values at the points of the boundary of $\Omega$. The condition that a function in a Sobolev space vanishes on the boundary is expressed by approximation with test functions.

:::{prf:definition} Functions with boundary values zero
:label: def-sobolev-zero-boundary

Let $1\le p<\infty$. The space $W^{1,p}_0(\Omega)$ is the closure of $C_c^\infty(\Omega)$ in $W^{1,p}(\Omega)$. We write $H^1_0(\Omega)=W^{1,2}_0(\Omega)$, and $H^{-1}(\Omega)$ for the dual space of $H^1_0(\Omega)$. Let $g\in W^{1,p}(\Omega)$. The elements of
$$
g+W^{1,p}_0(\Omega)=\{u\in W^{1,p}(\Omega):u-g\in W^{1,p}_0(\Omega)\}
$$
are the functions in $W^{1,p}(\Omega)$ *with the boundary values of* $g$.
:::

If $\Omega$ is bounded and is, near each of its boundary points, the region on one side of the graph of a Lipschitz function, the functions in $W^{1,p}(\Omega)$ have traces on $\partial\Omega$, and $W^{1,p}_0(\Omega)$ consists of the functions with trace zero ([](#sec-traces-sobolev-functions)).

:::{prf:proposition} Extension by zero
:label: prop-sobolev-zero-boundary

Let $1\le p<\infty$.

1. If $u\in W^{1,p}_0(\Omega)$ and $\overline{u}$ and $\overline{\nabla u}$ are the extensions of $u$ and $\nabla u$ by zero to $\mathbb{R}^n$, then $\overline{u}\in W^{1,p}(\mathbb{R}^n)$ and $\nabla\overline{u}=\overline{\nabla u}$. In particular $\|\overline{u}\|_{1,p}=\|u\|_{1,p}$.
1. If $u\in W^{1,p}(\Omega)$ vanishes almost everywhere outside a compact subset of $\Omega$, then $u\in W^{1,p}_0(\Omega)$.
1. $W^{1,p}_0(\mathbb{R}^n)=W^{1,p}(\mathbb{R}^n)$.
1. For every $g\in W^{1,p}(\Omega)$ the set $g+W^{1,p}_0(\Omega)$ is closed for the norm and weakly closed in $W^{1,p}(\Omega)$.

:::

:::{prf:proof}
(1) This is clear for test functions. Let $(\varphi_k)$ be a sequence of test functions on $\Omega$ that converges to $u$ in $W^{1,p}(\Omega)$. The extensions of $\varphi_k$ and $\nabla\varphi_k$ converge to $\overline{u}$ and $\overline{\nabla u}$ in $L^p$, so
$\nabla\overline{u}=\overline{\nabla u}$ by {prf:ref}`prop-weak-derivative-properties`(4).

(2) Let $u$ vanish almost everywhere outside the compact set $K\subseteq\Omega$. Then $\nabla u=0$ almost everywhere on $\Omega\setminus K$ ({prf:ref}`prop-weak-derivative-properties`(1)). Let $r>0$ be such that
$K_{3r}=\{x:\operatorname{dist}(x,K)\le3r\}$ is contained in $\Omega$. Let $\zeta=\varrho_r*w$, where $w$ is the function equal to $1$ on $K_{2r}$ and to $0$ elsewhere. This is a test function on $\Omega$ that is equal to $1$ on $K_r$. For a test function $\varphi$ on
$\mathbb{R}^n$ we have
$$
\int_{\mathbb{R}^n}\overline{u}\,\partial_i\varphi\,dx=\int_\Omega u\,\partial_i(\zeta\varphi)\,dx=-\int_\Omega\partial_iu\,\zeta\varphi\,dx=-\int_{\mathbb{R}^n}\overline{\partial_iu}\,\varphi\,dx,
$$
because $\zeta=1$ in a neighbourhood of $K$. So $\overline{u}\in W^{1,p}(\mathbb{R}^n)$ with $\nabla\overline{u}=\overline{\nabla u}$. For $\varepsilon\le r$ the function $\varrho_\varepsilon*\overline{u}$ is a test function on $\Omega$, and for $\varepsilon\to0$ it converges to $\overline{u}$, while
its derivatives $\varrho_\varepsilon*\partial_i\overline{u}$ converge to $\partial_i\overline{u}$ in $L^p(\mathbb{R}^n)$ ({prf:ref}`lem-mollification`(3) and {prf:ref}`prop-weak-derivative-properties`(5)). So $u\in W^{1,p}_0(\Omega)$.

(3) Let $u\in W^{1,p}(\mathbb{R}^n)$, let $\zeta$ be a test function on $\mathbb{R}^n$ with $0\le\zeta\le1$ and $\zeta(x)=1$ for $|x|\le1$, and let $\zeta_j(x)=\zeta(x/j)$ for $j\ge1$. By {prf:ref}`prop-weak-derivative-properties`(3) we have
$\nabla(\zeta_ju)=\zeta_j\nabla u+u\nabla\zeta_j$, and $|\nabla\zeta_j|\le\frac1j\sup|\nabla\zeta|$. By dominated convergence $\zeta_ju\to u$ in $W^{1,p}(\mathbb{R}^n)$. The functions $\zeta_ju$ belong to the closed subspace $W^{1,p}_0(\mathbb{R}^n)$ by (2).

(4) The set is a translate of a closed subspace, so it is closed and convex, and it is weakly closed by Mazur's theorem ({prf:ref}`thm-mazur`).
:::

## The Poincaré inequality

:::{prf:theorem} Poincaré inequality
:label: thm-poincare-inequality

Let $1\le p<\infty$, and let $\Omega$ lie between two parallel hyperplanes at distance $d>0$, that is, let there be a unit vector $e\in\mathbb{R}^n$ and $a\in\mathbb{R}$ with $a\le x\cdot e\le a+d$ for all $x\in\Omega$. Then
$$
\|u\|_p\le d\,\|\nabla u\|_p\qquad\text{for all }u\in W^{1,p}_0(\Omega).
$$
This holds in particular if $\Omega$ is bounded with diameter $d$.
:::

:::{prf:proof}
Both sides are continuous on $W^{1,p}(\Omega)$, so we can assume that $u$ is a test function on $\Omega$, extended by zero. After a rotation, which changes neither Lebesgue measure nor $|\nabla u|$, let $e$ be the first coordinate vector, and write $x=(s,y)$ with $s\in\mathbb{R}$ and
$y\in\mathbb{R}^{n-1}$. As $u(s,y)=0$ for $s<a$, we have $u(a,y)=0$. For $a\le s\le a+d$ Hölder's inequality gives
$$
|u(s,y)|=\Bigl|\int_a^s\partial_1u(t,y)\,dt\Bigr|\le d^{1-1/p}\Bigl(\int_a^{a+d}|\nabla u(t,y)|^p\,dt\Bigr)^{1/p}.
$$
We take the $p$-th power and integrate over $s\in[a,a+d]$ and $y\in\mathbb{R}^{n-1}$. This gives $\|u\|_p^p\le d^{p}\|\nabla u\|_p^p$.
:::

:::{prf:corollary} Norms and boundary values
:label: cor-poincare-boundary-values

Let $1\le p<\infty$, and let $\Omega$ lie between two parallel hyperplanes at distance $d>0$.

1. For $u\in W^{1,p}_0(\Omega)$ we have $\|\nabla u\|_p\le\|u\|_{1,p}\le(1+d)\|\nabla u\|_p$, and $\|u\|_{1,2}^2\le(1+d^2)\|\nabla u\|_2^2$ if $p=2$. So $\|\nabla u\|_p$ is an equivalent norm on $W^{1,p}_0(\Omega)$.
1. Let $g\in W^{1,p}(\Omega)$. Then $\|u\|_{1,p}\le(1+d)\|\nabla u\|_p+(2+d)\|g\|_{1,p}$ for all $u\in g+W^{1,p}_0(\Omega)$.
1. If $\Omega$ is bounded, the constant functions other than $0$ belong to $W^{1,p}(\Omega)$, but not to $W^{1,p}_0(\Omega)$.

:::

:::{prf:proof}
(1) This follows from $\|u\|_{1,p}\le\|u\|_p+\|\nabla u\|_p$, from $\|u\|_{1,2}^2=\|u\|_2^2+\|\nabla u\|_2^2$, and from {prf:ref}`thm-poincare-inequality`.

(2) By (1) we have $\|u-g\|_{1,p}\le(1+d)\|\nabla u-\nabla g\|_p\le(1+d)\|\nabla u\|_p+(1+d)\|g\|_{1,p}$, and $\|u\|_{1,p}\le\|u-g\|_{1,p}+\|g\|_{1,p}$.

(3) A constant function $c$ has weak gradient $0$. If it belongs to $W^{1,p}_0(\Omega)$, then $\|c\|_p=0$ by {prf:ref}`thm-poincare-inequality`, so $c=0$.
:::

:::{prf:example} No Poincaré inequality on the whole space
:label: ex-poincare-whole-space

Let $1\le p<\infty$, let $u\ne0$ be a test function on $\mathbb{R}^n$, and let $u_j(x)=u(x/j)$ for $j\ge1$. Then $\|u_j\|_p=j^{n/p}\|u\|_p$ and $\|\nabla u_j\|_p=j^{n/p-1}\|\nabla u\|_p$, so $\|u_j\|_p/\|\nabla u_j\|_p$ tends to $\infty$. Hence there is no constant
$C$ with $\|u\|_p\le C\|\nabla u\|_p$ for all $u\in W^{1,p}(\mathbb{R}^n)$.
:::

## Compactness

:::{prf:proposition} Translations of Sobolev functions
:label: prop-sobolev-translations

Let $1\le p<\infty$ and $u\in W^{1,p}(\mathbb{R}^n)$. For $h\in\mathbb{R}^n$ and $\varepsilon>0$ we have
$$
\|u(\cdot+h)-u\|_p\le|h|\,\|\nabla u\|_p\qquad\text{and}\qquad\|\varrho_\varepsilon*u-u\|_p\le\varepsilon\,\|\nabla u\|_p.
$$
:::

:::{prf:proof}
By {prf:ref}`prop-sobolev-zero-boundary`(3) the test functions are dense in $W^{1,p}(\mathbb{R}^n)$, and both sides of the first inequality are continuous in $u$. So let $u$ be a test function. Then $u(x+h)-u(x)=\int_0^1\nabla u(x+th)\cdot h\,dt$, so
$|u(x+h)-u(x)|^p\le|h|^p\int_0^1|\nabla u(x+th)|^p\,dt$ by Hölder's inequality. We integrate over $x$ and exchange the integrals.

For the second inequality we have $(\varrho_\varepsilon*u)(x)-u(x)=\int\varrho_\varepsilon(z)(u(x-z)-u(x))\,dz$. As $\varrho_\varepsilon(z)\,dz$ is a measure of total mass $1$ on the ball of radius $\varepsilon$, Hölder's inequality and the first inequality give
$\|\varrho_\varepsilon*u-u\|_p^p\le\int\varrho_\varepsilon(z)\,\|u(\cdot-z)-u\|_p^p\,dz\le\varepsilon^p\|\nabla u\|_p^p$.
:::

:::{prf:theorem} Rellich–Kondrachov theorem
:label: thm-rellich-kondrachov

Let $\Omega$ be bounded and $1\le p<\infty$. The inclusion of $W^{1,p}_0(\Omega)$ in $L^p(\Omega)$ is a compact operator. So every bounded sequence in $W^{1,p}_0(\Omega)$ has a subsequence that converges in $L^p(\Omega)$.
:::

:::{prf:proof}
Let $A$ be the unit ball of $W^{1,p}_0(\Omega)$. We extend its elements by zero, so that they belong to $W^{1,p}(\mathbb{R}^n)$ with norm at most $1$ ({prf:ref}`prop-sobolev-zero-boundary`(1)). It is enough to show that $A$ is totally bounded in $L^p(\mathbb{R}^n)$, because then the closure of $A$
is compact ({prf:ref}`cor-compact-closure-complete`).

Let $0<\varepsilon\le1$ and $A_\varepsilon=\{\varrho_\varepsilon*u:u\in A\}$. The functions in $A_\varepsilon$ are smooth and vanish outside the compact set $K=\{x:\operatorname{dist}(x,\Omega)\le1\}$. By {prf:ref}`lem-mollification`(2) and
{prf:ref}`prop-weak-derivative-properties`(5) they and their gradients $\varrho_\varepsilon*\nabla u$ are bounded in absolute value by $\|\varrho_\varepsilon\|_{p'}$. So $A_\varepsilon$ is bounded and equicontinuous, and every sequence in $A_\varepsilon$ has a subsequence that converges uniformly
on $K$ ({prf:ref}`cor-arzela-ascoli-sequences`(2)). As $K$ has finite measure, this subsequence converges in $L^p(\mathbb{R}^n)$. Hence $A_\varepsilon$ is totally bounded in $L^p(\mathbb{R}^n)$ ({prf:ref}`thm-totally-bounded-criteria`), and it is covered by finitely many
balls of radius $\varepsilon$. By {prf:ref}`prop-sobolev-translations` we have $\|\varrho_\varepsilon*u-u\|_p\le\varepsilon$ for $u\in A$, so the balls of radius $2\varepsilon$ with the same centres cover $A$. As $\varepsilon$ is arbitrary, $A$ is totally bounded.
:::

:::{prf:corollary} Compactness for prescribed boundary values
:label: cor-rellich-boundary-values

Let $\Omega$ be bounded, $1\le p<\infty$, $g\in W^{1,p}(\Omega)$, and let $(u_k)$ be a sequence in $g+W^{1,p}_0(\Omega)$.

1. If the sequence $(\|\nabla u_k\|_p)$ is bounded, then $(u_k)$ is bounded in $W^{1,p}(\Omega)$, and a subsequence of it converges in $L^p(\Omega)$ and almost everywhere on $\Omega$.
1. If the sequence $(\|\nabla u_k\|_p)$ is bounded and $p>1$, a subsequence of $(u_k)$ converges weakly in $W^{1,p}(\Omega)$ to an element of $g+W^{1,p}_0(\Omega)$.
1. If $u_k\rightharpoonup u$ in $W^{1,p}(\Omega)$, then $u\in g+W^{1,p}_0(\Omega)$, and $u_k\to u$ in $L^p(\Omega)$.

:::

:::{prf:proof}
(1) The sequence is bounded by {prf:ref}`cor-poincare-boundary-values`(2). So $(u_k-g)$ is a bounded sequence in $W^{1,p}_0(\Omega)$, and {prf:ref}`thm-rellich-kondrachov` gives a subsequence that converges in $L^p(\Omega)$. A further subsequence converges almost everywhere.

(2) By (1) the sequence is bounded in the reflexive space $W^{1,p}(\Omega)$, so a subsequence converges weakly ({prf:ref}`thm-eberlein-smulian`). The limit lies in $g+W^{1,p}_0(\Omega)$, because this set is weakly closed ({prf:ref}`prop-sobolev-zero-boundary`(4)).

(3) The set $g+W^{1,p}_0(\Omega)$ is weakly closed, so it contains $u$. Weakly convergent sequences are bounded ({prf:ref}`prop-weak-convergence`), so every subsequence of $(u_k)$ has by (1) a further subsequence that converges in $L^p(\Omega)$. Its limit is $u$, because
$u_k\rightharpoonup u$ in $L^p(\Omega)$ ({prf:ref}`prop-sobolev-weak-limits`(1)). Hence $u_k\to u$ in $L^p(\Omega)$.
:::

% history

Functions with square integrable derivatives came into analysis with the Dirichlet problem. In a
paper of 1906 on Dirichlet's principle Levi used functions that are absolutely continuous on
almost all lines parallel to the axes and have square integrable partial derivatives
{cite:p}`Levi1906`. Deny and Lions, who studied in 1954 the spaces of distributions whose first
derivatives belong to a given space, called them spaces of the type of Beppo Levi. They remarked
that Levi considered only continuous functions on the closures of regular plane open sets, and
they attributed the general definition to Nikodym; they also studied the open sets on which the
Poincaré inequality holds {cite:p}`DenyLions1954`.

Rellich proved in 1930 that every sequence of continuously differentiable functions on a plane
domain that have uniformly bounded integrals of their squares and of the squares of their first
derivatives has a subsequence that converges in mean, for domains bounded by finitely many
piecewise smooth curves without cusps; the form of his proof was suggested by Friedrichs
{cite:p}`Rellich1930`. The compact inclusion of $W^{1,p}_0(\Omega)$ in $L^q(\Omega)$ for bounded
$\Omega$, $p<n$, and $q<np/(n-p)$ is called the Kondrachov compactness theorem in the book of
Gilbarg and Trudinger {cite:p}`GilbargTrudinger2001`, and it is proved there, as here, by
mollification and the theorem of Arzelà. The weak compactness of sequences with prescribed
boundary values and bounded gradients is a step in the proof of the existence of minima in the
lecture notes of Cristoferi and Sonner {cite:p}`CristoferiSonner2023`. The definitions and proofs
on this page follow the book of Brezis {cite:p}`Brezis2011` and the lecture notes of Hunter
{cite:p}`Hunter2014`. Showalter proves the Poincaré inequality for $p=2$ with the same constant, by
means of the divergence theorem {cite:p}`Showalter1994`.

% formalisation-note

The definitions and most of the results of this page are formalised in Tau Ceti, in the folder `TauCeti/Analysis/Sobolev`: weak derivatives in `WeakDeriv`, the space $W^{1,p}(\Omega)$ in `W1p/Basic.lean`, the space $W^{1,p}_0(\Omega)$ in `W1p/Zero.lean`, the
Poincaré inequality in `Poincare/W1p0.lean`, and the Rellich–Kondrachov theorem in `RellichKondrachov.lean`. These files are by the Tau Ceti contributors. The fundamental lemma of the calculus of variations is in Mathlib, in
`Mathlib/Analysis/Distribution/AEEqOfIntegralContDiff.lean`, by Sébastien Gouëzel. The separability and the reflexivity of $W^{1,p}(\Omega)$, and the weak limits of {prf:ref}`prop-sobolev-weak-limits` for $p\ne2$, are not formalised in these libraries.
