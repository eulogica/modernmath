(sec-frobenius-theorem)=
# Frobenius' theorem

Frobenius' theorem says when a family of $k$-dimensional tangent planes, one at each point of a manifold, consists of the tangent planes of $k$-dimensional submanifolds:
this holds if and only if the Lie bracket of any two vector fields in the planes is again in the planes. For example, the planes in
$\mathbb{R}^3$ that are spanned by $X=(1,0,y)$ and $Y=(0,1,x)$ at the point $(x,y,z)$ satisfy the condition, because $[X,Y]=0$, and they are the tangent planes of the surfaces $z=xy+c$. The planes that
are spanned by $(1,0,y)$ and $(0,1,0)$ do not satisfy it, and no surface is tangent to all of them.

The theorem is also a criterion for systems of differential equations. A system $\partial_xu=F(x,y,u)$, $\partial_yu=G(x,y,u)$ has more equations than unknown functions. It has solutions
with all initial values if and only if the equation $\partial_y\partial_xu=\partial_x\partial_yu$ holds as a consequence of the system.

This page contains the following statements.

* {prf:ref}`def-distribution-of-planes`: distributions, integral manifolds, and involutive distributions.
* {prf:ref}`prop-tests-for-involutive-distributions`: tests, and integrable distributions are involutive.
* {prf:ref}`thm-frobenius-integrability`: Frobenius' theorem.
* {prf:ref}`cor-first-integrals-of-a-distribution`: first integrals of a distribution.
* {prf:ref}`thm-overdetermined-systems`: systems that prescribe all partial derivatives.
* {prf:ref}`thm-frobenius-for-one-forms`: the condition for one-forms.
* {prf:ref}`cor-integrating-factors`: integrating factors.
* {prf:ref}`thm-leaves-of-a-distribution`: maximal integral manifolds.
* {prf:ref}`prop-leaves-of-vector-fields-and-submersions`: integral curves and fibres as leaves.
* {prf:ref}`ex-involutive-distributions`: involutive distributions and their leaves.
* {prf:ref}`ex-distributions-that-are-not-involutive`: a contact form, and a system with only one solution.

Smooth manifolds are those of {prf:ref}`def-smooth-manifold`, and $M$ is a smooth manifold of dimension $n$. The distributions on this page have no connection with the distributions of analysis, which are
linear functions on spaces of test functions.

(sec-distributions-of-planes)=
## Distributions and integral manifolds

:::{prf:definition} Distributions, integral manifolds, and involutive distributions
:label: def-distribution-of-planes

A *distribution* of rank $k$ on $M$ is a smooth subbundle $D$ of rank $k$ of the tangent bundle $TM$. It assigns to every point $p\in M$ a $k$-dimensional subspace $D_p$ of $T_pM$. A vector field $X$ on an open set $U\subseteq M$ is *in* $D$ if $X_p\in D_p$ for all $p\in U$.

1. An *integral manifold* of $D$ is an immersed submanifold $S\ne\emptyset$ of $M$ with $T_pS=D_p$ for all $p\in S$. The distribution $D$ is *integrable* if every point of $M$ belongs to an integral manifold of $D$.
1. The distribution $D$ is *involutive* if for every open set $U\subseteq M$ and all vector fields $X$ and $Y$ on $U$ that are in $D$ the bracket $[X,Y]$ is in $D$.
1. A chart $\varphi=(x_1,\dots,x_n)\colon U\to(-1,1)^n$ of $M$ whose image is the whole cube is *flat* for $D$ if $D_q$ is spanned by $\frac\partial{\partial x_1}\big|_q,\dots,\frac\partial{\partial x_k}\big|_q$ for all $q\in U$. The *plaques* of the chart are the sets

   $$
   P_c=\{q\in U:x_{k+1}(q)=c_1,\dots,x_n(q)=c_{n-k}\}\qquad\text{with }c\in(-1,1)^{n-k}.
   $$
:::

The plaques of a flat chart are connected embedded submanifolds of dimension $k$, and they are integral manifolds of $D$.

:::{prf:proposition} Tests for involutive distributions
:label: prop-tests-for-involutive-distributions

Let $D$ be a distribution of rank $k$ on $M$.

1. The distribution $D$ is involutive if every point of $M$ has an open neighbourhood $U$ with a smooth frame $X_1,\dots,X_k$ of $D$ over $U$ such that all $[X_i,X_j]$ are in $D$.
1. The distribution $D$ is involutive if $[X,Y]$ is in $D$ for all vector fields $X$ and $Y$ on $M$ that are in $D$.
1. If $k\le1$ or $k=n$, then $D$ is involutive.
1. Let $X$ and $Y$ be vector fields on an open set $U\subseteq M$ that are in $D$. If a point $p\in U$ belongs to an integral manifold of $D$, then $[X,Y]_p\in D_p$. So every integrable distribution is involutive.
:::

:::{prf:proof}
(1) Let $X$ and $Y$ be vector fields in $D$ on an open set $V$. On $U\cap V$ we have $X=\sum_if_iX_i$ and $Y=\sum_jg_jX_j$ with smooth functions $f_i$ and $g_j$ ({prf:ref}`prop-smooth-sections-frames`(2)). By {prf:ref}`prop-lie-bracket-vector-fields`(3)

$$
[X,Y]=\sum_{i,j}f_ig_j[X_i,X_j]+\sum_{i,j}f_i(X_ig_j)X_j-\sum_{i,j}g_j(X_jf_i)X_i ,
$$

and this is in $D$.

(2) Let $X$ and $Y$ be vector fields in $D$ on an open set $U$, and let $p\in U$. Let $h$ be a smooth function on $M$ with support in $U$ that is $1$ near $p$ ({prf:ref}`prop-smooth-bump-functions`). Then $hX$ and $hY$, extended by $0$, are in $D$, and $[hX,hY]_p=[X,Y]_p$.

(3) If $k=1$ and $X_1$ is a frame of $D$ over $U$, then $[X_1,X_1]=0$, and (1) applies. The cases $k=0$ and $k=n$ are clear.

(4) Let $S$ be an integral manifold with $p\in S$, and let $j\colon S\to M$ be the inclusion. For $q\in S\cap U$ there is exactly one vector $X'_q\in T_qS$ with $dj_qX'_q=X_q$, because $dj_q$ is an isomorphism from $T_qS$ to $D_q$. In the coordinates of {prf:ref}`prop-immersion-local-form`(1) the map $j$ is $x\mapsto(x,0)$, and the components of $X'$ are the first $k$ components of $X\circ j$. So $X'$ is a vector field on the open subset $S\cap U=j^{-1}(U)$ of $S$, and it is $j$-related to $X$. In the same way we
find a vector field $Y'$ that is $j$-related to $Y$. By {prf:ref}`prop-related-vector-fields`(2) the vector fields $[X',Y']$ and $[X,Y]$ are $j$-related. So $[X,Y]_p=dj_p([X',Y']_p)\in D_p$.
:::

(sec-frobenius-theorem-and-first-integrals)=
## Frobenius' theorem

:::{prf:theorem} Frobenius' theorem
:label: thm-frobenius-integrability

Let $D$ be a distribution of rank $k$ on a smooth manifold $M$. The following are equivalent.

1. [(a)] The distribution $D$ is involutive.
1. [(b)] The distribution $D$ is integrable.
1. [(c)] For every point $p\in M$ there is a chart $\varphi$ of $M$ at $p$ that is flat for $D$ and satisfies $\varphi(p)=0$.
:::

:::{prf:proof}
(c) implies (b), because the plaques of a flat chart are integral manifolds. (b) implies (a) by {prf:ref}`prop-tests-for-involutive-distributions`(4).

Let $D$ be involutive, and let $p\in M$. Choose a chart $(y_1,\dots,y_n)$ at $p$. We can number the coordinates so that $D_p$ and the span of $\frac\partial{\partial y_{k+1}}\big|_p,\dots,\frac\partial{\partial y_n}\big|_p$ have the intersection $0$. Let $\pi=(y_1,\dots,y_k)$, a smooth map from the domain of the chart to $\mathbb{R}^k$. The kernel of $d\pi_q$ is the span of $\frac\partial{\partial y_{k+1}}\big|_q,\dots,\frac\partial{\partial y_n}\big|_q$. So $d\pi_p\colon D_p\to\mathbb{R}^k$ is an isomorphism. Let $Z_1,\dots,Z_k$ be a smooth frame of $D$
near $p$. The matrix $A(q)$ with the columns $d\pi_q(Z_j)$ depends smoothly on $q$ and is invertible at $p$, so it is invertible on an open neighbourhood $V$ of $p$, and its inverse is smooth by {prf:ref}`prop-inversion-differentiable`. Hence there is a smooth frame $Y_1,\dots,Y_k$ of $D$ over $V$ with $d\pi(Y_i)=e_i$, namely $Y_i=\sum_j(A^{-1})_{ji}Z_j$. This means that $Y_i$ is $\pi$-related to the constant vector field $e_i$ on $\mathbb{R}^k$. By {prf:ref}`prop-related-vector-fields`(2) the bracket $[Y_i,Y_j]$ is $\pi$-related to $[e_i,e_j]=0$. So
$d\pi([Y_i,Y_j])=0$. Since $[Y_i,Y_j]$ is in $D$ and $d\pi_q$ is injective on $D_q$ for $q\in V$, we obtain $[Y_i,Y_j]=0$.

By {prf:ref}`thm-commuting-fields-are-coordinate-fields`(1) there is a chart $\psi=(x_1,\dots,x_n)$ at $p$ with $\psi(p)=0$ and $Y_i=\frac\partial{\partial x_i}$ for $i\le k$. Let $r>0$ be so small that the image of $\psi$ contains $(-r,r)^n$. The restriction of $\frac1r\psi$ to $\psi^{-1}((-r,r)^n)$ is a flat chart.
:::

:::{prf:corollary} First integrals of a distribution
:label: cor-first-integrals-of-a-distribution

Let $D$ be a distribution of rank $k$ on $M$, and let $m=n-k$.

1. The distribution $D$ is involutive if and only if every point of $M$ has an open neighbourhood $U$ with functions $f_1,\dots,f_m\in C^\infty(U)$ such that for all $q\in U$ the linear forms $(df_1)_q,\dots,(df_m)_q$ are linearly independent and $D_q$ is the intersection of their kernels.
1. Let $f_1,\dots,f_m$ be functions as in (1) on $U$, let $q\in U$, and let $h$ be a smooth function on a neighbourhood of $q$ with $dh(X)=0$ for all vector fields $X$ in $D$. Near $q$ we have $h=H(f_1,\dots,f_m)$ with a smooth function $H$ on an open subset of $\mathbb{R}^m$.

The functions $f_1,\dots,f_m$ are called *first integrals* of $D$.
:::

:::{prf:proof}
(1) If $D$ is involutive, then take a flat chart and $f_a=x_{k+a}$. Conversely, let $f=(f_1,\dots,f_m)\colon U\to\mathbb{R}^m$ be as in the statement, and let $q\in U$. By {prf:ref}`cor-local-form-submersion` there is a chart $(x_1,\dots,x_n)$ of $M$ at $q$ with $x_{k+a}=f_a$ for $1\le a\le m$. In its domain the intersection of the kernels is spanned by $\frac\partial{\partial x_1},\dots,\frac\partial{\partial x_k}$, whose brackets are $0$. So $D$ is involutive by {prf:ref}`prop-tests-for-involutive-distributions`(1).

(2) We use the chart from the proof of (1) and restrict it to the inverse image $W$ of an open cube on which $h$ is defined. There $\frac{\partial h}{\partial x_i}=0$ for $i\le k$, so $h$ depends only on $(x_{k+1},\dots,x_n)=(f_1,\dots,f_m)$.
:::

For a distribution on an open subset of $\mathbb{R}^n$ that is spanned by one vector field without zeros, the existence of first integrals is {prf:ref}`cor-first-integrals-near-a-regular-point`.

(sec-overdetermined-systems)=
## Systems of differential equations

Let $k\ge1$ and $m\ge0$, let $U\subseteq\mathbb{R}^k\times\mathbb{R}^m$ be open, and let $F_1,\dots,F_k\colon U\to\mathbb{R}^m$ be smooth maps. We write the points of $U$ as $(x,y)$. Let $\partial_jF_i$ be the partial derivative with respect to $x_j$, and let $\partial_yF_i(x,y)\in\mathbb{R}^{m\times m}$ be the derivative with respect to $y$. A *solution* of the system

$$
\partial_iu(x)=F_i(x,u(x))\qquad(i=1,\dots,k)
$$

on an open set $V\subseteq\mathbb{R}^k$ is a smooth map $u\colon V\to\mathbb{R}^m$ that satisfies these equations and $(x,u(x))\in U$ for all $x\in V$.

:::{prf:theorem} Systems that prescribe all partial derivatives
:label: thm-overdetermined-systems

Let $k\ge1$ and $m\ge0$, let $U\subseteq\mathbb{R}^k\times\mathbb{R}^m$ be open, and let $F_1,\dots,F_k\colon U\to\mathbb{R}^m$ be smooth maps. Solutions of the system $\partial_iu(x)=F_i(x,u(x))$, $i=1,\dots,k$, are defined as above.

1. The following are equivalent.

   1. For every $(x_0,y_0)\in U$ there is a solution $u$ on an open neighbourhood of $x_0$ with $u(x_0)=y_0$.
   1. For all $i$ and $j$ we have $\partial_jF_i+(\partial_yF_i)F_j=\partial_iF_j+(\partial_yF_j)F_i$ on $U$.

1. If $V\subseteq\mathbb{R}^k$ is open and connected and two solutions on $V$ agree at one point of $V$, then they are equal.
:::

:::{prf:proof}
(1) On $U$ let $X_i=(e_i,F_i)$ for $1\le i\le k$. These vector fields are a frame of a distribution $D$ of rank $k$. By {prf:ref}`prop-lie-bracket-vector-fields`(2)

$$
[X_i,X_j]=\bigl(0,\ \partial_iF_j+(\partial_yF_j)F_i-\partial_jF_i-(\partial_yF_i)F_j\bigr).
$$

A vector $(0,w)$ belongs to $D_{(x,y)}$ only if $w=0$. So (b) holds if and only if all $[X_i,X_j]$ are in $D$, and by {prf:ref}`prop-tests-for-involutive-distributions`(1) this means that $D$ is involutive.

Assume (a). If $u$ is a solution on $V$, then its graph $\{(x,u(x)):x\in V\}$ is an embedded submanifold, and its tangent space at $(x,u(x))$ is spanned by the vectors $(e_i,\partial_iu(x))=X_i(x,u(x))$. So the graph is an integral manifold of $D$. By (a) $D$ is integrable, and by {prf:ref}`prop-tests-for-involutive-distributions`(4) it is involutive.

Assume (b). By {prf:ref}`thm-frobenius-integrability` there is an embedded integral manifold $S$ of $D$ with $(x_0,y_0)\in S$. Let $\pi\colon S\to\mathbb{R}^k$ be the map $(x,y)\mapsto x$. Its derivative at $(x_0,y_0)$ takes $X_i(x_0,y_0)$ to $e_i$, so it is an isomorphism. By {prf:ref}`thm-inverse-function-manifolds` the restriction of $\pi$ to an open neighbourhood $S'$ of $(x_0,y_0)$ in $S$ is a diffeomorphism onto an open set $V$. Its inverse has the form $x\mapsto(x,u(x))$ with a smooth map $u$, and $u(x_0)=y_0$. The vector $(e_i,\partial_iu(x))$ is tangent to
$S$ at $(x,u(x))$. So it is an element of $D_{(x,u(x))}$ with the first component $e_i$, and hence it is $(e_i,F_i(x,u(x)))$. So $u$ is a solution.

(2) Let $u$ and $v$ be solutions on $V$. The set of the points at which they agree is closed in $V$. Let $u(x_1)=v(x_1)$, and let $x$ be a point of an open ball in $V$ with the centre $x_1$. For $t\in[0,1]$ let $w(t)=u(x_1+t(x-x_1))$. Then $w$ is a solution of the ordinary differential equation $w'(t)=\sum_i(x-x_1)_iF_i(x_1+t(x-x_1),w(t))$, and so is the corresponding map for $v$, with the same value at $t=0$. The right side is a smooth function of $(t,w)$ on the open set of all $(t,w)\in\mathbb{R}\times\mathbb{R}^m$ with $(x_1+t(x-x_1),w)\in U$, so it is locally Lipschitz in $w$. By {prf:ref}`thm-uniqueness-locally-lipschitz-ode` the two solutions are equal, so $u(x)=v(x)$. Hence the set is open. Since $V$ is connected, it is empty or equal to $V$.
:::

(sec-frobenius-theorem-for-one-forms)=
## One-forms and integrating factors

We formulate the condition for one-forms on open subsets of $\mathbb{R}^n$, with the exterior derivative of {prf:ref}`def-exterior-derivative`. On a manifold it can be tested in charts.

:::{prf:theorem} Frobenius' theorem for one-forms
:label: thm-frobenius-for-one-forms

Let $U\subseteq\mathbb{R}^n$ be open, and let $\omega_1,\dots,\omega_m$ be one-forms on $U$ that are linearly independent at every point. The subspaces

$$
D_p=\{v\in\mathbb{R}^n:\omega_1(p)(v)=\dots=\omega_m(p)(v)=0\}
$$

form a distribution $D$ of rank $n-m$ on $U$. The following are equivalent.

1. [(a)] The distribution $D$ is involutive.
1. [(b)] We have $d\omega_a(p)(v,w)=0$ for $1\le a\le m$, $p\in U$, and $v,w\in D_p$.
1. [(c)] Every point of $U$ has an open neighbourhood with one-forms $\eta_{ab}$ on it such that $d\omega_a=\sum_{b=1}^m\eta_{ab}\wedge\omega_b$ for $1\le a\le m$.
1. [(d)] We have $d\omega_a\wedge\omega_1\wedge\dots\wedge\omega_m=0$ for $1\le a\le m$.
:::

:::{prf:proof}
The one-forms define a smooth homomorphism from the tangent bundle $U\times\mathbb{R}^n$ to $U\times\mathbb{R}^m$ that is surjective at every point. So $D$ is a smooth subbundle by {prf:ref}`thm-smooth-subbundles`(3).

Let $p\in U$. By {prf:ref}`prop-smooth-sections-frames`(4) there are one-forms $\omega_{m+1},\dots,\omega_n$ on an open neighbourhood $V$ of $p$ such that $\omega_1,\dots,\omega_n$ are a basis of the linear forms at every point of $V$. Let $X_1,\dots,X_n$ be the vector fields on $V$ that are the dual basis at every point. They are smooth, and $X_{m+1},\dots,X_n$ are a frame of $D$ over $V$. The products $\omega_b\wedge\omega_c$ with $b<c$ are a basis of the alternating bilinear forms at every point, and

$$
d\omega_a=\sum_{1\le b<c\le n}h_{abc}\,\omega_b\wedge\omega_c,\qquad h_{abc}=d\omega_a(X_b,X_c).
$$

Let $a\le m$. For $b,c>m$ the functions $\omega_a(X_b)$ and $\omega_a(X_c)$ are $0$, and {prf:ref}`thm-exterior-derivative-vector-fields` gives $h_{abc}=-\omega_a([X_b,X_c])$. So the brackets $[X_b,X_c]$ with $b,c>m$ are in $D$ if and only if $h_{abc}=0$ for all $a\le m$ and $m<b<c$. By {prf:ref}`prop-tests-for-involutive-distributions`(1) the brackets satisfy this near every point if and only if (a) holds. Since $X_{m+1},\dots,X_n$ span the
spaces $D_q$, the condition on the functions $h_{abc}$ near every point means (b).

If $h_{abc}=0$ for all $a\le m$ and $m<b<c$, then $d\omega_a=\sum_{b\le m}\sum_{c>b}h_{abc}\,\omega_b\wedge\omega_c$, which is (c) with $\eta_{ab}=-\sum_{c>b}h_{abc}\,\omega_c$. Next, (c) implies (d), because $\omega_b\wedge\omega_1\wedge\dots\wedge\omega_m=0$ for $b\le m$. Finally

$$
d\omega_a\wedge\omega_1\wedge\dots\wedge\omega_m=\sum_{m<b<c\le n}h_{abc}\,\omega_b\wedge\omega_c\wedge\omega_1\wedge\dots\wedge\omega_m ,
$$

and the products on the right-hand side are linearly independent at every point. So (d) implies that $h_{abc}=0$ for $m<b<c$, which is (b).
:::

:::{prf:corollary} Integrating factors
:label: cor-integrating-factors

Let $U\subseteq\mathbb{R}^n$ be open, and let $\omega$ be a one-form on $U$ with $\omega(p)\ne0$ for all $p\in U$.

1. We have $\omega\wedge d\omega=0$ if and only if every point of $U$ has an open neighbourhood $V$ with functions $f,h\in C^\infty(V)$ such that $f$ has no zeros and $\omega=f\,dh$ on $V$. The function $\frac1f$ is called an *integrating factor*, because $\frac1f\omega$ is exact.
1. If $n=2$, then every point of $U$ has an open neighbourhood on which $\omega$ has an integrating factor.
1. Let $n=3$ and $\omega=F_1\,dx_1+F_2\,dx_2+F_3\,dx_3$. The condition in (1) is $F\cdot\operatorname{curl}F=0$.
:::

:::{prf:proof}
(1) If $\omega=f\,dh$, then $d\omega=df\wedge dh$, and $\omega\wedge d\omega=f\,dh\wedge df\wedge dh=0$. Conversely, let $\omega\wedge d\omega=0$. By {prf:ref}`thm-frobenius-for-one-forms`, with $m=1$, the kernels of $\omega$ form an involutive distribution. By {prf:ref}`cor-first-integrals-of-a-distribution` every point has an open neighbourhood $V$ with a function $h\in C^\infty(V)$ such that $\omega(q)$ and $dh(q)\ne0$ have the same kernel for all $q\in V$. So $\omega=f\,dh$ with a function $f$ without zeros. Near every point there is an index $i$ with
$\partial_ih\ne0$, and there $f=\omega(e_i)/\partial_ih$. So $f$ is smooth.

(2) All forms of degree $3$ on an open subset of $\mathbb{R}^2$ are $0$.

(3) With the notation of {prf:ref}`prop-grad-curl-div` we have $\omega=\lambda_F$ and $\omega\wedge d\omega=\lambda_F\wedge\omega_{\operatorname{curl}F}=(F\cdot\operatorname{curl}F)\,dx_1\wedge dx_2\wedge dx_3$.
:::

(sec-maximal-integral-manifolds)=
## Maximal integral manifolds

:::{prf:theorem} Leaves
:label: thm-leaves-of-a-distribution

Let $D$ be an involutive distribution of rank $k$ on a smooth manifold $M$. The *leaf* of a point $p\in M$ is the set $L_p$ of the end points of the piecewise continuously differentiable curves $\gamma$ in $M$ that begin at $p$ and satisfy $\gamma'(t)\in D_{\gamma(t)}$ for all $t$, where one-sided derivatives are used at the break points.

1. The leaves form a partition of $M$.
1. On every leaf $L$ there is exactly one topology and smooth structure with which $L$ is a connected integral manifold of $D$.
1. If $S$ is a connected integral manifold of $D$ and $S\cap L\ne\emptyset$ for a leaf $L$, then $S$ is an open subset of $L$, with the induced topology and smooth structure.
1. Let $N$ be a connected smooth manifold, and let $f\colon N\to M$ be a smooth map with $df_q(T_qN)\subseteq D_{f(q)}$ for all $q\in N$. Then $f(N)$ is contained in one leaf $L$, and $f$ is smooth as a map to $L$.
1. Let $N$ be a smooth manifold, and let $f\colon N\to M$ be a smooth map whose image is contained in a leaf $L$. Then $f$ is smooth as a map to $L$.
:::

:::{prf:proof}
By {prf:ref}`thm-frobenius-integrability` the domains of the flat charts cover $M$. We begin with two remarks.

(A) Let $\varphi=(x_1,\dots,x_n)$ be a flat chart on $U$. Let $f\colon N\to U$ be a smooth map from a connected smooth manifold with $df_q(T_qN)\subseteq D_{f(q)}$ for all $q\in N$, or a piecewise continuously differentiable curve with velocities in $D$. Then the functions $x_{k+1}\circ f,\dots,x_n\circ f$ have the derivative $0$, so they are constant. Hence $f(N)$ is contained in one plaque.

(B) Let $P$ be a plaque of a flat chart, and let $U'$ be the domain of another flat chart. The set $P\cap U'$ is open in $P$. Its connected components are open in $P$, and there are only countably many of them, because $P$ has a countable base. By (A) each component is contained in one plaque of $U'$. So $P$ meets only countably many plaques of $U'$, and for every plaque $P'$ of $U'$ the set $P\cap P'$ is a union of components of $P\cap U'$ and hence open in $P$.

*The leaf topology.* Let $\mathcal{B}$ be the set of all subsets of $M$ that are open in some plaque of a flat chart. Let $B,B'\in\mathcal{B}$ be open in the plaques $P$ and $P'$. By (B) the set $P\cap P'$ is open in $P$ and in $P'$. Plaques are embedded submanifolds, so $P$ and $P'$ induce the same topology on $P\cap P'$. Hence $B\cap B'$ is open in $P$. So $\mathcal{B}$ is a base of a topology $\mathcal{T}$ on the set $M$. It is finer than the given topology, because an open subset of $M$ meets every plaque in an open
subset of the plaque. So $\mathcal{T}$ is a Hausdorff topology. Each plaque $P$ is open for $\mathcal{T}$, and $\mathcal{T}$ induces on it the topology of a submanifold.

For a flat chart $\varphi$ and a plaque $P$ of $\varphi$ let $\varphi_P=(x_1,\dots,x_k)|_P$, a homeomorphism from $P$ onto $(-1,1)^k$. If $P'$ is a plaque of a flat chart $\varphi'$, then the map $\varphi'_{P'}\circ\varphi_P^{-1}$ on the open set $\varphi_P(P\cap P')$ is obtained from the first $k$ components of the smooth map $\varphi'\circ\varphi^{-1}$ by fixing the last $n-k$ variables. So it is smooth, and the maps $\varphi_P$ form a smooth atlas for $\mathcal{T}$.

*Leaves.* Reversing curves and joining them shows that $q\in L_p$ is an equivalence relation. This is (1). If $q\in L_p$ and $P$ is a plaque with $q\in P$, then $P\subseteq L_p$, because $q$ is joined to every point of $P$ by a segment in the coordinates $\varphi_P$. So the leaves are open for $\mathcal{T}$. Let $\gamma$ be a curve as in the definition of $L_p$. By (A) every $t$ has a neighbourhood that $\gamma$ maps into one plaque. So $\gamma$ is continuous for $\mathcal{T}$. Hence every leaf is path-connected for $\mathcal{T}$.

Next we show that the topology of $L_p$ has a countable base. Since $M$ has a countable base, there is a countable set $\mathcal{U}$ of flat charts whose domains cover $M$. Let $\mathcal{P}_0$ be the set of the plaques of charts in $\mathcal{U}$ that contain $p$, and let $\mathcal{P}_{r+1}$ be the set of the plaques of charts in $\mathcal{U}$ that meet an element of $\mathcal{P}_r$. By (B) and induction on $r$ all sets $\mathcal{P}_r$ are countable. Let $Q$ be the union of all plaques in $\bigcup_r\mathcal{P}_r$. It is open for
$\mathcal{T}$ and contains $p$. Let $q\in M\setminus Q$, and let $P'$ be a plaque of a chart in $\mathcal{U}$ with $q\in P'$. Then $P'\cap Q=\emptyset$, since otherwise $P'$ would belong to some $\mathcal{P}_{r+1}$. So $Q$ is also closed for $\mathcal{T}$. Since $L_p$ is connected, $L_p\subseteq Q$. So $L_p$ is covered by countably many plaques, which are open and have countable bases.

Hence $L_p$ with the topology $\mathcal{T}$ and the charts $\varphi_P$ is a connected smooth manifold of dimension $k$. In the charts $\varphi_P$ and $\varphi$ the inclusion $L_p\to M$ is $x\mapsto(x,c)$. So $L_p$ is an immersed submanifold with the tangent spaces $D_q$, and it is a connected integral manifold.

(4) By (A) every point of $N$ has a connected open neighbourhood $W$ with $f(W)$ in one plaque $P$. Since $P$ is an embedded submanifold, $f\colon W\to P$ is smooth ({prf:ref}`thm-maps-into-submanifolds`(2)). So $f$ is continuous for $\mathcal{T}$. The leaves are open for $\mathcal{T}$ and disjoint, and $N$ is connected. So $f(N)$ is contained in one leaf.

(3) By (4) $S\subseteq L$, and the inclusion $S\to L$ is smooth. Its derivatives are injective maps between spaces of dimension $k$. So it is an injective local diffeomorphism, and by {prf:ref}`thm-inverse-function-manifolds`(2) it is a diffeomorphism onto an open subset of $L$.

(2) We have found one structure with this property. Any other structure makes the set $L$ a connected integral manifold $S$, and by (3) it is the same.

(5) Let $q\in N$, let $\varphi$ be a flat chart on $U$ with $f(q)\in U$, and let $W$ be a connected open neighbourhood of $q$ with $f(W)\subseteq U$. The plaques of $\varphi$ that are contained in $L$ are disjoint open subsets of $L$, and $L$ has a countable base. So there are only countably many of them, and $L\cap U$ is their union. Hence for $a>k$ the function $x_a\circ f$ has only countably many values on $W$. Its image is a connected subset of $\mathbb{R}$, so it is constant. So $f(W)$ is contained in one plaque, and as in the proof of (4) the map
$f\colon W\to L$ is smooth.
:::

The family of the leaves of an involutive distribution is called a *foliation* of $M$. In general the topology of a leaf is not the topology of a subspace of $M$. {prf:ref}`ex-involutive-distributions`(3) shows this for a foliation of the torus.

:::{prf:proposition} Integral curves and fibres as leaves
:label: prop-leaves-of-vector-fields-and-submersions

1. Let $X$ be a vector field on $M$ without zeros. The leaves of the distribution of rank $1$ that is spanned by $X$ are the images of the maximal integral curves of $X$.
1. Let $f\colon M\to N$ be a submersion. The kernels of the derivatives $df_p$ form an involutive distribution of rank $\dim M-\dim N$. Its leaves are the connected components of the fibres $f^{-1}(y)$ with $y\in f(M)$, and their topology is the subspace topology.
:::

:::{prf:proof}
(1) The distribution is involutive by {prf:ref}`prop-tests-for-involutive-distributions`(3). Let $L$ be a leaf, let $p\in L$, and let $c_p\colon J_p\to M$ be the maximal integral curve of $X$ that starts at $p$. By {prf:ref}`thm-leaves-of-a-distribution`(4) its image is contained in $L$, and $c_p$ is smooth as a map to $L$. The image is open in $L$, because the derivatives of $c_p\colon J_p\to L$ are isomorphisms. The
images of two maximal integral curves are equal or disjoint by {prf:ref}`thm-maximal-integral-curves`(3). So $L$ is a disjoint union of open images, and since $L$ is connected there is only one.

(2) The kernels form a smooth subbundle by {prf:ref}`thm-smooth-subbundles`(3). Composition of $f$ with the components of charts of $N$ gives first integrals, so the distribution is involutive by {prf:ref}`cor-first-integrals-of-a-distribution`(1). By {prf:ref}`thm-regular-level-sets` each nonempty fibre is an embedded submanifold, and its tangent space at $p$ is $\ker df_p$. Let $S$ be a connected component of a fibre. It is open in the fibre, so it is a connected integral manifold, and it is an open subset of a leaf $L$. The function $f$ is constant on the connected
manifold $L$, because its derivative on $L$ is $0$. So $L$ is a connected subset of the fibre, and $L=S$. The smooth structure of $L$ is that of $S$ by {prf:ref}`thm-leaves-of-a-distribution`(2).
:::

(sec-examples-of-distributions)=
## Examples

:::{prf:example} Involutive distributions and their leaves
:label: ex-involutive-distributions

1. *Surfaces in space.* On $\mathbb{R}^3$ let $\omega=dz-y\,dx-x\,dy=d(z-xy)$. The kernels of $\omega$ are spanned by $(1,0,y)$ and $(0,1,x)$, and the leaves are the surfaces $z=xy+c$ with $c\in\mathbb{R}$.
1. *Spheres.* On $\mathbb{R}^n\setminus\{0\}$ with $n\ge1$ the vectors that are orthogonal to $x$ at the point $x$ form the kernel of the derivative of $x\mapsto|x|^2$. The leaves are the components of the spheres with the centre $0$. For $n\ge2$ these are the spheres, and for $n=1$ the leaves are points.
1. *Lines on the torus.* Let $a\in\mathbb{R}$. The constant vector field $(1,a)$ on $\mathbb{R}^2$ gives a vector field on the torus $\mathbb{R}^2/\mathbb{Z}^2$. By {prf:ref}`prop-leaves-of-vector-fields-and-submersions`(1) its leaves are the images of the lines with the slope $a$. If $a$ is rational, they are circles. If $a$ is irrational, each leaf is an injective image of $\mathbb{R}$, and by {prf:ref}`ex-not-submanifolds`(3) and a translation it is not an embedded submanifold.
1. *An integrating factor.* On $\{(x,y)\in\mathbb{R}^2:y>0\}$ the one-form $\omega=y\,dx-x\,dy$ is not closed, since $d\omega=-2\,dx\wedge dy$. We have $d\bigl(\frac xy\bigr)=\frac1{y^2}\omega$, so $\frac1{y^2}$ is an integrating factor. The leaves are the rays on which $\frac xy$ is constant.
1. *A system.* Let $F_1(x,y,u)=yu$ and $F_2(x,y,u)=xu$ on $\mathbb{R}^2\times\mathbb{R}$, where $x$ and $y$ are the variables and $u$ is the value of the unknown function. The condition in {prf:ref}`thm-overdetermined-systems` is $u+y\cdot xu=u+x\cdot yu$, and it holds. On a connected open set the solutions of $\partial_xu=yu$, $\partial_yu=xu$ are the functions $u=c\,e^{xy}$ with $c\in\mathbb{R}$.
:::

:::{prf:example} Distributions that are not involutive
:label: ex-distributions-that-are-not-involutive

The first example is a distribution, and the second is a system of differential equations.

1. *A contact form.* On $\mathbb{R}^3$ let $\omega=dz-y\,dx$. The kernels are spanned by $X=(1,0,y)$ and $Y=(0,1,0)$, and $[X,Y]=(0,0,-1)$ is not in the kernel at any point. So no point belongs to an integral manifold, by {prf:ref}`prop-tests-for-involutive-distributions`(4). In terms of forms, $d\omega=dx\wedge dy$ and $\omega\wedge d\omega=dx\wedge dy\wedge dz$ has no zeros. Curves with velocities in the kernels are easy to find: if $x$ and $z$ are smooth functions of $t$ with $x'(t)\neq0$, then $y=z'/x'$ gives such a curve.
1. *A system with one solution.* Let $u$ be a solution of $\partial_xu=u$, $\partial_yu=xu$ on an open subset of $\mathbb{R}^2$. Then $\partial_y\partial_xu=\partial_yu=xu$ and $\partial_x\partial_yu=u+x\,\partial_xu=u+xu$. So $u=0$. There are solutions with the initial value $u(x_0,y_0)=0$, but with no other initial value.
:::

% history

The theorem grew out of the study of differential equations $\omega_1=\dots=\omega_m=0$ for
one-forms, which goes back to Pfaff. In 1840 Deahna considers a system of linear equations that
expresses the differentials of some variables by those of the others. He proves that it can be
integrated by the same number of finite equations with arbitrary constants if and only if the
variations of the equations vanish, and he computes these conditions (§2, pp. 343–349 of
{cite}`Deahna1840`). They are the equations in {prf:ref}`thm-overdetermined-systems`(1)(b). In
1866 Clebsch studies systems $X_1f=\dots=X_kf=0$. He calls a system complete if all brackets of
the $X_i$ are linear combinations of the $X_i$. He shows that linear combinations of the equations
of a complete system form again a complete system, and that one can choose them in such a way that
all brackets are zero, which is a case that Jacobi had treated (§§1–3, pp. 257–262 of
{cite}`Clebsch1866`).

Samelson describes the further history. He is not certain that Clebsch succeeded in the reduction
of the general case to that of Jacobi (p. 525 of {cite}`Samelson2001`). In his long paper of 1877
Frobenius reviewed the earlier work and gave his own proof, with the bilinear form that is now
called the exterior derivative of a one-form. He noted that Deahna had proved the theorem already
in 1840, and Samelson concludes that the theorem is Deahna's (pp. 524–525 of
{cite}`Samelson2001`). The paper of Frobenius was not available for this page. Élie Cartan gives
the theorem of Frobenius in his book of 1922, with the conditions in
{prf:ref}`thm-frobenius-for-one-forms`(b) and (d) and with a proof by induction on the number of
variables (nos. 101 and 102, pp. 99–100 of {cite}`Cartan1922`).

Lie and Engel prove for analytic coefficients that a complete system of $q$ linear equations
$X_1f=\dots=X_qf=0$ in $n$ variables has $n-q$ independent solutions (Chapter 5, §24, Theorem 12
of {cite}`LieEngel1888`). Chevalley calls a field of planes a distribution and gives the theorem
its geometric form with integral manifolds. He also constructs the maximal integral manifolds and
shows that they have a countable base (Chapter III, §§ VI–IX, pp. 86–96 of {cite}`Chevalley1946`).
The proof on this page reduces the theorem to commuting vector fields, as Clebsch does, and
follows the books of Spivak (Chapter 6, Theorem 5 of {cite}`Spivak1999`) and Lee (Theorem 19.12 of
{cite}`Lee2013`). Kolář, Michor, and Slovák treat distributions whose dimension may vary, for
which the condition on brackets is not sufficient (3.18–3.25, pp. 24–29 of
{cite}`KolarMichorSlovak1993`).

Spivak states the theorem on systems of differential equations for one initial value and leaves
the necessity of the condition to the reader (Chapter 6, Theorem 1, p. 187 of {cite}`Spivak1999`).
Lee has the existence of solutions as an exercise (Proposition 19.29, pp. 512–513 of
{cite}`Lee2013`). {prf:ref}`ex-distributions-that-are-not-involutive`(2), which was computed for
this page, shows that solutions with all initial values near the given one are needed for it.

% formalisation-note

Mathlib has no distributions of planes at this commit. The theory is formalised in Tau Ceti by the Tau Ceti contributors. Involutive distributions are in `TauCeti/Geometry/Manifold/Distribution.lean`, and the folder `Distribution` next to this file contains flat charts in `FlatChart.lean`, the condition for one-forms in `Annihilator.lean`, the algebra of the first integrals in `BasicFunctions.lean`, and integral manifolds and leaves in the subfolder `IntegralManifold`. Systems of differential equations are treated in `TauCeti/Analysis/ODE/Frobenius.lean`. Foliations are in the folder `TauCeti/Geometry/Manifold/Foliation`, where `Flow.lean` shows that the flow of a tangent vector field moves points within the leaves. Integrating factors, the functions $H$ in {prf:ref}`cor-first-integrals-of-a-distribution`(2), and the description of the leaves of submersions were not found in the two libraries.
