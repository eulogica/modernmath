(sec-gradients-of-lipschitz-functions)=
# Gradients of Lipschitz functions and Stepanov's theorem

By Rademacher's theorem ([](#sec-rademacher-theorem)) a locally Lipschitz function on an open subset of $\mathbb{R}^n$ has a gradient at
almost every point. This page contains three consequences and extensions of the theorem. Two locally Lipschitz functions can be integrated
by parts if their product vanishes outside a compact set. The difference quotients of a Lipschitz function that vanishes outside a compact
set converge to its directional derivatives not only at almost every point but also in $L^p$. And a map need not be Lipschitz in order to be
differentiable almost everywhere: it is enough that near almost every point $x$ its difference quotients with respect to $x$ are bounded.

The main results are the convergence of the difference quotients ({prf:ref}`cor-lipschitz-difference-quotients`) and Stepanov's theorem
({prf:ref}`thm-stepanov`). The page also contains the product rule and the integration by parts for locally Lipschitz functions
({prf:ref}`prop-products-of-lipschitz-functions`).

**Conventions.** On this page $n\geq1$ is an integer, $\lambda_n$ is Lebesgue measure on the Borel sets of $\mathbb{R}^n$, and $\int
f(x)\,dx$ is the integral with respect to it. We write $x\cdot y$ for the inner product and $|x|$ for the Euclidean norm on $\mathbb{R}^n$
and on $\mathbb{R}^m$, and $e_1,\dots,e_n$ for the standard basis of $\mathbb{R}^n$. Statements about almost every point of $\mathbb{R}^n$
refer to $\lambda_n$. The distance of a point $x$ to a nonempty subset $A$ is $\operatorname{dist}(x,A)$. Differentiable maps and their
derivatives $Df(x)$ are those of {prf:ref}`def-differentiability-normed-spaces`. If $f$ is a real function on an open subset of
$\mathbb{R}^n$ that is differentiable at $x$, then its *gradient* $\nabla f(x)$ is the vector in $\mathbb{R}^n$ with $Df(x)h=h\cdot\nabla
f(x)$ for all $h\in\mathbb{R}^n$, and $\partial_if(x)=e_i\cdot\nabla f(x)$. A function that is defined almost everywhere is called
measurable, or integrable, if it is equal almost everywhere to a function with this property.

(sec-products-of-lipschitz-functions)=
## Products and integration by parts

The gradient of a locally Lipschitz function is also its weak gradient ({prf:ref}`thm-pointwise-and-weak-gradient`). This is integration by
parts against a test function. In the following proposition the second function need not be smooth either.

:::{prf:proposition} Products of locally Lipschitz functions
:label: prop-products-of-lipschitz-functions

Let $n\geq1$, let $U\subseteq\mathbb{R}^n$ be open and not empty, and let $f,g\colon U\to\mathbb{R}$ be locally Lipschitz. Let $D_f$ and
$D_g$ be the sets of the points at which $f$, and $g$, is differentiable.

1. The function $fg$ is locally Lipschitz and it is differentiable at every point of $D_f\cap D_g$, with $\nabla(fg)=f\,\nabla g+g\,\nabla
   f$ there. So this equation holds almost everywhere in $U$.
1. Suppose that there is a compact set $C\subseteq U$ such that $f(x)g(x)=0$ for all $x\in U\setminus C$. Then for $1\leq i\leq n$ the
   functions $f\,\partial_ig$ and $g\,\partial_if$ vanish almost everywhere in $U\setminus C$, they are integrable on $U$, and

   $$
     \int_Uf\,\partial_ig\,dx=-\int_Ug\,\partial_if\,dx .
   $$
:::

:::{prf:proof}
(1) Every point of $U$ has a neighbourhood on which $f$ and $g$ are $L$-Lipschitz and bounded by $M$, for some $L$ and $M$. There
$|f(x)g(x)-f(y)g(y)|\leq|f(x)||g(x)-g(y)|+|g(y)||f(x)-f(y)|\leq2ML|x-y|$. The other claims are {prf:ref}`cor-product-rule` and
{prf:ref}`thm-rademacher`.

(2) We may assume that $C$ is not empty. Let $x\in D_f\cap D_g$ be a point of $U\setminus C$. If $f(x)\neq0$, then $f$ has no zero near $x$,
so $g=0$ near $x$, and $\nabla g(x)=0$. So $f(x)\nabla g(x)=0$ in all cases, and in the same way $g(x)\nabla f(x)=0$. Hence $f\,\partial_ig$
and $g\,\partial_if$ vanish almost everywhere in $U\setminus C$. By {prf:ref}`thm-rademacher` they are measurable, and they are bounded on
$C$, because finitely many open sets on which $f$ and $g$ are Lipschitz cover $C$. So they are integrable on $U$.

Let $F$ be the function on $\mathbb{R}^n$ that is equal to $fg$ on $U$ and to $0$ elsewhere. It vanishes on the open set
$\mathbb{R}^n\setminus C$, and it is locally Lipschitz on $U$ by (1). So it is locally Lipschitz on $\mathbb{R}^n$. Let $C_1$ be the compact
set of all $x\in\mathbb{R}^n$ with $\operatorname{dist}(x,C)\leq1$, and let $F$ be $L$-Lipschitz on $C_1$
({prf:ref}`prop-locally-lipschitz`(3)). For $0<|t|\leq1$ let $q_t(x)=\frac1t(F(x+te_i)-F(x))$. If $x$ or $x+te_i$ lies in $C$, then both
points lie in $C_1$, and $|q_t(x)|\leq L$. Otherwise $q_t(x)=0$. So $|q_t|\leq L\,1_{C_1}$. Since $F$ is continuous and vanishes outside
$C$, it is integrable, and $\int q_t\,dx=0$ by the invariance of $\lambda_n$ under translations
({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2)). For $t=\frac1j$ and $j\to\infty$ the functions $q_t$ converge almost everywhere to
$\partial_iF$, by {prf:ref}`thm-rademacher`. The dominated convergence theorem ({prf:ref}`thm-dominated-convergence`) gives
$\int\partial_iF\,dx=0$. Now $\partial_iF=0$ on $\mathbb{R}^n\setminus C$, and $\partial_iF=f\,\partial_ig+g\,\partial_if$ almost everywhere
in $U$ by (1). So $\int_U(f\,\partial_ig+g\,\partial_if)\,dx=0$.
:::

(sec-lipschitz-difference-quotients)=
## Difference quotients

For a function that vanishes outside a compact set the convergence of the difference quotients at almost every point implies their
convergence in $L^p$ for every $p<\infty$. For $p=2$ the limits of the integrals of the squared increments are the values of a quadratic
form. In the following corollary the elements of $\mathbb{R}^n$ are columns, and $h^{\mathsf T}$ is the transpose of $h$.

:::{prf:corollary} Difference quotients of Lipschitz functions
:label: cor-lipschitz-difference-quotients

Let $n\geq1$ and $1\leq p<\infty$, let $K\geq0$, and let $f\colon\mathbb{R}^n\to\mathbb{R}$ be a $K$-Lipschitz function that vanishes
outside a compact set $C$. The norm of $L^p(\lambda_n)$ is $\|\cdot\|_p$. By {prf:ref}`thm-rademacher` the gradient $\nabla f$ is defined
almost everywhere. It satisfies $|\nabla f|\leq K$, it vanishes outside $C$, and the following hold.

1. We have $\dfrac1{|h|}\,\big\|f(\cdot+h)-f-h\cdot\nabla f\big\|_p\to0$ as $h\to0$ in $\mathbb{R}^n\setminus\{0\}$.
1. Let $v\in\mathbb{R}^n$. For real numbers $\tau\neq0$ the functions $\frac1\tau(f(x+\tau v)-f(x))$ of $x$ are bounded in absolute value by
   $K|v|$. As $\tau\to0$, they converge to $v\cdot\nabla f(x)$ for almost every $x$, and they converge to $v\cdot\nabla f$ in
   $L^p(\lambda_n)$.
1. For every $h\in\mathbb{R}^n$ we have $\|f(\cdot+h)-f\|_p\leq\|h\cdot\nabla f\|_p$.
1. The matrix $G=\int\nabla f(x)\,\nabla f(x)^{\mathsf T}\,dx$ with the entries $\int\partial_if\,\partial_jf\,dx$ is symmetric and positive
   semidefinite. For every $h\in\mathbb{R}^n$

   $$
     \begin{gathered}
     \int|f(x+h)-f(x)|^2\,dx\leq h^{\mathsf T}Gh,\\
     \lim_{\tau\to0}\frac1{\tau^2}\int|f(x+\tau h)-f(x)|^2\,dx=h^{\mathsf T}Gh .
     \end{gathered}
   $$
:::

:::{prf:proof}
The bound $|\nabla f|\leq K$ and the measurability of $\nabla f$ are in {prf:ref}`thm-rademacher`, and $\nabla f=0$ on the open set
$\mathbb{R}^n\setminus C$, on which $f=0$. So $f$, the coordinates of $\nabla f$, and their products are bounded measurable functions that
vanish almost everywhere outside $C$, and all the integrals and norms in the corollary are finite. If $C$ is empty, then $f=0$ and all
claims are trivial. So let $C$ be not empty.

(1) For $h\neq0$ let $q_h(x)=\frac1{|h|}|f(x+h)-f(x)-h\cdot\nabla f(x)|$. This is defined for almost every $x$, and $q_h\leq2K$. Let $C_1$
be the compact set of all $x$ with $\operatorname{dist}(x,C)\leq1$. If $|h|\leq1$ and $x\notin C_1$, then neither $x$ nor $x+h$ lies in $C$,
so $q_h(x)=0$. Hence $q_h^p\leq(2K)^p1_{C_1}$ almost everywhere for $0<|h|\leq1$. If $f$ is differentiable at $x$, then $q_h(x)\to0$ as
$h\to0$, by the definition of the derivative. So for every sequence $(h_j)$ in $\mathbb{R}^n\setminus\{0\}$ with limit $0$ the dominated
convergence theorem ({prf:ref}`thm-dominated-convergence`) gives $\int q_{h_j}^p\,dx\to0$. This proves (1).

(2) For $v=0$ this is trivial. Let $v\neq0$. The bound is the Lipschitz condition. The difference of $\frac1\tau(f(x+\tau v)-f(x))$ and
$v\cdot\nabla f(x)$ has the absolute value $|v|\,q_{\tau v}(x)$. This tends to $0$ at every point $x$ at which $f$ is differentiable, and
its norm in $L^p(\lambda_n)$ tends to $0$ by (1).

(3) Let $m\geq1$. The function $f(\cdot+h)-f$ is the sum of the functions $f(\cdot+\frac{j+1}mh)-f(\cdot+\frac jmh)$ with $0\leq j<m$. All
of them have the same norm in $L^p(\lambda_n)$, because they are translates of the one with $j=0$ and $\lambda_n$ is invariant under
translations ({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2)). So by Minkowski's inequality ({prf:ref}`thm-lp-spaces`(2))
$\|f(\cdot+h)-f\|_p\leq m\,\|f(\cdot+\frac1mh)-f\|_p$. By (2) with $v=h$ and $\tau=\frac1m$ the right side tends to $\|h\cdot\nabla f\|_p$
as $m\to\infty$.

(4) The matrix $G$ is symmetric, and $h^{\mathsf T}Gh=\int(h\cdot\nabla f(x))^2\,dx=\|h\cdot\nabla f\|_2^2\geq0$ for $h\in\mathbb{R}^n$. So
the inequality is (3) for $p=2$. The limit follows from (2) for $p=2$ and $v=h$, since the norm of $L^2(\lambda_n)$ is continuous.
:::

The convergence in items (1) and (2) fails for the norm of $L^\infty(\lambda_n)$. Let $n=1$ and $f(x)=\max(0,1-|x|)$. For $0<h<1$ and
$-h<x<0$ we have $f'(x)=1$ and $\frac1h(f(x+h)-f(x))=-1-\frac{2x}h$. The difference of these two numbers is $-2-\frac{2x}h$, which is close
to $-2$ for $x$ near $0$. Compare {prf:ref}`thm-difference-quotient-bound`, where the convergence in $L^p$ is proved for functions that have
a weak derivative in $L^p$, by means of approximation with smooth functions.

(sec-stepanov-theorem)=
## Stepanov's theorem

Rademacher's theorem requires a Lipschitz condition for all pairs of points in some neighbourhood of a point. In Stepanov's theorem one of
the two points is fixed: it is the point at which the derivative is taken, and the constant may depend on it. Nothing else is assumed about
the map.

:::{prf:theorem} Stepanov's theorem
:label: thm-stepanov

Let $m,n\geq1$, let $W\subseteq\mathbb{R}^n$ be an open set, and let $f\colon W\to\mathbb{R}^m$ be an arbitrary map. Let $S(f)$ be the set
of the points $x\in W$ for which there are $M\geq0$ and $r>0$ with

$$
|f(y)-f(x)|\leq M\,|y-x|\qquad\text{for all }y\in W\text{ with }|y-x|<r .
$$

Then $f$ is differentiable at almost every point of $S(f)$. So $f$ is differentiable at almost every point of $W$ if and only if almost
every point of $W$ belongs to $S(f)$.
:::

:::{prf:proof}
If $f$ is differentiable at $x$, then $x\in S(f)$ ({prf:ref}`prop-frechet-derivative-basic`(2)). So the last claim follows from the first. A
map into $\mathbb{R}^m$ is differentiable at a point if and only if its coordinate functions are, and $S(f)$ is contained in the
corresponding set of every coordinate function. So we may assume that $m=1$.

Let $\mathcal{B}$ be the set of the open balls $B\subseteq W$ whose radius and whose centre's coordinates are rational and on which $f$ is
bounded. If $\mathcal{B}$ is empty, then $S(f)$ is empty, because $f$ is bounded near every point of $S(f)$. Otherwise $\mathcal{B}$ is
countable and infinite, since it contains with a ball all the concentric balls of smaller rational radius. Let $B_1,B_2,\dots$ be its
elements, each of them listed once. For $i\geq1$ and $y\in B_i$ let

$$
u_i(y)=\inf_{z\in B_i}\big(f(z)+i\,|y-z|\big),\qquad v_i(y)=\sup_{z\in B_i}\big(f(z)-i\,|y-z|\big).
$$

These are real numbers, since $f$ is bounded on $B_i$, and $u_i(y)\leq f(y)\leq v_i(y)$, as one sees with $z=y$. For $y,y'\in B_i$ and every
$z\in B_i$ we have $f(z)+i|y-z|\leq f(z)+i|y'-z|+i|y-y'|$. We take the infimum over $z$ and obtain $u_i(y)\leq u_i(y')+i|y-y'|$. So $u_i$ is
$i$-Lipschitz ({prf:ref}`prop-lipschitz-functions`(1)). The same holds for $v_i$, because $-v_i$ is formed from $-f$ as $u_i$ is formed from
$f$. By {prf:ref}`thm-rademacher` and {prf:ref}`prop-negligible-sets`(1) there is a null set $N$ such that for every $i$ both $u_i$ and
$v_i$ are differentiable at every point of $B_i\setminus N$.

Let $x\in S(f)\setminus N$. We show that $f$ is differentiable at $x$. Let $M\geq0$ and $r>0$ be as in the definition of $S(f)$, where we
choose $r$ so small that $B(x,r)\subseteq W$. Then $f$ is bounded on $B(x,r)$. So $\mathcal{B}$ contains infinitely many balls $B$ with
$x\in B\subseteq B(x,r)$, and one of them is $B_i$ with an index $i\geq M$. For $z\in B_i$ we have $f(z)+i|x-z|\geq f(x)-M|x-z|+i|x-z|\geq
f(x)$, so $u_i(x)\geq f(x)$, and hence $u_i(x)=f(x)$. In the same way $v_i(x)=f(x)$. The function $v_i-u_i$ on $B_i$ is nonnegative, and it
is $0$ at $x$. So it has a local minimum at $x$, and its derivative there is $0$ ({prf:ref}`prop-frechet-derivative-basic`(4)). Hence $u_i$
and $v_i$ have the same derivative $T$ at $x$. For $x+h\in B_i$

$$
u_i(x+h)-u_i(x)-Th\leq f(x+h)-f(x)-Th\leq v_i(x+h)-v_i(x)-Th .
$$

For every $\varepsilon>0$ the first and the last term have an absolute value of at most $\varepsilon|h|$ if $|h|$ is sufficiently small. So
$f$ is differentiable at $x$ with the derivative $T$.
:::

% history

Rademacher proved his theorem in 1919 for functions $f$ on a bounded plane domain for which the upper limit of the difference quotients
$|f(y)-f(x)|/|y-x|$ as $y\to x$ is finite at every point $x$, and is a summable function of $x$ (Satz I, p. 347 of {cite}`Rademacher1919`).
In 1923 Stepanoff showed that the summability is not needed: a continuous function on a measurable subset $E$ of the plane is totally
differentiable at almost every point of $E$ if and only if this upper limit is finite almost everywhere in $E$. He also remarks that the
proof applies to any number of variables (p. 318 of {cite}`Stepanoff1923`). The proof of Stepanov's theorem on this page, which encloses the
function between two Lipschitz functions, is due to Malý {cite:p}`Maly1999`, and it is taken from Heinonen's lectures (pp. 23–24 of
{cite}`Heinonen2005`).

% formalisation-note

Mathlib and Tau Ceti contain Rademacher's theorem (see [](#sec-rademacher-theorem)). The integration by parts for two locally Lipschitz
functions, the convergence of the difference quotients in $L^p$, and Stepanov's theorem were not found in this code.
