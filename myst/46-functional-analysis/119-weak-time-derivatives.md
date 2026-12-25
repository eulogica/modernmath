(sec-weak-time-derivatives)=
# Functions of time with values in a Banach space

A solution of an equation that contains the time, such as $\partial_tu-\Delta u=f$ on $(0,T)\times\Omega$, can be regarded as a function that assigns to the time $t$ the function $u(t)=u(t,\cdot)$ on $\Omega$. The values of $u$ belong to a Banach space $X$, for example to $H^1_0(\Omega)$, and the time derivative is a weak derivative with respect to one real variable. Often it has its values in a larger space only: in the example $u'=\Delta u+f$ belongs to $H^{-1}(\Omega)$ for almost every $t$. This page treats the weak derivative of functions on an interval with values in a Banach space, and the functions with values in $V$ whose derivative has its values in the dual space $V^*$.

This page contains:

* the weak derivative and the spaces $W^{1,p}(a,b;X)$ ({prf:ref}`def-weak-time-derivative`), and their description by primitives ({prf:ref}`thm-weak-time-derivative-primitive`);
* estimates and completeness ({prf:ref}`prop-vector-sobolev-interval`), and the approximation by smooth functions ({prf:ref}`prop-smooth-approximation-time`);
* a Lipschitz function that has no weak derivative ({prf:ref}`ex-lipschitz-no-weak-derivative`);
* Gelfand triples $V\subset H\subset V^*$ ({prf:ref}`def-gelfand-triple` and {prf:ref}`prop-gelfand-triple`), with an example ({prf:ref}`ex-gelfand-triple-dirichlet`);
* the space $\mathcal{W}(a,b;V)$ of the functions in $L^2(a,b;V)$ with a weak derivative in $L^2(a,b;V^*)$ ({prf:ref}`def-energy-space`), whose elements are continuous functions with values in $H$ that satisfy an energy identity ({prf:ref}`thm-energy-space`).

**Conventions.** The conventions of [](#sec-bochner-integral) are in force. Throughout, $-\infty<a<b<\infty$, all Banach spaces are real, and $X$ is a Banach space. The interval $(a,b)$ carries Lebesgue measure, and integrals of functions with values in $X$ are Bochner integrals. A *continuous inclusion* $X_0\subset X_1$ of Banach spaces means that $X_0$ is a linear subspace of $X_1$ and that there is a constant $C$ with $\|x\|_{X_1}\le C\|x\|_{X_0}$ for all $x\in X_0$. Then a strongly measurable function with values in $X_0$ is also strongly measurable as a function with values in $X_1$ ({prf:ref}`prop-strongly-measurable-operations`(2)), and if it is integrable, its integral is the same in both spaces ({prf:ref}`prop-bochner-integral-properties`(1)).

## Weak derivatives

:::{prf:definition} Weak derivative of a function of time
:label: def-weak-time-derivative

Let $u,g\colon(a,b)\to X$ be locally integrable. The function $g$ is the *weak derivative* of $u$, written $g=u'$, if
$$
\int_a^b\varphi'(t)\,u(t)\,dt=-\int_a^b\varphi(t)\,g(t)\,dt\qquad\text{for all }\varphi\in C_c^\infty(a,b).
$$
By {prf:ref}`prop-bochner-mollification`(3) there is at most one such function. For $1\le p\le\infty$ the space $W^{1,p}(a,b;X)$ consists of the functions $u\in L^p(a,b;X)$ that have a weak derivative $u'\in L^p(a,b;X)$, with the norm $\|u\|_p+\|u'\|_p$.
:::

For $X=\mathbb{R}$ this is the weak derivative of {prf:ref}`def-weak-derivative`, and $W^{1,p}(a,b;\mathbb{R})$ is the Sobolev space $W^{1,p}((a,b))$ with an equivalent norm. If $X_0\subset X_1$ is a continuous inclusion, a locally integrable function with values in $X_0$ can have a weak derivative as a function with values in $X_1$ without having one with values in $X_0$ ({prf:ref}`ex-lipschitz-no-weak-derivative`).

:::{prf:theorem} Weak derivatives and primitives
:label: thm-weak-time-derivative-primitive

Let $u,g\in L^1(a,b;X)$, and let $D\subseteq X^*$ separate the points of $X$. The following are equivalent:

- (a) $g$ is the weak derivative of $u$;
- (b) there is $x_0\in X$ with $u(t)=x_0+\int_a^tg(s)\,ds$ for almost every $t\in(a,b)$;
- (c) for every $x^*\in D$ the function $\langle x^*,g\rangle$ is the weak derivative of $\langle x^*,u\rangle$.

In this case there is a unique continuous function $\tilde u\colon[a,b]\to X$ that is equal to $u$ almost everywhere. It satisfies
$$
\tilde u(t)-\tilde u(s)=\int_s^tg(r)\,dr\qquad\text{for }a\le s\le t\le b,
$$
and for almost every $t\in(a,b)$ it is differentiable at $t$ with derivative $g(t)$, that is, $\frac1h(\tilde u(t+h)-\tilde u(t))\to g(t)$ in $X$ as $h\to0$.
:::

:::{prf:proof}
Let $F(t)=\int_a^tg(s)\,ds$ for $t\in[a,b]$. We have $\|F(t)-F(s)\|\le\int_s^t\|g(r)\|\,dr$ for $s\le t$, so $F$ is continuous by dominated convergence. For $x^*\in X^*$ we have $\langle x^*,F(t)\rangle=\int_a^t\langle x^*,g(s)\rangle\,ds$. By {prf:ref}`thm-sobolev-one-variable`(1) the function $\langle x^*,F\rangle$ has the weak derivative $\langle x^*,g\rangle$.

(a)$\Rightarrow$(c) follows if we apply $x^*$ to both sides of the formula in {prf:ref}`def-weak-time-derivative` ({prf:ref}`prop-bochner-integral-properties`(1)).

(c)$\Rightarrow$(b). Let $w=u-F\in L^1(a,b;X)$ and $x_0=\frac1{b-a}\int_a^bw(t)\,dt$. For $x^*\in D$ the function $\langle x^*,w\rangle$ is integrable, and its weak derivative is $\langle x^*,g\rangle-\langle x^*,g\rangle=0$. By {prf:ref}`thm-sobolev-one-variable`(2) it is equal almost everywhere to a constant, and the constant is its mean $\langle x^*,x_0\rangle$. So $w=x_0$ almost everywhere by {prf:ref}`prop-strongly-measurable-operations`(4).

(b)$\Rightarrow$(a). Let $\varphi\in C_c^\infty(a,b)$. We may assume that $u=x_0+F$. For every $x^*\in X^*$ the function $\langle x^*,u\rangle$ has the weak derivative $\langle x^*,g\rangle$, because constants have the weak derivative $0$. So $x^*$ vanishes on the element $\int_a^b\varphi'u\,dt+\int_a^b\varphi g\,dt$ of $X$. As $X^*$ separates the points of $X$, this element is $0$.

Assume now that (b) holds, and let $\tilde u=x_0+F$. This function is continuous, it is equal to $u$ almost everywhere, and it satisfies the formula for $\tilde u(t)-\tilde u(s)$. Two continuous functions on $[a,b]$ that are equal almost everywhere are equal. By {prf:ref}`thm-bochner-lebesgue-points` the means of $\|g(\cdot)-g(t)\|$ over the intervals $(t-r,t+r)$ converge to $0$ as $r\to0$ for almost every $t\in(a,b)$. For such a $t$ and $0<|h|=r$ small we have
$$
\Bigl\|\frac{\tilde u(t+h)-\tilde u(t)}h-g(t)\Bigr\|\le\frac1r\int_{t-r}^{t+r}\|g(s)-g(t)\|\,ds,
$$
and the right-hand side converges to $0$ as $r\to0$.
:::

From now on a function $u\in L^1(a,b;X)$ with a weak derivative $u'\in L^1(a,b;X)$ is identified with its continuous representative. In particular the values $u(t)$ are defined for all $t\in[a,b]$. The theorem also gives $u'=0$ if and only if $u$ is constant, and it shows that a continuously differentiable function $u\colon[a,b]\to X$ has its derivative as its weak derivative: apply (c) with $D=X^*$.

:::{prf:proposition} Estimates and completeness
:label: prop-vector-sobolev-interval

1. Let $1\le r\le\infty$, and let $u\in L^1(a,b;X)$ have a weak derivative $u'\in L^r(a,b;X)$. For $s,t\in[a,b]$ we have
   $$
   \|u(t)-u(s)\|\le|t-s|^{1-1/r}\,\|u'\|_r.
   $$
1. Let $u\in L^1(a,b;X)$ have a weak derivative $u'\in L^1(a,b;X)$. For all $t\in[a,b]$ we have
   $$
   \|u(t)\|\le\frac1{b-a}\int_a^b\|u(s)\|\,ds+\int_a^b\|u'(s)\|\,ds.
   $$
1. Let $1\le p\le\infty$. The space $W^{1,p}(a,b;X)$ is a Banach space, and it is contained in the space $C([a,b];X)$ of continuous functions with a continuous inclusion.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-weak-time-derivative-primitive` $\|u(t)-u(s)\|\le\bigl|\int_s^t\|u'(r)\|\,dr\bigr|$, and the claim follows from Hölder's inequality.

(2) For $s,t\in[a,b]$ we have $\|u(t)\|\le\|u(s)\|+\int_a^b\|u'(r)\|\,dr$. We take the mean over $s\in(a,b)$.

(3) The inclusion in $C([a,b];X)$ is continuous by (2) and Hölder's inequality. Let $(u_k)$ be a Cauchy sequence in $W^{1,p}(a,b;X)$. By {prf:ref}`thm-bochner-lp`(1) there are $u,g\in L^p(a,b;X)$ with $u_k\to u$ and $u_k'\to g$ in $L^p(a,b;X)$, and so also in $L^1(a,b;X)$. For every $\varphi\in C_c^\infty(a,b)$ we can pass to the limit in $\int_a^b\varphi'u_k\,dt=-\int_a^b\varphi u_k'\,dt$. Hence $g$ is the weak derivative of $u$, and $u_k\to u$ in $W^{1,p}(a,b;X)$.
:::

In the next proposition the function and its derivative may have their values in different spaces. We need this case for the space $\mathcal{W}(a,b;V)$ below.

:::{prf:proposition} Approximation by smooth functions
:label: prop-smooth-approximation-time

Let $X_0\subset X_1$ be a continuous inclusion of Banach spaces, and let $1\le p,q<\infty$. Let $u\in L^p(a,b;X_0)$ have, as a function with values in $X_1$, a weak derivative $u'\in L^q(a,b;X_1)$. Then there are infinitely differentiable functions $u_k\colon\mathbb{R}\to X_0$ with compact support such that
$$
u_k\to u\ \text{ in }L^p(a,b;X_0)\qquad\text{and}\qquad u_k'\to u'\ \text{ in }L^q(a,b;X_1).
$$
In particular the restrictions to $(a,b)$ of the infinitely differentiable functions $\mathbb{R}\to X$ with compact support are dense in $W^{1,p}(a,b;X)$ for $p<\infty$.
:::

:::{prf:proof}
Let $\delta=\frac{b-a}4$. We choose infinitely differentiable functions $\zeta_0,\zeta_1\colon\mathbb{R}\to[0,1]$ with $\zeta_0+\zeta_1=1$, $\zeta_0=1$ on $(-\infty,a+\delta]$, and $\zeta_0=0$ on $[b-\delta,\infty)$. It is enough to approximate $\zeta_0u$ and $\zeta_1u$. By symmetry we treat only $\zeta_0u$.

For $\varphi\in C_c^\infty(a,b)$ we have $\varphi'\zeta_0=(\varphi\zeta_0)'-\varphi\zeta_0'$. So $\zeta_0u$ has the weak derivative $g=\zeta_0u'+\zeta_0'u$ as a function with values in $X_1$. By {prf:ref}`prop-vector-sobolev-interval`(2) $u$ is bounded as a function with values in $X_1$, and therefore $g\in L^q(a,b;X_1)$. Let $v$ and $\bar g$ be the functions on $\mathbb{R}$ that are equal to $\zeta_0u$ and to $g$ on $(a,b)$ and equal to $0$ elsewhere. Then
\begin{equation*}
\int_{\mathbb{R}}\varphi'v\,dt=-\int_{\mathbb{R}}\varphi\,\bar g\,dt\qquad\text{for all }\varphi\in C_c^\infty(a,\infty).
\end{equation*}
Indeed, let $\eta$ be an infinitely differentiable function that is $1$ on $(-\infty,b-\delta]$ and $0$ on $[b-\frac\delta2,\infty)$. As $v$ and $\bar g$ vanish almost everywhere on $[b-\delta,\infty)$, neither side changes if we replace $\varphi$ by $\eta\varphi\in C_c^\infty(a,b)$.

For $k\ge1$ let $h=\frac1k$ and $\varepsilon=\frac1{2k}$, and let
$$
v_k(t)=(\varrho_\varepsilon*v)(t+h)=\int_{\mathbb{R}}\varrho_\varepsilon(t+h-s)\,v(s)\,ds\qquad(t\in\mathbb{R}).
$$
This is an infinitely differentiable function with values in $X_0$ and compact support. We have
$$
\|v_k-v\|_{L^p(\mathbb{R};X_0)}\le\|\varrho_\varepsilon*v-v\|_{L^p(\mathbb{R};X_0)}+\|v(\cdot+h)-v\|_{L^p(\mathbb{R};X_0)},
$$
and by {prf:ref}`prop-bochner-mollification`(2) this converges to $0$ for $k\to\infty$. Let $t\in(a,b)$. The function $\varphi(s)=\varrho_\varepsilon(t+h-s)$ is a test function on $(a,\infty)$, because it vanishes for $s\le t+h-\varepsilon$ and $t+h-\varepsilon>a$, and $\varphi'(s)=-\varrho_\varepsilon'(t+h-s)$. So
$$
v_k'(t)=\int_{\mathbb{R}}\varrho_\varepsilon'(t+h-s)\,v(s)\,ds=-\int_{\mathbb{R}}\varphi'v\,ds=\int_{\mathbb{R}}\varphi\,\bar g\,ds=(\varrho_\varepsilon*\bar g)(t+h).
$$
As before, $v_k'\to\bar g=g$ in $L^q(a,b;X_1)$. The last claim is the case $X_0=X_1=X$ and $p=q$.
:::

A Lipschitz function on an interval with values in $\mathbb{R}$ has a bounded weak derivative. For values in a Banach space this is not always so.

:::{prf:example} A Lipschitz function without a weak derivative
:label: ex-lipschitz-no-weak-derivative

Let $X=L^1(0,1)$ and $u(t)=1_{(0,t)}$ for $t\in(0,1)$. Then $\|u(t)-u(s)\|_1=|t-s|$, so $u$ is a Lipschitz function. It has no weak derivative. Otherwise let $0<a<b<1$. By {prf:ref}`thm-weak-time-derivative-primitive`, applied to $u$ on $(a,b)$, there is $t\in(a,b)$ at which $u$ is differentiable. For small $h>0$ let $d_h=\frac1h(u(t+h)-u(t))$. This function is $\frac1h$ on $[t,t+h)$ and $0$ elsewhere, so $d_h-d_{h/2}$ is $-\frac1h$ on $[t,t+\frac h2)$ and $\frac1h$ on $[t+\frac h2,t+h)$. Hence $\|d_h-d_{h/2}\|_1=1$ for all small $h$, and $d_h$ does not converge as $h\to0$.

In the larger space $H^{-1}(0,1)$ the function $u$ has a weak derivative. Here $h\in L^1(0,1)$ is regarded as the functional $v\mapsto\int_0^1hv\,ds$ on $H^1_0(0,1)$, which is bounded because $|v|\le\|v\|_2+\|v'\|_2$ ({prf:ref}`thm-sobolev-one-variable`(3)). For $t\in(0,1)$ let $\delta_t\in H^{-1}(0,1)$ be the functional $v\mapsto v(t)$. By {prf:ref}`thm-sobolev-one-variable`(2) we have $|v(t)-v(s)|\le|t-s|^{1/2}\,\|v'\|_2$, so $t\mapsto\delta_t$ is a bounded continuous function with values in $H^{-1}(0,1)$. For $v\in H^1_0(0,1)$ the value of $u(t)$ at $v$ is $\int_0^tv(s)\,ds=\int_0^t\langle\delta_s,v\rangle\,ds$. So $u(t)=\int_0^t\delta_s\,ds$, and $\delta$ is the weak derivative of $u$ as a function with values in $H^{-1}(0,1)$.

For every $x^*\in X^*$ the function $\langle x^*,u\rangle$ is a real-valued Lipschitz function, and so it has a bounded weak derivative. So in {prf:ref}`thm-weak-time-derivative-primitive`(c) it is essential that the weak derivatives of the functions $\langle x^*,u\rangle$ come from one function $g$. The spaces $X$ for which every Lipschitz function on an interval with values in $X$ is differentiable almost everywhere are those with the Radon–Nikodým property ({prf:ref}`def-rnp`).
:::

## Gelfand triples

:::{prf:definition} Gelfand triple
:label: def-gelfand-triple

Let $H$ be a real Hilbert space with inner product $\langle\cdot,\cdot\rangle_H$ and norm $|\cdot|_H$, and let $V\subset H$ be a continuous inclusion of a Banach space $V$ such that $V$ is dense in $H$. To $h\in H$ we assign the functional $jh\in V^*$ with
$$
\langle jh,v\rangle=\langle h,v\rangle_H\qquad\text{for }v\in V.
$$
If one regards $H$ as a subspace of $V^*$ through $j$, one writes $V\subset H\subset V^*$ and calls this a *Gelfand triple* with *pivot space* $H$.
:::

:::{prf:proposition} Properties of Gelfand triples
:label: prop-gelfand-triple

Let $V$ and $H$ be as in {prf:ref}`def-gelfand-triple`, and let $C$ be the smallest number with $|v|_H\le C\|v\|_V$ for all $v\in V$.

1. The operator $j\colon H\to V^*$ is injective and bounded, with $\|j\|=C$. So $H\subset V^*$ is a continuous inclusion.
1. If $V$ is reflexive, then $H$ is dense in $V^*$.

:::

:::{prf:proof}
(1) For $h\in H$ and $v\in V$ we have $|\langle h,v\rangle_H|\le|h|_H\,|v|_H\le C|h|_H\,\|v\|_V$, so $\|jh\|\le C|h|_H$. Conversely, for $v\in V$ with $\|v\|_V\le1$ we have $|v|_H^2=\langle jv,v\rangle\le\|j\|\,|v|_H$, so $|v|_H\le\|j\|$. Hence $C\le\|j\|$. If $jh=0$, then $h$ is orthogonal to the dense subspace $V$ of $H$, so $h=0$.

(2) Let $f\in V^{**}$ vanish on $j(H)$. As $V$ is reflexive, there is $v\in V$ with $f(x^*)=\langle x^*,v\rangle$ for all $x^*\in V^*$. So $\langle h,v\rangle_H=0$ for all $h\in H$. Then $v=0$ and $f=0$, and the claim follows from {prf:ref}`cor-density-criterion`.
:::

For elements $h\in H$ and $v\in V$ the value of the functional $h\in V^*$ at $v$ is therefore the inner product of $H$. If $V$ is a Hilbert space with its own inner product, then the map $V\to V^*$ that is obtained in this way, $v\mapsto\langle v,\cdot\rangle_H$, is in general not the isomorphism of {prf:ref}`thm-riesz-frechet` for $V$. In a Gelfand triple one identifies $H$ with its dual space, but not $V$.

:::{prf:example} The triple of the Dirichlet problem
:label: ex-gelfand-triple-dirichlet

Let $\Omega\subseteq\mathbb{R}^n$ be open. The test functions on $\Omega$ are dense in $L^2(\Omega)$ ({prf:ref}`lem-mollification`(4)), so
$$
H^1_0(\Omega)\subset L^2(\Omega)\subset H^{-1}(\Omega)
$$
is a Gelfand triple. A function $h\in L^2(\Omega)$ is regarded as the functional $v\mapsto\int_\Omega hv\,dx$ on $H^1_0(\Omega)$. If $\Omega$ is bounded, the inclusion of $H^1_0(\Omega)$ in $L^2(\Omega)$ is a compact operator ({prf:ref}`thm-rellich-kondrachov`).

For $u\in H^1_0(\Omega)$ let $-\Delta u\in H^{-1}(\Omega)$ be the functional $v\mapsto\int_\Omega\nabla u\cdot\nabla v\,dx$. So $-\Delta$ is a bounded operator $H^1_0(\Omega)\to H^{-1}(\Omega)$. If $f\in L^2(0,T;H^{-1}(\Omega))$ and $u\in L^2(0,T;H^1_0(\Omega))$ satisfies the equation $u'-\Delta u=f$ with the weak derivative $u'$ of $u$ as a function with values in $H^{-1}(\Omega)$, then $u'=\Delta u+f$ belongs to $L^2(0,T;H^{-1}(\Omega))$. So $u$ is an element of the space that is defined next.
:::

## Functions with a derivative in $V^*$

In this subsection $V\subset H\subset V^*$ is a Gelfand triple, and $\langle\cdot,\cdot\rangle$ is the pairing of $V^*$ and $V$.

:::{prf:definition} Functions in $V$ with a time derivative in $V^*$
:label: def-energy-space

The space $\mathcal{W}(a,b;V)$ consists of the functions $u\in L^2(a,b;V)$ that have, as functions with values in $V^*$, a weak derivative $u'\in L^2(a,b;V^*)$. Its norm is
$$
\|u\|_{\mathcal{W}}=\bigl(\|u\|_{L^2(a,b;V)}^2+\|u'\|_{L^2(a,b;V^*)}^2\bigr)^{1/2}.
$$
:::

:::{prf:theorem} Continuity in $H$ and energy identity
:label: thm-energy-space

1. $\mathcal{W}(a,b;V)$ is a Banach space. If $V$ is a Hilbert space, then so is $\mathcal{W}(a,b;V)$.
1. Let $u\in L^2(a,b;V)$ and $g\in L^2(a,b;V^*)$. Then $u\in\mathcal{W}(a,b;V)$ with $u'=g$ if and only if for every $v\in V$ the function $t\mapsto\langle g(t),v\rangle$ is the weak derivative of $t\mapsto\langle u(t),v\rangle_H$.
1. The restrictions to $(a,b)$ of the infinitely differentiable functions $\mathbb{R}\to V$ with compact support are dense in $\mathcal{W}(a,b;V)$.
1. Every $u\in\mathcal{W}(a,b;V)$ is equal almost everywhere to a unique continuous function $[a,b]\to H$, which we denote by $u$ too. For all $t\in[a,b]$ it satisfies
   $$
   |u(t)|_H^2\le\frac1{b-a}\int_a^b|u(s)|_H^2\,ds+2\int_a^b|\langle u'(s),u(s)\rangle|\,ds.
   $$
   In particular the inclusion of $\mathcal{W}(a,b;V)$ in $C([a,b];H)$ is continuous.
1. Let $u,v\in\mathcal{W}(a,b;V)$ and $a\le s\le t\le b$. Then
   $$
   \langle u(t),v(t)\rangle_H-\langle u(s),v(s)\rangle_H=\int_s^t\bigl(\langle u'(r),v(r)\rangle+\langle v'(r),u(r)\rangle\bigr)\,dr.
   $$
   In particular $|u(t)|_H^2-|u(s)|_H^2=2\int_s^t\langle u'(r),u(r)\rangle\,dr$.

:::

:::{prf:proof}
(1) Let $(u_k)$ be a Cauchy sequence in $\mathcal{W}(a,b;V)$. By {prf:ref}`thm-bochner-lp`(1) there are $u\in L^2(a,b;V)$ and $g\in L^2(a,b;V^*)$ with $u_k\to u$ in $L^2(a,b;V)$ and $u_k'\to g$ in $L^2(a,b;V^*)$. As $V\subset V^*$ is a continuous inclusion, $u_k\to u$ also in $L^2(a,b;V^*)$. We pass to the limit in $\int_a^b\varphi'u_k\,dt=-\int_a^b\varphi u_k'\,dt$ and get $u'=g$. If $V$ is a Hilbert space, then so is $V^*$ ({prf:ref}`thm-riesz-frechet`), and the norm comes from the inner products of $L^2(a,b;V)$ and $L^2(a,b;V^*)$ ({prf:ref}`thm-bochner-lp`(4)).

(2) The elements of $V$, regarded as functionals on $V^*$, separate the points of $V^*$, and the value of $u(t)\in V^*$ at $v\in V$ is $\langle u(t),v\rangle_H$. So the claim is the equivalence of (a) and (c) in {prf:ref}`thm-weak-time-derivative-primitive` for the space $V^*$.

(3) This is {prf:ref}`prop-smooth-approximation-time` for $X_0=V$, $X_1=V^*$, and $p=q=2$.

(4) and (5). Let first $u$ and $v$ be restrictions of infinitely differentiable functions $\mathbb{R}\to V$. Then $t\mapsto\langle u(t),v(t)\rangle_H$ is continuously differentiable with derivative
$$
\langle u'(t),v(t)\rangle_H+\langle u(t),v'(t)\rangle_H=\langle u'(t),v(t)\rangle+\langle v'(t),u(t)\rangle.
$$
So the formula in (5) holds. For $u=v$ it gives $|u(t)|_H^2\le|u(s)|_H^2+2\int_a^b|\langle u'(r),u(r)\rangle|\,dr$ for all $s,t\in[a,b]$, and the inequality in (4) follows if we take the mean over $s\in(a,b)$. With the constant $C$ of {prf:ref}`prop-gelfand-triple`, Hölder's inequality ({prf:ref}`thm-bochner-lp`(3)) gives
$$
\sup_{t\in[a,b]}|u(t)|_H^2\le\frac{C^2}{b-a}\,\|u\|_{L^2(a,b;V)}^2+2\,\|u'\|_{L^2(a,b;V^*)}\,\|u\|_{L^2(a,b;V)}\le\Bigl(\frac{C^2}{b-a}+1\Bigr)\|u\|_{\mathcal{W}}^2.
$$

Let now $u\in\mathcal{W}(a,b;V)$, and let $u_k$ be functions as in (3) with $u_k\to u$ in $\mathcal{W}(a,b;V)$. By the last inequality, applied to $u_k-u_l$, they form a Cauchy sequence in $C([a,b];H)$. Let $w$ be the limit. A subsequence of $(u_k)$ converges to $u$ almost everywhere in $V$, and so in $H$. Hence $w=u$ almost everywhere. Two continuous functions that are equal almost everywhere are equal, so $w$ is unique. If $v$ is a second element of $\mathcal{W}(a,b;V)$ with functions $v_k\to v$, then $\langle u_k',v_k\rangle\to\langle u',v\rangle$ and $\langle v_k',u_k\rangle\to\langle v',u\rangle$ in $L^1(a,b)$ by Hölder's inequality. So the formula in (5) and the inequalities for $u_k$ and $v_k$ give those for $u$ and $v$ in the limit.
:::

By item (4) the condition $u(a)=u_0$ with $u_0\in H$ makes sense for functions $u\in\mathcal{W}(a,b;V)$. The elements of $\mathcal{W}(a,b;V)$ need not be continuous as functions with values in $V$. For example, let $H=\ell^2$, let $V$ be the space of the $x\in\ell^2$ with $\|x\|_V^2=\sum_jj^2x_j^2<\infty$, and let $c\in\ell^2$ not belong to $V$. For $h\in H$ the norm in $V^*$ is given by $\|h\|_{V^*}^2=\sum_jj^{-2}h_j^2$. The function $u(t)=(e^{-j^2t}c_j)_j$ belongs to $\mathcal{W}(0,1;V)$, because $\|u(t)\|_V^2$ and $\|u'(t)\|_{V^*}^2$ are both equal to $\sum_jj^2e^{-2j^2t}c_j^2$, and the integral of this sum over $(0,1)$ is at most $\frac12\sum_jc_j^2$. But $u(0)=c$ is not in $V$.

% history

Arendt and Kreuter define the spaces $W^{1,p}(\Omega,X)$ of functions on an open set
$\Omega\subseteq\mathbb{R}^d$ with values in a Banach space $X$ and study which maps between
Banach spaces act on them {cite:p}`ArendtKreuter2018`. They speak of distributional derivatives,
because the term “weak derivative” could be confused with differentiability for the weak topology
of $X$. The formula of integration by parts, for a primitive with values in a Banach space and a
complex-valued primitive, is already in the paper of Bochner of 1933 {cite:p}`Bochner1933`. Among
the results of Arendt and Kreuter is a characterisation of the Radon–Nikodým property: for
$1<p\le\infty$ the boundedness of the difference quotients characterises the functions in
$W^{1,p}(\Omega,X)$ if and only if $X$ has this property.

Arendt, Dier, Laasri, and Ouhabaz attribute the continuity in $H$ of the functions in $L^2(0,T;V)$
with a derivative in $L^2(0,T;V^*)$ to J.-L. Lions {cite:p}`ArendtDierLaasriOuhabaz2014`. They use
it to give a meaning to the initial condition in his theorem on the existence and uniqueness of
the solution of $u'+A(t)u=f$, $u(0)=u_0$, with $f\in L^2(0,T;V^*)$ and $u_0\in H$. Brezis states
this theorem of Lions for a bilinear form that depends on the time, and describes the triple
$V\subset H\subset V^*$ and the name pivot space for $H$ {cite:p}`Brezis2011`.

% formalisation-note

The results are formalised in Tau Ceti by the Tau Ceti contributors: weak derivatives and primitives in the folder `WeakDeriv` of `TauCeti/Analysis/Sobolev`, the space $\mathcal{W}(a,b;V)$ in the folder `EvolutionSpace` there, and Gelfand triples in the folder `TauCeti/Analysis/InnerProductSpace`. There a Gelfand triple is given by a bounded operator $V\to H$, which need not be injective or have a dense range except where this is needed. The density of the smooth functions with compact support is formalised for functions on the whole space, in the folder `GraphStep`, but for functions with values in a Banach space not for intervals, and not for two different spaces.
