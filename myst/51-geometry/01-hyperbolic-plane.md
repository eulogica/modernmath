---
description: "The upper half-plane model of the hyperbolic plane: formulas for the hyperbolic distance, the triangle inequality, hyperbolic discs, topology, and completeness."
---

(sec-hyperbolic-plane)=
# The hyperbolic plane

The hyperbolic plane is a plane with a distance for which all points are alike,
as in the Euclidean plane, but in which a point off a line lies on infinitely
many lines that do not meet it. In the upper half-plane model its points are the
complex numbers with positive imaginary part, and the distance is given by an
explicit formula ({prf:ref}`def-hyperbolic-plane`).

For example, $i$ and $yi$ with $y>0$ have distance $|\log y|$. So the points
$i,2i,4i,8i,\dots$ are equally spaced, the real axis is infinitely far away, and
$yi$ and $1+yi$ come close together as $y$ grows, although their Euclidean
distance stays $1$ ({prf:ref}`ex-hyperbolic-distances`).

This page contains:

- {prf:ref}`def-hyperbolic-plane`: the upper half-plane and the
  hyperbolic distance;
- {prf:ref}`prop-hyperbolic-distance-formulas`: formulas for the
  hyperbolic functions of the distance;
- {prf:ref}`thm-hyperbolic-distance`: the hyperbolic distance is a
  distance;
- {prf:ref}`prop-hyperbolic-vertical-distance`: the distance and the
  imaginary parts, and the vertical half-lines;
- {prf:ref}`thm-hyperbolic-discs`: hyperbolic discs are Euclidean discs;
- {prf:ref}`ex-hyperbolic-distances`: a disc and a sequence of points;
- {prf:ref}`prop-hyperbolic-topology`: the topology, compactness of
  closed discs, and completeness.

The distance is defined here by a formula, so that nothing but elementary
algebra is needed. It is also the distance of the Riemannian metric
$(dx^2+dy^2)/y^2$ on the half-plane: the length of a curve $x(t)+iy(t)$ is
$\int\sqrt{x'(t)^2+y'(t)^2}\,/\,y(t)\,dt$, and the distance of two points is the
least length of a curve that joins them ({prf:ref}`thm-hyperbolic-least-length`). The
disc model is treated on [](#sec-poincare-disc). The isometries are determined on
[](#sec-isometries-hyperbolic-plane), the lines on
[](#sec-geodesics-hyperbolic-plane), and triangles and areas are treated on
[](#sec-hyperbolic-triangles).

Throughout, $\operatorname{Re}z$, $\operatorname{Im}z$, $\bar z$, and $|z|$ are
the real part, the imaginary part, the conjugate, and the absolute value of a
complex number $z$, and $\operatorname{arsinh}$ is the inverse function of
$\sinh\colon\mathbb{R}\to\mathbb{R}$.

:::{prf:definition} Hyperbolic plane
:label: def-hyperbolic-plane

The *upper half-plane* is the set
$$
\mathbb{H}=\{z\in\mathbb{C}:\operatorname{Im}z>0\}.
$$
The *hyperbolic distance* of $z,w\in\mathbb{H}$ is the real number
$$
d(z,w)=2\operatorname{arsinh}\frac{|z-w|}{2\sqrt{\operatorname{Im}z\,\operatorname{Im}w}}.
$$
The *hyperbolic plane*, in the *upper half-plane model*, is the set
$\mathbb{H}$ with the hyperbolic distance.
:::

:::{prf:proposition} Formulas for the hyperbolic distance
:label: prop-hyperbolic-distance-formulas

Let $z,w\in\mathbb{H}$, and let $d(z,w)$ be the hyperbolic distance.

1. We have
   $$
   \sinh\frac{d(z,w)}2=\frac{|z-w|}{2\sqrt{\operatorname{Im}z\,\operatorname{Im}w}},\qquad
   \cosh\frac{d(z,w)}2=\frac{|z-\bar w|}{2\sqrt{\operatorname{Im}z\,\operatorname{Im}w}},
   $$
   and
   $$
   \tanh\frac{d(z,w)}2=\frac{|z-w|}{|z-\bar w|}.
   $$
1. We have
   $$
   \cosh d(z,w)=1+\frac{|z-w|^2}{2\operatorname{Im}z\,\operatorname{Im}w}
   =\frac{(\operatorname{Re}z-\operatorname{Re}w)^2+(\operatorname{Im}z)^2+(\operatorname{Im}w)^2}{2\operatorname{Im}z\,\operatorname{Im}w}.
   $$
1. We have
   $$
   \exp\frac{d(z,w)}2=\frac{|z-w|+|z-\bar w|}{2\sqrt{\operatorname{Im}z\,\operatorname{Im}w}}.
   $$
:::

:::{prf:proof}
Let $z=x+iy$ and $w=u+iv$. Then $|z-w|^2=(x-u)^2+(y-v)^2$ and
$|z-\bar w|^2=(x-u)^2+(y+v)^2$, so that
$$
|z-\bar w|^2-|z-w|^2=4yv.
$$
The formula for $\sinh$ in (1) is the definition. The one for $\cosh$ follows from
$\cosh^2=1+\sinh^2$ and the displayed equation, and that for $\tanh$ is the
quotient of the two. In (2) the first equation follows from
$\cosh t=1+2\sinh^2(t/2)$, and the second from
$|z-w|^2+2yv=(x-u)^2+y^2+v^2$. Finally, (3) follows from
$\exp=\sinh+\cosh$ and (1).
:::

By part (2), the hyperbolic distance of two points is a strictly increasing
function of $|z-w|^2/(\operatorname{Im}z\,\operatorname{Im}w)$. This is used
several times below.

:::{prf:theorem} The hyperbolic distance is a distance
:label: thm-hyperbolic-distance

The hyperbolic plane is a metric space: for all $z,w,u\in\mathbb{H}$ the
hyperbolic distance satisfies $d(z,w)=d(w,z)\ge0$, with $d(z,w)=0$ if and only if
$z=w$, and $d(z,u)\le d(z,w)+d(w,u)$.
:::

:::{prf:proof}
Only the triangle inequality is not clear. By
{prf:ref}`prop-hyperbolic-distance-formulas`(1) and the addition formula
$\sinh(s+t)=\sinh s\cosh t+\cosh s\sinh t$,
$$
\sinh\frac{d(z,w)+d(w,u)}2
=\frac{|z-w|\,|w-\bar u|+|z-\bar w|\,|w-u|}{4\operatorname{Im}w\sqrt{\operatorname{Im}z\,\operatorname{Im}u}}.
$$
Here $|w-\bar u|=|u-\bar w|$. The identity
$$
(z-u)(w-\bar w)=(z-w)(u-\bar w)+(z-\bar w)(w-u)
$$
is checked by multiplying out, and $|w-\bar w|=2\operatorname{Im}w$. Hence the
numerator is at least $2\operatorname{Im}w\,|z-u|$, and
$$
\sinh\frac{d(z,w)+d(w,u)}2\ge\frac{|z-u|}{2\sqrt{\operatorname{Im}z\,\operatorname{Im}u}}
=\sinh\frac{d(z,u)}2.
$$
Since $\sinh$ is strictly increasing, the triangle inequality follows.
:::

The inequality for the four points $z,w,u,\bar w$ used in the proof is Ptolemy's
inequality ({prf:ref}`thm-ptolemy`(1)).

:::{prf:proposition} Distance and imaginary parts
:label: prop-hyperbolic-vertical-distance

Let $z,w\in\mathbb{H}$, and let $d$ be the hyperbolic distance.

1. If $\operatorname{Re}z=\operatorname{Re}w$, then
   $d(z,w)=|\log\operatorname{Im}z-\log\operatorname{Im}w|$. So for every real number
   $a$ the map $\mathbb{R}\to\mathbb{H}$, $t\mapsto a+ie^t$, preserves distances.
1. In general $|\log\operatorname{Im}z-\log\operatorname{Im}w|\le d(z,w)$; that
   is,
   $$
   e^{-d(z,w)}\operatorname{Im}w\le\operatorname{Im}z\le e^{d(z,w)}\operatorname{Im}w.
   $$
:::

:::{prf:proof}
Let $s=\log\operatorname{Im}z-\log\operatorname{Im}w$. By
{prf:ref}`prop-hyperbolic-distance-formulas`(2),
$$
\cosh d(z,w)=\frac{(\operatorname{Re}z-\operatorname{Re}w)^2}{2\operatorname{Im}z\,\operatorname{Im}w}
+\frac12\Bigl(\frac{\operatorname{Im}z}{\operatorname{Im}w}+\frac{\operatorname{Im}w}{\operatorname{Im}z}\Bigr)
=\frac{(\operatorname{Re}z-\operatorname{Re}w)^2}{2\operatorname{Im}z\,\operatorname{Im}w}+\cosh s.
$$
So $\cosh d(z,w)\ge\cosh s$, with equality if $\operatorname{Re}z=\operatorname{Re}w$.
Since $\cosh$ is strictly increasing on $[0,\infty)$, both parts follow.
:::

:::{prf:theorem} Hyperbolic discs are Euclidean discs
:label: thm-hyperbolic-discs

Let $z=x+iy\in\mathbb{H}$ and $r>0$. Let $d$ be the hyperbolic distance, and let
$c=x+iy\cosh r$ and $\rho=y\sinh r$. Then
$$
\{w\in\mathbb{H}:d(z,w)<r\}=\{w\in\mathbb{C}:|w-c|<\rho\},
$$
and the same holds with $\le$ and with $=$ in place of both signs $<$. So the
hyperbolic discs, closed discs, and circles with centre $z$ and radius $r$ are
the Euclidean ones with centre $c$ and radius $\rho$.
:::

:::{prf:proof}
Let $w\in\mathbb{H}$, let $v=\operatorname{Im}w$, and let $D=d(z,w)$. Then
$|w-z|^2=2yv(\cosh D-1)$ by {prf:ref}`prop-hyperbolic-distance-formulas`(2).
Since $c=z+iy(\cosh r-1)$,
$$
\begin{aligned}
|w-c|^2&=|w-z|^2-2y(\cosh r-1)(v-y)+y^2(\cosh r-1)^2\\
&=2yv(\cosh D-\cosh r)+y^2(\cosh^2r-1)\\
&=\rho^2+2yv(\cosh D-\cosh r).
\end{aligned}
$$
So $|w-c|$ is less than, equal to, or greater than $\rho$ according as $D$ is less
than, equal to, or greater than $r$. Moreover, every $w\in\mathbb{C}$ with
$|w-c|\le\rho$ lies in $\mathbb{H}$, since
$\operatorname{Im}w\ge y\cosh r-y\sinh r=ye^{-r}>0$.
:::

:::{prf:example}
:label: ex-hyperbolic-distances

1. We have $\cosh\log2=5/4$ and $\sinh\log2=3/4$. So the hyperbolic disc with
   centre $i$ and radius $\log2$ is the Euclidean disc with centre $5i/4$ and radius
   $3/4$ ({prf:ref}`thm-hyperbolic-discs`). Its lowest and highest points are
   $i/2$ and $2i$, at distance $\log2$ from $i$
   ({prf:ref}`prop-hyperbolic-vertical-distance`(1)). The hyperbolic centre
   lies below the Euclidean one.
1. Let $a$ and $y$ be real numbers with $y>0$. Then
   $d(yi,a+yi)=2\operatorname{arsinh}(|a|/(2y))$. This tends to $0$ as $y\to\infty$ and
   to infinity as $y\to0$, if $a\ne0$. For $y=1$ and $a=n\in\{1,2,\dots\}$ it is
   $2\operatorname{arsinh}(n/2)$, which differs from $2\log n$ by a bounded amount.
:::

:::{prf:proposition} Topology and completeness
:label: prop-hyperbolic-topology

1. The topology of the hyperbolic distance is the topology of $\mathbb{H}$ as a
   subspace of $\mathbb{C}$.
1. The closed discs $\{w\in\mathbb{H}:d(z,w)\le r\}$ of the hyperbolic plane
   are compact. In other words, the hyperbolic plane is a proper metric space. So
   its closed bounded subsets are compact, and it is complete.
:::

:::{prf:proof}
(1) The hyperbolic discs of positive radius are Euclidean open discs
({prf:ref}`thm-hyperbolic-discs`), and they form a base of the topology of the
hyperbolic distance ({prf:ref}`prop-metric-balls`). Hence every open set of
this topology is open in $\mathbb{C}$. Conversely let $U\subseteq\mathbb{H}$ be
open in $\mathbb{C}$ and $z=x+iy\in U$. By {prf:ref}`thm-hyperbolic-discs` the
points $w$ with $d(z,w)<r$ satisfy
$$
|w-z|<y(\cosh r-1)+y\sinh r=y(e^r-1),
$$
and the right-hand side tends to $0$ with $r$. So $U$ contains the hyperbolic disc
with centre $z$ and radius $r$ if $r$ is small.

(2) By (1) and {prf:ref}`thm-hyperbolic-discs`, a closed hyperbolic disc of
positive radius is a closed Euclidean disc, with the same topology, so it is
compact; a disc of radius $0$ is a point. The other claims hold in every proper
metric space ({prf:ref}`thm-heine-borel` and
{prf:ref}`prop-compact-balls-complete`).
:::

% history

The metric of this page is older than its use as a model of non-Euclidean geometry. In his memoir of 1868 on
the spaces of constant curvature, Beltrami obtained a linear element of the form
$R\sqrt{d\eta_1^2+\dots+d\eta_{n-1}^2+d\eta^2}/\eta$ for the space of $n$ dimensions and constant negative curvature, and noted that Liouville
had given it before in the case of two dimensions (pp. 361–362 of {cite}`Beltrami1869`). For two dimensions this is
the metric of the half-plane. Beltrami showed in the same memoir that the geometry of these
spaces agrees with the non-Euclidean geometry of Lobachevsky and Bolyai (pp. 368–370 of {cite}`Beltrami1869`).

That geometry had been developed on an axiomatic basis, by Gauss, who did not publish his results, and by János Bolyai and Lobachevsky, whose
works appeared in 1832 and in 1829 (Section 2 of {cite}`CannonFloydKenyonParry1997`, pp. 9–10 of {cite}`Milnor1982`).

Poincaré met the half-plane in the theory of automorphic functions. In a note of 1881 on Kleinian groups he used the
half-space above a plane, with spheres centred on the plane as its planes and half the logarithm of a cross-ratio as
the distance, and remarked that the theorems of Lobachevsky then hold {cite:p}`Poincare1881`. In the memoir of 1882 on Fuchsian groups the length of a
curve in the half-plane is the integral of $|dz|/y$ and the area of a figure that of $dx\,dy/y^2$; circles keep their
name, but their centre is the point at constant distance from them (Section II of {cite}`Poincare1882`). {prf:ref}`thm-hyperbolic-discs` makes this precise.

The formulas of {prf:ref}`prop-hyperbolic-distance-formulas` are in the lecture notes of Katok, where the
distance is defined by the length of curves (Theorem 3.5 of {cite}`Katok2010`). A survey of five models of the hyperbolic plane and of
hyperbolic space is given by Cannon, Floyd, Kenyon, and Parry {cite:p}`CannonFloydKenyonParry1997`. That the hyperbolic and the Euclidean distance
of the half-plane give the same topology is an exercise in Voight's book (Exercise 33.1 of {cite}`Voight2021`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the file
`Metric.lean` (Yury Kudryashov) of the folder
`Mathlib/Analysis/Complex/UpperHalfPlane`, where the distance is defined by the formula of
{prf:ref}`def-hyperbolic-plane`. That the distance induces the usual topology
and that the hyperbolic plane is a proper metric space
({prf:ref}`prop-hyperbolic-topology`) are unnamed instances in this file.
