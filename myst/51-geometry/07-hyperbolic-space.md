---
description: "Hyperbolic space of any dimension in the upper half-space and ball models: the distance, balls, lines, and all isometries, by similarities and inversions."
---

(sec-hyperbolic-space)=
# Hyperbolic space

Hyperbolic space is the analogue of the hyperbolic plane in any dimension. In the upper half-space model its
points are the points of $\mathbb{R}^n$ whose last coordinate is positive, and the distance is given by the same formula as in
the upper half-plane ({prf:ref}`def-hyperbolic-space`).

For example, the points $(x,s)$ and $(x,t)$ on the same vertical half-line have distance $|\log(t/s)|$. The points $(x,t)$ and
$(y,t)$ at the same height $t$ have distance $2\operatorname{arsinh}\frac{|x-y|}{2t}$, which is small if $t$ is large compared with $|x-y|$.

This page contains:

- {prf:ref}`def-hyperbolic-space`: the upper half-space and the hyperbolic distance;
- {prf:ref}`prop-hyperbolic-space-formulas`: formulas for the distance, the case $n=2$, and vertical half-lines;
- {prf:ref}`def-hyperbolic-space-similarity`: similarities and inversions of the upper half-space;
- {prf:ref}`prop-hyperbolic-space-similarities`: they preserve the distance;
- {prf:ref}`lem-hyperbolic-space-two-points`: two points can be moved to the same vertical half-line;
- {prf:ref}`thm-hyperbolic-space-distance`: the hyperbolic distance is a distance;
- {prf:ref}`thm-hyperbolic-space-balls`: hyperbolic balls are Euclidean balls;
- {prf:ref}`cor-hyperbolic-space-topology`: the topology, compactness of closed balls, and completeness;
- {prf:ref}`prop-hyperbolic-space-vertical-planes`: hyperbolic planes in hyperbolic space;
- {prf:ref}`def-hyperbolic-space-line`: lines;
- {prf:ref}`thm-hyperbolic-space-lines`: the form of the lines, and the line through two points;
- {prf:ref}`thm-hyperbolic-space-isometries`: the isometries;
- {prf:ref}`def-poincare-ball`: the ball model;
- {prf:ref}`thm-poincare-ball`: the half-space model and the ball model are isometric.

The case $n=2$ is the upper half-plane model of [](#sec-hyperbolic-plane). As there, the distance is defined
by a formula, so that this page needs only elementary geometry. That it is the distance of a Riemannian metric, whose sectional curvature is
$-1$, is shown on [](#sec-hyperbolic-space-riemannian). The case $n=3$ is treated in more detail on
[](#sec-hyperbolic-three-space). The hyperboloid model, a sheet of a hyperboloid in $\mathbb{R}^{n+1}$, is defined in
{prf:ref}`def-closed-hyperbolic-manifold`, for the study of hyperbolic manifolds.

Throughout, $n\ge2$. A point of $\mathbb{R}^n$ is written $p=(x,t)$ with $x\in\mathbb{R}^{n-1}$ and $t\in\mathbb{R}$, and $|p|$
is the Euclidean norm, so $|p|^2=|x|^2+t^2$. An *orthogonal* map of $\mathbb{R}^{n-1}$ is a linear map $A$ with $|Ax|=|x|$ for all $x$. The set
$$
L_0=\{(0,t):t>0\}\subseteq\mathbb{R}^n
$$
is a vertical half-line.

## The distance

:::{prf:definition} Hyperbolic space
:label: def-hyperbolic-space

The *upper half-space* of dimension $n$ is the set
$$
\mathbb{H}^n=\{(x,t):x\in\mathbb{R}^{n-1},\ t>0\}\subseteq\mathbb{R}^n .
$$
The number $t$ is the *height* of $(x,t)$. The *hyperbolic distance* of $p=(x,s)$ and $q=(y,t)$ in
$\mathbb{H}^n$ is the real number
$$
d(p,q)=2\operatorname{arsinh}\frac{|p-q|}{2\sqrt{st}} .
$$
*Hyperbolic space* of dimension $n$, in the *upper half-space model*, is the set $\mathbb{H}^n$ with the hyperbolic
distance.
:::

:::{prf:proposition} Formulas for the distance
:label: prop-hyperbolic-space-formulas

Let $p=(x,s)$ and $q=(y,t)$ be points of $\mathbb{H}^n$.

1. We have
   $$
   \begin{aligned}
   \cosh d(p,q)&=1+\frac{|p-q|^2}{2st}=\frac{|x-y|^2+s^2+t^2}{2st}\\
   &=\frac{|x-y|^2}{2st}+\cosh\log\frac ts .
   \end{aligned}
   $$
1. We have $d(p,q)\ge|\log(t/s)|$, with equality if and only if $x=y$.
1. For $n=2$ the map $x+ti\mapsto(x,t)$ from the upper half-plane $\mathbb{H}$ to $\mathbb{H}^2$ is a bijection that preserves the
   hyperbolic distance.
:::

:::{prf:proof}
(1) The first equation follows from $\cosh r=1+2\sinh^2(r/2)$, the second from $|p-q|^2=|x-y|^2+(s-t)^2$, and the third from
$2\cosh\log(t/s)=t/s+s/t$.

(2) By (1), $\cosh d(p,q)\ge\cosh\log(t/s)$, with equality if and only if $x=y$. The function $\cosh$ is even and strictly increasing
on $[0,\infty)$, and $d(p,q)\ge0$.

(3) The two distances are given by the same formula ({prf:ref}`def-hyperbolic-plane`).
:::

:::{prf:definition} Similarities and inversions of the half-space
:label: def-hyperbolic-space-similarity

Let $c>0$, let $A$ be an orthogonal map of $\mathbb{R}^{n-1}$, and let $b\in\mathbb{R}^{n-1}$. The
*similarity* $T_{c,A,b}$ of $\mathbb{H}^n$ is the map
$$
T_{c,A,b}(x,t)=(cAx+b,\,ct) .
$$
Let $a\in\mathbb{R}^{n-1}$ and $r>0$. The *inversion* of $\mathbb{H}^n$ with centre $a$ and radius $r$ is the map
$$
\sigma_{a,r}(p)=(a,0)+\frac{r^2}{|p-(a,0)|^2}\bigl(p-(a,0)\bigr) .
$$
:::

The map $\sigma_{a,r}$ is the restriction to $\mathbb{H}^n$ of the inversion of $\mathbb{R}^n$ in the sphere with the centre $(a,0)$ and the radius $r$ ({prf:ref}`def-sphere-inversion`).

:::{prf:proposition} Similarities and inversions preserve the distance
:label: prop-hyperbolic-space-similarities

Let $A$ and $A'$ be orthogonal maps of $\mathbb{R}^{n-1}$, let $a,b,b'\in\mathbb{R}^{n-1}$, and let $c,c',r>0$.

1. We have
   $$
   T_{c,A,b}\circ T_{c',A',b'}=T_{cc',\,AA',\,cAb'+b} ,
   $$
   and the similarities of $\mathbb{H}^n$ form a group under composition. For any two points $p$ and $q$ of $\mathbb{H}^n$ there is a similarity that takes
   $p$ to $q$.
1. The inversion $\sigma_{a,r}$ maps $\mathbb{H}^n$ to itself, and $\sigma_{a,r}\circ\sigma_{a,r}$ is the identity. With $T=T_{r,1,a}$ we have
   $\sigma_{a,r}=T\circ\sigma_{0,1}\circ T^{-1}$.
1. Similarities and inversions preserve the hyperbolic distance.
:::

:::{prf:proof}
(1) The formula is checked by inserting. It shows that $T_{1,1,0}$ is the identity and that $T_{c,A,b}$ has the inverse
$T_{1/c,\,A^{-1},\,-c^{-1}A^{-1}b}$. The similarity $T_{t/s,\,1,\,y-(t/s)x}$ takes $(x,s)$ to $(y,t)$.

(2) The height of $\sigma_{a,r}(p)$ is $r^2|p-(a,0)|^{-2}$ times that of $p$, so it is positive. The vectors $p-(a,0)$ and
$\sigma_{a,r}(p)-(a,0)$ have the same direction, and the product of their norms is $r^2$; so $\sigma_{a,r}\circ\sigma_{a,r}$ is the identity. As
$T^{-1}(p)=\frac1r(p-(a,0))$, we have
$\sigma_{0,1}(T^{-1}(p))=r|p-(a,0)|^{-2}(p-(a,0))$, and $T$ takes this point to $\sigma_{a,r}(p)$.

(3) Under $T_{c,A,b}$ the number $|p-q|$ and the two heights are multiplied by $c$, so $d(p,q)$ does not change. By (2) it remains to
treat $\sigma=\sigma_{0,1}$, that is, $\sigma(p)=p/|p|^2$. We have
$$
\left|\frac p{|p|^2}-\frac q{|q|^2}\right|^2=\frac1{|p|^2}-\frac{2\,p\cdot q}{|p|^2|q|^2}+\frac1{|q|^2}=\frac{|p-q|^2}{|p|^2|q|^2},
$$
and the heights of $\sigma(p)$ and $\sigma(q)$ are $s/|p|^2$ and $t/|q|^2$. So
$|\sigma(p)-\sigma(q)|$ divided by the square root of the product of the heights is $|p-q|/\sqrt{st}$.
:::

:::{prf:lemma} Two points on a vertical half-line
:label: lem-hyperbolic-space-two-points

Let $p$ and $q$ be distinct points of $\mathbb{H}^n$.

1. If $p=(x,s)$ and $q=(x,t)$, then the similarity $T_{1,1,-x}$ takes $p$ and $q$ into $L_0$, and it maps the vertical half-line
   $\{(x,w):w>0\}$ onto $L_0$.
1. If $p=(x,s)$ and $q=(y,t)$ with $x\ne y$, then there are unique $c,e\in\mathbb{R}^{n-1}$ and $r>0$ with $|e|=1$, $e$ a positive multiple of
   $y-x$, and $c$ on the line through $x$ and $y$, such that $p$ and $q$ lie on the half-circle
   $$
   C=\{(c+r\cos\theta\,e,\ r\sin\theta):0<\theta<\pi\} .
   $$
   Let $a=c-re$ or $a=c+re$. Then $T_{1,1,b}\circ\sigma_{a,1}$, for a suitable $b\in\mathbb{R}^{n-1}$, takes $p$ and $q$ into $L_0$ and maps $C$ onto
   $L_0$.
:::

:::{prf:proof}
(1) This is clear.

(2) Let $D=|y-x|$ and $e=(y-x)/D$. A point $c=x+\lambda(y-x)$ has the same distance from $(x,s)$ and $(y,t)$ if
$\lambda^2D^2+s^2=(1-\lambda)^2D^2+t^2$, that is, $2\lambda D^2=D^2+t^2-s^2$. This determines $\lambda$, hence $c$ and the common distance $r$, and
$r\ge s>0$. The points of $\mathbb{H}^n$ of the form $(c+\xi e,w)$ with $\xi^2+w^2=r^2$ are the points of $C$, and $p$ and $q$ are among them.

Let $a=c-re$; the other case follows by replacing $e$ by $-e$ in what follows. For a point $m=(c+\xi e,w)$ of $\mathbb{H}^n$ we have $m-(a,0)=((r+\xi)e,w)$. The point
$m$ lies on $C$ if and only if $|m-(a,0)|^2=(r+\xi)^2+w^2$ is equal to $2r(r+\xi)$. In this case
$$
\sigma_{a,1}(m)=\Bigl(a+\frac1{2r}e,\ \frac w{2r(r+\xi)}\Bigr) .
$$
So $\sigma_{a,1}$ maps $C$ into the vertical half-line $L$ over $a'=a+\frac1{2r}e$. Conversely, let $m'=(a+\frac1{2r}e,w')$ with $w'>0$, and let
$N=\frac1{4r^2}+w'^2$. Then $\sigma_{a,1}(m')-(a,0)=N^{-1}(\frac1{2r}e,w')$ has square norm $N^{-1}=2r\cdot\frac1{2rN}$, so
$\sigma_{a,1}(m')\in C$. As $\sigma_{a,1}$ is its own inverse ({prf:ref}`prop-hyperbolic-space-similarities`), it maps $C$ onto $L$, and
$T_{1,1,-a'}$ maps $L$ onto $L_0$.
:::

:::{prf:theorem} The hyperbolic distance is a distance
:label: thm-hyperbolic-space-distance

The hyperbolic distance $d$ is a distance on $\mathbb{H}^n$. If $p$ and $q$ are distinct points of $L_0$ and $m\in\mathbb{H}^n$ satisfies
$d(p,m)+d(m,q)=d(p,q)$, then $m\in L_0$.
:::

:::{prf:proof}
By definition $d$ is symmetric, $d(p,q)\ge0$, and $d(p,q)=0$ if and only if $p=q$. For the triangle inequality let $p,m,q\in\mathbb{H}^n$ with
$p\ne q$. By {prf:ref}`lem-hyperbolic-space-two-points` and {prf:ref}`prop-hyperbolic-space-similarities` there is a bijection of $\mathbb{H}^n$ that preserves $d$ and takes $p$ and $q$ into
$L_0$. So we may assume $p=(0,s)$ and $q=(0,t)$. Let $m=(y,w)$. By {prf:ref}`prop-hyperbolic-space-formulas`
$$
d(p,q)=\Bigl|\log\frac ts\Bigr|\le\Bigl|\log\frac ws\Bigr|+\Bigl|\log\frac tw\Bigr|\le d(p,m)+d(m,q),
$$
and equality in the second place implies $y=0$. This proves both claims.
:::

:::{prf:theorem} Hyperbolic balls are Euclidean balls
:label: thm-hyperbolic-space-balls

Let $p=(x,s)\in\mathbb{H}^n$ and $r\ge0$. Then
$$
\{q\in\mathbb{H}^n:d(p,q)\le r\}=\{q\in\mathbb{R}^n:|q-(x,s\cosh r)|\le s\sinh r\} .
$$
:::

:::{prf:proof}
Let $q=(y,t)$. If $q$ lies in the Euclidean ball on the right, then $t\ge s\cosh r-s\sinh r=se^{-r}>0$, so $q\in\mathbb{H}^n$. For $q\in\mathbb{H}^n$, {prf:ref}`prop-hyperbolic-space-formulas`
shows that $d(p,q)\le r$ if and only if $|x-y|^2+s^2+t^2\le2st\cosh r$. Since $\cosh^2r-1=\sinh^2r$, this is equivalent to
$$
|x-y|^2+(t-s\cosh r)^2\le s^2\sinh^2r .
$$
:::

:::{prf:corollary} Topology and completeness
:label: cor-hyperbolic-space-topology

The topology of the hyperbolic distance on $\mathbb{H}^n$ is the topology of $\mathbb{H}^n$ as a subset of $\mathbb{R}^n$. Every closed ball
of the hyperbolic distance is compact. In particular hyperbolic space is a proper and complete metric space.
:::

:::{prf:proof}
Let $p=(x,s)$ be a point of $\mathbb{H}^n$. By {prf:ref}`thm-hyperbolic-space-balls` the points $q$ with $d(p,q)\le r$ satisfy
$|q-p|\le s(\cosh r-1)+s\sinh r=s(e^r-1)$, which is small if $r$ is small. Conversely, for $r>0$ the closed hyperbolic ball with centre $p$ and
radius $r$ contains the Euclidean ball with centre $p$ and radius $s\sinh r-s(\cosh r-1)=s(1-e^{-r})>0$. So the two topologies agree. A closed Euclidean
ball is compact, so closed hyperbolic balls are compact, and {prf:ref}`prop-compact-balls-complete` gives the completeness.
:::

## Lines and isometries

:::{prf:proposition} Vertical half-planes
:label: prop-hyperbolic-space-vertical-planes

Let $b,e\in\mathbb{R}^{n-1}$ with $|e|=1$. The map
$$
\iota\colon\mathbb{H}\to\mathbb{H}^n,\qquad\iota(u+ti)=(b+ue,\,t),
$$
from the hyperbolic plane to hyperbolic space preserves the hyperbolic distance. Any two points of $\mathbb{H}^n$ lie in the image of such a map.
:::

:::{prf:proof}
For $z=u+ti$ and $z'=u'+t'i$ we have $|\iota(z)-\iota(z')|=|z-z'|$, and the heights of $\iota(z)$ and $\iota(z')$ are the imaginary parts of $z$ and $z'$. So the
distances agree. Let $(x,s)$ and $(y,t)$ be points of $\mathbb{H}^n$. Let $b=x$, and let $e$ be a unit vector such that $y-x$ is a multiple of $e$. Then
both points lie in the image of $\iota$.
:::

:::{prf:definition} Lines of hyperbolic space
:label: def-hyperbolic-space-line

A *line* of $\mathbb{H}^n$ is the image $\gamma(\mathbb{R})$ of a map $\gamma\colon\mathbb{R}\to\mathbb{H}^n$ with $d(\gamma(s),\gamma(t))=|s-t|$ for all $s,t\in\mathbb{R}$.
For $n=2$, compare {prf:ref}`def-hyperbolic-line`.
:::

:::{prf:theorem} The form of the lines
:label: thm-hyperbolic-space-lines

1. The lines of $\mathbb{H}^n$ are the vertical half-lines $\{(a,t):t>0\}$ with $a\in\mathbb{R}^{n-1}$ and the half-circles
   $$
   \{(c+r\cos\theta\,e,\ r\sin\theta):0<\theta<\pi\}
   $$
   with $c,e\in\mathbb{R}^{n-1}$, $|e|=1$, and $r>0$.
1. Through any two distinct points of $\mathbb{H}^n$ there is exactly one line.
1. Let $p,q\in\mathbb{H}^n$ and $\ell=d(p,q)$. There is exactly one map $\gamma\colon[0,\ell]\to\mathbb{H}^n$ with $\gamma(0)=p$, $\gamma(\ell)=q$, and
   $d(\gamma(s),\gamma(t))=|s-t|$ for all $s,t\in[0,\ell]$.
:::

:::{prf:proof}
By {prf:ref}`prop-hyperbolic-space-formulas` the map $\gamma_0(t)=(0,e^t)$ from $\mathbb{R}$ onto $L_0$ satisfies $d(\gamma_0(s),\gamma_0(t))=|s-t|$. So $L_0$ is a
line. We first show the following.

*Claim.* Let $p$ and $q$ be distinct points of $L_0$, and let $m\in\mathbb{H}^n$ be such that one of the numbers $d(p,q)$, $d(p,m)$, and $d(m,q)$ is the
sum of the other two. Then $m\in L_0$. For $d(p,q)=d(p,m)+d(m,q)$ this is {prf:ref}`thm-hyperbolic-space-distance`. Otherwise we may exchange $p$ and $q$
and assume $d(p,m)=d(p,q)+d(q,m)$. The similarities $T_{c,1,0}$ and the inversion $\sigma_{0,1}$ map $L_0$ to itself, and
$\sigma_{0,1}(0,t)=(0,1/t)$. So we may assume $p=(0,1)$ and $q=(0,e^\alpha)$ with $\alpha>0$. Let $m=(y,w)$, $N=|y|^2+w^2$, and
$\beta=d(q,m)$. By {prf:ref}`prop-hyperbolic-space-formulas`
$$
N+1=2w\cosh(\alpha+\beta),\qquad N+e^{2\alpha}=2we^\alpha\cosh\beta .
$$
The difference of the two equations, divided by $e^\alpha$, is
$$
2\sinh\alpha=2w\bigl(\cosh\beta-e^{-\alpha}\cosh(\alpha+\beta)\bigr)=2we^{-\alpha-\beta}\sinh\alpha .
$$
So $w=e^{\alpha+\beta}$, and the first equation gives $N=w^2$. Hence $y=0$, and the claim holds.

Let $p$ and $q$ be distinct points of $\mathbb{H}^n$. By {prf:ref}`lem-hyperbolic-space-two-points` and {prf:ref}`prop-hyperbolic-space-similarities` there is a bijection $\varphi$ of
$\mathbb{H}^n$ that preserves $d$ with $\varphi(p),\varphi(q)\in L_0$. Then $\varphi^{-1}(L_0)$ is a line through $p$ and $q$. Let $\gamma$ be a map as in the
definition of a line whose image contains $p$ and $q$. For each $t$, one of the distances between the three points $\gamma(t)$, $p$, and $q$ is the sum of the other two, so
$\varphi(\gamma(t))\in L_0$ by the claim. Therefore $\varphi\circ\gamma=\gamma_0\circ\tau$ for a map $\tau\colon\mathbb{R}\to\mathbb{R}$ that preserves
distances. Such a map has the form $\tau(t)=\pm t+t_0$, so it is surjective, and $\gamma(\mathbb{R})=\varphi^{-1}(L_0)$. This proves (2).

By {prf:ref}`lem-hyperbolic-space-two-points`, $\varphi$ can be chosen such that $\varphi^{-1}(L_0)$ is a vertical half-line or one of the half-circles in (1). So
every line has one of these forms. Conversely, take two points on a set of one of these forms. Since $c$, $r$, and $\pm e$ are
determined by the two points, the lemma shows that this set is the line through them. This proves (1).

For (3) let first $p\ne q$. The restriction of a map $\gamma$ with $\gamma(\mathbb{R})=\varphi^{-1}(L_0)$, suitably parametrised, has the required properties. If
$\gamma\colon[0,\ell]\to\mathbb{H}^n$ is any map with these properties, then $d(p,\gamma(t))+d(\gamma(t),q)=d(p,q)$, so $\varphi(\gamma(t))\in L_0$ by {prf:ref}`thm-hyperbolic-space-distance`, and
$\varphi(\gamma(t))$ is the point of $L_0$ between $\varphi(p)$ and $\varphi(q)$ at distance $t$ from $\varphi(p)$. So $\gamma$ is unique. For $p=q$ we have $\ell=0$, and the claim is trivial.
:::

:::{prf:theorem} Isometries of hyperbolic space
:label: thm-hyperbolic-space-isometries

Let $\varphi\colon\mathbb{H}^n\to\mathbb{H}^n$ be a map that preserves the hyperbolic distance. Then $\varphi$ is a similarity $T_{c,A,b}$, or there are
$a\in\mathbb{R}^{n-1}$ and a similarity $T_{c,A,b}$ with
$$
\varphi=\sigma_{a,1}\circ T_{c,A,b} .
$$
In particular $\varphi$ is bijective, and the group of isometries of $\mathbb{H}^n$ is generated by the similarities and the inversion $\sigma_{0,1}$.
:::

:::{prf:proof}
*First case:* $\varphi(p)=p$ for all $p\in L_0$. Let $\varphi(y,s)=(y',s')$. By {prf:ref}`prop-hyperbolic-space-formulas`
$$
\frac{|y|^2+s^2+t^2}{2st}=\frac{|y'|^2+s'^2+t^2}{2s't}\qquad\text{for all }t>0 .
$$
Multiply by $2t$ and compare the coefficients of $t^2$ and the constant terms. We obtain $s'=s$ and $|y'|=|y|$. So $\varphi$ preserves heights, and by
the definition of $d$ it also preserves the Euclidean distance. In particular $\varphi(y,s)$ and $\varphi(y,t)$, whose
Euclidean distance is $|s-t|$, have the same first component. So there is a map $A$ of $\mathbb{R}^{n-1}$ with $\varphi(y,s)=(Ay,s)$ for all $y$ and $s$, and
$|Ay-Ay'|=|y-y'|$, $A0=0$. Hence $Ay\cdot Ay'=y\cdot y'$ for all $y,y'$, and so
$|A(y+\lambda y')-Ay-\lambda Ay'|^2=0$ for $\lambda\in\mathbb{R}$, as one sees by expanding the square. So $A$ is linear and orthogonal, and $\varphi=T_{1,A,0}$.

*Second case:* there are $b\in\mathbb{R}^{n-1}$ and $c>0$ with $\varphi(0,t)=(b,ct)$ for all $t>0$. Then
$T_{c,1,b}^{-1}\circ\varphi$ is a map as in the first case, and $\varphi$ is a similarity by {prf:ref}`prop-hyperbolic-space-similarities`.

*General case.* The map $t\mapsto\varphi(0,e^t)$ preserves distances, so $\varphi(L_0)$ is a line, and {prf:ref}`thm-hyperbolic-space-lines` gives its form. Suppose first that
$\varphi(L_0)$ is the vertical half-line over $b$. As $d((b,s),(b,t))=|\log(t/s)|$, there is $c>0$ such that
$\varphi(0,t)=(b,ct)$ for all $t$, or $\varphi(0,t)=(b,c/t)$ for all $t$. In the former case $\varphi$ is a similarity by the second case. In the
latter case $\sigma_{b,1}(\varphi(0,t))=(b,t/c)$, so $\sigma_{b,1}\circ\varphi$ is a similarity.

Suppose now that $\varphi(L_0)$ is the half-circle $C$ given by $c$, $e$, and $r$. For $a=c-re$ and for $a=c+re$ the map $\sigma_{a,1}$ takes
$C$ onto a vertical half-line ({prf:ref}`lem-hyperbolic-space-two-points`). So for each of the two values of $a$ the height $h_a(t)$ of $\sigma_{a,1}(\varphi(0,t))$ is a constant times $t$, or a constant times
$1/t$. We show that $h_a(t)$ is a constant times $t$ for one of them; then $\sigma_{a,1}\circ\varphi$ is a similarity by the second case. For $m=(c+\xi e,w)$ in $C$ the proof of the lemma gives the heights
$$
\frac w{2r(r+\xi)}\quad\text{for }a=c-re,\qquad\frac w{2r(r-\xi)}\quad\text{for }a=c+re .
$$
Their product is $w^2/(4r^2(r^2-\xi^2))=1/(4r^2)$. So one of the two functions $h_a$ is a constant times $t$, and the other a constant times $1/t$.

In all cases $\varphi$ or $\sigma_{a,1}\circ\varphi$ is a similarity $T$ for some $a$. In the second case $\varphi=\sigma_{a,1}\circ T$, since $\sigma_{a,1}$ is its own inverse. The last claim follows
from {prf:ref}`prop-hyperbolic-space-similarities`.
:::

## The ball model

:::{prf:definition} Poincaré ball
:label: def-poincare-ball

Let $\mathbb{B}^n=\{x\in\mathbb{R}^n:|x|<1\}$. The *hyperbolic distance* of $x,y\in\mathbb{B}^n$ is the real number $d(x,y)\ge0$ with
$$
\cosh d(x,y)=1+\frac{2|x-y|^2}{(1-|x|^2)(1-|y|^2)} .
$$
The *Poincaré ball*, or the *ball model* of hyperbolic space, is the set $\mathbb{B}^n$ with the hyperbolic distance.
:::

:::{prf:theorem} The half-space model and the ball model
:label: thm-poincare-ball

Let $e_n=(0,1)\in\mathbb{R}^n$. The map
$$
F\colon\mathbb{H}^n\to\mathbb{B}^n,\qquad F(p)=-e_n+\frac2{|p+e_n|^2}(p+e_n),
$$
is a bijection with $F(e_n)=0$, and $d(F(p),F(q))=d(p,q)$ for all $p,q\in\mathbb{H}^n$. In particular the hyperbolic distance of $\mathbb{B}^n$ is a distance. Moreover
$$
1-|F(p)|^2=\frac{4t}{|p+e_n|^2}\qquad\text{for }p=(x,t)\in\mathbb{H}^n .
$$
:::

:::{prf:proof}
The formula defines a map $F$ from $\mathbb{R}^n\setminus\{-e_n\}$ to itself, and $F\circ F$ is the identity, since $p+e_n$ and $F(p)+e_n$ have the
same direction and the product of their norms is $2$. For $p=(x,t)\ne-e_n$ let $P=p+e_n$. Its last coordinate is $t+1$, so
$$
1-|F(p)|^2=1-\Bigl|\frac{2P}{|P|^2}-e_n\Bigr|^2=\frac{4(t+1)}{|P|^2}-\frac4{|P|^2}=\frac{4t}{|P|^2} .
$$
Hence $|F(p)|<1$ if and only if $t>0$. As $F$ is its own inverse, it restricts to a bijection from $\mathbb{H}^n$ to $\mathbb{B}^n$. Clearly $F(e_n)=0$.

Let $p=(x,s)$ and $q=(y,t)$ be points of $\mathbb{H}^n$, and let $P=p+e_n$ and $Q=q+e_n$. As in the proof of
{prf:ref}`prop-hyperbolic-space-similarities`,
$$
|F(p)-F(q)|=2\left|\frac P{|P|^2}-\frac Q{|Q|^2}\right|=\frac{2|p-q|}{|P||Q|} .
$$
Therefore
$$
\begin{aligned}
1+\frac{2|F(p)-F(q)|^2}{(1-|F(p)|^2)(1-|F(q)|^2)}&=1+\frac{8|p-q|^2}{16st}\\
&=1+\frac{|p-q|^2}{2st}=\cosh d(p,q),
\end{aligned}
$$
which is the claim.
:::

% history

Spaces of constant negative curvature of any dimension appear in Riemann's lecture of 1854. He gives their line element in coordinates $x$ as
$\sqrt{\sum dx^2}$ divided by $1+\frac\alpha4\sum x^2$, where $\alpha$ is the curvature (Part II, Section 4 of {cite}`Riemann1868`). For $\alpha=-1$ this is the metric of the
ball model, in the ball of radius $2$. Beltrami's memoir of 1868 treats these spaces in detail. It derives the line element
$R\sqrt{d\eta^2+d\eta_1^2+\dots+d\eta_{n-1}^2}/\eta$ of the half-space model, and concludes that the hypersurfaces on which $\eta$ is constant have curvature
$0$ (pp. 361–363 of {cite}`Beltrami1869`). Beltrami notes there that Liouville had given this form in the case of two dimensions.

Poincaré used the half-space of dimension $3$ in a note of 1881 on Kleinian groups, with the half-spheres centred on the
boundary plane as its planes and half the logarithm of a cross-ratio as the distance, and remarked that the theorems of
Lobachevsky then hold {cite:p}`Poincare1881`. The two models of this page are named after him in the literature.

The theory of the page is in the book of Bridson and Haefliger, who start from the hyperboloid model. They obtain the ball model and the half-space model from it,
describe the lines as the arcs of circles and lines orthogonal to the boundary, and show that inversions in spheres orthogonal to the boundary generate
the group of isometries (Sections I.2.4–2.8 and I.6.7–6.13 of {cite}`BridsonHaefliger1999`). Their definition of a line applies to all metric spaces
(Definitions I.1.3 of {cite}`BridsonHaefliger1999`). The survey of Cannon, Floyd, Kenyon, and Parry compares five models
(Section 7 of {cite}`CannonFloydKenyonParry1997`). In the half-space it finds the vertical lines first, and then moves them to the half-circles by isometries
(Section 9 of {cite}`CannonFloydKenyonParry1997`); it also shows that hyperbolic spheres are Euclidean spheres (Section 13, Fact 1 of {cite}`CannonFloydKenyonParry1997`). Voight treats the half-space and the ball of dimension $3$ (Sections 36.1–36.3 of {cite}`Voight2021`). The map of
{prf:ref}`thm-poincare-ball` is an inversion, and Petersen uses it to compare the two Riemannian metrics (Section 4.3.3.2 of {cite}`Petersen2016`). Here the distance of the
half-space is defined by its formula, as on [](#sec-hyperbolic-plane), and the other results are derived from it.

% formalisation-note

The upper half-space model is formalised in Tau Ceti (the Tau Ceti contributors), in the folder
`TauCeti/Geometry/Manifold/Riemannian/Hyperbolic/UpperHalfSpace`, over any real inner product space in place of $\mathbb{R}^{n-1}$. There the distance is the
Riemannian distance, and the formula of {prf:ref}`def-hyperbolic-space` is a theorem. The inversions and the classification of the isometries are in the file
`UpperHalfSpace.lean` of the folder `TauCeti/Geometry/Manifold/Riemannian/Isometry`, for Riemannian isometries. The description of the lines and the ball model are not among the declarations linked here.
