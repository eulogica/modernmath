(sec-unitary-group-cstar)=
# The unitary group of a C*-algebra

The unitary elements of a C*-algebra with unit form a topological group, and the distance between two of them is at most $2$. Every
unitary element at distance less than $2$ from the unit is an exponential $\exp(ih)$ with $h$ self-adjoint, and $h$ depends continuously
on it. So the unitary group is locally path-connected, and the component of the unit consists of the finite products of such exponentials.
The unitary elements also span the algebra: every element is a linear combination of four of them.

This page contains the following statements.

* {prf:ref}`def-unitary-group-cstar`: the unitary group.
* {prf:ref}`prop-unitary-group-cstar`: the topological group and its metric.
* {prf:ref}`lem-exponential-self-adjoint`: exponentials of self-adjoint elements.
* {prf:ref}`prop-self-adjoint-contraction-unitary`: self-adjoint contractions as means of two unitary elements.
* {prf:ref}`cor-four-unitaries`: every element as a combination of four unitary elements.
* {prf:ref}`prop-distance-unitary-unit`: the distance from the unit in terms of the spectrum.
* {prf:ref}`thm-unitary-logarithm`: the logarithm of a unitary element near the unit.
* {prf:ref}`thm-unitary-paths`: paths of unitary elements.
* {prf:ref}`thm-unitary-group-component`: the component of the unit.
* {prf:ref}`prop-unitary-lifting`: images under surjective $*$-homomorphisms.
* {prf:ref}`prop-unitary-polar-retraction`: the unitary group in the group of the invertible elements.
* {prf:ref}`ex-unitary-components`: matrices and continuous functions.

Throughout, $A$ is a C*-algebra ({prf:ref}`def-cstar-algebra`) with a unit $1\neq0$, and $\mathbb{T}$ is the set of the complex
numbers of modulus $1$. For a normal element $a$ of $A$ and a continuous function $f$ on $\sigma(a)$, the element $f(a)$ is that of
{prf:ref}`cor-functional-calculus`. The exponential is that of {prf:ref}`def-banach-exponential`.

:::{prf:definition} Unitary group
:label: def-unitary-group-cstar

The *unitary group* $\mathcal{U}(A)$ of $A$ is the set of the unitary elements of $A$, that is, of the elements $u$ with
$u^*u=uu^*=1$, with the multiplication of $A$ and the topology given by the norm of $A$.
:::

:::{prf:proposition} The topological group and its metric
:label: prop-unitary-group-cstar

1. $\mathcal{U}(A)$ is a closed subset of $A$ and a topological group, in which the inverse of $u$ is $u^*$.
1. If $u\in\mathcal{U}(A)$ and $x\in A$, then $\|ux\|=\|xu\|=\|x\|$. In particular $\|u\|=1$.
1. If $u,v\in\mathcal{U}(A)$, then $\|u-v\|=\|uv^*-1\|\leq2$.
1. If $\pi\colon A\to B$ is a $*$-homomorphism to a C*-algebra $B$ with unit and $\pi(1)=1$, then $\pi$ restricts to a continuous
   homomorphism $\mathcal{U}(A)\to\mathcal{U}(B)$.
:::

:::{prf:proof}
(1) If $u$ and $v$ are unitary, then $(uv)^*uv=v^*u^*uv=1$ and $uv(uv)^*=1$, so $uv$ is unitary, and so is $u^*=u^{-1}$. The conditions
$u^*u=1$ and $uu^*=1$ are preserved by limits, so $\mathcal{U}(A)$ is closed. The multiplication of $A$ is continuous, and the involution
is isometric.

(2) We have $\|ux\|^2=\|x^*u^*ux\|=\|x^*x\|=\|x\|^2$, and $\|xu\|=\|u^*x^*\|=\|x^*\|=\|x\|$.

(3) By (2), $\|u-v\|=\|(u-v)v^*\|=\|uv^*-1\|\leq\|uv^*\|+\|1\|=2$.

(4) If $u^*u=uu^*=1$, then $\pi(u)^*\pi(u)=\pi(u)\pi(u)^*=1$, and $\pi$ is continuous by {prf:ref}`thm-homomorphisms`.
:::

:::{prf:lemma} Exponentials of self-adjoint elements
:label: lem-exponential-self-adjoint

1. If $h\in A$ is self-adjoint, then $\exp(ih)$ is unitary. It is equal to $f(h)$ for the function $f(t)=e^{it}$, and
   $\sigma(\exp(ih))=\{e^{it}:t\in\sigma(h)\}$.
1. The map $h\mapsto\exp(ih)$ from $A_{\mathrm{sa}}$ to $\mathcal{U}(A)$ is continuous. If $h,k\in A_{\mathrm{sa}}$ and $hk=kh$, then
   $\exp(i(h+k))=\exp(ih)\exp(ik)$, and the elements $\exp(ih)$ and $\exp(ik)$ commute.
:::

:::{prf:proof}
(1) The element $\exp(ih)$ is unitary by {prf:ref}`prop-exponential-involution`(2). The map $g\mapsto g(h)$ is a continuous unital
homomorphism $C(\sigma(h))\to A$ that sends the function $t\mapsto t$ to $h$. So it sends the exponential of the function $t\mapsto it$,
which is $f$, to $\exp(ih)$, by {prf:ref}`prop-exponential-homomorphisms`(1). The spectrum of $f(h)$ is $f(\sigma(h))$ by
{prf:ref}`cor-functional-calculus`.

(2) This follows from {prf:ref}`prop-exponential-continuous` and {prf:ref}`thm-exponential-sum`(1).
:::

:::{prf:proposition} Self-adjoint contractions
:label: prop-self-adjoint-contraction-unitary

Let $a\in A$ be self-adjoint with $\|a\|\leq1$. Then the elements

$$
u=a+i(1-a^2)^{1/2}\quad\text{and}\quad u^*=a-i(1-a^2)^{1/2}
$$

are unitary, and $a=\tfrac12(u+u^*)$. If $h=\arccos(a)$, then $h$ is self-adjoint, $\sigma(h)\subseteq[0,\pi]$, $u=\exp(ih)$, and
$u^*=\exp(-ih)$.
:::

:::{prf:proof}
We have $\sigma(a)\subseteq[-1,1]$ by {prf:ref}`cor-spectrum-special`. For $t\in[-1,1]$ the number $t+i\sqrt{1-t^2}$ has modulus $1$,
and its conjugate is $t-i\sqrt{1-t^2}$. This gives the first claims, by {prf:ref}`cor-functional-calculus`. The function $\arccos$ is
real and has values in $[0,\pi]$, and $e^{i\arccos t}=t+i\sqrt{1-t^2}$. So the other claims follow from the same corollary and
{prf:ref}`lem-exponential-self-adjoint`(1).
:::

:::{prf:corollary} Four unitary elements
:label: cor-four-unitaries

For every $x\in A$ there are $u_1,\dots,u_4\in\mathcal{U}(A)$ and $\lambda_1,\dots,\lambda_4\in\mathbb{C}$ with

$$
x=\sum_{j=1}^4\lambda_ju_j,\qquad|\lambda_j|\leq\tfrac12\|x\|\text{ for all }j.
$$

Here every $u_j$ can be taken of the form $\exp(ih_j)$ with $h_j$ self-adjoint. In particular $A$ is the linear span of $\mathcal{U}(A)$.
:::

:::{prf:proof}
Let $r=\|x\|$. If $r=0$, take $\lambda_j=0$. Otherwise put

$$
a=\frac{1}{2r}(x+x^*),\qquad b=\frac{1}{2ir}(x-x^*).
$$

These elements are self-adjoint, their norms are at most $1$, and $x=r(a+ib)$. By {prf:ref}`prop-self-adjoint-contraction-unitary`
we have $a=\frac12(u_1+u_2)$ and $b=\frac12(u_3+u_4)$ with $u_1,\dots,u_4$ of the required form. So we can take
$\lambda_1=\lambda_2=\frac r2$ and $\lambda_3=\lambda_4=\frac{ir}2$.
:::

:::{prf:proposition} The distance from the unit
:label: prop-distance-unitary-unit

1. If $u\in\mathcal{U}(A)$ and $m$ is the least element of $\{\operatorname{Re}\lambda:\lambda\in\sigma(u)\}$, then $\|u-1\|^2=2(1-m)$.
1. For $u\in\mathcal{U}(A)$ we have $\|u-1\|<2$ if and only if $-1\notin\sigma(u)$.
1. For $u,v\in\mathcal{U}(A)$ we have $\|u-v\|<2$ if and only if $-1\notin\sigma(uv^*)$.
:::

:::{prf:proof}
(1) The spectrum of $u$ is a nonempty compact subset of $\mathbb{T}$ ({prf:ref}`cor-spectrum-special`). By
{prf:ref}`cor-functional-calculus`, $\|u-1\|$ is the maximum of $|\lambda-1|$ for $\lambda\in\sigma(u)$. For $|\lambda|=1$ we have
$|\lambda-1|^2=2(1-\operatorname{Re}\lambda)$.

(2) By (1), $\|u-1\|<2$ if and only if $m>-1$, and $-1$ is the only element of $\mathbb{T}$ with real part $-1$.

(3) This is (2) for $uv^*$, because $\|u-v\|=\|uv^*-1\|$ by {prf:ref}`prop-unitary-group-cstar`(3).
:::

For $\lambda\in\mathbb{T}$ with $\lambda\neq-1$ let $\arg(\lambda)$ be the number in the open interval $(-\pi,\pi)$ with
$\lambda=e^{i\arg(\lambda)}$. The function $\arg$ is continuous on $\mathbb{T}\setminus\{-1\}$. So $\arg(u)$ is defined for every
$u\in\mathcal{U}(A)$ with $\|u-1\|<2$, by {prf:ref}`prop-distance-unitary-unit`(2).

:::{prf:theorem} The logarithm of a unitary element
:label: thm-unitary-logarithm

1. If $h\in A$ is self-adjoint and $\|h\|\leq\pi$, then $\|\exp(ih)-1\|=2\sin(\tfrac12\|h\|)$.
1. The map $h\mapsto\exp(ih)$ is a homeomorphism of $\{h\in A_{\mathrm{sa}}:\|h\|<\pi\}$ onto $\{u\in\mathcal{U}(A):\|u-1\|<2\}$. Its
   inverse is $u\mapsto\arg(u)$, and $\|\arg(u)\|=2\arcsin(\tfrac12\|u-1\|)$.
:::

:::{prf:proof}
(1) Let $r=\|h\|$. By {prf:ref}`cor-spectrum-special` and {prf:ref}`prop-normal-norm`, $\sigma(h)$ is contained in $[-r,r]$
and contains $r$ or $-r$. On $[0,\pi]$ the cosine is decreasing, so the least value of $\cos$ on $\sigma(h)$ is $\cos r$. By
{prf:ref}`lem-exponential-self-adjoint`(1) this is the least real part of an element of $\sigma(\exp(ih))$. So
{prf:ref}`prop-distance-unitary-unit`(1) gives $\|\exp(ih)-1\|^2=2(1-\cos r)=4\sin^2(\frac r2)$.

(2) By (1), $\|h\|<\pi$ implies $\|\exp(ih)-1\|<2$. Let $u\in\mathcal{U}(A)$ with $\|u-1\|<2$, and let $h=\arg(u)$. Then $h$ is
self-adjoint, $\sigma(h)$ is a compact subset of $(-\pi,\pi)$, so $\|h\|<\pi$, and $\exp(ih)=u$, because $e^{i\arg(\lambda)}=\lambda$ on
$\sigma(u)$. If $h\in A_{\mathrm{sa}}$ with $\|h\|<\pi$, then $\arg(\exp(ih))=h$, because $\arg(e^{it})=t$ on $\sigma(h)$. So the two maps
are inverse to each other, and the formula for $\|\arg(u)\|$ follows from (1).

The map $h\mapsto\exp(ih)$ is continuous by {prf:ref}`lem-exponential-self-adjoint`(2). Let $0<r<2$ and
$K=\{\lambda\in\mathbb{T}:|\lambda-1|\leq r\}$. Every $u\in\mathcal{U}(A)$ with $\|u-1\|\leq r$ has its spectrum in $K$. Let
$\varepsilon>0$. The functions $\lambda\mapsto\sum_{k=-n}^nc_k\lambda^k$ on $K$ form a self-adjoint algebra that separates the points of
$K$ and contains the constants. By {prf:ref}`thm-stone-weierstrass-complex` there is one of them, $p$, with
$|p(\lambda)-\arg(\lambda)|\leq\varepsilon$ on $K$. So $\|p(u)-\arg(u)\|\leq\varepsilon$ for all $u\in\mathcal{U}(A)$ with
$\|u-1\|\leq r$. The map $u\mapsto p(u)=\sum_{k=-n}^nc_ku^k$ is continuous, because $\mathcal{U}(A)$ is a topological group. So
$u\mapsto\arg(u)$ is a uniform limit of continuous functions on $\{u\in\mathcal{U}(A):\|u-1\|\leq r\}$, and it is continuous there. Since
this holds for every $r<2$, the claim follows.
:::

:::{prf:theorem} Paths of unitary elements
:label: thm-unitary-paths

1. Let $u,v\in\mathcal{U}(A)$ with $\|u-v\|<2$, and let $h=\arg(uv^*)$. Then $\gamma(t)=\exp(ith)v$, for $0\leq t\leq1$, is a path from
   $v$ to $u$ in $\mathcal{U}(A)$, and $\|\gamma(t)-v\|\leq\|u-v\|$ for all $t$.
1. If $v\in\mathcal{U}(A)$ and $0<\delta\leq2$, then $\{u\in\mathcal{U}(A):\|u-v\|<\delta\}$ is path-connected.
1. The space $\mathcal{U}(A)$ is locally path-connected. Its connected components are open, and they are its path components.
1. If $u\in\mathcal{U}(A)$ and $\sigma(u)\neq\mathbb{T}$, then $u=\exp(ih)$ for a self-adjoint element $h$ of $A$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-unitary-logarithm`, $\exp(ih)=uv^*$, so $\gamma(1)=u$. The path $\gamma$ is continuous and has unitary values by
{prf:ref}`lem-exponential-self-adjoint`. Since $\|th\|\leq\|h\|<\pi$, {prf:ref}`prop-unitary-group-cstar` and
{prf:ref}`thm-unitary-logarithm`(1) give

$$
\|\gamma(t)-v\|=\|\exp(ith)-1\|=2\sin(\tfrac12t\|h\|)\leq2\sin(\tfrac12\|h\|)=\|u-v\|.
$$

(2) By (1), every point of this set is joined to $v$ in the set.

(3) The first claim follows from (2), and the second one from {prf:ref}`thm-locally-path-connected-components`(2).

(4) Let $\theta\in\mathbb{R}$ with $-e^{i\theta}\notin\sigma(u)$. Then $-1\notin\sigma(e^{-i\theta}u)$, so $e^{-i\theta}u=\exp(ik)$ with
$k=\arg(e^{-i\theta}u)$. By {prf:ref}`lem-exponential-self-adjoint`(2), $u=\exp(i(k+\theta1))$.
:::

:::{prf:theorem} The component of the unit
:label: thm-unitary-group-component

Let $\mathcal{U}_0(A)$ be the connected component of $1$ in $\mathcal{U}(A)$.

1. $\mathcal{U}_0(A)$ is an open and closed normal subgroup of $\mathcal{U}(A)$. It consists of the products
   $\exp(ih_1)\cdots\exp(ih_n)$ with $n\geq1$ and $h_1,\dots,h_n\in A_{\mathrm{sa}}$.
1. Two elements $u$ and $v$ of $\mathcal{U}(A)$ lie in the same component of $\mathcal{U}(A)$ if and only if $uv^*\in\mathcal{U}_0(A)$.
1. If $A$ is commutative, then $\mathcal{U}_0(A)=\{\exp(ih):h\in A_{\mathrm{sa}}\}$.
:::

:::{prf:proof}
(1) Let $E$ be the set of these products. Since $\exp(ih)^{-1}=\exp(-ih)$ and $v\exp(ih)v^*=\exp(ivhv^*)$ for $v\in\mathcal{U}(A)$
({prf:ref}`prop-exponential-homomorphisms`(2)), $E$ is a normal subgroup of $\mathcal{U}(A)$. The path
$t\mapsto\exp(ith_1)\cdots\exp(ith_n)$, for $0\leq t\leq1$, joins $1$ to $\exp(ih_1)\cdots\exp(ih_n)$ in $E$, so $E$ is connected. By
{prf:ref}`thm-unitary-logarithm`, $E$ contains all $u\in\mathcal{U}(A)$ with $\|u-1\|<2$, so $E$ is an open subgroup, and it is closed
({prf:ref}`prop-open-subgroups`(1)). A connected open and closed set that contains $1$ is the component of $1$, so
$E=\mathcal{U}_0(A)$.

(2) The map $w\mapsto wv$ is a homeomorphism of $\mathcal{U}(A)$ onto itself and sends $1$ to $v$. So it sends $\mathcal{U}_0(A)$ to the
component of $v$.

(3) If $A$ is commutative, the product in (1) is $\exp(i(h_1+\dots+h_n))$ by {prf:ref}`lem-exponential-self-adjoint`(2).
:::

:::{prf:proposition} Images under surjective homomorphisms
:label: prop-unitary-lifting

Let $\pi\colon A\to B$ be a surjective $*$-homomorphism onto a C*-algebra $B\neq0$. Then $\pi(1)$ is the unit of $B$.

1. We have $\pi(\mathcal{U}_0(A))=\mathcal{U}_0(B)$.
1. If $u\in\mathcal{U}(B)$ lies in the component of an element of $\pi(\mathcal{U}(A))$, then $u\in\pi(\mathcal{U}(A))$.
:::

:::{prf:proof}
(1) For $h\in A_{\mathrm{sa}}$ we have $\pi(\exp(ih))=\exp(i\pi(h))$ by {prf:ref}`prop-exponential-homomorphisms`(1). If
$k\in B_{\mathrm{sa}}$ and $k=\pi(x)$, then $k=\pi(h)$ for the self-adjoint element $h=\frac12(x+x^*)$. So the claim follows from
{prf:ref}`thm-unitary-group-component`(1) for $A$ and for $B$.

(2) If $u$ lies in the component of $\pi(v)$ with $v\in\mathcal{U}(A)$, then $u\pi(v)^*\in\mathcal{U}_0(B)$ by
{prf:ref}`thm-unitary-group-component`(2). By (1) there is $w\in\mathcal{U}_0(A)$ with $u\pi(v)^*=\pi(w)$, and $u=\pi(wv)$.
:::

:::{prf:proposition} Unitary and invertible elements
:label: prop-unitary-polar-retraction

Let $G$ be the group of the invertible elements of $A$, with the topology of $A$, and let $G_1$ be the component of $1$ in $G$. For
$a\in G$ let $|a|=(a^*a)^{1/2}$.

1. If $a\in G$, then $|a|\in G$, and $\omega(a)=a|a|^{-1}$ is unitary. The map $\omega\colon G\to\mathcal{U}(A)$ is continuous, and
   $\omega(u)=u$ for $u\in\mathcal{U}(A)$.
1. If $a\in G$, then $t\mapsto\omega(a)\bigl(t|a|+(1-t)1\bigr)$, for $0\leq t\leq1$, is a path from $\omega(a)$ to $a$ in $G$.
1. We have $\mathcal{U}(A)\cap G_1=\mathcal{U}_0(A)$. So two unitary elements that are joined by a path in $G$ are joined by a path in
   $\mathcal{U}(A)$.
:::

:::{prf:proof}
(1) Let $a\in G$. The element $a^*a$ is positive and invertible, so $\sigma(a^*a)\subseteq[r,s]$ with $0<r\leq s$, and $|a|^{-1}=g(a^*a)$
with $g(t)=t^{-1/2}$. We have $\omega(a)^*\omega(a)=|a|^{-1}a^*a|a|^{-1}=1$, and $\omega(a)$ is invertible, so it is unitary. Since
inversion is continuous on $G$, there is a neighbourhood $V$ of $a$ in $G$ such that $\|b^*b\|\leq2s$ and $\|(b^*b)^{-1}\|\leq2/r$ for
$b\in V$. Then $\sigma(b^*b)\subseteq[\frac r2,2s]$ for $b\in V$. The function $g$ is a uniform limit of polynomials on this interval, so
$b\mapsto g(b^*b)$ is a uniform limit of continuous maps on $V$. So $\omega$ is continuous. If $u$ is unitary, then $|u|=1$ and
$\omega(u)=u$.

(2) For $0\leq t\leq1$ the function $x\mapsto tx+(1-t)$ is positive on $\sigma(|a|)$, so $t|a|+(1-t)1$ is invertible.

(3) $\mathcal{U}_0(A)$ is a connected subset of $G$ that contains $1$, so it is contained in $G_1$. Conversely let
$u\in\mathcal{U}(A)\cap G_1$. The set $\omega(G_1)$ is connected and contains $\omega(1)=1$ and $\omega(u)=u$. So $u\in\mathcal{U}_0(A)$.
If $\gamma$ is a path from $u$ to $v$ in $G$, then $\omega\circ\gamma$ is a path from $u$ to $v$ in $\mathcal{U}(A)$.
:::

:::{prf:example} Matrices and continuous functions
:label: ex-unitary-components

1. If $\sigma(u)$ is finite for all $u\in\mathcal{U}(A)$, as in the algebra $M_n$ of matrices, then every unitary element is $\exp(ih)$
   for a self-adjoint $h$, by {prf:ref}`thm-unitary-paths`(4). So $\mathcal{U}(M_n)$ is path-connected.
1. Let $X$ be a compact Hausdorff space and $A=C(X)$. Then $\mathcal{U}(A)$ is the group of the continuous functions $X\to\mathbb{T}$,
   and $\mathcal{U}_0(A)$ consists of the functions $e^{ih}$ with $h\colon X\to\mathbb{R}$ continuous.
1. Let $\zeta(z)=z$ in $\mathcal{U}(C(\mathbb{T}))$. If $\zeta=e^{ih}$ with $h$ real and continuous, then $s\mapsto h(e^{is})-s$ is a
   continuous function on $[0,2\pi]$ with values in $2\pi\mathbb{Z}$, so it is constant. But its values at $0$ and at $2\pi$ are $h(1)$ and
   $h(1)-2\pi$. So $\zeta\notin\mathcal{U}_0(C(\mathbb{T}))$, and $\mathcal{U}(C(\mathbb{T}))$ is not connected.
1. Let $D$ be the closed unit disc in $\mathbb{C}$, and let $\pi\colon C(D)\to C(\mathbb{T})$ be the restriction, which is onto. Then
   $\zeta\notin\pi(\mathcal{U}(C(D)))$. Indeed, let $w\in\mathcal{U}(C(D))$. The functions $w_t(z)=w(tz)$, for $0\leq t\leq1$, form a path
   in $\mathcal{U}(C(D))$ from a constant to $w$. A constant of modulus $1$ is an exponential, so $w\in\mathcal{U}_0(C(D))$, and
   $\pi(w)\in\mathcal{U}_0(C(\mathbb{T}))$ by {prf:ref}`prop-unitary-lifting`(1).
:::

% history

The statements on paths, on the component of the unit, on images, and on invertible elements follow Section 2.1 of the book of Rørdam,
Larsen, and Laustsen on K-theory {cite:p}`RordamLarsenLaustsen2000`. There the group $K_1(A)$ of a C*-algebra $A$ is defined by the unitary
groups of the algebras $M_n(\widetilde{A})$, for all $n$, where $\widetilde{A}$ is the algebra with a unit adjoined
(Definition 8.1.3 of {cite}`RordamLarsenLaustsen2000`). If $A$ has a unit, the unitary groups of the algebras $M_n(A)$ give the same group
(Proposition 8.1.6 of {cite}`RordamLarsenLaustsen2000`). {prf:ref}`cor-four-unitaries` is in the books of Sakai
(Proposition 1.4.5 of {cite}`Sakai1971`), Takesaki (Proposition I.4.9 of {cite}`Takesaki1979`), and Blackadar (II.3.2.12 of {cite}`Blackadar2006`). In the
revised version of his book, a manuscript of 2017, Blackadar notes that the two unitary elements of
{prf:ref}`prop-self-adjoint-contraction-unitary` are exponentials (II.3.2.23 of {cite}`Blackadar2017`). The history of the convex
combinations of unitary elements is told on [](#sec-von-neumann), which contains the theorem of Russo and Dye.

% formalisation-note

The unitary elements that are used for {prf:ref}`cor-four-unitaries` are constructed in Mathlib in the file
`Mathlib/Analysis/CStarAlgebra/Unitary/Span.lean` by Jireh Loreaux. The exponential of a self-adjoint element is in
`Mathlib/Analysis/CStarAlgebra/Exponential.lean`, and the distance from the unit, the logarithm, the paths, and the component of the
unit are in `Mathlib/Analysis/CStarAlgebra/Unitary/Connected.lean`, both by the same author. Multiplication by a unitary element is an
isometry in `Mathlib/Analysis/CStarAlgebra/Unitary/Maps.lean` by Jon Bannon and Monica Omar. That every unitary matrix is $\exp(ih)$
for a self-adjoint matrix $h$, and that the group of the unitary matrices is path-connected, is in Tau Ceti by the Tau Ceti
contributors, in `TauCeti/Analysis/Matrix/UnitaryGroup/Connected.lean`. The polar retraction of
{prf:ref}`prop-unitary-polar-retraction` is there in the folder `TauCeti/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Polar`
and in `TauCeti/Analysis/CStarAlgebra/Unitary/Polar.lean`. The file `Lift.lean` next to the latter lifts the unitary elements of the
path component of the unit, as in {prf:ref}`prop-unitary-lifting`(1). {prf:ref}`prop-unitary-lifting`(2) was not found in Mathlib or in
Tau Ceti.
