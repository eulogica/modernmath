---
description: "Hyperbolic manifolds as quotients of hyperbolic space by discrete groups that act freely, with their isometries, their volume, and compact hyperbolic surfaces."
---

(sec-hyperbolic-manifolds)=
# Hyperbolic manifolds

A hyperbolic manifold is a complete Riemannian manifold whose sectional curvature is $-1$ at every point and in every direction. Every hyperbolic manifold is the space of the orbits of a discrete group of isometries that acts freely on hyperbolic space. The group is isomorphic to the fundamental group of the manifold, and it is unique up to conjugation ({prf:ref}`thm-hyperbolic-manifold-quotient`). So questions on hyperbolic manifolds become questions on discrete groups.

For example, the map $p\mapsto2p$ is an isometry of the upper half-plane. The orbits of the group that it generates form a surface, which is a cylinder. It contains a closed curve of length $\log2$, and its area is infinite ({prf:ref}`ex-hyperbolic-manifolds`).

This page contains:

- {prf:ref}`def-hyperbolic-manifold`: hyperbolic manifolds;
- {prf:ref}`prop-hyperboloid-model`: the hyperboloid model of hyperbolic space;
- {prf:ref}`prop-hyperbolic-isometry-group`: the isometry group of hyperbolic space and its discrete subgroups;
- {prf:ref}`thm-hyperbolic-local-structure`: a manifold of constant curvature $-1$ looks locally like hyperbolic space;
- {prf:ref}`lem-hyperbolic-partial-isometry`: local isometries between parts of hyperbolic space;
- {prf:ref}`thm-hyperbolic-developing-map`: hyperbolic space covers every hyperbolic manifold;
- {prf:ref}`thm-hyperbolic-manifold-quotient`: hyperbolic manifolds and discrete groups;
- {prf:ref}`prop-hyperbolic-torsion-free`: free actions and groups without torsion;
- {prf:ref}`cor-hyperbolic-manifold-homotopy`: homotopy groups;
- {prf:ref}`prop-hyperbolic-manifold-isometries`: the isometries of a hyperbolic manifold;
- {prf:ref}`prop-hyperbolic-manifold-volume`: the volume;
- {prf:ref}`prop-orientable-hyperbolic-manifolds`: orientable hyperbolic manifolds, and those of the dimensions two and three;
- {prf:ref}`thm-hyperbolic-surfaces-genus`: compact hyperbolic surfaces;
- {prf:ref}`ex-hyperbolic-manifolds`: cylinders, cusps, and manifolds of finite volume.

Throughout, $n\ge2$. The upper half-space $\mathbb{H}^n$ carries the hyperbolic metric ({prf:ref}`def-hyperbolic-metric`). Its Riemannian distance is the hyperbolic distance $d$ ({prf:ref}`thm-hyperbolic-riemannian-distance`), and its Riemannian isometries are the maps that preserve $d$ ({prf:ref}`cor-hyperbolic-isometries-riemannian`). Riemannian manifolds, local isometries, and completeness are treated on [](#sec-riemannian-manifolds).

## Hyperbolic manifolds and the hyperboloid model

:::{prf:definition} Hyperbolic manifolds
:label: def-hyperbolic-manifold

A *hyperbolic manifold* of dimension $n$ is a complete Riemannian manifold of dimension $n$ with constant sectional curvature $-1$. A Riemannian metric on a connected smooth manifold $M$ is a *hyperbolic metric* if $M$ with this metric is a hyperbolic manifold. A hyperbolic manifold of dimension $2$ is a *hyperbolic surface*.
:::

Hyperbolic space itself is a hyperbolic manifold, because it is complete ({prf:ref}`cor-hyperbolic-space-topology`) and has constant sectional curvature $-1$ ({prf:ref}`thm-hyperbolic-space-curvature`). The completeness is not always included in the definition of a hyperbolic manifold.

The isometries of hyperbolic space are described best in another model. For $x,y\in\mathbb{R}^{n+1}$ let
$$
\langle x,y\rangle=-x_0y_0+x_1y_1+\dots+x_ny_n ,\qquad q(x)=\langle x,x\rangle .
$$
Let $\mathbb{L}^n=\{x\in\mathbb{R}^{n+1}:q(x)=-1,\ x_0>0\}$. This is the hyperboloid model, which {prf:ref}`def-closed-hyperbolic-manifold` calls $\mathbb{H}^n$. It is the graph of the function $\sqrt{1+x_1^2+\dots+x_n^2}$, so it is a smooth manifold with one chart. Its tangent space at $x$ is $T_x=\{v\in\mathbb{R}^{n+1}:\langle x,v\rangle=0\}$.

:::{prf:proposition} The hyperboloid model
:label: prop-hyperboloid-model

1. The form $\langle\cdot,\cdot\rangle$ is positive definite on $T_x$ for every $x\in\mathbb{L}^n$. So it defines a Riemannian metric on $\mathbb{L}^n$.
1. The map $\Psi\colon\mathbb{H}^n\to\mathbb{L}^n$,
   $$
   \Psi(x,t)=\Bigl(\frac{1+|x|^2+t^2}{2t},\ \frac xt,\ \frac{1-|x|^2-t^2}{2t}\Bigr),
   $$
   is a Riemannian isometry, and $\langle\Psi(p),\Psi(p')\rangle=-\cosh d(p,p')$ for all $p,p'\in\mathbb{H}^n$.
:::

:::{prf:proof}
(1) Let $v\in T_x$ and $v\ne0$. We write $x=(x_0,x')$ and $v=(v_0,v')$. Then $x_0v_0=x'\cdot v'$ and $|x'|<x_0$. If $v'=0$, then $v_0=0$, which is excluded. So $|x_0v_0|\le|x'||v'|<x_0|v'|$, and $q(v)=|v'|^2-v_0^2>0$.

(2) Let $p=(x,t)$, $p'=(x',t')$, $r=|x|^2+t^2$, and $r'=|x'|^2+t'^2$. Then
$$
\langle\Psi(p),\Psi(p')\rangle=\frac{(1-r)(1-r')-(1+r)(1+r')}{4tt'}+\frac{x\cdot x'}{tt'}=-\frac{r+r'-2x\cdot x'}{2tt'} .
$$
Since $|p-p'|^2=r+r'-2x\cdot x'-2tt'$, this number is equal to $-1-\frac{|p-p'|^2}{2tt'}$. By {prf:ref}`def-hyperbolic-space` and the formula $\cosh s=1+2\sinh^2\frac s2$ it is $-\cosh d(p,p')$. For $p=p'$ we obtain $q(\Psi(p))=-1$, so $\Psi$ maps $\mathbb{H}^n$ into $\mathbb{L}^n$. If $y\in\mathbb{L}^n$, then $y_0>|y_n|$, and $y=\Psi(x,t)$ holds exactly for $t=1/(y_0+y_n)$ and $x=t(y_1,\dots,y_{n-1})$. So $\Psi$ is bijective, and it is smooth with a smooth inverse. Let $v\in\mathbb{R}^n$ and $p'=p+sv$. The formula gives
$$
q(\Psi(p')-\Psi(p))=-2-2\langle\Psi(p),\Psi(p')\rangle=\frac{s^2|v|^2}{tt'} .
$$
We divide by $s^2$ and let $s\to0$. This yields $q(D\Psi(p)v)=|v|^2/t^2$. So $\Psi$ is a Riemannian isometry.
:::

Let $\operatorname{O}^+(n,1)$ be the group of the linear automorphisms of $\mathbb{R}^{n+1}$ that preserve $q$ and $\mathbb{L}^n$. It is a closed subgroup of $\operatorname{GL}_{n+1}(\mathbb{R})$ and a locally compact group.

:::{prf:proposition} Isometries of hyperbolic space and discrete groups
:label: prop-hyperbolic-isometry-group

1. The map $A\mapsto\Psi^{-1}\circ A\circ\Psi$ is an isomorphism from $\operatorname{O}^+(n,1)$ onto $\operatorname{Isom}(\mathbb{H}^n)$. We give $\operatorname{Isom}(\mathbb{H}^n)$ the topology of $\operatorname{O}^+(n,1)$.
1. Let $p,p'\in\mathbb{H}^n$, and let $T\colon T_p\mathbb{H}^n\to T_{p'}\mathbb{H}^n$ be a linear map that preserves the inner products. There is exactly one $\varphi\in\operatorname{Isom}(\mathbb{H}^n)$ with $\varphi(p)=p'$ and $D\varphi(p)=T$.
1. A subgroup $\Gamma$ of $\operatorname{Isom}(\mathbb{H}^n)$ is discrete if and only if it acts properly discontinuously on $\mathbb{H}^n$. In this case, for all $p,p'\in\mathbb{H}^n$ and $r\ge0$ there are only finitely many $\gamma\in\Gamma$ with $d(p,\gamma p')\le r$.
:::

:::{prf:proof}
By {prf:ref}`prop-hyperboloid-model` we may replace $\mathbb{H}^n$ by $\mathbb{L}^n$. We first prove (2). Let $x,x'\in\mathbb{L}^n$, and let $T\colon T_x\to T_{x'}$ preserve $q$. Since $q(x)=-1$, the space $\mathbb{R}^{n+1}$ is the direct sum of $\mathbb{R}x$ and $T_x$, which are orthogonal for $\langle\cdot,\cdot\rangle$. Let $A$ be the linear map with $Ax=x'$ that agrees with $T$ on $T_x$. It preserves $q$, so it is injective. The set $\{y:q(y)=-1\}$ has the two connected components $\mathbb{L}^n$ and $-\mathbb{L}^n$. Since $Ax\in\mathbb{L}^n$, $A$ maps $\mathbb{L}^n$ onto itself. So $A\in\operatorname{O}^+(n,1)$, and the restriction of $A$ to $\mathbb{L}^n$ is a Riemannian isometry with the derivative $T$ at $x$. By {prf:ref}`thm-local-isometry-uniqueness` it is the only one.

(1) The restriction of every $A\in\operatorname{O}^+(n,1)$ to $\mathbb{L}^n$ is a Riemannian isometry, and it determines $A$, because $\mathbb{L}^n$ spans $\mathbb{R}^{n+1}$. By the proof of (2) every Riemannian isometry of $\mathbb{L}^n$ is such a restriction.

(3) Let $G=\operatorname{O}^+(n,1)$, let $e_0=(1,0,\dots,0)$, and let $K$ be the stabiliser of $e_0$ in $G$. By the proof of (2) $K$ is isomorphic to the orthogonal group of $T_{e_0}=\mathbb{R}^n$, so it is compact. The map $A\mapsto Ae_0$ induces a continuous bijection from $G/K$ to $\mathbb{L}^n$. It is a homeomorphism, because there is a continuous map $x\mapsto A_x$ from $\mathbb{L}^n$ to $G$ with $A_xe_0=x$. Indeed, let $u=e_0+x$ and $A_xy=-y+2\frac{\langle u,y\rangle}{q(u)}u$. Here $q(u)<0$, since $u_0$ is greater than the norm of $(u_1,\dots,u_n)$. The map $A_x$ is the identity on $\mathbb{R}u$ and $-1$ on the orthogonal complement of $u$, which contains $e_0-x$. So it preserves $q$ and exchanges $e_0$ and $x$. Now the first assertion is {prf:ref}`thm-discrete-subgroups-homogeneous`. The closed balls of $\mathbb{H}^n$ are compact ({prf:ref}`cor-hyperbolic-space-topology`). So the second one is the definition of a properly discontinuous action for the compact sets $\{p'\}$ and $\{y:d(p,y)\le r\}$.
:::

## The local structure

:::{prf:theorem} Constant curvature $-1$ and hyperbolic space
:label: thm-hyperbolic-local-structure

Let $M$ be a Riemannian manifold of dimension $n$. Then $M$ has constant sectional curvature $-1$ if and only if every point of $M$ has an open neighbourhood that is isometric to an open subset of $\mathbb{H}^n$.
:::

:::{prf:proof}
Hyperbolic space has constant sectional curvature $-1$ ({prf:ref}`thm-hyperbolic-space-curvature`), and local isometries preserve the curvature ({prf:ref}`prop-local-isometry-curvature`). So the condition is sufficient.

Let $M$ have constant sectional curvature $-1$. By means of a chart we replace a neighbourhood of a given point by an open ball $B$ in $\mathbb{R}^n$ with the centre $0$ and with a Riemannian metric $g$. By {prf:ref}`thm-constant-sectional-curvature`(2)
$$
R(X,Z)Y=-g(Z,Y)X+g(X,Y)Z
$$
for all vector fields $X$, $Y$, and $Z$ on $B$. We consider smooth maps $s=(Y,f)$ from $B$ to $\mathbb{R}^n\times\mathbb{R}$, where $Y$ is a vector field and $f$ is a function. For a vector field $X$ and for two such maps $s=(Y,f)$ and $s'=(Y',f')$ let
$$
D_Xs=(\nabla_XY+fX,\ \partial_Xf+g(X,Y)),\qquad\beta(s,s')=g(Y,Y')-ff' .
$$
The properties of the Levi-Civita connection give

$$
\partial_X\beta(s,s')=\beta(D_Xs,s')+\beta(s,D_Xs').
$$ (eq-parallel-bilinear-form)

The first component of $D_XD_Zs-D_ZD_Xs-D_{[X,Z]}s$ is $R(X,Z)Y+g(Z,Y)X-g(X,Y)Z=0$. The second component is $g(\nabla_XZ-\nabla_ZX-[X,Z],Y)=0$. So

$$
D_XD_Zs-D_ZD_Xs=D_{[X,Z]}s .
$$ (eq-parallel-derivatives-commute)

We call $s$ parallel if $D_Xs=0$ for all $X$. We show that for every $s_0\in\mathbb{R}^n\times\mathbb{R}$ there is a parallel map $s$ on $B$ with $s(0)=s_0$. There are matrices $A(x)(v)$ that depend smoothly on $x\in B$ and linearly on $v\in\mathbb{R}^n$, such that $D_vs=\partial_vs+A(\cdot)(v)s$. For $x\in B$ let $S(\tau,x)$ with $0\le\tau\le1$ be the solution of the linear differential equation
$$
\partial_\tau S(\tau,x)=-A(\tau x)(x)\,S(\tau,x),\qquad S(0,x)=s_0 .
$$
It is given by a series of iterated integrals, which converges together with the series of all derivatives, uniformly on compact sets. So $S$ is smooth. Let $s(x)=S(1,x)$. Then $S(\tau,x)=s(\tau x)$, because both sides satisfy the same equation. For the vector field $X(x)=x$ this means that $D_Xs=0$. Let $v\in\mathbb{R}^n$ and $u=D_vs$. We have $[X,v]=-v$, so {eq}`eq-parallel-derivatives-commute` yields $D_Xu=-u$. For fixed $x$ let $w(\tau)=\tau u(\tau x)$. Then $w'(\tau)=-A(\tau x)(x)w(\tau)$ and $w(0)=0$. So $w=0$ and $u=0$. Hence $s$ is parallel.

Let $P$ be the vector space of the parallel maps on $B$. If $s\in P$ vanishes at a point $x$, it vanishes on the segment from $0$ to $x$ by the uniqueness of the solutions of linear differential equations. So the evaluation at each point of $B$ is an isomorphism from $P$ onto $\mathbb{R}^n\times\mathbb{R}$. By {eq}`eq-parallel-bilinear-form` the function $\beta(s,s')$ is constant for $s,s'\in P$. So $\beta$ is a symmetric bilinear form on $P$, and there is a linear isomorphism from $P$ onto $\mathbb{R}^{n+1}$ that maps $\beta$ to $\langle\cdot,\cdot\rangle$.

For $x\in B$ let $\Phi(x)\in P$ be the parallel map with the value $(0,1)$ at $x$. Let $s_0,\dots,s_n$ be a basis of $P$. Then $(0,1)=\sum_ic_i(x)s_i(x)$ with smooth functions $c_i$, and $\Phi(x)=\sum_ic_i(x)s_i$. We apply $D_v$ to the constant map $(0,1)$ and obtain $(v,0)=\sum_i(\partial_vc_i)(x)s_i(x)$. So $D\Phi(x)v$ is the parallel map with the value $(v,0)$ at $x$. Hence
$$
\beta(\Phi(x),\Phi(x))=-1,\qquad\beta(D\Phi(x)v,D\Phi(x)v)=g_x(v,v).
$$
If we identify $P$ with $\mathbb{R}^{n+1}$, then $\Phi$ is a map from $B$ to $\{y:q(y)=-1\}$, and we may suppose that its image lies in $\mathbb{L}^n$, since $B$ is connected and $y\mapsto-y$ preserves $q$. So $\Phi\colon B\to\mathbb{L}^n$ is a local isometry. By {prf:ref}`prop-local-isometry-properties`(1) it is a Riemannian isometry from a neighbourhood of $0$ onto an open subset of $\mathbb{L}^n$, and $\mathbb{L}^n$ is isometric to $\mathbb{H}^n$ ({prf:ref}`prop-hyperboloid-model`).
:::

:::{prf:lemma} Local isometries between parts of hyperbolic space
:label: lem-hyperbolic-partial-isometry

Let $W$ be a nonempty connected open subset of $\mathbb{H}^n$, and let $\varphi\colon W\to\mathbb{H}^n$ be a local isometry. There is exactly one isometry of $\mathbb{H}^n$ that agrees with $\varphi$ on $W$.
:::

:::{prf:proof}
Let $p\in W$. By {prf:ref}`prop-hyperbolic-isometry-group`(2) there is exactly one isometry of $\mathbb{H}^n$ with the value $\varphi(p)$ and the derivative $D\varphi(p)$ at $p$. It agrees with $\varphi$ on $W$ by {prf:ref}`thm-local-isometry-uniqueness`.
:::

## Hyperbolic space as a covering space

:::{prf:theorem} Hyperbolic space covers every hyperbolic manifold
:label: thm-hyperbolic-developing-map

Let $M$ be a hyperbolic manifold of dimension $n$.

1. Let $p\in\mathbb{H}^n$ and $x\in M$, and let $T\colon T_p\mathbb{H}^n\to T_xM$ be a linear map that preserves the inner products. There is exactly one local isometry $\pi\colon\mathbb{H}^n\to M$ with $\pi(p)=x$ and $D\pi(p)=T$.
1. Every local isometry $\mathbb{H}^n\to M$ is a surjective covering map.
1. If $M$ is simply connected, it is isometric to $\mathbb{H}^n$.
:::

:::{prf:proof}
The space $\mathbb{H}^n$ is a convex subset of $\mathbb{R}^n$, so it is simply connected. Since $\mathbb{H}^n$ is complete ({prf:ref}`cor-hyperbolic-space-topology`), (2) and (3) follow from {prf:ref}`thm-complete-local-isometry-covering` and from (1). The uniqueness in (1) is {prf:ref}`thm-local-isometry-uniqueness`. It remains to prove the existence in (1).

Let $E$ be the set of the pairs $(y,[\psi])$, where $y\in\mathbb{H}^n$ and $[\psi]$ is the germ at $y$ of a local isometry $\psi$ from an open neighbourhood of $y$ to $M$. So two such maps have the same germ if they agree near $y$. For a local isometry $\psi\colon V\to M$ on an open subset $V$ of $\mathbb{H}^n$ let $E_\psi$ be the set of the germs of $\psi$ at the points of $V$. These sets are the base of a topology on $E$. The map $f\colon E\to\mathbb{H}^n$, $(y,[\psi])\mapsto y$, is a local homeomorphism, and the map $\varepsilon\colon E\to M$, $(y,[\psi])\mapsto\psi(y)$, is continuous. The space $E$ is a Hausdorff space. For let $\psi_1$ and $\psi_2$ be local isometries on a ball with the centre $y$ whose germs at $y$ are different. By {prf:ref}`thm-local-isometry-uniqueness` their germs are different at all points of the ball. So $E_{\psi_1}$ and $E_{\psi_2}$ are disjoint.

We show that $f$ satisfies the condition of {prf:ref}`lem-smooth-path-lifting-covering`. Let $c\colon[0,1]\to\mathbb{H}^n$ be a piecewise continuously differentiable curve, and let $e\in E$ with $f(e)=c(0)$. Let $s$ be the supremum of the numbers $t$ for which $c$ has a lift on $[0,t]$ that starts at $e$. As in the proof of {prf:ref}`thm-complete-local-isometry-covering` we have $s>0$, and there is a lift on $[0,s)$, whose value at $t$ we write $(c(t),[\psi_t])$. The curve $t\mapsto\psi_t(c(t))$ in $M$ is locally the image of $c$ under a local isometry, so its velocity has the norm $|c'(t)|$. Since $M$ is complete, $\psi_t(c(t))$ converges to a point $m\in M$ for $t\to s$. By {prf:ref}`thm-hyperbolic-local-structure` there is a Riemannian isometry $\chi$ from an open neighbourhood $O$ of $m$ onto an open subset of $\mathbb{H}^n$. Let $t_0<s$ be such that $\psi_t(c(t))\in O$ for $t_0\le t<s$. For these $t$ the germ of $\chi\circ\psi_t$ at $c(t)$ is the germ of exactly one isometry $\varphi_t$ of $\mathbb{H}^n$ ({prf:ref}`lem-hyperbolic-partial-isometry`). By the definition of the topology of $E$ the map $t\mapsto\varphi_t$ is locally constant on $[t_0,s)$, so it is constant with a value $\varphi$. We have $\varphi(c(t))=\chi(\psi_t(c(t)))$, and for $t\to s$ we obtain $\varphi(c(s))=\chi(m)$. So $\psi=\chi^{-1}\circ\varphi$ is a local isometry on an open neighbourhood of $c(s)$, and its germ at $c(t)$ is $[\psi_t]$ for $t<s$ near $s$. The germs of $\psi$ continue the lift to $s$, and beyond $s$ if $s<1$. So $s=1$, and $c$ has a lift on $[0,1]$. By {prf:ref}`lem-smooth-path-lifting-covering` $f$ is a covering map.

Now let $p$, $x$, and $T$ be as in (1). Let $\chi$ be a Riemannian isometry from an open neighbourhood of $x$ onto an open subset of $\mathbb{H}^n$, and let $\varphi$ be the isometry of $\mathbb{H}^n$ with $\varphi(p)=\chi(x)$ and $D\varphi(p)=D\chi(x)T$ ({prf:ref}`prop-hyperbolic-isometry-group`(2)). Then $\psi_0=\chi^{-1}\circ\varphi$ is a local isometry near $p$ with $\psi_0(p)=x$ and $D\psi_0(p)=T$. By {prf:ref}`thm-lifting-criterion`(1) the identity map of $\mathbb{H}^n$ has a lift $s\colon\mathbb{H}^n\to E$ with $s(p)=(p,[\psi_0])$. Let $\pi=\varepsilon\circ s$. If $s(y)=(y,[\psi])$, then $s(y')=(y',[\psi])$ for all $y'$ near $y$, by the uniqueness of lifts ({prf:ref}`thm-uniqueness-of-lifts`). So $\pi=\psi$ near $y$. Hence $\pi$ is a local isometry, and it agrees with $\psi_0$ near $p$.
:::

If $M$ is simply connected, the inverse of the map in (1) is a Riemannian isometry from $M$ onto $\mathbb{H}^n$. It is called a *developing map*. The completeness of $M$ is needed: an open ball in $\mathbb{H}^n$ is simply connected and has constant sectional curvature $-1$, but its volume is finite.

:::{prf:theorem} Hyperbolic manifolds and discrete groups
:label: thm-hyperbolic-manifold-quotient

1. Let $\Gamma$ be a discrete subgroup of $\operatorname{Isom}(\mathbb{H}^n)$ that acts freely on $\mathbb{H}^n$. There is exactly one structure of a Riemannian manifold on $\Gamma\backslash\mathbb{H}^n$ for which the projection $\mathbb{H}^n\to\Gamma\backslash\mathbb{H}^n$ is a local isometry. With it $\Gamma\backslash\mathbb{H}^n$ is a hyperbolic manifold, the projection is a quotient covering map with the group $\Gamma$, and the fundamental group of $\Gamma\backslash\mathbb{H}^n$ is isomorphic to $\Gamma$.
1. Every hyperbolic manifold $M$ of dimension $n$ is isometric to $\Gamma\backslash\mathbb{H}^n$ for such a group $\Gamma$. If $\pi\colon\mathbb{H}^n\to M$ is a local isometry, one can take the group of the deck transformations of $\pi$.
1. Let $\Gamma$ and $\Gamma'$ be as in (1), with the projections $\pi$ and $\pi'$. For every Riemannian isometry $f\colon\Gamma\backslash\mathbb{H}^n\to\Gamma'\backslash\mathbb{H}^n$ there is $\varphi\in\operatorname{Isom}(\mathbb{H}^n)$ with $\pi'\circ\varphi=f\circ\pi$. It satisfies $\varphi\Gamma\varphi^{-1}=\Gamma'$, and the other isometries with this property are the maps $\gamma'\varphi$ with $\gamma'\in\Gamma'$.
1. The manifolds $\Gamma\backslash\mathbb{H}^n$ and $\Gamma'\backslash\mathbb{H}^n$ are isometric if and only if $\Gamma$ and $\Gamma'$ are conjugate in $\operatorname{Isom}(\mathbb{H}^n)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-hyperbolic-isometry-group`(3) $\Gamma$ acts properly discontinuously. So {prf:ref}`prop-riemannian-covering-metric` applies, and the quotient is complete. It has constant sectional curvature $-1$ by {prf:ref}`prop-local-isometry-curvature`. Its fundamental group is isomorphic to $\Gamma$ by {prf:ref}`thm-fundamental-group-orbit-space`(4), since $\mathbb{H}^n$ is simply connected.

(2) By {prf:ref}`thm-hyperbolic-developing-map` there is a local isometry $\pi\colon\mathbb{H}^n\to M$, and it is a surjective covering map. Let $\Gamma$ be the group of its deck transformations. If $\gamma\in\Gamma$, then $\pi\circ\gamma=\pi$. So $\gamma$ is a local isometry, and it is bijective. Hence $\Gamma\subseteq\operatorname{Isom}(\mathbb{H}^n)$. Since $\mathbb{H}^n$ is simply connected, $\pi$ is a quotient covering map with the group $\Gamma$ ({prf:ref}`thm-deck-transformation-group`(4) and {prf:ref}`prop-deck-transformations`(3)). In particular $\Gamma$ acts freely. For $p\in\mathbb{H}^n$ the orbit $\Gamma p$ is a fibre of $\pi$. It is closed in $\mathbb{H}^n$, and it is discrete ({prf:ref}`prop-local-triviality`(1)). So it meets every compact set in finitely many points. Let $K$ be a compact subset of $\mathbb{H}^n$ and $p\in K$, and let $\delta$ be the diameter of $K$. If $\gamma K\cap K\ne\varnothing$, then $d(p,\gamma p)\le2\delta$, and there are only finitely many such $\gamma$. So $\Gamma$ acts properly discontinuously, and it is discrete by {prf:ref}`prop-hyperbolic-isometry-group`(3). By {prf:ref}`prop-quotient-covering-maps`(4) $\pi$ induces a homeomorphism from $\Gamma\backslash\mathbb{H}^n$ onto $M$. It is a Riemannian isometry, because the projection onto $\Gamma\backslash\mathbb{H}^n$ and $\pi$ are local isometries.

(3) Let $p\in\mathbb{H}^n$, and let $p'\in\mathbb{H}^n$ with $\pi'(p')=f(\pi(p))$. By {prf:ref}`prop-hyperbolic-isometry-group`(2) there is $\varphi\in\operatorname{Isom}(\mathbb{H}^n)$ with $\varphi(p)=p'$ such that $\pi'\circ\varphi$ and $f\circ\pi$ have the same derivative at $p$. These maps are local isometries, so they are equal ({prf:ref}`thm-local-isometry-uniqueness`). For $\gamma\in\Gamma$ we have
$$
\pi'\circ\varphi\gamma\varphi^{-1}=f\circ\pi\circ\gamma\varphi^{-1}=f\circ\pi\circ\varphi^{-1}=\pi' .
$$
So $\varphi\gamma\varphi^{-1}$ is a deck transformation of $\pi'$, and it belongs to $\Gamma'$ by {prf:ref}`prop-deck-transformations`(2). In the same way $\varphi^{-1}\Gamma'\varphi\subseteq\Gamma$, because $\pi\circ\varphi^{-1}=f^{-1}\circ\pi'$. If $\varphi_1$ is another isometry with $\pi'\circ\varphi_1=f\circ\pi$, then $\pi'\circ\varphi_1\varphi^{-1}=\pi'$, so $\varphi_1\varphi^{-1}\in\Gamma'$. Conversely, the maps $\gamma'\varphi$ have the property.

(4) One implication is (3). If $\varphi\Gamma\varphi^{-1}=\Gamma'$, then $\Gamma p\mapsto\Gamma'\varphi(p)$ is a bijective local isometry.
:::

By (1) and (2) the closed oriented hyperbolic manifolds of {prf:ref}`def-closed-hyperbolic-manifold` are the compact oriented hyperbolic manifolds.

## Fundamental groups and isometries

:::{prf:proposition} Free actions and torsion
:label: prop-hyperbolic-torsion-free

1. Every element of finite order in $\operatorname{Isom}(\mathbb{H}^n)$ has a fixed point in $\mathbb{H}^n$.
1. A discrete subgroup of $\operatorname{Isom}(\mathbb{H}^n)$ acts freely on $\mathbb{H}^n$ if and only if it is torsion-free.
:::

:::{prf:proof}
(1) Let $A\in\operatorname{O}^+(n,1)$ with $A^m=1$ and $m\ge1$, and let $x\in\mathbb{L}^n$. The vector $u=x+Ax+\dots+A^{m-1}x$ satisfies $Au=u$. The set $\{y:q(y)<0,\ y_0>0\}$ is a convex cone, so it contains $u$. Hence $u/\sqrt{-q(u)}$ is a fixed point of $A$ in $\mathbb{L}^n$.

(2) If the group acts freely, it has no element $\gamma\ne1$ of finite order by (1). Conversely, the stabilisers of the points are finite ({prf:ref}`prop-hyperbolic-isometry-group`(3) and {prf:ref}`prop-properly-discontinuous-stabilisers`). So they are trivial if the group is torsion-free.
:::

:::{prf:corollary} Homotopy groups of hyperbolic manifolds
:label: cor-hyperbolic-manifold-homotopy

Let $M$ be a hyperbolic manifold. Its fundamental group is countable and torsion-free, and $\pi_k(M)$ is trivial for all $k\ge2$. If $M$ is compact, its fundamental group is infinite.
:::

:::{prf:proof}
Let $M=\Gamma\backslash\mathbb{H}^n$ as in {prf:ref}`thm-hyperbolic-manifold-quotient`. The group $\Gamma$ is isomorphic to the fundamental group. It is torsion-free by {prf:ref}`prop-hyperbolic-torsion-free`(2), and countable by {prf:ref}`prop-riemannian-covering-volume`(2). For $k\ge2$ the group $\pi_k(M)$ is isomorphic to $\pi_k(\mathbb{H}^n)$ ({prf:ref}`thm-covering-fundamental-group`(2)), which is trivial because $\mathbb{H}^n$ is convex. If $\Gamma$ were finite and $M$ compact, then $\mathbb{H}^n$ would be compact, as a covering space of $M$ with finitely many sheets.
:::

:::{prf:proposition} The isometries of a hyperbolic manifold
:label: prop-hyperbolic-manifold-isometries

Let $M=\Gamma\backslash\mathbb{H}^n$ be as in {prf:ref}`thm-hyperbolic-manifold-quotient`(1), and let $N(\Gamma)$ be the normaliser of $\Gamma$ in $\operatorname{Isom}(\mathbb{H}^n)$. Every $\varphi\in N(\Gamma)$ induces an isometry $\Gamma p\mapsto\Gamma\varphi(p)$ of $M$. This defines an isomorphism from $N(\Gamma)/\Gamma$ onto $\operatorname{Isom}(M)$.
:::

:::{prf:proof}
The map $N(\Gamma)\to\operatorname{Isom}(M)$ is well defined, and it is a homomorphism. By {prf:ref}`thm-hyperbolic-manifold-quotient`(3) with $\Gamma'=\Gamma$ it is surjective, and its kernel, which consists of the $\varphi$ with $\pi\circ\varphi=\pi$, is $\Gamma$.
:::

## Volume

:::{prf:proposition} The volume of a hyperbolic manifold
:label: prop-hyperbolic-manifold-volume

Let $M=\Gamma\backslash\mathbb{H}^n$ be as in {prf:ref}`thm-hyperbolic-manifold-quotient`(1).

1. Let $F\subseteq\mathbb{H}^n$ be a Borel set such that the sets $\gamma F$ with $\gamma\in\Gamma$ cover $\mathbb{H}^n$ up to a set of volume $0$ and $\operatorname{vol}(F\cap\gamma F)=0$ for all $\gamma\ne1$. Then $\operatorname{vol}(M)=\operatorname{vol}(F)$.
1. If $M$ is compact, its volume is finite.
1. Let $\Delta$ be a subgroup of $\Gamma$ with the index $m$, where $1\le m\le\infty$. Then $\Delta\backslash\mathbb{H}^n$ is a hyperbolic manifold, the map $\Delta p\mapsto\Gamma p$ onto $M$ is a local isometry and a covering map with $m$ sheets, and $\operatorname{vol}(\Delta\backslash\mathbb{H}^n)=m\operatorname{vol}(M)$.
1. Isometric hyperbolic manifolds have the same volume.
:::

:::{prf:proof}
(1) is {prf:ref}`prop-riemannian-covering-volume`(2), and (2) and (4) are parts of {prf:ref}`prop-riemannian-manifold-volume`.

(3) The group $\Delta$ is discrete and acts freely. So $\Delta\backslash\mathbb{H}^n$ is a hyperbolic manifold by {prf:ref}`thm-hyperbolic-manifold-quotient`(1). Its projection to $M$ is a local isometry, since the projections of $\mathbb{H}^n$ onto both spaces are local isometries. By {prf:ref}`thm-complete-local-isometry-covering` it is a covering map. The points over $\Gamma p$ are the orbits $\Delta\gamma p$, and since $\Gamma$ acts freely, they correspond to the cosets $\Delta\gamma$. So there are $m$ sheets, and the formula is {prf:ref}`prop-riemannian-covering-volume`(1).
:::

## Dimensions two and three

:::{prf:proposition} Orientable hyperbolic manifolds
:label: prop-orientable-hyperbolic-manifolds

Let $\Gamma$ be a discrete subgroup of $\operatorname{Isom}(\mathbb{H}^n)$ that acts freely.

1. The manifold $\Gamma\backslash\mathbb{H}^n$ is orientable if and only if every element of $\Gamma$ preserves the orientations of $\mathbb{H}^n$.
1. The orientable hyperbolic surfaces are, up to isometry, the quotients $\Gamma\backslash\mathbb{H}$ of the upper half-plane by the torsion-free Fuchsian groups.
1. The orientable hyperbolic manifolds of dimension three are, up to isometry, the quotients $\Gamma\backslash\mathbb{H}^3$ by the torsion-free Kleinian groups.
:::

:::{prf:proof}
(1) The space $\mathbb{H}^n$ is simply connected, so it has exactly two orientations ({prf:ref}`prop-orientations-coverings`). Let $\pi$ be the projection. If $\mu$ is an orientation of the quotient, the orientation $\pi^*\mu$ is preserved by the elements $\gamma$ of $\Gamma$, because $\pi\circ\gamma=\pi$. Conversely, let $\nu$ be an orientation of $\mathbb{H}^n$ that is preserved by $\Gamma$. Then the generators $\pi_*\nu_p$ depend only on $\pi(p)$, and they form an orientation of the quotient.

(2) and (3) We show that $\operatorname{PSL}_2(\mathbb{R})$ is the group of the isometries of $\mathbb{H}$ that preserve the orientations, and that $\operatorname{PSL}_2(\mathbb{C})$ is this group for $\mathbb{H}^3$. The groups $\operatorname{SL}_2(\mathbb{R})$ and $\operatorname{SL}_2(\mathbb{C})$ are path-connected, so each of their elements acts as a map that is homotopic to the identity through homeomorphisms, and it preserves the orientations. By {prf:ref}`thm-isometry-group-hyperbolic-plane` and {prf:ref}`thm-isometries-hyperbolic-three-space` the other isometries are the products of such an element with $z\mapsto-\bar z$ or with $(z,t)\mapsto(\bar z,t)$. These two maps are reflections, so they reverse the orientations. A subgroup of $\operatorname{PSL}_2(\mathbb{R})$ is a Fuchsian group if and only if it acts properly discontinuously on $\mathbb{H}$ ({prf:ref}`prop-fuchsian-groups-action`(1)), and a subgroup of $\operatorname{PSL}_2(\mathbb{C})$ is a Kleinian group if and only if it acts properly discontinuously on $\mathbb{H}^3$ ({prf:ref}`thm-kleinian-action`(1)). By {prf:ref}`prop-hyperbolic-isometry-group`(3) these are the discrete subgroups of $\operatorname{Isom}(\mathbb{H}^n)$, for $n=2$ and $n=3$, whose elements preserve the orientations. Now the assertions follow from (1), {prf:ref}`thm-hyperbolic-manifold-quotient`, and {prf:ref}`prop-hyperbolic-torsion-free`(2).
:::

:::{prf:theorem} Compact hyperbolic surfaces
:label: thm-hyperbolic-surfaces-genus

Let $M$ be a compact orientable hyperbolic surface, and let $\Gamma$ be a torsion-free Fuchsian group such that $M$ is isometric to $\Gamma\backslash\mathbb{H}$. The Riemann surface $\Gamma\backslash\mathbb{H}$ is compact, its genus $g$ is at least $2$, and
$$
\operatorname{vol}(M)=4\pi(g-1).
$$
For every $g\ge2$ there is a compact orientable hyperbolic surface of genus $g$.
:::

:::{prf:proof}
The area of $M$ is finite, and it is the coarea of $\Gamma$ ({prf:ref}`prop-hyperbolic-manifold-volume`). The subset $\Gamma\backslash\mathbb{H}$ of the compactified quotient $X(\Gamma)$ is dense, and it is compact, so it is closed. Hence $X(\Gamma)=\Gamma\backslash\mathbb{H}$, and $\Gamma$ has no cusps ({prf:ref}`thm-compactified-quotient-riemann-surface`). All stabilisers in $\Gamma$ are trivial. So the coarea is $2\pi(2g-2)$ by {prf:ref}`thm-fuchsian-signature-area`, and $g\ge2$ because it is positive. The surfaces in {prf:ref}`ex-surface-groups` show the last assertion.
:::

So neither the sphere nor the torus has a hyperbolic metric. The surfaces of a given genus $g\ge2$ all have the same area, but there are many of them that are not isometric to each other. In dimension at least three the situation is different: a compact manifold has at most one hyperbolic metric up to isometry ({prf:ref}`thm-mostow-rigidity`).

:::{prf:example} Cylinders, cusps, and manifolds of finite volume
:label: ex-hyperbolic-manifolds

1. Let $\lambda>1$, and let $\Gamma$ be the group of the isometries $p\mapsto\lambda^kp$ of $\mathbb{H}^n$ with $k\in\mathbb{Z}$. Every orbit of $\Gamma$ contains exactly one point $p$ with $1\le|p|<\lambda$. The quotient $M$ is homeomorphic to the product of a circle and the half-sphere of the unit vectors in $\mathbb{H}^n$. The points $(0,t)$ form a closed curve of the length $\log\lambda$ in $M$. The set $\{p:1\le|p|<\lambda\}$ has infinite volume, since it contains sets $\{(x,t):x\in A,\ 0<t<\varepsilon\}$, where $A$ is open in $\mathbb{R}^{n-1}$. So $\operatorname{vol}(M)=\infty$.
1. Let $\Gamma$ be the group of the translations $(x,t)\mapsto(x+a,t)$ with $a\in\mathbb{Z}^{n-1}$. The quotient is homeomorphic to $\mathbb{R}^{n-1}/\mathbb{Z}^{n-1}\times(0,\infty)$. For $s>0$ the image of the set of the points of a height at least $s$ has the volume $\frac{1}{(n-1)s^{n-1}}$ ({prf:ref}`prop-hyperbolic-volume`(3)). The whole quotient has infinite volume.
1. Let $\Gamma$ be the group of the maps $z\mapsto\frac{az+b}{cz+d}$ of the upper half-plane, where $a$, $b$, $c$, and $d$ are integers with $ad-bc=1$, $a$ and $d$ are odd, and $b$ and $c$ are even. If such a map has finite order and is not the identity, then $|a+d|<2$, so $a+d=0$, and $-1=a^2+bc$. But $a^2+bc\equiv1$ modulo $4$. So $\Gamma$ is torsion-free. It is the kernel of the surjective homomorphism from the modular group to $\operatorname{SL}_2(\mathbb{Z}/2\mathbb{Z})$, a group with six elements. The coarea of the modular group is $\frac\pi3$ ({prf:ref}`ex-modular-group-domain`). So $\Gamma\backslash\mathbb{H}$ is a hyperbolic surface with the area $2\pi$. It is not compact, because its area is not of the form $4\pi(g-1)$ ({prf:ref}`thm-hyperbolic-surfaces-genus`).
1. {prf:ref}`ex-picard-congruence-subgroup` describes a hyperbolic manifold of dimension three with the finite volume $14.65\ldots$ that is not compact.
:::

% history

Riemann stated in 1854 that the line element of a space of constant curvature can be brought to a normal form that depends only on the curvature (Part II, Section 4 of {cite}`Riemann1868`). Killing reduced the determination of the manifolds of constant curvature to that of the groups of isometries that act without fixed points, and called these manifolds Clifford–Klein space forms {cite:p}`Killing1893`. Killing demanded the free mobility of a rigid body. In the formulation of Hopf this means that all points are the centres of balls of one fixed radius that are isometric to balls in the space of the same curvature. In 1926 Hopf gave a new account of the reduction to groups, with the universal covering space, for the manifolds in which every geodesic can be prolonged indefinitely, and showed that this condition is weaker than that of Killing (Section 1, pp. 315–320 of {cite}`Hopf1925`). For this reason {prf:ref}`thm-hyperbolic-developing-map` is known as the Killing–Hopf theorem.

The description of hyperbolic manifolds by local maps to hyperbolic space, and the name developing map, are in the notes of Thurston, who treats manifolds that are modelled on an arbitrary homogeneous space (Chapter 3 of {cite}`Thurston2002`). The page follows the book of Martelli (Section 3.1 of {cite}`Martelli2022`). Petersen proves {prf:ref}`thm-hyperbolic-local-structure` with distance functions, and credits it to Riemann (Theorem 5.5.8 of {cite}`Petersen2016`). The hyperboloid model and its relation to the upper half-space are explained by Cannon, Floyd, Kenyon, and Parry (Section 7 of {cite}`CannonFloydKenyonParry1997`).

% formalisation-note

Hyperbolic metrics on manifolds are defined in Tau Ceti (the Tau Ceti contributors), in the file `Hyperbolic.lean` of the folder `TauCeti/Geometry/Manifold/Riemannian`. Their volume is treated in the files `Volume.lean` and `FiniteVolume.lean` of the folder `Hyperbolic`, and the quotients of a homogeneous space in the folder `GeometricStructure`. {prf:ref}`thm-hyperbolic-local-structure` is not among the declarations linked here. For {prf:ref}`thm-hyperbolic-developing-map` the links lead to a theorem on all complete manifolds of nonpositive sectional curvature, in the file `Covering/CartanHadamard.lean`.
