---
description: "Lines and discs in the Poincaré disc: diameters and arcs of circles orthogonal to the unit circle, the line through two points, and hyperbolic discs as Euclidean discs."
---

(sec-lines-poincare-disc)=
# Lines and discs in the Poincaré disc

In the Poincaré disc the lines through the centre look straight: they are the diameters. The other lines are the arcs
inside the disc of the circles that meet the unit circle at right angles ({prf:ref}`thm-poincare-disc-lines`). Every hyperbolic
disc is a Euclidean disc as well, but with a different centre and radius ({prf:ref}`thm-poincare-disc-discs`).

For example, the points $1/2$ and $i/2$ lie on the circle with centre $\frac54(1+i)$ and radius $\sqrt{17/8}$, and the line
through them is the part of this circle inside the disc. The hyperbolic disc with centre $1/2$ and radius $\log3$ is the
Euclidean disc with centre $2/5$ and radius $2/5$. Its hyperbolic centre lies closer to the unit circle than its Euclidean one.

This page contains:

- {prf:ref}`def-poincare-disc-line`: lines, and circles orthogonal to the unit circle;
- {prf:ref}`prop-poincare-disc-betweenness`: the points between $0$ and $w$ are those of the Euclidean segment;
- {prf:ref}`thm-poincare-disc-geodesics`: a formula for all distance-preserving maps from $\mathbb{R}$ to the disc;
- {prf:ref}`thm-poincare-disc-lines`: the lines are the diameters and the arcs of orthogonal circles;
- {prf:ref}`thm-poincare-disc-line-two-points`: the line through two points, with a formula for its circle;
- {prf:ref}`thm-poincare-disc-discs`: hyperbolic discs are Euclidean discs;
- {prf:ref}`ex-poincare-disc-lines`: a line, a disc, and two lines that do not meet.

The lines of the upper half-plane are treated on [](#sec-geodesics-hyperbolic-plane). The Cayley transform of
{prf:ref}`thm-cayley-transform-disc` is an isometry from the half-plane to the disc, so it takes lines to lines. The proofs below
work in the disc and do not use this.

Throughout, $\mathbb{D}=\{z\in\mathbb{C}:|z|<1\}$ is the open unit disc and $d$ is its hyperbolic distance, so
$\tanh(d(z,w)/2)=p(z,w)=|z-w|/|1-\bar wz|$. For $a\in\mathbb{D}$ let $\varphi_a(z)=(z-a)/(1-\bar az)$. This is an isometry of
the Poincaré disc with inverse $\varphi_{-a}$, and $\varphi_a(a)=0$.

:::{prf:definition} Lines of the disc, orthogonal circles
:label: def-poincare-disc-line

A *line* of the Poincaré disc is the image $\gamma(\mathbb{R})$ of a map $\gamma\colon\mathbb{R}\to\mathbb{D}$ with
$d(\gamma(s),\gamma(t))=|s-t|$ for all $s,t\in\mathbb{R}$. A *diameter* of $\mathbb{D}$ is a set
$\{su:-1<s<1\}$ with $u\in\mathbb{C}$ and $|u|=1$. The circle with centre $c\in\mathbb{C}$ and radius $R>0$ is
*orthogonal to the unit circle* if $|c|^2=1+R^2$.
:::

If $y$ is a common point of the two circles, the condition says that the triangle with vertices $0,y,c$ has a right angle at
$y$, by the theorem of Pythagoras. So the radii of the two circles at $y$ are perpendicular.

:::{prf:proposition} Points between $0$ and $w$
:label: prop-poincare-disc-betweenness

Let $m,w\in\mathbb{D}$. Then $d(0,m)+d(m,w)=d(0,w)$ if and only if there is $\lambda\in[0,1]$ with $m=\lambda w$.
:::

:::{prf:proof}
Let $s=|m|$ and $t=|w|$, so that $s=\tanh(d(0,m)/2)$ and $t=\tanh(d(0,w)/2)$. By the subtraction formula for $\tanh$, the equation
holds if and only if $s\le t$ and $p(m,w)=(t-s)/(1-st)$. Now
$$
1-p(m,w)^2=\frac{(1-s^2)(1-t^2)}{|1-\bar wm|^2},\qquad1-\left(\frac{t-s}{1-st}\right)^2=\frac{(1-s^2)(1-t^2)}{(1-st)^2}
$$
by {prf:ref}`prop-pseudo-hyperbolic-distance`(1) and a computation. So the equation holds if and only if $s\le t$ and
$|1-\bar wm|=1-st$. Since $|\bar wm|=st$ and $\operatorname{Re}(\bar wm)\le st$, the second condition says that
$\bar wm=st$. If $w=0$, both this together with $s\le t$ and the condition of the proposition say that $m=0$. If
$w\ne0$, the equation $\bar wm=st$ says that $m=(s/t)w$, and $s\le t$ says that $s/t\in[0,1]$.
:::

:::{prf:theorem} Distance-preserving maps from $\mathbb{R}$ to the disc
:label: thm-poincare-disc-geodesics

For $a\in\mathbb{D}$ and $u\in\mathbb{C}$ with $|u|=1$ let
$$
\gamma_{a,u}(t)=\varphi_{-a}\bigl(u\tanh(t/2)\bigr)=\frac{a+u\tanh(t/2)}{1+\bar au\tanh(t/2)}\quad\text{for }t\in\mathbb{R}.
$$
Then $\gamma_{a,u}(0)=a$ and $d(\gamma_{a,u}(s),\gamma_{a,u}(t))=|s-t|$ for all $s,t\in\mathbb{R}$. Conversely, every map
$\gamma\colon\mathbb{R}\to\mathbb{D}$ with $d(\gamma(s),\gamma(t))=|s-t|$ for all $s,t\in\mathbb{R}$ is $\gamma_{a,u}$ for exactly one
pair $(a,u)$.
:::

:::{prf:proof}
Let $\delta(t)=u\tanh(t/2)$. Then
$$
p(\delta(s),\delta(t))=\frac{|\tanh(s/2)-\tanh(t/2)|}{1-\tanh(s/2)\tanh(t/2)}=\tanh\frac{|s-t|}2,
$$
so $d(\delta(s),\delta(t))=|s-t|$. Since $\varphi_{-a}$ is an isometry, $\gamma_{a,u}=\varphi_{-a}\circ\delta$ preserves the distance, and
$\gamma_{a,u}(0)=\varphi_{-a}(0)=a$.

Conversely let $\gamma$ preserve the distance, let $a=\gamma(0)$, and let $\delta=\varphi_a\circ\gamma$. Then $\delta(0)=0$ and
$|\delta(t)|=\tanh(|t|/2)$. If $0<s<t$, then $d(0,\delta(s))+d(\delta(s),\delta(t))=d(0,\delta(t))$, and
{prf:ref}`prop-poincare-disc-betweenness` shows that $\delta(s)$ is a positive multiple of $\delta(t)$. So there is $u$ with $|u|=1$ and
$\delta(t)=u\tanh(t/2)$ for all $t>0$. Let $t>0$, $z=\delta(-t)$, $w=\delta(t)$, and $T=\tanh(t/2)$. Then $|z|=|w|=T$ and
$p(z,w)=\tanh t=2T/(1+T^2)$, so $1-p(z,w)^2=(1-T^2)^2/(1+T^2)^2$. By
{prf:ref}`prop-pseudo-hyperbolic-distance`(1) it follows that $|1-\bar wz|=1+T^2$. Since $|\bar wz|=T^2$, this gives $\bar wz=-T^2$, that is,
$z=-w$. So $\delta(t)=u\tanh(t/2)$ for all $t\in\mathbb{R}$, and $\gamma=\varphi_{-a}\circ\delta=\gamma_{a,u}$. The pair is unique, since
$a=\gamma(0)$ and $u=\varphi_a(\gamma(1))/\tanh(1/2)$.
:::

:::{prf:theorem} The lines of the Poincaré disc
:label: thm-poincare-disc-lines

The lines of the Poincaré disc are the diameters of $\mathbb{D}$ and the sets
$$
\{z\in\mathbb{D}:|z-c|=R\}\quad\text{with }c\in\mathbb{C},\ R>0,\text{ and }|c|^2=1+R^2.
$$
The line $\gamma_{a,u}(\mathbb{R})$ is a diameter if and only if $\operatorname{Im}(\bar ua)=0$. Otherwise it is the second set with
$$
c=\frac{i(u-\bar ua^2)}{2\operatorname{Im}(\bar ua)},\qquad R=\frac{1-|a|^2}{2|\operatorname{Im}(\bar ua)|}.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-poincare-disc-geodesics` the lines are the sets $\gamma_{a,u}(\mathbb{R})$. A point $z\in\mathbb{D}$ lies on
$\gamma_{a,u}(\mathbb{R})$ if and only if $\varphi_a(z)=u\tanh(t/2)$ for some $t\in\mathbb{R}$. Since $|\varphi_a(z)|<1$, this holds if and only if
$\bar u\varphi_a(z)$ is real. Multiplying by the positive number $|1-\bar az|^2$, we obtain the condition
$$
0=\operatorname{Im}\bigl(\bar u(z-a)(1-a\bar z)\bigr)=\operatorname{Im}(\bar uz-\bar ua|z|^2-\bar ua+\bar ua^2\bar z).
$$
Let $A=\operatorname{Im}(\bar ua)$ and $B=\bar u-u\bar a^2$. Since $\operatorname{Im}(\bar ua^2\bar z)=-\operatorname{Im}(u\bar a^2z)$, the condition is
$$
\operatorname{Im}(Bz)=A(1+|z|^2).
$$

Suppose that $A=0$. Then $a=ku$ with a real number $k$, and $B=(1-k^2)\bar u$. The condition says that $\bar uz$ is real, so the line is the
diameter $\{su:-1<s<1\}$. Every diameter is obtained, with $a=0$.

Suppose that $A\ne0$, and let $c=i\bar B/(2A)$ and $R=(1-|a|^2)/(2|A|)$, as in the theorem. Then
$\operatorname{Re}(\bar cz)=\operatorname{Im}(Bz)/(2A)$, so the condition says that $|z|^2-2\operatorname{Re}(\bar cz)+1=0$, that is,
$|z-c|^2=|c|^2-1$. The number $\zeta=\bar ua$ satisfies $|\zeta|=|a|$, $\operatorname{Im}\zeta=A$, and
$\operatorname{Re}(\zeta^2)=|a|^2-2A^2$. So
$$
|B|^2=1+|a|^4-2\operatorname{Re}(\zeta^2)=(1-|a|^2)^2+4A^2,
$$
and $|c|^2-1=(|B|^2-4A^2)/(4A^2)=R^2$. So the line is the set $\{z\in\mathbb{D}:|z-c|=R\}$, and $|c|^2=1+R^2$. It is not a diameter, since
$|0-c|\ne R$.

Conversely let $c\in\mathbb{C}$ and $R>0$ with $|c|^2=1+R^2$. Let $w=c/|c|$ and $k=|c|-R$. Since $(|c|-R)(|c|+R)=1$ and $|c|>1$, we have
$0<k<1$ and $1/k=|c|+R$. Let $a=kw$ and $u=iw$. Then $A=\operatorname{Im}(-ik)=-k$ and $\bar B=u-\bar ua^2=i(1+k^2)w$. So the formulas above give the
centre
$$
\frac{i\cdot i(1+k^2)w}{-2k}=\frac12\Bigl(\frac1k+k\Bigr)w=|c|w=c
$$
and the radius $\frac12(\frac1k-k)=R$. So the set $\{z\in\mathbb{D}:|z-c|=R\}$ is the line $\gamma_{a,u}(\mathbb{R})$.
:::

:::{prf:theorem} Line through two points of the disc
:label: thm-poincare-disc-line-two-points

Let $z,w\in\mathbb{D}$ with $z\ne w$. There is exactly one line of the Poincaré disc that contains $z$ and $w$. If
$\operatorname{Im}(\bar wz)=0$, it is a diameter. Otherwise it is the part inside $\mathbb{D}$ of the circle orthogonal to the unit circle with centre
$$
c=\frac{i\bigl((1+|z|^2)w-(1+|w|^2)z\bigr)}{2\operatorname{Im}(\bar wz)}.
$$
:::

:::{prf:proof}
The isometry $\varphi_z$ takes $z$ to $0$ and $w$ to a point $y\ne0$. Isometries and their inverses take lines to lines, so we have to show that there is
exactly one line through $0$ and $y$. By {prf:ref}`thm-poincare-disc-lines` the lines through $0$ are the diameters, since $|c|\ne R$ if
$|c|^2=1+R^2$. Exactly one diameter contains $y$.

If $\operatorname{Im}(\bar wz)=0$, then one of $z$ and $w$ is a real multiple of the other, so they lie on a diameter, and this is the line. Suppose
that $\operatorname{Im}(\bar wz)\ne0$. Then no diameter contains $z$ and $w$. So the line is given by a circle orthogonal to the unit circle. Let
$c$ be its centre and $R$ its radius. Since $|z-c|^2=R^2=|c|^2-1$, and similarly for $w$, we have
$$
\operatorname{Re}(\bar cz)=\frac{1+|z|^2}2,\qquad\operatorname{Re}(\bar cw)=\frac{1+|w|^2}2.
$$
These are two real linear equations for the real and imaginary parts of $c$. Their determinant is $\pm\operatorname{Im}(\bar wz)\ne0$, so they
have exactly one solution. The number $c$ of the theorem is a solution: with $\alpha=(1+|z|^2)/2$, $\beta=(1+|w|^2)/2$, and
$D=\operatorname{Im}(\bar wz)$ we have $\bar c=-i(\alpha\bar w-\beta\bar z)/D$, so
$\operatorname{Re}(\bar cz)=\alpha\operatorname{Im}(\bar wz)/D=\alpha$ and
$\operatorname{Re}(\bar cw)=-\beta\operatorname{Im}(\bar zw)/D=\beta$.
:::

:::{prf:theorem} Hyperbolic discs are Euclidean discs
:label: thm-poincare-disc-discs

Let $a\in\mathbb{D}$ and $r>0$, and let $t=\tanh(r/2)$ and
$$
c=\frac{(1-t^2)\,a}{1-t^2|a|^2},\qquad\rho=\frac{t(1-|a|^2)}{1-t^2|a|^2}.
$$
Then
$$
\{z\in\mathbb{D}:d(a,z)<r\}=\{z\in\mathbb{C}:|z-c|<\rho\},
$$
and the same holds with $\le$ or $=$ in place of $<$ on both sides.
:::

:::{prf:proof}
Let $D=1-t^2|a|^2$, which is positive. For all $z\in\mathbb{C}$ we have
$$
|z-a|^2-t^2|1-\bar az|^2=D\bigl(|z-c|^2-\rho^2\bigr).
$$
Indeed, the left-hand side is $D|z|^2-2(1-t^2)\operatorname{Re}(\bar az)+|a|^2-t^2$. On the right-hand side the terms with $z$ are the same, since
$Dc=(1-t^2)a$, and the constant term is
$$
D(|c|^2-\rho^2)=\frac{(1-t^2)^2|a|^2-t^2(1-|a|^2)^2}{D}=\frac{(|a|^2-t^2)D}{D}=|a|^2-t^2.
$$
Let $z\in\mathbb{D}$. Then $d(a,z)<r$ if and only if $|z-a|<t|1-\bar az|$, by
{prf:ref}`prop-poincare-disc-formulas`(1), and by the identity this holds if and only if $|z-c|<\rho$. The same holds with $\le$ and with $=$.
Now let $z\in\mathbb{C}$ with $|z|\ge1$. By {prf:ref}`prop-disc-moebius`(1), $|z-a|\ge|1-\bar az|$, and $|z-a|>0$. Since $t<1$, we have
$|z-a|>t|1-\bar az|$, so $|z-c|>\rho$. So all points of the closed disc with centre $c$ and radius $\rho$ lie in $\mathbb{D}$.
:::

:::{prf:example}
:label: ex-poincare-disc-lines

1. Let $z=1/2$ and $w=i/2$. Then $\operatorname{Im}(\bar wz)=-1/4$, and the formula of
   {prf:ref}`thm-poincare-disc-line-two-points` gives $c=\frac54(1+i)$. So $R^2=|c|^2-1=\frac{25}8-1=\frac{17}8$.
1. Let $a=1/2$ and $r=\log3$. Then $t=\tanh(r/2)=(3-1)/(3+1)=1/2$, and {prf:ref}`thm-poincare-disc-discs` gives
   $c=\frac38/\frac{15}{16}=\frac25$ and $\rho=\frac38/\frac{15}{16}=\frac25$. The point $0$ lies on the boundary of this disc, in accordance with
   $d(0,1/2)=\log3$.
1. The circle with centre $\frac54i$ and radius $\frac34$ is orthogonal to the unit circle, since $\frac{25}{16}=1+\frac9{16}$. It gives a line through
   $i/2$. All points of this line have imaginary part at least $1/2$, so it does not meet the diameter $\{s:-1<s<1\}$. The diameter through $i/2$ does meet it, at
   $0$.
:::

% history

Poincaré described the lines of the upper half-plane in 1882 as the circles with centre on the real axis, and he
noted that they satisfy the theorems of Lobachevsky's geometry (Section II of {cite}`Poincare1882`). Vertical half-lines occur in the same
memoir as sides of a triangle with a vertex at infinity (Section VII, p. 38 of {cite}`Poincare1882`). A linear fractional map that takes the
half-plane to the disc takes circles and lines to circles and lines and preserves angles. This is how Voight obtains the lines of the disc
from those of the half-plane (Section 33.7 of {cite}`Voight2021`).

In a paper dated February 1915, Pick measured distances in the unit disc so that the circles orthogonal to the unit circle are the shortest lines. He
defined the distance, “in the known way”, as the logarithm of a cross-ratio: that of the two points and the two points where the line through them
meets the unit circle (p. 1 of {cite}`Pick1915`).

Beardon and Minda define the lines of the disc by orthogonal circles, and leave the centre and the radius of a hyperbolic disc as an exercise
(Section 2 of {cite}`BeardonMinda2007`). Krantz obtains the curve of least length between two points from a segment that starts at $0$, by an automorphism of the disc
(Proposition 2.3.17 of {cite}`Krantz2006`). The proof of {prf:ref}`thm-poincare-disc-lines` by an equation for the line in the disc is
elementary, and it gives the centre and the radius of the circle.

% formalisation-note

Lines and discs of the Poincaré disc are formalised in Tau Ceti (the Tau Ceti contributors), in the subfolder `Poincare` of
the folder `TauCeti/Analysis/Complex/Conformal`. The files are `Geodesic.lean` and `Betweenness.lean` for the distance-preserving
maps, `OrthogonalCircle.lean` for the lines, and `Ball.lean` for the discs. The hyperbolic distance is there half of the
distance of this page, so the parameter $t$ of a line there is $2t$ here, and a disc of radius $r$ there has the radius $2r$ here.
