(sec-exponential-banach-algebras)=
# The exponential function in Banach algebras

The exponential series converges at every element of a Banach algebra with unit. It turns sums of commuting elements into products, and it
gives all continuous homomorphisms from the real line to the group of the invertible elements. Near the unit it has an inverse, the
logarithm. So the products of exponentials form an open subgroup of the group of the invertible elements, and this subgroup is the
connected component of the unit.

This page contains the following statements.

* {prf:ref}`def-banach-exponential`: the exponential of an element of a Banach algebra.
* {prf:ref}`prop-exponential-continuous`: convergence, estimates, and continuity.
* {prf:ref}`thm-exponential-sum`: the exponential of a sum of commuting elements.
* {prf:ref}`prop-exponential-homomorphisms`: homomorphisms, conjugation, and closed subalgebras.
* {prf:ref}`thm-exponential-derivative`: derivatives.
* {prf:ref}`thm-one-parameter-groups-banach`: continuous one-parameter groups.
* {prf:ref}`thm-exponential-spectrum`: the spectrum of an exponential.
* {prf:ref}`prop-exponential-involution`: involutions and unitary elements.
* {prf:ref}`thm-banach-logarithm`: the logarithm near the unit.
* {prf:ref}`thm-unit-group-component`: the component of the unit in the group of the invertible elements.
* {prf:ref}`ex-exponentials`: nilpotent and idempotent elements, and matrices.
* {prf:ref}`thm-quaternion-exponential`: the exponential of a quaternion.

Throughout, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $A$ is a Banach algebra over $\mathbb{F}$
({prf:ref}`def-normed-algebra`) with a unit $1\neq0$. For $a\in A$ put $a^0=1$. The spectrum is that of
{prf:ref}`def-algebra-spectrum`, with $K=\mathbb{F}$.

:::{prf:definition} Exponential
:label: def-banach-exponential

The *exponential* of $a\in A$ is the element

$$
\exp(a)=\sum_{n=0}^{\infty}\frac{1}{n!}\,a^n
$$

of $A$. The series converges absolutely, because $\|a^n\|\leq\|a\|^n$ for $n\geq1$.
:::

:::{prf:proposition} Convergence and continuity
:label: prop-exponential-continuous

The exponential series converges absolutely at every $a\in A$, and $\exp(0)=1$. For $a,b\in A$ we have

$$
\|\exp(a)-1\|\leq e^{\|a\|}-1
$$

and

$$
\|\exp(a)-\exp(b)\|\leq\|a-b\|\,e^{\max\{\|a\|,\|b\|\}}.
$$

In particular the map $\exp\colon A\to A$ is continuous.
:::

:::{prf:proof}
Since $\|a^n\|\leq\|a\|^n$ for $n\geq1$, the series converges absolutely, and the first estimate holds. Let $r=\max\{\|a\|,\|b\|\}$. From
$a^n-b^n=\sum_{k=0}^{n-1}a^k(a-b)b^{n-1-k}$ we get $\|a^n-b^n\|\leq nr^{n-1}\|a-b\|$ for $n\geq1$. Dividing by $n!$ and summing over $n$
gives the second estimate.
:::

:::{prf:theorem} Sums of commuting elements
:label: thm-exponential-sum

1. If $a,b\in A$ and $ab=ba$, then $\exp(a+b)=\exp(a)\exp(b)$.
1. If $a_1,\dots,a_k\in A$ commute with each other, then $\exp(a_1+\dots+a_k)=\exp(a_1)\cdots\exp(a_k)$. In particular
   $\exp(ka)=\exp(a)^k$ for $a\in A$ and $k\geq0$.
1. For every $a\in A$ the element $\exp(a)$ is invertible, and $\exp(a)^{-1}=\exp(-a)$.
:::

:::{prf:proof}
(1) By the binomial theorem,

$$
\frac{1}{n!}(a+b)^n=\sum_{k=0}^{n}\frac{a^k}{k!}\cdot\frac{b^{n-k}}{(n-k)!}.
$$

The right side is the term of index $n$ of the Cauchy product of the series of $\exp(a)$ and $\exp(b)$. Both series converge absolutely,
so the Cauchy product converges to $\exp(a)\exp(b)$.

(2) This follows from (1) by induction on $k$, because $a_1+\dots+a_{k-1}$ commutes with $a_k$.

(3) By (1), $\exp(a)\exp(-a)=\exp(0)=1=\exp(-a)\exp(a)$.
:::

:::{prf:proposition} Homomorphisms and subalgebras
:label: prop-exponential-homomorphisms

1. If $\varphi\colon A\to B$ is a continuous unital homomorphism to a Banach algebra $B$ over $\mathbb{F}$ with unit, then
   $\varphi(\exp(a))=\exp(\varphi(a))$ for every $a\in A$.
1. If $u\in A$ is invertible, then $\exp(uau^{-1})=u\exp(a)u^{-1}$ for every $a\in A$.
1. If $B$ is a closed subalgebra of $A$ that contains $1$ and $a\in B$, then $\exp(a)\in B$. If $x\in A$ commutes with $a$, then $x$
   commutes with $\exp(a)$.
1. If $A$ is the product of finitely many Banach algebras $A_1,\dots,A_k$ with units, with the maximum norm, then
   $\exp(a_1,\dots,a_k)=(\exp(a_1),\dots,\exp(a_k))$.
:::

:::{prf:proof}
Let $s_n(a)=\sum_{k=0}^{n}a^k/k!$. In (1), $\varphi(s_n(a))=s_n(\varphi(a))$, and we let $n\to\infty$. (2) is (1) for the automorphism
$x\mapsto uxu^{-1}$ of $A$, and (4) follows from (1) for the projections to the factors. In (3), $s_n(a)\in B$ for all $n$, and $B$ is
closed; the second claim is the first for the closed subalgebra of the elements that commute with $x$.
:::

:::{prf:theorem} Derivatives
:label: thm-exponential-derivative

1. For $a\in A$ the function $t\mapsto\exp(ta)$ from $\mathbb{F}$ to $A$ is differentiable, and its derivative at $t$ is
   $a\exp(ta)=\exp(ta)a$.
1. The map $\exp\colon A\to A$ is differentiable at $0$, and its derivative there is the identity operator.
1. If $A$ is commutative, then $\exp$ is differentiable at every $a\in A$, and its derivative at $a$ is the operator
   $h\mapsto\exp(a)h$.
:::

:::{prf:proof}
(2) For $h\in A$, the element $\exp(h)-1-h$ is the sum of the terms $h^n/n!$ with $n\geq2$. So

$$
\|\exp(h)-1-h\|\leq\sum_{n\geq2}\frac{\|h\|^n}{n!}
\leq\|h\|^2\sum_{n\geq2}\frac{\|h\|^{n-2}}{(n-2)!}=\|h\|^2e^{\|h\|},
$$

and the left side divided by $\|h\|$ tends to $0$ as $h\to0$.

(1) Let $t,s\in\mathbb{F}$ with $s\neq0$. By {prf:ref}`thm-exponential-sum`, $\exp((t+s)a)-\exp(ta)=\exp(ta)(\exp(sa)-1)$. By (2),
$s^{-1}(\exp(sa)-1)\to a$ as $s\to0$. So the derivative is $\exp(ta)a$, and $a$ commutes with $\exp(ta)$ by
{prf:ref}`prop-exponential-homomorphisms`(3).

(3) If $A$ is commutative, then $\exp(a+h)-\exp(a)-\exp(a)h=\exp(a)(\exp(h)-1-h)$, and the norm of this is at most
$\|\exp(a)\|\,\|h\|^2e^{\|h\|}$ by (2).
:::

For the linear equation with coefficients that depend on the time see {prf:ref}`thm-linear-time-dependent-equations`.

:::{prf:theorem} Continuous one-parameter groups
:label: thm-one-parameter-groups-banach

Let $G\colon\mathbb{R}\to A$ be a continuous function with $G(0)=1$ and $G(s+t)=G(s)G(t)$ for all $s,t\in\mathbb{R}$. There is exactly one
$a\in A$ with $G(t)=\exp(ta)$ for all $t\in\mathbb{R}$.
:::

:::{prf:proof}
If $G(t)=\exp(ta)$ for all $t$, then $a=G'(0)$ by {prf:ref}`thm-exponential-derivative`, so $a$ is unique. For the existence, note that
$r^{-1}\int_0^rG(u)\,du\to G(0)=1$ as $r\to0$, $r>0$. The set of the invertible elements of $A$ contains the open ball of radius $1$
around $1$, by {prf:ref}`thm-quasi-spectrum-compact`(2) applied to $1-x$. So there is $r>0$ such that $m=\int_0^rG(u)\,du$ is
invertible. For $t\in\mathbb{R}$ we have

$$
G(t)m=\int_0^rG(t+u)\,du=\int_t^{t+r}G(u)\,du.
$$

The right side is differentiable in $t$, with the derivative $G(t+r)-G(t)=G(t)(G(r)-1)$. So $G$ is differentiable, and $G'(t)=G(t)a$ with
$a=(G(r)-1)m^{-1}$. Let $H(t)=G(t)\exp(-ta)$. By {prf:ref}`thm-exponential-derivative`, $H'(t)=G(t)a\exp(-ta)-G(t)a\exp(-ta)=0$ for all
$t$. So $H$ is constant, with the value $H(0)=1$, and $G(t)=\exp(-ta)^{-1}=\exp(ta)$ by {prf:ref}`thm-exponential-sum`(3).
:::

:::{prf:theorem} The spectrum of an exponential
:label: thm-exponential-spectrum

Let $a\in A$. Then $e^\lambda\in\sigma(\exp(a))$ for every $\lambda\in\sigma(a)$. If $\mathbb{F}=\mathbb{C}$, then

$$
\sigma(\exp(a))=\{e^\lambda:\lambda\in\sigma(a)\}.
$$
:::

:::{prf:proof}
Let $\lambda\in\mathbb{F}$ and $b=a-\lambda1$. By {prf:ref}`thm-exponential-sum`,

$$
\exp(a)-e^\lambda1=e^\lambda(\exp(b)-1)=e^\lambda bc,\qquad c=\sum_{n\geq1}\frac{1}{n!}\,b^{n-1},
$$

and $bc=cb$. If $\exp(a)-e^\lambda1$ is invertible, then $bc=cb$ is invertible, so $b$ has a right inverse and a left inverse, and it is
invertible. This proves the first claim.

Now let $\mathbb{F}=\mathbb{C}$. By {prf:ref}`prop-spectrum-commutant` there is a maximal commutative subalgebra $B$ of $A$ that
contains $a$. It is closed and contains $1$, so $\exp(a)\in B$ by {prf:ref}`prop-exponential-homomorphisms`(3), and the spectra of
$a$ and of $\exp(a)$ are the same in $A$ and in $B$. By {prf:ref}`thm-gelfand-transform`, every element of $\sigma(\exp(a))$ is
$\varphi(\exp(a))$ for a character $\varphi$ of $B$. Since $\varphi$ is continuous ({prf:ref}`prop-characters-contractive`), it is
equal to $e^{\varphi(a)}$, and $\varphi(a)\in\sigma(a)$.
:::

For $\mathbb{F}=\mathbb{R}$ the second claim fails. If $J$ is the rotation of the plane by a right angle, then $\sigma(\pi J)=\emptyset$
in $M_2(\mathbb{R})$, while $\exp(\pi J)=-1$ has the spectrum $\{-1\}$.

An *involution* on $A$ is a map $a\mapsto a^*$ of $A$ to itself with $(a+b)^*=a^*+b^*$, $(\lambda a)^*=\bar\lambda a^*$,
$(ab)^*=b^*a^*$, and $a^{**}=a$ for $a,b\in A$ and $\lambda\in\mathbb{F}$. An element $u$ is *unitary* if $u^*u=uu^*=1$.

:::{prf:proposition} Involutions
:label: prop-exponential-involution

Let $a\mapsto a^*$ be a continuous involution on $A$, and let $a\in A$.

1. $\exp(a^*)=\exp(a)^*$. So if $a^*=a$, then $\exp(a)^*=\exp(a)$.
1. If $a^*=-a$, then $\exp(a)$ is unitary. In particular, if $\mathbb{F}=\mathbb{C}$ and $h^*=h$, then $\exp(ih)$ is unitary.
:::

:::{prf:proof}
We have $1^*=1$, so $s_n(a^*)=s_n(a)^*$ for the partial sums $s_n(a)=\sum_{k=0}^{n}a^k/k!$, and (1) follows since the involution is
continuous. If $a^*=-a$, then $\exp(a)^*=\exp(-a)=\exp(a)^{-1}$ by (1) and {prf:ref}`thm-exponential-sum`(3). Finally $(ih)^*=-ih$ if
$h^*=h$.
:::

:::{prf:theorem} Logarithm
:label: thm-banach-logarithm

Let $a\in A$ with $\|a-1\|<1$. Then the series

$$
\log(a)=\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}(a-1)^n
$$

converges absolutely, and $\exp(\log(a))=a$.
:::

:::{prf:proof}
Let $b=a-1$. The series converges absolutely because $\|b\|<1$. Let $B$ be the closure of the algebra of the polynomials in $b$. It is a
commutative Banach algebra with the unit $1$. For $0\leq t\leq1$ the element $1+tb$ is invertible in $B$, with the inverse
$\sum_{n\geq0}(-tb)^n$. Let

$$
\ell(t)=\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}\,t^nb^n .
$$

The series of the derivatives, $\sum_{n\geq1}(-1)^{n+1}t^{n-1}b^n$, converges uniformly on $[0,1]$, so $\ell$ is differentiable, with
$\ell'(t)=b(1+tb)^{-1}$. By {prf:ref}`thm-exponential-derivative`(3) in the algebra $B$ and the chain rule, the function
$f(t)=\exp(-\ell(t))(1+tb)$ has the derivative

$$
f'(t)=-b(1+tb)^{-1}\exp(-\ell(t))(1+tb)+\exp(-\ell(t))b=0.
$$

So $f(1)=f(0)=1$, that is, $\exp(-\log(a))\,a=1$. By {prf:ref}`thm-exponential-sum`(3), $a=\exp(\log(a))$.
:::

:::{prf:theorem} The component of the unit
:label: thm-unit-group-component

Let $G$ be the group of the invertible elements of $A$, with the topology of $A$, and let $G_1$ be the connected component of $1$ in $G$.

1. $G_1$ is an open normal subgroup of $G$, and it consists of the products $\exp(a_1)\cdots\exp(a_n)$ with $n\geq1$ and
   $a_1,\dots,a_n\in A$.
1. If $A$ is commutative, then $G_1=\{\exp(a):a\in A\}$.
1. If $A$ is commutative and $\mathbb{F}=\mathbb{C}$, then the only element of finite order of the group $G/G_1$ is the unit.
:::

:::{prf:proof}
(1) Let $E$ be the set of the products of exponentials. By {prf:ref}`thm-exponential-sum`(3) and
{prf:ref}`prop-exponential-homomorphisms`(2), $E$ is a normal subgroup of $G$. For $x=\exp(a_1)\cdots\exp(a_n)$, the path
$t\mapsto\exp(ta_1)\cdots\exp(ta_n)$, $0\leq t\leq1$, joins $1$ to $x$ in $E$. So $E$ is connected, and $E\subseteq G_1$. By
{prf:ref}`thm-banach-logarithm`, $E$ contains the open ball of radius $1$ around $1$. Since $G$ is a topological group
({prf:ref}`prop-gelfand-ring-examples`), the subgroup $E$ is open, and it is closed in $G$, because its complement is a union of
cosets of $E$. A connected subset of $G$ that contains $1$ is therefore contained in $E$, so $G_1=E$.

(2) If $A$ is commutative, a product of exponentials is an exponential by {prf:ref}`thm-exponential-sum`(2).

(3) Let $x\in G$ and $n\geq1$ with $x^n\in G_1$. By (2) there is $a\in A$ with $x^n=\exp(a)$. Put $z=x\exp(-a/n)$. Then $z^n=1$, so by
{prf:ref}`cor-algebraic-spectrum` every element of $\sigma(z)$ is an $n$-th root of unity. The set $N$ of the numbers
$\lambda\in\mathbb{C}$ with $(1-\lambda)+\lambda\zeta=0$ for some $\zeta\in\sigma(z)$ is finite and contains neither $0$ nor $1$. So there
is a path from $0$ to $1$ in $\mathbb{C}\setminus N$. By {prf:ref}`thm-algebra-spectral-mapping`, the element $(1-\lambda)1+\lambda z$
is invertible for every $\lambda$ on this path. This gives a path from $1$ to $z$ in $G$, so $z\in G_1$, and $x=z\exp(a/n)\in G_1$.
:::

In (3) the scalars must be complex: for $A=\mathbb{R}$ the group $G/G_1$ has two elements. In (2) the algebra must be commutative, by
{prf:ref}`ex-exponentials`(4).

:::{prf:example} Exponentials of special elements
:label: ex-exponentials

1. If $a^2=0$, then $\exp(a)=1+a$.
1. If $p^2=p$, then $\exp(tp)=1+(e^t-1)p$ for $t\in\mathbb{F}$, because $(tp)^n=t^np$ for $n\geq1$.
1. The hypothesis $ab=ba$ in {prf:ref}`thm-exponential-sum`(1) cannot be omitted. Let $a=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ and
   $b=\begin{pmatrix}0&0\\1&0\end{pmatrix}$ in $M_2(\mathbb{F})$. Then $\exp(a)\exp(b)=(1+a)(1+b)=\begin{pmatrix}2&1\\1&1\end{pmatrix}$,
   while $\exp(b)\exp(a)=\begin{pmatrix}1&1\\1&2\end{pmatrix}$. So the two products differ, and they cannot both be equal to
   $\exp(a+b)=\exp(b+a)$. In fact neither is, since $(a+b)^2=1$ and $\exp(a+b)=\cosh(1)1+\sinh(1)(a+b)$ has equal entries on the diagonal.
1. In $M_2(\mathbb{R})$ let $x$ be the diagonal matrix with the entries $-1$ and $-2$. If $x=\exp(y)$ with $y\in M_2(\mathbb{R})$, then
   $y$ commutes with $x$, so it is diagonal, and the entries of $\exp(y)$ are positive, which is a contradiction. So $x$ is not an
   exponential. But it is a product of two exponentials: $-1=\exp(\pi J)$, where $J$ is the rotation by a right angle, and $-x$ is the
   exponential of the diagonal matrix with the entries $0$ and $\log2$.
:::

:::{prf:theorem} Quaternions
:label: thm-quaternion-exponential

Let $\mathbb{H}$ be the algebra of the real quaternions with the norm $|q|=(q\bar q)^{1/2}$, which is a Banach algebra over $\mathbb{R}$
with $|qq'|=|q|\,|q'|$. Let $q=r+v$ with $r\in\mathbb{R}$ and $v$ in the linear span of $i,j,k$. Then

$$
\exp(q)=e^r\Bigl(\cos|v|+\frac{\sin|v|}{|v|}\,v\Bigr),\qquad|\exp(q)|=e^r,
$$

where the quotient is read as $1$ if $v=0$.
:::

:::{prf:proof}
Since $\bar v=-v$, we have $v^2=-v\bar v=-|v|^2$. So $v^{2n}=(-1)^n|v|^{2n}$ and $v^{2n+1}=(-1)^n|v|^{2n}v$. If $v\neq0$, the terms of
even index of the series of $\exp(v)$ have the sum $\cos|v|$, and the terms of odd index have the sum $|v|^{-1}\sin|v|\,v$. As $r$
commutes with $v$, {prf:ref}`thm-exponential-sum`(1) gives the formula for $\exp(q)$. For real $c$ and $s$ we have
$|c+sv|^2=(c+sv)(c-sv)=c^2+s^2|v|^2$, so $|\exp(v)|^2=\cos^2|v|+\sin^2|v|=1$.
:::

Every quaternion $q\neq0$ can be written as $|q|(\cos\theta+\sin\theta\,u)$ with $\theta\in\mathbb{R}$, $\bar u=-u$, and $|u|=1$. So the
theorem shows that $\exp$ maps $\mathbb{H}$ onto $\mathbb{H}\setminus\{0\}$.

% history

In 1936 Nagumo studied the exponential function in complete normed algebras with a unit, which are called linear metric rings in that
paper. It contains the continuity of the exponential function (Hilfssatz 4 of {cite}`Nagumo1936`), the formula for commuting elements
(Hilfssatz 5 of {cite}`Nagumo1936`), the logarithm near the unit (Hilfssatz 6 of {cite}`Nagumo1936`), and the theorem on one-parameter groups
(Satz 9 of {cite}`Nagumo1936`). Nagumo also proved that an element $a$ is the exponential of an element of the closed subalgebra $B$ generated
by $a$ and $1$ if and only if $a$ belongs to the component of the unit in the group of the invertible elements of $B$
(Satz 4 of {cite}`Nagumo1936`). According to Rudin, the last part of {prf:ref}`thm-unit-group-component` is due to Lorch (Appendix B,
notes on Chapter 10 of {cite}`Rudin1991`). Rudin and Dales obtain the spectrum of $\exp(a)$ from the analytic functional calculus, for which the
spectral mapping theorem holds in general (Theorem 10.28 of {cite}`Rudin1991`, Theorem 2.4.4 of {cite}`Dales2000`).

% formalisation-note

The exponential function of a topological algebra is defined in Mathlib in the file
`Mathlib/Analysis/Normed/Algebra/Exponential.lean` by Anatole Dedecker, Eric Wieser, and Yuyang Zhao, which contains its algebraic
properties and its continuity. The derivatives are in `Mathlib/Analysis/SpecialFunctions/Exponential.lean` by Anatole Dedecker and
Eric Wieser, the inclusion for the spectrum in `Mathlib/Analysis/Normed/Algebra/Spectrum.lean` by Jireh Loreaux, and the
exponential of a quaternion in `Mathlib/Analysis/Normed/Algebra/QuaternionExponential.lean` by Eric Wieser. The logarithm is
defined in `Mathlib/Analysis/Normed/Algebra/Logarithm.lean` by Kevin Buzzard, by the same
series. That the exponential of the logarithm of $a$ is $a$, the spectral mapping theorem
for complex scalars, and the description of the component of the unit are linked to Tau
Ceti, to the files `Exponential.lean` and `NilpotentExponential.lean` of the directory
`TauCeti/Analysis/Normed/Algebra`; `Spectrum.lean` and `IdentityComponent.lean` of the
directory `TauCeti/Analysis/Normed/Algebra/Exponential`; and `Basic.lean` and `Inverse.lean`
of the directory `TauCeti/Analysis/Normed/Algebra/Logarithm`.
