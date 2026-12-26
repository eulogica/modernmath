(sec-projections-extreme-points)=
# Projections and extreme points of the unit ball

The projections of a C*-algebra are the extreme points of the set of the positive elements of norm at most $1$. The extreme points of the
whole unit ball are partial isometries of a special kind. They exist only if the algebra has a unit, and then the unit and all unitary
elements are among them. So these elements are determined by the Banach space together with, in the first case, the order.

This page contains the following statements.

* {prf:ref}`def-projection-cstar`: projections, isometries, and partial isometries.
* {prf:ref}`prop-projection-criteria`: projections among the idempotent and the normal elements.
* {prf:ref}`lem-partial-isometry`: characterisations of partial isometries.
* {prf:ref}`prop-orthogonal-elements-norm`: the norm of a sum of orthogonal elements.
* {prf:ref}`thm-extreme-positive-ball`: the extreme points of the positive part of the unit ball.
* {prf:ref}`thm-extreme-self-adjoint-ball`: the extreme points of the self-adjoint part of the unit ball.
* {prf:ref}`thm-extreme-unit-ball`: the extreme points of the unit ball.
* {prf:ref}`cor-extreme-unitary`: unitary elements and isometries as extreme points.
* {prf:ref}`thm-extreme-point-unit`: extreme points and the existence of a unit.
* {prf:ref}`ex-extreme-points-cstar`: continuous functions, matrices, and operators.

Throughout, $A$ is a C*-algebra ({prf:ref}`def-cstar-algebra`), which need not have a unit, and $\widetilde{A}$ is its unitisation
({prf:ref}`prop-unitisation`), with $\widetilde{A}=A$ if $A$ has a unit. The unit ball of $A$ is $A_1=\{x\in A:\|x\|\leq1\}$. For
$x\in A$ we write $|x|=(x^*x)^{1/2}$. An expression like $(1-y)a(1-z)$, for $a,y,z\in A$, is computed in $\widetilde{A}$ and belongs to
$A$.

:::{prf:definition} Projections and partial isometries
:label: def-projection-cstar

A *projection* of $A$ is an element $p$ with $p=p^*=p^2$. Two projections $p$ and $q$ are *orthogonal* if $pq=0$. An element $v$
of $A$ is a *partial isometry* if $v^*v$ is a projection. If $A$ has a unit, $v$ is an *isometry* if $v^*v=1$, and a
*co-isometry* if $vv^*=1$.
:::

:::{prf:proposition} Characterisations of projections
:label: prop-projection-criteria

For $p\in A$ the following conditions are equivalent.

1. $p$ is a projection.
1. $p^2=p$ and $p$ is normal.
1. $p$ is normal and $\sigma(p)\subseteq\{0,1\}$.

In particular every projection is positive, and its norm is $0$ or $1$.
:::

:::{prf:proof}
(1) implies (2), because self-adjoint elements are normal. Let $p$ be normal. By {prf:ref}`cor-functional-calculus` in
$\widetilde{A}$, $p^2=p$ if and only if $\lambda^2=\lambda$ for all $\lambda\in\sigma(p)$, that is, if and only if
$\sigma(p)\subseteq\{0,1\}$. So (2) and (3) are equivalent. If they hold, then $\bar\lambda=\lambda$ on $\sigma(p)$, so $p^*=p$, and (1)
holds. The last claim follows from (3) and {prf:ref}`prop-normal-norm`.
:::

:::{prf:lemma} Characterisations of partial isometries
:label: lem-partial-isometry

For $v\in A$ the following conditions are equivalent.

1. $v$ is a partial isometry, that is, $v^*v$ is a projection.
1. $v=vv^*v$.
1. $vv^*$ is a projection.
:::

:::{prf:proof}
(1) implies (2). Let $p=v^*v$ be a projection, and let $w=v-vp$. Then

$$
w^*w=p-p^2-p^2+p^3=0,
$$

so $w=0$. (2) implies (1) and (3), because the elements $v^*v$ and $vv^*$ are self-adjoint, and $v^*vv^*v=v^*v$ and $vv^*vv^*=vv^*$. If
(3) holds, then $v^*$ is a partial isometry, so $v^*=v^*vv^*$, and the adjoint of this equation is (2).
:::

:::{prf:proposition} Sums of orthogonal elements
:label: prop-orthogonal-elements-norm

Let $a_1,\dots,a_n\in A$ with $a_j^*a_k=0$ and $a_ja_k^*=0$ for $j\neq k$. Then

$$
\|a_1+\dots+a_n\|=\max\{\|a_1\|,\dots,\|a_n\|\}.
$$

If $a,b\in A$ with $a^*b=0$ and $ab^*=0$, then $\|a+b\|=\|a-b\|=\max\{\|a\|,\|b\|\}$.
:::

:::{prf:proof}
Let $c_j=a_j^*a_j$ and $x=a_1+\dots+a_n$. Then $x^*x=c_1+\dots+c_n$, because $a_j^*a_k=0$ for $j\neq k$. We have
$c_jc_k=a_j^*(a_ja_k^*)a_k=0$ for $j\neq k$. So $c_1,\dots,c_n$ generate a commutative C*-algebra. By
{prf:ref}`thm-commutative-gelfand-naimark` we may view them as functions on a locally compact space, and at every point at most one of
them is different from $0$. So $\|x\|^2=\|x^*x\|$ is the maximum of the numbers $\|c_j\|=\|a_j\|^2$. The second claim is the first one for
the pairs $a,b$ and $a,-b$.
:::

:::{prf:theorem} The positive part of the unit ball
:label: thm-extreme-positive-ball

The extreme points of the convex set $\{a\in A_+:\|a\|\leq1\}$ are the projections of $A$.
:::

:::{prf:proof}
Let $a$ be an extreme point of this set $P$. By {prf:ref}`cor-functional-calculus`, $a^2$ and $2a-a^2$ belong to $P$, because $t^2$
and $2t-t^2$ belong to $[0,1]$ for $0\leq t\leq1$. Since $a$ is the mean of these two elements, $a=a^2$, and $a$ is a projection.

Conversely let $p$ be a projection and $p=\frac12(a+b)$ with $a,b\in P$. Then $0\leq a\leq2p$, and {prf:ref}`cor-order-conjugation`
gives

$$
0\leq(1-p)a(1-p)\leq2(1-p)p(1-p)=0.
$$

So $c=a^{1/2}(1-p)$ satisfies $c^*c=0$, hence $c=0$ and $a(1-p)=a^{1/2}c=0$. Taking adjoints we get $a=ap=pa$. Since $a\leq1$ in
$\widetilde{A}$, we have $a=pap\leq p$. In the same way $b\leq p$. Now $p-a\geq0$ and $p-b\geq0$, and the sum of these elements is
$2p-a-b=0$. So $p-a=0=p-b$, and $p$ is an extreme point.
:::

:::{prf:theorem} The self-adjoint part of the unit ball
:label: thm-extreme-self-adjoint-ball

Let $A$ have a unit. The extreme points of $\{a\in A_{\mathrm{sa}}:\|a\|\leq1\}$ are the self-adjoint unitary elements of $A$. They are
the elements $2p-1$, where $p$ is a projection of $A$.
:::

:::{prf:proof}
Let $a\in A$ be self-adjoint. By {prf:ref}`cor-functional-calculus` we have $\|a\|\leq1$ if and only if $\sigma(a)\subseteq[-1,1]$,
that is, if and only if $\frac12(1+a)$ is positive with norm at most $1$. So $a\mapsto\frac12(1+a)$ is an affine bijection of the
self-adjoint part of the unit ball onto the positive part. By {prf:ref}`thm-extreme-positive-ball` the extreme points of the first set
are the elements $a=2p-1$ with $p$ a projection. Finally $(2p-1)^2=4p^2-4p+1$, so $a=2p-1$ is unitary if and only if $p^2=p$.
:::

:::{prf:theorem} The extreme points of the unit ball
:label: thm-extreme-unit-ball

Let $x\in A$ with $\|x\|\leq1$. Then $x$ is an extreme point of the unit ball $A_1$ if and only if

$$
(1-xx^*)a(1-x^*x)=0\quad\text{for all }a\in A.
$$

If this holds, then $x$ is a partial isometry.
:::

:::{prf:proof}
Let $x$ be an extreme point of $A_1$, and let $h=|x|$. Consider the elements $y=xh$ and $z=x(2-h)$ of $A$. Then $y^*y=h^4$ and
$z^*z=(h(2-h))^2$, and $t^2$ and $t(2-t)$ belong to $[0,1]$ for $0\leq t\leq1$. So $\|y\|\leq1$ and $\|z\|\leq1$ by
{prf:ref}`cor-functional-calculus`. Since $x=\frac12(y+z)$, we get $x=y=xh$. Hence $h^2=x^*x=x^*xh=h^3$, so
$\sigma(h)\subseteq\{0,1\}$, and $x^*x=h^2$ is a projection by {prf:ref}`prop-projection-criteria`. Put $p=x^*x$ and $q=xx^*$. By
{prf:ref}`lem-partial-isometry`, $q$ is a projection, and $x=xp=qx$. Let $a\in A$ with $\|a\|\leq1$, and let $b=(1-q)a(1-p)$. Then
$x^*b=x^*q(1-q)a(1-p)=0$, and $xb^*=xp(1-p)a^*(1-q)=0$. By {prf:ref}`prop-orthogonal-elements-norm`,

$$
\|x\pm b\|=\max\{\|x\|,\|b\|\}\leq1.
$$

Since $x$ is the mean of $x+b$ and $x-b$, it follows that $b=0$.

Conversely suppose that the condition holds. Let $h=x^*x$. Since $xh=xx^*x$, the condition for $a=x$ says that $x(1-h)^2=0$. So
$h(1-h)^2=0$, and $\sigma(h)\subseteq\{0,1\}$. So $p=x^*x$ is a projection, $q=xx^*$ is a projection, and $x=xp=qx$. Let $x=\frac12(y+z)$
with $y,z\in A_1$. We have

$$
y^*y+z^*z=\tfrac12(y+z)^*(y+z)+\tfrac12(y-z)^*(y-z).
$$

Here $y+z=2x$. We multiply by $p$ from both sides. The left side becomes an element that is at most $2p$, because $y^*y\leq1$ and
$z^*z\leq1$ in $\widetilde{A}$. So

$$
2p\geq2p+\tfrac12p(y-z)^*(y-z)p,
$$

and $((y-z)p)^*(y-z)p=0$ by {prf:ref}`thm-astar-a-positive`. So $yp=zp$, and both are equal to $xp=x$. The adjoint $x^*$ also satisfies
the condition, with $p$ and $q$ exchanged, so $y^*q=x^*$, that is, $qy=x$. Therefore

$$
y=yp+qy(1-p)+(1-q)y(1-p)=x+x(1-p)+0=x.
$$

In the same way $z=x$. So $x$ is an extreme point of $A_1$.
:::

:::{prf:corollary} Unitary elements and isometries
:label: cor-extreme-unitary

Let $A$ have a unit.

1. All isometries and all co-isometries of $A$ are extreme points of $A_1$. In particular the unit and all unitary elements are.
1. If an extreme point of $A_1$ is normal or invertible, then it is unitary.
1. If $A$ is commutative, then the extreme points of $A_1$ are the unitary elements.
:::

:::{prf:proof}
(1) If $x^*x=1$ or $xx^*=1$, the condition of {prf:ref}`thm-extreme-unit-ball` holds, and $\|x\|\leq1$.

(2) Let $x$ be an extreme point. By {prf:ref}`thm-extreme-unit-ball`, $p=x^*x$ and $q=xx^*$ are projections. If $x$ is invertible, they
are invertible, and an invertible projection is $1$. If $x$ is normal, then $p=q$, and the condition for $a=1$ gives $(1-p)^2=1-p=0$.

(3) This follows from (1) and (2).
:::

:::{prf:theorem} Extreme points and the unit
:label: thm-extreme-point-unit

The unit ball of a C*-algebra $A\neq0$ has an extreme point if and only if $A$ has a unit.
:::

:::{prf:proof}
If $A$ has a unit, the unit is an extreme point by {prf:ref}`cor-extreme-unitary`(1). Conversely let $x$ be an extreme point,
$p=x^*x$, and $q=xx^*$. By {prf:ref}`thm-extreme-unit-ball` we have $a=qa+ap-qap$ for all $a\in A$. Let $(e_\lambda)$ be an approximate
unit of $A$ ({prf:ref}`thm-approximate-unit`). Then

$$
e_\lambda=qe_\lambda+e_\lambda p-qe_\lambda p,
$$

and the right side converges to $e=q+p-qp$. So $ea=\lim_\lambda e_\lambda a=a$ and $ae=\lim_\lambda ae_\lambda=a$ for all $a\in A$.
:::

:::{prf:example} Functions, matrices, and operators
:label: ex-extreme-points-cstar

1. Let $X$ be a locally compact Hausdorff space. If $X$ is compact, the extreme points of the unit ball of $C(X)$ are the functions $u$
   with $|u(x)|=1$ for all $x\in X$. If $X$ is not compact, the unit ball of $C_0(X)$ has no extreme points.
1. Let $H\neq0$ be a Hilbert space. The extreme points of the unit ball of $B(H)$ are the isometries and the co-isometries. Indeed, if
   $x$ is an extreme point and $x^*x\neq1$ and $xx^*\neq1$, then there are unit vectors $\xi$ and $\eta$ with $(1-x^*x)\xi=\xi$ and
   $(1-xx^*)\eta=\eta$. For the operator $a$ with $a\zeta=\langle\zeta,\xi\rangle\eta$ we have $(1-xx^*)a(1-x^*x)=a\neq0$, a contradiction.
1. An isometry of $\mathbb{C}^n$ is unitary, so the extreme points of the unit ball of $M_n$ are the unitary matrices. The unilateral
   shift on $\ell^2$ is an isometry that is not unitary. So for infinite-dimensional $H$ there are extreme points of the unit ball of
   $B(H)$ that are not unitary.
1. If $H$ is infinite-dimensional, the algebra $\mathcal{K}(H)$ of the compact operators has no unit, so its unit ball has no extreme
   points.
:::

% history

Kadison determined the extreme points of the unit ball, and of its positive part, for C*-algebras with unit, in a paper of 1951 on the
linear isometries between such algebras (Theorems 1 and 4 of {cite}`Kadison1951`). An isometry of one algebra onto another one maps extreme
points of the unit ball to extreme points, and the description of these points is the first step in the classification of the isometries
there. In the same paper it is shown that in a factor the extreme points are the isometries and the co-isometries, and that in a finite
factor they are the unitary elements (Corollary 3 of {cite}`Kadison1951`). The theorem that the existence of an extreme point implies that of a
unit is in the book of Sakai (Proposition 1.6.1 of {cite}`Sakai1971`), which also contains the other results on extreme points for algebras
without unit. Takesaki proves this theorem and {prf:ref}`thm-extreme-unit-ball` together (Theorem I.10.2 of {cite}`Takesaki1979`), and so
does Blackadar (II.3.2.17 of {cite}`Blackadar2006`). The facts on projections and partial isometries are taken from the book of Rørdam, Larsen,
and Laustsen (Section 2.2 of {cite}`RordamLarsenLaustsen2000`). Blackadar states the formula for the norm of a sum for two positive elements
with product $0$ (II.3.1.13 of {cite}`Blackadar2006`). Every element of the unit ball of a C*-algebra with unit is a limit of convex
combinations of unitary elements, by the theorem of Russo and Dye ([](#sec-von-neumann)).

% formalisation-note

In Mathlib, the characterisations of projections are in `Mathlib/Analysis/CStarAlgebra/Projection.lean` by Monica Omar and Jireh
Loreaux, and the norm of a sum of orthogonal elements is in `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean` by Jireh Loreaux.
The file `Mathlib/Analysis/CStarAlgebra/Extreme.lean` by Monica Omar, Jireh Loreaux, and Jon Bannon contains
{prf:ref}`thm-extreme-positive-ball`. Partial isometries, with {prf:ref}`lem-partial-isometry`, are in Tau Ceti by the Tau Ceti
contributors, in `TauCeti/Algebra/Star/PartialIsometry.lean`. The theorems on the self-adjoint part and on the whole unit ball
were not found in Mathlib or in Tau Ceti.
