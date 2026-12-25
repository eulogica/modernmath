(sec-continuity-functional-calculus)=
# Continuity of the functional calculus

For a fixed continuous function $f$, the element $f(a)$ depends continuously on the normal element $a$, as long as the spectra stay in a
compact set on which $f$ is continuous. This also holds if the function varies. A function that is defined by an integral with respect to
a parameter can be applied to a normal element under the integral sign. Together with the order this is used to pass from inequalities for
simple functions to inequalities for their integrals.

This page contains the following statements.

* {prf:ref}`thm-functional-calculus-jointly-continuous`: joint continuity in the function and the element.
* {prf:ref}`cor-functional-calculus-continuous-sets`: functions on open or closed sets.
* {prf:ref}`cor-functional-calculus-parameters`: functions and elements that depend on a parameter.
* {prf:ref}`prop-functional-calculus-integrals`: integrals of functions of an element.
* {prf:ref}`prop-integrals-order`: integrals and the order.

Throughout, $A$ is a C*-algebra with unit ({prf:ref}`def-cstar-algebra`), and $f(a)$ is the element of
{prf:ref}`cor-functional-calculus`. For a set $S\subseteq\mathbb{C}$ let $N_S(A)$ be the set of the normal elements $a\in A$ with
$\sigma(a)\subseteq S$, with the topology of the norm. If an algebra has no unit, the results can be applied in its unitisation, by
{prf:ref}`thm-functional-calculus-without-unit`.

:::{prf:theorem} Joint continuity
:label: thm-functional-calculus-jointly-continuous

Let $K\subseteq\mathbb{C}$ be compact.

1. The set $N_K(A)$ is closed in $A$.
1. The map $C(K)\times N_K(A)\to A$, $(f,a)\mapsto f(a)$, is continuous. So if $f_n\to f$ uniformly on $K$ and $a_n\to a$ in $N_K(A)$,
   then $f_n(a_n)\to f(a)$.
1. For every $f\in C(K)$ the map $a\mapsto f(a)$ is uniformly continuous on $N_K(A)$.
:::

:::{prf:proof}
(1) The normal elements form a closed set. Let $a\in A$ be the limit of a sequence $(a_n)$ in $N_K(A)$, and let $\lambda\notin K$. Let
$d>0$ be the distance from $\lambda$ to $K$. By {prf:ref}`prop-functional-calculus-rules`, $\lambda-a_n$ is invertible, and the
norm of its inverse is at most $1/d$. For large $n$ we have $\|a_n-a\|<d$. Then

$$
\lambda-a=(\lambda-a_n)\bigl(1+(\lambda-a_n)^{-1}(a_n-a)\bigr)
$$

is invertible by {prf:ref}`thm-spectrum-compact`. So $\sigma(a)\subseteq K$.

(3) Let $r$ be the maximum of $|\lambda|$ for $\lambda\in K$. By {prf:ref}`prop-normal-norm`, $\|a\|\leq r$ for all $a\in N_K(A)$.
On the ball of radius $r$ in $A$ the maps $a\mapsto a^j(a^*)^k$ are uniformly continuous. Let $f\in C(K)$ and $\varepsilon>0$. By
{prf:ref}`thm-stone-weierstrass-complex` there is a polynomial $p$ in $\lambda$ and $\bar\lambda$ with $|f-p|\leq\varepsilon$ on $K$.
For $a,b\in N_K(A)$ we get

$$
\|f(a)-f(b)\|\leq\|f(a)-p(a)\|+\|p(a)-p(b)\|+\|p(b)-f(b)\|\leq2\varepsilon+\|p(a)-p(b)\|,
$$

and the last term is less than $\varepsilon$ if $\|a-b\|$ is small enough.

(2) For $f,g\in C(K)$ and $a,b\in N_K(A)$ we have $\|g(b)-f(a)\|\leq\|g(b)-f(b)\|+\|f(b)-f(a)\|$. The first term is at most the maximum of
$|g-f|$ on $K$, and the second one is small if $b$ is close to $a$, by (3).
:::

:::{prf:corollary} Functions on open or closed sets
:label: cor-functional-calculus-continuous-sets

Let $S\subseteq\mathbb{C}$ be open or closed, and let $f\colon S\to\mathbb{C}$ be continuous. Then $a\mapsto f(a)$ is continuous on
$N_S(A)$. If $S$ is open, then $N_S(A)$ is open in the set of all normal elements of $A$. In particular, a continuous function on
$\mathbb{R}$ defines a continuous map on $A_{\mathrm{sa}}$, and a continuous function on $[0,\infty)$ defines a continuous map on $A_+$.
:::

:::{prf:proof}
Let $a\in N_S(A)$. If $S$ is closed, let $K$ be the set of all $\lambda\in S$ with $|\lambda|\leq\|a\|+1$. This set is compact, and it
contains $\sigma(b)$ for all $b\in N_S(A)$ with $\|b-a\|\leq1$ ({prf:ref}`thm-spectrum-compact`). If $S$ is open, there are an open set
$U$ and a compact set $K$ with $\sigma(a)\subseteq U\subseteq K\subseteq S$. By {prf:ref}`thm-spectrum-semicontinuous` there is
$\delta>0$ with $\sigma(b)\subseteq U$ for all $b\in A$ with $\|b-a\|<\delta$. So $N_S(A)$ is open in the set of the normal elements. In
both cases $f$ is continuous on $K$, and {prf:ref}`thm-functional-calculus-jointly-continuous` shows that $b\mapsto f(b)$ is continuous
at $a$. The last claim follows with $S=\mathbb{R}$ and $S=[0,\infty)$, because the spectrum of a self-adjoint element is real
({prf:ref}`thm-special-spectrum`).
:::

:::{prf:corollary} Functions with a parameter
:label: cor-functional-calculus-parameters

Let $X$ be a topological space, let $K\subseteq\mathbb{C}$ be compact, and let $F\colon X\times K\to\mathbb{C}$ and $a\colon X\to N_K(A)$
be continuous. For $x\in X$ let $F_x(\lambda)=F(x,\lambda)$. Then the map $x\mapsto F_x(a(x))$ is continuous.
:::

:::{prf:proof}
Let $x_0\in X$ and $\varepsilon>0$. Every $\lambda\in K$ has an open neighbourhood $V_\lambda$ in $K$ such that
$|F(x,\mu)-F(x_0,\lambda)|<\varepsilon$ for all $\mu\in V_\lambda$ and all $x$ in a neighbourhood $U_\lambda$ of $x_0$. Finitely many of
the sets $V_\lambda$ cover $K$, and for $x$ in the intersection of the corresponding sets $U_\lambda$ we have
$|F(x,\mu)-F(x_0,\mu)|<2\varepsilon$ for all $\mu\in K$. So $x\mapsto F_x$ is a continuous map $X\to C(K)$, and the claim follows from
{prf:ref}`thm-functional-calculus-jointly-continuous`.
:::

:::{prf:proposition} Integrals of functions of an element
:label: prop-functional-calculus-integrals

Let $(X,\mu)$ be a measure space, let $K\subseteq\mathbb{C}$ be compact, and let $F\colon X\times K\to\mathbb{C}$ be a function with the
following properties: the function $x\mapsto F(x,\lambda)$ is measurable for all $\lambda\in K$, the function $F_x(\lambda)=F(x,\lambda)$
is continuous on $K$ for all $x\in X$, and there is an integrable function $h$ on $X$ with $|F(x,\lambda)|\leq h(x)$ for all $x$ and
$\lambda$. Let

$$
f(\lambda)=\int_XF(x,\lambda)\,d\mu(x)\quad(\lambda\in K).
$$

Then $f$ is continuous. Let $a\in N_K(A)$. For every bounded linear functional $\varphi$ on $A$ the function $x\mapsto\varphi(F_x(a))$ is
integrable, and

$$
\varphi(f(a))=\int_X\varphi(F_x(a))\,d\mu(x).
$$

Moreover, $\|f(a)\|\leq\int_X\|F_x(a)\|\,d\mu(x)$.
:::

:::{prf:proof}
The function $f$ is continuous by the theorem on dominated convergence. The map $g\mapsto\varphi(g(a))$ is a bounded linear functional on
$C(\sigma(a))$. By {prf:ref}`thm-riesz-representation` there is a complex Borel measure $\nu$ on $\sigma(a)$ with
$\varphi(g(a))=\int g\,d\nu$ for all $g\in C(\sigma(a))$. The function $F$ is measurable on $X\times\sigma(a)$, because it is measurable
in $x$, continuous in $\lambda$, and $\sigma(a)$ is a separable metric space. It vanishes outside $\{h>0\}\times\sigma(a)$, and $\mu$ is
$\sigma$-finite on $\{h>0\}$. So we can apply the theorem of Fubini to $\mu$ and $\nu$, and

$$
\varphi(f(a))=\int f\,d\nu=\int_X\int F(x,\lambda)\,d\nu(\lambda)\,d\mu(x)=\int_X\varphi(F_x(a))\,d\mu(x).
$$

By {prf:ref}`prop-functional-calculus-rules`, $\|F_x(a)\|$ is the supremum of $|F(x,\lambda)|$ for $\lambda$ in a countable dense
subset of $\sigma(a)$. So it is a measurable function of $x$. If $\|\varphi\|\leq1$, the formula gives
$|\varphi(f(a))|\leq\int\|F_x(a)\|\,d\mu(x)$. By {prf:ref}`cor-norming-functionals` we can choose $\varphi$ with $\|\varphi\|\leq1$
and $|\varphi(f(a))|=\|f(a)\|$.
:::

Since the bounded linear functionals separate the points of $A$, the element $f(a)$ is determined by this formula. We write
$f(a)=\int_XF_x(a)\,d\mu(x)$.

:::{prf:proposition} Integrals and the order
:label: prop-integrals-order

Let $(X,\mu)$, $K$, $F$, and $f$ be as in {prf:ref}`prop-functional-calculus-integrals`, with $K\subseteq\mathbb{R}$ and $F$
real-valued. Let $a_1,\dots,a_n\in A$ be self-adjoint elements with spectra in $K$, and let $c_1,\dots,c_n$ be real numbers such that
$\sum_jc_jF_x(a_j)\geq0$ for almost all $x\in X$. Then $\sum_jc_jf(a_j)\geq0$.
:::

:::{prf:proof}
By {prf:ref}`thm-gelfand-naimark` we may assume that $A$ is a C*-algebra of operators on a Hilbert space $H$. Let $c=\sum_jc_jf(a_j)$,
and let $\xi\in H$. We apply {prf:ref}`prop-functional-calculus-integrals` to the functional $\varphi(y)=\langle y\xi,\xi\rangle$
and get

$$
\langle c\xi,\xi\rangle=\int_X\Bigl\langle\sum_jc_jF_x(a_j)\xi,\xi\Bigr\rangle\,d\mu(x)\geq0,
$$

because a positive element $y=d^2$ with $d=y^{1/2}$ satisfies $\langle y\xi,\xi\rangle=\|d\xi\|^2$. Now $c$ is self-adjoint. Let
$c=c_+-c_-$ as in {prf:ref}`cor-positive-decomposition`. Then $c_-cc_-=-c_-^3$, and $c_-^3$ is positive by
{prf:ref}`cor-functional-calculus`. Let $d$ be its positive square root. For $\eta\in H$ we have

$$
0\leq\langle cc_-\eta,c_-\eta\rangle=-\langle c_-^3\eta,\eta\rangle=-\|d\eta\|^2.
$$

So $d=0$, hence $c_-^3=0$ and $c_-=0$. This shows $c=c_+\geq0$.
:::

For example, if $F_x(a)\leq F_x(b)$ for almost all $x$, then $f(a)\leq f(b)$.

% history

The continuity of the functional calculus for a convergent sequence of functions and a convergent sequence of normal elements is in the
book of Blackadar, with the proof by approximation with polynomials that is used here (II.2.3.3 of {cite}`Blackadar2006`). Kaplansky used the
same approximation for another topology in 1951. He proved that a continuous function $f$ on the unit disc defines a strongly continuous
map $(a,a^*)\mapsto f(a)$ on the normal operators in the unit ball, and he applied this in the proof of his density theorem
(Lemma 2 of {cite}`Kaplansky1951`).

% formalisation-note

In Mathlib, the continuity is in `Mathlib/Analysis/CStarAlgebra/ContinuousFunctionalCalculus/Continuity.lean` by Jireh Loreaux, and
the integrals are in `Mathlib/Analysis/CStarAlgebra/ContinuousFunctionalCalculus/Integral.lean` by Frédéric Dupuis and Anatole
Dedecker. Mathlib uses the Bochner integral of functions with values in $A$. A bounded linear functional can be taken under this integral,
so the results there imply the formula of {prf:ref}`prop-functional-calculus-integrals` for a function $F$ that is continuous in
both variables.
