---
description: "Riemannian manifolds, their distance, curvature, and volume, local isometries, and the theorem that a local isometry from a complete manifold is a covering map."
---

(sec-riemannian-manifolds)=
# Riemannian manifolds, local isometries, and coverings

A Riemannian manifold is a smooth manifold with an inner product on each tangent space. In a chart it is an open subset of $\mathbb{R}^n$ with a Riemannian metric, and lengths, distances, curvature, and volume are computed there. A local isometry is a smooth map that preserves the inner products. The main result of this page says that a local isometry from a complete Riemannian manifold to a connected one is a covering map ({prf:ref}`thm-complete-local-isometry-covering`).

For example, let the torus $\mathbb{R}^2/\mathbb{Z}^2$ have the metric for which the projection from the plane is a local isometry. Near each point it cannot be distinguished from the plane, but it is compact, and its area is $1$ ({prf:ref}`ex-riemannian-manifolds`).

This page contains:

- {prf:ref}`def-continuously-differentiable-manifolds`: continuously differentiable maps, curves, and vector fields;
- {prf:ref}`def-riemannian-manifold`: Riemannian metrics, lengths, and distances;
- {prf:ref}`thm-riemannian-manifold-distance`: the distance gives the topology of the manifold;
- {prf:ref}`def-local-isometry`: local isometries;
- {prf:ref}`prop-local-isometry-properties`: they are local diffeomorphisms and preserve lengths;
- {prf:ref}`thm-local-isometry-uniqueness`: they are determined by the value and the derivative at one point;
- {prf:ref}`def-riemannian-manifold-curvature`: the Levi-Civita connection and the curvature;
- {prf:ref}`prop-local-isometry-curvature`: local isometries preserve them;
- {prf:ref}`def-complete-riemannian-manifold`: complete Riemannian manifolds;
- {prf:ref}`prop-compact-homogeneous-complete`: compact and homogeneous manifolds are complete;
- {prf:ref}`lem-smooth-path-lifting-covering`: local homeomorphisms that lift smooth curves are covering maps;
- {prf:ref}`thm-complete-local-isometry-covering`: local isometries from complete manifolds are covering maps;
- {prf:ref}`prop-riemannian-covering-complete`: completeness and coverings;
- {prf:ref}`prop-riemannian-covering-metric`: metrics on covering spaces and on quotients;
- {prf:ref}`prop-riemannian-manifold-volume`: the volume;
- {prf:ref}`prop-riemannian-covering-volume`: the volume and coverings;
- {prf:ref}`ex-riemannian-manifolds`: the flat torus and the punctured plane.

Throughout, $n\ge1$, manifolds are not empty, and *smooth* means infinitely differentiable. Smooth manifolds and smooth maps are those of [](#sec-smooth-manifolds) and [](#sec-smooth-maps-diffeomorphisms), and tangent spaces and vector fields are those of [](#sec-tangent-bundle-smooth-manifold) and [](#sec-vector-fields-integral-curves). We write $Df(p)$ for the derivative $df_p$ and $X(p)$ for the value $X_p$ of a vector field. The coordinate vector $v_\varphi$ of a tangent vector $v$ in a chart $\varphi$ is also called its component. A chart $\varphi\colon W\to U$ has the domain $W\subseteq M$ and the image $U=\varphi(W)\subseteq\mathbb{R}^n$. In such a chart we also regard a map $h$ on $W$ as the map $h\circ\varphi^{-1}$ on $U$. In particular the component $X_\varphi$ of a vector field $X$ is also a vector field on $U$. The notions of topological manifolds and of coverings are those of [](#sec-orientations-and-fundamental-classes) and [](#sec-covering-maps), and the notions for open subsets of $\mathbb{R}^n$ are those of [](#sec-riemannian-metrics-open-sets). Geodesics are not needed here.

## Smooth manifolds and Riemannian metrics

:::{prf:definition} Continuously differentiable maps, curves, and vector fields
:label: def-continuously-differentiable-manifolds

Let $M$ and $N$ be smooth manifolds, and let $k\ge1$ be an integer. A continuous map $f\colon M\to N$ is *$k$ times continuously differentiable* if for all charts $\varphi$ of $M$ and $\psi$ of $N$ the coordinate expression $\psi\circ f\circ\varphi^{-1}$ ({prf:ref}`def-smooth-map-manifolds`) is $k$ times continuously differentiable. Its *derivative* at $p\in M$ is the linear map $Df(p)\colon T_pM\to T_{f(p)}N$ with
$$
(Df(p)v)_\psi=D(\psi\circ f\circ\varphi^{-1})(\varphi(p))\,v_\varphi
$$
for all charts $\varphi$ of $M$ at $p$ and $\psi$ of $N$ at $f(p)$. The transition maps are smooth. So by the chain rule there is exactly one such map $Df(p)$, and to test whether $f$ is $k$ times continuously differentiable it is enough to consider charts of $M$ and of $N$ whose domains cover these manifolds. If $f$ is smooth, $Df(p)$ is the derivative of {prf:ref}`def-derivative-smooth-map`.

Let $J\subseteq\mathbb{R}$ be an interval with more than one point. A continuous map $\gamma\colon J\to M$ is a *continuously differentiable curve* if for every chart $\varphi$ of $M$ the map $\varphi\circ\gamma$ is continuously differentiable on the set on which it is defined, with one-sided derivatives at the ends of $J$. The *velocity* $\gamma'(t)\in T_{\gamma(t)}M$ is the tangent vector whose component in each chart $\varphi$ at $\gamma(t)$ is $(\varphi\circ\gamma)'(t)$. By the chain rule these components define a tangent vector. A continuous map $\gamma\colon[a,b]\to M$ is a *piecewise continuously differentiable curve* if $[a,b]$ is the union of finitely many intervals $[t_{i-1},t_i]$ with $t_{i-1}<t_i$ on which $\gamma$ is a continuously differentiable curve.

A family $X$ of tangent vectors $X(p)\in T_pM$ with $p\in M$ is a *$k$ times continuously differentiable vector field* if its component in every chart of $M$ is $k$ times continuously differentiable.
:::

A nonempty open subset of a smooth manifold is a smooth manifold ({prf:ref}`prop-smooth-manifold-constructions`(1)). The chain rule $D(h\circ f)(p)=Dh(f(p))\,Df(p)$ holds for continuously differentiable maps, as it does for smooth maps ({prf:ref}`thm-chain-rule-manifolds`(1)), and $(f\circ\gamma)'(t)=Df(\gamma(t))\gamma'(t)$ for a continuously differentiable curve $\gamma$.

:::{prf:definition} Riemannian manifolds
:label: def-riemannian-manifold

Let $M$ be a smooth manifold of dimension $n$. A *Riemannian metric* on $M$ is a family $g=(g_p)_{p\in M}$ of inner products on the tangent spaces $T_pM$ such that for every chart $\varphi\colon W\to U$ the inner products
$$
g^\varphi_{\varphi(p)}(v_\varphi,w_\varphi)=g_p(v,w)\qquad(p\in W,\ v,w\in T_pM)
$$
form a Riemannian metric $g^\varphi$ on $U$ in the sense of {prf:ref}`def-riemannian-metric-open-set`. A *Riemannian manifold* is a smooth manifold with a Riemannian metric. We write $|v|=\sqrt{g_p(v,v)}$ for $v\in T_pM$.

The *length* of a piecewise continuously differentiable curve $\gamma\colon[a,b]\to M$ is $\ell(\gamma)=\int_a^b|\gamma'(t)|\,dt$. If $M$ is connected, the *Riemannian distance* $d(p,q)$ of $p,q\in M$ is the infimum of the lengths of the piecewise continuously differentiable curves in $M$ from $p$ to $q$.
:::

The transition map between two charts $\varphi$ and $\varphi'$ is a Riemannian isometry for the metrics $g^\varphi$ and $g^{\varphi'}$ on the open sets $\varphi(W\cap W')$ and $\varphi'(W\cap W')$ ({prf:ref}`def-riemannian-isometry`). Conversely, let a Riemannian metric on $U$ be given for every chart $\varphi\colon W\to U$ of a smooth atlas, and let the transition maps be Riemannian isometries. Then there is exactly one Riemannian metric $g$ on $M$ for which these are the metrics $g^\varphi$. So every notion of [](#sec-riemannian-metrics-open-sets) that is preserved by Riemannian isometries has a meaning on Riemannian manifolds.

:::{prf:theorem} The Riemannian distance on a manifold
:label: thm-riemannian-manifold-distance

Let $M$ be a connected Riemannian manifold. Any two points of $M$ can be joined by a piecewise continuously differentiable curve. The Riemannian distance is a distance on $M$, and its topology is the topology of $M$.
:::

:::{prf:proof}
Fix $p\in M$. The set of the points that can be joined with $p$ by a piecewise continuously differentiable curve is open, and so is its complement, since every point has a neighbourhood that a chart maps onto a ball ({prf:ref}`prop-maximal-smooth-atlas`(4)). So the set is $M$, and $d(p,q)$ is a real number for all $q$. The symmetry and the triangle inequality hold since curves can be reversed and joined.

Let $\varphi\colon W\to U$ be a chart at $p$ with $\varphi(p)=0$, and let $r>0$ be such that the ball $\{x:|x|\le r\}$ is contained in $U$. For $0<s\le r$ let $B_s=\varphi^{-1}(\{x:|x|<s\})$. These sets form a base of the neighbourhoods of $p$. By compactness there are constants $0<c\le C$ with $c|u|\le\sqrt{g^\varphi_x(u,u)}\le C|u|$ for $|x|\le r$ and $u\in\mathbb{R}^n$. If $q\in B_s$, the curve $t\mapsto\varphi^{-1}(t\varphi(q))$ on $[0,1]$ shows that
$$
d(p,q)\le C|\varphi(q)|<Cs .
$$
Now let $q\notin B_s$, let $0<s'<s$, and let $\gamma$ be a curve from $p$ to $q$. The set $\varphi^{-1}(\{x:|x|\le s'\})$ is compact, so it is closed in $M$. The curve starts in the interior of this set and leaves it. So there is a first parameter $t_1$ with $|\varphi(\gamma(t_1))|=s'$. The part of $\varphi\circ\gamma$ up to $t_1$ has a Euclidean length of at least $s'$, so $\ell(\gamma)\ge cs'$. Hence $d(p,q)\ge cs$.

If $q\ne p$, then $q\notin B_s$ for some $s$, because $M$ is a Hausdorff space. So $d(p,q)>0$. The two inequalities show that the balls of $d$ with the centre $p$ form a base of the neighbourhoods of $p$.
:::

## Local isometries

:::{prf:definition} Local isometries
:label: def-local-isometry

Let $(M,g)$ and $(N,h)$ be Riemannian manifolds of the same dimension. A *local isometry* from $M$ to $N$ is a smooth map $f\colon M\to N$ with
$$
h_{f(p)}(Df(p)v,Df(p)w)=g_p(v,w)\qquad(p\in M,\ v,w\in T_pM).
$$
A *Riemannian isometry* is a bijective local isometry. The Riemannian isometries from $M$ to $M$ form the *isometry group* $\operatorname{Isom}(M)$. Two Riemannian manifolds are *isometric* if there is a Riemannian isometry between them.
:::

:::{prf:proposition} Properties of local isometries
:label: prop-local-isometry-properties

Let $f\colon M\to N$ be a local isometry.

1. Every point of $M$ has an open neighbourhood $W$ such that $f(W)$ is open in $N$ and $f$ is a diffeomorphism from $W$ onto $f(W)$. In particular $f$ is a local homeomorphism.
1. If $f$ is bijective, its inverse is a local isometry. If $h\colon N\to L$ is a local isometry, so is $h\circ f$. So $\operatorname{Isom}(M)$ is a group.
1. We have $\ell(f\circ\gamma)=\ell(\gamma)$ for every piecewise continuously differentiable curve $\gamma$ in $M$.
1. Let $M$ and $N$ be connected. Then $d(f(p),f(q))\le d(p,q)$ for all $p,q\in M$, and equality holds if $f$ is a Riemannian isometry.
:::

:::{prf:proof}
(1) The linear map $Df(p)$ preserves the norms, so it is injective, and it is bijective because $T_pM$ and $T_{f(p)}N$ have the same dimension ({prf:ref}`prop-tangent-space-coordinates`(1)). The assertion follows from the inverse function theorem ({prf:ref}`thm-inverse-function-manifolds`(1)).

(2) By (1) the inverse of a bijective local isometry is smooth, and it preserves the inner products. The assertion on $h\circ f$ follows from the chain rule ({prf:ref}`thm-chain-rule-manifolds`(1)).

(3) The velocity of $f\circ\gamma$ at $t$ is $Df(\gamma(t))\gamma'(t)$, and its norm is $|\gamma'(t)|$.

(4) The inequality follows from (3) and {prf:ref}`def-riemannian-manifold`. If $f$ is bijective, we apply it to $f$ and to $f^{-1}$.
:::

:::{prf:theorem} A local isometry is determined at one point
:label: thm-local-isometry-uniqueness

Let $M$ be a connected Riemannian manifold, and let $f,h\colon M\to N$ be local isometries. If there is a point $p\in M$ with $f(p)=h(p)$ and $Df(p)=Dh(p)$, then $f=h$.
:::

:::{prf:proof}
Let $A$ be the set of the points $q\in M$ with $f(q)=h(q)$ and $Df(q)=Dh(q)$. It is closed, and it is not empty. We show that it is open. Let $q\in A$. We choose a chart $\varphi$ at $q$ with $\varphi(q)=0$, a chart $\psi$ at $f(q)$, and an open ball $B$ with the centre $0$ such that $F=\psi\circ f\circ\varphi^{-1}$ and $H=\psi\circ h\circ\varphi^{-1}$ are defined on $B$. Let $\Gamma^k_{ij}$ and $\widetilde\Gamma^c_{ab}$ be the functions of {prf:ref}`thm-levi-civita-connection` for the metrics in the charts $\varphi$ and $\psi$. By {prf:ref}`prop-local-isometry-properties`(1) the map $F$ is a Riemannian isometry near each point of $B$. We apply {prf:ref}`thm-riemannian-isometry-curvature`(1) to the constant vector fields $e_i$ and $e_j$. The images $F_*e_i$ and $F_*e_j$ satisfy $(F_*e_i)\circ F=\partial_iF$, and so the components $F^c$ of $F$ satisfy
$$
\partial_i\partial_jF^c=\sum_k\Gamma^k_{ij}\,\partial_kF^c-\sum_{a,b}\bigl(\widetilde\Gamma^c_{ab}\circ F\bigr)\,\partial_iF^a\,\partial_jF^b .
$$
The same equations hold for $H$. Fix $x\in B$, and let $z(t)=(F(tx),DF(tx))$ and $y(t)=(H(tx),DH(tx))$ for $0\le t\le1$. By the chain rule and the equations above there is a smooth function $P$ with $z'(t)=P(t,z(t))$ and $y'(t)=P(t,y(t))$. Moreover $z(0)=y(0)$, because $q\in A$. The curves $z$ and $y$ are contained in a compact set, on which $P$ is Lipschitz continuous in the second variable, with a constant $C$. So
$$
|z(t)-y(t)|\le C\int_0^t|z(\tau)-y(\tau)|\,d\tau\qquad(0\le t\le1).
$$
If $S$ is the maximum of $|z-y|$, then $|z(t)-y(t)|\le SC^kt^k/k!$ for all $k\ge0$, by induction on $k$. So $z=y$. Hence $F=H$ on $B$, and $\varphi^{-1}(B)\subseteq A$.
:::

## Connection and curvature

:::{prf:definition} Connection and curvature of a Riemannian manifold
:label: def-riemannian-manifold-curvature

Let $(M,g)$ be a Riemannian manifold. For vector fields $X$ and $Y$ on $M$ let $\nabla_XY$ be the vector field on $M$ whose component in each chart $\varphi$ is $\nabla^\varphi_{X_\varphi}Y_\varphi$, where $\nabla^\varphi$ is the Levi-Civita connection of $g^\varphi$. The map $\nabla$ is the *Levi-Civita connection* of $M$. The *curvature tensor* of $M$ at $p$ is the trilinear map $(u,v,w)\mapsto R_p(u,v)w$ on $T_pM$ whose component in each chart $\varphi$ is $R^\varphi_{\varphi(p)}(u_\varphi,v_\varphi)w_\varphi$, where $R^\varphi$ is the curvature tensor of $g^\varphi$. The *sectional curvature* $K_p(u,v)$, for $n\ge2$ and linearly independent $u,v\in T_pM$, the *Ricci curvature* $\operatorname{Ric}_p$, and the *scalar curvature* $\operatorname{scal}(p)$ are defined in the same way.

The transition maps are Riemannian isometries, so by {prf:ref}`thm-riemannian-isometry-curvature` these notions do not depend on the chart. The manifold $M$ has *constant sectional curvature* $\kappa$ if $K_p(u,v)=\kappa$ for all $p\in M$ and all linearly independent $u,v\in T_pM$. If $n=2$, the number $K_p(u,v)$ depends only on $p$ ({prf:ref}`thm-constant-sectional-curvature`(1)). It is the *Gauss curvature* $K(p)$ of $M$ at $p$.
:::

The results of [](#sec-riemannian-metrics-open-sets) that hold at each point, such as the symmetries of the curvature tensor and the formula for constant sectional curvature, hold on Riemannian manifolds, since they hold in each chart.

:::{prf:proposition} Local isometries preserve the curvature
:label: prop-local-isometry-curvature

Let $f\colon M\to N$ be a local isometry, let $p\in M$, and let $A=Df(p)$. For $u,v,w\in T_pM$
$$
A\,R_p(u,v)w=R_{f(p)}(Au,Av)Aw,\qquad\operatorname{Ric}_{f(p)}(Au,Av)=\operatorname{Ric}_p(u,v),
$$
and $\operatorname{scal}(f(p))=\operatorname{scal}(p)$. If $u$ and $v$ are linearly independent, then $K_{f(p)}(Au,Av)=K_p(u,v)$. In particular, if $N$ has constant sectional curvature $\kappa$, so does $M$. If $f$ is surjective, the converse also holds.
:::

:::{prf:proof}
Near $p$ the map $f$ is given in charts by a Riemannian isometry between open subsets of $\mathbb{R}^n$ ({prf:ref}`prop-local-isometry-properties`(1)). So the assertions follow from {prf:ref}`thm-riemannian-isometry-curvature`.
:::

## Completeness and coverings

:::{prf:definition} Complete Riemannian manifolds
:label: def-complete-riemannian-manifold

A Riemannian manifold is *complete* if it is connected and if it is a complete metric space with the Riemannian distance.
:::

:::{prf:proposition} Compact and homogeneous manifolds
:label: prop-compact-homogeneous-complete

Let $M$ be a connected Riemannian manifold.

1. If $M$ is compact, it is complete.
1. If for any two points $p$ and $q$ of $M$ there is a Riemannian isometry $\sigma$ of $M$ with $\sigma(p)=q$, then $M$ is complete.
:::

:::{prf:proof}
(1) A compact metric space is complete.

(2) Let $p\in M$. By {prf:ref}`thm-riemannian-manifold-distance` there is $r>0$ such that the closed ball with the centre $p$ and the radius $r$ is compact. Riemannian isometries preserve the distance ({prf:ref}`prop-local-isometry-properties`(4)). So all closed balls of the radius $r$ are compact. If $(x_k)$ is a Cauchy sequence, there is $m$ such that $x_k$ belongs to the closed ball with the centre $x_m$ and the radius $r$ for all $k\ge m$. So the sequence converges.
:::

:::{prf:lemma} Lifting smooth curves
:label: lem-smooth-path-lifting-covering

Let $N$ be a smooth manifold, let $E$ be a Hausdorff space, and let $f\colon E\to N$ be a local homeomorphism. Suppose that for every piecewise continuously differentiable curve $\gamma\colon[0,1]\to N$ and every $e\in E$ with $f(e)=\gamma(0)$ there is a lift $\Gamma\colon[0,1]\to E$ of $\gamma$ through $f$ with $\Gamma(0)=e$. Then $f$ is a covering map.
:::

:::{prf:proof}
The map $f$ is locally injective, and it is separated since $E$ is a Hausdorff space. So two lifts of a map on a connected space are equal if they agree at one point ({prf:ref}`thm-uniqueness-of-lifts`(1)).

Let $q\in N$, and let $\varphi$ be a chart from an open neighbourhood $W$ of $q$ onto the open unit ball with $\varphi(q)=0$ ({prf:ref}`prop-maximal-smooth-atlas`(4)). For $w\in W$ let $c_w(t)=\varphi^{-1}(t\varphi(w))$, a curve from $q$ to $w$. For $e\in f^{-1}(q)$ let $\Gamma_{e,w}$ be the lift of $c_w$ with $\Gamma_{e,w}(0)=e$, and let $s_e(w)=\Gamma_{e,w}(1)$. So $f(s_e(w))=w$, and $s_e(q)=e$.

We show that $s_e$ is a homeomorphism from $W$ onto an open subset of $E$. Let $w_0\in W$. Since $\Gamma_{e,w_0}([0,1])$ is compact and $f$ is a local homeomorphism, there are numbers $0=t_0<t_1<\dots<t_m=1$ and open sets $O_1,\dots,O_m$ in $E$ such that $f$ maps $O_i$ homeomorphically onto an open subset of $N$ and $\Gamma_{e,w_0}([t_{i-1},t_i])\subseteq O_i$. Let $\sigma_i\colon f(O_i)\to O_i$ be the inverse maps. For all $w$ in a connected open neighbourhood $V$ of $w_0$ we have $c_w([t_{i-1},t_i])\subseteq f(O_i)$ for $i=1,\dots,m$. For $1\le i<m$ the maps $w\mapsto\sigma_i(c_w(t_i))$ and $w\mapsto\sigma_{i+1}(c_w(t_i))$ on $V$ are lifts of the same map, and they agree at $w_0$. So they are equal. Moreover $\sigma_1(c_w(0))=\sigma_1(q)=e$. So the paths $t\mapsto\sigma_i(c_w(t))$ on the intervals $[t_{i-1},t_i]$ fit together to a lift of $c_w$ that starts at $e$. This lift is $\Gamma_{e,w}$. Hence $s_e(w)=\sigma_m(w)$ for $w\in V$. This shows that $s_e$ is continuous and that $s_e(W)$ is open. The inverse of $s_e$ is the restriction of $f$.

The sets $s_e(W)$ with $e\in f^{-1}(q)$ cover $f^{-1}(W)$. Indeed, let $y\in f^{-1}(W)$ and $w=f(y)$. The curve $t\mapsto c_w(1-t)$ has a lift that starts at $y$. It ends at a point $e$ of $f^{-1}(q)$, and the reversed path is $\Gamma_{e,w}$. So $y=s_e(w)$. The sets are pairwise disjoint. For if $s_e(w)=s_{e'}(w')$, then $w=w'$, so the lifts $s_e$ and $s_{e'}$ of the inclusion of the connected set $W$ agree at $w$. They are equal, and $e=s_e(q)=s_{e'}(q)=e'$. So $W$ is evenly covered.
:::

:::{prf:theorem} Local isometries from complete manifolds
:label: thm-complete-local-isometry-covering

Let $M$ be a complete Riemannian manifold, let $N$ be a connected Riemannian manifold, and let $f\colon M\to N$ be a local isometry. Then $f$ is a surjective covering map. If $N$ is simply connected, $f$ is a Riemannian isometry.
:::

:::{prf:proof}
By {prf:ref}`prop-local-isometry-properties`(1) the map $f$ is a local homeomorphism. Let $\gamma\colon[0,1]\to N$ be a piecewise continuously differentiable curve, and let $e\in M$ with $f(e)=\gamma(0)$. Let $s$ be the supremum of the numbers $t\in[0,1]$ for which the restriction of $\gamma$ to $[0,t]$ has a lift that starts at $e$. Then $s>0$, since $f$ is a local homeomorphism. By the uniqueness of lifts ({prf:ref}`thm-uniqueness-of-lifts`) there is a lift $\Gamma\colon[0,s)\to M$ of the restriction of $\gamma$ to $[0,s)$ with $\Gamma(0)=e$. It is piecewise continuously differentiable with $|\Gamma'(t)|=|\gamma'(t)|$. So
$$
d(\Gamma(t),\Gamma(t'))\le\int_t^{t'}|\gamma'(\tau)|\,d\tau\qquad(0\le t\le t'<s).
$$
Since $M$ is complete, $\Gamma(t)$ converges to a point $e'\in M$ for $t\to s$, and $f(e')=\gamma(s)$. Let $O$ be an open neighbourhood of $e'$ that $f$ maps homeomorphically onto an open set, and let $\sigma\colon f(O)\to O$ be the inverse map. For $t<s$ near $s$ we have $\Gamma(t)\in O$, so $\Gamma(t)=\sigma(\gamma(t))$. So the paths $\Gamma$ and $\sigma\circ\gamma$ form a lift of $\gamma$ on $[0,s]$, and on a longer interval if $s<1$. By the definition of $s$ we have $s=1$, and $\gamma$ has a lift that starts at $e$. By {prf:ref}`lem-smooth-path-lifting-covering` $f$ is a covering map. It is surjective because $N$ is connected and $M$ is not empty ({prf:ref}`prop-covering-map-properties`(3)).

If $N$ is simply connected, $f$ is a homeomorphism by {prf:ref}`thm-covering-fundamental-group`(5), since $M$ is path-connected. So $f$ is a bijective local isometry.
:::

:::{prf:proposition} Completeness and coverings
:label: prop-riemannian-covering-complete

Let $M$ and $N$ be connected Riemannian manifolds, and let $f\colon M\to N$ be a local isometry that is a covering map. Then $M$ is complete if and only if $N$ is complete.
:::

:::{prf:proof}
Let $N$ be complete, and let $(x_k)$ be a Cauchy sequence in $M$. By {prf:ref}`prop-local-isometry-properties`(4) the sequence $(f(x_k))$ is a Cauchy sequence, so it converges to a point $y\in N$. Let $r>0$ be such that the ball $B(y,2r)$ is contained in an evenly covered open set $W$. There is $m$ such that $f(x_k)\in B(y,r)$ and $d(x_k,x_m)<r$ for all $k\ge m$. For such $k$ there is a curve in $M$ from $x_m$ to $x_k$ with a length less than $r$. Its image under $f$ starts in $B(y,r)$ and has a length less than $r$, so it is contained in $B(y,2r)$. So the curve is contained in one sheet over $W$. Hence all points $x_k$ with $k\ge m$ belong to the same sheet, and they converge to the point of this sheet over $y$.

Let $M$ be complete, and let $(y_k)_{k\ge1}$ be a Cauchy sequence in $N$. It is enough to show that a subsequence converges, so we may assume that $d(y_k,y_{k+1})<2^{-k}$ for all $k$. Let $\gamma_k$ be a curve from $y_k$ to $y_{k+1}$ of a length less than $2^{-k}$. The map $f$ is surjective ({prf:ref}`prop-covering-map-properties`(3)). We choose $x_1\in M$ with $f(x_1)=y_1$ and lift the curves $\gamma_1,\gamma_2,\dots$ one after the other ({prf:ref}`thm-path-lifting`). So we obtain points $x_k$ with $f(x_k)=y_k$ and $d(x_k,x_{k+1})<2^{-k}$. The sequence $(x_k)$ converges to a point $x$, and $(y_k)$ converges to $f(x)$.
:::

:::{prf:proposition} Metrics on covering spaces and on quotients
:label: prop-riemannian-covering-metric

1. Let $N$ be a Riemannian manifold, let $E$ be a topological manifold, and let $f\colon E\to N$ be a local homeomorphism. There are exactly one structure of a smooth manifold and one Riemannian metric on $E$ for which $f$ is a local isometry.
1. Let $M$ be a Riemannian manifold, and let $\Gamma$ be a subgroup of $\operatorname{Isom}(M)$ that acts freely and properly discontinuously on $M$. The projection $\pi\colon M\to\Gamma\backslash M$ is a quotient covering map with the group $\Gamma$, and $\Gamma\backslash M$ is a topological manifold. There are exactly one structure of a smooth manifold and one Riemannian metric on $\Gamma\backslash M$ for which $\pi$ is a local isometry.
1. In the situation of (2) let $M$ be connected. Then
   $$
   d(\pi(p),\pi(q))=\inf_{\gamma\in\Gamma}d(p,\gamma q)\qquad(p,q\in M),
   $$
   and $\Gamma\backslash M$ is complete if and only if $M$ is complete.
:::

:::{prf:proof}
(1) We take the maps $\varphi\circ f|_O$ as charts, where $O$ is an open subset of $E$ that $f$ maps homeomorphically onto an open subset of the domain of a chart $\varphi$ of $N$. The transition maps between them are restrictions of transition maps of $N$, which are Riemannian isometries. So the metrics $g^\varphi$ of $N$ define a Riemannian metric on $E$, and $f$ is a local isometry. If $f$ is a local isometry for some smooth structure and some metric on $E$, then $f$ is a local diffeomorphism ({prf:ref}`prop-local-isometry-properties`(1)). So the maps $\varphi\circ f|_O$ are charts of the smooth structure ({prf:ref}`prop-diffeomorphisms-charts`), and the metric in these charts is $g^\varphi$.

(2) The projection is a quotient covering map by {prf:ref}`thm-properly-discontinuous-covering` and {prf:ref}`prop-quotient-covering-maps`(4). The space $\Gamma\backslash M$ is a Hausdorff space with a countable base by {prf:ref}`prop-properly-discontinuous-quotient`, and it is locally homeomorphic to $\mathbb{R}^n$. Every point of $M$ has an open neighbourhood $O$ that is the domain of a chart $\varphi$ of $M$ and is mapped by $\pi$ homeomorphically onto an open set. We take the maps $\varphi\circ(\pi|_O)^{-1}$ as charts of $\Gamma\backslash M$. Let $O'$ and $\varphi'$ be another choice, and let $x\in O$ and $x'\in O'$ with $\pi(x)=\pi(x')$. There is $\gamma\in\Gamma$ with $x'=\gamma x$, and $(\pi|_{O'})^{-1}\circ\pi$ agrees with $\gamma$ near $x$. Since $\gamma$ is a Riemannian isometry of $M$, the transition map is a Riemannian isometry near $\varphi(x)$. So the charts and the metrics $g^\varphi$ define a smooth structure and a Riemannian metric, and $\pi$ is a local isometry. The uniqueness follows as in (1).

(3) Let $c$ be a curve in $\Gamma\backslash M$ from $\pi(p)$ to $\pi(q)$. It has a lift with the initial point $p$ ({prf:ref}`thm-path-lifting`). The end point is $\gamma q$ for some $\gamma\in\Gamma$, and the length of the lift is $\ell(c)$. Conversely, the image of a curve from $p$ to $\gamma q$ is a curve from $\pi(p)$ to $\pi(q)$ of the same length. This gives the formula. The last assertion is a case of {prf:ref}`prop-riemannian-covering-complete`.
:::

## Volume

:::{prf:proposition} The Riemannian volume of a manifold
:label: prop-riemannian-manifold-volume

Let $M$ be a Riemannian manifold.

1. There is exactly one measure $\operatorname{vol}$ on the Borel sets of $M$ such that $\operatorname{vol}(E)=\operatorname{vol}_{g^\varphi}(\varphi(E))$ for every chart $\varphi\colon W\to U$ and every Borel set $E\subseteq W$. It is the *Riemannian volume* of $M$, and for $n=2$ it is also called the *area*.
1. Nonempty open sets have positive volume, and compact sets have finite volume. The number $\operatorname{vol}(M)\in(0,\infty]$ is the *volume* of $M$.
1. If $f\colon M\to N$ is a Riemannian isometry, then $\operatorname{vol}(f(E))=\operatorname{vol}(E)$ for every Borel set $E\subseteq M$.
:::

:::{prf:proof}
(1) Since $M$ has a countable base, it is the union of the domains $W_1,W_2,\dots$ of countably many charts $\varphi_1,\varphi_2,\dots$ Let $E_k$ be the set of the points of $E\cap W_k$ that belong to none of the sets $W_1,\dots,W_{k-1}$. The volume of $E$ must be the sum of the numbers $\operatorname{vol}_{g^{\varphi_k}}(\varphi_k(E_k))$. This sum defines a measure. If $E$ is contained in the domain of a chart $\varphi$, then the transition maps between $\varphi$ and $\varphi_k$ preserve the volumes ({prf:ref}`prop-riemannian-volume-invariance`). So the sum is $\sum_k\operatorname{vol}_{g^\varphi}(\varphi(E_k))=\operatorname{vol}_{g^\varphi}(\varphi(E))$.

(2) In a chart the volume has a positive continuous density. So nonempty open sets have positive volume, and every point has a neighbourhood of finite volume. A compact set is covered by finitely many of these neighbourhoods.

(3) The measure $E\mapsto\operatorname{vol}(f(E))$ has the property in (1), since $\varphi\circ f^{-1}$ is a chart of $N$ for every chart $\varphi$ of $M$ ({prf:ref}`prop-diffeomorphisms-charts`), and the metrics in these charts agree.
:::

:::{prf:proposition} Volumes and coverings
:label: prop-riemannian-covering-volume

1. Let $f\colon M\to N$ be a local isometry that is a covering map with $m$ sheets over every point, where $1\le m\le\infty$. Then $\operatorname{vol}(M)=m\operatorname{vol}(N)$.
1. Let $\Gamma$ and $\pi\colon M\to\Gamma\backslash M$ be as in {prf:ref}`prop-riemannian-covering-metric`(2). Then $\Gamma$ is countable. Let $F\subseteq M$ be a Borel set such that the sets $\gamma F$ with $\gamma\in\Gamma$ cover $M$ up to a set of volume $0$ and $\operatorname{vol}(F\cap\gamma F)=0$ for all $\gamma\ne1$. Then $\operatorname{vol}(\Gamma\backslash M)=\operatorname{vol}(F)$. There is such a set $F$ that contains exactly one point of every orbit.
:::

:::{prf:proof}
(1) The manifold $N$ is the union of countably many pairwise disjoint Borel sets $E_1,E_2,\dots$, each of which is contained in an evenly covered open set. So $f^{-1}(E_k)$ is the union of $m$ pairwise disjoint Borel sets, one in each sheet, and each of them has the volume $\operatorname{vol}(E_k)$ by {prf:ref}`prop-riemannian-manifold-volume`(3). If $m=\infty$, there are only countably many sheets, since $M$ has a countable base. The assertion follows by summation over $k$.

(2) By {prf:ref}`thm-properly-discontinuous-covering` and since $M$ has a countable base, there are open sets $O_1,O_2,\dots$ that cover $M$ and satisfy $O_k\cap\gamma O_k=\varnothing$ for all $\gamma\ne1$. For a point $x\in O_1$ the points $\gamma x$ belong to the pairwise disjoint open sets $\gamma O_1$, so $\Gamma$ is countable. Let $F_0$ be the union of the sets $O_k\setminus\bigcup_{j<k}\bigcup_{\gamma\in\Gamma}\gamma O_j$. It is a Borel set that contains exactly one point of every orbit. For each $k$ the projection maps $O_k$ to an open set and is a Riemannian isometry there. So $\operatorname{vol}(\Gamma\backslash M)=\operatorname{vol}(F_0)$. For a set $F$ as in (2) we have
$$
\operatorname{vol}(F)=\sum_{\gamma\in\Gamma}\operatorname{vol}(F\cap\gamma F_0)=\sum_{\gamma\in\Gamma}\operatorname{vol}(\gamma^{-1}F\cap F_0)=\operatorname{vol}(F_0),
$$
because the sets $\gamma F_0$ are pairwise disjoint and cover $M$, and the sets $\gamma^{-1}F$ cover $M$ and are pairwise disjoint, up to sets of volume $0$.
:::

:::{prf:example} Flat tori and the punctured plane
:label: ex-riemannian-manifolds

1. The space $\mathbb{R}^n$ with the Euclidean metric is a Riemannian manifold with one chart. Its distance is $|p-q|$ and its curvature tensor is $0$ ({prf:ref}`prop-euclidean-metric`), so it is complete. The group $\mathbb{Z}^n$ acts on it by translations, freely and properly discontinuously. So the torus $\mathbb{R}^n/\mathbb{Z}^n$ is a complete Riemannian manifold with the curvature tensor $0$ ({prf:ref}`prop-riemannian-covering-metric` and {prf:ref}`prop-local-isometry-curvature`). Its volume is that of the unit cube, which is $1$ ({prf:ref}`prop-riemannian-covering-volume`(2)).
1. The punctured plane $\mathbb{R}^2\setminus\{0\}$ with the Euclidean metric is not complete, because the points $(1/k,0)$ form a Cauchy sequence without a limit. The inclusion of the punctured plane in the plane is a local isometry, but it is not a covering map. So the completeness of $M$ cannot be omitted in {prf:ref}`thm-complete-local-isometry-covering`.
:::

% history

Riemann introduced the metrics of this page in his lecture of 1854, for spaces in which a point is given by $n$ coordinates {cite:p}`Riemann1868`. The question which spaces look the same as a given space near every point led Killing and Hopf to the study of coverings and of groups of isometries {cite:p}`Killing1893`, {cite:p}`Hopf1925`. Hopf's paper treats the manifolds of constant curvature in which every geodesic can be prolonged indefinitely.

Hopf and Rinow compared several notions of completeness of a surface in 1931 {cite:p}`HopfRinow1931`. For a connected Riemannian manifold it is equivalent that the manifold is a complete metric space, that all closed balls are compact, and that all geodesics can be prolonged indefinitely (Theorem 5.7.1 of {cite:p}`Petersen2016`).

The page follows the books of Petersen and Martelli, and Lang for continuously differentiable maps (Chapter II of {cite}`Lang1999`). There {prf:ref}`thm-local-isometry-uniqueness` and {prf:ref}`thm-complete-local-isometry-covering` are proved with geodesics and the exponential map (Section 5.6 of {cite}`Petersen2016`), (Section 1.2 of {cite}`Martelli2022`). The proofs here use the equations for the second derivatives of an isometry and the lifting of curves. Do Carmo lifts differentiable curves in the same way, to show that a local diffeomorphism from a complete manifold that does not shorten tangent vectors is a covering map (Chapter 7, Lemma 3.3 of {cite}`DoCarmo1992`).

% formalisation-note

Riemannian metrics and the Riemannian distance on manifolds are formalised in Mathlib (Sébastien Gouëzel), in the folder `Mathlib/Geometry/Manifold/Riemannian`, and the Levi-Civita connection (Patrick Massot, Michael Rothgang, and Heather Macbeth) in the file `LeviCivita.lean` of the folder `Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative`. Most of the other notions and results are formalised in Tau Ceti (the Tau Ceti contributors), some of them only in part. The curvature is treated in the folder `TauCeti/Geometry/Manifold/VectorBundle/CovariantDerivative/Curvature`, and the rest in the folder `TauCeti/Geometry/Manifold/Riemannian`: local isometries and coverings in the folders `Isometry` and `Covering`, and the volume in the folder `VolumeDensity`. {prf:ref}`lem-smooth-path-lifting-covering` is not among the declarations linked here.
