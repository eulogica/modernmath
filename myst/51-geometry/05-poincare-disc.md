---
description: "The Poincaré disc model of the hyperbolic plane: formulas for the distance, the Cayley transform, isometries, lengths of curves, and holomorphic maps."
---

(sec-poincare-disc)=
# The Poincaré disc

The Poincaré disc is a second model of the hyperbolic plane. Its points are the complex
numbers of absolute value less than $1$, and the distance of $z$ from the centre $0$ is
$\log\frac{1+|z|}{1-|z|}$. An explicit map, the Cayley transform
({prf:ref}`thm-cayley-transform-disc`), identifies it with the upper half-plane.

For example, the points $0,\tfrac12,\tfrac34,\tfrac78,\dots$, where each point is halfway
between the previous one and $1$, have the distances $0,\log3,\log7,\log15,\dots$ from $0$. So
the distance between consecutive points tends to $\log2$, although the points crowd together
near the boundary to our eyes. The unit circle is infinitely far away.

This page contains:

- {prf:ref}`def-poincare-disc`: the disc with the hyperbolic distance;
- {prf:ref}`prop-poincare-disc-formulas`: formulas for the hyperbolic functions of
  the distance;
- {prf:ref}`thm-cayley-transform-disc`: the Cayley transform is an isometry from the
  upper half-plane to the disc;
- {prf:ref}`cor-poincare-disc-topology`: topology and completeness;
- {prf:ref}`thm-poincare-disc-isometries`: the isometries of the disc;
- {prf:ref}`cor-half-plane-automorphisms`: the automorphisms of the upper half-plane
  are the Möbius transformations;
- {prf:ref}`def-hyperbolic-length`, {prf:ref}`prop-hyperbolic-length-invariance`,
  and {prf:ref}`thm-hyperbolic-least-length`: the length of a curve, and the distance as the
  least length;
- {prf:ref}`thm-holomorphic-maps-hyperbolic-distance`: holomorphic maps do not increase
  the hyperbolic distance;
- {prf:ref}`ex-poincare-disc`: a sequence of points, and a map that shortens all distances
  and has no fixed point.

The lines of the disc are determined on [](#sec-lines-poincare-disc). The Schwarz lemma and
the automorphisms of the disc, on which this page rests, are treated on
[](#sec-schwarz-lemma).

Throughout, $\mathbb{D}=\{z\in\mathbb{C}:|z|<1\}$ is the open unit disc, and
$\mathbb{H}=\{z\in\mathbb{C}:\operatorname{Im}z>0\}$ is the upper half-plane. We write $d$ for the
hyperbolic distance of both. The function
$\operatorname{artanh}t=\frac12\log\frac{1+t}{1-t}$, for $-1<t<1$, is the inverse function of
$\tanh\colon\mathbb{R}\to(-1,1)$. The curvature is $-1$, as for the upper half-plane. Half of the
distance defined here is also in use as the hyperbolic distance of the disc, and then the curvature
is $-4$.

:::{prf:definition} Poincaré disc
:label: def-poincare-disc

The *hyperbolic distance* of $z,w\in\mathbb{D}$ is the real number
$$
d(z,w)=2\operatorname{artanh}p(z,w),\qquad p(z,w)=\left|\frac{z-w}{1-\bar wz}\right|.
$$
Here $0\le p(z,w)<1$ is the pseudo-hyperbolic distance. The *Poincaré disc*, or the
*disc model* of the hyperbolic plane, is the set $\mathbb{D}$ with the hyperbolic distance.
:::

:::{prf:proposition} Formulas for the distance in the disc
:label: prop-poincare-disc-formulas

Let $z,w\in\mathbb{D}$.

1. We have
   $$
   \sinh\frac{d(z,w)}2=\frac{|z-w|}{\sqrt{(1-|z|^2)(1-|w|^2)}},\quad
   \tanh\frac{d(z,w)}2=\left|\frac{z-w}{1-\bar wz}\right|,
   $$
   and
   $$
   \cosh\frac{d(z,w)}2=\frac{|1-\bar wz|}{\sqrt{(1-|z|^2)(1-|w|^2)}}.
   $$
1. We have
   $$
   \cosh d(z,w)=1+\frac{2|z-w|^2}{(1-|z|^2)(1-|w|^2)}.
   $$
1. We have
   $$
   d(z,w)=\log\frac{|1-\bar wz|+|z-w|}{|1-\bar wz|-|z-w|},\qquad
   d(0,z)=\log\frac{1+|z|}{1-|z|}.
   $$
1. If $w$ is fixed and $z\ne w$ tends to $w$, then $d(z,w)/|z-w|$ tends to $2/(1-|w|^2)$.
:::

:::{prf:proof}
Let $p=p(z,w)$ and $d=d(z,w)$, so that $p=\tanh(d/2)$. By
{prf:ref}`prop-pseudo-hyperbolic-distance`(1),
$$
\cosh^2\frac d2=\frac1{1-\tanh^2(d/2)}=\frac1{1-p^2}=\frac{|1-\bar wz|^2}{(1-|z|^2)(1-|w|^2)}.
$$
This gives the formula for the hyperbolic cosine, and the one for the hyperbolic sine follows since
$\sinh(d/2)=p\cosh(d/2)$. Item (2) follows from $\cosh d=1+2\sinh^2(d/2)$, and (3) from
$2\operatorname{artanh}p=\log\frac{1+p}{1-p}$. For (4), $p(z,w)/|z-w|=1/|1-\bar wz|$ tends to
$1/(1-|w|^2)$, and $\operatorname{artanh}(p)/p$ tends to $1$ as $p$ tends to $0$.
:::

:::{prf:theorem} Cayley transform
:label: thm-cayley-transform-disc

Let $z_0\in\mathbb{H}$, and for $z\in\mathbb{H}$ let
$$
C(z)=\frac{z-z_0}{z-\bar z_0}.
$$

1. The map $C$ is a bijective holomorphic map from $\mathbb{H}$ to $\mathbb{D}$ with $C(z_0)=0$, and its
   inverse $C^{-1}(y)=(z_0-\bar z_0y)/(1-y)$ is holomorphic.
1. For all $z,w\in\mathbb{H}$ we have $d(C(z),C(w))=d(z,w)$. So the hyperbolic distance of $\mathbb{D}$ is
   a distance, and $C$ is an isometry from the upper half-plane to the Poincaré disc.

For $z_0=i$ the two maps are $z\mapsto(z-i)/(z+i)$ and $y\mapsto i(1+y)/(1-y)$.
:::

:::{prf:proof}
(1) For $z\in\mathbb{C}$ we have
$|z-\bar z_0|^2-|z-z_0|^2=(\operatorname{Im}z+\operatorname{Im}z_0)^2-(\operatorname{Im}z-\operatorname{Im}z_0)^2$,
so
$$
|z-\bar z_0|^2-|z-z_0|^2=4\operatorname{Im}z\,\operatorname{Im}z_0.
$$
If $\operatorname{Im}z>0$, this is positive, and $|C(z)|<1$. Conversely let $y\in\mathbb{D}$. The equation
$y(z-\bar z_0)=z-z_0$ has the unique solution $z=(z_0-\bar z_0y)/(1-y)$ in $\mathbb{C}$. It is not
$\bar z_0$, since the equation would then give $\bar z_0=z_0$. So $|z-z_0|=|y|\,|z-\bar z_0|<|z-\bar z_0|$, and
the formula above shows that $\operatorname{Im}z>0$. Both maps are holomorphic.

(2) By multiplying out, we find
$$
C(z)-C(w)=\frac{(z_0-\bar z_0)(z-w)}{(z-\bar z_0)(w-\bar z_0)},\qquad
1-\overline{C(w)}\,C(z)=\frac{(z_0-\bar z_0)(\bar w-z)}{(z-\bar z_0)(\bar w-z_0)}.
$$
Since $|w-\bar z_0|=|\bar w-z_0|$, the quotient of the two has the absolute value
$|z-w|/|z-\bar w|$. By {prf:ref}`prop-poincare-disc-formulas`(1) and
{prf:ref}`prop-hyperbolic-distance-formulas`(1) this says that
$$
\tanh\frac{d(C(z),C(w))}2=\tanh\frac{d(z,w)}2,
$$
and $\tanh$ is injective. Since $C$ is bijective and $d$ is a distance on $\mathbb{H}$ by
{prf:ref}`thm-hyperbolic-distance`, it is one on $\mathbb{D}$.
:::

:::{prf:corollary} Topology and completeness of the disc
:label: cor-poincare-disc-topology

The topology of the hyperbolic distance of $\mathbb{D}$ is the topology of $\mathbb{D}$ as a subspace of
$\mathbb{C}$. The closed discs $\{w\in\mathbb{D}:d(z,w)\le r\}$ are compact, and the Poincaré disc is
complete.
:::

:::{prf:proof}
By {prf:ref}`prop-hyperbolic-topology` the statements hold for $\mathbb{H}$. The Cayley transform
$C\colon\mathbb{H}\to\mathbb{D}$ is an isometry. It is also a homeomorphism for the topologies of $\mathbb{H}$ and
$\mathbb{D}$ as subspaces of $\mathbb{C}$, since $C$ and $C^{-1}$ are continuous. So the statements hold for
$\mathbb{D}$.
:::

:::{prf:theorem} Isometries of the Poincaré disc
:label: thm-poincare-disc-isometries

Let $f\colon\mathbb{D}\to\mathbb{D}$ be a map that preserves the hyperbolic distance. Then there are unique
$a\in\mathbb{D}$ and $u\in\mathbb{C}$ with $|u|=1$ such that one of the following holds:
$$
f(z)=u\,\frac{z-a}{1-\bar az}\ \text{ for all }z\in\mathbb{D},\qquad\text{or}\qquad
f(z)=u\,\frac{\bar z-a}{1-\bar a\bar z}\ \text{ for all }z\in\mathbb{D}.
$$
Conversely, all these maps preserve the hyperbolic distance. In particular $f$ is bijective. The maps of the
first kind are holomorphic, and they are the automorphisms of $\mathbb{D}$. Those of the second kind are not
holomorphic.
:::

:::{prf:proof}
The maps of the first kind are the automorphisms of $\mathbb{D}$ by
{prf:ref}`thm-disc-automorphisms`(1). They preserve $p$ by
{prf:ref}`prop-pseudo-hyperbolic-distance`(2), hence $d$. The conjugation $z\mapsto\bar z$ preserves $p$ by
the formula for $p$. The maps of the second kind are the compositions of the conjugation with an automorphism, so they
preserve $d$ and are bijective. If $z\mapsto k(\bar z)$ were holomorphic for an automorphism $k$, then so would be
$z\mapsto\bar z$, by composition with $k^{-1}$. This is false. So no map is of both kinds, and $a$ and $u$ are
unique by {prf:ref}`thm-disc-automorphisms`(1).

Let $f$ preserve $d$, let $b=f(0)$, and let $g=\varphi_b\circ f$, where $\varphi_b(z)=(z-b)/(1-\bar bz)$. Then $g$
preserves $d$ and $p$, and $g(0)=0$. So $|g(z)|=p(g(z),0)=p(z,0)=|z|$ for all $z\in\mathbb{D}$. The formula for
$\sinh(d/2)$ in {prf:ref}`prop-poincare-disc-formulas`(1) now shows that $|g(z)-g(w)|=|z-w|$ for all
$z,w\in\mathbb{D}$. Since $|z-w|^2=|z|^2+|w|^2-2\operatorname{Re}(\bar wz)$, we obtain
$$
\operatorname{Re}\bigl(\overline{g(w)}\,g(z)\bigr)=\operatorname{Re}(\bar wz)\quad\text{for all }z,w\in\mathbb{D}.
$$
Since $|g(1/2)|=1/2$, there is $v\in\mathbb{C}$ with $|v|=1$ and $g(1/2)=v/2$. The map $h(z)=\bar vg(z)$ satisfies the
same equation, and $h(1/2)=1/2$. For $w=1/2$ the equation says that $\operatorname{Re}h(z)=\operatorname{Re}z$. Since
$|h(z)|=|z|$, the number $h(z)$ is $z$ or $\bar z$. In particular $h(i/2)$ is $i/2$ or $-i/2$. For $w=i/2$ the
equation says that $\operatorname{Im}h(z)=\operatorname{Im}z$ for all $z$ in the first case, and
$\operatorname{Im}h(z)=-\operatorname{Im}z$ for all $z$ in the second case. So $h$ is the identity map or the
conjugation. By {prf:ref}`prop-disc-moebius`(2), $f(z)=\varphi_{-b}(vh(z))$. This is $k(z)$ or $k(\bar z)$
for the automorphism $k(z)=\varphi_{-b}(vz)$.
:::

:::{prf:corollary} Automorphisms of the upper half-plane
:label: cor-half-plane-automorphisms

Let $f\colon\mathbb{H}\to\mathbb{H}$ be a bijective holomorphic map whose inverse is holomorphic. Then there are
$a,b,c,d\in\mathbb{R}$ with $ad-bc>0$ and
$$
f(z)=\frac{az+b}{cz+d}\quad\text{for all }z\in\mathbb{H}.
$$
Conversely, all these maps are bijective holomorphic maps from $\mathbb{H}$ to itself with holomorphic inverse.
:::

:::{prf:proof}
Let $C\colon\mathbb{H}\to\mathbb{D}$ be a Cayley transform. By {prf:ref}`thm-cayley-transform-disc`, $f$ is a
bijective holomorphic map with holomorphic inverse if and only if $C\circ f\circ C^{-1}$ is an automorphism of
$\mathbb{D}$. By {prf:ref}`thm-poincare-disc-isometries` this holds if and only if $C\circ f\circ C^{-1}$ is
holomorphic and preserves the distance of $\mathbb{D}$, that is, if and only if $f$ is holomorphic and preserves the
distance of $\mathbb{H}$. By {prf:ref}`thm-isometry-group-hyperbolic-plane`(2) these are the maps of the
corollary.
:::

:::{prf:definition} Hyperbolic length
:label: def-hyperbolic-length

Let $a\le b$ be real numbers. The *hyperbolic length* of a continuously differentiable curve $\gamma$ on
$[a,b]$ is the real number
$$
L(\gamma)=\int_a^b\frac{2|\gamma'(t)|}{1-|\gamma(t)|^2}\,dt\quad\text{for }\gamma\colon[a,b]\to\mathbb{D},
$$
$$
L(\gamma)=\int_a^b\frac{|\gamma'(t)|}{\operatorname{Im}\gamma(t)}\,dt\quad\text{for }\gamma\colon[a,b]\to\mathbb{H}.
$$
:::

:::{prf:proposition} Invariance of the length
:label: prop-hyperbolic-length-invariance

1. If $f$ is an automorphism of $\mathbb{D}$ and $\gamma$ is a continuously differentiable curve in $\mathbb{D}$,
   then $L(f\circ\gamma)=L(\gamma)$.
1. If $C\colon\mathbb{H}\to\mathbb{D}$ is a Cayley transform and $\gamma$ is a continuously differentiable curve in
   $\mathbb{H}$, then $L(C\circ\gamma)=L(\gamma)$.
:::

:::{prf:proof}
By the chain rule $(f\circ\gamma)'(t)=f'(\gamma(t))\gamma'(t)$. So it is enough to show that for all $z$
$$
\frac{2|f'(z)|}{1-|f(z)|^2}=\frac2{1-|z|^2}\qquad\text{and}\qquad\frac{2|C'(z)|}{1-|C(z)|^2}=\frac1{\operatorname{Im}z}.
$$
The first equation holds by {prf:ref}`thm-schwarz-pick-equality`. Let $C(z)=(z-z_0)/(z-\bar z_0)$. Then
$C'(z)=(z_0-\bar z_0)/(z-\bar z_0)^2$, so $2|C'(z)|=4\operatorname{Im}z_0/|z-\bar z_0|^2$. By the first formula in the proof
of {prf:ref}`thm-cayley-transform-disc`,
$1-|C(z)|^2=4\operatorname{Im}z\,\operatorname{Im}z_0/|z-\bar z_0|^2$. The quotient is $1/\operatorname{Im}z$.
:::

:::{prf:theorem} Distance as least length
:label: thm-hyperbolic-least-length

Let $X$ be $\mathbb{D}$ or $\mathbb{H}$, and let $z,w\in X$. Every continuously differentiable curve $\gamma$ in $X$
from $z$ to $w$ has length $L(\gamma)\ge d(z,w)$, and there is such a curve with $L(\gamma)=d(z,w)$.
:::

:::{prf:proof}
A Cayley transform preserves distances and lengths ({prf:ref}`thm-cayley-transform-disc` and
{prf:ref}`prop-hyperbolic-length-invariance`(2)), so we may assume that $X=\mathbb{D}$. Automorphisms of
$\mathbb{D}$ preserve distances and lengths too, and one of them takes $z$ to $0$
({prf:ref}`thm-poincare-disc-isometries`, {prf:ref}`prop-hyperbolic-length-invariance`(1), and
{prf:ref}`thm-disc-automorphisms`(3)). So we may assume that $z=0$. Let $w=ru$ with $0\le r<1$ and $|u|=1$.

Let $\gamma\colon[a,b]\to\mathbb{D}$ be a continuously differentiable curve from $0$ to $w$, and let
$s(t)=\operatorname{Re}(\bar u\gamma(t))$. Then $s(a)=0$, $s(b)=r$, $|s(t)|\le|\gamma(t)|$, and
$|s'(t)|\le|\gamma'(t)|$. So
$$
L(\gamma)\ge\int_a^b\frac{2s'(t)}{1-s(t)^2}\,dt=\left[\log\frac{1+s(t)}{1-s(t)}\right]_a^b=\log\frac{1+r}{1-r}=d(0,w)
$$
by {prf:ref}`prop-poincare-disc-formulas`(3). For the curve $\gamma(t)=tu$ on $[0,r]$ both sides are equal.
:::

:::{prf:theorem} Holomorphic maps and hyperbolic distance
:label: thm-holomorphic-maps-hyperbolic-distance

Let each of $X$ and $Y$ be $\mathbb{D}$ or $\mathbb{H}$, and let $f\colon X\to Y$ be a holomorphic map.

1. We have $d(f(z),f(w))\le d(z,w)$ for all $z,w\in X$.
1. We have $L(f\circ\gamma)\le L(\gamma)$ for every continuously differentiable curve $\gamma$ in $X$.
1. If $d(f(z),f(w))=d(z,w)$ for some $z,w\in X$ with $z\ne w$, then $f$ is an isometry from $X$ onto $Y$.
:::

:::{prf:proof}
Cayley transforms are holomorphic isometries with holomorphic inverse, and they preserve the lengths of curves. So we may assume
that $X=Y=\mathbb{D}$. Since $\operatorname{artanh}$ is increasing, (1) is {prf:ref}`thm-schwarz-pick`(1). For (2) we
multiply the inequality in {prf:ref}`thm-schwarz-pick`(2) at the point $\gamma(t)$ by $2|\gamma'(t)|$ and integrate. Under
the hypothesis of (3), $f$ is an automorphism of $\mathbb{D}$ by {prf:ref}`thm-schwarz-pick-equality`, and it is an
isometry by {prf:ref}`thm-poincare-disc-isometries`.
:::

:::{prf:example}
:label: ex-poincare-disc

1. Let $x_n=1-2^{-n}$ for $n=0,1,2,\dots$. By {prf:ref}`prop-poincare-disc-formulas`(3),
   $$
   d(0,x_n)=\log\frac{2-2^{-n}}{2^{-n}}=\log(2^{n+1}-1),\quad
   d(x_n,x_{n+1})=\log\frac{2^{n+2}-1}{2^{n+1}-1},
   $$
   and the last number tends to $\log2$. For the second formula, the curve $\gamma(t)=t$ has length $d(0,x)$ on $[0,x]$ for
   $0\le x<1$, by the proof of {prf:ref}`thm-hyperbolic-least-length`, so
   $d(x_n,x_{n+1})\le d(0,x_{n+1})-d(0,x_n)$, and the other inequality is the triangle inequality.
1. The map $f(z)=z+i$ of $\mathbb{H}$ to itself is holomorphic, and it is not surjective. By
   {prf:ref}`thm-holomorphic-maps-hyperbolic-distance` it shortens the distance of any two distinct points. For example, if
   $y>1$, the points $i$ and $yi$ have the distance $\log y$, and their images $2i$ and $(y+1)i$ have the distance
   $\log\frac{y+1}2$. The map has no fixed point, although $\mathbb{H}$ is complete.
:::

% history

In his lecture of 1854 on the foundations of geometry, published in 1868, Riemann gave the line element of the
spaces of constant curvature $\alpha$ (Part II, Section 4 of {cite}`Riemann1868`). It is $\sqrt{\sum dx^2}$ divided by
$1+\frac\alpha4\sum x^2$. For $\alpha=-1$ and two variables $x=2\xi$ and
$y=2\eta$ this is $2\sqrt{d\xi^2+d\eta^2}/(1-\xi^2-\eta^2)$, the integrand of {prf:ref}`def-hyperbolic-length` on the disc.
Riemann gave this form without proof. Beltrami derived it in 1868 for negative curvature and any number of variables, from a form with polar coordinates
(pp. 359–360, equation (19) of {cite}`Beltrami1869`).

Poincaré came to the models that bear his name in his work on Fuchsian functions (Section 2, p. 63 of {cite}`CannonFloydKenyonParry1997`).
In his paper of 1882 on Fuchsian groups he works in the upper half-plane, with the integral of {prf:ref}`def-hyperbolic-length`
(Section II of {cite}`Poincare1882`). Pick refers to
the first pages of this paper as probably the first use of such a metric in the theory of functions (p. 1 of {cite}`Pick1915`).

{prf:ref}`thm-holomorphic-maps-hyperbolic-distance` is due to Pick, in a paper dated February 1915. He states it for holomorphic maps from
one region bounded by a circle or a line into another, for distances, line elements, and lengths of curves, with the case of
equality (p. 2 of {cite}`Pick1915`).

The page follows the survey of Beardon and Minda (Section 2 of {cite}`BeardonMinda2007`), Voight's book (Section 33.7 of {cite}`Voight2021`), and
Krantz's book (Section 2.3 of {cite}`Krantz2006`). Beardon and Minda define the distance as the least length of a curve and derive the formula of
{prf:ref}`def-poincare-disc` from it, as Katok does for the upper half-plane (Section 2 and Theorem 3.5 of {cite}`Katok2010`). Here the formula comes first.

% formalisation-note

The Poincaré disc is formalised in Tau Ceti (the Tau Ceti contributors), in the subfolders `Hyperbolic` and
`Poincare` of the folder `TauCeti/Analysis/Complex/Conformal`. The hyperbolic distance
of the disc is there half of the distance of this page, so its curvature is $-4$. The files on the half-plane are in the
folder `TauCeti/Analysis/Complex/UpperHalfPlane`: the Cayley transform is in `DiscCoordinate.lean`, and the
distance as the least length is in the subfolder `Riemannian`. That the Cayley transform is an isometry between the two models
is not among the declarations linked here.
