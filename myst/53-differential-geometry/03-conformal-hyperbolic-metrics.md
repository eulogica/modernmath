---
description: "The Laplace–Beltrami operator, the curvature of conformal metrics on a surface, and the unique hyperbolic metric in a conformal class of negative total curvature."
---

(sec-conformal-hyperbolic-metrics)=
# Hyperbolic metrics on closed surfaces

Two Riemannian metrics on a surface are conformal to each other if one is a positive function times the other. They measure the same angles, but their curvatures may differ. This page shows when a metric $g$ on a compact surface is conformal to a metric of constant curvature $-1$. This is the case if and only if the integral of the Gauss curvature of $g$ is negative, and then the metric of curvature $-1$ is unique ({prf:ref}`thm-hyperbolic-metric-conformal-class`). The proof solves the equation $\Delta u=K+e^{2u}$, where $\Delta$ is the Laplace–Beltrami operator and $K$ is the Gauss curvature of $g$.

For example, the torus $\mathbb{R}^2/\mathbb{Z}^2$ with the Euclidean metric has the curvature $0$. So no metric that is conformal to it has the constant curvature $-1$.

This page contains:

- {prf:ref}`def-laplace-beltrami`: gradient, divergence, and the Laplace–Beltrami operator;
- {prf:ref}`prop-laplace-beltrami-properties`: formulas in a chart and the sign at a maximum;
- {prf:ref}`prop-green-formula-manifold`: Green's formula;
- {prf:ref}`ex-laplacian-hyperbolic-space`: the Laplace–Beltrami operator of hyperbolic space;
- {prf:ref}`prop-conformal-change-surface`: the curvature of conformal metrics on a surface;
- {prf:ref}`lem-poisson-equation-manifold`: a linear equation on a compact manifold;
- {prf:ref}`lem-semilinear-comparison`: comparison of solutions;
- {prf:ref}`thm-curvature-equation`: the curvature equation;
- {prf:ref}`thm-hyperbolic-metric-conformal-class`: hyperbolic metrics in a conformal class;
- {prf:ref}`cor-total-curvature-genus`: total curvature and genus;
- {prf:ref}`cor-riemann-surface-uniformisation`: compact Riemann surfaces as quotients of the upper half-plane;
- {prf:ref}`ex-conformal-hyperbolic-metrics`: flat tori and metrics of constant negative curvature.

Throughout, $(M,g)$ is a connected Riemannian manifold of dimension $n\ge1$, and *smooth* means infinitely differentiable. Functions are real-valued. Integrals over $M$ are taken with respect to the Riemannian volume ({prf:ref}`prop-riemannian-manifold-volume`). In a chart we write $g_{ij}$ for the coefficients of the metric, $(g^{ij})$ for the inverse matrix, and $G=\det(g_{ij})$. The components of a vector field $X$ are $X_1,\dots,X_n$, and $\partial_1,\dots,\partial_n$ are the partial derivatives. As on [](#sec-riemannian-manifolds), functions on the domain of a chart are also regarded as functions on its image. For a vector field $X$ we write $\partial_Xf$ for the function $Xf$ of {prf:ref}`def-vector-field-manifold`, and $[X,Y]$ is the Lie bracket ({prf:ref}`def-lie-bracket-vector-fields`). A *surface* is a manifold of dimension two.

## The Laplace–Beltrami operator

:::{prf:definition} Gradient, divergence, and the Laplace–Beltrami operator
:label: def-laplace-beltrami

Let $f$ be a smooth function on $M$, and let $X$ be a vector field on $M$. The *gradient* $\nabla f$ is the vector field with
$$
g(\nabla f,v)=Df(p)v\qquad(p\in M,\ v\in T_pM).
$$
The *divergence* $\operatorname{div}X$ is the function whose value at $p$ is the trace of the linear map $v\mapsto\nabla_vX$ of $T_pM$, where $\nabla$ is the Levi-Civita connection. The *Laplace–Beltrami operator* assigns to $f$ the function
$$
\Delta f=\operatorname{div}(\nabla f).
$$
The gradient is also defined if $f$ is continuously differentiable, the divergence if $X$ is continuously differentiable, and $\Delta f$ if $f$ is twice continuously differentiable.
:::

The operator $-\Delta$ is also called the Laplace–Beltrami operator.

:::{prf:proposition} Formulas for the Laplace–Beltrami operator
:label: prop-laplace-beltrami-properties

Let $f$ be a twice continuously differentiable function on $M$, and let $X$ be a continuously differentiable vector field.

1. In a chart
   $$
   \operatorname{div}X=\frac1{\sqrt G}\sum_{i=1}^n\partial_i\bigl(\sqrt G\,X_i\bigr),\qquad
   \Delta f=\frac1{\sqrt G}\sum_{i,j=1}^n\partial_i\bigl(\sqrt G\,g^{ij}\,\partial_jf\bigr).
   $$
1. We have $\operatorname{div}(fX)=f\operatorname{div}X+g(\nabla f,X)$. Here it is enough that $f$ is continuously differentiable.
1. If $\pi\colon N\to M$ is a local isometry, then $\Delta(f\circ\pi)=(\Delta f)\circ\pi$.
1. If $f$ has a local maximum at $p$, then $\nabla f(p)=0$ and $\Delta f(p)\le0$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-levi-civita-connection` the trace of $v\mapsto\nabla_vX$ is $\sum_i\partial_iX_i+\sum_{i,j}\Gamma^i_{ij}X_j$. In the sum $\sum_i\Gamma^i_{ij}=\frac12\sum_{i,l}g^{il}(\partial_ig_{jl}+\partial_jg_{il}-\partial_lg_{ij})$ the first and the third terms cancel, because $(g^{il})$ is symmetric. So
$$
\sum_i\Gamma^i_{ij}=\frac12\sum_{i,l}g^{il}\,\partial_jg_{il}=\frac{\partial_jG}{2G}=\frac{\partial_j\sqrt G}{\sqrt G}
$$
by the formula for the derivative of a determinant. This gives the first formula. The components of $\nabla f$ are $\sum_jg^{ij}\partial_jf$, and the second formula follows.

(2) This follows from the first formula in (1) and from $g(\nabla f,X)=\sum_iX_i\,\partial_if$.

(3) Near each point $\pi$ is a Riemannian isometry onto an open subset of $M$. So a chart of $M$ gives a chart of $N$ with the same coefficients of the metric, and the assertion follows from (1).

(4) In a chart $\Delta f=\sum_{i,j}g^{ij}\partial_i\partial_jf+\sum_jb_j\partial_jf$ with smooth functions $b_j$. The derivatives $\partial_jf$ vanish at $p$, and the first sum is at most $0$ at $p$ by {prf:ref}`lem-second-derivatives-maximum`, because the matrix $(g^{ij})$ is positive definite.
:::

:::{prf:proposition} Green's formula
:label: prop-green-formula-manifold

Let $X$ be a continuously differentiable vector field on $M$, let $f$ be a continuously differentiable function, and let $h$ be a twice continuously differentiable function.

1. If $X$ is zero outside a compact set, then $\int_M\operatorname{div}X\,d\!\operatorname{vol}=0$.
1. If $f$ or $h$ is zero outside a compact set, then
   $$
   \int_Mf\,\Delta h\,d\!\operatorname{vol}=-\int_Mg(\nabla f,\nabla h)\,d\!\operatorname{vol}.
   $$
1. If $M$ is compact, then $\int_M\Delta h\,d\!\operatorname{vol}=0$.
:::

:::{prf:proof}
(1) Suppose first that $X$ is zero outside a compact subset of the domain of a chart $\varphi\colon W\to U$. By {prf:ref}`prop-laplace-beltrami-properties`(1) and {prf:ref}`def-riemannian-volume` the integral is $\int_U\sum_i\partial_i(\sqrt G\,X_i)\,dx$. It is zero, because the functions $\sqrt G\,X_i$ have compact support in $U$. In general let $X$ be zero outside the compact set $C$. For each $p\in C$ there is a smooth function $\psi_p\ge0$ on $M$ with $\psi_p(p)>0$ that is zero outside a compact subset of the domain of a chart. Finitely many of these functions, say $\psi_1,\dots,\psi_m$, have a positive sum on $C$. So $X$ is the sum of the vector fields $\frac{\psi_i}{\psi_1+\dots+\psi_m}X$, which are defined as zero outside $C$. To each of them the first case applies.

(2) By {prf:ref}`prop-laplace-beltrami-properties`(2) $\operatorname{div}(f\nabla h)=f\,\Delta h+g(\nabla f,\nabla h)$. Now (1) applies to $f\nabla h$.

(3) This is (2) for the constant function $f=1$.
:::

:::{prf:example} The Laplace–Beltrami operator of hyperbolic space
:label: ex-laplacian-hyperbolic-space

Let $n\ge2$. In the upper half-space $\mathbb{H}^n$ with the points $(x,t)$ the hyperbolic metric has the coefficients $g_{ij}=t^{-2}\delta_{ij}$. So $\sqrt G=t^{-n}$ and $g^{ij}=t^2\delta_{ij}$. Let $\Delta_0$ be the sum of the second partial derivatives. {prf:ref}`prop-laplace-beltrami-properties`(1) gives
$$
\Delta f=t^n\sum_{i=1}^n\partial_i\bigl(t^{2-n}\,\partial_if\bigr)=t^2\,\Delta_0f-(n-2)\,t\,\partial_tf .
$$
For $\beta\in\mathbb{R}$ we obtain
$$
\Delta(t^\beta)=\beta(\beta+1-n)\,t^\beta .
$$
So the functions $t^\beta$ are eigenfunctions of $\Delta$. In the upper half-plane, where $n=2$, the operator is $\Delta f=t^2\Delta_0f$, and $\Delta(\log t)=-1$.
:::

## Conformal metrics on a surface

A Riemannian metric $\tilde g$ on $M$ is *conformal* to $g$ if there is a smooth function $u$ on $M$ with $\tilde g=e^{2u}g$. This is an equivalence relation, and its classes are the *conformal classes* of metrics on $M$.

:::{prf:proposition} Conformal change of the metric on a surface
:label: prop-conformal-change-surface

Let $M$ be a surface with the Gauss curvature $K$, let $u$ be a smooth function on $M$, and let $\tilde g=e^{2u}g$. We write $\tilde K$, $\tilde\Delta$, and $\widetilde{\operatorname{vol}}$ for the Gauss curvature, the Laplace–Beltrami operator, and the area of $\tilde g$.

1. We have $\tilde\Delta f=e^{-2u}\Delta f$ for all smooth functions $f$, and $\widetilde{\operatorname{vol}}(E)=\int_Ee^{2u}\,d\!\operatorname{vol}$ for all Borel sets $E\subseteq M$.
1. We have
   $$
   \tilde K=e^{-2u}(K-\Delta u).
   $$
1. If $M$ is compact, then $\int_M\tilde K\,d\widetilde{\operatorname{vol}}=\int_MK\,d\!\operatorname{vol}$.
:::

:::{prf:proof}
(1) In a chart the metric $\tilde g$ has the coefficients $e^{2u}g_{ij}$. Their determinant is $e^{4u}G$, and the inverse matrix is $(e^{-2u}g^{ij})$. Now both assertions follow from {prf:ref}`prop-laplace-beltrami-properties`(1) and {prf:ref}`def-riemannian-volume`.

(2) The assertion is local. Let $e_1$ and $e_2$ be vector fields on an open subset of $M$ that form an orthonormal basis for $g$ at every point. They are obtained from the vector fields of a chart by the Gram–Schmidt process. Since $g(e_i,e_j)$ is constant, the compatibility of $\nabla$ with $g$ shows that there is a function $\omega$ of the vector fields, linear at every point, such that for all vector fields $X$
$$
\nabla_Xe_1=\omega(X)e_2,\qquad\nabla_Xe_2=-\omega(X)e_1.
$$
Let $d\omega(X,Y)=\partial_X(\omega(Y))-\partial_Y(\omega(X))-\omega([X,Y])$. The definition of the curvature tensor yields $R(X,Y)e_2=-d\omega(X,Y)e_1$. So

$$
K=g(R(e_1,e_2)e_2,e_1)=-d\omega(e_1,e_2).
$$ (eq-curvature-connection-form)

The Levi-Civita connection of $\tilde g$ is
$$
\tilde\nabla_XY=\nabla_XY+(\partial_Xu)Y+(\partial_Yu)X-g(X,Y)\nabla u .
$$
Indeed, the right-hand side is a connection. It is torsion-free, and a short computation shows that it is compatible with $\tilde g$. The vector fields $\tilde e_i=e^{-u}e_i$ form orthonormal bases for $\tilde g$. We write $X=X_1e_1+X_2e_2$ and $\nabla u=u_1e_1+u_2e_2$, so that $u_i=\partial_{e_i}u$. Then
$$
\tilde\nabla_X\tilde e_1=e^{-u}\bigl(\omega(X)e_2+u_1X-X_1\nabla u\bigr)=\bigl(\omega(X)+\alpha(X)\bigr)\tilde e_2,
$$
where $\alpha(X)=u_1X_2-u_2X_1$. So the function that belongs to $\tilde g$ and its basis is $\tilde\omega=\omega+\alpha$. Since $[e_1,e_2]=\nabla_{e_1}e_2-\nabla_{e_2}e_1=-\omega(e_1)e_1-\omega(e_2)e_2$, we have
$$
d\alpha(e_1,e_2)=\partial_{e_1}u_1+\partial_{e_2}u_2-u_2\,\omega(e_1)+u_1\,\omega(e_2).
$$
This is the trace of $v\mapsto\nabla_v(u_1e_1+u_2e_2)$, that is, $\Delta u$. By {eq}`eq-curvature-connection-form` for $\tilde g$
$$
\tilde K=-d\tilde\omega(\tilde e_1,\tilde e_2)=-e^{-2u}\bigl(d\omega(e_1,e_2)+d\alpha(e_1,e_2)\bigr)=e^{-2u}(K-\Delta u).
$$

(3) By (1) and (2) the left-hand side is $\int_M(K-\Delta u)\,d\!\operatorname{vol}$. The integral of $\Delta u$ is zero by {prf:ref}`prop-green-formula-manifold`(3).
:::

For example, the hyperbolic metric of the upper half-plane is $e^{2u}g$, where $g$ is the Euclidean metric and $u=-\log t$. Here $\Delta u=t^{-2}$, so its curvature is $t^2(0-t^{-2})=-1$. For a compact surface the number $\int_MK\,d\!\operatorname{vol}$ is called the *total curvature*. By (3) it depends only on the conformal class of the metric.

## The curvature equation

By {prf:ref}`prop-conformal-change-surface`(2) the metric $e^{2u}g$ on a surface has the constant curvature $-1$ if and only if
$$
-\Delta u+K+e^{2u}=0 .
$$
We solve this equation on compact manifolds of arbitrary dimension, first with a linear term in the place of the exponential function.

:::{prf:lemma} A linear equation on a compact manifold
:label: lem-poisson-equation-manifold

Let $M$ be compact, and let $f$ be a smooth function on $M$.

1. For every number $\lambda>0$ there is exactly one smooth function $u$ on $M$ with $-\Delta u+\lambda u=f$.
1. There is a smooth function $u$ on $M$ with $-\Delta u=f$ if and only if $\int_Mf\,d\!\operatorname{vol}=0$. The other solutions are then the functions $u+c$ with $c\in\mathbb{R}$.
:::

:::{prf:proof}
*A Hilbert space.* Let $V$ be the completion of the space $C^\infty(M)$ of the smooth functions with respect to the inner product
$$
\langle u,v\rangle=\int_M\bigl(uv+g(\nabla u,\nabla v)\bigr)\,d\!\operatorname{vol},
$$
let $J\colon V\to L^2(M)$ be the continuous extension of the inclusion of $C^\infty(M)$, and let $D$ be the continuous extension of the bilinear form $\int_Mg(\nabla u,\nabla v)\,d\!\operatorname{vol}$ to $V$. Then $\|v\|^2=D(v,v)+\|Jv\|^2$ for $v\in V$.

Let $\varphi\colon W\to U$ be a chart, and let $B$ be an open ball whose closure is contained in $U$. The matrix $A=(\sqrt G\,g^{ij})$ is smooth and uniformly positive definite on $B$. For $u\in C^\infty(M)$ the function $u\circ\varphi^{-1}$ belongs to $H^1(B)$, and its norm is at most $C\|u\|$ with a constant $C$ that does not depend on $u$. By continuity $Ju\circ\varphi^{-1}$ belongs to $H^1(B)$ for every $u\in V$. If $v\in C^\infty(M)$ is zero outside a compact subset of $\varphi^{-1}(B)$, then

$$
D(u,v)=\int_BA\,\nabla(Ju\circ\varphi^{-1})\cdot\nabla(v\circ\varphi^{-1})\,dx .
$$ (eq-dirichlet-form-chart)

*The operator $J$ is compact.* Since $M$ is compact, there are finitely many charts $\varphi_i$ with balls $B_i$ as above, and smooth functions $\chi_i$ on $M$ with $\sum_i\chi_i=1$ such that $\chi_i$ is zero outside a compact subset of $\varphi_i^{-1}(B_i)$. Let $(v_k)$ be a bounded sequence in $V$. We may suppose that $v_k\in C^\infty(M)$, since $C^\infty(M)$ is dense. The functions $(\chi_iv_k)\circ\varphi_i^{-1}$ form a bounded sequence in $H^1_0(B_i)$ for every $i$. By {prf:ref}`thm-rellich-kondrachov` there is a subsequence for which they converge in $L^2(B_i)$ for all $i$. So the functions $v_k=\sum_i\chi_iv_k$ of this subsequence converge in $L^2(M)$.

*Regularity.* Let $\lambda\ge0$, and let $u\in V$ satisfy

$$
D(u,v)+\lambda\int_MJu\,v\,d\!\operatorname{vol}=\int_Mfv\,d\!\operatorname{vol}\qquad\text{for all }v\in C^\infty(M).
$$ (eq-weak-form-manifold)

We show that $u$ is the element of $V$ that belongs to a smooth function $w$ with $-\Delta w+\lambda w=f$. In a ball $B$ as above, {eq}`eq-dirichlet-form-chart` and {eq}`eq-weak-form-manifold` say that $Ju\circ\varphi^{-1}$ is a weak solution of the equation $-\operatorname{div}(A\nabla w)+\lambda\sqrt G\,w=\sqrt G\,(f\circ\varphi^{-1})$. By {prf:ref}`cor-smooth-weak-solutions` it is equal almost everywhere to a smooth function, and this function satisfies the equation at every point. We divide by $\sqrt G$ and use {prf:ref}`prop-laplace-beltrami-properties`(1). So $Ju$ is equal almost everywhere to a smooth function $w$ on $M$ with $-\Delta w+\lambda w=f$. By Green's formula $w$ satisfies {eq}`eq-weak-form-manifold` as well. The element $z=u-w$ of $V$ satisfies $Jz=0$, and therefore $D(z,v)=0$ for all $v\in C^\infty(M)$. Since $C^\infty(M)$ is dense in $V$, we obtain $\|z\|^2=D(z,z)+\|Jz\|^2=0$.

(1) The bilinear form $D(u,v)+\lambda\int_MJu\,Jv\,d\!\operatorname{vol}$ on $V$ is bounded, and its value for $u=v$ is at least $\min(1,\lambda)\|v\|^2$. By {prf:ref}`thm-lax-milgram` there is $u\in V$ with {eq}`eq-weak-form-manifold`, and it belongs to a smooth solution. The difference $z$ of two smooth solutions satisfies $-\Delta z+\lambda z=0$. By Green's formula $\int_M(g(\nabla z,\nabla z)+\lambda z^2)\,d\!\operatorname{vol}=0$, so $z=0$.

(2) We apply {prf:ref}`thm-form-fredholm-alternative` to the symmetric form $D$, for which $D(v,v)=\|v\|^2-\|Jv\|^2$. Let $u\in V$ with $D(u,v)=0$ for all $v\in V$. We have shown that $u$ is a smooth function with $\Delta u=0$. By Green's formula $\nabla u=0$. So $u$ is constant, because $M$ is connected. Conversely, the constant functions have this property. Hence there is $u\in V$ with {eq}`eq-weak-form-manifold` for $\lambda=0$ if and only if $\int_Mf\,d\!\operatorname{vol}=0$, and the other solutions are the functions $u+c$. By Green's formula every smooth solution of $-\Delta u=f$ satisfies {eq}`eq-weak-form-manifold`.
:::

:::{prf:lemma} Comparison of solutions
:label: lem-semilinear-comparison

Let $M$ be compact. Let $F\colon M\times\mathbb{R}\to\mathbb{R}$ be a function such that $s\mapsto F(p,s)$ is strictly increasing for every $p\in M$. Let $u$ and $w$ be twice continuously differentiable functions on $M$ with
$$
-\Delta u(p)+F(p,u(p))\le0\le-\Delta w(p)+F(p,w(p))\qquad(p\in M).
$$
Then $u\le w$ on $M$. In particular, the equation $-\Delta u+F(p,u)=0$ has at most one twice continuously differentiable solution on $M$.
:::

:::{prf:proof}
Let $p$ be a point at which $u-w$ attains its maximum. By {prf:ref}`prop-laplace-beltrami-properties`(4) $\Delta u(p)\le\Delta w(p)$. So
$$
F(p,u(p))\le\Delta u(p)\le\Delta w(p)\le F(p,w(p)).
$$
Since $F(p,\cdot)$ is strictly increasing, $u(p)\le w(p)$. Hence the maximum of $u-w$ is at most $0$. The last assertion follows by exchanging two solutions.
:::

:::{prf:theorem} The curvature equation
:label: thm-curvature-equation

Let $M$ be compact, and let $\kappa$ be a smooth function on $M$. The equation
$$
-\Delta u+\kappa+e^{2u}=0
$$
has a smooth solution $u$ on $M$ if and only if $\int_M\kappa\,d\!\operatorname{vol}<0$. In this case there is exactly one twice continuously differentiable solution.
:::

:::{prf:proof}
If $u$ is a solution, then $\int_M\kappa\,d\!\operatorname{vol}=-\int_Me^{2u}\,d\!\operatorname{vol}<0$ by {prf:ref}`prop-green-formula-manifold`(3). The uniqueness is {prf:ref}`lem-semilinear-comparison` for $F(p,s)=\kappa(p)+e^{2s}$.

Let $\int_M\kappa\,d\!\operatorname{vol}<0$, and let $-c$ be the mean value of $\kappa$ on $M$, so that $c>0$. The integral of $\kappa+c$ is zero. By {prf:ref}`lem-poisson-equation-manifold`(2) there is a smooth function $v$ with $\Delta v=\kappa+c$. Let $h=e^{2v}$. The function $u=v+w$ is a solution if and only if

$$
-\Delta w+he^{2w}-c=0 .
$$ (eq-curvature-equation-reduced)

We choose real numbers $a\le b$ with $he^{2a}\le c\le he^{2b}$ on $M$. This is possible because $h$ is positive and $M$ is compact. Let $\lambda=2e^{2b}\max h$ and
$$
F(p,s)=\lambda s-h(p)e^{2s}+c .
$$
For $s\le b$ the derivative $\lambda-2h(p)e^{2s}$ is not negative. So $s\mapsto F(p,s)$ is nondecreasing on $(-\infty,b]$. Let $w_0=b$, and let $w_{k+1}$ be the smooth function with
$$
-\Delta w_{k+1}+\lambda w_{k+1}=F(p,w_k),
$$
which exists by {prf:ref}`lem-poisson-equation-manifold`(1).

*Monotonicity.* We show that $a\le w_{k+1}\le w_k\le b$ for all $k\ge0$. By {prf:ref}`lem-semilinear-comparison` for the function $(p,s)\mapsto\lambda s$, a function $z$ with $-\Delta z+\lambda z\le0$ satisfies $z\le0$. For $z=w_1-w_0$ we have $-\Delta z+\lambda z=F(p,b)-\lambda b=c-he^{2b}\le0$. So $w_1\le w_0$. If $w_k\le w_{k-1}\le b$, then for $z=w_{k+1}-w_k$ we have $-\Delta z+\lambda z=F(p,w_k)-F(p,w_{k-1})\le0$. So $w_{k+1}\le w_k$. If $a\le w_k\le b$, then for $z=a-w_{k+1}$ we have $-\Delta z+\lambda z=\lambda a-F(p,w_k)\le\lambda a-F(p,a)=he^{2a}-c\le0$. So $a\le w_{k+1}$. Hence the sequence $(w_k)$ converges at every point to a function $w$ with $a\le w\le b$.

*Convergence of the derivatives.* In a chart let $B$, $B'$, and $B''$ be balls with the same centre and with decreasing radii such that the closure of $B$ is contained in the image of the chart. The functions $w_{k+1}$ satisfy the elliptic equation
$$
-\sum_{i,j}\partial_i\bigl(\sqrt G\,g^{ij}\,\partial_jw_{k+1}\bigr)+\lambda\sqrt G\,w_{k+1}=\sqrt G\,F(p,w_k)
$$
on $B$. The functions $w_{k+1}$ and the right-hand sides are bounded on $B$ by a number that does not depend on $k$. By {prf:ref}`thm-interior-gradient-holder` the gradients of the functions $w_k$ with $k\ge1$ are bounded on $B'$ by a number that does not depend on $k$. So for $k\ge1$ the functions $F(p,w_k)$ are bounded in $C^{0,1/2}(\overline{B'})$. We write the equation as $-\sum_{i,j}g^{ij}\partial_i\partial_jw_{k+1}+\dots=F(p,w_k)$. By {prf:ref}`thm-interior-schauder` the functions $w_k$ with $k\ge2$ are bounded in $C^{2,1/2}(\overline{B''})$. By {prf:ref}`thm-holder-compact-inclusion` every subsequence has a subsequence that converges on $B''$ together with its derivatives of the orders $1$ and $2$, uniformly. The limit is always $w$. So $w$ is twice continuously differentiable, its second derivatives are Hölder with the exponent $\frac12$ on $B''$, and $-\Delta w+\lambda w=F(p,w)$. This is {eq}`eq-curvature-equation-reduced`.

*Smoothness.* In a chart $w$ belongs to $C^{2,1/2}$ on a neighbourhood of every point. If $w$ belongs to $C^{k,1/2}$ there, so does $F(p,w)$, and $w$ belongs to $C^{k+2,1/2}$ by {prf:ref}`thm-schauder-higher-regularity`. By induction $w$ is smooth, and so is $u=v+w$.
:::

## Hyperbolic metrics

:::{prf:theorem} Hyperbolic metrics in a conformal class
:label: thm-hyperbolic-metric-conformal-class

Let $M$ be a compact surface with the Riemannian metric $g$ and the Gauss curvature $K$.

1. There is a hyperbolic metric that is conformal to $g$ if and only if $\int_MK\,d\!\operatorname{vol}<0$. In this case there is exactly one.
1. The area of $M$ with this hyperbolic metric is $-\int_MK\,d\!\operatorname{vol}$.

In particular, a compact surface has a hyperbolic metric if and only if it has a Riemannian metric with negative total curvature.
:::

:::{prf:proof}
Since $M$ is compact, it is complete with every Riemannian metric ({prf:ref}`prop-compact-homogeneous-complete`). So the metric $e^{2u}g$ is hyperbolic if and only if its Gauss curvature is $-1$. By {prf:ref}`prop-conformal-change-surface`(2) this means that $-\Delta u+K+e^{2u}=0$. Now (1) follows from {prf:ref}`thm-curvature-equation`. The total curvature of $e^{2u}g$ is the negative of its area, and it is equal to the total curvature of $g$ by {prf:ref}`prop-conformal-change-surface`(3). This proves (2). The total curvature of a hyperbolic metric is negative, so the last assertion follows from (1).
:::

:::{prf:corollary} Total curvature and genus
:label: cor-total-curvature-genus

Let $M$ be a compact orientable surface with a Riemannian metric $g$ of negative total curvature. There are a torsion-free Fuchsian group $\Gamma$ and a diffeomorphism from $\Gamma\backslash\mathbb{H}$ onto $M$ that maps the hyperbolic metric to a metric that is conformal to $g$. The genus $\gamma$ of $\Gamma\backslash\mathbb{H}$ is at least $2$, and
$$
\int_MK\,d\!\operatorname{vol}=-4\pi(\gamma-1).
$$
:::

:::{prf:proof}
Let $e^{2u}g$ be the hyperbolic metric of {prf:ref}`thm-hyperbolic-metric-conformal-class`. By {prf:ref}`prop-orientable-hyperbolic-manifolds`(2) $M$ with this metric is isometric to $\Gamma\backslash\mathbb{H}$ for a torsion-free Fuchsian group $\Gamma$. By {prf:ref}`thm-hyperbolic-surfaces-genus` $\gamma\ge2$, and the area is $4\pi(\gamma-1)$. It is also $-\int_MK\,d\!\operatorname{vol}$.
:::

A Riemann surface $S$ is a smooth manifold of dimension two, because the transition maps between its holomorphic charts are smooth. A Riemannian metric on $S$ is a *conformal metric* if in every holomorphic chart $z$ it has the form $\varrho(z)^2\,v\cdot w$ with a positive function $\varrho$. If $S$ is compact, such metrics exist: we add the Euclidean metrics of finitely many holomorphic charts, multiplied by suitable smooth functions with nonnegative values.

:::{prf:corollary} Compact Riemann surfaces with negative total curvature
:label: cor-riemann-surface-uniformisation

Let $S$ be a compact Riemann surface that has a conformal metric with negative total curvature. There is a torsion-free Fuchsian group $\Gamma$ such that $S$ is biholomorphic to $\Gamma\backslash\mathbb{H}$.
:::

:::{prf:proof}
By {prf:ref}`thm-hyperbolic-metric-conformal-class` $S$ has a hyperbolic metric that is conformal to the given metric, so it is also a conformal metric of the Riemann surface. By {prf:ref}`thm-hyperbolic-developing-map` there is a local isometry $\pi\colon\mathbb{H}\to S$. In holomorphic charts both metrics are multiples of the Euclidean metric. So the derivative of $\pi$ is a multiple of a linear isometry at every point, and it is either complex linear or complex antilinear. The sign of its determinant is constant, since $\mathbb{H}$ is connected. If the derivative is antilinear at all points, we replace $\pi$ by the local isometry $z\mapsto\pi(-\bar z)$. So we may suppose that $\pi$ is holomorphic.

Let $\Gamma$ be the group of the deck transformations of $\pi$. By {prf:ref}`thm-hyperbolic-manifold-quotient`(2) it is a discrete group of isometries that acts freely, and $\pi$ induces a homeomorphism $f$ from $\Gamma\backslash\mathbb{H}$ onto $S$. Let $\gamma\in\Gamma$. Since $\pi\circ\gamma=\pi$ and $\pi$ is locally biholomorphic, $\gamma$ is holomorphic. So $\Gamma\subseteq\operatorname{PSL}_2(\mathbb{R})$ by {prf:ref}`thm-isometry-group-hyperbolic-plane`(2). It is a Fuchsian group, and it is torsion-free by {prf:ref}`prop-hyperbolic-torsion-free`(2). By {prf:ref}`thm-fuchsian-quotient-riemann-surface`(3) $f$ is holomorphic. Since $f$ is bijective, it is biholomorphic.
:::

:::{prf:example} Flat tori and metrics of constant negative curvature
:label: ex-conformal-hyperbolic-metrics

1. The Euclidean metric of $\mathbb{R}^2$ defines a metric on the torus $\mathbb{R}^2/\mathbb{Z}^2$ with the curvature $0$. So the total curvature of every conformal metric $e^{2u}g$ is $0$. In particular, the curvature of such a metric takes the value $0$, and it is not constant unless $u$ is constant. For if the curvature is constant, it is $0$, so $\Delta u=0$, and $u$ is constant by {prf:ref}`lem-poisson-equation-manifold`(2).
1. Let $M$ be a compact surface with constant curvature $-c^2$, where $c>0$. The solution of the curvature equation is the constant $u=\log c$, and the hyperbolic metric is $c^2g$. Its area is $c^2\operatorname{vol}(M)$.
:::

% history

Picard solved the equation $\Delta u=ke^u$ with a constant $k>0$ on a closed Riemann surface in 1893, for solutions with given logarithmic singularities, by the alternating method of Schwarz (pp. 273–275 of {cite}`Picard1893`). Poincaré wanted to avoid this method (Section I, pp. 138–139 of {cite}`Poincare1898`), and in 1898 studied the equation $\Delta u=\theta e^u-\varphi$ on Riemann surfaces, in order to prove that they can be represented by Fuchsian functions. He proved the uniqueness of the solution by a comparison at the maximum and the minimum of the difference of two solutions (Section V of {cite}`Poincare1898`). He made the existence of the solution plausible by the minimum of an integral (Section IX of {cite}`Poincare1898`), and then proved it rigorously with power series in a parameter (Section X of {cite}`Poincare1898`). Mazzeo and Taylor treat the equation on compact and on noncompact Riemann surfaces, and deduce the uniformisation theorem from it. For compact surfaces of negative Euler characteristic they credit the solution to Melvyn Berger, and describe it as the minimum of an integral on a set of functions in $H^1(M)$ (Section 8 of {cite}`MazzeoTaylor2002`). The behaviour of the curvature under a conformal change of the metric is in the book of Petersen, for all dimensions (Exercise 4.7.14 of {cite}`Petersen2016`). Martelli derives the area of a hyperbolic surface from its Euler characteristic (Proposition 6.2.13 of {cite}`Martelli2022`). The proof of {prf:ref}`thm-curvature-equation` on this page uses a monotone sequence of solutions of linear equations instead.

% formalisation-note

Tau Ceti (the Tau Ceti contributors) proves the existence and the uniqueness of the hyperbolic metric in a conformal class of a closed surface, in the file `Hyperbolic/ClosedSurface.lean` of the folder `TauCeti/Geometry/Manifold/Riemannian`. The proof there minimises an integral on the Sobolev space $H^1(M)$. The Laplace–Beltrami operator is treated in the file `Laplacian.lean`, Green's formula in the folder `DivergenceTheorem`, and the comparison of solutions in the file `MaximumPrinciple.lean`.
