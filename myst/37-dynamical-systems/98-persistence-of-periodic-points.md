(sec-persistence-of-periodic-points)=
# Persistence of periodic points

A fixed point of a differentiable map persists if every map that is close to the given one, together with its first derivative, has exactly
one fixed point near it. For a continuously differentiable map of $\mathbb{R}^n$ this is so if $1$ is not an eigenvalue of the derivative at
the fixed point. The same holds for periodic points, which are the fixed points of the iterates of the map, if the derivative of the iterate
is taken instead. For example, the map $x\mapsto2x+x^2$ of the real line has the fixed point $0$, where the derivative is $2$, and for small
$t$ the map $x\mapsto2x+x^2+t$ has exactly one fixed point near $0$, which is close to $-t$. For $x\mapsto x+x^2$ the derivative at the
fixed point $0$ is $1$, and $x\mapsto x+x^2+t$ has two fixed points near $0$ for small $t<0$ and none for $t>0$.

This page contains, as its main results, the persistence of a nondegenerate fixed point of a map of a Banach space that is differentiable
near this point with a derivative that is continuous at it ({prf:ref}`thm-persistence-of-a-fixed-point`), with explicit bounds
({prf:ref}`lem-fixed-points-near-a-point`); the continuation of such a point in a family of maps
({prf:ref}`thm-continuation-of-fixed-points`); the theorem that in finite dimensions the number of the fixed points of a continuously
differentiable map in a compact set, and their number counted with signs, do not change under perturbations that are small together with
their first derivatives if these points are nondegenerate and lie in the interior of the set ({prf:ref}`thm-fixed-points-in-a-compact-set`);
the same for periodic points ({prf:ref}`thm-persistence-of-periodic-points`); the persistence of a single nondegenerate periodic orbit of a
map of a Banach space that is continuously differentiable near this orbit ({prf:ref}`thm-persistence-of-a-periodic-orbit`); and the theorem
that in finite dimensions a continuously differentiable map can be changed near one point of a periodic orbit of minimal period $k$, by an
arbitrarily small amount together with its first derivatives, so that the derivative of the $k$-th iterate at this point has no eigenvalue
of absolute value $1$ ({prf:ref}`thm-removing-eigenvalues-of-absolute-value-one`) and the orbit is nondegenerate for all multiples of its
period ({prf:ref}`cor-making-a-periodic-orbit-nondegenerate`).

It also contains the definitions of nondegenerate fixed points and their signs ({prf:ref}`def-nondegenerate-fixed-point`) and of maps that
are close together with their derivatives ({prf:ref}`def-maps-close-with-derivatives`); the isolation of nondegenerate fixed points
({prf:ref}`prop-nondegenerate-fixed-points-are-isolated`); nondegeneracy along a periodic orbit and for multiples of the period
({prf:ref}`prop-nondegenerate-periodic-orbits`); the signs of a fixed point for the iterates of the map, in terms of the real eigenvalues of
the derivative ({prf:ref}`prop-signs-of-fixed-points-of-iterates`); the theorems that perturbations that are small in this sense preserve
the nondegeneracy of all fixed points in a compact set ({prf:ref}`prop-nondegenerate-fixed-points-in-a-compact-set`) and of all periodic
points of a given period ({prf:ref}`thm-nondegeneracy-of-periodic-points-is-preserved`); the comparison of the iterates of close maps
({prf:ref}`lem-iterates-of-close-maps`); a condition under which no new periodic points arise ({prf:ref}`cor-no-new-periodic-points`); the
iterates of a map that is changed near one point of an orbit ({prf:ref}`lem-perturbation-near-one-point-of-an-orbit`); and examples
({prf:ref}`ex-persistence-of-periodic-points`).

**Conventions.** The letter $E$ denotes a real Banach space, $B(E)$ is the algebra of its bounded operators with the operator norm, and $1$
is the identity operator. An operator in $B(E)$ is *invertible* if it is bijective; its inverse is then bounded. For $x\in E$ and $r>0$ let
$B[x,r]$ be the closed ball with the centre $x$ and the radius $r$. A neighbourhood of a set $A\subseteq E$ is a set whose interior contains
$A$. Derivatives and the classes $C^n$ are those of [](#sec-frechet-derivative). A map $f\colon E\to E$ is *of class $C^1$ near a point $x$*
if its restriction to some open neighbourhood of $x$ is of class $C^1$. The iterates of $f$ are $f^0=\mathrm{id}$ and $f^{k+1}=f\circ f^k$,
and $\mathrm{Per}_k(f)$ is the set of the points $x$ with $f^k(x)=x$, which are called the points of period $k$
({prf:ref}`def-periodic-point`), so that $k$ need not be the minimal period. A map that is defined only on an open subset of $E$ can be
extended to $E$ by arbitrary values. So the statements that concern a map only near given points apply to it as well.

If $E$ has finite dimension, then all linear maps from $E$ to $E$ are bounded, the closed balls are compact
({prf:ref}`thm-finite-dimensional-norms` and {prf:ref}`thm-heine-borel`), and the determinant is a continuous function on $B(E)$, because it
is a polynomial in the entries of the matrix. The eigenvalues of $D\in B(E)$ are then the complex zeros of the characteristic polynomial of
$D$. The sign $\operatorname{sgn}(t)$ of a real number $t$ is $1$, $0$, or $-1$.

(sec-prs-nondegenerate)=
## Nondegenerate fixed points

The fixed points of $f$ are the zeros of the map $x\mapsto x-f(x)$, whose derivative at $x$ is $1-Df(x)$. If $f$ is of class $C^1$ near a
fixed point $x$ and this operator is invertible, then by the inverse function theorem ({prf:ref}`thm-inverse-function`) the equation
$y-f(y)=s$ has exactly one solution $y$ near $x$ for every small $s\in E$. This solution is a fixed point of the map $f+s$. So $x$ survives
if a small constant is added to $f$, and this is the reason for the following definition.

:::{prf:definition} Nondegenerate fixed points and periodic points
:label: def-nondegenerate-fixed-point

Let $E$ be a real Banach space and $f\colon E\to E$ a map.

1. A fixed point $x$ of $f$ is *nondegenerate* if $f$ is differentiable at $x$ and the operator $1-Df(x)$ is invertible. Otherwise it is
   *degenerate*.
1. Let $k\geq1$. A point $x\in\mathrm{Per}_k(f)$ is *nondegenerate as a point of period $k$* if it is a nondegenerate fixed point of $f^k$.
1. Let $E$ have finite dimension, and let $x$ be a nondegenerate fixed point of $f$. The *sign* of $x$ is the number

   $$
   \sigma_f(x)=\operatorname{sgn}\det(1-Df(x))\in\{1,-1\}.
   $$
:::

If $E$ has finite dimension and $f$ is differentiable at the fixed point $x$, then $x$ is nondegenerate if and only if $\det(1-Df(x))\neq0$,
and this means that $1$ is not an eigenvalue of $Df(x)$ ({prf:ref}`prop-determinant-endomorphism`(3)). In infinite dimensions the operator
$1-Df(x)$ can be injective without being invertible, and then the conclusions below can fail
({prf:ref}`ex-persistence-of-periodic-points`(3)).

:::{prf:proposition} Nondegenerate fixed points are isolated
:label: prop-nondegenerate-fixed-points-are-isolated

Let $E$ be a real Banach space and $f\colon E\to E$ a map.

1. Let $x$ be a nondegenerate fixed point of $f$, and let $C>\|(1-Df(x))^{-1}\|$. Then there is $r>0$ with

   $$
   \|y-x\|\leq C\,\|y-f(y)\|\qquad\text{for all }y\in B[x,r].
   $$

   In particular $x$ is the only fixed point of $f$ in $B[x,r]$.
1. If $F\subseteq E$ is a compact set whose points are nondegenerate fixed points of $f$, then $F$ is finite.
:::

:::{prf:proof}
(1) Let $T=Df(x)$ and $m=\|(1-T)^{-1}\|$, and let $\varepsilon>0$ be such that $\varepsilon m<1$ and $m\leq C(1-\varepsilon m)$. There is
$r>0$ such that $\rho(y)=f(y)-f(x)-T(y-x)$ satisfies $\|\rho(y)\|\leq\varepsilon\|y-x\|$ for all $y\in B[x,r]$. Since $f(x)=x$, we have
$(1-T)(y-x)=y-f(y)+\rho(y)$. Hence $\|y-x\|\leq m\,\|y-f(y)\|+\varepsilon m\,\|y-x\|$, and the inequality follows.

(2) By (1) every point of $F$ has a neighbourhood that contains no other point of $F$. So the subspace $F$ is discrete, and it is finite by
{prf:ref}`prop-compact-sets`(6).
:::

The derivative of $f^k$ at a point $x$ of period $k$ describes how the points near $x$ return after one turn around the orbit. The next
proposition compares these derivatives along the orbit, and it treats $x$ as a point of the periods $2k,3k,\dots$ as well.

:::{prf:proposition} Nondegenerate periodic orbits
:label: prop-nondegenerate-periodic-orbits

Let $E$ be a real Banach space, $f\colon E\to E$ a map, $k\geq1$, and $x\in\mathrm{Per}_k(f)$. Suppose that $f$ is differentiable at the
points $x,f(x),\dots,f^{k-1}(x)$. Then $f^k$ is differentiable at these points. Let $D=D(f^k)(x)$.

1. For every $m\geq1$ we have $D(f^{km})(x)=D^m$.
1. Let $i\geq0$. The point $f^i(x)$ is nondegenerate as a point of period $k$ if and only if $x$ is. If $E$ has finite dimension, then
   $\det(1-D(f^k)(f^i(x)))=\det(1-D)$.
1. Let $E$ have finite dimension and $m\geq1$. Then $x$ is nondegenerate as a point of period $km$ if and only if no complex number $\zeta$
   with $\zeta^m=1$ is an eigenvalue of $D$.
:::

:::{prf:proof}
The points $x,f(x),\dots,f^{k-1}(x)$ are permuted cyclically by $f$. So $f^k$ is differentiable at each of them by the chain rule
({prf:ref}`thm-chain-rule-normed`), and the hypothesis holds for $f(x)$ in the place of $x$ as well.

(1) This is the chain rule for the $m$-th iterate of $f^k$, which fixes $x$.

(2) It suffices to consider $i=1$. Let $P=Df(x)$ and $Q=D(f^{k-1})(f(x))$. By the chain rule $D=QP$, and $D(f^k)(f(x))=PQ$, because
$f^k=f\circ f^{k-1}$ and $f^{k-1}(f(x))=x$. If $1-QP$ has the inverse $R$, then

$$
(1-PQ)(1+PRQ)=1-PQ+P(1-QP)RQ=1,
$$

and $(1+PRQ)(1-PQ)=1$ by the same computation. So $1-PQ$ is invertible. The converse follows by exchanging $P$ and $Q$. If $E$ has finite
dimension, then $\det(1-PQ)=\det(1-QP)$ by {prf:ref}`prop-characteristic-polynomials-of-products`.

(3) By (1) the point $x$ is nondegenerate for the period $km$ if and only if $\det(1-D^m)\neq0$. The polynomial $X^m-1$ is the product of
the $m$ polynomials $X-\zeta$ with $\zeta^m=1$. We substitute the matrix of $D$ with respect to a basis, take determinants over $\mathbb{C}$
({prf:ref}`thm-determinant-product`), and see that $\det(1-D^m)$ is, up to the sign, the product of the values of the characteristic
polynomial of $D$ at the numbers $\zeta$.
:::

A point that is nondegenerate for the period $km$ is also nondegenerate for the period $k$, because $1-D^m$ is the product of the operators
$1-D$ and $1+D+\dots+D^{m-1}$, which commute. The converse fails: in finite dimensions a point that is nondegenerate for the period $k$ is
degenerate for the period $2k$ if and only if $-1$ is an eigenvalue of $D$. This is the case in which orbits of twice the period can branch
off; see [](#sec-period-doubling).

The sign of a nondegenerate fixed point depends only on the real eigenvalues of the derivative. Let $D$ be an endomorphism of a real vector
space of finite dimension, let $a$ be the number of its real eigenvalues in $(1,\infty)$ and $b$ the number of those in $(-\infty,-1)$, both
counted with multiplicities. By {prf:ref}`lem-signs-of-determinants` for the exponent $1$ we have $\operatorname{sgn}\det(1-D)=(-1)^a$ if
$1$ is not an eigenvalue of $D$. The same lemma for $-D$ says that $\operatorname{sgn}\det(1+D)=(-1)^b$ if $-1$ is not an eigenvalue of $D$.
For higher exponents it shows how the sign changes if the map is replaced by one of its iterates.

:::{prf:proposition} Signs of a fixed point for the iterates
:label: prop-signs-of-fixed-points-of-iterates

Let $E$ be a real normed space of finite dimension, $f\colon E\to E$ a map, $x$ a fixed point of $f$ at which $f$ is differentiable, and
$D=Df(x)$. Let $a$ be the number of the real eigenvalues of $D$ in $(1,\infty)$ and $b$ the number of those in $(-\infty,-1)$, both counted
with their multiplicities as zeros of the characteristic polynomial. Let $k\geq1$ be such that $x$ is nondegenerate as a point of period
$k$. Then $\sigma_{f^k}(x)=(-1)^a$ if $k$ is odd, and $\sigma_{f^k}(x)=(-1)^{a+b}$ if $k$ is even.
:::

:::{prf:proof}
By {prf:ref}`prop-nondegenerate-periodic-orbits`(1), applied to $x$ as a point of period $1$, the derivative of $f^k$ at $x$ is $D^k$. So
$\sigma_{f^k}(x)$ is the sign of $\det(1-D^k)$, which is not $0$. By {prf:ref}`lem-signs-of-determinants` for the matrix of $D$ with respect
to a basis this sign is $(-1)^{a+b+bk}$.
:::

(sec-prs-fixed-points)=
## Persistence of a fixed point

The following lemma concerns a single map $g$ whose derivative is close to a fixed operator $T$ on a ball. If $1-T$ is invertible and $g$
moves the centre of the ball by a small amount, then $g$ has exactly one fixed point in the ball.

:::{prf:lemma} Fixed points near a given point
:label: lem-fixed-points-near-a-point

Let $E$ be a real Banach space, $x\in E$, and $r>0$. Let $T\in B(E)$ be such that $1-T$ is invertible, let $m=\|(1-T)^{-1}\|$, and let
$c\geq0$ be a number with $cm<1$. Let $g\colon E\to E$ be a map that is differentiable at every point of $B[x,r]$ and satisfies

$$
\|Dg(y)-T\|\leq c\quad\text{for all }y\in B[x,r]\qquad\text{and}\qquad m\,\|g(x)-x\|\leq(1-cm)\,r.
$$

Then $g$ has exactly one fixed point $y$ in $B[x,r]$. This fixed point is nondegenerate, and

$$
\|y-x\|\leq\frac m{1-cm}\,\|g(x)-x\|.
$$
:::

:::{prf:proof}
Let $h(z)=z-g(z)$ for $z\in B[x,r]$. By {prf:ref}`thm-mean-value-inequality-normed`(3) we have $\|g(z)-g(z')-T(z-z')\|\leq c\,\|z-z'\|$ for
all $z,z'\in B[x,r]$, and so

$$
\|h(z)-h(z')-(1-T)(z-z')\|\leq c\,\|z-z'\|.
$$

We apply {prf:ref}`lem-perturbed-isomorphism` to $h$ and the invertible operator $1-T$. By part (2) there is $y\in B[x,r]$ with $h(y)=0$,
because $m\,\|0-h(x)\|\leq(1-cm)r$. By part (1) the map $h$ is injective, and $\|y-x\|\leq\frac m{1-cm}\|h(y)-h(x)\|$. So $y$ is the only
fixed point of $g$ in $B[x,r]$, and the estimate holds. Finally $\|(1-Dg(y))-(1-T)\|\leq c$ and $cm<1$, so that $1-Dg(y)$ is invertible by
{prf:ref}`prop-neumann-series`.
:::

If $f$ has a nondegenerate fixed point, the lemma applies to all maps that are close to $f$ near this point.

:::{prf:theorem} Persistence of a nondegenerate fixed point
:label: thm-persistence-of-a-fixed-point

Let $E$ be a real Banach space, and let $x$ be a nondegenerate fixed point of a map $f\colon E\to E$. Suppose that $f$ is differentiable at
all points of a neighbourhood of $x$ and that the map $y\mapsto Df(y)$ is continuous at $x$. Then there are $K,r_0>0$ such that for every
$r$ with $0<r\leq r_0$ there is $\delta>0$ with the following property. Let $g\colon E\to E$ be a map that is differentiable at every point
of $B[x,r]$, with

$$
\|Dg(y)-Df(y)\|\leq\delta\quad\text{for all }y\in B[x,r]\qquad\text{and}\qquad\|g(x)-f(x)\|\leq\delta.
$$

1. The map $g$ has exactly one fixed point $y$ in $B[x,r]$. This fixed point is nondegenerate, and $\|y-x\|\leq K\,\|g(x)-f(x)\|$.
1. If $E$ has finite dimension, then $K$, $r_0$, and $\delta$ can be chosen such that moreover $\sigma_g(y)=\sigma_f(x)$.
:::

:::{prf:proof}
(1) Let $T=Df(x)$, $m=\|(1-T)^{-1}\|$, and $K=2m+1$, and let $c>0$ be such that $cm\leq\frac12$. Since $Df$ is continuous at $x$, there is
$r_0>0$ such that $f$ is differentiable on $B[x,r_0]$ and $\|Df(y)-T\|\leq\frac c2$ for all $y\in B[x,r_0]$. Let $0<r\leq r_0$, and let
$\delta$ be the smaller one of $\frac c2$ and $\frac rK$. If $g$ is as in the theorem, then $\|Dg(y)-T\|\leq c$ for all $y\in B[x,r]$, and
$m\,\|g(x)-x\|\leq m\delta\leq\frac r2\leq(1-cm)r$, because $f(x)=x$. So {prf:ref}`lem-fixed-points-near-a-point` applies, and
$\frac m{1-cm}\leq2m\leq K$.

(2) The determinant is continuous, and $\det(1-T)\neq0$. So there is $\eta>0$ such that $\det(1-S)$ has the same sign as $\det(1-T)$ for all
$S\in B(E)$ with $\|S-T\|\leq\eta$. In (1) we can choose $c\leq\eta$. Then $\|Dg(y)-T\|\leq\eta$ for the fixed point $y$ of $g$.
:::

If one asks only that the values of $g$ are close to those of $f$, without a condition on the derivatives, then $g$ can have further fixed
points near $x$ ({prf:ref}`ex-persistence-of-periodic-points`(4)). The continuity of $Df$ at $x$ cannot be omitted either
({prf:ref}`ex-persistence-of-periodic-points`(5)).

If the maps depend on a parameter, then the fixed point depends on the parameter as smoothly as the maps do.

:::{prf:theorem} Continuation of a nondegenerate fixed point
:label: thm-continuation-of-fixed-points

Let $P$ and $E$ be real Banach spaces, let $W\subseteq P\times E$ be an open set, and let $F\colon W\to E$ be a map of class $C^n$ with
$1\leq n\leq\infty$. Let $(p_0,x_0)\in W$ be a point with $F(p_0,x_0)=x_0$ for which the operator $1-D_2F(p_0,x_0)$ is invertible. Then
there are open neighbourhoods $U$ of $p_0$ in $P$ and $V$ of $x_0$ in $E$ with $U\times V\subseteq W$, and a map $\xi\colon U\to V$ of class
$C^n$, such that for all $p\in U$ and $x\in V$

$$
F(p,x)=x\qquad\text{if and only if}\qquad x=\xi(p).
$$

For every $p\in U$ the operator $1-D_2F(p,\xi(p))$ is invertible, and

$$
D\xi(p)=\bigl(1-D_2F(p,\xi(p))\bigr)^{-1}\circ D_1F(p,\xi(p)).
$$
:::

:::{prf:proof}
The map $G(p,x)=x-F(p,x)$ on $W$ is of class $C^n$, with $D_1G=-D_1F$ and $D_2G=1-D_2F$, and $G(p_0,x_0)=0$. So the assertion is
{prf:ref}`thm-implicit-function`(2) for $G$.
:::

So $\xi(p)$ is a nondegenerate fixed point of the map $x\mapsto F(p,x)$, and it is the only fixed point of this map in $V$. The
corresponding statement for a periodic point follows by applying the theorem to the iterates of the maps $x\mapsto F(p,x)$.

(sec-prs-compact-sets)=
## The fixed points in a compact set

Many fixed points can be followed at the same time if they lie in a compact set. The closeness of two maps is measured as follows.

:::{prf:definition} Maps that are close together with their derivatives
:label: def-maps-close-with-derivatives

Let $E$ be a real Banach space, $A\subseteq E$ a set, and $\delta>0$. Let $f\colon E\to E$ be a map that is differentiable at every point of
$A$. A map $g\colon E\to E$ is *$\delta$-close to $f$ on $A$, together with its derivative*, if $g$ is differentiable at every point of $A$
and

$$
\|g(y)-f(y)\|\leq\delta\qquad\text{and}\qquad\|Dg(y)-Df(y)\|\leq\delta\qquad\text{for all }y\in A.
$$
:::

On this page the words *$\delta$-close to $f$ on $A$* always have this meaning.

:::{prf:proposition} Nondegeneracy of the fixed points in a compact set
:label: prop-nondegenerate-fixed-points-in-a-compact-set

Let $E$ be a real Banach space, $K\subseteq E$ a compact set, and $f\colon E\to E$ a map that is differentiable at every point of $K$.
Suppose that the map $y\mapsto Df(y)$ from $K$ to $B(E)$ is continuous and that every fixed point of $f$ in $K$ is nondegenerate. Then there
is $\delta>0$ such that for every map $g\colon E\to E$ that is $\delta$-close to $f$ on $K$ every fixed point of $g$ in $K$ is
nondegenerate.
:::

:::{prf:proof}
Suppose that there is no such $\delta$. Then for every $i\geq1$ there are a map $g_i$ that is $\frac1i$-close to $f$ on $K$ and a fixed
point $x_i\in K$ of $g_i$ for which $1-Dg_i(x_i)$ is not invertible. By {prf:ref}`thm-compact-metric-spaces` we may pass to a subsequence
and assume that $(x_i)$ converges to a point $x\in K$. We have $\|f(x_i)-x_i\|=\|f(x_i)-g_i(x_i)\|\leq\frac1i$, and $f$ is continuous at $x$
({prf:ref}`prop-frechet-derivative-basic`(2)). So $f(x)=x$. Moreover

$$
\|Dg_i(x_i)-Df(x)\|\leq\tfrac1i+\|Df(x_i)-Df(x)\|\longrightarrow0.
$$

So the invertible operator $1-Df(x)$ is a limit of operators that are not invertible. This contradicts
{prf:ref}`prop-invertible-operators-open`.
:::

The continuity of $Df$ is used only at the limit $x$, which is a fixed point of $f$. So it is enough that the map $y\mapsto Df(y)$ from $K$
to $B(E)$ is continuous at the fixed points of $f$ in $K$.

:::{prf:theorem} Persistence of the fixed points in a compact set
:label: thm-fixed-points-in-a-compact-set

Let $E$ be a real normed space of finite dimension, $K\subseteq E$ a compact set, and $f\colon E\to E$ a map that is differentiable at every
point of $K$. Suppose that every fixed point $x$ of $f$ in $K$ is nondegenerate and lies in the interior of $K$, and that the map
$y\mapsto Df(y)$ is continuous at $x$. Let $\varepsilon>0$. Then there is $\delta>0$ such that for every map $g\colon E\to E$ that is
$\delta$-close to $f$ on $K$ there is a bijection $\varphi$ from the set of the fixed points of $f$ in $K$ onto the set of the fixed points
of $g$ in $K$ with the following properties. For every fixed point $x$ of $f$ in $K$ we have $\|\varphi(x)-x\|\leq\varepsilon$, the fixed
point $\varphi(x)$ of $g$ is nondegenerate, and $\sigma_g(\varphi(x))=\sigma_f(x)$.

In particular $f$ and $g$ have the same finite number of fixed points in $K$, and

$$
\sum_{y\in K,\ g(y)=y}\sigma_g(y)=\sum_{x\in K,\ f(x)=x}\sigma_f(x).
$$
:::

:::{prf:proof}
The map $f$ is continuous at every point of $K$. So the set $F$ of the fixed points of $f$ in $K$ is closed in $K$. Hence $F$ is compact,
and it is finite by {prf:ref}`prop-nondegenerate-fixed-points-are-isolated`(2). For $x\in F$ the map $f$ is differentiable near $x$, because
$x$ is an interior point of $K$. So {prf:ref}`thm-persistence-of-a-fixed-point` applies to $x$. Since $F$ is finite, there is one radius
$r\leq\varepsilon$ that is admissible in this theorem for every $x\in F$, and such that the balls $B[x,r]$ with $x\in F$ are contained in
$K$ and pairwise disjoint. Let $\delta_x$ be the number that belongs to $x$ and $r$.

Let $K'$ be the set of the points $y\in K$ with $\|y-x\|\geq r$ for all $x\in F$. It is compact and contains no fixed point of $f$. By
{prf:ref}`thm-extreme-values` there is $\eta>0$ with $\|y-f(y)\|\geq\eta$ for all $y\in K'$; if $K'$ is empty, every $\eta$ has this
property. Let $\delta>0$ be smaller than $\eta$ and at most $\delta_x$ for all $x\in F$, and let $g$ be $\delta$-close to $f$ on $K$. For
$x\in F$ let $\varphi(x)$ be the unique fixed point of $g$ in $B[x,r]$. It has the required properties by
{prf:ref}`thm-persistence-of-a-fixed-point`. The map $\varphi$ is injective, because the balls are disjoint. Let $y\in K$ be a fixed point
of $g$. Then $\|y-f(y)\|=\|g(y)-f(y)\|\leq\delta<\eta$. So $y\notin K'$, that is, $y\in B[x,r]$ for some $x\in F$, and hence $y=\varphi(x)$.
:::

The condition that the fixed points lie in the interior of $K$ cannot be omitted, because a fixed point on the boundary can leave $K$
({prf:ref}`ex-persistence-of-periodic-points`(4)).

(sec-prs-periodic-points)=
## Periodic points

The results on fixed points can be applied to the iterates of $f$ as soon as it is known that the iterates of close maps are close. For this
the maps have to be compared along the orbits of the points of $K$.

:::{prf:lemma} Iterates of close maps
:label: lem-iterates-of-close-maps

Let $E$ be a real Banach space, $K\subseteq E$ a compact set, $f\colon E\to E$ a map, and $k\geq1$. Suppose that $f$ is of class $C^1$ near
the point $f^j(x)$ for all $x\in K$ and $0\leq j<k$, and let $U$ be a neighbourhood of the set $\bigcup_{0\leq j<k}f^j(K)$ such that $f$ is
differentiable at every point of $U$. Then for every $\varepsilon>0$ there is $\delta>0$ such that for every map $g\colon E\to E$ that is
$\delta$-close to $f$ on $U$ the iterate $g^k$ is $\varepsilon$-close to $f^k$ on $K$.
:::

:::{prf:proof}
*Sequences.* Let $(\delta_i)$ be a sequence of positive numbers that converges to $0$, for every $i\geq1$ let $g_i\colon E\to E$ be a map
that is $\delta_i$-close to $f$ on $U$, and let $(x_i)$ be a sequence in $K$ that converges to a point $x$. We have $x\in K$, because $K$ is
closed ({prf:ref}`thm-compact-sets-hausdorff`). We claim that for $0\leq j\leq k$ the map $g_i^j$ is differentiable at $x_i$ for all
sufficiently large $i$, and that

$$
g_i^j(x_i)\longrightarrow f^j(x)\qquad\text{and}\qquad D(g_i^j)(x_i)\longrightarrow D(f^j)(x).
$$

We use induction on $j$, beginning with the trivial case $j=0$. Let the claim hold for some $j<k$, let $y_i=g_i^j(x_i)$ and $y=f^j(x)$. Then
$y_i\to y$, and $U$ is a neighbourhood of $y$. So $y_i\in U$ for large $i$. Since $f$ is of class $C^1$ near $y$, we have

$$
\begin{aligned}
\|g_i(y_i)-f(y)\|&\leq\delta_i+\|f(y_i)-f(y)\|\longrightarrow0,\\
\|Dg_i(y_i)-Df(y)\|&\leq\delta_i+\|Df(y_i)-Df(y)\|\longrightarrow0.
\end{aligned}
$$

The first line is the claim on $g_i^{j+1}(x_i)=g_i(y_i)$. By the chain rule ({prf:ref}`thm-chain-rule-normed`) $g_i^{j+1}$ is differentiable
at $x_i$ for large $i$, with the derivative $Dg_i(y_i)\circ D(g_i^j)(x_i)$. The composition of operators is continuous
({prf:ref}`prop-composition-bilinear`(1)). So this derivative converges to $Df(y)\circ D(f^j)(x)=D(f^{j+1})(x)$.

*Conclusion.* By the chain rule $f^k$ is differentiable at every point of $K$. If the lemma is false for some $\varepsilon>0$, then for
every $i\geq1$ there are a map $g_i$ that is $\frac1i$-close to $f$ on $U$ and a point $x_i\in K$ such that $g_i^k$ is not differentiable at
$x_i$, or $\|g_i^k(x_i)-f^k(x_i)\|>\varepsilon$, or $\|D(g_i^k)(x_i)-D(f^k)(x_i)\|>\varepsilon$. By {prf:ref}`thm-compact-metric-spaces` we
may pass to a subsequence and assume that $(x_i)$ converges to a point $x\in K$. By the claim for $j=k$, applied to the maps $g_i$ and also
to $f$ in the place of every $g_i$, both $g_i^k(x_i)$ and $f^k(x_i)$ converge to $f^k(x)$, and both derivatives converge to $D(f^k)(x)$.
This is a contradiction.
:::

The next theorem says that perturbations that are small together with their first derivatives preserve the nondegeneracy of the periodic
points in a compact set. Its second part concerns the points of short periods as points of all longer periods that they have, up to a bound.
Its hypothesis says that for every $d\leq n$ and every multiple $k\leq N$ of $d$ every point of $\mathrm{Per}_d(f)\cap K$ is nondegenerate
as a point of period $k$; for a point that has the periods $j$ and $k$ also has their greatest common divisor as a period.

:::{prf:theorem} Nondegeneracy of periodic points is preserved
:label: thm-nondegeneracy-of-periodic-points-is-preserved

Let $E$ be a real normed space of finite dimension, $K\subseteq E$ a compact set, and $f\colon E\to E$ a map.

1. Let $k\geq1$. Suppose that $f$ is of class $C^1$ near the point $f^j(x)$ for all $x\in K$ and $0\leq j<k$, and let $U$ be a neighbourhood
   of the set $\bigcup_{0\leq j<k}f^j(K)$ such that $f$ is differentiable at every point of $U$. If every point of $\mathrm{Per}_k(f)\cap K$
   is nondegenerate as a point of period $k$ of $f$, then there is $\delta>0$ such that for every map $g\colon E\to E$ that is
   $\delta$-close to $f$ on $U$ every point of $\mathrm{Per}_k(g)\cap K$ is nondegenerate as a point of period $k$ of $g$.
1. Let $f$ be of class $C^1$, and let $1\leq n\leq N$. Suppose that for all $j$ and $k$ with $1\leq j\leq n$ and $1\leq k\leq N$ every point
   of $\mathrm{Per}_j(f)\cap\mathrm{Per}_k(f)\cap K$ is nondegenerate as a point of period $k$ of $f$. Then there is $\delta>0$ such that
   every map $g\colon E\to E$ that is $\delta$-close to $f$ on $E$ has the same property.
:::

:::{prf:proof}
(1) By the chain rule ({prf:ref}`thm-chain-rule-normed`) the map $f^k$ is of class $C^1$ near every point of $K$. So
{prf:ref}`prop-nondegenerate-fixed-points-in-a-compact-set` applies to $f^k$ and gives a number $\varepsilon>0$ such that every map that is
$\varepsilon$-close to $f^k$ on $K$ has only nondegenerate fixed points in $K$. By {prf:ref}`lem-iterates-of-close-maps` there is $\delta>0$
such that $g^k$ is $\varepsilon$-close to $f^k$ on $K$ if $g$ is $\delta$-close to $f$ on $U$.

(2) There are only finitely many pairs $(j,k)$. So it suffices to find $\delta$ for one of them. Suppose that there is none. Then for every
$i\geq1$ there are a map $g_i$ that is $\frac1i$-close to $f$ on $E$ and a point $x_i\in\mathrm{Per}_j(g_i)\cap\mathrm{Per}_k(g_i)\cap K$
that is degenerate as a point of period $k$ of $g_i$. By {prf:ref}`thm-compact-metric-spaces` we may pass to a subsequence and assume that
$(x_i)$ converges to a point $x\in K$. By {prf:ref}`lem-iterates-of-close-maps`, applied with $U=E$, the numbers $\|g_i^j(x_i)-f^j(x_i)\|$,
$\|g_i^k(x_i)-f^k(x_i)\|$, and $\|D(g_i^k)(x_i)-D(f^k)(x_i)\|$ converge to $0$. Since $f^j$ and $f^k$ are of class $C^1$, we obtain
$f^j(x)=\lim_if^j(x_i)=\lim_ig_i^j(x_i)=\lim_ix_i=x$, in the same way $f^k(x)=x$, and that $1-D(g_i^k)(x_i)$ converges to $1-D(f^k)(x)$.
This limit is invertible by the hypothesis, but the operators $1-D(g_i^k)(x_i)$ are not. This contradicts
{prf:ref}`prop-invertible-operators-open`.
:::

The proof does not use that $E$ has finite dimension. So the theorem is true in every real Banach space. Part (1) can be applied to finitely
many periods $k$ at the same time, with the least of the numbers $\delta$. So if $f$ is of class $C^1$ near the first $N$ points of the
orbits of the points of $K$ and all points of the periods $1,\dots,N$ of $f$ in $K$ are nondegenerate, then this is so for all maps that are
sufficiently close to $f$ on a neighbourhood of these points of the orbits. In part (2), too, it is enough that $f$ is of class $C^1$ near
the first $N$ points of the orbits of the points of $K$ and that $g$ is $\delta$-close to $f$ on a neighbourhood $U$ of these points on
which $f$ is differentiable, because {prf:ref}`lem-iterates-of-close-maps` can be applied with this $U$.

:::{prf:theorem} Persistence of the periodic points in a compact set
:label: thm-persistence-of-periodic-points

Let $E$ be a real normed space of finite dimension, $K\subseteq E$ a compact set, $f\colon E\to E$ a map, and $k\geq1$. Suppose that $f$ is
of class $C^1$ near the point $f^j(x)$ for all $x\in K$ and $0\leq j<k$, and let $U$ be a neighbourhood of the set
$\bigcup_{0\leq j<k}f^j(K)$ such that $f$ is differentiable at every point of $U$. Suppose that every point of $\mathrm{Per}_k(f)\cap K$ is
nondegenerate as a point of period $k$ and lies in the interior of $K$. Let $\varepsilon>0$. Then there is $\delta>0$ such that for every
map $g\colon E\to E$ that is $\delta$-close to $f$ on $U$ there is a bijection

$$
\varphi\colon\mathrm{Per}_k(f)\cap K\to\mathrm{Per}_k(g)\cap K
$$

with the following properties. For every $x\in\mathrm{Per}_k(f)\cap K$ we have $\|\varphi(x)-x\|\leq\varepsilon$, the point $\varphi(x)$ is
nondegenerate as a point of period $k$ of $g$, and $\sigma_{g^k}(\varphi(x))=\sigma_{f^k}(x)$.

In particular $f$ and $g$ have the same finite number of points of period $k$ in $K$, and

$$
\sum_{y\in\mathrm{Per}_k(g)\cap K}\sigma_{g^k}(y)=\sum_{x\in\mathrm{Per}_k(f)\cap K}\sigma_{f^k}(x).
$$
:::

:::{prf:proof}
By the chain rule the map $f^k$ is of class $C^1$ near every point of $K$. So {prf:ref}`thm-fixed-points-in-a-compact-set` applies to $f^k$
and gives a number $\varepsilon'>0$ such that all assertions hold if $g^k$ is $\varepsilon'$-close to $f^k$ on $K$. By
{prf:ref}`lem-iterates-of-close-maps` there is $\delta>0$ such that this is the case if $g$ is $\delta$-close to $f$ on $U$.
:::

This theorem, too, can be applied to finitely many periods $k$ at the same time. A single nondegenerate periodic orbit persists also in a
space of infinite dimension. In the following statement $k$ is the minimal period.

:::{prf:theorem} Persistence of a periodic orbit
:label: thm-persistence-of-a-periodic-orbit

Let $E$ be a real Banach space, $f\colon E\to E$ a map, and $x$ a periodic point of $f$ with the minimal period $k\geq1$. Suppose that $f$
is of class $C^1$ near each of the points $x,f(x),\dots,f^{k-1}(x)$ and that $x$ is nondegenerate as a point of period $k$. Let $U$ be a
neighbourhood of the set $\{x,f(x),\dots,f^{k-1}(x)\}$ such that $f$ is differentiable at every point of $U$. Then for every sufficiently
small $r>0$ there is $\delta>0$ with the following property: every map $g\colon E\to E$ that is $\delta$-close to $f$ on $U$ has exactly one
point $y$ of period $k$ in $B[x,r]$. The minimal period of $y$ is $k$, and $y$ is nondegenerate as a point of period $k$ of $g$. If $E$ has
finite dimension, then moreover $\sigma_{g^k}(y)=\sigma_{f^k}(x)$.
:::

:::{prf:proof}
*Iterates near $x$.* By the chain rule ({prf:ref}`thm-chain-rule-normed`) the maps $f^j$ with $0\leq j\leq k$ are of class $C^1$ near $x$.
We show that for every $\varepsilon>0$ there are $r_1,\delta_1>0$ such that for every map $g$ that is $\delta_1$-close to $f$ on $U$, for
all $z\in B[x,r_1]$, and for $1\leq j\leq k$ the map $g^j$ is differentiable at $z$, with

$$
\|g^j(z)-f^j(x)\|\leq\varepsilon\qquad\text{and}\qquad\|D(g^j)(z)-D(f^j)(x)\|\leq\varepsilon.
$$

Suppose that this is false for some $\varepsilon$. Then there are $j$ and, for infinitely many $i\geq1$, a map $g_i$ that is $\frac1i$-close
to $f$ on $U$ and a point $z_i\in B[x,\frac1i]$ for which the claim on $g_i^j$ and $z_i$ is false. If we leave out finitely many $i$, then
for $0\leq l<k$ and all remaining $i$ the map $f$ is of class $C^1$ near $f^l(z_i)$, and $U$ is a neighbourhood of this point. The set $K$
that consists of $x$ and the points $z_i$ is compact ({prf:ref}`prop-compact-sets`(7)). By {prf:ref}`lem-iterates-of-close-maps` for $K$ and
the exponent $j$ the map $g_i^j$ is differentiable at $z_i$ for large $i$, and the norms of $g_i^j(z_i)-f^j(z_i)$ and
$D(g_i^j)(z_i)-D(f^j)(z_i)$ converge to $0$. Since $f^j$ is of class $C^1$ near $x$, also $f^j(z_i)\to f^j(x)$ and
$D(f^j)(z_i)\to D(f^j)(x)$. This is a contradiction.

*Conclusion.* Let $T=D(f^k)(x)$ and $m=\|(1-T)^{-1}\|$, and let $c>0$ be such that $cm\leq\frac12$. If $E$ has finite dimension, let $c$ be
so small that $\det(1-S)$ has the same sign as $\det(1-T)$ for all $S\in B(E)$ with $\|S-T\|\leq c$. Let $\eta>0$ be such that
$\|f^j(x)-x\|\geq3\eta$ for $0<j<k$. Let $r_1$ and $\delta_1$ be the numbers that belong to the smaller one of $c$ and $\eta$, and let
$0<r\leq r_1$ and $r\leq\eta$. By the first part, applied to a smaller $\varepsilon$ and to the point $z=x$, there is $\delta\leq\delta_1$
such that $\|g^k(x)-x\|\leq\frac r{2m+1}$ for every map $g$ that is $\delta$-close to $f$ on $U$. For such a map $g^k$ is differentiable at
every point $z$ of $B[x,r]$, with $\|D(g^k)(z)-T\|\leq c$, and $m\,\|g^k(x)-x\|\leq\frac r2\leq(1-cm)r$. By
{prf:ref}`lem-fixed-points-near-a-point` the map $g^k$ has exactly one fixed point $y$ in $B[x,r]$, and it is nondegenerate. In finite
dimensions its sign is that of $\det(1-T)$. For $0<j<k$ we have

$$
\|g^j(y)-y\|\geq\|f^j(x)-x\|-\|g^j(y)-f^j(x)\|-\|x-y\|\geq3\eta-\eta-\eta>0.
$$

So $k$ is the minimal period of $y$.
:::

In the next statement the points of period $k$ in $K$ need not lie in the interior of $K$. Instead it is assumed that they remain points of
period $k$ of the perturbed map, as they do if the map is changed only away from their orbits.

:::{prf:corollary} No new periodic points
:label: cor-no-new-periodic-points

Let $E$ be a real normed space of finite dimension, $f\colon E\to E$ a map of class $C^1$, $K\subseteq E$ a compact set, and $k\geq1$.
Suppose that every point of $\mathrm{Per}_k(f)\cap K$ is nondegenerate as a point of period $k$. Then there is $\delta>0$ such that every
map $g\colon E\to E$ that is $\delta$-close to $f$ on $E$ and satisfies $\mathrm{Per}_k(f)\cap K\subseteq\mathrm{Per}_k(g)$ also satisfies

$$
\mathrm{Per}_k(g)\cap K=\mathrm{Per}_k(f)\cap K.
$$

In particular, if $f$ has no point of period $k$ in $K$, then no map that is $\delta$-close to $f$ on $E$ has one.
:::

:::{prf:proof}
The set $F=\mathrm{Per}_k(f)\cap K$ is a closed subset of $K$, and it is finite by
{prf:ref}`prop-nondegenerate-fixed-points-are-isolated`(2). By part (1) of this proposition every $x\in F$ is the only point of
$\mathrm{Per}_k(f)$ in a ball $B[x,r_x]$ with $r_x>0$. Let $K'$ be the union of $K$ and these balls. It is compact,
$\mathrm{Per}_k(f)\cap K'=F$, and the points of $F$ lie in the interior of $K'$. By {prf:ref}`thm-persistence-of-periodic-points`, applied
to $K'$ and $U=E$, there is $\delta>0$ such that $\mathrm{Per}_k(g)\cap K'$ has as many elements as $F$ if $g$ is $\delta$-close to $f$ on
$E$. If moreover $F\subseteq\mathrm{Per}_k(g)$, then $\mathrm{Per}_k(g)\cap K'=F$, and the assertion follows.
:::

It is enough here that $f$ is of class $C^1$ near the first $k$ points of the orbits of the points of $K$, and that $g$ is $\delta$-close to
$f$ on a neighbourhood $U$ of these points on which $f$ is differentiable. For in the proof one can choose the radii $r_x$ so small that the
same is true for the points of $K'$, and then the theorem can be applied to $K'$ and $U$.

(sec-prs-local-perturbations)=
## Perturbations near one point of an orbit

By the theorems above nondegeneracy is preserved by small perturbations. Conversely, a degenerate periodic orbit can be made nondegenerate
by a small perturbation, and it is enough to change the map near one point of the orbit. The following lemma describes the effect on the
iterates. Its first three parts concern a map $\varphi$ that is replaced by $\varphi\circ\psi$, where $\psi$ does not move the later points
of the orbit.

:::{prf:lemma} Perturbations near one point of an orbit
:label: lem-perturbation-near-one-point-of-an-orbit

Let $X$ be a topological space, $\varphi,\psi\colon X\to X$ maps, $p\in X$, and $k\geq1$.

1. If $\psi$ fixes the points $\varphi^j(\psi(p))$ with $0<j<k$, then $(\varphi\circ\psi)^k(p)=\varphi^k(\psi(p))$.
1. Suppose that $\psi$ is continuous at $p$, that $\varphi$ is continuous at the points $\varphi^j(\psi(p))$ with $0\leq j\leq k-2$, and
   that for $0<j<k$ the map $\psi$ is the identity on a neighbourhood of $\varphi^j(\psi(p))$. Then
   $(\varphi\circ\psi)^k=\varphi^k\circ\psi$ on a neighbourhood of $p$.
1. In (2) let $X$ be a real normed space, let $\psi(p)=p$, and let $\varphi^k$ and $\psi$ be differentiable at $p$. Then
   $(\varphi\circ\psi)^k$ is differentiable at $p$, with

   $$
   D\bigl((\varphi\circ\psi)^k\bigr)(p)=D(\varphi^k)(p)\circ D\psi(p).
   $$

1. Let $X$ be a metric space with the metric $d$. Suppose that $\varphi$ is continuous at the points $\varphi^j(p)$ with $0\leq j\leq k-2$
   and that $\varphi^j(p)\neq p$ for $0<j<k$. Then for every $c>0$ there is $\rho_0>0$ such that for $0<\rho\leq\rho_0$, $0<j<k$, and all
   $y\in X$ with $d(y,p)\leq\rho$ we have $d(\varphi^j(y),p)\geq c\rho$.
:::

:::{prf:proof}
(1) We show by induction that $(\varphi\circ\psi)^i(p)=\varphi^i(\psi(p))$ for $1\leq i\leq k$. This is clear for $i=1$. If it holds for
some $i<k$, then $(\varphi\circ\psi)^{i+1}(p)=\varphi(\psi(\varphi^i(\psi(p))))=\varphi(\varphi^i(\psi(p)))$, because $\psi$ fixes
$\varphi^i(\psi(p))$.

(2) For $0<j<k$ the map $\varphi^j\circ\psi$ is continuous at $p$. So for every $y$ in a neighbourhood of $p$ the points
$\varphi^j(\psi(y))$ with $0<j<k$ lie in the neighbourhoods on which $\psi$ is the identity, and (1) applies to $y$.

(3) By (2) the two maps agree near $p$, and the chain rule ({prf:ref}`thm-chain-rule-normed`) gives the derivative of $\varphi^k\circ\psi$
at $p$.

(4) Let $\eta>0$ be such that $d(\varphi^j(p),p)\geq2\eta$ for $0<j<k$. The maps $\varphi^j$ with $0<j<k$ are continuous at $p$. So there is
$\rho_0>0$ with $c\rho_0\leq\eta$ such that $d(\varphi^j(y),\varphi^j(p))\leq\eta$ if $0<j<k$ and $d(y,p)\leq\rho_0$. For these $y$ and $j$
we have $d(\varphi^j(y),p)\geq\eta\geq c\rho_0$.
:::

For the next theorem we need a map $\psi$ that fixes $p$ and multiplies the derivative of $\varphi^k$ at $p$ by a number. This moves all
eigenvalues except $0$ at the same time, and only for finitely many of these numbers does one of them have absolute value $1$.

:::{prf:theorem} Removing eigenvalues of absolute value one
:label: thm-removing-eigenvalues-of-absolute-value-one

Let $E$ be a real normed space of finite dimension, and let $p$ be a periodic point of a map $\varphi\colon E\to E$ with the minimal period
$k\geq1$. Suppose that $\varphi$ is continuous at the points $\varphi^j(p)$ with $0\leq j\leq k-2$ and that $\varphi^k$ is differentiable at
$p$, and let $L=D(\varphi^k)(p)$. Let $V$ be a neighbourhood of $p$. Then there is a function $\chi\colon E\to[0,1]$ of class $C^\infty$
with compact support in $V$ that is equal to $1$ on a neighbourhood of $p$, such that the maps

$$
\psi_t\colon E\to E,\qquad\psi_t(x)=x+t\,\chi(x)\,(x-p)\qquad(t\in\mathbb{R})
$$

have the following properties.

1. For every $t\in\mathbb{R}$ we have $(\varphi\circ\psi_t)^j(p)=\varphi^j(p)$ for all $j\geq0$. In particular $p$ is a periodic point of
   $\varphi\circ\psi_t$ with the minimal period $k$. Moreover $D((\varphi\circ\psi_t)^k)(p)=(1+t)L$.
1. For all $t\in\mathbb{R}$ with finitely many exceptions, the operator $(1+t)L$ has no eigenvalue of absolute value $1$, and $p$ is
   nondegenerate as a point of period $km$ of $\varphi\circ\psi_t$ for every $m\geq1$.
1. If $\varphi$ is of class $C^1$, then for every $\delta>0$ the map $\varphi\circ\psi_t$ is $\delta$-close to $\varphi$ on $E$ for all $t$
   in a neighbourhood of $0$.
:::

:::{prf:proof}
If $E=\{0\}$, all claims hold with $\chi=1$. Otherwise we identify $E$ with $\mathbb{R}^n$ by means of a basis; by
{prf:ref}`thm-finite-dimensional-norms` the norm of $E$ is equivalent to the Euclidean norm. The points $\varphi^j(p)$ with $0<j<k$ are
different from $p$. So $V$ contains a closed Euclidean ball with the centre $p$ that contains none of them. By
{prf:ref}`lem-smooth-step-function`(2) there is a function $\chi$ of class $C^\infty$ with values in $[0,1]$ that is equal to $1$ near $p$
and whose support is contained in this ball.

(1) Every $\psi_t$ fixes $p$, and it is the identity on the complement of the support of $\chi$, which is a neighbourhood of $\varphi^j(p)$
for $0<j<k$. So $\psi_t$ fixes all points of the orbit of $p$, and $(\varphi\circ\psi_t)^j(p)=\varphi^j(p)$ for all $j$. Near $p$ we have
$\psi_t(x)=x+t(x-p)$, and hence $D\psi_t(p)=1+t$. The last claim follows from {prf:ref}`lem-perturbation-near-one-point-of-an-orbit`(3).

(2) Let $\mu$ be an eigenvalue of $(1+t)L$ with $|\mu|=1$. Then $1+t\neq0$, and $\lambda=\mu(1+t)^{-1}$ is an eigenvalue of $L$ with
$|1+t|\,|\lambda|=1$. The operator $L$ has only finitely many eigenvalues, and for each of them there are at most two such $t$. For all
other $t$ no root of unity is an eigenvalue of $(1+t)L$. So $p$ is nondegenerate for the periods $km$: by (1) the derivative of
$(\varphi\circ\psi_t)^{km}$ at $p$ is $((1+t)L)^m$, and we can apply {prf:ref}`prop-nondegenerate-periodic-orbits`(3) to the map
$(\varphi\circ\psi_t)^k$ and its fixed point $p$.

(3) The map $u(x)=\chi(x)(x-p)$ is of class $C^\infty$, and it vanishes outside the support $C$ of $\chi$. By {prf:ref}`thm-extreme-values`
there is $M$ with $\|u(x)\|\leq M$ and $\|Du(x)\|\leq M$ for all $x$. If $x\notin C$, then $\varphi\circ\psi_t=\varphi$ near $x$. If
$x\in C$ and $|t|\leq1$, then $x$ and $\psi_t(x)$ belong to the compact set $C'$ of the points whose distance from $C$ is at most $M$. On
$C'$ the maps $\varphi$ and $D\varphi$ are uniformly continuous ({prf:ref}`thm-heine-cantor`), and $D\varphi$ is bounded. Now
$\|\psi_t(x)-x\|\leq|t|M$, and by the chain rule

$$
D(\varphi\circ\psi_t)(x)-D\varphi(x)=\bigl(D\varphi(\psi_t(x))-D\varphi(x)\bigr)+t\,D\varphi(\psi_t(x))\circ Du(x).
$$

So the differences of the values and of the derivatives of $\varphi\circ\psi_t$ and $\varphi$ converge to $0$ uniformly on $C$ as $t\to0$.
:::

The map $\varphi\circ\psi_t$ is of class $C^n$ if $\varphi$ is. An operator without eigenvalues of absolute value $1$ is also called
hyperbolic, as in {prf:ref}`def-hyperbolic-toral-automorphism`. So the theorem says that a given periodic orbit of a map of class $C^1$
becomes hyperbolic under suitable perturbations that are arbitrarily small together with their derivatives. By
{prf:ref}`thm-persistence-of-a-periodic-orbit` the new orbit then persists under all further perturbations that are sufficiently small in
this sense.

If the orbit has only to be nondegenerate for all multiples of its period, the theorem gives the following statement on perturbations of the
form $x\mapsto x+\chi(x)A(x-p)$ with a linear map $A$.

:::{prf:corollary} Making a periodic orbit nondegenerate
:label: cor-making-a-periodic-orbit-nondegenerate

Let $E$ be a real normed space of finite dimension, and let $p$ be a periodic point of a map $\varphi\colon E\to E$ with the minimal period
$k\geq1$. Suppose that $\varphi$ is continuous at the points of the orbit of $p$ and that $\varphi^k$ is differentiable at $p$, and let
$L=D(\varphi^k)(p)$. Let $V$ be a neighbourhood of $p$. Then there is a function $\chi\colon E\to\mathbb{R}$ of class $C^\infty$ with
compact support in $V$ that is equal to $1$ on a neighbourhood of $p$, such that for every $\delta>0$ there is $A\in B(E)$ with
$\|A\|<\delta$ for which the map $\psi(x)=x+\chi(x)\,A(x-p)$ has the following properties. The point $p$ is a point of period $k$ of
$\varphi\circ\psi$, the map $(\varphi\circ\psi)^k$ is differentiable at $p$ with the derivative $L(1+A)$, and

$$
\det\bigl(1-(L(1+A))^m\bigr)\neq0\qquad\text{for all }m\geq1.
$$

So $p$ is nondegenerate as a point of period $km$ of $\varphi\circ\psi$ for every $m\geq1$.
:::

:::{prf:proof}
Let $\chi$ be the function in {prf:ref}`thm-removing-eigenvalues-of-absolute-value-one`, and let $A=t\cdot1$ with $0<t<\delta$. Then
$\|A\|\leq t<\delta$, and $\psi$ is the map $\psi_t$ of the theorem. By its part (1) the point $p$ has the period $k$ for
$\varphi\circ\psi$, and the derivative of $(\varphi\circ\psi)^k$ at $p$ is $(1+t)L=L(1+A)$. By its part (2) we can choose $t$ such that $p$
is nondegenerate as a point of period $km$ of $\varphi\circ\psi$ for every $m\geq1$. By {prf:ref}`prop-nondegenerate-periodic-orbits`(1) the
derivative of $(\varphi\circ\psi)^{km}$ at $p$ is $(L(1+A))^m$. So the determinants are not zero
({prf:ref}`prop-determinant-endomorphism`(3)).
:::

By part (1) of the theorem $k$ remains the minimal period of $p$, and the continuity of $\varphi$ at the point $\varphi^{k-1}(p)$ is not
needed.

:::{prf:example} Fixed points that persist and fixed points that do not
:label: ex-persistence-of-periodic-points

1. For $t\in\mathbb{R}$ let $f_t(x)=x+x^2+t$ on $E=\mathbb{R}$. The fixed points of $f_t$ are the numbers $x$ with $x^2=-t$, and
   $1-f_t'(x)=-2x$. For $t<0$ there are the two fixed points $-\sqrt{-t}$ and $\sqrt{-t}$. They are nondegenerate, and their signs are $1$
   and $-1$. For $t=0$ they have merged into the degenerate fixed point $0$, and for $t>0$ there is no fixed point. The sum of the signs is
   $0$ for all $t\neq0$.
1. Let $f$ be the rotation of $E=\mathbb{R}^2$ about $0$ by the angle $\theta$. The eigenvalues of $f$ are $e^{i\theta}$ and $e^{-i\theta}$.
   So $0$ is nondegenerate as a point of period $m$ if and only if $m\theta$ is not a multiple of $2\pi$, and then its sign for $f^m$ is
   $1$, because $\det(1-f^m)=|1-e^{im\theta}|^2$. For $\theta=\pi$ the point $0$ is nondegenerate as a fixed point and degenerate as a point
   of period $2$. Indeed all points of the plane have period $2$ in this case.
1. Let $E$ be the Hilbert space $\ell^2$ of the square-summable real sequences $x=(x_n)_{n\geq1}$, and let
   $f(x)=\bigl(x_n-\frac{x_n}n+x_n^2\bigr)_{n\geq1}$. Since $\|(x_n^2)_n\|\leq\|x\|^2$, the map $f$ is differentiable at the fixed point
   $0$, and $1-Df(0)$ is the operator $(v_n)\mapsto(\frac{v_n}n)$. It is injective, but it is not surjective, because $(\frac1n)$ is not in
   its image. So $1$ is not an eigenvalue of $Df(0)$, but $0$ is a degenerate fixed point. It is not isolated: for every $n$ the sequence
   with the entry $\frac1n$ at the place $n$ and the entries $0$ elsewhere is a fixed point of $f$.
1. The map $f(x)=2x$ of $\mathbb{R}$ has the only fixed point $0$, which is nondegenerate. For $\delta>0$ the map
   $g(x)=2x-2\delta\sin\frac x\delta$ satisfies $|g(x)-f(x)|\leq2\delta$ for all $x$, but it has at least three fixed points in the interval
   $[-2\delta,2\delta]$: besides $0$ there is one between $\frac\pi2\delta$ and $\pi\delta$, by the intermediate value theorem
   ({prf:ref}`thm-intermediate-value-order`), and one between $-\pi\delta$ and $-\frac\pi2\delta$. So the condition on the derivative of $g$
   in {prf:ref}`thm-persistence-of-a-fixed-point` cannot be omitted. The compact set $K=[0,1]$ contains the fixed point $0$ of $f$ on its
   boundary, and the map $x\mapsto2x+\delta$ has no fixed point in $K$. So in {prf:ref}`thm-fixed-points-in-a-compact-set` the fixed points
   have to lie in the interior of $K$.
1. Let $h(x)=x+2x^2\sin\frac1x$ for $x\neq0$ and $h(0)=0$. This function is differentiable on $\mathbb{R}$ with $h'(0)=1$, but it is not
   injective on any neighbourhood of $0$ ({prf:ref}`ex-inverse-implicit-functions`(3)). The map $f(x)=x-h(x)$ has the nondegenerate fixed
   point $0$, and for $s\in\mathbb{R}$ the fixed points of $f+s$ are the points $x$ with $h(x)=s$. So there are arbitrarily small $s$ for
   which $f+s$ has at least two fixed points in a given neighbourhood of $0$, although $f$ and $f+s$ have the same derivative. So the
   continuity of the derivative at $x$ in {prf:ref}`thm-persistence-of-a-fixed-point` cannot be omitted.
:::

% history

Poincaré proved the persistence of periodic solutions in his memoir of 1890 on the three-body problem. He considers a system of differential
equations that depends on a parameter $\mu$ and whose coefficients have the period $2\pi$ in the time, and he assumes that for $\mu=0$ there
is a solution of period $2\pi$. The initial values of the solutions of this period are the zeros of a map $\psi$, the displacement during
the time $2\pi$, which is holomorphic in $\mu$ and in the initial value. If the functional determinant of $\psi$ with respect to the initial
value is not zero, then there is a periodic solution near the given one for every small $\mu$, and its initial value is a holomorphic
function of $\mu$ (§ 9, pp. 88–92 of {cite}`Poincare1890TroisCorps`). This corresponds to {prf:ref}`thm-continuation-of-fixed-points` for
the map that sends an initial value to the value after the time $2\pi$. If the determinant vanishes, then a periodic solution can disappear
only after it has merged with another one, so that they disappear in pairs, as the real roots of an algebraic equation do (§ 9, p. 93 of
{cite}`Poincare1890TroisCorps`). {prf:ref}`ex-persistence-of-periodic-points`(1) is the simplest case. The first volume of the work on
celestial mechanics, of 1892, repeats both results (no. 37, pp. 82–83 of {cite}`Poincare1892`).

In 1958 Neimark studied the fixed points of maps of $n$ variables that depend on parameters. He observes that a fixed point can disappear
only if the determinant of the derivative minus the identity vanishes (p. 95 of {cite}`Neimark1958`). He also finds that the index of a
fixed point at which $1$ is not a characteristic root is $1$ or $-1$, according as the number of the real roots less than $1$ is even or odd
((3.11), p. 101 of {cite}`Neimark1958`). This is {prf:ref}`lem-signs-of-determinants` for the exponent $1$, because Neimark's index is the
sign of {prf:ref}`def-nondegenerate-fixed-point`(3) multiplied by $(-1)^n$.

Smale studied in 1963 the diffeomorphisms of class $C^r$ of a compact manifold, with $r>0$. He calls a periodic point transversal if $1$ is
not an eigenvalue of the derivative of the iterate, and elementary if no eigenvalue has absolute value $1$ (p. 105 of {cite}`Smale1963`). A
transversal periodic point is what is called nondegenerate on this page. He proved that for every $p$ the diffeomorphisms whose periodic
points of period at most $p$ are all elementary form an open and dense set in the $C^r$ topology. So the diffeomorphisms all of whose
periodic points are elementary form a countable intersection of open and dense sets (Theorems 5.1 and 5.2, p. 106 of {cite}`Smale1963`). The
openness is proved by the argument with convergent sequences that is used here for
{prf:ref}`thm-nondegeneracy-of-periodic-points-is-preserved`(2). In the last step of the proof of density each of the finitely many periodic
points is made elementary by a change of the diffeomorphism near this point (pp. 107–108 of {cite}`Smale1963`). For the theorem that
generically all periodic points of a diffeomorphism of a compact manifold are hyperbolic, Smale's survey of 1967 refers to this paper and to
a paper of Kupka of 1963 (Theorem (6.7) of Part I, p. 779 of {cite}`Smale1967`). We have not seen Kupka's paper {cite:p}`Kupka1963`. The
survey defines the Lefschetz number of a hyperbolic fixed point $p$ of a diffeomorphism $f$ as the sign of $\det(1-Df(p))$, and it expresses
this sign by the dimension of the unstable manifold and by the effect of $f$ on its orientation ((4.11) of Part I, pp. 766–767 of
{cite}`Smale1967`).

In a paper of 1970 on families of diffeomorphisms Brunovský considers a fixed point at which $1$ is a simple eigenvalue of the derivative,
and he adds a small number to all other eigenvalues at once in order to move them off the unit circle (pp. 565–566 of
{cite}`Brunovsky1970`). In {prf:ref}`thm-removing-eigenvalues-of-absolute-value-one` all eigenvalues are multiplied by the same number
instead.

The form in which the theorems on compact sets and on perturbations near one point of an orbit are stated on this page follows the library
Tau Ceti.

% formalisation-note

The formalisation links on this page point to Tau Ceti and to Mathlib. The files of Tau Ceti are by the Tau Ceti contributors. The
persistence of fixed points is in `TauCeti/Dynamics/FixedPoints/Persistence.lean`, and the persistence of periodic points is in
`TauCeti/Dynamics/PeriodicPts/Persistence.lean`. There the derivative of a map at a point at which it is not differentiable is $0$, and the
statements for one period and for all periods up to a bound are separate theorems. The theorems on nondegenerate periodic points are proved
there in finite dimensions. Nondegenerate fixed points are defined for maps of manifolds in
`TauCeti/Geometry/Manifold/MFDeriv/FixedPoint.lean`, by the condition that the derivative fixes no nonzero tangent vector. In finite
dimensions this is {prf:ref}`def-nondegenerate-fixed-point`. This file also has the isolation of nondegenerate fixed points and the
derivatives and signs along periodic orbits, and `Parametric/FixedPoint.lean` in the same directory has the continuation in families. The
iterates of a map that is perturbed near one point of an orbit are treated in `LocalPerturbation.lean`, and the perturbations of
{prf:ref}`thm-removing-eigenvalues-of-absolute-value-one` in `NondegeneratePerturbation.lean`, both in `TauCeti/Dynamics/PeriodicPts`. The
second file has a general linear map $B$ in the place of the multiplication by $t$, as in
{prf:ref}`cor-making-a-periodic-orbit-nondegenerate`. It proves that the prescribed powers of the derivative do not have the eigenvalue $1$,
and it does not treat the eigenvalues of absolute value $1$ that are not roots of unity. The comparison of iterates and the closeness of
$\varphi\circ\psi$ to $\varphi$ are in `TauCeti/Analysis/Calculus/FDeriv/Perturbation.lean`, and the finiteness of compact sets of
nondegenerate fixed points in normed spaces of any dimension follows from a theorem in `Equiv.lean` in the same directory. The links to
Mathlib lead to the derivative of an iterate at a fixed point in `Mathlib/Analysis/Calculus/FDeriv/Comp.lean`, to a theorem on isolated
zeros in `Equiv.lean` in the same directory (both by Jeremy Avigad, Sébastien Gouëzel, and Yury Kudryashov), and to the invertibility of
$1-ab$ and $1-ba$ in `Mathlib/Algebra/Algebra/Spectrum/Basic.lean` (by Jireh Loreaux). The inequality in
{prf:ref}`prop-nondegenerate-fixed-points-are-isolated`(1), {prf:ref}`prop-nondegenerate-periodic-orbits`(3), and
{prf:ref}`thm-persistence-of-a-periodic-orbit` are not in these files.
