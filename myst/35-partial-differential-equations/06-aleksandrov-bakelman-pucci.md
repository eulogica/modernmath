(sec-aleksandrov-bakelman-pucci)=
# The Aleksandrov–Bakelman–Pucci estimate

The Aleksandrov–Bakelman–Pucci estimate bounds a function by its boundary values and by an integral of the determinant of its second derivatives. The integral extends only over the points at which the graph of the function lies below a tangent hyperplane.
For a solution of an elliptic equation in non-divergence form the determinant can be compared with the right-hand side of the equation. If for example $-\Delta u\le f$ in a bounded open set and $u\le0$ on the boundary, then $u$ is at most a constant multiple of the $L^n$ norm of $f^+$. The constant depends only on the dimension
and on the diameter of the set. No continuity of the coefficients is needed, and $u$ need not be twice continuously differentiable: it suffices that its weak derivatives of second order are locally in $L^n$. So the maximum principle holds for such functions.

This page contains:

* upper contact sets ({prf:ref}`def-upper-contact-set`, {prf:ref}`prop-upper-contact-set`, and {prf:ref}`ex-contact-set-cone`) and the slopes that occur in them ({prf:ref}`lem-contact-set-slopes`);
* the measure of the image of a set under a continuously differentiable map ({prf:ref}`lem-measure-differentiable-image`) and an inequality for the determinant and the trace ({prf:ref}`lem-determinant-trace`);
* Aleksandrov's estimate by the determinant of the second derivatives, for twice continuously differentiable functions ({prf:ref}`thm-aleksandrov-estimate`) and for Sobolev functions ({prf:ref}`thm-contact-set-estimate-sobolev`);
* the estimate for elliptic equations without terms of first order ({prf:ref}`thm-abp-estimate`) and with such terms ({prf:ref}`thm-abp-estimate-drift`), and the uniqueness of strong solutions ({prf:ref}`cor-strong-solutions-comparison`);
* examples for the constant ({prf:ref}`ex-abp-ball`) and for exponents less than $n$ ({prf:ref}`ex-abp-exponent`).

**Conventions.** The set $\Omega\subseteq\mathbb{R}^n$ is open, bounded, and not empty, $\overline\Omega$ is its closure, $\partial\Omega$ is its boundary, and $d$ is its diameter. Functions are real-valued, $t^+=\max(t,0)$, $B(y,r)$ is the open ball with centre $y$ and radius $r$, $\omega_n$ is the measure of $B(0,1)$, and $|E|$ is the Lebesgue measure of
a set $E\subseteq\mathbb{R}^n$. For symmetric $n\times n$ matrices $S$ and $T$ we write $S\le T$ if $S\xi\cdot\xi\le T\xi\cdot\xi$ for all $\xi\in\mathbb{R}^n$. The norm of a matrix is its norm as a linear map. If $u$ is twice weakly differentiable, $D^2u$ is the matrix of its weak derivatives $\partial_{ij}u$. For $1\le p<\infty$ let
$W^{2,p}_{\mathrm{loc}}(\Omega)$ be the set of the functions $u$ on $\Omega$ whose restrictions to $\Omega'$ belong to $W^{2,p}(\Omega')$ for all open sets $\Omega'$ with $\overline{\Omega'}\subseteq\Omega$.

## Upper contact sets

:::{prf:definition} Upper contact set
:label: def-upper-contact-set

Let $u\colon\Omega\to\mathbb{R}$ be a function and $y\in\Omega$. A vector $p\in\mathbb{R}^n$ is an *upper slope* of $u$ at $y$ if
$$
u(x)\le u(y)+p\cdot(x-y)\qquad\text{for all }x\in\Omega.
$$
The *upper contact set* $\Gamma^+(u)$ of $u$ is the set of the points of $\Omega$ at which $u$ has an upper slope.
:::

:::{prf:proposition} Properties of the upper contact set
:label: prop-upper-contact-set

Let $u\colon\Omega\to\mathbb{R}$ be continuous.

1. The set $\Gamma^+(u)$ is closed in $\Omega$.
1. If $u$ is differentiable at $y\in\Gamma^+(u)$, then $\nabla u(y)$ is the only upper slope of $u$ at $y$.
1. If $u$ is twice continuously differentiable, then $D^2u(y)\le0$ for all $y\in\Gamma^+(u)$.

:::

:::{prf:proof}
(1) Let $y_j\in\Gamma^+(u)$ converge to $y\in\Omega$, and let $p_j$ be an upper slope of $u$ at $y_j$. Let $r>0$ be such that the closed ball $K$ with centre $y$ and radius $2r$ is contained in $\Omega$, and let $|u|\le N$ on $K$. For large $j$ we have $|y_j-y|<r$. If $p_j\ne0$, the point $x=y_j-rp_j/|p_j|$ belongs to $K$, and
$-N\le u(x)\le u(y_j)-r|p_j|\le N-r|p_j|$. So $|p_j|\le2N/r$ for large $j$, and a subsequence of $(p_j)$ converges to a vector $p$. By continuity $p$ is an upper slope of $u$ at $y$.

(2) and (3) Let $p$ be an upper slope of $u$ at $y$. The function $x\mapsto u(x)-p\cdot x$ has a maximum at $y$. So its gradient $\nabla u(y)-p$ vanishes, and in case (3) its matrix of second derivatives $D^2u(y)$ is at most $0$ ({prf:ref}`lem-second-derivatives-maximum`).
:::

:::{prf:example} A cone
:label: ex-contact-set-cone

Let $\Omega=B(z,R)$ and $u(x)=a\,(1-|x-z|/R)$ with $a>0$. This function is concave, and every point of $\Omega$ belongs to $\Gamma^+(u)$. At a point $y\ne z$ the only upper slope is $\nabla u(y)=-\frac aR\,\frac{y-z}{|y-z|}$. At $z$ the upper slopes are the vectors $p$ with $|p|\le\frac aR$, because $-\frac aR|x-z|\le p\cdot(x-z)$ holds for all
$x\in\Omega$ if and only if $|p|\le\frac aR$.
:::

The larger a function is in the interior in comparison with its boundary values, the more slopes it has.

:::{prf:lemma} Slopes in the contact set
:label: lem-contact-set-slopes

Let $u\colon\overline\Omega\to\mathbb{R}$ be continuous, let $m\in\mathbb{R}$ with $u\le m$ on $\partial\Omega$, and let $M=\max_{\overline\Omega}u>m$. For every $p\in\mathbb{R}^n$ with $|p|<(M-m)/d$ there is a point $y\in\Omega$ with $u(y)>m$ at which $p$ is an upper slope of $u$.
:::

:::{prf:proof}
Let $y_0\in\Omega$ with $u(y_0)=M$. The continuous function $v(x)=u(x)-p\cdot(x-y_0)$ has a maximum on $\overline\Omega$ at some point $y$, and $v(y)\ge v(y_0)=M$. For $x\in\partial\Omega$ we have $v(x)\le m+|p|d<M$, so $y\in\Omega$. From $v(x)\le v(y)$ we get $u(x)\le u(y)+p\cdot(x-y)$ for all $x\in\Omega$. Moreover
$u(y)=v(y)+p\cdot(y-y_0)\ge M-|p|d>m$.
:::

## Images of sets and determinants

:::{prf:lemma} Measure of a differentiable image
:label: lem-measure-differentiable-image

Let $U\subseteq\mathbb{R}^n$ be open, let $g\colon U\to\mathbb{R}^n$ be continuously differentiable with derivative $Dg$, and let $E\subseteq U$ be measurable. Then $g(E)$ is measurable, and for every Borel function $h\colon\mathbb{R}^n\to[0,\infty)$
$$
\int_{g(E)}h(p)\,dp\le\int_Eh(g(x))\,|\det Dg(x)|\,dx.
$$
In particular $|g(E)|\le\int_E|\det Dg|\,dx$.
:::

:::{prf:proof}
(1) *Measurability.* The map $g$ is Lipschitz on every closed cube in $U$, so it maps null sets to null sets. A measurable set $E\subseteq U$ is the union of a null set and of countably many compact sets. Hence $g(E)$ is measurable.

(2) *Cubes.* Let $Q\subseteq U$ be a closed cube. We show that $|g(Q)|\le\int_Q|\det Dg|\,dx$. Let $C$ be the maximum of $\|Dg\|$ on $Q$, let $P=[-\frac12,\frac12]^n$, and for $\varepsilon>0$ let $B_\varepsilon$ be the closed ball with centre $0$ and radius $\varepsilon\sqrt n$. For linear maps $T$ with $\|T\|\le C$ let
$$
\eta(\varepsilon)=\sup_{\|T\|\le C}\bigl(|T(P)+B_\varepsilon|-|\det T|\bigr).
$$
Then $\eta(\varepsilon)\to0$ for $\varepsilon\to0$. Otherwise there are $\varepsilon_j\to0$, $T_j$ with $\|T_j\|\le C$, and $\eta_0>0$ with $|T_j(P)+B_{\varepsilon_j}|\ge|\det T_j|+\eta_0$, and we may assume that $T_j\to T$. Then $T_j(P)+B_{\varepsilon_j}$ is contained in the set of points with distance at most $\varrho_j$ from $T(P)$, where $\varrho_j\to0$. The measures of these sets tend to the
measure $|\det T|$ of the compact set $T(P)$, and $|\det T_j|\to|\det T|$, a contradiction.

Let $\varepsilon>0$. As $Dg$ is uniformly continuous on $Q$, we can divide $Q$ into finitely many cubes $Q_i$ with centres $x_i$ and the same side length $s\le\varepsilon$ such that $\|Dg(x)-Dg(x_i)\|\le\varepsilon$ for $x\in Q_i$. By the mean value theorem $|g(x)-g(x_i)-Dg(x_i)(x-x_i)|\le\varepsilon|x-x_i|\le\varepsilon s\sqrt n$ for $x\in Q_i$. So $g(Q_i)$ is contained
in $g(x_i)+s\,(Dg(x_i)(P)+B_\varepsilon)$, and
$$
|g(Q)|\le\sum_i|g(Q_i)|\le\sum_is^n\,|\det Dg(x_i)|+\eta(\varepsilon)\,|Q|.
$$
For $\varepsilon\to0$ the sums on the right-hand side are Riemann sums of the continuous function $|\det Dg|$, and we obtain the claim.

(3) *Measurable sets.* An open set $V\subseteq U$ is a union of countably many closed cubes without common interior points, so $|g(V)|\le\int_V|\det Dg|\,dx$ by (2). Let the closure of $E$ be a compact subset of $U$. Then there are open sets $V_j\supseteq E$ in a compact subset of $U$ with $|V_j\setminus E|\to0$. As $\det Dg$ is bounded on this compact set,
$|g(E)|\le\int_{V_j}|\det Dg|\,dx\to\int_E|\det Dg|\,dx$. A general set $E$ is a union of countably many disjoint sets of this kind.

(4) *Weights.* If $h=1_S$ for a Borel set $S$, then $g(E)\cap S=g(E\cap g^{-1}(S))$, and the claim is (3) for the set $E\cap g^{-1}(S)$. It follows for nonnegative linear combinations of such functions, and by monotone convergence for all $h$.
:::

:::{prf:lemma} Determinant and trace
:label: lem-determinant-trace

Let $S$ and $T$ be symmetric real $n\times n$ matrices with $S\ge0$ and $T\ge0$. Then $\operatorname{tr}(ST)\ge0$ and
$$
\det S\,\det T\le\Bigl(\frac{\operatorname{tr}(ST)}n\Bigr)^n.
$$
:::

:::{prf:proof}
By the spectral theorem ({prf:ref}`thm-finite-dimensional-spectral-theorem`) there is a symmetric matrix $Q\ge0$ with $Q^2=S$. The matrix $QTQ$ is symmetric, and $QTQ\ge0$. Let $\mu_1,\dots,\mu_n\ge0$ be its eigenvalues. By the inequality between the geometric and the arithmetic mean
$$
\det S\,\det T=\det(QTQ)=\mu_1\cdots\mu_n\le\Bigl(\frac{\mu_1+\dots+\mu_n}n\Bigr)^n,
$$
and $\mu_1+\dots+\mu_n=\operatorname{tr}(QTQ)=\operatorname{tr}(Q^2T)=\operatorname{tr}(ST)$.
:::

## Estimates by the determinant of the second derivatives

:::{prf:theorem} Aleksandrov's estimate
:label: thm-aleksandrov-estimate

Let $u\in C^2(\Omega)\cap C(\overline\Omega)$ and $m=\max_{\partial\Omega}u$, and let $\Gamma=\{y\in\Gamma^+(u):u(y)>m\}$. Then
$$
\max_{\overline\Omega}u\le m+\frac d{\omega_n^{1/n}}\Bigl(\int_\Gamma|\det D^2u|\,dx\Bigr)^{1/n}.
$$
:::

:::{prf:proof}
Let $M=\max_{\overline\Omega}u$. We may assume that $M>m$. The set $\Gamma$ is measurable by {prf:ref}`prop-upper-contact-set`(1). By {prf:ref}`lem-contact-set-slopes` and {prf:ref}`prop-upper-contact-set`(2) the ball $B(0,(M-m)/d)$ is contained in the image of $\Gamma$ under the continuously differentiable map $\nabla u$. So
{prf:ref}`lem-measure-differentiable-image` gives
$$
\omega_n\Bigl(\frac{M-m}d\Bigr)^n\le|\nabla u(\Gamma)|\le\int_\Gamma|\det D^2u|\,dx.
$$
:::

If $u\in W^{2,n}_{\mathrm{loc}}(\Omega)$, the map $\nabla u$ need not be continuous, and {prf:ref}`lem-measure-differentiable-image` does not apply to it. We therefore approximate $u$ by smooth functions.

:::{prf:theorem} Aleksandrov's estimate for Sobolev functions
:label: thm-contact-set-estimate-sobolev

Let $u\in W^{2,n}_{\mathrm{loc}}(\Omega)\cap C(\overline\Omega)$, let $m\in\mathbb{R}$ with $u\le m$ on $\partial\Omega$, and let $M=\max_{\overline\Omega}u>m$. Let
$$
\Gamma=\{y\in\Gamma^+(u):u(y)>m,\ D^2u(y)\le0\}.
$$
Then for every continuous function $h\colon\mathbb{R}^n\to[0,\infty)$
$$
\int_{B(0,(M-m)/d)}h(p)\,dp\le\int_\Gamma h(\nabla u)\,|\det D^2u|\,dx.
$$
:::

:::{prf:proof}
The set $\Gamma$ depends on the choice of $D^2u$ on a null set only, and it is measurable by {prf:ref}`prop-upper-contact-set`(1). Let $\eta>0$ with $3\eta<M-m$, and let $r=(M-m-3\eta)/d$. The set $K=\{x\in\overline\Omega:u(x)\ge m+\eta\}$ is a compact subset of $\Omega$. Let $\Omega'$ be an open set with $K\subseteq\Omega'$ and
$\overline{\Omega'}\subseteq\Omega$, and let $y_0\in K$ with $u(y_0)=M$.

(1) *Approximation.* For small $\varepsilon>0$ the functions $\varrho_\varepsilon*u$ are infinitely differentiable on a neighbourhood of $\overline{\Omega'}$. For $\varepsilon\to0$ they converge to $u$ uniformly on $\overline{\Omega'}$, because $u$ is uniformly continuous, and their derivatives of order at most $2$ are
the convolutions with the weak derivatives of $u$ and converge to these in $L^n(\Omega')$ ({prf:ref}`prop-higher-weak-derivative-properties`(6) and {prf:ref}`lem-mollification`(3)). So there is a sequence of functions $u_j$ that are infinitely differentiable near $\overline{\Omega'}$ with $|u_j-u|\le\frac\eta2$ on $\overline{\Omega'}$, $u_j\to u$
uniformly on $\overline{\Omega'}$, $D^2u_j\to D^2u$ in $L^n(\Omega')$, and $\nabla u_j\to\nabla u$ and $D^2u_j\to D^2u$ almost everywhere on $\Omega'$. As the determinant is a homogeneous polynomial of degree $n$, Hölder's inequality shows that $|\det D^2u_j|\to|\det D^2u|$ in $L^1(\Omega')$.

(2) *Slopes of the approximations.* Let $E_j$ be the set of all $y\in K$ with $D^2u_j(y)\le0$ and $|\nabla u_j(y)|\le r$ and
$$
u_j(x)\le u_j(y)+\nabla u_j(y)\cdot(x-y)\qquad\text{for all }x\in\overline{\Omega'}.
$$
This set is compact. We show that $B(0,r)\subseteq\nabla u_j(E_j)$. Let $|p|<r$, and let $y$ be a point of $\overline{\Omega'}$ at which $v(x)=u_j(x)-p\cdot(x-y_0)$ attains its maximum. Then $v(y)\ge u_j(y_0)\ge M-\frac\eta2$. For $x\in\overline{\Omega'}\setminus K$ we have
$$
v(x)\le u(x)+\tfrac\eta2+|p|\,d<m+\tfrac32\eta+(M-m-3\eta)=M-\tfrac32\eta.
$$
Hence $y\in K\subseteq\Omega'$, so $\nabla u_j(y)=p$ and $D^2u_j(y)\le0$ ({prf:ref}`lem-second-derivatives-maximum`), and $y\in E_j$. By {prf:ref}`lem-measure-differentiable-image`

$$
\int_{B(0,r)}h(p)\,dp\le\int_{E_j}h(\nabla u_j)\,|\det D^2u_j|\,dx.
$$ (eq-contact-set-integral-approximation)

(3) *Limits of contact points.* Let $E$ be the set of the points that belong to $E_j$ for infinitely many $j$. We show that $E\subseteq\Gamma$ up to a null set. Let $y\in E$ be a point with $\nabla u_j(y)\to\nabla u(y)$ and $D^2u_j(y)\to D^2u(y)$, and let $p=\nabla u(y)$. Then $u(y)\ge m+\eta>m$, $D^2u(y)\le0$, $|p|\le r$, and $u(x)\le u(y)+p\cdot(x-y)$ for
$x\in\overline{\Omega'}$. For $x=y_0$ this gives $u(y)+p\cdot(y_0-y)\ge M$. So for $x\in\Omega\setminus\Omega'$
$$
u(y)+p\cdot(x-y)=u(y)+p\cdot(y_0-y)+p\cdot(x-y_0)\ge M-rd=m+3\eta>u(x),
$$
because $x\notin K$. Hence $p$ is an upper slope of $u$ at $y$, and $y\in\Gamma$.

(4) *The limit.* Let $C$ be the maximum of $h$ on the closed ball with centre $0$ and radius $r$. The functions $f_j=1_{E_j}h(\nabla u_j)|\det D^2u_j|$ satisfy $0\le f_j\le C|\det D^2u_j|$, and these bounds converge in $L^1(\Omega')$ and almost everywhere. By Fatou's lemma for the functions $C|\det D^2u_j|-f_j\ge0$ we get
$\limsup_j\int f_j\,dx\le\int\limsup_jf_j\,dx$. By (3) and the continuity of $h$ we have $\limsup_jf_j\le1_\Gamma\,h(\nabla u)\,|\det D^2u|$ almost everywhere. So {eq}`eq-contact-set-integral-approximation` gives
$$
\int_{B(0,r)}h(p)\,dp\le\int_\Gamma h(\nabla u)\,|\det D^2u|\,dx,
$$
and for $\eta\to0$ the radius $r$ tends to $(M-m)/d$.
:::

## Estimates for elliptic equations

In this subsection let $A=(a_{ij})$ be a measurable map from $\Omega$ to the symmetric positive definite real $n\times n$ matrices, let $D=\det A$, and let $b\colon\Omega\to\mathbb{R}^n$, $c\colon\Omega\to[0,\infty)$, and $f\colon\Omega\to\mathbb{R}$ be measurable. So $D^{1/n}$ is the geometric mean of the eigenvalues of $A$, and if $A(x)\ge\lambda(x)I$ for a number $\lambda(x)>0$,
then $D(x)^{1/n}\ge\lambda(x)$. For $u\in W^{2,n}_{\mathrm{loc}}(\Omega)$ let
$$
Lu=-\sum_{i,j=1}^na_{ij}\,\partial_{ij}u+b\cdot\nabla u+cu,
$$
as in {prf:ref}`def-elliptic-nondivergence`, but now with weak derivatives. A function $u\in W^{2,n}_{\mathrm{loc}}(\Omega)$ with $Lu=f$ almost everywhere is called a *strong solution* of the equation $Lu=f$.

:::{prf:theorem} Aleksandrov–Bakelman–Pucci estimate
:label: thm-abp-estimate

Let $b=0$, and let $u\in W^{2,n}_{\mathrm{loc}}(\Omega)\cap C(\overline\Omega)$ satisfy $Lu\le f$ almost everywhere on $\Omega$. Let $m=\max_{\partial\Omega}u^+$, and let $\Gamma$ be the set of the points $y\in\Gamma^+(u)$ with $u(y)>m$. Then
$$
\max_{\overline\Omega}u\le\max_{\partial\Omega}u^++\frac d{n\,\omega_n^{1/n}}\Bigl(\int_\Gamma\frac{(f^+)^n}D\,dx\Bigr)^{1/n}.
$$
If $c=0$, this also holds with $\max_{\partial\Omega}u$ in the place of $\max_{\partial\Omega}u^+$, also in the definition of $\Gamma$.
:::

:::{prf:proof}
Let $M=\max_{\overline\Omega}u$. We may assume that $M>m$. We apply {prf:ref}`thm-contact-set-estimate-sobolev` with $h=1$. Let $y$ be a point of the set $\{y\in\Gamma:D^2u(y)\le0\}$ at which the inequality $Lu\le f$ holds. Then $cu\ge0$ at $y$, because $c=0$ or $u(y)>m\ge0$. So $0\le\operatorname{tr}(A(-D^2u))\le f-cu\le f^+$ at $y$. By
{prf:ref}`lem-determinant-trace`
$$
|\det D^2u|=\det(-D^2u)\le\frac1D\Bigl(\frac{\operatorname{tr}(A(-D^2u))}n\Bigr)^n\le\frac{(f^+)^n}{n^nD}.
$$
Hence $\omega_n\bigl(\frac{M-m}d\bigr)^n\le n^{-n}\int_\Gamma(f^+)^n/D\,dx$.
:::

:::{prf:theorem} Estimate with terms of first order
:label: thm-abp-estimate-drift

Let $\beta=\bigl(\int_\Omega|b|^n/D\,dx\bigr)^{1/n}<\infty$, and let $u\in W^{2,n}_{\mathrm{loc}}(\Omega)\cap C(\overline\Omega)$ satisfy $Lu\le f$ almost everywhere on $\Omega$. Let $m=\max_{\partial\Omega}u^+$, and let $\Gamma$ be the set of the points $y\in\Gamma^+(u)$ with $u(y)>m$. Then
$$
\max_{\overline\Omega}u\le\max_{\partial\Omega}u^++C\,d\,\Bigl(\int_\Gamma\frac{(f^+)^n}D\,dx\Bigr)^{1/n},\qquad C=\Bigl(\exp\Bigl(\frac{2^{n-1}(1+\beta^n)}{n^n\,\omega_n}\Bigr)-1\Bigr)^{1/n}.
$$
If $c=0$, this also holds with $\max_{\partial\Omega}u$ in the place of $\max_{\partial\Omega}u^+$, also in the definition of $\Gamma$.
:::

:::{prf:proof}
Let $M=\max_{\overline\Omega}u$. We may assume that $M>m$ and that the integral of $(f^+)^n/D$ over $\Gamma$ is finite. Let $\mu>0$ be a number such that $\mu^n$ is at least this integral. We apply {prf:ref}`thm-contact-set-estimate-sobolev` with $h(p)=1/(\mu^n+|p|^n)$. At almost every point of
$\{y\in\Gamma:D^2u(y)\le0\}$ we have $cu\ge0$, because $c=0$ or $u>m\ge0$, and hence $0\le\operatorname{tr}(A(-D^2u))\le f-b\cdot\nabla u-cu\le f^++|b|\,|\nabla u|$, and by {prf:ref}`lem-determinant-trace`
$$
|\det D^2u|\le\frac{(f^++|b|\,|\nabla u|)^n}{n^nD}\le\frac{2^{n-1}}{n^nD}\bigl((f^+)^n+|b|^n|\nabla u|^n\bigr).
$$
Therefore
$$
\int_\Gamma h(\nabla u)\,|\det D^2u|\,dx\le\frac{2^{n-1}}{n^n}\int_\Gamma\Bigl(\frac{(f^+)^n}{\mu^nD}+\frac{|b|^n}D\Bigr)\,dx\le\frac{2^{n-1}(1+\beta^n)}{n^n}.
$$
On the other hand, for $N=(M-m)/d$ integration in polar coordinates gives
$$
\int_{B(0,N)}h(p)\,dp=\int_0^N\frac{n\,\omega_n\,r^{n-1}}{\mu^n+r^n}\,dr=\omega_n\log\Bigl(1+\frac{N^n}{\mu^n}\Bigr).
$$
So $N\le C\mu$, that is, $M\le m+Cd\mu$. The infimum over all $\mu$ gives the claim.
:::

If $A(x)\ge\lambda I$ for all $x$ with a constant $\lambda>0$, the right-hand sides in the two theorems are at most $\max_{\partial\Omega}u^++\frac{C'd}\lambda\|f^+\|_{L^n(\Gamma)}$ with the same constants $C'$. So only the ellipticity constant from below, the diameter, the dimension, and the size of $b$ matter.

:::{prf:corollary} Comparison and uniqueness of strong solutions
:label: cor-strong-solutions-comparison

Let $\int_\Omega|b|^n/D\,dx<\infty$, and let $u,v\in W^{2,n}_{\mathrm{loc}}(\Omega)\cap C(\overline\Omega)$.

1. If $Lu\le Lv$ almost everywhere on $\Omega$ and $u\le v$ on $\partial\Omega$, then $u\le v$ on $\Omega$.
1. If $Lu=Lv$ almost everywhere on $\Omega$ and $u=v$ on $\partial\Omega$, then $u=v$ on $\Omega$.

:::

:::{prf:proof}
(1) The function $w=u-v$ satisfies $Lw\le0$ almost everywhere and $w^+=0$ on $\partial\Omega$. So $w\le0$ by {prf:ref}`thm-abp-estimate-drift` with $f=0$. For (2) we apply (1) twice.
:::

## Examples

:::{prf:example} The ball
:label: ex-abp-ball

Let $\Omega=B(0,R)$ and $u(x)=\frac1{2n}(R^2-|x|^2)$. Then $-\Delta u=1$, and $u=0$ on $\partial\Omega$. As $u$ is concave, $\Gamma^+(u)=\Omega$. We have $\nabla u(x)=-\frac xn$, so $|\nabla u(\Omega)|=\omega_n(R/n)^n=\int_\Omega|\det D^2u|\,dx$, and there is equality in {prf:ref}`lem-measure-differentiable-image`. {prf:ref}`thm-abp-estimate` gives
$$
u\le\frac{2R}{n\,\omega_n^{1/n}}\,\bigl(\omega_nR^n\bigr)^{1/n}=\frac{2R^2}n,
$$
while the maximum of $u$ is $\frac{R^2}{2n}$. So the estimate loses only a factor $4$ here.
:::

:::{prf:example} Exponents less than $n$
:label: ex-abp-exponent

Let $n\ge2$ and $0<\alpha<1$, and let $B=B(0,1)$. For $x\in B$, $x\ne0$, let
$$
A(x)=I+\kappa\,\frac{x\,x^{\mathsf T}}{|x|^2},\qquad1+\kappa=\frac{n-1}{1-\alpha},
$$
and let $A(0)=I$. As $\kappa>n-2\ge0$, we have $I\le A(x)\le(1+\kappa)I$. For a function $u(x)=g(|x|)$ the vector $x/|x|$ is an eigenvector of $D^2u(x)$ with eigenvalue $g''(|x|)$, and the vectors orthogonal to $x$ are eigenvectors with eigenvalue $g'(|x|)/|x|$. For $u(x)=1-|x|^\alpha$ this gives for $x\ne0$, with $r=|x|$,
$$
\sum_{i,j}a_{ij}\,\partial_{ij}u=-(1+\kappa)\,\alpha(\alpha-1)\,r^{\alpha-2}-(n-1)\,\alpha\,r^{\alpha-2}=0.
$$
For $0<\varepsilon<1$ let $u_\varepsilon(x)=1-(|x|^2+\varepsilon^2)^{\alpha/2}$. This function is infinitely differentiable, and its derivatives of order one and two are at most $C|x|^{\alpha-1}$ and $C|x|^{\alpha-2}$ in absolute value, with a constant $C$ that does not depend on $\varepsilon$. Let $1\le p<n/(2-\alpha)$. Then
$|x|^{\alpha-2}$ belongs to $L^p(B)$. By dominated convergence $u_\varepsilon$ and its derivatives of order one and two converge in $L^p(B)$ to $u$ and its pointwise derivatives for $\varepsilon\to0$. So $u\in W^{2,p}(B)$ by {prf:ref}`prop-higher-weak-derivative-properties`(5). This has two consequences.

1. The functions $u$ and $0$ belong to $W^{2,p}(B)\cap C(\overline B)$, they vanish on $\partial B$, and they satisfy $-\sum_{i,j}a_{ij}\,\partial_{ij}u=0$ almost everywhere. So the uniqueness in {prf:ref}`cor-strong-solutions-comparison` fails for functions in $W^{2,p}(B)$.
1. The functions $f_\varepsilon=-\sum_{i,j}a_{ij}\,\partial_{ij}u_\varepsilon$ converge to $0$ in $L^p(B)$. But $u_\varepsilon\le0$ on $\partial B$ and $u_\varepsilon(0)=1-\varepsilon^\alpha\to1$. So the norm in $L^n$ in {prf:ref}`thm-abp-estimate` cannot be replaced by a constant multiple of the norm in $L^p$, not even for smooth functions $u$.

For every $p<n$ there is an $\alpha<1$ with $p<n/(2-\alpha)$. Therefore no exponent less than $n$ suffices for all uniformly elliptic equations. For $p\ge n/(2-\alpha)$ the second derivatives of $u$ do not belong to $L^p(B)$, in accordance with the corollary.
:::

% history

The estimate has its name from three authors. According to the survey of Apushkinskaya and Nazarov
{cite:p}`ApushkinskayaNazarov2022`, estimates of this kind appeared first in papers of Aleksandrov
of 1960 and Bakelman of 1961, and the paper of Bakelman had been submitted earlier. Bakelman
compared the graph of a solution of class $C^2$ that vanishes on the boundary with its convex
hull, and he bounded the solution by a norm in $L^n$ of the right-hand side, also for quasilinear
equations {cite:p}`Bakelman1961`. The note of Aleksandrov states without complete proofs an
estimate for continuous solutions with weak derivatives of second order in $L^n$ on smaller sets,
and a maximum principle for operators with terms of first order. It says that the exponent $n$
cannot be lowered, neither for the coefficients of first order nor, by an example of Reshetnyak,
for the derivatives of second order {cite:p}`Aleksandrov1960`. According to the survey,
Aleksandrov treated the general case in 1963 and showed that his estimate is sharp. Pucci found the estimates again in a paper of
1966, for uniformly elliptic operators, and noted at its end that his results are special cases of theorems in two papers of
Aleksandrov that had just appeared (pp. 20–24 and 30 of {cite}`Pucci1966`). Gilbarg and Trudinger attribute the maximum principle and
the uniqueness of strong solutions to Aleksandrov, and they say that the essential case,
{prf:ref}`thm-abp-estimate` for twice continuously differentiable functions, is already in the
work of Bakelman {cite:p}`GilbargTrudinger2001`. They mention other versions by Bony and by Pucci,
and they say that Aleksandrov proved that the norms in $L^n$ cannot be replaced by norms in $L^p$
with $p<n$.

The definitions, the main steps of the proofs, and the coefficients in {prf:ref}`ex-abp-exponent`
are from the book of Gilbarg and Trudinger {cite:p}`GilbargTrudinger2001`. The proof of
{prf:ref}`thm-contact-set-estimate-sobolev` on this page differs from the approximation there,
which uses the equation. Here the contact sets of the approximating functions are followed to the
limit, so the result concerns a single function, and the integral extends over its contact set.

% formalisation-note

The results without terms of first order are formalised in Tau Ceti, in the file `ContactSet.lean` and in the folder `AleksandrovBakelmanPucci` of `TauCeti/Analysis/PDE/MaximumPrinciple` (by the Tau Ceti contributors), for functions of class $C^2$ and for functions in $W^{2,n}_{\mathrm{loc}}(\Omega)$. For operators with terms of first order the file `Trace.lean`
of this folder proves the maximum principle for functions that are moreover of class $C^1$ in $\Omega$, but not the estimate of {prf:ref}`thm-abp-estimate-drift`. {prf:ref}`lem-measure-differentiable-image` is a case of
a result in the file `Mathlib/MeasureTheory/Function/Jacobian.lean` of Mathlib (Sébastien Gouëzel).
