(sec-superposition-operators)=
# Superposition operators

A superposition operator composes functions with a given function $f$ of two variables: it maps a function $u$ to the function $x\mapsto f(x,u(x))$. Such operators occur in differential equations with a non-linear term. Whether they are continuous or
differentiable on spaces of integrable functions depends on the growth of $f(x,s)$ for large $|s|$. For example, $u\mapsto\sin u$ maps $L^2([0,1])$ into itself and satisfies $\|\sin u-\sin v\|\leq\|u-v\|$, but it is Fréchet differentiable at no point. As a map from
$L^3([0,1])$ to $L^2([0,1])$ it is continuously differentiable, and its derivative at $u$ is $v\mapsto(\cos u)v$.

This page contains the following statements.

* {prf:ref}`def-superposition-operator`: Carathéodory functions and superposition operators.
* {prf:ref}`prop-superposition-measurable`: measurability, and convergence almost everywhere.
* {prf:ref}`thm-superposition-continuity`: a growth condition for continuity from $L^p$ to $L^q$.
* {prf:ref}`thm-superposition-automatic-continuity`: a superposition operator that maps $L^p$ into $L^q$ is continuous.
* {prf:ref}`thm-superposition-growth-necessary`: the growth condition is necessary if the measure has no atoms.
* {prf:ref}`ex-superposition-atoms`: measures with atoms.
* {prf:ref}`thm-superposition-differentiability`: continuous differentiability from $L^p$ to $L^q$ for $q<p$.
* {prf:ref}`thm-superposition-affine`: for $q\geq p$ and measures without atoms only affine functions $f(x,\cdot)$ give differentiable operators.
* {prf:ref}`ex-superposition-sine`: the sine.
* {prf:ref}`prop-superposition-continuous-functions`: spaces of continuous functions.
* {prf:ref}`thm-superposition-sobolev`: Sobolev spaces.
* {prf:ref}`thm-integral-functionals-lp`: derivatives of the functionals $u\mapsto\int F(x,u)$.
* {prf:ref}`thm-integral-functionals-convexity`: these functionals are weakly lower semicontinuous if and only if $F$ is convex in the second variable.
* {prf:ref}`thm-integral-functionals-subcritical`: functionals on $H^1_0(\Omega)$ with subcritical growth.
* {prf:ref}`cor-energy-functional-semilinear`: the energy functional of the equation $-\Delta u=f(x,u)$.
* {prf:ref}`ex-critical-growth-functional`: the critical exponent.

Throughout, $(X,\mathcal{A},\mu)$ is a $\sigma$-finite measure space, functions are real-valued, and $L^p$ is the space $L^p(\mu)$ of {prf:ref}`def-lebesgue-space`. For $1<p<\infty$ let $p'=\frac p{p-1}$. We write $f(x,u)$ for the function $x\mapsto f(x,u(x))$, and $1_A$ for the indicator function of a set $A$. *Differentiable* means
Fréchet differentiable ({prf:ref}`def-differentiability-normed-spaces`), and a map of class $C^k$ is as in {prf:ref}`def-higher-frechet-derivatives`. We write $u_k\rightharpoonup u$ for weak convergence.

(sec-spo-caratheodory)=
## Carathéodory functions

:::{prf:definition} Superposition operator
:label: def-superposition-operator

A *Carathéodory function* on $X\times\mathbb{R}$ is a function $f\colon X\times\mathbb{R}\to\mathbb{R}$ such that $x\mapsto f(x,s)$ is measurable for every $s\in\mathbb{R}$ and $s\mapsto f(x,s)$ is continuous for every $x\in X$. The *superposition operator*, or *Nemytskii operator*, of $f$ is the map $N_f$ that assigns to
every function $u\colon X\to\mathbb{R}$ the function

$$
N_f(u)(x)=f(x,u(x)).
$$
:::

If $f(x,\cdot)$ is continuous only for $x$ outside a measurable null set, we replace $f(x,\cdot)$ by $0$ for $x$ in this null set. This changes $N_f(u)$ only on a null set.

:::{prf:proposition} First properties
:label: prop-superposition-measurable

Let $f$ be a Carathéodory function.

1. If $u$ is measurable, then $N_f(u)$ is measurable. If $u=v$ almost everywhere, then $N_f(u)=N_f(v)$ almost everywhere.
1. If $u_n\to u$ almost everywhere, or locally in measure, for measurable functions $u_n$ and $u$, then $N_f(u_n)\to N_f(u)$ in the same sense.
1. The function $F(x,s)=\int_0^sf(x,t)\,dt$ is a Carathéodory function, and $F(x,\cdot)$ is continuously differentiable with the derivative $f(x,\cdot)$. If $f(x,\cdot)$ is continuously differentiable for every $x$, then the derivative $f_s(x,s)=\frac{\partial f}{\partial s}(x,s)$ is a Carathéodory function.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-caratheodory-functions` the function $f$ is measurable for the product of $\mathcal{A}$ and the Borel $\sigma$-algebra of $\mathbb{R}$. If $u$ is measurable, then so is the map $x\mapsto(x,u(x))$ from $X$ to $X\times\mathbb{R}$, and $N_f(u)$ is its composition with $f$. The second claim is clear.

(2) If $u_n(x)\to u(x)$, then $f(x,u_n(x))\to f(x,u(x))$. Since $\mu$ is $\sigma$-finite, a sequence of measurable functions converges to $u$ locally in measure if and only if every subsequence has a subsequence that converges to $u$ almost everywhere ({prf:ref}`thm-subsequences-in-measure`(3)). So the claim for convergence locally in measure follows from the one for
convergence almost everywhere.

(3) The integral is the limit of the Riemann sums $\frac sm\sum_{j=1}^mf\bigl(x,\frac{js}m\bigr)$ for $m\to\infty$, and $f_s(x,s)$ is the limit of $m\bigl(f(x,s+\frac1m)-f(x,s)\bigr)$. So $F(\cdot,s)$ and $f_s(\cdot,s)$ are limits of measurable functions. The other claims follow from the fundamental theorem of calculus.
:::

By (1) the operator $N_f$ acts on classes of measurable functions that are equal almost everywhere, and we use it in this sense.

(sec-spo-continuity)=
## Continuity on Lebesgue spaces

:::{prf:theorem} Growth condition for continuity
:label: thm-superposition-continuity

Let $1\leq p,q<\infty$, let $a\in L^q$ and $b\geq0$, and let $f$ be a Carathéodory function with

$$
|f(x,s)|\leq a(x)+b\,|s|^{p/q}\qquad\text{for almost every }x\in X\text{ and all }s\in\mathbb{R}.
$$

Then $N_f$ maps $L^p$ into $L^q$, with $\|N_f(u)\|_q\leq\|a\|_q+b\,\|u\|_p^{p/q}$, and $N_f\colon L^p\to L^q$ is continuous.
:::

:::{prf:proof}
The norm of $|u|^{p/q}$ in $L^q$ is $\|u\|_p^{p/q}$, so the estimate follows from Minkowski's inequality. Let $u_n\to u$ in $L^p$. It is enough to show that every subsequence of $(u_n)$ has a subsequence along which $N_f(u_n)\to N_f(u)$ in $L^q$. By {prf:ref}`thm-completeness-lebesgue-spaces`(4) we can pass to a subsequence such that $u_n\to u$ almost everywhere and $|u_n|\leq g$
almost everywhere for all $n$, for a function $g\in L^p$. Then $|u|\leq g$ almost everywhere, $N_f(u_n)\to N_f(u)$ almost everywhere, and

$$
|N_f(u_n)-N_f(u)|^q\leq\bigl(2|a|+2b\,g^{p/q}\bigr)^q .
$$

The right-hand side is integrable, so $\|N_f(u_n)-N_f(u)\|_q\to0$ by dominated convergence ({prf:ref}`thm-dominated-convergence`).
:::

The next theorem needs no estimate of $f$ at all.

:::{prf:theorem} Automatic continuity
:label: thm-superposition-automatic-continuity

Let $1\leq p,q<\infty$, and let $f$ be a Carathéodory function with $N_f(u)\in L^q$ for every $u\in L^p$. Then $N_f\colon L^p\to L^q$ is continuous.
:::

:::{prf:proof}
Let $u_n\to u$ in $L^p$. The function $\tilde f(x,s)=f(x,u(x)+s)-f(x,u(x))$ is a Carathéodory function by {prf:ref}`prop-superposition-measurable`(1), and $N_{\tilde f}(v)=N_f(u+v)-N_f(u)\in L^q$ for $v\in L^p$. So we may replace $f$ by $\tilde f$ and $u_n$ by $u_n-u$, and assume that $f(x,0)=0$ for all $x$ and that $u=0$.

Suppose that $\|N_f(u_n)\|_q$ does not tend to $0$. We pass to a subsequence with $\|N_f(u_n)\|_q\geq\varepsilon$ and $\|u_n\|_p^p\leq2^{-n}$ for all $n$, for some $\varepsilon>0$. Then $w=\sum_n|u_n|^p$ is integrable, so for almost every $x$ we have $w(x)<\infty$. For such $x$ it follows that $u_n(x)\to0$, that $g_n(x)=|f(x,u_n(x))|\to0$, and that $h(x)=\sup_ng_n(x)$ is finite. Let
$m(x)$ be the smallest $m$ with $g_m(x)\geq\frac12h(x)$, let $v(x)=u_{m(x)}(x)$, and let $v(x)=0$ if $w(x)=\infty$. The function $v$ is measurable, and $|v|^p\leq w$ almost everywhere, so $v\in L^p$. By the hypothesis $N_f(v)\in L^q$. Since $h\leq2|N_f(v)|$ almost everywhere, we get $h\in L^q$. Now $g_n^q\leq h^q$ and $g_n\to0$ almost everywhere. So
$\|N_f(u_n)\|_q^q=\int g_n^q\,d\mu\to0$ by dominated convergence, a contradiction.
:::

:::{prf:theorem} Necessity of the growth condition
:label: thm-superposition-growth-necessary

Let $\mu$ be atomless and $1\leq p,q<\infty$. Let $f$ be a Carathéodory function with $N_f(u)\in L^q$ for every $u\in L^p$. Then there are $a\in L^q$ and $b\geq0$ such that $|f(x,s)|\leq a(x)+b\,|s|^{p/q}$ for almost every $x$ and all $s$. In particular $N_f$ maps bounded subsets of $L^p$ to bounded subsets of $L^q$.
:::

:::{prf:proof}
Let $g(x,s)=|f(x,s)|^q$. By {prf:ref}`thm-superposition-automatic-continuity` the operator $N_f$ is continuous at $0$, so there are $R>0$ and $M\geq0$ with

$$
\int g(x,u)\,d\mu\leq M\qquad\text{for all }u\in L^p\text{ with }\int|u|^p\,d\mu\leq R.
$$

*Step 1.* Let $c=M/R$. We claim that $\int g(x,u)\,d\mu\leq M+c\int|u|^p\,d\mu$ for all $u\in L^p$. The finite measure $\nu(A)=\int_A|u|^p\,d\mu$ has no atoms: if $\nu(A)>0$, then for some $k$ the set $A'=A\cap\{|u|\geq\frac1k\}$ has positive measure, and $\mu(A')\leq k^p\nu(X)<\infty$. By {prf:ref}`thm-values-of-atomless-measures` there is a measurable set
$B\subseteq A'$ with $\mu(B)=\frac12\mu(A')$, and $\nu(B)$ and $\nu(A\setminus B)$ are positive. Let $m\geq1$ be the smallest integer with $\nu(X)\leq mR$. By {prf:ref}`cor-atomless-partitions`, applied to $\nu$, there is a partition of $X$ into measurable sets $A_1,\dots,A_m$ with $\nu(A_i)=\frac1m\nu(X)\leq R$. Then

$$
\int g(x,u)\,d\mu=\sum_{i=1}^m\int_{A_i}g(x,u1_{A_i})\,d\mu\leq mM\leq M+c\,\nu(X),
$$

because $m=1$ or $(m-1)R<\nu(X)$.

*Step 2.* Let $r_1=0,r_2,r_3,\dots$ be an enumeration of $\mathbb{Q}$, and let $X_1\subseteq X_2\subseteq\cdots$ be measurable sets of finite measure with union $X$. Let

$$
a_k(x)=\max_{i\leq k}\bigl(g(x,r_i)-c\,|r_i|^p\bigr)\geq g(x,0)\geq0,
$$

and let $u_k(x)=r_i$ for the smallest $i\leq k$ at which the maximum is attained if $x\in X_k$, and $u_k(x)=0$ if $x\notin X_k$. The function $u_k$ is measurable with finitely many values and vanishes outside $X_k$, so $u_k\in L^p$. By Step 1

$$
\int_{X_k}a_k\,d\mu=\int_{X_k}\bigl(g(x,u_k)-c\,|u_k|^p\bigr)\,d\mu\leq\int g(x,u_k)\,d\mu-c\int|u_k|^p\,d\mu\leq M.
$$

The functions $a_k1_{X_k}$ increase to $a_\infty(x)=\sup_i\bigl(g(x,r_i)-c\,|r_i|^p\bigr)$. So $\int a_\infty\,d\mu\leq M$ by monotone convergence ({prf:ref}`thm-integral-monotone-convergence`), and $a_\infty$ is finite almost everywhere. Since $g(x,\cdot)$ is continuous, $g(x,s)\leq a_\infty(x)+c\,|s|^p$ for all $s\in\mathbb{R}$. As $q\geq1$, this gives $|f(x,s)|\leq a_\infty(x)^{1/q}+c^{1/q}|s|^{p/q}$, which
is the claim with $a=a_\infty^{1/q}\in L^q$ and $b=c^{1/q}$. The last claim is the estimate in {prf:ref}`thm-superposition-continuity`.
:::

:::{prf:example} Measures with atoms
:label: ex-superposition-atoms

Let $\mu$ be the counting measure on $\mathbb{N}=\{1,2,\dots\}$, and let $f(n,s)=n\max(|s|-1,0)$. If $u\in\ell^p$, then $|u(n)|\leq1$ for all but finitely many $n$, so $N_f(u)$ has only finitely many values different from $0$. Hence $N_f$ maps $\ell^p$ into $\ell^q$ for all $1\leq p,q<\infty$, and it is continuous by {prf:ref}`thm-superposition-automatic-continuity`. But the
function $u_n=2\cdot1_{\{n\}}$ satisfies $\|u_n\|_p=2$ and $\|N_f(u_n)\|_q=n$. So $N_f$ is not bounded on the ball of radius $2$, and there are no $a$ and $b$ as in {prf:ref}`thm-superposition-growth-necessary`.
:::

(sec-spo-differentiability)=
## Differentiability on Lebesgue spaces

:::{prf:theorem} Continuous differentiability
:label: thm-superposition-differentiability

Let $1\leq q<p<\infty$ and $r=\frac{pq}{p-q}$, so that $\frac1q=\frac1p+\frac1r$. Let $f$ be a Carathéodory function such that $f(x,\cdot)$ is continuously differentiable for every $x$, with the derivative $f_s$. Suppose that $f(\cdot,0)\in L^q$ and that $N_{f_s}$ maps $L^p$ into $L^r$. The second condition holds if

$$
|f_s(x,s)|\leq a(x)+b\,|s|^{(p-q)/q}\qquad\text{for almost every }x\in X\text{ and all }s\in\mathbb{R},
$$

with $a\in L^r$ and $b\geq0$. Then $N_f$ maps $L^p$ into $L^q$, it is continuously differentiable, and

$$
DN_f(u)v=f_s(x,u)\,v\qquad\text{for }u,v\in L^p.
$$
:::

:::{prf:proof}
We have $\frac pr=\frac{p-q}q$, so the growth condition implies that $N_{f_s}$ maps $L^p$ into $L^r$ ({prf:ref}`thm-superposition-continuity`). By {prf:ref}`thm-superposition-automatic-continuity` the map $N_{f_s}\colon L^p\to L^r$ is continuous. By Hölder's inequality ({prf:ref}`thm-hoelder-inequality-integrals`) a function $w\in L^r$ defines the operator
$M(w)\colon L^p\to L^q$, $v\mapsto wv$, and $\|M(w)\|\leq\|w\|_r$.

For $u,h\in L^p$ and $t\in[0,1]$ let $w_t=N_{f_s}(u+th)-N_{f_s}(u)\in L^r$. By the fundamental theorem of calculus

$$
f(x,u+h)-f(x,u)-f_s(x,u)h=h\int_0^1w_t\,dt.
$$

Hölder's inequality on $[0,1]$ gives $\bigl|\int_0^1w_t(x)\,dt\bigr|^r\leq\int_0^1|w_t(x)|^r\,dt$. We integrate over $X$ and use Tonelli's theorem ({prf:ref}`thm-tonelli`), and we get

$$
\Bigl\|\int_0^1w_t\,dt\Bigr\|_r\leq S(u,h)=\sup_{0\leq t\leq1}\|N_{f_s}(u+th)-N_{f_s}(u)\|_r .
$$

The supremum is finite, because $t\mapsto N_{f_s}(u+th)$ is continuous on $[0,1]$. So

$$
\|f(x,u+h)-f(x,u)-f_s(x,u)h\|_q\leq\|h\|_p\,S(u,h).
$$

For $u=0$ this shows that $N_f(h)\in L^q$ for every $h\in L^p$, since $f(\cdot,0)$ and $f_s(x,0)h$ belong to $L^q$. For every $u$ we have $S(u,h)\to0$ as $h\to0$ in $L^p$, because $N_{f_s}$ is continuous at $u$. So $N_f$ is differentiable at $u$ with the derivative $M(N_{f_s}(u))$. The derivative is a continuous function of $u$, as the composition of the continuous map $N_{f_s}$ and the operator $M$.
:::

For $q\geq p$ and measures without atoms there is no such theorem, however smooth and bounded $f$ is.

:::{prf:theorem} Differentiability forces affine functions
:label: thm-superposition-affine

Let $\mu$ be atomless and $1\leq p\leq q<\infty$. Let $f$ be a Carathéodory function such that $N_f$ maps $L^p$ into $L^q$ and is differentiable at some $u_0\in L^p$.

1. If $p=q$, then there are $a\in L^p$ and $b\in L^\infty$ such that $f(x,s)=a(x)+b(x)s$ for almost every $x$ and all $s$.
1. If $p<q$, then there is $a\in L^q$ such that $f(x,s)=a(x)$ for almost every $x$ and all $s$.
:::

:::{prf:proof}
Let $\tilde f(x,s)=f(x,u_0(x)+s)-f(x,u_0(x))$. Then $N_{\tilde f}(v)=N_f(u_0+v)-N_f(u_0)$ is differentiable at $0$, and $\tilde f(x,0)=0$. Let $T=DN_{\tilde f}(0)\in B(L^p,L^q)$. For a measurable set $B$ and $h\in L^p$ we have $N_{\tilde f}(t1_Bh)=1_BN_{\tilde f}(th)$. We divide by $t$, let $t\to0$, and get $T(1_Bh)=1_BTh$.

Let $E$ be a set of finite measure, $w=T1_E$, $s\in\mathbb{R}$, and $\varepsilon>0$. There is $\delta>0$ with $\|N_{\tilde f}(h)-Th\|_q\leq\varepsilon\|h\|_p$ if $\|h\|_p<\delta$. By {prf:ref}`cor-atomless-partitions` the set $E$ is a union of disjoint sets $B_1,\dots,B_m$ of measure $\frac1m\mu(E)$, where we choose $m$ so large that $\|s1_{B_i}\|_p<\delta$. Since
$T(s1_{B_i})=s1_{B_i}w$,

$$
\begin{aligned}
\int_E|\tilde f(x,s)-sw|^q\,d\mu&=\sum_{i=1}^m\int_{B_i}|\tilde f(x,s)-sw|^q\,d\mu\\
&\leq m\,\varepsilon^q|s|^q\Bigl(\frac{\mu(E)}m\Bigr)^{q/p}\leq\varepsilon^q|s|^q\mu(E)^{q/p},
\end{aligned}
$$

because $p\leq q$. As $\varepsilon$ is arbitrary, $\tilde f(x,s)=sw(x)$ for almost every $x\in E$. The case $s=1$ gives $w=\tilde f(x,1)$ almost everywhere on $E$. Let $b(x)=\tilde f(x,1)$. Since $X$ is a countable union of sets of finite measure, $\tilde f(x,s)=b(x)s$ for almost every $x\in X$ and all $s\in\mathbb{Q}$, hence for all $s\in\mathbb{R}$ by continuity. Moreover
$T1_B=b1_B$ if $\mu(B)<\infty$.

For $c>0$ let $B$ be a set with $0<\mu(B)<\infty$ on which $|b|\geq c$. Then $c\,\mu(B)^{1/q}\leq\|b1_B\|_q\leq\|T\|\,\mu(B)^{1/p}$. If $p=q$, this gives $c\leq\|T\|$. So $|b|\leq\|T\|$ almost everywhere, and $b\in L^\infty$. If $p<q$, then $B$ contains sets of every measure $t\in(0,\mu(B))$ ({prf:ref}`thm-values-of-atomless-measures`), so $c\leq\|T\|\,t^{1/p-1/q}$ for all these $t$, which is
impossible. So $b=0$ almost everywhere.

Finally $f(x,s)=f(x,u_0(x))+b(x)(s-u_0(x))$ for almost every $x$ and all $s$. This is the claim, with $a=N_f(u_0)-bu_0$.
:::

:::{prf:example} The sine
:label: ex-superposition-sine

Let $N(u)=\sin u$ for functions $u$ on $[0,1]$. Since $|\sin s-\sin t|\leq|s-t|$, the map $N\colon L^2([0,1])\to L^2([0,1])$ satisfies $\|N(u)-N(v)\|\leq\|u-v\|$. For $u,v\in L^2([0,1])$ the quotients $\frac{\sin(u+tv)-\sin u}t$ are bounded by $|v|$ and tend to $(\cos u)v$ almost everywhere as $t\to0$. So they converge in $L^2$ by dominated convergence, and $N$ is
Gâteaux differentiable at every point, with $DN(u)v=(\cos u)v$. But $N$ is Fréchet differentiable at no point, by {prf:ref}`thm-superposition-affine`. At $u=0$ one sees this directly: for $h=\pi1_{[0,\varepsilon]}$ we have $\|N(h)-N(0)-h\|=\|h\|=\pi\sqrt\varepsilon$.

For $p>2$ the map $N\colon L^p([0,1])\to L^2([0,1])$ is continuously differentiable, by {prf:ref}`thm-superposition-differentiability` with $a=1$ and $b=0$.
:::

(sec-spo-other-spaces)=
## Spaces of continuous and of weakly differentiable functions

On spaces of continuous functions no growth condition is needed.

:::{prf:proposition} Spaces of continuous functions
:label: prop-superposition-continuous-functions

Let $K$ be a compact Hausdorff space, let $C(K)$ be the Banach space of the continuous functions $K\to\mathbb{R}$ with the supremum norm, and let $f\colon K\times\mathbb{R}\to\mathbb{R}$ be continuous. For $u\in C(K)$ let $N_f(u)(x)=f(x,u(x))$.

1. The map $N_f\colon C(K)\to C(K)$ is continuous.
1. Let $k\geq1$, and suppose that $f$ has partial derivatives $\partial_s^jf$ with respect to the second variable for $1\leq j\leq k$, which are continuous on $K\times\mathbb{R}$. Then $N_f$ is of class $C^k$, and $DN_f(u)v=\partial_sf(x,u)\,v$ for $u,v\in C(K)$.
:::

:::{prf:proof}
(1) Let $R>0$ and $\varepsilon>0$. The set of all $(x,s,t)\in K\times[-R,R]^2$ with $|f(x,s)-f(x,t)|\geq\varepsilon$ is compact, and it contains no point with $s=t$. So $|s-t|$ has a positive lower bound $\delta$ on it. Hence $|f(x,s)-f(x,t)|<\varepsilon$ if $s,t\in[-R,R]$ and $|s-t|<\delta$. If $u,v\in C(K)$ have norms at most $R$ and $\|u-v\|<\delta$, then
$\|N_f(u)-N_f(v)\|\leq\varepsilon$.

(2) For $w\in C(K)$ let $M(w)v=wv$. This defines an operator $M\colon C(K)\to B(C(K))$. Let $g=\partial_sf$. For $u,h\in C(K)$ the fundamental theorem of calculus gives

$$
\|N_f(u+h)-N_f(u)-M(N_g(u))h\|\leq\|h\|\sup_{0\leq t\leq1}\|N_g(u+th)-N_g(u)\|.
$$

By (1), for $g$, the supremum tends to $0$ as $h\to0$. So $N_f$ is differentiable with $DN_f=M\circ N_g$. By (1) this is a continuous map, which proves the case $k=1$. If $k>1$, then $N_g$ is of class $C^{k-1}$ by induction, so $DN_f$ is of class $C^{k-1}$ ({prf:ref}`prop-ck-maps`(3)), and $N_f$ is of class $C^k$.
:::

:::{prf:theorem} Sobolev spaces
:label: thm-superposition-sobolev

Let $\Omega\subseteq\mathbb{R}^n$ be open and $1\leq p<\infty$. Let $g\colon\mathbb{R}\to\mathbb{R}$ be continuously differentiable with bounded derivative, and suppose that $g(0)=0$ or that $\Omega$ has finite measure. Let $N_g(u)=g\circ u$.

1. The operator $N_g$ maps $W^{1,p}(\Omega)$ into itself, and $\nabla N_g(u)=g'(u)\nabla u$.
1. The map $N_g\colon W^{1,p}(\Omega)\to W^{1,p}(\Omega)$ is continuous.
1. If $g(0)=0$, then $N_g$ maps $W^{1,p}_0(\Omega)$ into itself.
:::

:::{prf:proof}
Let $|g'|\leq L$.

(1) This is a case of {prf:ref}`thm-piecewise-chain-rule`, with the empty set as the set of the exceptional points.

(2) Let $u_k\to u$ in $W^{1,p}(\Omega)$. Then $\|g(u_k)-g(u)\|_p\leq L\|u_k-u\|_p\to0$. Moreover

$$
\nabla N_g(u_k)-\nabla N_g(u)=g'(u_k)(\nabla u_k-\nabla u)+\bigl(g'(u_k)-g'(u)\bigr)\nabla u .
$$

The first term on the right has norm at most $L\|\nabla u_k-\nabla u\|_p$ in $L^p$. For the second term we pass from any subsequence to a further subsequence with $u_k\to u$ almost everywhere ({prf:ref}`thm-completeness-lebesgue-spaces`(4)). Then the second term tends to $0$ almost everywhere, and it is bounded by $2L|\nabla u|$. So it tends to $0$ in $L^p$ by dominated convergence.

(3) If $\varphi\in C_c^\infty(\Omega)$, then $g\circ\varphi$ belongs to $W^{1,p}(\Omega)$ and vanishes outside the support of $\varphi$, so it belongs to $W^{1,p}_0(\Omega)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)). These functions $\varphi$ are dense in the closed subspace $W^{1,p}_0(\Omega)$, and $N_g$ is continuous.
:::

(sec-spo-functionals)=
## Integral functionals

:::{prf:theorem} Derivatives of integral functionals
:label: thm-integral-functionals-lp

Let $1<p<\infty$, and let $f$ be a Carathéodory function with

$$
|f(x,s)|\leq a(x)+b\,|s|^{p-1}\qquad\text{for almost every }x\in X\text{ and all }s\in\mathbb{R},\tag{H}
$$

where $a\in L^{p'}$ and $b\geq0$. Let $F(x,s)=\int_0^sf(x,t)\,dt$.

1. The functional $\Phi(u)=\int F(x,u)\,d\mu$ on $L^p$ is defined and continuously differentiable, and
   $$
   D\Phi(u)v=\int f(x,u)\,v\,d\mu\qquad\text{for }u,v\in L^p.
   $$
1. Let $p>2$, let $f(x,\cdot)$ be continuously differentiable for every $x$, and suppose that $|f_s(x,s)|\leq a_1(x)+b_1|s|^{p-2}$ for almost every $x$ and all $s$, with $a_1\in L^{p/(p-2)}$ and $b_1\geq0$. Then $\Phi$ is of class $C^2$, and
   $$
   D^2\Phi(u)(v,w)=\int f_s(x,u)\,vw\,d\mu\qquad\text{for }u,v,w\in L^p.
   $$
:::

:::{prf:proof}
(1) We apply {prf:ref}`thm-superposition-differentiability` to $F$ with $q=1$. Then $r=p'$ and $(p-q)/q=p-1$, we have $F(x,0)=0$, and the derivative of $F(x,\cdot)$ is $f(x,\cdot)$. So $N_F\colon L^p\to L^1$ is continuously differentiable with $DN_F(u)v=f(x,u)v$. The functional $\Phi$ is the composition of $N_F$ with the bounded functional $w\mapsto\int w\,d\mu$ on $L^1$.

(2) Now we apply {prf:ref}`thm-superposition-differentiability` to $f$ with $q=p'$. Since $p>2$ we have $p'<p$. Moreover $\frac1r=\frac1{p'}-\frac1p=\frac{p-2}p$ and $\frac{p-p'}{p'}=p-2$, and $f(\cdot,0)\in L^{p'}$ by (H). So $N_f\colon L^p\to L^{p'}$ is continuously differentiable with $DN_f(u)v=f_s(x,u)v$. By (1) and Hölder's inequality $D\Phi=\Lambda\circ N_f$, where $\Lambda\in B(L^{p'},(L^p)^*)$ is the
operator with $(\Lambda g)w=\int gw\,d\mu$. So $D\Phi$ is continuously differentiable ({prf:ref}`prop-ck-maps`(3)), and its derivative at $u$ in the direction $v$ is the functional $w\mapsto\int f_s(x,u)vw\,d\mu$.
:::

:::{prf:theorem} Weak lower semicontinuity and convexity
:label: thm-integral-functionals-convexity

Let $\mu$ be atomless and $1\leq p<\infty$. Let $F$ be a Carathéodory function with $|F(x,s)|\leq a(x)+b\,|s|^p$ for almost every $x$ and all $s$, where $a\in L^1$ and $b\geq0$. Let $\Phi(u)=\int F(x,u)\,d\mu$ for $u\in L^p$.

1. The functional $\Phi$ is continuous on $L^p$, and the following are equivalent:
   - (a) for almost every $x$ the function $F(x,\cdot)$ is convex;
   - (b) $\Phi$ is convex;
   - (c) $\Phi$ is weakly lower semicontinuous;
   - (d) $\Phi$ is sequentially weakly lower semicontinuous.
1. We have $\Phi(u_k)\to\Phi(u)$ for all sequences $u_k\rightharpoonup u$ in $L^p$ if and only if for almost every $x$ the function $F(x,\cdot)$ is affine.
:::

:::{prf:proof}
(1) The map $N_F\colon L^p\to L^1$ is continuous by {prf:ref}`thm-superposition-continuity` with $q=1$, so $\Phi$ is continuous. It is clear that (a) implies (b) and that (c) implies (d). A convex functional that is continuous for the norm is weakly lower semicontinuous ({prf:ref}`thm-convex-weakly-lsc`), so (b) implies (c). Let (d) hold.

*Step 1.* Let $E$ be a set with $0<\mu(E)<\infty$. We construct measurable functions $r_1,r_2,\dots$ with $|r_k|=1_E$ such that $\int r_kg\,d\mu\to0$ for every $g\in L^1$. By {prf:ref}`cor-atomless-partitions` we can divide $E$ into two sets of measure $\frac12\mu(E)$, each of these into two sets of measure $\frac14\mu(E)$, and so on. Let $r_k$ be $1$ on one of the two halves of every set
of the step $k-1$, let it be $-1$ on the other half, and let $r_k=0$ outside $E$. If $j<k$, then $r_j$ is constant on every set of the step $k-1$, and the integral of $r_k$ over this set is $0$. So $\int r_jr_k\,d\mu=0$, and the functions $\mu(E)^{-1/2}r_k$ are orthonormal in $L^2$. By Bessel's inequality ({prf:ref}`thm-orthonormal-sets`(1)) $\int r_kg\,d\mu\to0$ for every $g\in L^2$. For $g\in L^1$ and
$m\in\mathbb{N}$ the function $g_m=g1_{E\cap\{|g|\leq m\}}$ belongs to $L^2$, and $\bigl|\int r_k(g-g_m)\,d\mu\bigr|\leq\int_{\{|g|>m\}}|g|\,d\mu$. The last integral tends to $0$ for $m\to\infty$, and the claim follows.

*Step 2.* Let $s,t\in\mathbb{Q}$, and let $u_k=\bigl(\frac{s+t}2+\frac{s-t}2r_k\bigr)1_E$. This function has the values $s$ and $t$ on $E$. The functions in the dual $L^{p'}$ of $L^p$, or $L^\infty$ if $p=1$ ({prf:ref}`thm-lp-duals`), are integrable on $E$. So $u_k\rightharpoonup\frac{s+t}21_E$ in $L^p$ by Step 1. Moreover

$$
\begin{aligned}
\int_EF(x,u_k)\,d\mu&=\int_E\Bigl(\frac{1+r_k}2F(x,s)+\frac{1-r_k}2F(x,t)\Bigr)\,d\mu\\
&\longrightarrow\int_E\frac{F(x,s)+F(x,t)}2\,d\mu ,
\end{aligned}
$$

again by Step 1, because $F(\cdot,s)$ and $F(\cdot,t)$ are integrable on $E$. Outside $E$ all these functions are $0$. So (d) gives

$$
\int_EF\bigl(x,\tfrac{s+t}2\bigr)\,d\mu\leq\int_E\frac{F(x,s)+F(x,t)}2\,d\mu .
$$

This holds for all sets $E$ of finite measure, and $\mathbb{Q}$ is countable. Hence for almost every $x$ we have $F(x,\frac{s+t}2)\leq\frac12F(x,s)+\frac12F(x,t)$ for all $s,t\in\mathbb{Q}$, and by continuity for all $s,t\in\mathbb{R}$.

*Step 3.* A continuous function $\varphi$ on $\mathbb{R}$ with $\varphi(\frac{s+t}2)\leq\frac12\varphi(s)+\frac12\varphi(t)$ for all $s,t$ is convex. Otherwise there are $s<t$ and an affine function $\ell$ with $\ell(s)=\varphi(s)$ and $\ell(t)=\varphi(t)$ such that $\varphi-\ell$ has a positive maximum $m$ on $[s,t]$. Let $c$ be the smallest point of $[s,t]$ with $\varphi(c)-\ell(c)=m$. Then $s<c<t$, and for small $h>0$ the
mean of the values of $\varphi-\ell$ at $c-h$ and $c+h$ is less than $m$, a contradiction. This proves (a).

(2) If $\Phi(u_k)\to\Phi(u)$ for all sequences $u_k\rightharpoonup u$, then (1) applies to $F$ and to $-F$. So $F(x,\cdot)$ and $-F(x,\cdot)$ are convex for almost every $x$, that is, $F(x,\cdot)$ is affine. Conversely, let $F(x,s)=\alpha(x)+\beta(x)s$ for almost every $x$. Then $\alpha=F(\cdot,0)\in L^1$ and

$$
|\beta(x)|\,|s|=|F(x,s)-F(x,0)|\leq2a(x)+b\,|s|^p\qquad\text{for all }s\in\mathbb{R}.
$$

If $p=1$, then we divide by $|s|$, let $|s|\to\infty$, and get $|\beta|\leq b$. If $p>1$ and $a(x)>0$, we put $s=a(x)^{1/p}$ and get $|\beta(x)|\leq(2+b)\,a(x)^{1/p'}$. If $p>1$ and $a(x)=0$, we divide by $|s|$, let $s\to0$, and get $\beta(x)=0$. So $\beta$ belongs to $L^{p'}$, or to $L^\infty$ if $p=1$. Hence $\Phi(u)=\int\alpha\,d\mu+\int\beta u\,d\mu$ is sequentially
continuous for the weak convergence.
:::

(sec-spo-sobolev-functionals)=
## Functionals on Sobolev spaces

On the space $H^1_0(\Omega)$ of a bounded open set $\Omega\subseteq\mathbb{R}^n$ ({prf:ref}`def-sobolev-zero-boundary`) functionals that are far from convex can be weakly continuous, because the inclusion into $L^p(\Omega)$ is compact for small $p$. The bound for $p$ is the critical exponent $2^*$ of {prf:ref}`def-sobolev-conjugate-exponent`.

:::{prf:theorem} Subcritical growth
:label: thm-integral-functionals-subcritical

Let $\Omega\subseteq\mathbb{R}^n$ be a non-empty bounded open set. Let $2^*=\frac{2n}{n-2}$ if $n\geq3$, and $2^*=\infty$ if $n\leq2$. Let $1<p<2^*$, and let $f$ be a Carathéodory function on $\Omega\times\mathbb{R}$ with $|f(x,s)|\leq a(x)+b\,|s|^{p-1}$ for almost every $x\in\Omega$ and all $s\in\mathbb{R}$, where $a\in L^{p'}(\Omega)$ and $b\geq0$. Let $F(x,s)=\int_0^sf(x,t)\,dt$, and let $\Phi(u)=\int_\Omega F(x,u)\,dx$ for $u\in H^1_0(\Omega)$.

1. The functional $\Phi$ is defined and continuously differentiable on $H^1_0(\Omega)$, and $D\Phi(u)v=\int_\Omega f(x,u)\,v\,dx$.
1. If $u_k\rightharpoonup u$ in $H^1_0(\Omega)$, then $\Phi(u_k)\to\Phi(u)$, and $D\Phi(u_k)\to D\Phi(u)$ in the norm of $H^{-1}(\Omega)$.
1. The map $D\Phi\colon H^1_0(\Omega)\to H^{-1}(\Omega)$ maps bounded sets to relatively compact sets.
:::

:::{prf:proof}
The inclusion $\iota\colon H^1_0(\Omega)\to L^p(\Omega)$ is a compact operator: for $n\geq2$ this is {prf:ref}`thm-sobolev-compact-embeddings`, and for $n=1$ every bounded sequence in $H^1_0(\Omega)$ has a uniformly convergent subsequence ({prf:ref}`cor-morrey-compact-embedding`).

(1) Let $\Phi_p$ be the functional $u\mapsto\int_\Omega F(x,u)\,dx$ on $L^p(\Omega)$. By {prf:ref}`thm-integral-functionals-lp`(1) it is continuously differentiable. Since $\Phi=\Phi_p\circ\iota$, the claim follows from the chain rule ({prf:ref}`thm-chain-rule-normed`).

(2) Let $u_k\rightharpoonup u$ in $H^1_0(\Omega)$. The sequence is bounded ({prf:ref}`prop-weak-convergence`), so every subsequence has a subsequence that converges in $L^p(\Omega)$. The limit is $u$, because $u_k\rightharpoonup u$ also holds in $L^p(\Omega)$. So $u_k\to u$ in $L^p(\Omega)$. Hence $\Phi(u_k)=\Phi_p(u_k)\to\Phi(u)$, and
$\|D\Phi(u_k)-D\Phi(u)\|\leq\|\iota\|\,\|N_f(u_k)-N_f(u)\|_{p'}$ by Hölder's inequality. The right-hand side tends to $0$ by {prf:ref}`thm-superposition-continuity` with $q=p'$, since $\frac p{p'}=p-1$.

(3) A bounded sequence in the Hilbert space $H^1_0(\Omega)$ has a weakly convergent subsequence ({prf:ref}`thm-eberlein-smulian`), and $D\Phi$ maps it to a convergent sequence by (2).
:::

:::{prf:corollary} Energy functional of a semilinear equation
:label: cor-energy-functional-semilinear

Let $\Omega\subseteq\mathbb{R}^n$ be a non-empty bounded open set, let $p$, $f$, and $F$ be as in {prf:ref}`thm-integral-functionals-subcritical`, and let

$$
J(u)=\frac12\int_\Omega|\nabla u|^2\,dx-\int_\Omega F(x,u)\,dx\qquad\text{for }u\in H^1_0(\Omega).
$$

1. The functional $J$ is continuously differentiable, and $DJ(u)v=\int_\Omega\nabla u\cdot\nabla v\,dx-\int_\Omega f(x,u)\,v\,dx$. So $DJ(u)=0$ if and only if $u$ is a weak solution of the Dirichlet problem
   $$
   -\Delta u=f(x,u)\ \text{ in }\Omega,\qquad u=0\ \text{ on }\partial\Omega .
   $$
1. The functional $J$ is sequentially weakly lower semicontinuous.
1. Let $\lambda_1$ be the first Dirichlet eigenvalue of $-\Delta$ on $\Omega$, and suppose that there are $\lambda<\lambda_1$ and $c\in L^1(\Omega)$ with $F(x,s)\leq c(x)+\frac\lambda2s^2$ for almost every $x$ and all $s$. Then $J$ is coercive and has a minimiser, and the Dirichlet problem in (1) has a weak solution.
:::

:::{prf:proof}
(1) The functional $u\mapsto\frac12\int_\Omega|\nabla u|^2\,dx$ is a bounded quadratic form, and its derivative at $u$ is $v\mapsto\int_\Omega\nabla u\cdot\nabla v\,dx$. So the formula follows from {prf:ref}`thm-integral-functionals-subcritical`(1). The functional $\ell(v)=\int_\Omega f(x,u)v\,dx$ belongs to $H^{-1}(\Omega)$, and $DJ(u)=0$ means that $u$ is a weak solution of
$-\Delta u=\ell$ in the sense of {prf:ref}`def-weak-solution-dirichlet`.

(2) The first term of $J$ is weakly lower semicontinuous ({prf:ref}`cor-norm-weakly-lsc`), and the second one is sequentially weakly continuous by {prf:ref}`thm-integral-functionals-subcritical`(2).

(3) We have $\|u\|_2^2\leq\lambda_1^{-1}\|\nabla u\|_2^2$ for $u\in H^1_0(\Omega)$ ({prf:ref}`cor-poincare-optimal-constant`). So with $\theta=1-\max(\lambda,0)/\lambda_1>0$

$$
J(u)\geq\frac12\|\nabla u\|_2^2-\frac\lambda2\|u\|_2^2-\|c\|_1\geq\frac\theta2\|\nabla u\|_2^2-\|c\|_1 .
$$

By the same inequality $\|\nabla u\|_2$ is a norm on $H^1_0(\Omega)$ that is equivalent to the given one. So $J$ is coercive ({prf:ref}`prop-coercive-criteria`), and by (2) it has a minimiser $u$ ({prf:ref}`thm-minimising-sequences`(1)). Then $DJ(u)=0$ by {prf:ref}`prop-frechet-derivative-basic`(4), and (1) applies.
:::

For example, let $n\leq3$ and $h\in L^{4/3}(\Omega)$. The equation $-\Delta u=h-u^3$ has a weak solution in $H^1_0(\Omega)$: here $p=4<2^*$, and $F(x,s)=h(x)s-\frac14s^4\leq\frac34|h(x)|^{4/3}$, so that (3) applies with $\lambda=0$.

:::{prf:example} The critical exponent
:label: ex-critical-growth-functional

Let $\Omega\subseteq\mathbb{R}^n$ be a non-empty bounded open set, where $n\geq3$, let $p=2^*=\frac{2n}{n-2}$, and let $f(x,s)=|s|^{p-2}s$. The inclusion of $H^1_0(\Omega)$ in $L^p(\Omega)$ is bounded ({prf:ref}`cor-sobolev-embeddings`(2)). So the functional $\Phi(u)=\frac1p\int_\Omega|u|^p\,dx$ on $H^1_0(\Omega)$ is still continuously differentiable, with $D\Phi(u)v=\int_\Omega|u|^{p-2}uv\,dx$, by the proof of
{prf:ref}`thm-integral-functionals-subcritical`(1). But (2) and (3) of that theorem fail.

Let $x_0\in\Omega$, and let $\varphi\neq0$ be a function in $C_c^\infty(\mathbb{R}^n)$ that vanishes outside the unit ball. For large $k$ the functions $u_k(x)=k^{(n-2)/2}\varphi(k(x-x_0))$ belong to $H^1_0(\Omega)$. The substitution $y=k(x-x_0)$ gives

$$
\begin{aligned}
\|\nabla u_k\|_2&=\|\nabla\varphi\|_2,&\|u_k\|_p&=\|\varphi\|_p,\\
\|u_k\|_2&=\tfrac1k\|\varphi\|_2,&\int_\Omega|u_k|^{p-1}\,dx&=k^{-(n-2)/2}\int|\varphi|^{p-1}\,dy .
\end{aligned}
$$

So $u_k\to0$ in $L^2(\Omega)$ and $(\nabla u_k)$ is bounded in $L^2$. Hence $u_k\rightharpoonup0$ in $H^1_0(\Omega)$ ({prf:ref}`prop-sobolev-weak-limits`(2)), while $\Phi(u_k)=\frac1p\|\varphi\|_p^p$ does not tend to $\Phi(0)=0$. Suppose that a subsequence of $(D\Phi(u_k))$ converges to $\ell$ in $H^{-1}(\Omega)$. For $v\in C_c^\infty(\Omega)$ we have
$|D\Phi(u_k)v|\leq\sup|v|\int_\Omega|u_k|^{p-1}\,dx\to0$, so $\ell=0$. But then $D\Phi(u_k)u_k\to0$ along the subsequence, because $(u_k)$ is bounded in $H^1_0(\Omega)$, and this contradicts $D\Phi(u_k)u_k=\|\varphi\|_p^p$.
:::

% history

Superposition operators are also called Nemytskii operators, for example by Ambrosetti and Arcoya
(Section 1.2.2 of {cite}`AmbrosettiArcoya2011`). Ekeland (p. 337 of {cite}`Ekeland1974`) quotes
the continuity theorem from a book of Krasnoselskii on topological methods for non-linear integral
equations. Ambrosetti and Arcoya state the theorems on continuity and differentiability for bounded domains, and also that a superposition operator from $L^p$ to
$L^q$ is always continuous and that differentiability on $L^2$ forces affine functions. Väth
{cite:p}`Vath2006` sketches a proof of the automatic continuity for ideal spaces, a class of
spaces of measurable functions that contains the Lebesgue spaces. Marcus and Mizel
{cite:p}`MarcusMizel1979` proved that for every Borel function $g$ such that $u\mapsto g\circ u$
maps the Sobolev space $W^{1,p}(\Omega)$ into itself, this map is continuous.

Barbu {cite:p}`Barbu2010` treats functionals $\int g(x,u)\,dx$ whose integrands are convex and may
have the value $\infty$, and determines their subdifferentials. Semilinear elliptic equations are
studied by means of the energy functional in the books of Ambrosetti and Arcoya and of Quittner
and Souplet {cite:p}`QuittnerSouplet2019`.

No source was read for {prf:ref}`thm-superposition-growth-necessary`, for
{prf:ref}`thm-integral-functionals-lp`, for the necessity of convexity in
{prf:ref}`thm-integral-functionals-convexity`, and for {prf:ref}`ex-superposition-atoms`,
{prf:ref}`ex-superposition-sine`, and {prf:ref}`ex-critical-growth-functional`. Their proofs were
written for this page, and so was the proof of {prf:ref}`cor-energy-functional-semilinear`.

% formalisation-note

Tau Ceti, by the Tau Ceti contributors, proves that $x\mapsto f(x,u(x))$ is measurable for a Carathéodory function $f$, in `TauCeti/MeasureTheory/Function/StronglyMeasurable/Caratheodory.lean`. That such a function is measurable in both variables together is proved in Mathlib, in
`Mathlib/MeasureTheory/Function/StronglyMeasurable/Basic.lean`. For a compact space $K$ Tau Ceti shows in the folder `TauCeti/Analysis/Calculus/ContinuousMap` that superposition operators on $C(K)$ are continuous, continuously
differentiable, and of class $C^k$ if $f$ does not depend on $x$. The composition of functions in $W^{1,p}(\Omega)$ and $W^{1,p}_0(\Omega)$ with a continuously differentiable function with bounded derivative is in `TauCeti/Analysis/Sobolev/W1p`. Mathlib has the special case of a Lipschitz function $f$ of $s$ alone, with $f(0)=0$, which gives a Lipschitz map of $L^p$ into itself.
For functionals on $L^p$, Tau Ceti has the derivative of $\int|u|^p\,d\mu$ in a given direction, in `TauCeti/MeasureTheory/Integral/AbsRpow.lean`, and the weak lower semicontinuity of $\int F(u)\,d\mu$ for a convex function $F\geq0$, in `TauCeti/MeasureTheory/Function/Lp/Integral/Functional.lean`. It also proves
that the inclusion of $W^{1,p}_0(\Omega)$ in the space $L^q(\Omega)$ with the critical exponent $q$ is not compact, in `TauCeti/Analysis/Sobolev/Wkp/Concentration.lean`.

The theorems on superposition operators from $L^p$ to $L^q$ with a growth condition, their derivatives, the necessity of convexity, and the functionals $\int F(x,u)\,dx$ on $H^1_0(\Omega)$ were not found in Mathlib or in Tau Ceti.
