---
description: "Normal functions of ordinals and their fixed points, the ordinals closed under addition, multiplication, and exponentiation, the Cantor normal form, and the Veblen functions up to Γ₀."
---
(sec-normal-functions)=
# Normal functions and normal forms of ordinals

A normal function is a strictly increasing function from the class of all ordinals to itself that is
continuous at limit ordinals, such as $\xi\mapsto\omega^\xi$. Applied again and again, beginning
with $0$, this function gives $0,1,\omega,\omega^\omega,\dots$, and the supremum of these ordinals
is $\varepsilon_0$, its least fixed point. Every normal function has fixed points above every
ordinal, they are enumerated by a normal function again, and the process can be repeated
transfinitely often. This yields large countable ordinals such as $\varepsilon_0$ and $\Gamma_0$.

This page contains the following parts.

* [](#sec-normal-function-fixed-points) finds the fixed points of normal functions and
  defines the derivative.
* [](#sec-principal-ordinals) describes the ordinals closed under addition,
  multiplication, or exponentiation.
* [](#sec-cantor-normal-form) writes every ordinal in Cantor normal form and compares
  two such forms.
* [](#sec-veblen-functions) defines the Veblen functions and the normal form given by
  them.
* [](#sec-epsilon-numbers) treats the ordinals $\varepsilon_\alpha$ and
  $\Gamma_\alpha$ and the cardinalities of the values of the Veblen functions.
* [](#sec-ordinals-order-topology) describes the order topology of ordinals, in which
  the normal functions are the continuous strictly increasing functions, and reaches the fixed
  points of monotone maps of complete lattices by transfinite iteration.

Greek letters denote ordinals, $\mathrm{Ord}$ is the class of all ordinals, and the
sums, products, and powers of ordinals are those of ordinal arithmetic
({prf:ref}`def-ordinal-arithmetic`); so $\alpha\beta$ is $\alpha$ repeated
$\beta$ times. The natural numbers are the finite ordinals. The terms normal function,
closed class, unbounded class, and enumerating function are those of
{prf:ref}`def-normal-function`, {prf:ref}`def-enumerating-function`, and
{prf:ref}`def-supremum-ordinals`. Unless another domain is given, a normal function is
defined on $\mathrm{Ord}$, and a family $(F_i)_{i\in I}$ of normal functions indexed by
a set $I$ is given by one class function $(i,\xi)\mapsto F_i(\xi)$ on
$I\times\mathrm{Ord}$. For a function $F$ the $n$-th iterate is $F^n$, so that
$F^0(\alpha)=\alpha$ and $F^{n+1}(\alpha)=F(F^n(\alpha))$.

(sec-normal-function-fixed-points)=
## Fixed points and derivatives

:::{prf:theorem} Fixed points of normal functions
:label: thm-normal-function-fixed-points

Let $I$ be a set and let $(F_i)_{i\in I}$ be a family of normal functions
$F_i\colon\mathrm{Ord}\to\mathrm{Ord}$, given by one class function
$(i,\xi)\mapsto F_i(\xi)$ on $I\times\mathrm{Ord}$. For an
ordinal $\alpha$ let $N(\alpha)$ be the supremum of the ordinals
$$
F_{i_1}(F_{i_2}(\cdots F_{i_n}(\alpha)\cdots)),\qquad
n\in\mathbb{N},\ i_1,\dots,i_n\in I,
$$
where the case $n=0$ is $\alpha$ itself.

1. $N(\alpha)$ is the least ordinal $\beta\geq\alpha$ such that $F_i(\beta)=\beta$ for
   every $i\in I$.
1. The class of the common fixed points
   $\{\beta:F_i(\beta)=\beta\text{ for every }i\in I\}$ is unbounded and closed.
1. If the family consists of one function $F$, then
   $N(\alpha)=\sup_{n\in\mathbb{N}}F^n(\alpha)$. For ordinals $\alpha$ and $\beta$ one has
   $\beta<N(\alpha)$ if and only if $\beta<F^n(\alpha)$ for some $n\in\mathbb{N}$.

:::

:::{prf:proof}
(1) Let $X$ be the class of the ordinals whose supremum is $N(\alpha)$. It is a set by
replacement, because the finite sequences of elements of $I$ form a set. It contains
$\alpha$, so $\alpha\leq N(\alpha)$. Let $i\in I$. By
{prf:ref}`prop-normal-function-basic`(4),
$F_i(N(\alpha))=\sup_{\xi\in X}F_i(\xi)$, and $F_i(\xi)\in X$ for every $\xi\in X$; so
$F_i(N(\alpha))\leq N(\alpha)$, and the reverse inequality is
{prf:ref}`prop-normal-function-basic`(2). Let $\beta\geq\alpha$ be a common fixed
point. If $\xi\leq\beta$, then $F_i(\xi)\leq F_i(\beta)=\beta$. By induction on $n$ it
follows that every element of $X$ is at most $\beta$, and $N(\alpha)\leq\beta$.

(2) By (1), $N(\alpha+1)$ is a common fixed point greater than $\alpha$, for every
$\alpha$; so the class is unbounded. If $X$ is a nonempty set of common fixed points,
then $F_i(\sup X)=\sup_{\xi\in X}F_i(\xi)=\sup X$ for every $i\in I$ by
{prf:ref}`prop-normal-function-basic`(4).

(3) The first statement is the definition, and the second is
{prf:ref}`prop-supremum-ordinals`(1).
:::

For normal functions from an ordinal $\delta$ to itself, where a fixed point need not exist, see
{prf:ref}`prop-club-fixed-points`.

:::{prf:definition} Derivative of a normal function
:label: def-derivative-normal-function

The *derivative* $F'$ of a normal function $F\colon\mathrm{Ord}\to\mathrm{Ord}$ is the enumerating function of the
class $\{\beta:F(\beta)=\beta\}$ of its fixed points, which is unbounded by
{prf:ref}`thm-normal-function-fixed-points`(2).
More generally, let $(F_i)_{i\in I}$ be a family of normal functions on $\mathrm{Ord}$
indexed by a set $I$ and given by one class function $(i,\xi)\mapsto F_i(\xi)$ on
$I\times\mathrm{Ord}$. The *derivative* of the family is the enumerating function of
the class of the common fixed points of the functions $F_i$.
:::

:::{prf:proposition} Values of the derivative
:label: prop-derivative-normal-function

Let $(F_i)_{i\in I}$ be a family of normal functions indexed by a set $I$, let $D$ be its
derivative, and for an ordinal $\alpha$ let $N(\alpha)$ be the least common fixed point
$\beta\geq\alpha$ of the functions $F_i$.

1. $D$ is a normal function. An ordinal $\beta$ is a value of $D$ if and only if
   $F_i(\beta)=\beta$ for every $i\in I$.
1. $D(0)=N(0)$, $D(\alpha+1)=N(D(\alpha)+1)$ for every ordinal $\alpha$, and
   $D(\lambda)=\sup_{\xi<\lambda}D(\xi)$ for every limit ordinal $\lambda$.

In particular, if $F$ is a normal function, then $F'$ is normal,
$F'(0)=\sup_{n\in\mathbb{N}}F^n(0)$, and
$F'(\alpha+1)=\sup_{n\in\mathbb{N}}F^n(F'(\alpha)+1)$.
:::

:::{prf:proof}
(1) The class of the common fixed points is unbounded and closed by
{prf:ref}`thm-normal-function-fixed-points`(2). So its enumerating function is normal
and has the elements of the class as its values, by
{prf:ref}`prop-enumerating-function`(1) and (3).
(2) $D(0)$ is the least common fixed point. $D(\alpha+1)$ is the least common fixed point
greater than $D(\xi)$ for all $\xi\leq\alpha$, that is, greater than $D(\alpha)$, that
is, at least $D(\alpha)+1$. The third equality is the continuity of $D$. The last
statement is the case of one function, with
{prf:ref}`thm-normal-function-fixed-points`(3).
:::

:::{prf:proposition}
:label: prop-fixed-points-sum-product

Let $\alpha$, $\beta$, and $\gamma$ be ordinals.

1. $\alpha+\beta=\beta$ if and only if $\alpha\omega\leq\beta$. The derivative of the
   normal function $\xi\mapsto\alpha+\xi$ is $\xi\mapsto\alpha\omega+\xi$, and the least
   ordinal $\xi\geq\beta$ with $\alpha+\xi=\xi$ is $\max(\alpha\omega,\beta)$.
1. $\alpha\beta=\beta$ if and only if $\alpha^\omega$ divides $\beta$. If
   $\alpha\geq1$, the derivative of the normal function $\xi\mapsto\alpha\xi$ is
   $\xi\mapsto\alpha^\omega\xi$.
1. If $\alpha\geq1$ and $1\leq\gamma\leq\alpha^\omega$, then the least ordinal
   $\xi\geq\alpha^\omega\beta+\gamma$ with $\alpha\xi=\xi$ is
   $\alpha^\omega(\beta+1)$. In particular, the least ordinal $\xi\geq1$ with
   $\alpha\xi=\xi$ is $\alpha^\omega$.
:::

:::{prf:proof}
By {prf:ref}`prop-normal-function-basic`(7) the function $\xi\mapsto\alpha+\xi$ is
normal, and so is $\xi\mapsto\alpha\xi$ if $\alpha\geq1$. By
{prf:ref}`prop-omega-arithmetic`(2), $1+\omega=\omega$.

(1) If $\beta=\alpha\omega+\delta$, then
$\alpha+\beta=\alpha(1+\omega)+\delta=\alpha\omega+\delta=\beta$. Conversely, let
$\alpha+\beta=\beta$. By induction $\alpha n+\beta=\beta$ for every $n\in\mathbb{N}$, so
$\alpha n\leq\beta$, and $\alpha\omega=\sup_{n<\omega}\alpha n\leq\beta$. Hence the fixed
points are the ordinals $\beta\geq\alpha\omega$. These are the values of the strictly
increasing function $\xi\mapsto\alpha\omega+\xi$ by
{prf:ref}`thm-ordinal-division`(1), which is the derivative by
{prf:ref}`prop-enumerating-function`(1).

(2) If $\alpha=0$, then $\alpha^\omega=0$, and both conditions say that $\beta=0$. Let
$\alpha\geq1$; then $\alpha^\omega\geq1$. If $\beta=\alpha^\omega\delta$, then
$\alpha\beta=\alpha^{1+\omega}\delta=\beta$. Conversely, let $\alpha\beta=\beta$ and
write $\beta=\alpha^\omega\delta+\rho$ with $\rho<\alpha^\omega$. Then
$\alpha^\omega\delta+\rho=\alpha\beta=\alpha^\omega\delta+\alpha\rho$, so
$\alpha\rho=\rho$, and by induction $\alpha^n\rho=\rho$ for every $n\in\mathbb{N}$. If
$\rho\geq1$, it follows that $\alpha^n\leq\rho$ for every $n$, hence
$\alpha^\omega\leq\rho$, a contradiction. So $\rho=0$ and $\alpha^\omega$ divides
$\beta$. The fixed points are therefore the values of the strictly increasing function
$\xi\mapsto\alpha^\omega\xi$.

(3) By (2) the fixed points are the ordinals $\alpha^\omega\delta$. One has
$\alpha^\omega\beta<\alpha^\omega\beta+\gamma\leq\alpha^\omega\beta+\alpha^\omega=
\alpha^\omega(\beta+1)$. So $\alpha^\omega\delta\geq\alpha^\omega\beta+\gamma$ implies
$\delta\geq\beta+1$, and $\alpha^\omega(\beta+1)$ is the least such fixed point.
The last statement is the case $\beta=0$, $\gamma=1$.
:::

Two functions describe the fixed points of a normal function $F$: the function $N$ of
{prf:ref}`thm-normal-function-fixed-points`, whose value at $\alpha$ is the least fixed point
that is at least $\alpha$, and the derivative $F'$, which enumerates the fixed points. For
$F(\xi)=1+\xi$ the fixed points are the infinite ordinals, $N(\alpha)=\max(\omega,\alpha)$, and
$F'(\alpha)=\omega+\alpha$. So $N(1)=\omega$ and $F'(1)=\omega+1$.

(sec-principal-ordinals)=
## Principal ordinals

:::{prf:definition} Principal ordinal
:label: def-principal-ordinal

Let $\circ$ be a binary operation on ordinals, that is, a class function that assigns an
ordinal $\alpha\circ\beta$ to every pair $(\alpha,\beta)$ of ordinals. An ordinal
$\delta$ is *principal* for $\circ$ if $\alpha\circ\beta<\delta$ for all
$\alpha,\beta<\delta$. It is *additively*, *multiplicatively*, or
*exponentially principal* if it is principal for the sum, the product, or the power
of ordinals. The ordinal $0$ is principal for every operation.

Ordinals that are principal for the sum or the product are also called additively or
multiplicatively indecomposable. Elsewhere the ordinal $0$ is excluded, and the term
indecomposable for the sum is sometimes kept for the limit ordinals different from $0$.
:::

:::{prf:proposition}
:label: prop-principal-ordinals

Let $\circ$ be a binary operation on ordinals.

1. $1$ is principal for $\circ$ if and only if $0\circ0=0$.
1. The supremum of a set of ordinals that are principal for $\circ$ is principal for
   $\circ$.
1. For every ordinal $\alpha$ there is an ordinal $\delta\geq\alpha$ that is principal
   for $\circ$.
1. Let $\delta$ be a limit ordinal that is principal for $\circ$ and let
   $\alpha<\delta$ be such that $\xi\mapsto\alpha\circ\xi$ is a normal function. Then
   $\alpha\circ\delta=\delta$.
:::

:::{prf:proof}
(1) The only ordinal smaller than $1$ is $0$.
(2) Let $\delta=\sup X$ and $\alpha,\beta<\delta$. There are $\xi,\eta\in X$ with
$\alpha<\xi$ and $\beta<\eta$. If $\zeta$ is the greater of $\xi$ and $\eta$, then
$\alpha\circ\beta<\zeta\leq\delta$.
(3) Let $\delta_0=\alpha$ and let $\delta_{n+1}$ be the greatest of $\delta_n$ and
$\sup\{(\xi\circ\eta)+1:\xi,\eta<\delta_n\}$. Put $\delta=\sup_{n\in\mathbb{N}}\delta_n$.
If $\xi,\eta<\delta$, then $\xi,\eta<\delta_n$ for some $n$, since the sequence is
increasing, and $\xi\circ\eta<\delta_{n+1}\leq\delta$.
(4) One has $\alpha\circ\delta=\sup_{\xi<\delta}(\alpha\circ\xi)\leq\delta$ by continuity,
and $\delta\leq\alpha\circ\delta$ by {prf:ref}`prop-normal-function-basic`(2).
:::

:::{prf:theorem} Additively principal ordinals
:label: thm-additively-principal

For an ordinal $\delta\geq1$ the following statements are equivalent.

1. $\delta$ is additively principal, that is, $\alpha+\beta<\delta$ for all
   $\alpha,\beta<\delta$.
1. $\alpha+\delta=\delta$ for every $\alpha<\delta$.
1. $\alpha+\alpha<\delta$ for every $\alpha<\delta$.
1. $\delta=\omega^\beta$ for some ordinal $\beta$.

So the additively principal ordinals are $0$ and the powers of $\omega$. The condition that $\alpha+\beta\neq\delta$ for
all $\alpha,\beta<\delta$ is also equivalent to (1).
:::

:::{prf:proof}
Suppose (4) and let $\alpha,\alpha'<\omega^\beta$. If $\beta=0$, then
$\alpha+\alpha'=0<1=\omega^0$. Let $\beta\geq1$. By
{prf:ref}`prop-omega-arithmetic`(5) there are $\gamma,\gamma'<\beta$ and
$n,n'\in\mathbb{N}$ with $\alpha<\omega^\gamma n$ and $\alpha'<\omega^{\gamma'}n'$. If
$\eta$ is the greater of $\gamma$ and $\gamma'$, then
$\alpha+\alpha'<\omega^\eta n+\omega^\eta n'=\omega^\eta(n+n')<\omega^\beta$ by the same
proposition. So (1) holds.

Suppose (1) and let $\alpha<\delta$. The difference $\rho=\delta-\alpha$ satisfies
$\alpha+\rho=\delta$ and $\rho\leq\delta$. As $\rho<\delta$ would give
$\alpha+\rho<\delta$, $\rho=\delta$ and (2) holds. If (2) holds and $\alpha<\delta$, then
$\alpha+\alpha<\alpha+\delta=\delta$, which is (3).

Suppose (3). By {prf:ref}`thm-ordinal-division`(3),
$\delta=\omega^\beta n+\rho$ with $\beta\in\mathrm{Ord}$, $1\leq n<\omega$, and
$\rho<\omega^\beta$. If $\rho\geq1$, then $\alpha=\omega^\beta n<\delta$, and
$\alpha+\alpha=\omega^\beta(2n)\geq\omega^\beta(n+1)>\delta$, against (3). So $\rho=0$.
If $n\geq2$, then $\alpha=\omega^\beta(n-1)<\delta$, and
$\alpha+\alpha=\omega^\beta(2n-2)\geq\omega^\beta n=\delta$, against (3). So $n=1$ and
$\delta=\omega^\beta$.

If (1) holds, then $\alpha+\beta\neq\delta$ for all $\alpha,\beta<\delta$. Conversely, suppose that
$\alpha+\beta\neq\delta$ for all $\alpha,\beta<\delta$. For $\alpha<\delta$ the
difference $\delta-\alpha$ is at most $\delta$ and, by the condition, not smaller than
$\delta$; so (2) holds.
:::

:::{prf:proposition}
:label: prop-additively-principal-rules

Let $\alpha$, $\beta$, $\gamma$, and $\delta$ be ordinals.

1. If $\alpha<\omega^\beta\leq\gamma$, then $\alpha+\gamma=\gamma$.
1. Let $\delta$ be additively principal. If $\delta>1$, then $\delta$ is a limit
   ordinal. If $\alpha<\delta$, then $\alpha n<\delta$ for every $n\in\mathbb{N}$.
1. If $\delta\neq1$ is additively principal, then so is $\alpha\delta$. If $\delta$ is
   additively principal, then so is $\delta^\beta$.
1. If $\alpha\geq1$, then $\omega^{\log_\omega\alpha}$ is the least ordinal
   $\beta\leq\alpha$ with $\alpha-\beta<\alpha$.
:::

:::{prf:proof}
(1) Write $\gamma=\omega^\beta+\rho$. By {prf:ref}`thm-additively-principal`(2),
$\alpha+\gamma=(\alpha+\omega^\beta)+\rho=\omega^\beta+\rho=\gamma$.

(2) If $\delta>1$, then $\delta=\omega^\beta$ with $\beta\geq1$ by
{prf:ref}`thm-additively-principal`, and this is a limit ordinal by
{prf:ref}`prop-limit-ordinal-arithmetic`(3). The second statement holds for
$n=0$, since $0\leq\alpha<\delta$, and it passes from $n$ to $n+1$ because
$\alpha(n+1)=\alpha n+\alpha$.

(3) If $\alpha\delta=0$, there is nothing to show. Let $\alpha,\delta\geq1$. Then
$\delta=\omega^\beta$ with $\beta\geq1$. Let $\eta=\log_\omega\alpha$. As
$\omega^\eta\leq\alpha<\omega^{\eta+1}=\sup_{n<\omega}\omega^\eta n$, there is
$n\geq1$ with $\omega^\eta\leq\alpha\leq\omega^\eta n$. Write $\beta=1+\beta'$. Since
$n\omega=\omega$ by {prf:ref}`prop-omega-arithmetic`(2), $n\delta=
n\omega\,\omega^{\beta'}=\delta$, and
$$
\omega^{\eta+\beta}=\omega^\eta\delta\leq\alpha\delta\leq\omega^\eta n\delta=
\omega^{\eta+\beta}.
$$
So $\alpha\delta$ is a power of $\omega$. If $\delta=\omega^\gamma$, then
$\delta^\beta=\omega^{\gamma\beta}$; and $0^\beta$ is $0$ or $1=\omega^0$.

(4) Let $\gamma=\log_\omega\alpha$ and $\alpha=\omega^\gamma n+\rho$ with
$1\leq n<\omega$ and $\rho<\omega^\gamma$. If $\beta<\omega^\gamma$, then
$\beta+\alpha=\alpha$ by (1), so $\alpha-\beta=\alpha$. One has
$\alpha-\omega^\gamma=\omega^\gamma(n-1)+\rho<\omega^\gamma n\leq\alpha$.
:::

:::{prf:theorem} Multiplicatively principal ordinals
:label: thm-multiplicatively-principal

Let $\delta$ be an ordinal.

1. $\delta$ is multiplicatively principal if and only if $\delta\leq2$ or
   $\delta=\omega^{\omega^\beta}$ for some ordinal $\beta$.
1. $\delta$ is multiplicatively principal if and only if $\alpha\delta=\delta$ for
   every $\alpha$ with $1\leq\alpha<\delta$.
1. If $\delta\neq2$ is multiplicatively principal, then $\delta$ is additively
   principal.
1. If $\delta>2$ is multiplicatively principal and $\alpha\geq1$, then
   $\alpha\delta=\delta^{\gamma+1}$ with $\gamma=\log_\delta\alpha$.
:::

:::{prf:proof}
(1) The ordinals $0$, $1$, and $2$ are multiplicatively principal, since $0\cdot0=0$ and
$\alpha\beta\leq1$ for $\alpha,\beta\leq1$. Let $\delta=\omega^{\omega^\beta}$ and
$\alpha,\alpha'<\delta$. If $\beta=0$, then $\delta=\omega$, and the product of two
natural numbers is a natural number. Let $\beta\geq1$. Then $\omega^\beta$ is a limit
ordinal by {prf:ref}`prop-limit-ordinal-arithmetic`(3). By
{prf:ref}`prop-omega-arithmetic`(5) there are $\gamma,\gamma'<\omega^\beta$ with
$\alpha<\omega^{\gamma+1}$ and $\alpha'<\omega^{\gamma'+1}$, because
$\omega^\gamma n\leq\omega^{\gamma+1}$. The ordinals $\gamma+1$ and $\gamma'+1$ are
smaller than $\omega^\beta$, and so is their sum by
{prf:ref}`thm-additively-principal`. Hence
$\alpha\alpha'\leq\omega^{(\gamma+1)+(\gamma'+1)}<\delta$.

Conversely, let $\delta>2$ be multiplicatively principal. If $\alpha<\delta$, then
$\alpha+\alpha=\alpha2<\delta$. By {prf:ref}`thm-additively-principal`,
$\delta=\omega^\gamma$ for some $\gamma$, and $\gamma\geq1$. If $\xi,\eta<\gamma$, then
$\omega^\xi,\omega^\eta<\delta$, so $\omega^{\xi+\eta}=\omega^\xi\omega^\eta<
\omega^\gamma$ and $\xi+\eta<\gamma$. So $\gamma$ is additively principal and
$\gamma=\omega^\beta$ for some $\beta$.

(2) Let $\delta$ be multiplicatively principal and $1\leq\alpha<\delta$. Then
$\delta\geq2$. If $\delta=2$, then $\alpha=1$ and $\alpha\delta=\delta$. Otherwise
$\delta$ is a limit ordinal by (1) and
{prf:ref}`prop-limit-ordinal-arithmetic`(3), the function
$\xi\mapsto\alpha\xi$ is normal by {prf:ref}`prop-normal-function-basic`(7), and
$\alpha\delta=\delta$ by {prf:ref}`prop-principal-ordinals`(4). Conversely,
suppose that $\alpha\delta=\delta$ whenever $1\leq\alpha<\delta$, and let
$\alpha,\alpha'<\delta$. If $\alpha=0$, then $\alpha\alpha'=0\leq\alpha'<\delta$.
Otherwise $\alpha\alpha'<\alpha\delta=\delta$.

(3) By (1), $\delta$ is $0$, $1=\omega^0$, or a power of $\omega$, and
{prf:ref}`thm-additively-principal` applies.

(4) By {prf:ref}`thm-ordinal-division`(3) there is $\zeta$ with
$1\leq\zeta<\delta$ and $\delta^\gamma\leq\alpha<\delta^\gamma(\zeta+1)$. Since
$\delta$ is a limit ordinal, $\zeta+1<\delta$, and $(\zeta+1)\delta=\delta$ by (2).
Hence
$$
\delta^{\gamma+1}=\delta^\gamma\delta\leq\alpha\delta\leq
\delta^\gamma(\zeta+1)\delta=\delta^{\gamma+1}.
$$
:::

:::{prf:theorem} Exponentially principal ordinals
:label: thm-exponentially-principal

Let $\delta$ be an ordinal.

1. $\delta$ is exponentially principal if and only if $\delta\in\{0,2,\omega\}$ or
   $\omega^\delta=\delta$.
1. $\omega^\delta=\delta$ if and only if $\delta>\omega$ and $\delta$ is exponentially
   principal.
1. If $\delta$ is exponentially principal, then $\delta$ is multiplicatively
   principal.
:::

:::{prf:proof}
Suppose that $\omega^\delta=\delta$. As $\omega^0=1$, $\delta\geq1$; hence
$\delta=\omega^\delta\geq\omega$, and $\delta=\omega^\delta\geq\omega^\omega>\omega$. The
ordinal $\delta=\omega^\delta$ is a limit ordinal by
{prf:ref}`prop-limit-ordinal-arithmetic`(3). It is multiplicatively principal by
{prf:ref}`thm-multiplicatively-principal`(1), since
$\delta=\omega^\delta=\omega^{\omega^\delta}$. Let $\alpha,\beta<\delta$. As
$\alpha<\omega^\delta=\sup_{0<\gamma<\delta}\omega^\gamma$, there is $\gamma<\delta$ with
$\alpha<\omega^\gamma$. Then $\gamma\beta<\delta$ and
$\alpha^\beta\leq(\omega^\gamma)^\beta=\omega^{\gamma\beta}<\omega^\delta=\delta$. So
$\delta$ is exponentially principal.

The ordinal $0$ is exponentially principal. So is $2$, since $\alpha^\beta\leq1$ for
$\alpha,\beta\leq1$, and so is $\omega$, since the power of two natural numbers is a
natural number. Conversely, let $\delta$ be exponentially principal. It is not $1$, as
$0^0=1$. It is not a natural number $n\geq3$, as $(n-1)^2\geq2(n-1)\geq n$ and
$2<n$. Let $\delta>\omega$. If $\delta=\alpha+1$, then $\alpha\geq\omega$ and
$\alpha^2=\alpha\alpha\geq\alpha2=\alpha+\alpha\geq\alpha+1=\delta$, while
$\alpha,2<\delta$, which is impossible. So $\delta$ is a limit ordinal. The function
$\xi\mapsto\omega^\xi$ is normal and $\omega<\delta$, so $\omega^\delta=\delta$ by
{prf:ref}`prop-principal-ordinals`(4). This proves (1) and (2).

(3) The ordinals $0$, $2$, and $\omega=\omega^{\omega^0}$ are multiplicatively principal by
{prf:ref}`thm-multiplicatively-principal`(1), and for $\delta=\omega^\delta$ this was
shown above.
:::

(sec-cantor-normal-form)=
## Cantor normal form

:::{prf:theorem} Cantor normal form
:label: thm-cantor-normal-form

Let $\beta\geq2$ be an ordinal.

1. For every ordinal $\alpha$ there are exactly one $n\in\mathbb{N}$ and exactly one
   pair of sequences $\gamma_1>\gamma_2>\dots>\gamma_n$ and $\delta_1,\dots,\delta_n$ of
   ordinals with $1\leq\delta_i<\beta$ for $i=1,\dots,n$ and
   $$
   \alpha=\beta^{\gamma_1}\delta_1+\beta^{\gamma_2}\delta_2+\dots+\beta^{\gamma_n}\delta_n.
   $$
   This expression is the *Cantor normal form* of $\alpha$ to the base $\beta$. One
   has $n=0$ if and only if $\alpha=0$.
1. If $\alpha\geq1$ and $\gamma_1$ is the first exponent of its Cantor normal form to
   the base $\beta$, then $\gamma_1=\log_\beta\alpha\leq\alpha$, and for every ordinal
   $\gamma$ one has $\alpha<\beta^\gamma$ if and only if $\gamma_1<\gamma$.

For $\beta=\omega$ the coefficients $\delta_i$ are positive natural numbers.
:::

:::{prf:proof}
Call an expression as in (1) a normal form, and let its value be the ordinal on the right
side. The first step is that a normal form with $n\geq1$ has a value
$\beta^{\gamma_1}\delta_1+\rho$ with $\rho<\beta^{\gamma_1}$. This is shown by induction
on $n$. For $n=1$ one has $\rho=0$. For $n\geq2$ the ordinal $\rho$ is the value of the
normal form with the exponents $\gamma_2>\dots>\gamma_n$, so
$\rho=\beta^{\gamma_2}\delta_2+\rho'$ with $\rho'<\beta^{\gamma_2}$ by the induction
hypothesis, and $\rho<\beta^{\gamma_2+1}\leq\beta^{\gamma_1}$ by
{prf:ref}`prop-ordinal-division-rules`(5).

Existence is shown by induction on $\alpha$. For $\alpha=0$ take $n=0$. Let
$\alpha\geq1$. By {prf:ref}`thm-ordinal-division`(3),
$\alpha=\beta^{\gamma}\delta+\rho$ with $1\leq\delta<\beta$ and
$\rho<\beta^\gamma\leq\alpha$. By the induction hypothesis $\rho$ has a normal form. If
$\rho\geq1$ and $\gamma'$ is its first exponent, then
$\beta^{\gamma'}\leq\rho<\beta^\gamma$, so $\gamma'<\gamma$. Hence
$\beta^\gamma\delta$, followed by the normal form of $\rho$, is a normal form with value
$\alpha$.

Uniqueness is also shown by induction on $\alpha$. The value of a normal form with
$n\geq1$ is at least $\beta^{\gamma_1}\delta_1\geq1$, so $0$ has only the normal form with
$n=0$. Let $\alpha\geq1$. By the first step every normal form with value $\alpha$ gives a
representation $\alpha=\beta^{\gamma_1}\delta_1+\rho$ as in
{prf:ref}`thm-ordinal-division`(3), so that $\gamma_1=\log_\beta\alpha$, $\delta_1$,
and $\rho$ are determined by $\alpha$. As $\rho<\beta^{\gamma_1}\leq\alpha$, the normal
form of $\rho$ is determined by the induction hypothesis. This proves (1) and the
equality in (2). The other statements of (2) hold because
$\beta^\gamma\leq\alpha$ is equivalent to $\gamma\leq\log_\beta\alpha$, and
$\log_\beta\alpha\leq\alpha$, by {prf:ref}`prop-ordinal-division-rules`(4).
:::

:::{prf:proposition} Comparison of Cantor normal forms
:label: prop-cantor-normal-form-comparison

Let $\beta\geq2$ be an ordinal and let
$$
\alpha=\beta^{\gamma_1}\delta_1+\dots+\beta^{\gamma_m}\delta_m,\qquad
\alpha'=\beta^{\gamma'_1}\delta'_1+\dots+\beta^{\gamma'_n}\delta'_n
$$
be in Cantor normal form to the base $\beta$. One has $\alpha<\alpha'$ if and only if one
of the following two conditions holds.

1. $m<n$, and $\gamma_i=\gamma'_i$ and $\delta_i=\delta'_i$ for $i=1,\dots,m$.
1. There is $i\leq\min(m,n)$ such that $\gamma_j=\gamma'_j$ and $\delta_j=\delta'_j$ for
   all $j<i$, and such that either $\gamma_i<\gamma'_i$, or $\gamma_i=\gamma'_i$ and
   $\delta_i<\delta'_i$.

In other words, the lists of the pairs $(\gamma_i,\delta_i)$ are compared from the left. A
proper initial segment of a list is smaller. If neither list is an initial segment of the
other, their first unequal pairs are compared, by exponent first and then by coefficient.

:::

:::{prf:proof}
If the two normal forms are different, then one of the two conditions holds either for
$(\alpha,\alpha')$ or, with the roles of $\alpha$ and $\alpha'$ exchanged, for
$(\alpha',\alpha)$. So it is enough to show that each condition implies
$\alpha<\alpha'$. Under each condition the two normal forms have a common beginning, with
value $\sigma$ say, and $\alpha=\sigma+\rho$, $\alpha'=\sigma+\rho'$, where $\rho$ and
$\rho'$ are the values of the remaining parts. Since $\xi\mapsto\sigma+\xi$ is strictly
increasing, it is enough to show that $\rho<\rho'$. In (1) one has $\rho=0$ and
$\rho'\geq1$. In (2) let first $\gamma_i<\gamma'_i$. The first exponent of $\rho$ is
$\gamma_i$, so $\rho<\beta^{\gamma'_i}\leq\rho'$ by
{prf:ref}`thm-cantor-normal-form`(2). Let $\gamma_i=\gamma'_i$ and
$\delta_i<\delta'_i$. By the same theorem
$\rho=\beta^{\gamma_i}\delta_i+\tau$ with $\tau<\beta^{\gamma_i}$, so
$$
\rho<\beta^{\gamma_i}\delta_i+\beta^{\gamma_i}=\beta^{\gamma_i}(\delta_i+1)\leq
\beta^{\gamma_i}\delta'_i\leq\rho'.
$$
:::

:::{prf:example}
:label: ex-cantor-normal-form

The Cantor normal form of a natural number to the base $10$ lists its nonzero decimal
digits. To the base $\omega$ one has $\omega^{\omega}+\omega^23+5$ in normal form, with
the exponents $\omega>2>0$ and the coefficients $1$, $3$, and $5$. The product
$(\omega+1)(\omega+1)$ is $\omega^2+\omega+1$, by
{prf:ref}`prop-limit-ordinal-arithmetic`(4) with $\alpha=\gamma=\omega$ and
$\beta=1$. The first exponent $\gamma_1$ of $\alpha$ can be equal to $\alpha$: if
$\omega^\alpha=\alpha$, then $\omega^\alpha$ is the normal form of $\alpha$ to the base
$\omega$. The least such ordinal is $\varepsilon_0$, see also
{prf:ref}`prop-epsilon-numbers`. So the iterated normal form to the base $\omega$ is a
notation only for the ordinals below $\varepsilon_0$; compare
{prf:ref}`thm-ordinal-notation-values`. For larger ordinals compare
{prf:ref}`thm-veblen-normal-form`, in which $\varepsilon_0=\varphi_1(0)$.
:::

(sec-veblen-functions)=
## Veblen functions

:::{prf:definition} Veblen functions
:label: def-veblen-functions

Let $F$ be a normal function. A normal function $\varphi^F_\alpha$ is defined for every
ordinal $\alpha$ by recursion on $\alpha$. The function $\varphi^F_0$ is $F$. For
$\alpha\geq1$ the function $\varphi^F_\alpha$ is the enumerating function of the class
$$
\{\beta\in\mathrm{Ord}:\varphi^F_\xi(\beta)=\beta\text{ for every }\xi<\alpha\}.
$$
By {prf:ref}`thm-normal-function-fixed-points`(2) this class is unbounded and closed, so
its enumerating function exists and is normal, by
{prf:ref}`prop-enumerating-function`. The *Veblen functions* are the functions
$\varphi_\alpha=\varphi^F_\alpha$ for the normal function $F(\beta)=\omega^\beta$.

The recursion can be carried out with sets. Let $C_\alpha$ be the class of the values of
$\varphi^F_\alpha$. If $C$ is an unbounded class of ordinals, its enumerating function
$F_C$ maps $\beta$ to the element $\gamma$ of $C$ with
$\operatorname{otp}(C\cap\gamma)=\beta$. So, for $\alpha\geq1$, $\gamma$ is in
$C_\alpha$ if and only if $\gamma\in C_\xi$ and
$\operatorname{otp}(C_\xi\cap\gamma)=\gamma$ for every $\xi<\alpha$. For every ordinal
$\delta$ the set $C_\alpha\cap\delta$ is therefore determined by the sets
$C_\xi\cap\delta$ with $\xi<\alpha$, and {prf:ref}`thm-transfinite-induction`(3)
applies. For $\delta<\delta'$ the intersections with $\delta$ of the sets obtained for
$\delta'$ satisfy the recursion for $\delta$, so they are the sets obtained for
$\delta$, and together these sets give the classes $C_\alpha$.
:::

:::{prf:proposition} Properties of the Veblen functions
:label: prop-veblen-functions

Let $F$ be a normal function and write $\varphi_\alpha$ for $\varphi^F_\alpha$. Let
$\alpha$, $\alpha'$, $\beta$, $\beta'$, and $\gamma$ be ordinals.

1. $\varphi_\alpha$ is normal, and $\varphi_{\alpha+1}$ is the derivative of
   $\varphi_\alpha$. If $\alpha\geq1$, then $\gamma$ is a value of $\varphi_\alpha$ if and
   only if $\varphi_\xi(\gamma)=\gamma$ for every $\xi<\alpha$.
1. If $\alpha<\alpha'$, then
   $\varphi_\alpha(\varphi_{\alpha'}(\beta))=\varphi_{\alpha'}(\beta)$. If
   $\alpha\leq\alpha'$, then $\varphi_\alpha(\beta)\leq\varphi_{\alpha'}(\beta)$.
1. The ordinals $\varphi_\alpha(\beta)$ and $\varphi_{\alpha'}(\beta')$ are compared as
   follows. If $\alpha=\alpha'$, then
   $\varphi_\alpha(\beta)<\varphi_{\alpha'}(\beta')$ if and only if $\beta<\beta'$. If
   $\alpha<\alpha'$, then $\varphi_\alpha(\beta)<\varphi_{\alpha'}(\beta')$ if and only if
   $\beta<\varphi_{\alpha'}(\beta')$. If $\alpha'<\alpha$, then
   $\varphi_\alpha(\beta)<\varphi_{\alpha'}(\beta')$ if and only if
   $\varphi_\alpha(\beta)<\beta'$. The same holds with $=$, and with $\leq$, in place of
   $<$ on both sides.
1. If $F(0)\geq1$, then $\alpha\mapsto\varphi_\alpha(0)$ is a normal function, and
   $\alpha\leq\varphi_\alpha(0)\leq\varphi_\alpha(\beta)$ and
   $\beta\leq\varphi_\alpha(\beta)$.

:::

:::{prf:proof}
(2) First let $\alpha<\alpha'$. The first statement holds because
$\varphi_{\alpha'}(\beta)$ is a common fixed point of the functions $\varphi_\xi$ with
$\xi<\alpha'$. Since $\beta\leq\varphi_{\alpha'}(\beta)$ by
{prf:ref}`prop-normal-function-basic`(2), it follows that
$\varphi_\alpha(\beta)\leq\varphi_\alpha(\varphi_{\alpha'}(\beta))=
\varphi_{\alpha'}(\beta)$. For $\alpha=\alpha'$ the second statement is an equality.

(1) Normality and the last statement are part of {prf:ref}`def-veblen-functions`,
by {prf:ref}`prop-enumerating-function`(1). The values of $\varphi_{\alpha+1}$ are
the ordinals $\gamma$ with $\varphi_\xi(\gamma)=\gamma$ for every $\xi\leq\alpha$. If
$\varphi_\alpha(\gamma)=\gamma$ and $\xi<\alpha$, then
$\varphi_\xi(\gamma)=\varphi_\xi(\varphi_\alpha(\gamma))=\varphi_\alpha(\gamma)=\gamma$
by (2). So these values are the fixed points of $\varphi_\alpha$, and
$\varphi_{\alpha+1}$ is their enumerating function.

(3) The case $\alpha=\alpha'$ holds because $\varphi_\alpha$ is strictly increasing. If
$\alpha<\alpha'$, then
$\varphi_{\alpha'}(\beta')=\varphi_\alpha(\varphi_{\alpha'}(\beta'))$ by (2), so that the
comparison is that of the values of $\varphi_\alpha$ at $\beta$ and at
$\varphi_{\alpha'}(\beta')$. If $\alpha'<\alpha$, then
$\varphi_\alpha(\beta)=\varphi_{\alpha'}(\varphi_\alpha(\beta))$, and the comparison is
that of the values of $\varphi_{\alpha'}$ at $\varphi_\alpha(\beta)$ and at $\beta'$.

(4) By (2), $\varphi_\alpha(0)\geq F(0)\geq1$ for every $\alpha$. If $\alpha<\alpha'$,
then $0<\varphi_{\alpha'}(0)$ and (3) give $\varphi_\alpha(0)<\varphi_{\alpha'}(0)$. So
the function $\alpha\mapsto\varphi_\alpha(0)$ is strictly increasing. Let $\lambda$ be a
limit ordinal and $\sigma=\sup_{\eta<\lambda}\varphi_\eta(0)$. Then
$\sigma\leq\varphi_\lambda(0)$. Let $\xi<\lambda$. The ordinal $\sigma$ is also the
supremum of the nonempty set $X=\{\varphi_\eta(0):\xi<\eta<\lambda\}$, whose elements are
fixed points of $\varphi_\xi$ by (2), and
$\varphi_\xi(\sigma)=\sup_{\zeta\in X}\varphi_\xi(\zeta)=\sup X=\sigma$ by
{prf:ref}`prop-normal-function-basic`(4). As this holds for every $\xi<\lambda$,
$\sigma$ is a value of $\varphi_\lambda$, so $\varphi_\lambda(0)\leq\sigma$. Hence the
function is continuous. The inequalities follow from
{prf:ref}`prop-normal-function-basic`(2) and the monotonicity of
$\varphi_\alpha$.
:::

:::{prf:theorem} Normal form with Veblen functions
:label: thm-veblen-normal-form

Let $\varphi_\alpha$ be the Veblen functions, with $\varphi_0(\beta)=\omega^\beta$.

1. $\alpha<\varphi_\alpha(\alpha)$ for every ordinal $\alpha$, and every value of every
   function $\varphi_\alpha$ is a power of $\omega$.
1. For every ordinal $\gamma$ there is exactly one pair $(\alpha,\beta)$ of ordinals
   with $\omega^\gamma=\varphi_\alpha(\beta)$ and $\beta<\varphi_\alpha(\beta)$. It
   satisfies $\alpha\leq\gamma$ and $\beta\leq\gamma$.
1. Let $(\alpha,\beta)$ be the pair of (2). For an ordinal $\xi$ the ordinal
   $\omega^\gamma$ is a value of $\varphi_\xi$ if and only if $\xi\leq\alpha$.

:::

:::{prf:proof}
(1) Since $\varphi_0(0)=1$, {prf:ref}`prop-veblen-functions`(4) applies. For
$\alpha=0$, $0<1=\varphi_0(0)$. For $\alpha\geq1$,
$\alpha\leq\varphi_\alpha(0)<\varphi_\alpha(\alpha)$. A value $\delta$ of
$\varphi_\alpha$ with $\alpha\geq1$ satisfies $\delta=\varphi_0(\delta)=\omega^\delta$ by
{prf:ref}`prop-veblen-functions`(1).

(2) and (3) Let $\delta=\omega^\gamma$. By (1), $\varphi_\delta(\delta)\neq\delta$. Let
$\alpha$ be the least ordinal with $\varphi_\alpha(\delta)\neq\delta$. Then $\delta$ is a
value of $\varphi_\alpha$: for $\alpha=0$ because $\delta=\varphi_0(\gamma)$, and for
$\alpha\geq1$ by {prf:ref}`prop-veblen-functions`(1). Let
$\delta=\varphi_\alpha(\beta)$. Then $\beta\leq\delta$, and
$\beta\neq\delta$ since $\varphi_\alpha(\delta)\neq\delta$. This shows the existence. If
also $\delta=\varphi_{\alpha'}(\beta')$ with $\beta'<\delta$, then $\alpha<\alpha'$ would
give $\beta=\varphi_{\alpha'}(\beta')=\delta$ by
{prf:ref}`prop-veblen-functions`(3), and $\alpha'<\alpha$ would give
$\beta'=\delta$. So $\alpha=\alpha'$, and $\beta=\beta'$ because $\varphi_\alpha$ is
injective. If $\alpha=0$, then $\beta=\gamma$. If $\alpha\geq1$, then
$\omega^\delta=\varphi_0(\delta)=\delta=\omega^\gamma$, so $\delta=\gamma$; hence
$\beta<\delta=\gamma$, and $\alpha\leq\varphi_\alpha(\beta)=\gamma$ by
{prf:ref}`prop-veblen-functions`(4).

For $\xi<\alpha$ one has $\varphi_\xi(\delta)=\delta$, so $\delta$ is a value of
$\varphi_\xi$, and it is a value of $\varphi_\alpha$. If $\xi>\alpha$, then a value
$\delta$ of $\varphi_\xi$ would satisfy $\varphi_\alpha(\delta)=\delta$, which is not the
case.
:::

(sec-epsilon-numbers)=
## Epsilon numbers and strongly critical ordinals

:::{prf:definition} Epsilon numbers, strongly critical ordinals
:label: def-epsilon-gamma-numbers

Let $\varphi_\alpha$ be the Veblen functions, with $\varphi_0(\beta)=\omega^\beta$. For
every ordinal $\alpha$ let $\varepsilon_\alpha=\varphi_1(\alpha)$. The ordinals
$\varepsilon_\alpha$ are the *epsilon numbers*; they are the ordinals $\delta$ with
$\omega^\delta=\delta$, and $\varepsilon_0$ is the least of them.

By {prf:ref}`prop-veblen-functions`(4) the function
$\alpha\mapsto\varphi_\alpha(0)$ is normal. Its derivative is denoted by
$\alpha\mapsto\Gamma_\alpha$. So the ordinals $\Gamma_\alpha$ are the ordinals $\delta$
with $\varphi_\delta(0)=\delta$, in increasing order. They are called
*strongly critical*.
:::

:::{prf:proposition} Epsilon numbers
:label: prop-epsilon-numbers

Let $E(\beta)=\omega^\beta$, and let $\alpha$ and $\delta$ be ordinals.

1. The function $\alpha\mapsto\varepsilon_\alpha$ is normal. One has
   $\omega^\delta=\delta$ if and only if $\delta=\varepsilon_\alpha$ for some ordinal
   $\alpha$, and $\varepsilon_\alpha>\omega$.
1. $\varepsilon_0=\sup_{n\in\mathbb{N}}E^n(0)$ and
   $\varepsilon_{\alpha+1}=\sup_{n\in\mathbb{N}}E^n(\varepsilon_\alpha+1)$. So
   $\delta<\varepsilon_0$ if and only if $\delta<E^n(0)$ for some $n\in\mathbb{N}$, and
   $E^n(0)<\varepsilon_0$ for every $n\in\mathbb{N}$. Here $E^0(0)=0$, $E^1(0)=1$,
   $E^2(0)=\omega$, $E^3(0)=\omega^\omega$, and so on.
1. If $\omega^\delta\leq\delta$, then $\varepsilon_0\leq\delta$.
1. The exponentially principal ordinals are $0$, $2$, $\omega$, and the epsilon
   numbers.

:::

:::{prf:proof}
The function $E$ is normal, and $\alpha\mapsto\varepsilon_\alpha=\varphi_1(\alpha)$ is
its derivative. So (1) and (2) are {prf:ref}`prop-derivative-normal-function`, with
{prf:ref}`thm-exponentially-principal`(2) for the inequality
$\varepsilon_\alpha>\omega$ and {prf:ref}`thm-normal-function-fixed-points`(3) for the
description of the ordinals $\delta<\varepsilon_0$. By induction
$E^n(0)<\varepsilon_0$, since $0<\varepsilon_0$, and $E^n(0)<\varepsilon_0$ implies
$E^{n+1}(0)<E(\varepsilon_0)=\varepsilon_0$.
(3) By {prf:ref}`prop-normal-function-basic`(2) the hypothesis gives
$\omega^\delta=\delta$. So $\delta$ is an epsilon number.
(4) This is (1) with {prf:ref}`thm-exponentially-principal`(1).
:::

:::{prf:proposition} The ordinals $\Gamma_\alpha$
:label: prop-gamma-numbers

Let $\varphi_\alpha$ be the Veblen functions, let $G(\alpha)=\varphi_\alpha(0)$, and let
$\alpha$ and $\delta$ be ordinals.

1. The function $\alpha\mapsto\Gamma_\alpha$ is normal. One has
   $\varphi_\delta(0)=\delta$ if and only if $\delta=\Gamma_\alpha$ for some ordinal
   $\alpha$.
1. $\Gamma_0=\sup_{n\in\mathbb{N}}G^n(0)$ and
   $\Gamma_{\alpha+1}=\sup_{n\in\mathbb{N}}G^n(\Gamma_\alpha+1)$. So $\delta<\Gamma_0$ if
   and only if $\delta<G^n(0)$ for some $n\in\mathbb{N}$, and $G^n(0)<\Gamma_0$ for every
   $n\in\mathbb{N}$. Here $G^0(0)=0$, $G^1(0)=1$, $G^2(0)=\varepsilon_0$,
   $G^3(0)=\varphi_{\varepsilon_0}(0)$, and so on.
1. If $\varphi_\delta(0)\leq\delta$, then $\Gamma_0\leq\delta$.
1. $\varepsilon_0<\Gamma_\alpha$.
:::

:::{prf:proof}
The function $G$ is normal by {prf:ref}`prop-veblen-functions`(4), as
$\varphi_0(0)=1$, and $\alpha\mapsto\Gamma_\alpha$ is its derivative. So (1) and the
equalities of (2) are {prf:ref}`prop-derivative-normal-function`, and the
description of the ordinals $\delta<\Gamma_0$ is
{prf:ref}`thm-normal-function-fixed-points`(3). One has $G(0)=\omega^0=1>0$, so $0$ is
not a fixed point of $G$ and $0<\Gamma_0$; and $G^n(0)<\Gamma_0$ implies
$G^{n+1}(0)<G(\Gamma_0)=\Gamma_0$.
(3) By {prf:ref}`prop-normal-function-basic`(2) the hypothesis gives
$G(\delta)=\delta$, so $\delta$ is one of the ordinals $\Gamma_\alpha$, and
$\Gamma_0\leq\delta$.
(4) By (2), $\varepsilon_0=G^2(0)<\Gamma_0\leq\Gamma_\alpha$.
:::

:::{prf:proposition}
:label: prop-gamma-numbers-closed

Let $\varphi_\alpha$ be the Veblen functions and let $\delta\geq1$ be an ordinal. One has
$\delta=\Gamma_\alpha$ for some ordinal $\alpha$ if and only if
$\varphi_\xi(\eta)<\delta$ for all $\xi,\eta<\delta$.
:::

:::{prf:proof}
Let $\delta=\Gamma_\alpha$, so that $\varphi_\delta(0)=\delta$, and let
$\xi,\eta<\delta$. Then
$\varphi_\xi(\eta)<\varphi_\xi(\delta)=\varphi_\xi(\varphi_\delta(0))=
\varphi_\delta(0)=\delta$ by {prf:ref}`prop-veblen-functions`(2). Conversely, let
$\delta$ satisfy the condition. If $\xi<\delta$, then
$\xi+1\leq\varphi_\xi(\xi)<\delta$ by {prf:ref}`thm-veblen-normal-form`(1). So
$\delta$ is a limit ordinal by {prf:ref}`prop-successor-ordinals`(2), and the
continuity in {prf:ref}`prop-veblen-functions`(4) gives
$\varphi_\delta(0)=\sup_{\xi<\delta}\varphi_\xi(0)\leq\delta$. Since
$\delta\leq\varphi_\delta(0)$, $\delta$ is one of the ordinals $\Gamma_\alpha$.
:::

:::{prf:proposition} Cardinality of the values
:label: prop-veblen-cardinality

Let $\varphi_\alpha$ be the Veblen functions, let $\alpha$ and $\beta$ be ordinals, and let
$\kappa$ be an uncountable cardinal.

1. $|\varphi_\alpha(\beta)|\leq\max(|\alpha|,|\beta|,\aleph_0)$, with equality if
   $\alpha\geq1$ or $\beta\geq1$.
1. $|\varepsilon_\alpha|=|\Gamma_\alpha|=\max(|\alpha|,\aleph_0)$.
1. If $\alpha,\beta<\kappa$, then $\varphi_\alpha(\beta)<\kappa$,
   $\varepsilon_\alpha<\kappa$, and $\Gamma_\alpha<\kappa$. In particular the ordinals
   $\varepsilon_0$ and $\Gamma_0$ are countable.
:::

:::{prf:proof}
Let $\mu$ be an infinite cardinal, and call an ordinal $\xi$ small if $|\xi|\leq\mu$. An
ordinal that is smaller than a small ordinal is small; $\xi+1$ is small if $\xi$ is; and
the supremum of a set $X$ of small ordinals with $|X|\leq\mu$, which is the union of $X$,
is small by {prf:ref}`thm-cardinal-absorption`(3). If $\xi$ is small, then so is
$\xi\omega$, which is equinumerous with $\xi\times\omega$ by
{prf:ref}`prop-order-type-sum-product`. Hence $\omega^\beta$ is small for every
small $\beta$, by induction on $\beta$.

Let $(F_i)_{i\in I}$ be a nonempty family of normal functions with $|I|\leq\mu$ that map
small ordinals to small ordinals, and let $D$ be its derivative. If $\alpha$ is small, the
ordinals $F_{i_1}(\cdots F_{i_n}(\alpha)\cdots)$ are small, and there are at most
$\max(|I|,\aleph_0)\leq\mu$ of them by
{prf:ref}`thm-finite-sequences-cardinality`(1). So the least common fixed point
$N(\alpha)\geq\alpha$ is small by {prf:ref}`thm-normal-function-fixed-points`(1). By
{prf:ref}`prop-derivative-normal-function`(2) and induction on $\beta$, $D(\beta)$
is small for every small $\beta$; at a limit ordinal $\beta$ it is the supremum of
$|\beta|\leq\mu$ small ordinals.

It follows by induction on $\alpha$ that $\varphi_\alpha(\beta)$ is small if $\alpha$ and
$\beta$ are small: for $\alpha=0$ this was shown, and for $\alpha\geq1$ the function
$\varphi_\alpha$ is the derivative of the family $(\varphi_\xi)_{\xi<\alpha}$. With
$\mu=\max(|\alpha|,|\beta|,\aleph_0)$ this is the inequality in (1). If $\alpha\geq1$,
then $\varphi_\alpha(\beta)$ is at least $\alpha$, $\beta$, and
$\varphi_1(0)=\varepsilon_0>\omega$, by {prf:ref}`prop-veblen-functions` and
{prf:ref}`prop-epsilon-numbers`(1); if $\beta\geq1$, then
$\varphi_0(\beta)=\omega^\beta$ is at least $\beta$ and $\omega$. So equality holds in these
cases. The function
$G(\xi)=\varphi_\xi(0)$ maps small ordinals to small ordinals, and
$\alpha\mapsto\Gamma_\alpha$ is its derivative; so $\Gamma_\alpha$ is small if $\alpha$
is small. As $\Gamma_\alpha\geq\alpha$ and $\Gamma_\alpha>\varepsilon_0$ by
{prf:ref}`prop-gamma-numbers`, this proves (2), where
$\varepsilon_\alpha=\varphi_1(\alpha)$.

(3) By (1) and (2) the cardinalities of these ordinals are at most
$\max(|\alpha|,|\beta|,\aleph_0)<\kappa$, while an ordinal $\xi\geq\kappa$ has
cardinality at least $\kappa$. The case of the least uncountable cardinal $\kappa$ and
$\alpha=0$ is the last statement.
:::

:::{prf:remark} Change of the starting function
:label: rem-veblen-indexing

The indexing is such that $\varphi_0(\beta)=\omega^\beta$ and
$\varphi_1(\beta)=\varepsilon_\beta$. Starting from one of the functions of the sequence
shifts the index. If $F$ is a normal function and $G=\varphi^F_\beta$, then
$\varphi^G_\alpha=\varphi^F_{\beta+\alpha}$ for every $\alpha$. Indeed, by induction on
$\alpha\geq1$, the values of $\varphi^G_\alpha$ are the common fixed points $\gamma$ of
the functions $\varphi^F_\eta$ with $\beta\leq\eta<\beta+\alpha$, and these satisfy
$\varphi^F_\eta(\gamma)=\varphi^F_\eta(\varphi^F_\beta(\gamma))= \varphi^F_\beta(\gamma)=\gamma$
for $\eta<\beta$ as well. For example, the functions that start with
$\alpha\mapsto\varepsilon_\alpha$ are the functions $\varphi_{1+\alpha}$. For $\alpha\geq\omega$
they are the functions $\varphi_\alpha$ themselves, since $1+\alpha=\alpha$.
:::

(sec-ordinals-order-topology)=
## The order topology and transfinite iteration

:::{prf:definition} Order topology of an ordinal
:label: def-order-topology-ordinals

Every ordinal $\delta$ is given its order topology ({prf:ref}`def-order-topology`). This is the
coarsest topology on $\delta$ in which the sets $\{\eta\in\delta:\eta<\xi\}$ and
$\{\eta\in\delta:\eta>\xi\}$ are open for every $\xi\in\delta$. For ordinals $\beta<\alpha$ let
$(\beta,\alpha]=\{\xi:\beta<\xi\leq\alpha\}$.
:::

:::{prf:proposition} The order topology of an ordinal
:label: prop-order-topology-ordinals

Let $\delta$ be an ordinal with its order topology, let $A\subseteq\delta$, and let
$\alpha<\delta$.

1. The set $\{\alpha\}$ is open in $\delta$ if and only if $\alpha$ is not a limit
   ordinal. The set $A$ is open in $\delta$ if and only if for every limit ordinal
   $\lambda\in A$ there is $\beta<\lambda$ with $(\beta,\lambda]\subseteq A$.
1. The ordinal $\alpha$ is in the closure of $A$ if and only if $\alpha=\sup B$ for some
   nonempty $B\subseteq A$, and if and only if the set $A\cap(\alpha+1)$ is nonempty and has
   the supremum $\alpha$.
1. Every neighbourhood of $\alpha$ contains an element of $A$ different from $\alpha$ if
   and only if $\alpha\geq1$ and for every $\beta<\alpha$ there is $\xi\in A$ with
   $\beta<\xi<\alpha$. In this case $\alpha$ is a limit ordinal.
1. The set $A$ is closed in $\delta$ if and only if $\sup B\in A$ for every nonempty
   $B\subseteq A$ with $\sup B<\delta$.
1. A class $C$ of ordinals is closed, that is, $\sup X\in C$ for every nonempty set
   $X\subseteq C$, if and only if $C\cap\eta$ is closed in $\eta$ for every ordinal
   $\eta$.

:::

:::{prf:proof}
The set $\{0\}$ is open in $\delta$ if $\delta\geq1$: it is $\{\xi:\xi<1\}$ or $\delta$.
Let $\alpha\geq1$. For $\beta<\alpha$ the set $(\beta,\alpha]$ is open, since it is the
intersection of $\{\xi:\xi>\beta\}$ with $\{\xi:\xi<\alpha+1\}$ if $\alpha+1<\delta$, and
equal to $\{\xi:\xi>\beta\}$ if $\alpha+1=\delta$. Every open set $U$ with $\alpha\in U$
contains one of these sets. Indeed $U$ contains an intersection of finitely many sets of
the form $\{\xi:\xi<\gamma\}$ with $\alpha<\gamma$ and $\{\xi:\xi>\gamma\}$ with
$\gamma<\alpha$. The set $(\beta,\alpha]$ is contained in it if $\beta$ is the greatest of
the ordinals $\gamma$ of the second kind, or $\beta=0$ if there are none.

(1) If $\alpha=\beta+1$, then $\{\alpha\}=(\beta,\alpha]$ is open. If $\alpha$ is a limit
ordinal, then $(\beta,\alpha]$ contains $\beta+1\neq\alpha$ for every $\beta<\alpha$, so
$\{\alpha\}$ is not open. A set is open if and only if it contains a neighbourhood of each
of its elements, and for the elements that are not limit ordinals this is always the case.

(2) Let $\alpha$ be in the closure of $A$. If $\alpha\in A$, take $B=\{\alpha\}$. Let
$\alpha\notin A$. Then $\{\alpha\}$ is not open, so $\alpha\geq1$, and for every
$\beta<\alpha$ there is $\xi\in A\cap(\beta,\alpha]$, and $\xi\neq\alpha$. So
$B=A\cap\alpha$ is nonempty, and $\beta<\sup B\leq\alpha$ for every $\beta<\alpha$; hence
$\sup B=\alpha$. If $\alpha=\sup B$ with $\emptyset\neq B\subseteq A$, then
$B\subseteq A\cap(\alpha+1)$, and $A\cap(\alpha+1)$ is nonempty with the supremum
$\alpha$. Suppose finally that $A\cap(\alpha+1)$ is nonempty with the supremum $\alpha$. If
$\alpha\in A$, it is in the closure. Otherwise $\alpha\geq1$, and for every $\beta<\alpha$
there is $\xi\in A$ with $\beta<\xi\leq\alpha$. So $A$ meets every neighbourhood of
$\alpha$.

(3) For $\alpha=0$ the neighbourhood $\{0\}$ contains no other element. For $\alpha\geq1$
the equivalence follows from the description of the neighbourhoods. If $\alpha=\gamma+1$,
there is no $\xi$ with $\gamma<\xi<\alpha$.

(4) The set $A$ is closed if and only if it contains every $\alpha<\delta$ in its closure,
so the statement follows from (2).

(5) If $C$ is closed, then every $C\cap\eta$ is closed in $\eta$ by (4). Conversely, let
$X\subseteq C$ be a nonempty set and $\eta=\sup X+1$. Then $X\subseteq C\cap\eta$ and
$\sup X<\eta$, so $\sup X\in C$ by (4).
:::

:::{prf:proposition} Continuity of normal functions
:label: prop-normal-function-continuous

Let $\delta$ and $\delta'$ be ordinals and let $F\colon\delta\to\delta'$ be strictly
increasing. The function $F$ is normal, that is, $F(\lambda)=\sup_{\xi<\lambda}F(\xi)$ for
every limit ordinal $\lambda<\delta$, if and only if $F$ is continuous for the order
topologies of $\delta$ and $\delta'$.
:::

:::{prf:proof}
Let $F$ be normal, let $\alpha<\delta$, and let $V$ be an open set of $\delta'$ with
$F(\alpha)\in V$. A neighbourhood of $\alpha$ that $F$ maps into $V$ is required. If
$\alpha$ is not a limit ordinal, then $\{\alpha\}$ is one by
{prf:ref}`prop-order-topology-ordinals`(1). Let $\alpha$ be a limit ordinal. The
ordinal $F(\alpha)$ is the supremum of the set $\{F(\xi):\xi<\alpha\}$, which has no
greatest element; so $F(\alpha)$ is a limit ordinal by
{prf:ref}`prop-supremum-ordinals`(3). By
{prf:ref}`prop-order-topology-ordinals`(1) there is $\beta'<F(\alpha)$ with
$(\beta',F(\alpha)]\subseteq V$. There is $\beta<\alpha$ with $\beta'<F(\beta)$, and $F$
maps the neighbourhood $(\beta,\alpha]$ of $\alpha$ into $(\beta',F(\alpha)]$.

Conversely, let $F$ be continuous, let $\lambda<\delta$ be a limit ordinal, and
$\sigma=\sup_{\xi<\lambda}F(\xi)$. Then $\sigma\leq F(\lambda)$. Suppose that
$\sigma<F(\lambda)$. The set $\{\eta\in\delta':\eta>\sigma\}$ is open and contains
$F(\lambda)$, so by {prf:ref}`prop-order-topology-ordinals`(1) there is
$\beta<\lambda$ with $F(\xi)>\sigma$ for every $\xi\in(\beta,\lambda]$. As
$\beta+1<\lambda$, this contradicts $F(\beta+1)\leq\sigma$.
:::

:::{prf:definition} Complete lattice, transfinite iteration
:label: def-transfinite-iteration

A *complete lattice* is a partially ordered set $L$ in which every subset $A$ has a
least upper bound $\bigvee A$ and a greatest lower bound $\bigwedge A$. Its least element
is $\bot=\bigvee\emptyset$ and its greatest element is $\top=\bigwedge\emptyset$. Write
$x\vee y=\bigvee\{x,y\}$ and $x\wedge y=\bigwedge\{x,y\}$. A map $f\colon L\to L$ is
*monotone* if $x\leq y$ implies $f(x)\leq f(y)$.

Let $L$ be a complete lattice, let $f\colon L\to L$ be monotone, and let $x\in L$. The
*transfinite iterates* of $f$ from $x$, upwards and downwards, are defined for every
ordinal $\alpha$ by the recursions
$$
f^{(\alpha)}(x)=x\vee\bigvee_{\xi<\alpha}f(f^{(\xi)}(x)),\qquad
f_{(\alpha)}(x)=x\wedge\bigwedge_{\xi<\alpha}f(f_{(\xi)}(x)).
$$
The downward iterates are the upward iterates for the reverse order of $L$, which is again
a complete lattice on which $f$ is monotone.
:::

:::{prf:theorem} Fixed points by transfinite iteration
:label: thm-fixed-points-iteration

Let $L$ be a complete lattice, let $f\colon L\to L$ be monotone, let $x\in L$, and let
$\kappa=|L|^{+}$ be the least cardinal greater than $|L|$.

1. $f^{(0)}(x)=x$. If $\alpha\leq\beta$, then
   $f^{(\alpha)}(x)\leq f^{(\beta)}(x)$. If $\lambda$ is a limit ordinal, then
   $f^{(\lambda)}(x)=\bigvee_{\xi<\lambda}f^{(\xi)}(x)$. If $x\leq f(x)$, then
   $f^{(\alpha+1)}(x)=f(f^{(\alpha)}(x))$ for every ordinal $\alpha$.
1. If $y\in L$, $x\leq y$, $g\colon L\to L$ is monotone, and $f(z)\leq g(z)$ for every
   $z\in L$, then $f^{(\alpha)}(x)\leq g^{(\alpha)}(y)$ for every ordinal $\alpha$.
1. If $f^{(\alpha)}(x)$ is a fixed point of $f$, then
   $f^{(\beta)}(x)=f^{(\alpha)}(x)$ for every $\beta\geq\alpha$. If $x\leq f(x)$ and
   $f^{(\alpha)}(x)=f^{(\beta)}(x)$ for some $\alpha<\beta$, then $f^{(\alpha)}(x)$ is a
   fixed point of $f$.
1. If $x\leq f(x)$, then there is $\alpha<\kappa$ such that $f^{(\alpha)}(x)$ is a fixed
   point of $f$. So $f^{(\beta)}(x)=f^{(\kappa)}(x)$ for every $\beta\geq\kappa$, and
   $f^{(\kappa)}(x)$ is the least element $y$ of $L$ with $x\leq y$ and $f(y)=y$.
1. The least fixed point of $f$ is $f^{(\kappa)}(\bot)$, and the greatest fixed point of
   $f$ is $f_{(\kappa)}(\top)$.

By duality, the statements (1) to (4) hold for the downward iterates with the
inequalities between elements of $L$ reversed, with $\bigwedge$ in place of $\bigvee$,
and with the greatest element in place of the least in (4). The inequalities between
ordinals are not reversed. The existence of a least fixed point is called the
Knaster–Tarski theorem.
:::

:::{prf:proof}
Write $x_\alpha=f^{(\alpha)}(x)$. By definition, $x\leq x_\alpha$, and
$f(x_\xi)\leq x_\alpha$ if $\xi<\alpha$.

(1) For $\alpha=0$ the supremum over the empty set is $\bot$, so $x_0=x$. If
$\alpha\leq\beta$, the supremum that defines $x_\beta$ is over a larger set, so
$x_\alpha\leq x_\beta$. Let $\lambda$ be a limit ordinal and
$y=\bigvee_{\xi<\lambda}x_\xi$. Then $y\leq x_\lambda$. Conversely $x=x_0\leq y$, and
$f(x_\xi)\leq x_{\xi+1}\leq y$ for $\xi<\lambda$; so $x_\lambda\leq y$. Let $x\leq f(x)$.
Then $f(x_\alpha)\leq x_{\alpha+1}$. Conversely $x\leq f(x)\leq f(x_\alpha)$, and
$f(x_\xi)\leq f(x_\alpha)$ for $\xi\leq\alpha$, since $f$ is monotone; so
$x_{\alpha+1}\leq f(x_\alpha)$.

(2) If $f^{(\xi)}(x)\leq g^{(\xi)}(y)$ for every $\xi<\alpha$, then
$f(f^{(\xi)}(x))\leq f(g^{(\xi)}(y))\leq g(g^{(\xi)}(y))$ for $\xi<\alpha$, and the
inequality for $\alpha$ follows. So the statement holds by induction.

(3) Let $f(x_\alpha)=x_\alpha$, let $\beta\geq\alpha$, and suppose that
$x_\xi=x_\alpha$ whenever $\alpha\leq\xi<\beta$. If $\xi<\alpha$, then
$f(x_\xi)\leq x_\alpha$, and if $\alpha\leq\xi<\beta$, then
$f(x_\xi)=f(x_\alpha)=x_\alpha$. Hence $x_\beta\leq x_\alpha$, and equality holds by (1).
The first statement follows by induction on $\beta$. Let $x\leq f(x)$ and
$x_\alpha=x_\beta$ with $\alpha<\beta$. By (1),
$x_\alpha\leq x_{\alpha+1}\leq x_\beta=x_\alpha$ and
$f(x_\alpha)=x_{\alpha+1}=x_\alpha$.

(4) If the elements $x_\alpha$ with $\alpha<\kappa$ were pairwise distinct, then
$\alpha\mapsto x_\alpha$ would be an injective map from $\kappa$ to $L$, and
$\kappa\leq|L|$, against the choice of $\kappa$. So $x_\alpha=x_\beta$ for some
$\alpha<\beta<\kappa$, and $x_\alpha$ is a fixed point by (3). By (3) again
$x_\beta=x_\alpha=x_\kappa$ for every $\beta\geq\kappa$. Let $y\in L$ with $x\leq y$ and
$f(y)=y$. If $x_\xi\leq y$ for every $\xi<\beta$, then $f(x_\xi)\leq f(y)=y$ for
$\xi<\beta$, and $x_\beta\leq y$. By induction $x_\beta\leq y$ for every $\beta$, in
particular $x_\kappa\leq y$.

(5) The first statement is (4) for $x=\bot$, and the second is the first for the reverse
order.
:::

The iteration can need more than $\omega$ steps. Let $\theta$ be an ordinal, let $L=\theta+1$ be the
chain of the ordinals at most $\theta$, and let $f(\xi)=\min(\xi+1,\theta)$. By induction
$f^{(\alpha)}(0)=\min(\alpha,\theta)$, so the first $\alpha$ for which $f^{(\alpha)}(0)$ is a fixed
point of $f$ is $\theta$. For $\theta=\omega+1$ one has $f(\omega)=\omega+1$, while the supremum of
the values $f(n)$ with $n<\omega$ is $\omega$.

% history

In 1897 Cantor proved that every countable infinite ordinal is in exactly one way a finite sum
$\omega^{\alpha_0}k_0+\dots+\omega^{\alpha_t}k_t$ with decreasing exponents and positive integers
$k_i$ {cite:p}`Cantor1897`. This is the case of countable ordinals and of the base $\omega$ in
{prf:ref}`thm-cantor-normal-form`. The same paper ends with a study of the countable solutions of
the equation $\omega^\varepsilon=\varepsilon$, which are called $\varepsilon$-numbers there (§20,
pp. 242–246 of {cite}`Cantor1897`). Hessenberg's book of 1906 has the normal form to the base
$\omega$ for all transfinite ordinals (Theorem LXIV, p. 101 of {cite}`Hessenberg1906`), determines
the ordinals that are principal for the sum and for the product (§§64–67 and 82 of
{cite}`Hessenberg1906`), and finds fixed points of functions that commute with limits by iteration
(§81, pp. 114–115 of {cite}`Hessenberg1906`). It also shows that $\omega^\kappa=\kappa$ for every
uncountable cardinal $\kappa$ (§83, Theorem LXXII, p. 119 of {cite}`Hessenberg1906`). The bound
$\varepsilon_\alpha<\kappa$ for $\alpha<\kappa$ in {prf:ref}`prop-veblen-cardinality` is a statement
on the enumeration of these solutions.

Veblen investigated in 1908 the strictly increasing functions of ordinals that are continuous at
limits (§1, p. 281 of {cite}`Veblen1908`). The Veblen functions come from this paper, in which the
passage from a function to its derivative is iterated transfinitely (§2, pp. 283–285 of
{cite}`Veblen1908`). The functions are considered there below an initial ordinal, and their
arguments start from $1$. Jacobsthal showed that every ordinal different from $0$ is in exactly one
way a finite sum, with non-increasing terms, of ordinals that play the part of prime numbers for the
addition (p. 163 of {cite}`Jacobsthal1909`). These are the additively principal ordinals different
from $0$, which are the powers of $\omega$ by {prf:ref}`thm-additively-principal`. The same paper
studies the principal ordinals of every operation that is defined by a recursion of a certain kind
(pp. 153–156 of {cite}`Jacobsthal1909`), and proves the normal form to an arbitrary base (§5, no. 6,
p. 189 of {cite}`Jacobsthal1909`). In 1914 Hausdorff gave normal functions their name (p. 114 of
{cite}`Hausdorff1914`), and described the powers of an ordinal different from $0$ as sets of
sequences with finitely many nonzero terms, in which two sequences are compared at the greatest
index at which they differ (pp. 155–156 and 171–172 of {cite}`Hausdorff1914`).

The Veblen functions give notations for ordinals beyond $\varepsilon_0$, which are used in proof
theory. In the 1960s Feferman (Theorem 6.10, p. 23 of {cite}`Feferman1964`) and Schütte (pp. 45–46
of {cite}`Schuette1965`) found independently that $\Gamma_0$ is the least ordinal that is not
reached by the transfinite progressions of predicative systems that they studied.

Knaster published in 1928 a result found together with Tarski, that every monotone map of the
subsets of a set to subsets of the same set has a fixed point (Lemma (L), pp. 133–134 of
{cite}`Knaster1928`). Tarski found the theorem for complete lattices in 1939 and published it with a
proof in 1955: the fixed points of a monotone map of a complete lattice into itself form a nonempty
complete lattice (Theorem 1 and note 2, pp. 286–287 of {cite}`Tarski1955`). In 1979 Cousot and
Cousot gave a constructive proof of Tarski's theorem by means of transfinite iterations
{cite:p}`CousotCousot1979`. The upward iterates are defined there, for the ordinals smaller than
$|L|^+$, by the equations of {prf:ref}`thm-fixed-points-iteration`(1) for successor and limit
ordinals, and the downward ones by the dual equations (Definition 2.1, p. 44 of
{cite}`CousotCousot1979`). They agree with the iterates $f^{(\alpha)}(x)$ of the text if
$x\leq f(x)$, and with the iterates $f_{(\alpha)}(x)$ if $f(x)\leq x$. Part (4) of the theorem is a
corollary there (Corollary 3.3, p. 47 of {cite}`CousotCousot1979`).

The text follows Pohlers's book {cite:p}`Pohlers2009` for derivatives, principal ordinals, and
the Veblen functions, and Jech's book {cite:p}`Jech2003` for the fixed points of a single normal
function (Exercise 2.7 of {cite}`Jech2003`), the normal form to the base $\omega$ (Theorem 2.26
of {cite}`Jech2003`), and the number $\varepsilon_0$, which is obtained there by iteration from
$\omega$ (Exercise 2.12 of {cite}`Jech2003`). In Jech's book the powers of $\omega$ are
characterised among the limit ordinals, by the second condition of
{prf:ref}`thm-additively-principal` and by the condition stated after it (Exercise 2.13 of
{cite}`Jech2003`). Pohlers does not count $0$ among the principal ordinals (Definition 3.3.4 and
Exercise 3.3.15 of {cite}`Pohlers2009`), treats the normal form to an arbitrary base in Exercise
3.3.13 of {cite}`Pohlers2009`, and compares the closed sets and continuous functions with those
of the order topology for regular ordinals (Exercise 3.2.20 of {cite}`Pohlers2009`). The Veblen
functions are considered there for the starting function $\beta\mapsto\omega^\beta$, and the
class of the values of $\varphi_\alpha$ is denoted by $\mathit{Cr}(\alpha)$ (Definition 3.4.6 of
{cite}`Pohlers2009`). {prf:ref}`prop-veblen-functions` is contained in the results that follow
this definition, except for the continuity in the fourth part. Odifreddi has the same indexing
for finite indices, and attributes the hierarchy to Veblen's paper (Definition VIII.8.25 of
{cite}`Odifreddi1999`). {prf:ref}`thm-fixed-points-iteration` contains two exercises of Avigad's
book {cite:p}`Avigad2023`, one on the lattice of the subsets of a set (Exercise 1.2.3 of
{cite}`Avigad2023`) and one on complete lattices, where the name of Knaster and Tarski is used
(Exercise 3.4.6 of {cite}`Avigad2023`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the following files of the
directory `Mathlib/SetTheory/Ordinal`: `FixedPoint.lean` (by Violeta
Hernández Palacios and Mario Carneiro), `Principal.lean`, `Veblen.lean`,
and `Topology.lean` (by Violeta Hernández Palacios),
`CantorNormalForm.lean` (by Mario Carneiro and Violeta Hernández Palacios), and
`FixedPointApproximants.lean` (by Ira Fesefeldt); the continuity of normal
functions is in `Mathlib/Topology/Order/IsNormal.lean` (by Violeta Hernández
Palacios). {prf:ref}`prop-gamma-numbers-closed` and the comparison of Cantor
normal forms to an arbitrary base
({prf:ref}`prop-cantor-normal-form-comparison`) are not in these files.
