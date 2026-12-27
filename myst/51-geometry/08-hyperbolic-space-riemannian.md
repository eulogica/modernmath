---
description: "The Riemannian metric of hyperbolic space: its distance, its isometries, the Levi-Civita connection, the constant curvature -1, and the hyperbolic volume."
---

(sec-hyperbolic-space-riemannian)=
# The Riemannian metric of hyperbolic space

The distance of hyperbolic space is the Riemannian distance of a conformal metric on the upper half-space: at a point of height $t$ the
Euclidean inner product is divided by $t^2$ ({prf:ref}`def-hyperbolic-metric`). The sectional curvature of this metric is $-1$ at every point
and on every plane.

For example, the curve $\tau\mapsto(0,\tau)$ with $1\le\tau\le s$ has length $\int_1^s\tau^{-1}d\tau=\log s$, which is the hyperbolic distance of
its ends. The set of the points $(x,t)$ with $x$ in the unit cube of $\mathbb{R}^{n-1}$ and $t\ge1$ is unbounded, but its volume is
$\int_1^\infty t^{-n}dt=\frac1{n-1}$.

This page contains:

- {prf:ref}`def-hyperbolic-metric`: the hyperbolic metric on the half-space and on the ball;
- {prf:ref}`prop-hyperbolic-metric-isometries`: similarities, inversions, and the map between the two models are Riemannian isometries;
- {prf:ref}`thm-hyperbolic-riemannian-distance`: the Riemannian distance is the hyperbolic distance;
- {prf:ref}`cor-hyperbolic-isometries-riemannian`: maps that preserve the distance are Riemannian isometries;
- {prf:ref}`prop-hyperbolic-levi-civita-connection`: the Levi-Civita connection;
- {prf:ref}`thm-hyperbolic-space-curvature`: the curvature;
- {prf:ref}`prop-hyperbolic-volume`: the volume, its invariance, and the volume over a set of the boundary.

Throughout, $n\ge2$, and $\mathbb{H}^n$ and $\mathbb{B}^n$ are the upper half-space and the unit ball of $\mathbb{R}^n$ with their hyperbolic distances
$d$ ({prf:ref}`def-hyperbolic-space` and {prf:ref}`def-poincare-ball`). Points of $\mathbb{H}^n$ are written $p=(x,t)$ with $x\in\mathbb{R}^{n-1}$ and
height $t>0$, and $e_n=(0,1)$. The notions of Riemannian geometry are those of [](#sec-riemannian-metrics-open-sets).

## The metric and the distance

:::{prf:definition} Hyperbolic metric
:label: def-hyperbolic-metric

The *hyperbolic metric* on $\mathbb{H}^n$ is the conformal metric
$$
g_{(x,t)}(u,v)=\frac{u\cdot v}{t^2}\qquad(u,v\in\mathbb{R}^n).
$$
The hyperbolic metric on $\mathbb{B}^n$ is the conformal metric
$$
g'_x(u,v)=\frac{4\,u\cdot v}{(1-|x|^2)^2}\qquad(u,v\in\mathbb{R}^n).
$$
:::

:::{prf:proposition} Isometries of the hyperbolic metric
:label: prop-hyperbolic-metric-isometries

1. Every similarity and every inversion of $\mathbb{H}^n$ is a Riemannian isometry of the hyperbolic metric of $\mathbb{H}^n$.
1. The map $F\colon\mathbb{H}^n\to\mathbb{B}^n$ of {prf:ref}`thm-poincare-ball` is a Riemannian isometry of the hyperbolic metrics.
:::

:::{prf:proof}
(1) The derivative of $T_{c,A,b}$ is $c$ times an orthogonal map of $\mathbb{R}^n$, and $T_{c,A,b}$ multiplies the height by $c$. So
$g$ is preserved. By {prf:ref}`prop-hyperbolic-space-similarities` and {prf:ref}`prop-riemannian-isometry-distance` it remains to treat the inversion $\sigma(p)=p/|p|^2$. Its derivative at $p$ is
$$
D\sigma(p)v=\frac1{|p|^2}\Bigl(v-\frac{2(p\cdot v)}{|p|^2}p\Bigr),
$$
that is, $|p|^{-2}$ times the reflection in the hyperplane orthogonal to $p$. So $D\sigma(p)u\cdot D\sigma(p)v=|p|^{-4}\,u\cdot v$. The
height of $\sigma(p)$ is $t/|p|^2$, where $t$ is the height of $p$. Therefore $g_{\sigma(p)}(D\sigma(p)u,D\sigma(p)v)=g_p(u,v)$.

(2) As $F(p)=-e_n+2(p+e_n)/|p+e_n|^2$, the same computation gives $DF(p)u\cdot DF(p)v=4|p+e_n|^{-4}\,u\cdot v$. By {prf:ref}`thm-poincare-ball`, $F$ is
bijective, and $1-|F(p)|^2=4t|p+e_n|^{-2}$. Hence
$$
g'_{F(p)}(DF(p)u,DF(p)v)=\frac{4\cdot4\,u\cdot v}{|p+e_n|^4}\cdot\frac{|p+e_n|^4}{16t^2}=g_p(u,v).
$$
The inverse of $F$ is given by the same formula as $F$, so it is smooth.
:::

:::{prf:theorem} Hyperbolic distance as Riemannian distance
:label: thm-hyperbolic-riemannian-distance

On $\mathbb{H}^n$ and on $\mathbb{B}^n$ the Riemannian distance of the hyperbolic metric is the hyperbolic distance $d$. Any two points can be joined by a
curve whose length is their distance.
:::

:::{prf:proof}
Let first $p=(0,s)$ and $q=(0,t)$ be points of $\mathbb{H}^n$ on the vertical half-line over $0$. Let
$\gamma(\tau)=(x(\tau),h(\tau))$, with $a\le\tau\le b$, be a curve from $p$ to $q$. Then
$$
\ell_g(\gamma)=\int_a^b\frac{|\gamma'(\tau)|}{h(\tau)}\,d\tau\ge\int_a^b\frac{|h'(\tau)|}{h(\tau)}\,d\tau\ge\Bigl|\log\frac ts\Bigr|=d(p,q),
$$
where the last equation is {prf:ref}`prop-hyperbolic-space-formulas`. For the segment from $p$ to $q$ there is equality. So the theorem holds for $p$ and $q$.

Two arbitrary points of $\mathbb{H}^n$ are taken to points of this kind by a composition of similarities and an inversion
({prf:ref}`lem-hyperbolic-space-two-points`), which preserves $d$ ({prf:ref}`prop-hyperbolic-space-similarities`) and the lengths of curves
({prf:ref}`prop-hyperbolic-metric-isometries` and {prf:ref}`prop-riemannian-isometry-distance`). So the theorem holds on $\mathbb{H}^n$. The map $F$ of {prf:ref}`thm-poincare-ball` preserves the hyperbolic distances and the lengths of
curves, so the theorem holds on $\mathbb{B}^n$.
:::

:::{prf:corollary} Isometries of the two structures
:label: cor-hyperbolic-isometries-riemannian

A map $\varphi\colon\mathbb{H}^n\to\mathbb{H}^n$ preserves the hyperbolic distance if and only if it is a Riemannian isometry of the hyperbolic metric.
:::

:::{prf:proof}
If $\varphi$ preserves the distance, it is a similarity or the composition of an inversion and a similarity ({prf:ref}`thm-hyperbolic-space-isometries`), hence a Riemannian isometry by
{prf:ref}`prop-hyperbolic-metric-isometries` and {prf:ref}`prop-riemannian-isometry-distance`. Conversely, a Riemannian isometry preserves the Riemannian distance ({prf:ref}`prop-riemannian-isometry-distance`), which is the hyperbolic distance by
{prf:ref}`thm-hyperbolic-riemannian-distance`.
:::

## Curvature and volume

:::{prf:proposition} Levi-Civita connection of the hyperbolic metric
:label: prop-hyperbolic-levi-civita-connection

The Levi-Civita connection of the hyperbolic metric on $\mathbb{H}^n$ is given, for vector fields $X$ and $Y$ on $\mathbb{H}^n$, at points of height $t$ by
$$
\nabla_XY=\partial_XY+\frac1t\bigl((X\cdot Y)\,e_n-(X\cdot e_n)\,Y-(Y\cdot e_n)\,X\bigr).
$$
:::

:::{prf:proof}
The hyperbolic metric is $e^{2f}$ times the Euclidean metric for $f(x,t)=-\log t$, and $\operatorname{grad}f=-\frac1te_n$. So the claim is a case of
{prf:ref}`prop-conformal-levi-civita-connection`.
:::

:::{prf:theorem} Curvature of hyperbolic space
:label: thm-hyperbolic-space-curvature

Let $g$ be the hyperbolic metric on $\mathbb{H}^n$. Its curvature tensor is given by
$$
R_p(u,v)w=-\bigl(g_p(v,w)\,u-g_p(u,w)\,v\bigr)\qquad(p\in\mathbb{H}^n,\ u,v,w\in\mathbb{R}^n).
$$
It has constant sectional curvature $-1$, its Ricci curvature at $p$ is $-(n-1)g_p$, and its scalar curvature is $-n(n-1)$. The same holds for the hyperbolic metric on
$\mathbb{B}^n$.
:::

:::{prf:proof}
Let $u$, $v$, and $w$ be constant vector fields, let $u_n=u\cdot e_n$, and in the same way for the other vectors. By {prf:ref}`prop-hyperbolic-levi-civita-connection`, $\nabla_vw=\frac1tW$ with the constant
vector $W=(v\cdot w)e_n-v_nw-w_nv$. Since $\partial_u(t^{-1})=-u_nt^{-2}$, the same proposition gives
$$
t^2\,\nabla_u\nabla_vw=-u_nW+(u\cdot W)e_n-u_nW-W_nu=(u\cdot W)e_n-2u_nW-W_nu .
$$
Insert $u\cdot W=(v\cdot w)u_n-v_n(u\cdot w)-w_n(u\cdot v)$ and $W_n=v\cdot w-2v_nw_n$. This gives
$$
\begin{aligned}
t^2\,\nabla_u\nabla_vw={}&-\bigl(u_n(v\cdot w)+v_n(u\cdot w)+w_n(u\cdot v)\bigr)e_n\\
&+2u_nv_nw+2w_n(u_nv+v_nu)-(v\cdot w)u .
\end{aligned}
$$
All terms but the last are symmetric in $u$ and $v$. As $[u,v]=0$, we obtain
$$
R(u,v)w=\nabla_u\nabla_vw-\nabla_v\nabla_uw=-\frac1{t^2}\bigl((v\cdot w)u-(u\cdot w)v\bigr),
$$
which is the formula for the curvature tensor. By {prf:ref}`thm-constant-sectional-curvature` the sectional curvature is $-1$, and
{prf:ref}`prop-ricci-curvature` gives the Ricci curvature and the scalar curvature. The claim for $\mathbb{B}^n$ follows, since there is a Riemannian isometry from
$\mathbb{H}^n$ to $\mathbb{B}^n$ ({prf:ref}`prop-hyperbolic-metric-isometries`) and Riemannian isometries preserve the curvature ({prf:ref}`thm-riemannian-isometry-curvature`).
:::

:::{prf:proposition} Hyperbolic volume
:label: prop-hyperbolic-volume

The *hyperbolic volume* $\operatorname{vol}$ on $\mathbb{H}^n$ is the Riemannian volume of the hyperbolic metric.

1. For every Borel set $E\subseteq\mathbb{H}^n$
   $$
   \operatorname{vol}(E)=\int_E\frac{dx\,dt}{t^n} .
   $$
   For $n=2$ this is the hyperbolic area of $E$, regarded as a subset of the upper half-plane.
1. If $\varphi\colon\mathbb{H}^n\to\mathbb{H}^n$ preserves the hyperbolic distance, then $\operatorname{vol}(\varphi(E))=\operatorname{vol}(E)$.
1. Let $A\subseteq\mathbb{R}^{n-1}$ be a Borel set with Lebesgue measure $|A|$, and let $0<a<b$. Then
   $$
   \operatorname{vol}\{(x,t):x\in A,\ a\le t\le b\}=\frac{|A|}{n-1}\Bigl(\frac1{a^{n-1}}-\frac1{b^{n-1}}\Bigr),
   $$
   $$
   \operatorname{vol}\{(x,t):x\in A,\ t\ge a\}=\frac{|A|}{(n-1)a^{n-1}} .
   $$
:::

:::{prf:proof}
(1) The metric is conformal with $\lambda(x,t)=1/t$, so its volume is the integral of $t^{-n}$ ({prf:ref}`def-riemannian-volume`). For $n=2$ see
{prf:ref}`def-hyperbolic-area`.

(2) By {prf:ref}`cor-hyperbolic-isometries-riemannian` the map $\varphi$ is a Riemannian isometry, and {prf:ref}`prop-riemannian-volume-invariance` applies.

(3) By Fubini's theorem the first volume is $|A|\int_a^bt^{-n}\,dt$, and the second one is the limit for $b\to\infty$.
:::

% history

In 1854 Riemann gave the line element of a space of constant curvature $\alpha$ as $\sqrt{\sum dx^2}$ divided by
$1+\frac\alpha4\sum x^2$ (Part II, Section 4 of {cite}`Riemann1868`). For $\alpha=-1$ and $x=2y$ this is the metric of the ball
$\mathbb{B}^n$ in the variable $y$. Beltrami compared Riemann's definition of the curvature with that of Gauss, showed that the curvature of his spaces is constant and negative at every
point and in every direction, and derived from them the metric of the half-space $\mathbb{H}^n$, which he attributes to Liouville for two dimensions
(pp. 360–362 of {cite}`Beltrami1869`).

Poincaré used the length and the area that belong to this metric on the half-plane in his memoir of 1882 on Fuchsian groups
(Section II of {cite}`Poincare1882`).

The page follows the book of Bridson and Haefliger, who show that the distance of hyperbolic space is the Riemannian distance and give the
metrics of the two models (Sections I.6.17 and I.6.18 of {cite}`BridsonHaefliger1999`). The metrics, with the other models, are in the
survey of Cannon, Floyd, Kenyon, and Parry (Section 7 of {cite}`CannonFloydKenyonParry1997`), and Petersen compares the half-space and the ball
(Section 4.3.3.2 of {cite}`Petersen2016`). Voight gives the volume and the curvature in dimension $3$ (Section 36.1 of {cite}`Voight2021`).

Do Carmo computes the Christoffel symbols and the sectional curvature of the half-space in every dimension (Chapter 8, Section 3 of {cite}`DoCarmo1992`). The ball model of
that book has radius $2$, so that its metric is the one of Riemann for $\alpha=-1$, and an explicit map shows that it is isometric to the half-space
(Chapter 8, Section 5, p. 177 of {cite}`DoCarmo1992`). Do Carmo remarks that Riemann gave the formula for the line element without proof, and leaves its proof as an exercise
(Chapter 4, p. 88, and Chapter 8, Exercise 1 of {cite}`DoCarmo1992`).

% formalisation-note

The hyperbolic metric on the half-space, its Levi-Civita connection, its curvature, and its volume are formalised in Tau Ceti (the Tau Ceti contributors), in the folder
`TauCeti/Geometry/Manifold/Riemannian/Hyperbolic/UpperHalfSpace`, over any finite-dimensional real inner product space in place of $\mathbb{R}^{n-1}$. The case of the
hyperbolic plane is in the folder `TauCeti/Analysis/Complex/UpperHalfPlane/Riemannian`. The hyperbolic metric on the ball is not among the declarations linked here.
