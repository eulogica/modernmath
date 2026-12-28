---
description: "The isometries of the hyperbolic plane are the Möbius transformations with real coefficients and their conjugates: PGL(2,R), and the elliptic, parabolic, and hyperbolic types."
---

(sec-isometries-hyperbolic-plane)=
# Isometries of the hyperbolic plane

The isometries of the hyperbolic plane are the Möbius transformations
$z\mapsto(az+b)/(cz+d)$ of the upper half-plane with real coefficients and
$ad-bc>0$, and the maps $z\mapsto(a\bar z+b)/(c\bar z+d)$ with real coefficients
and $ad-bc<0$ ({prf:ref}`thm-isometry-group-hyperbolic-plane`). So the group of
isometries is the group $\operatorname{PGL}_2(\mathbb{R})$ of invertible real
$2\times2$ matrices up to scalar factors.

For example, the translation $z\mapsto z+1$, the dilation $z\mapsto2z$, and the
inversion $z\mapsto-1/z$ preserve the hyperbolic distance, although the last two
do not preserve the Euclidean one. They are examples of the three types of
isometries that preserve the orientation: the first has no fixed point but moves points at a large
height by an arbitrarily small distance, the second moves every point by at least
$\log2$, and the third has the fixed point $i$.

This page contains:

- {prf:ref}`def-moebius-half-plane`: the transformation of the upper
  half-plane given by a matrix;
- {prf:ref}`prop-moebius-action`: the action of
  $\operatorname{GL}_2(\mathbb{R})$ on the upper half-plane;
- {prf:ref}`thm-moebius-isometries`: these transformations are isometries;
- {prf:ref}`ex-moebius-half-plane`: translations, dilations, rotations, and
  a reflection;
- {prf:ref}`prop-half-plane-transitivity`: transitivity on points and on
  pairs of points with the same distance;
- {prf:ref}`thm-isometry-group-hyperbolic-plane`: the group of isometries;
- {prf:ref}`def-elliptic-parabolic-hyperbolic`: elliptic, parabolic, and
  hyperbolic matrices;
- {prf:ref}`thm-classification-half-plane-isometries`: fixed points and
  normal forms of the three types;
- {prf:ref}`prop-hyperbolic-displacement`: the distance by which a point
  is moved.

Throughout, $\mathbb{H}$ is the upper half-plane with the hyperbolic distance $d$
of {prf:ref}`def-hyperbolic-plane`. The group
$\operatorname{SL}_2(\mathbb{R})$ consists of the real $2\times2$ matrices of
determinant $1$, and $\operatorname{SO}(2)$ is its subgroup of rotation matrices.
The groups $\operatorname{PGL}_2(\mathbb{R})$ and
$\operatorname{PSL}_2(\mathbb{R})$ are the quotients of
$\operatorname{GL}_2(\mathbb{R})$ by the scalar matrices and of
$\operatorname{SL}_2(\mathbb{R})$ by $\{1,-1\}$. Discrete subgroups of
$\operatorname{SL}_2(\mathbb{R})$ and their actions on $\mathbb{H}$ are treated in
{prf:ref}`prop-discrete-subgroups-half-plane`.

:::{prf:definition} Möbius transformations of the upper half-plane
:label: def-moebius-half-plane

Let
$$
g=\begin{pmatrix}a&b\\c&d\end{pmatrix}
$$
be an invertible real matrix. For $z\in\mathbb{H}$ let
$$
gz=\frac{az+b}{cz+d}\quad\text{if }\det g>0,\qquad
gz=\frac{a\bar z+b}{c\bar z+d}\quad\text{if }\det g<0.
$$
The map $z\mapsto gz$ is the *transformation of the upper half-plane* given by
$g$. If $\det g>0$, it is a *Möbius transformation* of $\mathbb{H}$.
:::

The denominators are not zero, since $c$ and $d$ are real and not both zero and $z$
is not real.

:::{prf:proposition} The action on the upper half-plane
:label: prop-moebius-action

Let $g=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ and $h$ be invertible real matrices and
$z\in\mathbb{H}$.

1. We have
   $$
   \operatorname{Im}(gz)=\frac{|\det g|\operatorname{Im}z}{|cz+d|^2}.
   $$
   In particular $gz\in\mathbb{H}$.
1. We have $g(hz)=(gh)z$, and the identity matrix gives the identity map. So
   $\operatorname{GL}_2(\mathbb{R})$ acts on $\mathbb{H}$.
1. The matrix $g$ gives the identity map of $\mathbb{H}$ if and only if $g$ is a
   scalar matrix. So two invertible real matrices give the same transformation of
   $\mathbb{H}$ if and only if they are proportional, and
   $\operatorname{PGL}_2(\mathbb{R})$ acts faithfully on $\mathbb{H}$.
:::

:::{prf:proof}
For $z\in\mathbb{C}\setminus\mathbb{R}$ let $g*z=(az+b)/(cz+d)$. Since the entries of
$g$ are real, $g*\bar z=\overline{g*z}$. Moreover,
$$
g*z=\frac{(az+b)(c\bar z+d)}{|cz+d|^2},\qquad
\operatorname{Im}(g*z)=\frac{(ad-bc)\operatorname{Im}z}{|cz+d|^2}.
$$
For $z\in\mathbb{H}$ the point $gz$ is $g*z$ or $g*\bar z=\overline{g*z}$ according as
$\det g$ is positive or negative. This proves (1), and it shows that $gz$ is that
one of the two points $g*z$ and $\overline{g*z}$ that lies in $\mathbb{H}$.

(2) For $z\in\mathbb{C}\setminus\mathbb{R}$ the definition of $g*z$ says that
$$
g\begin{pmatrix}z\\1\end{pmatrix}=(cz+d)\begin{pmatrix}g*z\\1\end{pmatrix}.
$$
Applying this to $h$ and $z$, and then to $g$ and $h*z$, we see that
$gh\begin{pmatrix}z\\1\end{pmatrix}$ is a multiple of
$\begin{pmatrix}g*(h*z)\\1\end{pmatrix}$, so that $(gh)*z=g*(h*z)$. If
$z\in\mathbb{H}$, then $hz$ is $h*z$ or its conjugate, so $g(hz)$ is $g*(h*z)$ or its
conjugate, and so is $(gh)z$. Both points lie in $\mathbb{H}$, and hence they are
equal.

(3) Scalar matrices give the identity map. Conversely let $gz=z$ for all
$z\in\mathbb{H}$. If $\det g>0$, then $cz^2+(d-a)z-b=0$ for all $z\in\mathbb{H}$, so
$c=b=0$ and $a=d$. If $\det g<0$, then $c|z|^2+dz-a\bar z-b=0$ for all
$z\in\mathbb{H}$. The imaginary part of this equation gives $a+d=0$, and the real
part then says that $c|z|^2-2a\operatorname{Re}z-b=0$ for all $z\in\mathbb{H}$. So
$a=b=c=d=0$, which is impossible.
:::

:::{prf:theorem} Möbius transformations are isometries
:label: thm-moebius-isometries

Let $g$ be an invertible real $2\times2$ matrix. Then the hyperbolic distance
satisfies $d(gz,gw)=d(z,w)$ for all $z,w\in\mathbb{H}$.
:::

:::{prf:proof}
Let $g=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. Then
$$
\frac{az+b}{cz+d}-\frac{aw+b}{cw+d}=\frac{(ad-bc)(z-w)}{(cz+d)(cw+d)}.
$$
If $\det g>0$, the left-hand side is $gz-gw$; if $\det g<0$, it is the conjugate of
$gz-gw$. By {prf:ref}`prop-moebius-action`(1),
$$
\frac{|gz-gw|^2}{\operatorname{Im}(gz)\operatorname{Im}(gw)}
=\frac{|z-w|^2}{\operatorname{Im}z\,\operatorname{Im}w},
$$
and the hyperbolic distance is a function of this quotient
({prf:ref}`def-hyperbolic-plane`).
:::

:::{prf:example} Translations, dilations, rotations, and a reflection
:label: ex-moebius-half-plane

The following maps are isometries of $\mathbb{H}$ by
{prf:ref}`thm-moebius-isometries`.

1. For $b\in\mathbb{R}$ the translation $z\mapsto z+b$, given by the matrix
   $\begin{pmatrix}1&b\\0&1\end{pmatrix}$.
1. For $s\in\mathbb{R}$ the dilation $z\mapsto e^sz$, given by the matrix
   $\begin{pmatrix}e^{s/2}&0\\0&e^{-s/2}\end{pmatrix}$.
1. For $\varphi\in\mathbb{R}$ the map given by
   $$
   k_\varphi=\begin{pmatrix}\cos\varphi&\sin\varphi\\-\sin\varphi&\cos\varphi\end{pmatrix}.
   $$
   It fixes $i$, and its derivative at $i$ is $(\cos\varphi-i\sin\varphi)^{-2}=e^{2i\varphi}$. So it
   turns the directions at $i$ by the angle $2\varphi$, and $k_\varphi$ is called a
   *rotation* about $i$. For $\varphi=\pi/2$ it is the inversion $z\mapsto-1/z$, a
   half-turn.
1. The map $z\mapsto-\bar z$, given by the matrix
   $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$, whose fixed points are those of the
   imaginary half-line.
:::

:::{prf:proposition} Transitivity on pairs of points
:label: prop-half-plane-transitivity

Let $\operatorname{SL}_2(\mathbb{R})$ act on $\mathbb{H}$ by Möbius transformations.

1. For all $z,w\in\mathbb{H}$ there is $g\in\operatorname{SL}_2(\mathbb{R})$ with
   $gz=w$. The matrices $g\in\operatorname{SL}_2(\mathbb{R})$ with $gi=i$ are those of
   $\operatorname{SO}(2)$.
1. Let $z,w,z',w'\in\mathbb{H}$ with $d(z,w)=d(z',w')$ for the hyperbolic distance.
   Then there is $g\in\operatorname{SL}_2(\mathbb{R})$ with $gz=z'$ and $gw=w'$. If
   $z\ne w$, it is unique up to its sign.
:::

:::{prf:proof}
(1) If $z=x+iy\in\mathbb{H}$, the matrix
$$
\frac1{\sqrt y}\begin{pmatrix}y&x\\0&1\end{pmatrix}
$$
has determinant $1$ and takes $i$ to $z$. So every point can be moved to $i$, and
from there to every other point. For
$g=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\operatorname{SL}_2(\mathbb{R})$ the
equation $gi=i$ says that $ai+b=di-c$; that is, $a=d$ and $b=-c$. Then $a^2+b^2=1$, and
$g$ is a rotation matrix.

(2) Let $t=d(z,w)$. It is enough to find $g\in\operatorname{SL}_2(\mathbb{R})$ with
$gz=i$ and $gw=ie^t$; the claim follows by applying this to both pairs. By (1) we may
assume that $z=i$. The function $\varphi\mapsto\operatorname{Re}(k_\varphi w)$ is
continuous. Its value at $0$ is $\operatorname{Re}w$, and its value at $\pi/2$ is
$\operatorname{Re}(-1/w)=-\operatorname{Re}w/|w|^2$. So there is $\varphi$ with
$\operatorname{Re}(k_\varphi w)=0$. By
{prf:ref}`prop-hyperbolic-vertical-distance`(1) and
{prf:ref}`thm-moebius-isometries` we have $k_\varphi w=ie^t$ or
$k_\varphi w=ie^{-t}$. In the second case $k_{\varphi+\pi/2}w=-1/(ie^{-t})=ie^t$.

For the uniqueness it is enough, by what has been shown, to consider
$h\in\operatorname{SL}_2(\mathbb{R})$ with $hi=i$ and $h(ie^t)=ie^t$, where $t>0$. By (1) it has
the form $h=\begin{pmatrix}a&b\\-b&a\end{pmatrix}$, and with $r=e^t$ the second equation
says that $air+b=ir(a-bir)=air+br^2$. Since $r\ne1$, it follows that $b=0$, and
$h=1$ or $h=-1$.
:::

:::{prf:theorem} Isometry group of the hyperbolic plane
:label: thm-isometry-group-hyperbolic-plane

Let $f\colon\mathbb{H}\to\mathbb{H}$ be a map that preserves the hyperbolic distance.

1. There is an invertible real $2\times2$ matrix $g$ with $f(z)=gz$ for all
   $z\in\mathbb{H}$, and $g$ is unique up to a scalar factor. In particular $f$ is
   bijective, and the group of isometries of the hyperbolic plane is
   $\operatorname{PGL}_2(\mathbb{R})$.
1. The map $f$ is holomorphic if and only if $\det g>0$. The holomorphic isometries
   form a subgroup of index two, and it is $\operatorname{PSL}_2(\mathbb{R})$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-half-plane-transitivity`(2) there is
$h\in\operatorname{SL}_2(\mathbb{R})$ with $hf(i)=i$ and $hf(2i)=2i$. The map
$f_1(z)=hf(z)$ preserves distances and fixes $i$ and $2i$. Let $z=x+iy\in\mathbb{H}$
and $f_1(z)=u+iv$. By {prf:ref}`prop-hyperbolic-distance-formulas`(2),
$$
\cosh d(z,i)=\frac{|z|^2+1}{2y},\qquad \cosh d(z,2i)=\frac{|z|^2+4}{4y}.
$$
So $(|z|^2+1)/y$ and $(|z|^2+4)/y$ do not change if $z$ is replaced by $f_1(z)$, and
neither does their difference $3/y$. Hence $v=y$, then $|f_1(z)|=|z|$, and $u=x$ or
$u=-x$.

In particular $f_1(1+i)$ is $1+i$ or $-1+i$. In the second case we replace $f_1$ by
$z\mapsto-\overline{f_1(z)}$, which also preserves distances and fixes $i$ and $2i$
({prf:ref}`ex-moebius-half-plane`(4)). So we may assume that $f_1(1+i)=1+i$. Then
$z$ and $f_1(z)=u+iy$ have the same distance from $1+i$, and the formula for $\cosh d$
gives $(u-1)^2=(x-1)^2$. Since $u^2=x^2$, it follows that $u=x$, and $f_1$ is the
identity map. So $f(z)=gz$ with $g=h^{-1}$ or $g=h^{-1}\begin{pmatrix}-1&0\\0&1\end{pmatrix}$.
The uniqueness is {prf:ref}`prop-moebius-action`(3). By
{prf:ref}`thm-moebius-isometries` every invertible matrix gives an isometry, so
$\operatorname{PGL}_2(\mathbb{R})$ is the whole group.

(2) If $\det g>0$, then $f$ is a rational function without poles in $\mathbb{H}$. If
$\det g<0$, then $f$ is the conjugate of the holomorphic function
$z\mapsto(az+b)/(cz+d)$, which is not constant, and a function that is holomorphic
together with its conjugate on a connected open set is constant. The sign of the
determinant is a homomorphism of $\operatorname{GL}_2(\mathbb{R})$ onto $\{1,-1\}$ that is
trivial on the scalar matrices, so the matrices with $\det g>0$ give a subgroup of
index two. Every such matrix is $\sqrt{\det g}$ times a matrix of determinant $1$, which is
unique up to its sign.
:::

The holomorphic isometries are those that preserve the orientation of the plane. They
are also all the holomorphic bijections of $\mathbb{H}$ onto itself whose inverse is
holomorphic ({prf:ref}`cor-half-plane-automorphisms`).

:::{prf:definition} Elliptic, parabolic, and hyperbolic matrices
:label: def-elliptic-parabolic-hyperbolic

Let $g$ be a real $2\times2$ matrix with $\det g>0$ that is not a scalar matrix. It is

- *elliptic* if $(\operatorname{tr}g)^2<4\det g$;
- *parabolic* if $(\operatorname{tr}g)^2=4\det g$;
- *hyperbolic* if $(\operatorname{tr}g)^2>4\det g$.

The transformation of $\mathbb{H}$ given by $g$ has the same name as $g$.
:::

The type does not change if $g$ is multiplied by a scalar or replaced by a conjugate
$hgh^{-1}$ with $h\in\operatorname{GL}_2(\mathbb{R})$. For $g\in\operatorname{SL}_2(\mathbb{R})$
the conditions are $|\operatorname{tr}g|<2$, $|\operatorname{tr}g|=2$, and
$|\operatorname{tr}g|>2$.

:::{prf:theorem} Classification of Möbius transformations
:label: thm-classification-half-plane-isometries

Let $g\in\operatorname{SL}_2(\mathbb{R})$ with $g\ne1$ and $g\ne-1$.

1. The matrix $g$ is elliptic if and only if the transformation $z\mapsto gz$ has a
   fixed point in $\mathbb{H}$. In this case the fixed point is unique, and there are
   $h\in\operatorname{SL}_2(\mathbb{R})$ and $\varphi\in\mathbb{R}$ with $\sin\varphi\ne0$ and
   $$
   h^{-1}gh=k_\varphi=\begin{pmatrix}\cos\varphi&\sin\varphi\\-\sin\varphi&\cos\varphi\end{pmatrix},
   \qquad \operatorname{tr}g=2\cos\varphi.
   $$
1. The matrix $g$ is parabolic if and only if there is
   $h\in\operatorname{SL}_2(\mathbb{R})$ such that the transformation given by
   $h^{-1}gh$ is $z\mapsto z+1$ or $z\mapsto z-1$.
1. The matrix $g$ is hyperbolic if and only if there are
   $h\in\operatorname{SL}_2(\mathbb{R})$ and a real number $s>0$ such that the
   transformation given by $h^{-1}gh$ is $z\mapsto e^sz$. In this case
   $|\operatorname{tr}g|=2\cosh(s/2)$.
:::

:::{prf:proof}
The trace is invariant under conjugation, and by
{prf:ref}`prop-moebius-action`(3) a transformation of $\mathbb{H}$ determines
its matrix in $\operatorname{SL}_2(\mathbb{R})$ up to its sign. So the matrices with the
normal forms in (1), (2), and (3) satisfy $|\operatorname{tr}g|=2|\cos\varphi|<2$,
$|\operatorname{tr}g|=2$, and $|\operatorname{tr}g|=2\cosh(s/2)>2$. It remains to show that
matrices of each type have the normal form and that elliptic matrices are those with
a fixed point.

(1) Let $g=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. The fixed points of $g$ in $\mathbb{H}$
are the solutions of $cz^2+(d-a)z-b=0$ with positive imaginary part. The discriminant of
this equation is $(d-a)^2+4bc=(\operatorname{tr}g)^2-4$. If $g$ is elliptic, it is
negative, so $c\ne0$, and the equation has two conjugate solutions that are not real.
Exactly one of them lies in $\mathbb{H}$. Conversely let $gz=z$ with $z\in\mathbb{H}$. By
{prf:ref}`prop-half-plane-transitivity`(1) there is
$h\in\operatorname{SL}_2(\mathbb{R})$ with $hi=z$, and then $h^{-1}gh$ fixes $i$, so it is
$k_\varphi$ for some $\varphi$. Since $g$ is not $1$ or $-1$, we have
$\sin\varphi\ne0$, and $g$ is elliptic.

(2) and (3) Let $|\operatorname{tr}g|\ge2$. Then the characteristic polynomial
$X^2-(\operatorname{tr}g)X+1$ has a real zero $\lambda$, and the other zero is
$\lambda^{-1}$. Let $v\in\mathbb{R}^2$ be an eigenvector for $\lambda$.

If $g$ is parabolic, then $\lambda$ is $1$ or $-1$. Let $h$ be a matrix of determinant
$1$ with first column $v$. Then
$$
h^{-1}gh=\begin{pmatrix}\lambda&b\\0&\lambda\end{pmatrix}
$$
with $b\ne0$, since $g$ is not scalar. If $h$ is multiplied from the right by the
diagonal matrix with entries $r$ and $r^{-1}$, then $b$ is replaced by $r^{-2}b$. So we may
assume that $|b|=1$, and the transformation given by $h^{-1}gh$ is
$z\mapsto z+\lambda b$ with $\lambda b\in\{1,-1\}$.

If $g$ is hyperbolic, then $\lambda\ne\lambda^{-1}$, and we may choose $\lambda$ with
$|\lambda|>1$. Let $h$ be the matrix whose columns are $v$ and an eigenvector for
$\lambda^{-1}$, scaled so that $\det h=1$. Then $h^{-1}gh$ is the diagonal matrix with
entries $\lambda$ and $\lambda^{-1}$, whose transformation is $z\mapsto\lambda^2z$. So
$s=2\log|\lambda|>0$ has the required property.
:::

In (3) the number $s$ is determined by $g$; it is the *translation length* of $g$.
The next proposition explains the name.

:::{prf:proposition} Displacement
:label: prop-hyperbolic-displacement

Let $d$ be the hyperbolic distance on $\mathbb{H}$ and $z\in\mathbb{H}$.

1. If $s\in\mathbb{R}$, then
   $$
   \cosh d(z,e^sz)=1+(\cosh s-1)\Bigl(1+\Bigl(\frac{\operatorname{Re}z}{\operatorname{Im}z}\Bigr)^2\Bigr).
   $$
   In particular $d(z,e^sz)\ge|s|$, with equality if $\operatorname{Re}z=0$.
1. If $g\in\operatorname{SL}_2(\mathbb{R})$ and $w\in\mathbb{H}$ with $gw=w$, then
   $$
   \cosh d(z,gz)=1+\frac{4-(\operatorname{tr}g)^2}2\sinh^2d(w,z).
   $$
:::

:::{prf:proof}
Let $z=x+iy$. We use {prf:ref}`prop-hyperbolic-distance-formulas`(1) and (2).

(1) We have
$$
\frac{|e^sz-z|^2}{2y\,e^sy}=\frac{(e^s-1)^2}{2e^s}\cdot\frac{|z|^2}{y^2}
=(\cosh s-1)\Bigl(1+\frac{x^2}{y^2}\Bigr).
$$
The right-hand side is at least $\cosh s-1$, with equality if $x=0$.

(2) Let $h\in\operatorname{SL}_2(\mathbb{R})$ with $hw=i$. If $g$, $w$, and $z$ are
replaced by $hgh^{-1}$, $i$, and $hz$, both sides of the equation keep their values
({prf:ref}`thm-moebius-isometries`). So we may assume that $w=i$ and that
$g=\begin{pmatrix}a&b\\-b&a\end{pmatrix}$ with $a^2+b^2=1$. Then
$$
gz-z=\frac{b(1+z^2)}{a-bz},\qquad \operatorname{Im}(gz)=\frac y{|a-bz|^2},
$$
so that
$$
\cosh d(z,gz)=1+\frac{b^2|1+z^2|^2}{2y^2}.
$$
Moreover, $|1+z^2|^2=|z-i|^2|z+i|^2$, and the formulas for $\sinh$ and $\cosh$ of $d(i,z)/2$
give $|z-i|^2|z+i|^2=16y^2\sinh^2(d(i,z)/2)\cosh^2(d(i,z)/2)=4y^2\sinh^2d(i,z)$. Since
$4-(\operatorname{tr}g)^2=4-4a^2=4b^2$, the claim follows.
:::

A translation satisfies $\sinh\bigl(d(z,z+b)/2\bigr)=|b|/(2\operatorname{Im}z)$ by
{prf:ref}`prop-hyperbolic-distance-formulas`(1). If $g$ is replaced by a conjugate, the set of the
values of $z\mapsto d(z,gz)$ does not change. So the three types can be told apart by this
function: it has the minimum $0$ if $g$ is elliptic, the infimum $0$, which is not
attained, if $g$ is parabolic, and a positive minimum, the translation length of $g$, if
$g$ is hyperbolic.

% history

The transformations $z\mapsto(az+b)/(cz+d)$ with real coefficients and determinant $1$ are the subject of the
first section of Poincaré's memoir of 1882 on Fuchsian groups. He divided them into elliptic, parabolic, and
hyperbolic ones by the value of $(a+d)^2$, a division that he credited to Klein, and described how they move the
circles through their fixed points (Section I of {cite}`Poincare1882`). In the
second section he called two figures of the half-plane congruent if such a transformation takes one to the other,
and observed that congruent arcs have the same length and congruent figures the same area
(Section II of {cite}`Poincare1882`). This is the content of {prf:ref}`thm-moebius-isometries`.

The page follows the lecture notes of Katok, where the group of isometries is determined with the help of geodesics
and circles (Theorem 4.1 of {cite}`Katok2010`), and where the three types are described by their normal forms and by the curves that
they preserve (Section 4 of {cite}`Katok2010`). The proof of {prf:ref}`thm-isometry-group-hyperbolic-plane` given
here uses only the formula for the distance. The description of the full group as
$\operatorname{PGL}_2(\mathbb{R})$, acting through $\bar z$ if the determinant is negative, is the one of Voight's
book on quaternion algebras (Theorem 33.5.5 of {cite}`Voight2021`).

% formalisation-note

The action of $\operatorname{GL}_2(\mathbb{R})$ is formalised in Mathlib, in the files on the upper
half-plane in the folder `Mathlib/Analysis/Complex`: the action itself in
`MoebiusAction.lean` (Alex Kontorovich, Heather Macbeth, Marc Masdeu), and, as an unnamed
instance, that $\operatorname{SL}_2(\mathbb{R})$ preserves the distance in `Metric.lean` (Yury Kudryashov). The fixed points in
the half-plane are in `FixedPoints.lean` (Yury Kudryashov), beside the action. The three types of
matrices are in Mathlib's linear algebra, in the file `FinTwo.lean` (David Loeffler) on
the general linear group of $2\times2$ matrices, and the discriminant of a matrix is in
`Mathlib/LinearAlgebra/Matrix/Charpoly/Disc.lean` (by the same author). The group of isometries, the normal form
of hyperbolic matrices, and the formulas for the displacement are formalised in Tau Ceti (the Tau Ceti
contributors), in its files on the upper half-plane in the folder `TauCeti/Analysis/Complex`. The normal form of
parabolic matrices is also in Tau Ceti, in the file `TauCeti/Topology/Compactification/OnePoint/ProjectiveLine.lean`.
