(sec-direct-method)=
# The direct method in the calculus of variations

The direct method in the calculus of variations proves that a functional has a minimum by taking a sequence along which its values tend to the infimum, extracting a weakly convergent subsequence, and showing that the value at the limit is the
infimum. It needs two properties. The functional is coercive, so that such a sequence is bounded, and it is lower semicontinuous for the weak topology, so that its value does not jump up at the limit. In a reflexive Banach space the bounded
sequences have weakly convergent subsequences, and the convex continuous functionals are weakly lower semicontinuous. For example, let $\Omega\subseteq\mathbb{R}^n$ be a bounded open set. The Dirichlet integral $\frac12\int_\Omega|\nabla u|^2\,dx$ has a minimum among the functions in the Sobolev space
$H^1(\Omega)$ with given boundary values.

This page contains:

* coercive functionals ({prf:ref}`def-coercive-functional`) and criteria for coercivity ({prf:ref}`prop-coercive-criteria`);
* weak lower semicontinuity ({prf:ref}`def-weakly-lower-semicontinuous`), and the theorem that convex lower semicontinuous functionals have it ({prf:ref}`thm-convex-weakly-lsc`);
* the direct method ({prf:ref}`thm-direct-method`), its form for convex functionals ({prf:ref}`cor-convex-minimum`), and the convergence of minimising sequences ({prf:ref}`thm-minimising-sequences`), with examples in which one hypothesis is missing and there is no minimum ({prf:ref}`ex-direct-method-fails`);
* the existence of minima of integral functionals $\int_\Omega f(x,u,\nabla u)\,dx$ whose integrands are convex in the gradient ({prf:ref}`thm-convex-integrands`).

**Conventions.** Vector spaces are real. A *functional* on a set $S$ is a map $J\colon S\to(-\infty,\infty]$; in most examples its values are finite. A point $u\in S$ is a *minimiser* of $J$ on $S$ if $J(u)\le J(v)$ for all $v\in S$. A sequence $(u_k)$ in $S$ is
a *minimising sequence* for $J$ on $S$ if $J(u_k)\to\inf_SJ$. Minimising sequences exist if $S$ is not empty. We write $u_k\rightharpoonup u$ for weak convergence ({prf:ref}`def-weak-topology`).

## Coercive functionals

:::{prf:definition} Coercive functional
:label: def-coercive-functional

Let $X$ be a normed space and $S\subseteq X$. A functional $J$ on $S$ is *coercive* on $S$ if the set $\{u\in S:J(u)\le b\}$ is bounded for every $b\in\mathbb{R}$.
:::

:::{prf:proposition} Criteria for coercivity
:label: prop-coercive-criteria

Let $X$ be a normed space, $S\subseteq X$, and $J$ a functional on $S$. The following are equivalent:

- (a) $J$ is coercive on $S$;
- (b) for every $b\in\mathbb{R}$ there is $R$ such that $J(u)\ge b$ for all $u\in S$ with $\|u\|\ge R$;
- (c) $J(u_k)\to\infty$ for every sequence $(u_k)$ in $S$ with $\|u_k\|\to\infty$;
- (d) every sequence $(u_k)$ in $S$ for which the values $J(u_k)$ are bounded above by a real number is bounded.

:::

:::{prf:proof}
(a)$\Rightarrow$(b) If $\|u\|\le r$ for all $u\in S$ with $J(u)\le b$, then $R=r+1$ has the property. (b)$\Rightarrow$(c) is clear.

(c)$\Rightarrow$(d) A sequence that is not bounded has a subsequence whose norms tend to $\infty$, and by (c) its values are not bounded above.

(d)$\Rightarrow$(a) If the set $\{u\in S:J(u)\le b\}$ is not bounded, it contains elements $u_k$ with $\|u_k\|\ge k$ for all $k\in\mathbb{N}$, and the sequence $(u_k)$ contradicts (d).
:::

:::{prf:proposition} Properties of coercive functionals
:label: prop-coercive-permanence

Let $X$ be a normed space, $S\subseteq X$, and $J$ a coercive functional on $S$.

1. If $S'\subseteq S$ and $I$ is a functional on $S'$ with $I(u)\ge J(u)$ for all $u\in S'$, then $I$ is coercive on $S'$.
1. If $c>0$ and $I$ is a functional on $S$ that is bounded below, then $cJ+I$ is coercive on $S$.
1. If $J$ is not identically $\infty$, then the set of its minimisers is bounded, and every minimising sequence for $J$ is bounded.

:::

:::{prf:proof}
(1) $\{u\in S':I(u)\le b\}\subseteq\{u\in S:J(u)\le b\}$. (2) If $I\ge m$, then $cJ(u)+I(u)\le b$ implies $J(u)\le(b-m)/c$.

(3) Let $J(v)<\infty$. The minimisers belong to the bounded set $\{u\in S:J(u)\le J(v)\}$. For a minimising sequence $(u_k)$ we have $J(u_k)\le J(v)+1$ for all $k$ with finitely many exceptions, so $(u_k)$ is bounded.
:::

:::{prf:example} Powers of the norm
:label: ex-coercive

On a normed space $X$ the functional $u\mapsto\|u\|^r$ is coercive for every $r>0$. On a bounded set $S\subseteq X$ every functional is coercive. On $\mathbb{R}$ the function $x^2-x^4$ is not coercive, because it tends to $-\infty$, and the function $e^x$ is bounded below but not coercive.
:::

## Weak lower semicontinuity

:::{prf:definition} Weakly lower semicontinuous functional
:label: def-weakly-lower-semicontinuous

Let $X$ be a normed space, $S\subseteq X$, and $J$ a functional on $S$. Then $J$ is *weakly lower semicontinuous* if it is lower semicontinuous on $S$ for the topology induced by the weak topology of $X$. It is
*sequentially weakly lower semicontinuous* if
$$
J(u)\le\liminf_{k\to\infty}J(u_k)
$$
for all $u\in S$ and all sequences $(u_k)$ in $S$ with $u_k\rightharpoonup u$.
:::

Weakly lower semicontinuous functionals are sequentially weakly lower semicontinuous. Both properties are stronger than the corresponding property for the norm, because sequences that converge in norm converge weakly.

:::{prf:definition} Convex and quasiconvex functionals
:label: def-convex-functional

Let $S$ be a convex subset of a vector space and $J$ a functional on $S$. Then $J$ is *convex* if $J((1-t)u+tv)\le(1-t)J(u)+tJ(v)$ for all $u,v\in S$ and $0<t<1$. It is *strictly convex* if this inequality is strict whenever $u\ne v$ and $J(u)$ and $J(v)$ are
finite. It is *quasiconvex* if $J((1-t)u+tv)\le\max(J(u),J(v))$ for all $u,v\in S$ and $0<t<1$, that is, if the set $\{u\in S:J(u)\le b\}$ is convex for every $b\in\mathbb{R}$.
:::

Convex functionals are quasiconvex. An increasing function of a quasiconvex functional is quasiconvex, but it need not be convex. The word is also used for a different condition on the integrands of integral functionals, which is not treated on this page.

:::{prf:theorem} Weak lower semicontinuity of convex functionals
:label: thm-convex-weakly-lsc

Let $S$ be a convex subset of a normed space $X$, and let $J$ be a convex, or quasiconvex, functional on $S$ that is lower semicontinuous for the norm. Then $J$ is weakly lower semicontinuous. In particular $J(u)\le\liminf_kJ(u_k)$ if $u_k\rightharpoonup u$ in $S$.
:::

:::{prf:proof}
Let $b\in\mathbb{R}$ and $S_b=\{u\in S:J(u)\le b\}$. This set is convex, and it is closed in $S$ for the norm ({prf:ref}`prop-semicontinuity-criteria`(1)). Its closure $C$ in $X$ for the norm is convex, so it is weakly closed by Mazur's theorem ({prf:ref}`thm-mazur`), and $C\cap S=S_b$. Hence $S_b$ is
closed in $S$ for the weak topology. As this holds for all $b\in\mathbb{R}$, the functional $J$ is weakly lower semicontinuous ({prf:ref}`prop-semicontinuity-criteria`(1)).
:::

:::{prf:corollary} Functions of a norm
:label: cor-norm-weakly-lsc

Let $X$ and $Y$ be normed spaces, $D\in B(X,Y)$, and $y\in Y$, and let $g\colon[0,\infty)\to(-\infty,\infty]$ be increasing and lower semicontinuous. Then the functional $u\mapsto g(\|Du-y\|)$ on $X$ is weakly lower semicontinuous. This holds for example for $u\mapsto\|u\|^r$ with $r>0$, and for
$u\mapsto\|Du\|^2$.
:::

:::{prf:proof}
Let $b\in\mathbb{R}$. The set $\{s\ge0:g(s)\le b\}$ is closed ({prf:ref}`prop-semicontinuity-criteria`(1)), and with $s$ it contains all smaller numbers, so it is empty, or an interval $[0,r]$, or $[0,\infty)$. In each case the set of all $u\in X$ with $\|Du-y\|$ in it is closed and convex. So the functional is quasiconvex and lower semicontinuous for the norm, and
{prf:ref}`thm-convex-weakly-lsc` applies.
:::

:::{prf:example} The negative of the norm
:label: ex-negative-norm

On the Hilbert space $\ell^2$ the functional $J(u)=-\|u\|$ is continuous for the norm, but it is not sequentially weakly lower semicontinuous. The unit vectors $e_k$ converge weakly to $0$, and $J(e_k)=-1$ for all $k$, whereas $J(0)=0$. The same holds for $-\|u\|^2$. So convexity cannot be omitted in {prf:ref}`thm-convex-weakly-lsc`.
:::

## Existence of minima

:::{prf:theorem} Direct method in the calculus of variations
:label: thm-direct-method

Let $X$ be a reflexive Banach space, $S\subseteq X$ a weakly closed set, and $J$ a weakly lower semicontinuous functional on $S$. Let $b\in\mathbb{R}$ be such that the set $\{u\in S:J(u)\le b\}$ is bounded and not empty. Such a number exists if $J$ is coercive on $S$ and not identically $\infty$.

1. The functional $J$ has a minimiser on $S$. In particular it is bounded below.
1. The set of the minimisers of $J$ on $S$ is weakly compact.

:::

:::{prf:proof}
The set $A=\{u\in S:J(u)\le b\}$ is closed in $S$ for the weak topology ({prf:ref}`prop-semicontinuity-criteria`(1)), so it is weakly closed in $X$. It is contained in a closed ball of $X$, which is weakly compact ({prf:ref}`thm-kakutani`). So $A$ is weakly compact, and it is not empty. By
{prf:ref}`thm-semicontinuous-minimum`, for the weak topology, there is $u\in A$ with $J(u)\le J(v)$ for all $v\in A$, and the set of these points $u$ is weakly compact. As $J(v)>b\ge J(u)$ for $v\in S\setminus A$, they are the minimisers of $J$ on $S$.
:::

:::{prf:corollary} Minima of convex functionals
:label: cor-convex-minimum

Let $X$ be a reflexive Banach space, $S\subseteq X$ a closed convex set, and $J$ a functional on $S$ that is convex, or quasiconvex, and lower semicontinuous for the norm. Let $J$ be coercive on $S$ and not identically $\infty$; the first condition holds if $S$ is bounded. Then $J$ has a minimiser on $S$, and the set of its minimisers is
closed, convex, and bounded. If $J$ is strictly convex, there is exactly one minimiser.
:::

:::{prf:proof}
The set $S$ is weakly closed ({prf:ref}`thm-mazur`), and $J$ is weakly lower semicontinuous ({prf:ref}`thm-convex-weakly-lsc`). So there is a minimiser $u$ ({prf:ref}`thm-direct-method`). The set of the minimisers is $\{v\in S:J(v)\le J(u)\}$, which is closed, convex, and bounded. If $J$ is strictly convex and $v\ne u$ is
another minimiser, then $J(\frac{u+v}2)<\frac12J(u)+\frac12J(v)=J(u)$, a contradiction.
:::

:::{prf:theorem} Convergence of minimising sequences
:label: thm-minimising-sequences

Let $X$ be a reflexive Banach space, and let $S\subseteq X$ be a set that contains the limits of all sequences in $S$ that converge weakly in $X$. Let $J$ be a sequentially weakly lower semicontinuous functional on $S$ that is not identically $\infty$.

1. Every bounded minimising sequence for $J$ on $S$ has a subsequence that converges weakly to a minimiser of $J$ on $S$. In particular, if $J$ is coercive on $S$, then it has a minimiser on $S$.
1. If $J$ has exactly one minimiser $u$ on $S$, then every bounded minimising sequence for $J$ on $S$ converges weakly to $u$.

:::

:::{prf:proof}
(1) Let $(u_k)$ be a bounded minimising sequence. By {prf:ref}`thm-eberlein-smulian` it has a subsequence $(u_{k_j})$ that converges weakly to an element $u$ of $X$. By hypothesis $u\in S$, and $J(u)\le\liminf_jJ(u_{k_j})=\inf_SJ$. So $u$ is a minimiser. If $J$ is coercive, every minimising sequence is bounded
({prf:ref}`prop-coercive-permanence`(3)).

(2) If $(u_k)$ does not converge weakly to $u$, there are $f\in X^*$, $\varepsilon>0$, and a subsequence with $|f(u_{k_j}-u)|\ge\varepsilon$ for all $j$. This subsequence is a bounded minimising sequence, so by (1) a subsequence of it converges weakly to a minimiser, which is $u$, a contradiction.
:::

:::{prf:example} Functionals without a minimum
:label: ex-direct-method-fails

In each of the following examples one hypothesis of {prf:ref}`cor-convex-minimum` or {prf:ref}`thm-direct-method` is missing, and the infimum is not attained.

1. (Coercivity) The function $e^x$ on $\mathbb{R}$ is convex and continuous, with infimum $0$.
1. (Reflexivity) Let $X=c_0$, with elements $x=(x_n)_{n\ge1}$, let $f(x)=\sum_{n\ge1}2^{-n}x_n$, and let $J(x)=\|x\|$ on the closed convex set $S=\{x\in c_0:f(x)=1\}$. For $x\ne0$ in $c_0$ we have $|x_n|<\|x\|$ for all large $n$, so $|f(x)|<\|x\|$. Hence $J(x)>1$ for all $x\in S$. The element of $S$ whose first $m$
   coordinates are $(1-2^{-m})^{-1}$ and whose other coordinates are $0$ has norm $(1-2^{-m})^{-1}$. So $\inf_SJ=1$ is not attained.
1. (Weak lower semicontinuity) On the Hilbert space $\ell^2$, with elements $x=(x_n)_{n\ge1}$, let $J(x)=(\|x\|^2-1)^2+\sum_{n\ge1}2^{-n}x_n^2$. This functional is continuous for the norm and coercive. It has no zero, because the sum vanishes only for $x=0$, and $J(0)=1$. For the unit vectors we have $J(e_n)=2^{-n}$, so
   $\inf J=0$ is not attained.

:::

## Integral functionals

In the calculus of variations one minimises integrals that depend on a function and on its derivatives, among the functions with given boundary values. The boundary values are prescribed by a function $g$ in the Sobolev space $W^{1,p}(\Omega)$, and the admissible set is $g+W^{1,p}_0(\Omega)$
({prf:ref}`def-sobolev-zero-boundary`).

:::{prf:theorem} Minima of integrals with convex integrands
:label: thm-convex-integrands

Let $\Omega\subseteq\mathbb{R}^n$ be a nonempty bounded open set, $1<p<\infty$, and $g\in W^{1,p}(\Omega)$. Let $f\colon\overline{\Omega}\times\mathbb{R}\times\mathbb{R}^n\to\mathbb{R}$, $(x,y,z)\mapsto f(x,y,z)$, be a continuous function with the following properties:

- (a) for all $x$ and $y$ the function $z\mapsto f(x,y,z)$ is convex and differentiable, and its gradient $\partial_zf$ is continuous on $\overline{\Omega}\times\mathbb{R}\times\mathbb{R}^n$;
- (b) there are $c_1>0$ and $c_2\in\mathbb{R}$ with $f(x,y,z)\ge c_1|z|^p-c_2$ for all $(x,y,z)$.

Then the functional
$$
I(u)=\int_\Omega f(x,u(x),\nabla u(x))\,dx
$$
on $g+W^{1,p}_0(\Omega)$ is coercive and sequentially weakly lower semicontinuous. It has a minimiser on $g+W^{1,p}_0(\Omega)$.
:::

:::{prf:proof}
The function $x\mapsto f(x,u(x),\nabla u(x))$ is measurable and bounded below by $-c_2$, and $\Omega$ has finite measure, so $I(u)\in(-\infty,\infty]$ is defined.

*Coercivity.* We have $I(u)\ge c_1\|\nabla u\|_p^p-c_2|\Omega|$, where $|\Omega|$ is the measure of $\Omega$. If the values $I(u_k)$ are bounded above, then the norms $\|\nabla u_k\|_p$ are bounded, so $(u_k)$ is bounded in $W^{1,p}(\Omega)$ ({prf:ref}`cor-poincare-boundary-values`(2)). So $I$ is coercive ({prf:ref}`prop-coercive-criteria`).

*Semicontinuity.* If we add a constant to $f$, we add a constant to $I$, so we can assume that $f\ge0$. Let $u_k\rightharpoonup u$ in $g+W^{1,p}_0(\Omega)$. We pass to a subsequence for which $I(u_k)$ tends to the lower limit $m$ of the original sequence. By {prf:ref}`cor-rellich-boundary-values`
we have $u_k\to u$ in $L^p(\Omega)$, and after passing to a further subsequence $u_k\to u$ almost everywhere. By Egorov's theorem there is for every $j\ge1$ a measurable set $B_j\subseteq\Omega$ such that $|\Omega\setminus B_j|\le2^{-j}$, $u_k\to u$ uniformly on $B_j$, and $|u|+|\nabla u|$ is bounded on $B_j$. Let
$A_j=\bigcap_{i\ge j}B_i$. Then $A_1\subseteq A_2\subseteq\cdots$, and $|\Omega\setminus A_j|\le2^{1-j}$.

Fix $j$. As $f\ge0$ and $f$ is convex in $z$, we have
$$
I(u_k)\ge\int_{A_j}f(x,u_k,\nabla u_k)\,dx\ge\int_{A_j}f(x,u_k,\nabla u)\,dx+\int_{A_j}\partial_zf(x,u_k,\nabla u)\cdot(\nabla u_k-\nabla u)\,dx.
$$
On $A_j$ the functions $u_k$, for $k$ large, and $u$ and $\nabla u$ have values in a compact set, and $f$ and $\partial_zf$ are uniformly continuous on compact sets. So $f(x,u_k,\nabla u)\to f(x,u,\nabla u)$ and $\partial_zf(x,u_k,\nabla u)\to\partial_zf(x,u,\nabla u)$ uniformly on $A_j$. Hence the first integral on the right tends to
$\int_{A_j}f(x,u,\nabla u)\,dx$. The second one tends to $0$: the sequence $(\nabla u_k-\nabla u)$ is bounded in $L^p$, hence in $L^1$, so we may replace $\partial_zf(x,u_k,\nabla u)$ by $\partial_zf(x,u,\nabla u)$, which is bounded on $A_j$, and $\nabla u_k\rightharpoonup\nabla u$ in $L^p$
({prf:ref}`prop-sobolev-weak-limits`(1)). So $m\ge\int_{A_j}f(x,u,\nabla u)\,dx$ for all $j$, and monotone convergence gives $m\ge I(u)$.

*Existence.* If $I$ is identically $\infty$, every element is a minimiser. Otherwise we apply {prf:ref}`thm-minimising-sequences`(1) to the set $g+W^{1,p}_0(\Omega)$, which is weakly closed ({prf:ref}`prop-sobolev-zero-boundary`(4)), in the reflexive space $W^{1,p}(\Omega)$ ({prf:ref}`thm-sobolev-space-banach`).
:::

:::{prf:example} The $p$-Dirichlet integral
:label: ex-p-dirichlet

Let $\Omega\subseteq\mathbb{R}^n$ be a nonempty bounded open set, $1<p<\infty$, $g\in W^{1,p}(\Omega)$, and $h\in L^{p'}(\Omega)$. The functional
$$
J(u)=\frac1p\int_\Omega|\nabla u|^p\,dx-\int_\Omega hu\,dx
$$
has exactly one minimiser on $g+W^{1,p}_0(\Omega)$. In fact $J$ is convex and continuous on $W^{1,p}(\Omega)$. By Hölder's inequality and {prf:ref}`cor-poincare-boundary-values`(2) there are constants $c$ and $C$ with $J(u)\ge\frac1p\|\nabla u\|_p^p-c\|\nabla u\|_p-C$ on $g+W^{1,p}_0(\Omega)$. The right-hand side tends to $\infty$ with $\|\nabla u\|_p$, and by the same corollary
$\|\nabla u\|_p$ tends to $\infty$ with $\|u\|_{1,p}$. So $J$ is coercive. If $u\ne v$ are in $g+W^{1,p}_0(\Omega)$, then $\nabla u$ and $\nabla v$ differ on a set of positive measure ({prf:ref}`cor-poincare-boundary-values`(1)), and the function $z\mapsto|z|^p$ on $\mathbb{R}^n$ is strictly convex. So $J$ is strictly convex on
$g+W^{1,p}_0(\Omega)$, and {prf:ref}`cor-convex-minimum` applies.
:::

:::{prf:example} Integrals without a minimum
:label: ex-integrals-without-minimum

Let $\Omega=(0,1)$. A Lipschitz function $w$ on $[0,1]$ has a bounded weak derivative, which is its derivative almost everywhere, and if $w(0)=w(1)=0$, then $w\in W^{1,p}_0(0,1)$ for all $1\le p<\infty$. To see this let $w_k$, for $k\ge1$, be the function equal to
$w-\frac1k$ where $w>\frac1k$, to $w+\frac1k$ where $w<-\frac1k$, and to $0$ elsewhere. It has the same Lipschitz constant as $w$ and vanishes near $0$ and $1$, so it belongs to $W^{1,p}_0(0,1)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)), and $w_k\to w$ uniformly. If $p>1$, it follows that
$w_k\rightharpoonup w$ in $W^{1,p}(0,1)$ ({prf:ref}`prop-sobolev-weak-limits`(2)), and $W^{1,p}_0(0,1)$ is weakly closed ({prf:ref}`prop-sobolev-zero-boundary`(4)). The case $p=1$ follows from the case $p=2$, because $\|v\|_1\le\|v\|_2$ for all $v\in L^2(0,1)$.

1. (Weierstrass's example) Let $I(u)=\int_0^1x\,u'(x)^2\,dx$ on $g+W^{1,2}_0(0,1)$ with $g(x)=1-x$. The integrand is convex in $u'$, but there is no $c_1>0$ as in (b) of {prf:ref}`thm-convex-integrands`, because the factor $x$ tends to $0$. For $0<\varepsilon<1$ let $u_\varepsilon(x)=1$ for $x\le\varepsilon$ and
   $u_\varepsilon(x)=\log x/\log\varepsilon$ for $x\ge\varepsilon$. These functions are admissible, and $I(u_\varepsilon)=1/|\log\varepsilon|\to0$. If $I(u)=0$, then $u'=0$, so $u-g$ has the weak derivative $1$ and belongs to $W^{1,2}_0(0,1)$. This is impossible: for $v\in W^{1,2}_0(0,1)$ one has $\int_0^1v'\,dx=0$, by approximation with test
   functions. So the infimum $0$ is not attained.
1. (Bolza's example) Let $I(u)=\int_0^1\bigl((u'(x)^2-1)^2+u(x)^4\bigr)\,dx$ on $W^{1,4}_0(0,1)$. The condition (b) of {prf:ref}`thm-convex-integrands` holds with $p=4$, because $(s^2-1)^2\ge\frac12s^4-1$, but the integrand is not convex in $u'$. Let $u_k(x)$ be the distance of $x$ from the set
   $\{0,\frac1k,\dots,\frac kk\}$. Then $|u_k'|=1$ almost everywhere and $0\le u_k\le\frac1{2k}$, so $I(u_k)\to0$. If $I(u)=0$, then $u=0$, so $u'=0$ and $I(u)=1$, a contradiction. So the infimum $0$ is not attained. The functions $u_k$ converge weakly to $0$ in $W^{1,4}(0,1)$ ({prf:ref}`prop-sobolev-weak-limits`(2)), and $I(0)=1$, so $I$ is not sequentially weakly lower semicontinuous.

:::

% history

Hilbert called Dirichlet's principle the inference to the existence of a minimising function that
Gauss, Thomson, Dirichlet, and others had used to solve boundary value problems, and he said that
Weierstrass was the first to see that it is inadmissible. In a lecture published in 1900 and in a
memoir of 1901, reprinted in 1904, he showed that rigorous proofs of the existence of a minimum
can be modelled on the principle, and he expected generalisations to other problems of the
calculus of variations {cite:p}`Hilbert1904`.

In a memoir of 1915 Tonelli compared the direct method with the proof that a continuous function
on an interval has a least value, which uses a sequence whose values tend to the infimum and a
limit point of this sequence. As predecessors in the calculus of variations he named Arzelà, who
had tried in 1897 to extend this proof to Dirichlet's problem, Hilbert, and Lebesgue, and he
credited Baire with the remark that lower semicontinuity suffices in place of continuity. He
considered integrals $\int f(x,y,y')\,dx$ on absolutely continuous functions, where $f$ is convex
in $y'$ and, for large $|y'|$, is bounded below by a power $|y'|^p$ with $p>1$ times a positive
function of $y$ that satisfies a further condition. He proved that they are lower semicontinuous,
and that there is a minimum among the functions with given values at the end points
{cite:p}`Tonelli1915`. In 1934 he deduced further theorems on the existence of a minimum by
showing that the functions of a minimising sequence are equally absolutely continuous
{cite:p}`Tonelli1934`.

Morrey studied integrals of functions with several components in 1952. He replaced convexity by a
weaker condition, quasi-convexity, which he showed to be necessary for lower semicontinuity, and he
proved under further assumptions that there is a minimum among the functions with given boundary
values if the growth exponent of the integrand is larger than the number of variables
{cite:p}`Morrey1952`. Eisen proved in 1979 that the integral of $f(x,y(x),u(x))$ is lower
semicontinuous for the convergence of $y$ in measure and the weak convergence of $u$ in $L^1$, for
functions $f$ that are measurable in $x$, continuous in $y$, convex in $u$, and bounded below by an
integrable function of $x$; this strengthens a theorem of Berkovitz {cite:p}`Eisen1979`. The lower
semicontinuity in {prf:ref}`thm-convex-integrands` is a special case.

The form of the method for convex functionals on reflexive spaces is in the book of Brezis
{cite:p}`Brezis2011`, and Showalter gives it for lower semicontinuous functionals on convex subsets
of Hilbert spaces {cite:p}`Showalter1994`. The theorem on integral functionals, its proof, and the examples of
Weierstrass and Bolza follow the lecture notes of Cristoferi and Sonner
{cite:p}`CristoferiSonner2023`, where the integrand is assumed to be continuously differentiable.

% formalisation-note

The results on functionals on Banach spaces are formalised in Tau Ceti, in `BoundedSublevels.lean`, `DirectMethod.lean`, and `MinimizingSequence.lean` in the folder `TauCeti/Analysis/Variational`, and in `TauCeti/Analysis/LocallyConvex/WeakSpace` (by the Tau Ceti contributors). There functionals have values in an arbitrary linearly ordered set, and coercive
functionals are called functionals with bounded sublevel sets, whereas coercivity is a property of bilinear forms. {prf:ref}`thm-convex-integrands` on integral functionals and the two examples after it are not formalised. Tau Ceti applies the direct method to other functionals, for instance in `TauCeti/Analysis/PDE/Vortex/Minimizer.lean` to a
functional whose minimiser solves the vortex equations.
