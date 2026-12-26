---
description: "Riemannian metrics on open sets of Euclidean space: the Riemannian distance, isometries, the Levi-Civita connection, the curvature tensor, sectional and Ricci curvature, and the volume."
---

(sec-riemannian-metrics-open-sets)=
# Riemannian metrics on open subsets of Euclidean space

A Riemannian metric on an open set $U\subseteq\mathbb{R}^n$ gives an inner product at each point of $U$, in a
smooth way ({prf:ref}`def-riemannian-metric-open-set`). It measures the velocities of curves, and so the lengths of curves, distances,
and volumes; and it has a curvature, which measures how far it is from the metric of Euclidean space.

For example, on the half-plane $\{(x,y)\in\mathbb{R}^2:y>0\}$ let the inner product at $(x,y)$ be the usual one divided by $y^2$. The
length of a curve $(x(t),y(t))$ is then $\int\sqrt{x'(t)^2+y'(t)^2}\,/\,y(t)\,dt$. This is the metric of the
hyperbolic plane, and its curvature is $-1$ at every point ({prf:ref}`thm-hyperbolic-space-curvature`).

This page contains:

- {prf:ref}`def-riemannian-metric-open-set`: Riemannian metrics and conformal metrics;
- {prf:ref}`def-riemannian-distance`: the length of a curve and the distance of two points;
- {prf:ref}`thm-riemannian-distance`: this distance is a distance, and it gives the topology of $U$;
- {prf:ref}`def-riemannian-isometry`: Riemannian isometries;
- {prf:ref}`prop-riemannian-isometry-distance`: they preserve lengths and distances;
- {prf:ref}`def-levi-civita-connection`: connections, and the Levi-Civita connection of a metric;
- {prf:ref}`thm-levi-civita-connection`: its existence and uniqueness, and a formula for it;
- {prf:ref}`prop-conformal-levi-civita-connection`: the case of a conformal metric;
- {prf:ref}`def-riemann-curvature-tensor`: the curvature tensor;
- {prf:ref}`prop-curvature-tensor-symmetries`: its value at a point, and its symmetries;
- {prf:ref}`def-sectional-curvature`: sectional curvature;
- {prf:ref}`thm-constant-sectional-curvature`: the curvature tensor when the sectional curvature is constant;
- {prf:ref}`def-ricci-curvature`: Ricci curvature and scalar curvature;
- {prf:ref}`prop-ricci-curvature`: their relation to sectional curvature;
- {prf:ref}`prop-euclidean-metric`: the metric of Euclidean space;
- {prf:ref}`thm-riemannian-isometry-curvature`: Riemannian isometries preserve the connection and the curvature;
- {prf:ref}`def-riemannian-volume`: the volume of a metric;
- {prf:ref}`prop-riemannian-volume-invariance`: Riemannian isometries preserve volumes.

On a smooth manifold the tangent space at a point takes the place of $\mathbb{R}^n$, and the same definitions
are made there; the formulas of this page are then the formulas in a chart. A Riemannian metric on $U$ is also a smooth family of
inner products on the fibres of the product bundle $U\times\mathbb{R}^n\to U$ (compare
{prf:ref}`def-riemannian-metric-vector-bundle`).

Throughout, $n\ge1$, and $U$ and $V$ are nonempty open subsets of $\mathbb{R}^n$. *Smooth* means
infinitely differentiable. The vectors $e_1,\dots,e_n$ are the standard basis of $\mathbb{R}^n$, and $u\cdot v$ and $|v|$
are the Euclidean inner product and the Euclidean norm. For a function $f$ on $U$, with values in
$\mathbb{R}$ or $\mathbb{R}^n$, and for $v\in\mathbb{R}^n$, the derivative of $f$ in the direction $v$ is
$\partial_vf$, and $\partial_i=\partial_{e_i}$. A *vector field* on $U$ is a smooth map $X\colon U\to\mathbb{R}^n$. Its
components are $X_1,\dots,X_n$, and a vector $v\in\mathbb{R}^n$ is also the constant vector field with value $v$. For vector fields $X$ and
$Y$ let $\partial_Xf$ be the function $p\mapsto(\partial_{X(p)}f)(p)$, and let
$$
[X,Y]=\partial_XY-\partial_YX .
$$
By the symmetry of second derivatives, $\partial_X\partial_Yf-\partial_Y\partial_Xf=\partial_{[X,Y]}f$ for every smooth
$f$.

## Metrics, lengths, and distances

:::{prf:definition} Riemannian metric
:label: def-riemannian-metric-open-set

A *Riemannian metric* on $U$ is a family $g=(g_p)_{p\in U}$ of inner products on $\mathbb{R}^n$ such
that the function $p\mapsto g_p(u,v)$ is smooth on $U$ for all $u,v\in\mathbb{R}^n$. The norm of
$v\in\mathbb{R}^n$ at $p$ is $|v|_{g,p}=\sqrt{g_p(v,v)}$. For vector fields $X$ and $Y$ on $U$, $g(X,Y)$ is the smooth
function $p\mapsto g_p(X(p),Y(p))$. The *matrix* of $g$ is $(g_{ij})$ with
$g_{ij}=g(e_i,e_j)$, and $(g^{ij})$ is its inverse matrix.

The metric $g$ is *conformal* if there is a smooth function $\lambda\colon U\to(0,\infty)$ with
$$
g_p(u,v)=\lambda(p)^2\,u\cdot v\qquad(p\in U,\ u,v\in\mathbb{R}^n).
$$
For $\lambda=1$ it is the *Euclidean metric* on $U$.
:::

:::{prf:definition} Riemannian length and distance
:label: def-riemannian-distance

Let $g$ be a Riemannian metric on $U$. The *length* of a piecewise continuously differentiable curve
$\gamma\colon[a,b]\to U$ is
$$
\ell_g(\gamma)=\int_a^b|\gamma'(t)|_{g,\gamma(t)}\,dt .
$$
Let $U$ be connected. The *Riemannian distance* of $p,q\in U$ is the infimum $d_g(p,q)$ of the lengths of the
piecewise continuously differentiable curves in $U$ from $p$ to $q$.
:::

:::{prf:theorem} The Riemannian distance is a distance
:label: thm-riemannian-distance

Let $U$ be connected, and let $g$ be a Riemannian metric on $U$. Then $d_g$ is a distance on $U$, and its topology is
the usual topology of $U$.
:::

:::{prf:proof}
Let $p\in U$. The set of the points of $U$ that can be joined to $p$ by a piecewise affine curve in $U$ is
open, and so is its complement in $U$, because every point has a ball around it in $U$. As $U$ is connected, this set
is $U$. So $d_g$ has finite values. A curve and its reverse have the same length, the length of two curves
run one after the other is the sum of their lengths, and a constant curve has length $0$. So $d_g$ is
symmetric, it satisfies the triangle inequality, and $d_g(p,p)=0$.

Let $R>0$ be such that the closed ball $B=\{q\in\mathbb{R}^n:|q-p|\le R\}$ is contained in $U$. The function
$(q,v)\mapsto|v|_{g,q}$ is continuous and positive on the compact set $\{(q,v):q\in B,\ |v|=1\}$. So there
are real numbers $M\ge m>0$ with
$$
m|v|\le|v|_{g,q}\le M|v|\qquad(q\in B,\ v\in\mathbb{R}^n).
$$
If $q\in B$, the segment from $p$ to $q$ has length at most $M|q-p|$, hence $d_g(p,q)\le M|q-p|$. Let $q\in U$, and let
$\gamma$ be a curve from $p$ to $q$. If $\gamma$ stays in $B$, then
$\ell_g(\gamma)\ge m\int|\gamma'|\ge m|q-p|$. Otherwise there is a first parameter at which $\gamma$ is at Euclidean distance $R$
from $p$, and the part of $\gamma$ before it has length at least $mR$. Therefore
$$
d_g(p,q)\ge m\min\{|q-p|,R\}\qquad(q\in U).
$$
In particular $d_g(p,q)>0$ for $q\ne p$, so $d_g$ is a distance. By the two estimates, for small $r>0$ the ball
$\{q:d_g(p,q)<r\}$ contains the Euclidean ball with centre $p$ and radius $r/M$ and is contained in the one
with radius $r/m$. As $p$ was arbitrary, the two topologies agree.
:::

:::{prf:definition} Riemannian isometry
:label: def-riemannian-isometry

Let $g$ be a Riemannian metric on $U$ and $h$ one on $V$. A *Riemannian isometry* from $(U,g)$ to $(V,h)$ is a
smooth bijection $\varphi\colon U\to V$ with smooth inverse such that
$$
h_{\varphi(p)}(D\varphi(p)u,D\varphi(p)v)=g_p(u,v)\qquad(p\in U,\ u,v\in\mathbb{R}^n),
$$
where $D\varphi(p)\colon\mathbb{R}^n\to\mathbb{R}^n$ is the derivative of $\varphi$ at $p$.
:::

:::{prf:proposition} Riemannian isometries preserve lengths and distances
:label: prop-riemannian-isometry-distance

Let $\varphi$ be a Riemannian isometry from $(U,g)$ to $(V,h)$.

1. The inverse map $\varphi^{-1}$ is a Riemannian isometry from $(V,h)$ to $(U,g)$. The composition of two Riemannian
   isometries is a Riemannian isometry.
1. We have $\ell_h(\varphi\circ\gamma)=\ell_g(\gamma)$ for every piecewise continuously differentiable curve $\gamma$ in $U$.
1. If $U$ is connected, then $V$ is connected, and $d_h(\varphi(p),\varphi(q))=d_g(p,q)$ for all $p,q\in U$.
:::

:::{prf:proof}
(1) Both claims follow from the chain rule. For the first, put $u=D\varphi(p)^{-1}u'$ and
$v=D\varphi(p)^{-1}v'$ in the equation of {prf:ref}`def-riemannian-isometry`, and use that the derivative of $\varphi^{-1}$ at
$\varphi(p)$ is $D\varphi(p)^{-1}$.

(2) The derivative of $\varphi\circ\gamma$ at $t$ is $D\varphi(\gamma(t))\gamma'(t)$, and its norm at $\varphi(\gamma(t))$ for $h$ is the
norm of $\gamma'(t)$ at $\gamma(t)$ for $g$.

(3) The map $\varphi$ is a homeomorphism, so $V$ is connected with $U$. The curves in $V$ from $\varphi(p)$ to $\varphi(q)$
are the curves $\varphi\circ\gamma$ with $\gamma$ a curve in $U$ from $p$ to $q$, and by (2) they have the
same lengths.
:::

## The Levi-Civita connection

:::{prf:definition} Connection, Levi-Civita connection
:label: def-levi-civita-connection

A *connection* on $U$ is a map $\nabla$ that assigns to two vector fields $X$ and $Y$ on $U$ a vector field
$\nabla_XY$ on $U$, is additive in $X$ and in $Y$, and satisfies
$$
\nabla_{fX}Y=f\,\nabla_XY,\qquad \nabla_X(fY)=(\partial_Xf)Y+f\,\nabla_XY
$$
for every smooth function $f\colon U\to\mathbb{R}$. Let $g$ be a Riemannian metric on $U$. A
*Levi-Civita connection* of $g$ is a connection $\nabla$ on $U$ such that, for all vector fields $X$, $Y$, and $Z$ on $U$,
$$
\nabla_XY-\nabla_YX=[X,Y],\qquad \partial_X\bigl(g(Y,Z)\bigr)=g(\nabla_XY,Z)+g(Y,\nabla_XZ).
$$
The first property says that $\nabla$ is *torsion-free*, the second that it is *compatible* with $g$.
:::

:::{prf:theorem} Existence and uniqueness of the Levi-Civita connection
:label: thm-levi-civita-connection

A Riemannian metric $g$ on $U$ has exactly one Levi-Civita connection $\nabla$. For all vector fields $X$, $Y$, and $Z$ on $U$ it satisfies the
*Koszul formula*
$$
\begin{aligned}
2g(\nabla_XY,Z)={}&\partial_X\bigl(g(Y,Z)\bigr)+\partial_Y\bigl(g(X,Z)\bigr)-\partial_Z\bigl(g(X,Y)\bigr)\\
&+g([X,Y],Z)-g([X,Z],Y)-g([Y,Z],X),
\end{aligned}
$$
and it is given by
$$
\nabla_XY=\partial_XY+\sum_{i,j,k=1}^n\Gamma^k_{ij}X_iY_j\,e_k,\qquad
\Gamma^k_{ij}=\frac12\sum_{l=1}^ng^{kl}(\partial_ig_{jl}+\partial_jg_{il}-\partial_lg_{ij}).
$$
:::

:::{prf:proof}
Let $\nabla$ be a Levi-Civita connection of $g$. By compatibility the first line of the right-hand side of the Koszul
formula is
$$
\begin{aligned}
&g(\nabla_XY,Z)+g(Y,\nabla_XZ)+g(\nabla_YX,Z)\\
&\quad+g(X,\nabla_YZ)-g(\nabla_ZX,Y)-g(X,\nabla_ZY).
\end{aligned}
$$
Since $\nabla$ is torsion-free, this is $2g(\nabla_XY,Z)-g([X,Y],Z)+g([X,Z],Y)+g([Y,Z],X)$, and the Koszul formula
follows. For the constant fields $X=e_i$, $Y=e_j$, and $Z=e_l$, whose brackets are $0$, it gives
$$
g(\nabla_{e_i}e_j,e_l)=\tfrac12(\partial_ig_{jl}+\partial_jg_{il}-\partial_lg_{ij}),
\qquad\text{so}\qquad\nabla_{e_i}e_j=\sum_k\Gamma^k_{ij}e_k .
$$
By the rules of a connection, $\nabla_XY=\sum_{i,j}X_i\bigl((\partial_iY_j)e_j+Y_j\nabla_{e_i}e_j\bigr)$. This is the last formula of the theorem. In
particular $\nabla$ is unique.

Conversely, define $\nabla_XY$ by this formula. The rules of a connection hold. As
$\Gamma^k_{ij}=\Gamma^k_{ji}$, we have $\nabla_XY-\nabla_YX=\partial_XY-\partial_YX=[X,Y]$. The definition of $\Gamma^k_{ij}$ gives
$$
\sum_k(\Gamma^k_{ij}g_{kl}+\Gamma^k_{il}g_{kj})
=\tfrac12(\partial_ig_{jl}+\partial_jg_{il}-\partial_lg_{ij})+\tfrac12(\partial_ig_{lj}+\partial_lg_{ij}-\partial_jg_{il})
=\partial_ig_{jl}.
$$
On the other hand $\partial_X(g(Y,Z))=g(\partial_XY,Z)+g(Y,\partial_XZ)+\sum_{i,j,l}X_iY_jZ_l\,\partial_ig_{jl}$, so
$\nabla$ is compatible with $g$.
:::

:::{prf:proposition} Levi-Civita connection of a conformal metric
:label: prop-conformal-levi-civita-connection

Let $f\colon U\to\mathbb{R}$ be smooth, let $\operatorname{grad}f=\sum_i(\partial_if)e_i$, and let $g$ be the conformal metric
$g_p(u,v)=e^{2f(p)}\,u\cdot v$ on $U$. Its Levi-Civita connection is given by
$$
\nabla_XY=\partial_XY+(\partial_Xf)Y+(\partial_Yf)X-(X\cdot Y)\operatorname{grad}f .
$$
:::

:::{prf:proof}
The formula defines a connection, and it is torsion-free, since the last three terms together are symmetric in $X$ and $Y$. For the
compatibility, note that $(\operatorname{grad}f)\cdot Z=\partial_Zf$. So $g(\nabla_XY,Z)+g(Y,\nabla_XZ)$ is $e^{2f}$ times
$$
\begin{aligned}
&(\partial_XY)\cdot Z+(\partial_Xf)\,Y\cdot Z+(\partial_Yf)\,X\cdot Z-(\partial_Zf)\,X\cdot Y\\
&+Y\cdot(\partial_XZ)+(\partial_Xf)\,Y\cdot Z+(\partial_Zf)\,X\cdot Y-(\partial_Yf)\,X\cdot Z,
\end{aligned}
$$
that is, $e^{2f}\bigl(\partial_X(Y\cdot Z)+2(\partial_Xf)\,Y\cdot Z\bigr)=\partial_X(e^{2f}\,Y\cdot Z)$. The claim follows from the
uniqueness in {prf:ref}`thm-levi-civita-connection`.
:::

## Curvature

:::{prf:definition} Curvature tensor
:label: def-riemann-curvature-tensor

Let $g$ be a Riemannian metric on $U$ with Levi-Civita connection $\nabla$. The *curvature tensor* of $g$ assigns
to vector fields $X$, $Y$, and $Z$ on $U$ the vector field
$$
R(X,Y)Z=\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ-\nabla_{[X,Y]}Z .
$$
:::

:::{prf:proposition} Symmetries of the curvature tensor
:label: prop-curvature-tensor-symmetries

Let $g$ be a Riemannian metric on $U$ with curvature tensor $R$.

1. The value of $R(X,Y)Z$ at $p\in U$ depends only on $X(p)$, $Y(p)$, and $Z(p)$. So for each $p\in U$ there is a trilinear map
   $(u,v,w)\mapsto R_p(u,v)w$ from $\mathbb{R}^n\times\mathbb{R}^n\times\mathbb{R}^n$ to $\mathbb{R}^n$ with
   $(R(X,Y)Z)(p)=R_p(X(p),Y(p))Z(p)$.
1. For all $p\in U$ and $u,v,w,z\in\mathbb{R}^n$,
   $$
   \begin{aligned}
   R_p(u,v)w&=-R_p(v,u)w,\\
   R_p(u,v)w+R_p(v,w)u+R_p(w,u)v&=0,\\
   g_p(R_p(u,v)w,z)&=-g_p(R_p(u,v)z,w),\\
   g_p(R_p(u,v)w,z)&=g_p(R_p(w,z)u,v).
   \end{aligned}
   $$

The second identity is the first *Bianchi identity*.
:::

:::{prf:proof}
(1) The map $(X,Y,Z)\mapsto R(X,Y)Z$ is additive in each variable. We show that a smooth function $f$ can be taken out of each. As
$[X,fY]=f[X,Y]+(\partial_Xf)Y$,
$$
\begin{aligned}
R(X,fY)Z={}&f\nabla_X\nabla_YZ+(\partial_Xf)\nabla_YZ-f\nabla_Y\nabla_XZ\\
&-f\nabla_{[X,Y]}Z-(\partial_Xf)\nabla_YZ=fR(X,Y)Z,
\end{aligned}
$$
and $R(fX,Y)Z=-R(Y,fX)Z=fR(X,Y)Z$. Moreover
$$
\nabla_X\nabla_Y(fZ)=(\partial_X\partial_Yf)Z+(\partial_Yf)\nabla_XZ+(\partial_Xf)\nabla_YZ+f\nabla_X\nabla_YZ ,
$$
so
$$
R(X,Y)(fZ)=fR(X,Y)Z+(\partial_X\partial_Yf-\partial_Y\partial_Xf-\partial_{[X,Y]}f)Z=fR(X,Y)Z .
$$
It follows that
$R(X,Y)Z=\sum_{i,j,k}X_iY_jZ_kR(e_i,e_j)e_k$, and the claim holds with
$R_p(u,v)w=\sum_{i,j,k}u_iv_jw_k(R(e_i,e_j)e_k)(p)$.

(2) The first identity holds by definition. For the others let $u$, $v$, $w$, and $z$ be constant vector fields, whose brackets are $0$; then
$\nabla_vw=\nabla_wv$. The sum in the second identity is
$$
\nabla_u(\nabla_vw-\nabla_wv)+\nabla_v(\nabla_wu-\nabla_uw)+\nabla_w(\nabla_uv-\nabla_vu)=0 .
$$
For the third identity it suffices to show $g(R(u,v)w,w)=0$ for all $u$, $v$, and $w$, and then to replace $w$ by $w+z$. By compatibility
$$
\partial_u\partial_v\bigl(g(w,w)\bigr)=2\,\partial_u\bigl(g(\nabla_vw,w)\bigr)=2g(\nabla_u\nabla_vw,w)+2g(\nabla_vw,\nabla_uw).
$$
The left-hand side and the last term are symmetric in $u$ and $v$, so
$g(\nabla_u\nabla_vw-\nabla_v\nabla_uw,w)=0$.

For the fourth identity put $(u,v,w,z)=g(R(u,v)w,z)$. By the second identity
$$
\begin{aligned}
(u,v,w,z)+(v,w,u,z)+(w,u,v,z)&=0,\\
(v,w,z,u)+(w,z,v,u)+(z,v,w,u)&=0,\\
(w,z,u,v)+(z,u,w,v)+(u,w,z,v)&=0,\\
(z,u,v,w)+(u,v,z,w)+(v,z,u,w)&=0.
\end{aligned}
$$
Add the four equations. By the third identity $(u,v,w,z)+(u,v,z,w)=0$, and in the same way three more pairs of terms cancel. What
remains is $(w,u,v,z)+(z,v,w,u)+(u,w,z,v)+(v,z,u,w)=0$. By the first and the third identity $(u,w,z,v)=(w,u,v,z)$ and
$(v,z,u,w)=(z,v,w,u)$, so $(w,u,v,z)=-(z,v,w,u)=(v,z,w,u)$. This is the fourth identity, with other names of the vectors.
:::

:::{prf:definition} Sectional curvature
:label: def-sectional-curvature

Let $n\ge2$, and let $g$ be a Riemannian metric on $U$. The *sectional curvature* of $g$ at $p\in U$ on two linearly independent
vectors $u,v\in\mathbb{R}^n$ is
$$
K_p(u,v)=\frac{g_p(R_p(u,v)v,u)}{g_p(u,u)\,g_p(v,v)-g_p(u,v)^2}.
$$
The denominator is positive by the Cauchy–Schwarz inequality. For $\kappa\in\mathbb{R}$, the metric has *constant sectional curvature* $\kappa$ if
$K_p(u,v)=\kappa$ for all $p\in U$ and all linearly independent $u,v\in\mathbb{R}^n$.
:::

:::{prf:theorem} Constant sectional curvature
:label: thm-constant-sectional-curvature

Let $n\ge2$, let $g$ be a Riemannian metric on $U$, and let $p\in U$.

1. The number $K_p(u,v)$ depends only on the plane spanned by $u$ and $v$.
1. Let $\kappa\in\mathbb{R}$. We have $K_p(u,v)=\kappa$ for all linearly independent $u,v\in\mathbb{R}^n$ if and only if
   $$
   R_p(u,v)w=\kappa\bigl(g_p(v,w)u-g_p(u,w)v\bigr)\qquad(u,v,w\in\mathbb{R}^n).
   $$
:::

:::{prf:proof}
We leave out the index $p$.

(1) Let $u'=au+bv$ and $v'=cu+dv$ with $\delta=ad-bc\ne0$. By the first and the third identity of
{prf:ref}`prop-curvature-tensor-symmetries`, $g(R(u,v)w,z)$ is alternating in $(u,v)$ and in $(w,z)$. So
$g(R(u',v')v',u')=\delta^2g(R(u,v)v,u)$. The denominator is the determinant of the matrix of the inner products of $u$ and $v$, and it is
also multiplied by $\delta^2$.

(2) If the formula holds, then $g(R(u,v)v,u)=\kappa(g(v,v)g(u,u)-g(u,v)^2)$, and $K(u,v)=\kappa$. Conversely, let $K(u,v)=\kappa$ for all
linearly independent $u$ and $v$, and let
$$
S(u,v,w,z)=g(R(u,v)w,z)-\kappa\bigl(g(v,w)g(u,z)-g(u,w)g(v,z)\bigr).
$$
The subtracted function satisfies the same four identities as $g(R(u,v)w,z)$, so $S$ satisfies them. By assumption $S(u,v,v,u)=0$ for
linearly independent $u$ and $v$, and this holds for dependent ones by the first identity. Replace $v$ by $v+w$. We obtain
$S(u,v,w,u)+S(u,w,v,u)=0$, and the two terms are equal, since
$$
S(u,w,v,u)=S(v,u,u,w)=S(u,v,w,u).
$$
So $S(u,v,w,u)=0$. Replace $u$ by $u+z$. We obtain $S(u,v,w,z)=-S(z,v,w,u)$. So $S$ changes sign when the first and the last vector are
exchanged, and also when the first two or the last two are. These three transpositions generate all permutations of the four vectors,
so $S$ is alternating. The three terms of the second identity for $S$ are therefore equal, and $S=0$. As $z$ is arbitrary, the
formula follows.
:::

:::{prf:definition} Ricci curvature and scalar curvature
:label: def-ricci-curvature

Let $g$ be a Riemannian metric on $U$, and let $p\in U$. The *Ricci curvature* of $g$ at $p$ is the bilinear form
$$
\operatorname{Ric}_p(u,v)=\operatorname{tr}\bigl(w\mapsto R_p(w,u)v\bigr)
$$
on $\mathbb{R}^n$. The *scalar curvature* of $g$ at $p$ is
$$
\operatorname{scal}(p)=\sum_{i,j=1}^ng^{ij}(p)\operatorname{Ric}_p(e_i,e_j).
$$
:::

:::{prf:proposition} Ricci curvature and sectional curvature
:label: prop-ricci-curvature

Let $g$ be a Riemannian metric on $U$, let $p\in U$, and let $b_1,\dots,b_n$ be an orthonormal basis of $\mathbb{R}^n$ for the
inner product $g_p$.

1. The form $\operatorname{Ric}_p$ is symmetric,
   $$
   \operatorname{Ric}_p(u,v)=\sum_{i=1}^ng_p(R_p(b_i,u)v,b_i),\qquad
   \operatorname{scal}(p)=\sum_{i=1}^n\operatorname{Ric}_p(b_i,b_i),
   $$
   and $\operatorname{scal}(p)$ is the sum of the numbers $K_p(b_i,b_j)$ over all pairs $(i,j)$ with $i\ne j$.
1. Let $n\ge2$ and $\kappa\in\mathbb{R}$, and let $K_p(u,v)=\kappa$ for all linearly independent $u,v\in\mathbb{R}^n$. Then
   $$
   \operatorname{Ric}_p=(n-1)\kappa\,g_p,\qquad\operatorname{scal}(p)=n(n-1)\kappa .
   $$
:::

:::{prf:proof}
(1) The first formula is the formula for the trace of a linear map in an orthonormal basis. By the symmetries of
{prf:ref}`prop-curvature-tensor-symmetries`,
$$
g(R(b_i,u)v,b_i)=g(R(v,b_i)b_i,u)=g(R(b_i,v)u,b_i),
$$
so $\operatorname{Ric}_p$ is symmetric. Let $b_k=\sum_iB_{ik}e_i$. As the $b_k$ are orthonormal, the matrix $B$ satisfies
$B^{\mathsf T}(g_{ij})B=1$, hence $BB^{\mathsf T}=(g^{ij})$ and
$\sum_k\operatorname{Ric}_p(b_k,b_k)=\sum_{i,j}g^{ij}\operatorname{Ric}_p(e_i,e_j)$. This is the second formula. The last claim follows, since
$g(R(b_i,b_j)b_j,b_i)$ is $K_p(b_i,b_j)$ for $i\ne j$ and $0$ for $i=j$.

(2) By {prf:ref}`thm-constant-sectional-curvature`, $R_p(w,u)v=\kappa(g_p(u,v)w-g_p(w,v)u)$. The trace of
$w\mapsto g_p(u,v)w$ is $n\,g_p(u,v)$, and the trace of $w\mapsto g_p(w,v)u$ is $g_p(u,v)$. This gives the Ricci curvature, and the scalar curvature is the
sum of $n$ terms $(n-1)\kappa$.
:::

:::{prf:proposition} The Euclidean metric
:label: prop-euclidean-metric

Let $g$ be the Euclidean metric on $U$. Its Levi-Civita connection is $\nabla_XY=\partial_XY$, and its curvature tensor is $0$. If $U$ is
convex, then $d_g(p,q)=|p-q|$ for all $p,q\in U$.
:::

:::{prf:proof}
The formula for the connection is {prf:ref}`prop-conformal-levi-civita-connection` with $f=0$. So
$R(X,Y)Z=\partial_X\partial_YZ-\partial_Y\partial_XZ-\partial_{[X,Y]}Z=0$. Every curve $\gamma$ from $p$ to $q$ has length
$\int|\gamma'|\ge|\int\gamma'|=|p-q|$, and the segment from $p$ to $q$, which is contained in $U$ if $U$ is convex, has length $|p-q|$.
:::

:::{prf:theorem} Riemannian isometries preserve the curvature
:label: thm-riemannian-isometry-curvature

Let $\varphi$ be a Riemannian isometry from $(U,g)$ to $(V,h)$. For a vector field $X$ on $U$ let $\varphi_*X$ be the vector field
on $V$ with $(\varphi_*X)(\varphi(p))=D\varphi(p)X(p)$ for $p\in U$. Let $\nabla$, $R$, $K$, $\operatorname{Ric}$, and $\operatorname{scal}$ be the Levi-Civita connection and the curvatures of
$g$, and let $\nabla'$, $R'$, $K'$, $\operatorname{Ric}'$, and $\operatorname{scal}'$ be those of $h$.

1. We have $\varphi_*(\nabla_XY)=\nabla'_{\varphi_*X}(\varphi_*Y)$ for all vector fields $X$ and $Y$ on $U$.
1. Let $p\in U$, let $A=D\varphi(p)$, and let $u,v,w\in\mathbb{R}^n$. Then
   $$
   A\,R_p(u,v)w=R'_{\varphi(p)}(Au,Av)Aw,\qquad\operatorname{Ric}'_{\varphi(p)}(Au,Av)=\operatorname{Ric}_p(u,v),
   $$
   and $\operatorname{scal}'(\varphi(p))=\operatorname{scal}(p)$. If $u$ and $v$ are linearly independent, then
   $K'_{\varphi(p)}(Au,Av)=K_p(u,v)$.
:::

:::{prf:proof}
(1) The map $X\mapsto\varphi_*X$ is a bijection from the vector fields on $U$ onto those on $V$. By the chain rule
$(\partial_{\varphi_*X}f)\circ\varphi=\partial_X(f\circ\varphi)$ for every smooth $f$ on $V$. For $f=\varphi_*Y$ we have
$f\circ\varphi=D\varphi\cdot Y$, so
$$
\bigl(\partial_{\varphi_*X}(\varphi_*Y)\bigr)\circ\varphi=D^2\varphi(X,Y)+D\varphi\cdot\partial_XY ,
$$
and since $D^2\varphi$ is symmetric, $[\varphi_*X,\varphi_*Y]=\varphi_*[X,Y]$. Define $\tilde\nabla_XY$ by
$\varphi_*(\tilde\nabla_XY)=\nabla'_{\varphi_*X}(\varphi_*Y)$. Since
$h(\varphi_*X,\varphi_*Y)\circ\varphi=g(X,Y)$, the formulas above show that $\tilde\nabla$ is a torsion-free connection on $U$ and that it is compatible with $g$. By the
uniqueness in {prf:ref}`thm-levi-civita-connection`, $\tilde\nabla=\nabla$.

(2) By (1) and the formula for the brackets,
$$
\varphi_*(R(X,Y)Z)=R'(\varphi_*X,\varphi_*Y)\varphi_*Z .
$$
For constant fields $X$, $Y$, and $Z$ the value at $\varphi(p)$ is the first formula. So $w\mapsto R'(Aw,Au)Av$ is the composition of $w\mapsto R(w,u)v$ with $A$, and
$w\mapsto R'(w,Au)Av$ is conjugate to $w\mapsto R(w,u)v$ by $A$. The two maps have the same trace, which gives the
formula for the Ricci curvature. The map $A$ takes an orthonormal basis for $g_p$ to one for $h_{\varphi(p)}$, so
{prf:ref}`prop-ricci-curvature` gives the equality of the scalar curvatures. The formula for $K$ follows from the first formula and
$h_{\varphi(p)}(Au,Av)=g_p(u,v)$.
:::

## Volume

:::{prf:definition} Riemannian volume
:label: def-riemannian-volume

Let $g$ be a Riemannian metric on $U$. The *Riemannian volume* of a Borel set $E\subseteq U$ is
$$
\operatorname{vol}_g(E)=\int_E\sqrt{\det(g_{ij}(p))}\,dp\in[0,\infty],
$$
where the integral is taken with respect to Lebesgue measure on $\mathbb{R}^n$. For a conformal metric $g_p(u,v)=\lambda(p)^2\,u\cdot v$ it is
$\int_E\lambda(p)^n\,dp$.
:::

:::{prf:proposition} Riemannian isometries preserve volumes
:label: prop-riemannian-volume-invariance

Let $\varphi$ be a Riemannian isometry from $(U,g)$ to $(V,h)$. Then $\operatorname{vol}_h(\varphi(E))=\operatorname{vol}_g(E)$ for every
Borel set $E\subseteq U$.
:::

:::{prf:proof}
Let $G(p)$ and $H(q)$ be the matrices of $g$ at $p$ and of $h$ at $q$, and let $J(p)$ be the matrix of $D\varphi(p)$. The definition of a
Riemannian isometry says that $G(p)=J(p)^{\mathsf T}H(\varphi(p))J(p)$. Hence
$\sqrt{\det G(p)}=|\det J(p)|\sqrt{\det H(\varphi(p))}$, and the formula for the change of variables in an integral
({prf:ref}`cor-change-of-variables-for-diffeomorphisms`) gives
$$
\begin{aligned}
\operatorname{vol}_h(\varphi(E))&=\int_{\varphi(E)}\sqrt{\det H(q)}\,dq\\
&=\int_E\sqrt{\det H(\varphi(p))}\,|\det J(p)|\,dp=\operatorname{vol}_g(E).
\end{aligned}
$$
:::

% history

The notions of this page go back to Riemann's lecture of 1854, which appeared in 1868. There a space of $n$ dimensions has
$n$ coordinates, the length of a line is the integral of the square root of a quadratic form in the differentials of the
coordinates, whose coefficients are continuous functions of the place, and the measure of curvature is given at each point and in each direction of a
surface through it (Part II, Sections 1–4 of {cite}`Riemann1868`). Riemann discusses the spaces of constant curvature and gives the
line element for them (Part II, Section 4 of {cite}`Riemann1868`). According to do Carmo, Riemann did not say how to compute this
curvature from the metric, and Christoffel did so a few years later (Chapter 4, p. 88 of {cite}`DoCarmo1992`). {prf:ref}`thm-constant-sectional-curvature` is credited to Riemann, with the date 1854, in Petersen's
book (Proposition 3.1.3 of {cite}`Petersen2016`).

The connection came later than the curvature. According to Petersen, Lipschitz, Killing, and Christoffel introduced it in various ways as
an intermediate step in the computation of the curvature. Levi-Civita, Ricci, Bianchi, and others then studied Riemannian metrics
systematically by means of tensor analysis, and they defined parallel translation, which clarified the use of the connection (Chapter 2, p. 41 of {cite}`Petersen2016`).
Do Carmo dates the parallelism of Levi-Civita to 1917 (Chapter 2, p. 48 of {cite}`DoCarmo1992`).

The definitions and results of the page are those of Petersen's book, which treats Riemannian manifolds
(Sections 2.2, 2.4, 3.1, 5.3, and 5.6 of {cite}`Petersen2016`); Lang proves the existence and the uniqueness of the Levi-Civita
connection on manifolds modelled on Hilbert spaces (Chapter VIII, Theorem 4.1 of {cite}`Lang1999`). The proof of {prf:ref}`thm-riemannian-distance` is that of Bridson and Haefliger
(Proposition I.3.18 of {cite}`BridsonHaefliger1999`), for whom a Riemannian metric is only continuous (p. 39 of {cite}`BridsonHaefliger1999`). The survey of hyperbolic geometry by Cannon, Floyd, Kenyon, and Parry recalls Riemannian metrics on $\mathbb{R}^n$, with lengths, distances, and the volume element, before it turns to the models
(Section 6 of {cite}`CannonFloydKenyonParry1997`).

Most of the page is also in the book of do Carmo on Riemannian manifolds (Chapters 1, 2, 4, and 7 of {cite}`DoCarmo1992`). The proof of the last identity of
{prf:ref}`prop-curvature-tensor-symmetries`, which adds four Bianchi identities, is the one given there
(Chapter 4, Proposition 2.5 of {cite}`DoCarmo1992`), and {prf:ref}`prop-conformal-levi-civita-connection` is an exercise there, for any two conformal metrics on a
manifold (Chapter 8, Exercise 5 of {cite}`DoCarmo1992`).

The sign of the curvature tensor varies in the literature; the
one used here agrees with Petersen (Section 3.1.1 of {cite}`Petersen2016`), and it makes the sectional curvature of a sphere positive. Do Carmo takes the
opposite sign and has $g(R(u,v)u,v)$ in the numerator of the sectional curvature, which is therefore the same
(Chapter 4, Definition 2.1 and Proposition 3.1 of {cite}`DoCarmo1992`). The Ricci curvature and the scalar curvature of that book are averages: they are those of
{prf:ref}`def-ricci-curvature` divided by $n-1$ and by $n(n-1)$ (Chapter 4, Section 4 of {cite}`DoCarmo1992`).

% formalisation-note

The notions on this page are formalised for smooth manifolds. Mathlib has Riemannian metrics on vector bundles
(`Mathlib/Geometry/Manifold/VectorBundle/Riemannian.lean`, by Sébastien Gouëzel), the length of a curve and the Riemannian distance
(the folder `Mathlib/Geometry/Manifold/Riemannian`, by the same author), and the Levi-Civita connection
(`LeviCivita.lean` in the folder `Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative`, by Patrick Massot, Michael Rothgang, and
Heather Macbeth). Riemannian isometries, the curvature tensor, sectional, Ricci, and
scalar curvature, conformal metrics, and the Riemannian volume are formalised in Tau Ceti (the Tau Ceti contributors), in the folders
`TauCeti/Geometry/Manifold/Riemannian` and `TauCeti/Geometry/Manifold/VectorBundle/CovariantDerivative`.
