(sec-conics-in-the-projective-plane)=
# Conics in the projective plane

A conic in a projective plane is given by a homogeneous equation of degree $2$ in three variables. Over the real numbers the conics that
have more than one point and contain no line are the ellipses, the parabolas, and the hyperbolas, together with their points at infinity.

For example, the unit circle has the equation $x^2+y^2=1$. With $x=x_1/x_0$ and $y=x_2/x_0$ it becomes

$$
x_1^2+x_2^2-x_0^2=0.
$$

The line of slope $m$ through the point $(-1,0)$ has the equation $y=m(x+1)$. It meets the circle in $(-1,0)$ and in exactly one other
point,

$$
\Bigl(\frac{1-m^2}{1+m^2},\frac{2m}{1+m^2}\Bigr).
$$

For $m=\frac12$ this is the point $(\frac35,\frac45)$. With $m=t/s$ the points are

$$
[s^2+t^2,\,s^2-t^2,\,2st],
$$

and $[s,t]=[0,1]$ gives the point $[1,-1,0]$, which is $(-1,0)$. So the points of the circle correspond to the points $[s,t]$ of a
projective line, and the points with rational coordinates correspond to the rational numbers $m$ and one more point.

A conic is determined by five of its points, if no four of them are on a line. For example, a polynomial of degree $2$ in $x$ and $y$ is
zero at the points $(\pm1,0)$ and $(0,\pm1)$ if and only if it has the form $\lambda(x^2+y^2-1)+\mu xy$. It is also zero at $(2,2)$ if and
only if $7\lambda+4\mu=0$. So

$$
4(x^2+y^2-1)-7xy=0
$$

is the only conic that contains the five points. It is an ellipse.

This page contains:

* {prf:ref}`def-projective-conic`: conics over an arbitrary field, their singular points, and their tangents;
* {prf:ref}`prop-degenerate-conics`: conics and lines, and degenerate conics;
* {prf:ref}`thm-parametrisation-of-a-conic`: the parametrisation of a nondegenerate conic by a projective line;
* {prf:ref}`thm-conic-through-five-points`: conics through four and through five points;
* {prf:ref}`thm-chasles-steiner`: the Chasles–Steiner theorem on projective pencils;
* {prf:ref}`thm-pascal`: Pascal's theorem;
* {prf:ref}`thm-braikenridge-maclaurin`: its converse, the Braikenridge–Maclaurin theorem;
* {prf:ref}`cor-brianchon`: Brianchon's theorem;
* {prf:ref}`prop-polars-of-a-conic`: the polar of a point, and the diagonal triangle of a quadrangle;
* {prf:ref}`thm-pencils-of-conics`: pencils of conics;
* {prf:ref}`def-ellipse-parabola-hyperbola` and {prf:ref}`thm-affine-conics`: ellipses, parabolas, and hyperbolas in an affine
  plane;
* {prf:ref}`thm-euclidean-conics`: the canonical equations in a Euclidean plane;
* {prf:ref}`def-foci-of-a-conic` and {prf:ref}`thm-foci-of-conics`: foci, directrices, and the eccentricity.

**Conventions.** The letter $K$ denotes a field of any characteristic, and $V$ is a vector space of dimension $3$ over $K$. So
$\mathbb{P}(V)$ is a projective plane. For a quadratic form $Q$ on $V$ with the polar form $P_Q$ we have

$$
Q(sv+tw)=s^2Q(v)+stP_Q(v,w)+t^2Q(w)
$$

for $v,w\in V$ and $s,t\in K$. For a linear form $\varphi\neq0$ on $V$ let $H_\varphi=\mathbb{P}(\ker\varphi)$ be the line with the equation
$\varphi=0$. The line through two different points $p$ and $q$ is $pq$, and $\Lambda_p$ is the pencil of the lines through $p$
({prf:ref}`def-perspectivity`).

(sec-conics-and-tangents)=
## Conics and their tangents

:::{prf:definition} Conics
:label: def-projective-conic

Let $K$ be a field, and let $V$ be a vector space of dimension $3$ over $K$. A *conic* in $\mathbb{P}(V)$ is a set $[Q]=\{cQ:c\in
K^\times\}$, where $Q\neq0$ is a quadratic form on $V$. Its *points* are the elements of

$$
Z(Q)=\{[v]\in\mathbb{P}(V):Q(v)=0\}.
$$

A point $[v]$ of $Z(Q)$ is *singular* if $P_Q(v,w)=0$ for all $w\in V$, and otherwise it is *nonsingular*. The conic is
*nondegenerate* if it has no singular point, and otherwise it is *degenerate*. If $p=[v]$ is a nonsingular point, then the line

$$
T_p=\{[w]\in\mathbb{P}(V):P_Q(v,w)=0\}
$$

is the *tangent* of $[Q]$ at $p$. Conics $[Q]$ in $\mathbb{P}(V)$ and $[Q']$ in $\mathbb{P}(V')$ are *projectively equivalent* if
there are a bijective linear map $f\colon V\to V'$ and $c\in K^\times$ with $Q'(f(v))=cQ(v)$ for all $v\in V$.
:::

The tangent $T_p$ contains $p$, since $P_Q(v,v)=Q(2v)-2Q(v)=2Q(v)=0$. Let $K$ have a characteristic different from $2$. Then a conic is a
quadric in the sense of {prf:ref}`def-projective-quadric`. If $P_Q(v,w)=0$ for all $w$, then $2Q(v)=P_Q(v,v)=0$. So the singular
points are the points of the vertex, and a conic is nondegenerate if and only if its rank is $3$.

In characteristic $2$ the definition has to be read with care: a conic without points is nondegenerate, even if its polar form is zero. An
example is $x_0^2+sx_1^2+tx_2^2=0$ over the field $\mathbb{F}_2(s,t)$ of the rational functions in two variables. The statements below
about nondegenerate conics over fields of characteristic $2$ are for conics with at least one point.

:::{prf:proposition} Degenerate conics
:label: prop-degenerate-conics

Let $K$ be a field, and let $[Q]$ be a conic in the projective plane $\mathbb{P}(V)$ over $K$.

1. Let $\varphi\neq0$ be a linear form on $V$. Then $H_\varphi$ contains at most two points of $Z(Q)$, or $Q=\varphi\psi$ with a linear
   form $\psi\neq0$.
1. Let $p$ be a nonsingular point of $[Q]$. Every line through $p$ that is different from $T_p$ contains exactly one point of $Z(Q)$ that
   is different from $p$. We have $T_p\cap Z(Q)=\{p\}$ or $T_p\subseteq Z(Q)$.
1. Let $[Q]$ be degenerate. Then exactly one of the following holds:

   * $Q=\varphi\psi$ with linearly independent linear forms, and $Z(Q)$ is the union of the two lines $H_\varphi$ and $H_\psi$;
   * $Q=c\varphi^2$ with a linear form $\varphi\neq0$ and $c\in K^\times$, and $Z(Q)$ is the line $H_\varphi$;
   * $Q$ is not a product of two linear forms, and $Z(Q)$ consists of one point.

1. If $[Q]$ is nondegenerate, then $Z(Q)$ contains no line, and no three different points of $Z(Q)$ are collinear. Every product of two
   linear forms that are not zero defines a degenerate conic.
:::

:::{prf:proof}

(1) By {prf:ref}`prop-hypersurfaces-and-lines`(2) the line contains at most two points of $Z(Q)$, or the restriction of $Q$ to
$\ker\varphi$ is zero. In the second case we choose coordinates with $x_0=\varphi$. In $Q=\sum_{i\leq j}a_{ij}x_ix_j$ the coefficients
$a_{11}$, $a_{12}$, and $a_{22}$ are zero. So $Q=x_0(a_{00}x_0+a_{01}x_1+a_{02}x_2)$.

(2) Let $p=[v]$. A line through $p$ consists of the points $[sv+tw]$ for some $w$, and

$$
Q(sv+tw)=t\bigl(sP_Q(v,w)+tQ(w)\bigr).
$$

The line is $T_p$ if and only if $P_Q(v,w)=0$. If $P_Q(v,w)\neq0$, then the only point of $Z(Q)$ with $t\neq0$ is the one with $s=-Q(w)$ and
$t=P_Q(v,w)$. If $P_Q(v,w)=0$, then $Q(sv+tw)=t^2Q(w)$, and all points of the line belong to $Z(Q)$ or only $p$.

(3) Let $[v]$ be a singular point. Then $Q(xv+w)=Q(w)$ for $x\in K$ and $w\in V$. We choose coordinates in which $v$ is the first basis
vector. Then $Q=f(x_1,x_2)$ with a binary form $f\neq0$ of degree $2$. If $f$ has no zero except $(0,0)$, then $[v]$ is the only point of
$Z(Q)$. If $f(a,b)=0$ with $(a,b)\neq(0,0)$, then $bx_1-ax_2$ divides $f$ by {prf:ref}`lem-linear-factors-of-binary-forms`(1). So $f$ is a
product of two linear forms, and $Q=\varphi\psi$. If $\varphi$ and $\psi$ are linearly dependent, this is the second case, and otherwise it
is the first one. The set $Z(Q)$ of a product contains a line, so the cases exclude each other.

(4) Let $Q=\varphi\psi$ with $\varphi,\psi\neq0$. There is $v\neq0$ with $\varphi(v)=\psi(v)=0$, and
$P_Q(v,w)=\varphi(v)\psi(w)+\varphi(w)\psi(v)=0$ for all $w$. So $[v]$ is singular. By (1) a conic that contains a line or three different
points of a line is of this form.
:::

:::{prf:theorem} Parametrisation of a conic
:label: thm-parametrisation-of-a-conic

Let $K$ be a field, and let $[Q]$ be a nondegenerate conic in the projective plane $\mathbb{P}(V)$ over $K$ with at least one point.

1. The conic $[Q]$ is projectively equivalent to the conic $x_0x_2-x_1^2=0$ in $\mathbb{P}^2(K)$.
1. The map

   $$
   \nu\colon\mathbb{P}^1(K)\to\mathbb{P}^2(K),\qquad[s,t]\mapsto[s^2,st,t^2],
   $$

   is a bijection onto the set $C$ of the points of the conic $x_0x_2-x_1^2=0$. In particular, if $K$ has $q$ elements, then $[Q]$ has $q+1$
   points.
1. The line through two different points $\nu([s,t])$ and $\nu([s',t'])$ of $C$ has the equation

   $$
   tt'x_0-(st'+s't)x_1+ss'x_2=0.
   $$

   For $[s',t']=[s,t]$ this is the equation of the tangent at $\nu([s,t])$.
1. For every $g\in\operatorname{GL}_2(K)$ there is $h\in\operatorname{GL}_3(K)$ with $\mathbb{P}(h)\circ\nu=\nu\circ\mathbb{P}(g)$. If
   $p_1,p_2,p_3$ are three different points of $Z(Q)$, and $q_1,q_2,q_3$ are also three different points of $Z(Q)$, then there is an element
   of $\operatorname{PGL}(V)$ that takes $Z(Q)$ to itself and $p_i$ to $q_i$ for $i=1,2,3$.
1. If $K$ has the characteristic $2$, then all tangents of $[Q]$ pass through one point, which is not on $Z(Q)$. Otherwise different
   points of $Z(Q)$ have different tangents, and no three different tangents pass through one point.
:::

:::{prf:proof}

(1) Let $[e]$ be a point of $Z(Q)$. It is nonsingular, so there is $w$ with $P_Q(e,w)=1$. Let $f=w-Q(w)e$. Then $P_Q(e,f)=1$, because
$P_Q(e,e)=2Q(e)=0$, and $Q(f)=Q(w)-Q(w)P_Q(w,e)=0$. So $e$ and $f$ are linearly independent. Let $(e,f,u')$ be a basis of $V$, and let
$u=u'-P_Q(f,u')e-P_Q(e,u')f$. Then $P_Q(e,u)=P_Q(f,u)=0$, and

$$
Q(xe+yf+zu)=xy+\kappa z^2\qquad\text{with }\kappa=Q(u).
$$

If $\kappa=0$, then $[u]$ would be a singular point. So $\kappa\neq0$, and $-\kappa^{-1}Q(xe+yf+zu)=(-\kappa^{-1}x)y-z^2$. With
$x_0=-\kappa^{-1}x$, $x_1=z$, and $x_2=y$ this is $x_0x_2-x_1^2$.

(2) The points $\nu([s,t])$ belong to $C$. Let $[x_0,x_1,x_2]\in C$. If $x_0\neq0$, then the point is
$[x_0^2,x_0x_1,x_0x_2]=\nu([x_0,x_1])$. If $x_0=0$, then $x_1=0$, and the point is $\nu([0,1])$. If $s\neq0$, then $[s,t]=[s^2,st]$ is
determined by $\nu([s,t])$, and for $s=0$ the first coordinate of $\nu([s,t])$ is $0$. So $\nu$ is injective.

(3) The linear form in the statement is not zero. Indeed, if $tt'=ss'=0$, then either $t=s'=0$ or $s=t'=0$, and $st'+s't\neq0$. At
$(a^2,ab,b^2)$ it has the value

$$
tt'a^2-(st'+s't)ab+ss'b^2=(ta-sb)(t'a-s'b).
$$

So it is zero at both points. The polar form of $x_0x_2-x_1^2$ at $(s^2,st,t^2)$ and $x$ is $t^2x_0-2stx_1+s^2x_2$, and this is the second
statement.

(4) Let $(S',T')$ be the linear forms in two variables $S$ and $T$ that are given by $g$. The products $S'^2$, $S'T'$, and $T'^2$ are
linear combinations of $S^2$, $ST$, and $T^2$, and the coefficients form a matrix $h$. So
$\mathbb{P}(h)(\nu([s,t]))=\nu(\mathbb{P}(g)([s,t]))$, if $h$ is invertible. As $S^2$, $ST$, and $T^2$ are linearly independent, $h$ is
determined by $g$, and products go to products. So the matrix that belongs to $g^{-1}$ is the inverse of $h$. By (1) we can assume for the
second statement that $[Q]$ is the conic $x_0x_2-x_1^2=0$. Let $p_i=\nu(a_i)$ and $q_i=\nu(b_i)$. By
{prf:ref}`thm-projective-linear-group-on-frames`(4) there is $g$ with $\mathbb{P}(g)(a_i)=b_i$ for $i=1,2,3$, and $\mathbb{P}(h)$ has the
required properties.

(5) We can again assume that $[Q]$ is the conic $x_0x_2-x_1^2=0$. In characteristic $2$ the tangent at $\nu([s,t])$ has the equation
$t^2x_0+s^2x_2=0$, and it contains the point $[0,1,0]$, which is not in $C$. Let the characteristic be different from $2$. Let $[s_i,t_i]$
for $i=1,2,3$ be different points. The tangents at $\nu([s_i,t_i])$ have a common point if and only if the rows $(t_i^2,-2s_it_i,s_i^2)$
are linearly dependent. This is equivalent to the linear dependence of the rows $(s_i^2,s_it_i,t_i^2)$, which means that the points
$\nu([s_i,t_i])$ are collinear. By {prf:ref}`prop-degenerate-conics`(4) they are not. In particular the three tangents are
different. As $C$ has at least three points, different points have different tangents.
:::

The conic $x_0x_2-x_1^2=0$ is nondegenerate in every characteristic. Its polar form at $v$ and $w$ is $v_0w_2+v_2w_0-2v_1w_1$. If this is
zero for all $w$, then $v_0=v_2=0$, and $v$ is a zero of the form only for $v=0$. Over an algebraically closed field the nondegenerate
conics are given by the irreducible forms, and the map $\nu$ is an isomorphism of varieties from the projective line to the conic
({prf:ref}`prop-irreducible-conics`).

:::{prf:theorem} Conics through four and five points
:label: thm-conic-through-five-points

Let $K$ be a field, and let $\mathbb{P}(V)$ be a projective plane over $K$.

1. Let $p_1,\dots,p_4$ be four points of which no three are collinear, and let $\ell_{ij}$ be a linear form whose line is $p_ip_j$. The
   quadratic forms on $V$ that are zero at $p_1,\dots,p_4$ are a vector space of dimension $2$. Any two of the three forms

   $$
   \ell_{12}\ell_{34},\qquad\ell_{13}\ell_{24},\qquad\ell_{14}\ell_{23}
   $$

   are a basis of this space.
1. Let $p_1,\dots,p_5$ be five different points. At least one conic contains them. If no four of them are collinear, then exactly one
   conic contains them. If four of them are collinear, then more than one conic contains them.
1. If no three of the five points are collinear, then the conic in (2) is nondegenerate.
:::

:::{prf:proof}

(1) By {prf:ref}`thm-projective-linear-group-on-frames` we can assume that the points are $[1,0,0]$, $[0,1,0]$, $[0,0,1]$, and $[1,1,1]$. A
quadratic form is zero at them if and only if it is

$$
ax_0x_1+bx_1x_2+cx_2x_0\qquad\text{with }a+b+c=0.
$$

So these forms are a space of dimension $2$. Up to factors the three products are $x_2(x_0-x_1)$, $x_1(x_0-x_2)$, and $x_0(x_1-x_2)$. They
have the coefficients $(a,b,c)=(0,-1,1)$, $(1,-1,0)$, and $(1,0,-1)$, and any two of these are linearly independent.

(2) By {prf:ref}`prop-quadratic-and-bilinear-forms`(2) the quadratic forms on $V$ are a space of dimension $6$. The condition
$Q(v_i)=0$ for $p_i=[v_i]$ is linear. So there is $Q\neq0$ with $Q(v_i)=0$ for $i=1,\dots,5$.

If no three of the points are collinear, then by (1) the forms that are zero at $p_1,\dots,p_4$ are a space of dimension $2$, and the
linear map $Q\mapsto Q(v_5)$ is not zero on it, since $\ell_{12}\ell_{34}(v_5)\neq0$. So its kernel has the dimension $1$. Let three of the
points, say $p_1,p_2,p_3$, be on a line $H_\varphi$, and let $p_4$ and $p_5$ not be on it. If $Q$ is zero at the five points, then
$Q=\varphi\psi$ by {prf:ref}`prop-degenerate-conics`(1), and $\psi$ is zero at $p_4$ and $p_5$. So $\psi$ is determined up to a
factor, and so is $Q$. If four of the points are on the line $H_\varphi$, then $[\varphi\psi]$ contains the five points for every line
$H_\psi$ through the fifth one.

(3) By {prf:ref}`prop-degenerate-conics`(3) the points of a degenerate conic are contained in the union of two lines. If this union
contains five points, then one of the lines contains three of them.
:::

(sec-steiner-pascal-brianchon)=
## Projective pencils and hexagons

:::{prf:theorem} Chasles–Steiner theorem
:label: thm-chasles-steiner

Let $K$ be a field, and let $\mathbb{P}(V)$ be a projective plane over $K$.

1. Let $[Q]$ be a nondegenerate conic in $\mathbb{P}(V)$ with at least one point. For $p\in Z(Q)$ let $\gamma_p\colon Z(Q)\to\Lambda_p$
   be the map with $\gamma_p(q)=pq$ for $q\neq p$ and $\gamma_p(p)=T_p$. It is a bijection. For $p,p'\in Z(Q)$ the map
   $\gamma_{p'}\circ\gamma_p^{-1}\colon\Lambda_p\to\Lambda_{p'}$ is a projectivity. So for points $q_1,\dots,q_4$ of $Z(Q)$, of which the
   first three are different, the cross-ratio

   $$
   \bigl(\gamma_p(q_1),\gamma_p(q_2);\gamma_p(q_3),\gamma_p(q_4)\bigr)
   $$

   is the same for all $p\in Z(Q)$.
1. Let $p$ and $p'$ be different points of $\mathbb{P}(V)$, let $\gamma\colon\Lambda_p\to\Lambda_{p'}$ be a projectivity, and let $C$ be
   the set of the points that are contained in $g\cap\gamma(g)$ for some $g\in\Lambda_p$. If $\gamma(pp')=pp'$, then $C$ is the union of
   $pp'$ and a line that contains neither $p$ nor $p'$. If $\gamma(pp')\neq pp'$, then $C=Z(Q)$ for a nondegenerate conic $[Q]$ that
   contains $p$ and $p'$. Its tangent at $p$ is $\gamma^{-1}(pp')$, and its tangent at $p'$ is $\gamma(pp')$.
:::

:::{prf:proof}

For a point $p$ let $p^0$ be the line of the dual plane $\mathbb{P}(V^*)$ that consists of the points $[\varphi]$ with $p\in H_\varphi$. By
{prf:ref}`prop-cross-ratio-of-four-lines`(2) and {prf:ref}`prop-pencils-of-hyperplanes`(2), applied to a line that does not contain $p$,
the bijection $[\varphi]\mapsto H_\varphi$ from $p^0$ to $\Lambda_p$ is a projectivity. So the coefficients of the equation of a line are
homogeneous coordinates on $\Lambda_p$.

(1) By {prf:ref}`thm-parametrisation-of-a-conic`(1) we can assume that $[Q]$ is the conic $x_0x_2-x_1^2=0$. Let $p=\nu([s_0,t_0])$. By
{prf:ref}`thm-parametrisation-of-a-conic`(3) the line $\gamma_p(\nu([s,t]))$ has the coefficients

$$
(t_0t,\,-s_0t-t_0s,\,s_0s).
$$

This depends on $(s,t)$ by a linear map that is injective. So $\gamma_p\circ\nu$ is a projectivity from $\mathbb{P}^1(K)$ to $\Lambda_p$. It
follows that $\gamma_p$ is a bijection, and that $\gamma_{p'}\circ\gamma_p^{-1}=(\gamma_{p'}\circ\nu)\circ(\gamma_p\circ\nu)^{-1}$ is a
projectivity. Projectivities preserve the cross-ratio.

(2) We choose coordinates with $p=[1,0,0]$ and $p'=[0,0,1]$. The lines of $\Lambda_p$ have the equations $ax_1+bx_2=0$, and those of
$\Lambda_{p'}$ have the equations $cx_0+dx_1=0$. The line $pp'$ is $x_1=0$. There is an invertible matrix
$M=\begin{pmatrix}m_{11}&m_{12}\\m_{21}&m_{22}\end{pmatrix}$ such that $\gamma$ takes the line with the coefficients $(a,b)$ to the one
with $(c,d)^{\mathsf T}=M(a,b)^{\mathsf T}$. So a point $[x_0,x_1,x_2]$ belongs to $C$ if and only if there is $(a,b)\neq(0,0)$ with

$$
(x_1,x_2)\begin{pmatrix}a\\b\end{pmatrix}=0\qquad\text{and}\qquad(x_0,x_1)M\begin{pmatrix}a\\b\end{pmatrix}=0.
$$

This holds if and only if the rows $(x_1,x_2)$ and $(x_0,x_1)M$ are linearly dependent, that is, if $Q(x)=0$ for

$$
Q(x)=x_1(m_{12}x_0+m_{22}x_1)-x_2(m_{11}x_0+m_{21}x_1).
$$

The line $pp'$ has the coefficients $(a,b)=(1,0)$, and $\gamma(pp')$ has the coefficients $(m_{11},m_{21})$. So $\gamma(pp')=pp'$ if and
only if $m_{11}=0$.

Let $m_{11}=0$. Then $m_{12}$ and $m_{21}$ are not zero, and $Q=x_1(m_{12}x_0+m_{22}x_1-m_{21}x_2)$. So $C$ is the union of $pp'$ and a line
that contains neither $p$ nor $p'$.

Let $m_{11}\neq0$. With $y_0=x_0+\frac{m_{21}}{m_{11}}x_1$ and $y_2=x_2-\frac{m_{12}}{m_{11}}x_1$ we get

$$
Q=-m_{11}y_0y_2+\frac{\det M}{m_{11}}x_1^2.
$$

Let $[v]$ be a singular point. For all $w$ with $x_1(w)=0$ we have

$$
0=P_Q(v,w)=-m_{11}\bigl(y_0(v)y_2(w)+y_2(v)y_0(w)\bigr).
$$

So $y_0(v)=y_2(v)=0$. As $Q(v)=0$, also $x_1(v)=0$. This is impossible, so $[Q]$ is nondegenerate. It contains $p$ and $p'$. Let
$g=\gamma^{-1}(pp')$. Then $g\neq pp'$, and $g\cap\gamma(g)=\{p\}$. A point $x\neq p$ of $C$ on $g$ would be on no other line of
$\Lambda_p$, so it would be in $g\cap\gamma(g)$. So $g\cap Z(Q)=\{p\}$, and by {prf:ref}`prop-degenerate-conics`(2) the line $g$ is
the tangent at $p$. For $p'$ the argument is the same with $\gamma^{-1}$.
:::

The number in (1) is called the *cross-ratio of the four points on the conic*. By the proof it is the cross-ratio of the four points of
$\mathbb{P}^1(K)$ that belong to them by the parametrisation.

Every nondegenerate conic $[Q]$ with a point comes from two projective pencils as in (2), and the centres can be any two different points
$p$ and $p'$ of $Z(Q)$. Indeed, let $\gamma=\gamma_{p'}\circ\gamma_p^{-1}$. Every $q\in Z(Q)$ is on the lines $\gamma_p(q)$ and
$\gamma_{p'}(q)$, and these are different because $\gamma(pp')=T_{p'}\neq pp'$. So $q$ is their only common point, and the set $C$ in (2)
is $Z(Q)$.

:::{prf:theorem} Pascal's theorem
:label: thm-pascal

Let $K$ be a field, let $[Q]$ be a conic in a projective plane over $K$, and let $p_1,\dots,p_6$ be six different points of $Z(Q)$ of which
no three are collinear. Then the three points

$$
A=p_1p_2\cap p_4p_5,\qquad B=p_2p_3\cap p_5p_6,\qquad C=p_3p_4\cap p_6p_1
$$

are collinear.
:::

:::{prf:proof}

For $i\neq j$ let $\ell_{ij}$ be a linear form whose line is $p_ip_j$. We apply {prf:ref}`thm-conic-through-five-points`(1) to
$p_1,p_2,p_3,p_4$ and to $p_4,p_5,p_6,p_1$. There are $\alpha,\beta,\gamma,\delta\in K$ with

$$
Q=\alpha\ell_{12}\ell_{34}+\beta\ell_{23}\ell_{14}=\gamma\ell_{45}\ell_{16}+\delta\ell_{56}\ell_{14}.
$$

So

$$
\alpha\ell_{12}\ell_{34}-\gamma\ell_{45}\ell_{16}=\ell_{14}m\qquad\text{with }m=\delta\ell_{56}-\beta\ell_{23}.
$$

If $\delta$ were $0$, then $p_2$ and $p_3$ would be on the lines $p_4p_5$ and $p_1p_6$, and three of the points would be collinear. So
$\delta\neq0$. The lines $p_5p_6$ and $p_2p_3$ are different, so $m\neq0$.

The left side is zero at $A$. The point $A$ is not on $p_1p_4$, since otherwise it would be $p_1$, which is not on $p_4p_5$. So $m$ is zero
at $A$. The left side is also zero at $C$. The point $C$ is not on $p_1p_4$, since otherwise it would be $p_4$, which is not on $p_6p_1$.
So $m$ is zero at $C$. Since $\ell_{56}$ and $\ell_{23}$ are zero at $B$, so is $m$. So the three points are on the line $m=0$.
:::

The six points are the vertices of a hexagon, and $A$, $B$, and $C$ are the common points of its opposite sides. If $[Q]$ is a pair of
lines $\ell$ and $m$, and $p_1,p_3,p_5$ are on $\ell$ and $p_2,p_4,p_6$ on $m$, all different from the common point, then the three points
are also collinear. This is the theorem of Pappus ({prf:ref}`thm-pappus`).

:::{prf:theorem} Braikenridge–Maclaurin theorem
:label: thm-braikenridge-maclaurin

Let $K$ be a field, and let $p_1,\dots,p_6$ be six different points of a projective plane over $K$ of which no three are collinear. If the
three points

$$
A=p_1p_2\cap p_4p_5,\qquad B=p_2p_3\cap p_5p_6,\qquad C=p_3p_4\cap p_6p_1
$$

are collinear, then there is exactly one conic that contains $p_1,\dots,p_6$, and it is nondegenerate.
:::

:::{prf:proof}

Let $\ell_{ij}$ be as in the proof of {prf:ref}`thm-pascal`. Let $p_1=\mathbb{P}(L_1)$, $p_4=\mathbb{P}(L_4)$, and $W=L_1\oplus L_4$, so
that $p_1p_4=\mathbb{P}(W)$. The restrictions of $\ell_{12}$ and $\ell_{16}$ to $W$ are linear forms with the kernel $L_1$, and those of
$\ell_{34}$ and $\ell_{45}$ have the kernel $L_4$. So there are $\alpha,\gamma\in K^\times$ such that the quadratic form

$$
F=\alpha\ell_{12}\ell_{34}-\gamma\ell_{45}\ell_{16}
$$

is zero on $W$. If $F$ were $0$, then $p_1p_2$ would be contained in the union of $p_4p_5$ and $p_1p_6$. But a line has at least three
points, and it has at most one point in common with each of two other lines. So $F\neq0$. By {prf:ref}`prop-degenerate-conics`(1) there is
a linear form $m\neq0$ with $F=\ell_{14}m$. As in the proof of {prf:ref}`thm-pascal`, $m$ is zero at $A$ and at $C$. We have $A\neq C$,
because a common point of $p_1p_2$ and $p_6p_1$ is $p_1$, and $p_1$ is not on $p_4p_5$. So $m=0$ is the line $AC$, and $B$ is on it. The
linear forms that are zero at $B$ are a space of dimension $2$ with the basis $(\ell_{23},\ell_{56})$. So
$m=\delta\ell_{56}-\beta\ell_{23}$ with $\beta,\delta\in K$. Let

$$
Q=\alpha\ell_{12}\ell_{34}+\beta\ell_{23}\ell_{14}=\gamma\ell_{45}\ell_{16}+\delta\ell_{56}\ell_{14}.
$$

The first expression is zero at $p_1,\dots,p_4$, and the second one at $p_4,p_5,p_6,p_1$. By {prf:ref}`thm-conic-through-five-points`(1)
we have $Q\neq0$, since $\alpha\neq0$. So the conic $[Q]$ contains the six points. By {prf:ref}`thm-conic-through-five-points`(2)
and (3) it is the only conic that contains them, and it is nondegenerate.
:::

:::{prf:corollary} Brianchon's theorem
:label: cor-brianchon

Let $K$ be a field of characteristic different from $2$, and let $t_1,\dots,t_6$ be six different lines of a projective plane over $K$, of
which no three pass through one point. Let $q_{ij}$ be the common point of $t_i$ and $t_j$. The following are equivalent:

1. the six lines are tangents of a nondegenerate conic;
1. the three lines $q_{12}q_{45}$, $q_{23}q_{56}$, and $q_{34}q_{61}$ pass through one point.

If six different lines are tangents of a nondegenerate conic, then no three of them pass through one point.
:::

:::{prf:proof}

By {prf:ref}`thm-projective-duality` the lines $t_i$ are six points of the dual plane $\mathbb{P}(V^*)$, and no three of them are
collinear. The line through the points $t_i$ and $t_j$ of the dual plane is the pencil of the lines through $q_{ij}$, and the common point
of two such lines is the line through the two points $q_{ij}$. So (2) says that the three points of {prf:ref}`thm-pascal` for the points
$t_1,\dots,t_6$ of $\mathbb{P}(V^*)$ are collinear. By {prf:ref}`thm-pascal` and {prf:ref}`thm-braikenridge-maclaurin` this holds if and
only if $t_1,\dots,t_6$ belong to a conic in $\mathbb{P}(V^*)$, and this conic is nondegenerate. By {prf:ref}`prop-dual-quadric` the
nondegenerate conics in $\mathbb{P}(V^*)$ are the duals of the nondegenerate conics in $\mathbb{P}(V)$, and the points of the dual conic
are the tangents. The last statement is {prf:ref}`thm-parametrisation-of-a-conic`(5).
:::

In characteristic $2$ all tangents of a nondegenerate conic pass through one point. So they never satisfy the hypothesis of the corollary.

(sec-polars-and-pencils-of-conics)=
## Polars and pencils

:::{prf:proposition} Polars of a conic
:label: prop-polars-of-a-conic

Let $K$ be a field of characteristic different from $2$, and let $[Q]$ be a nondegenerate conic in a projective plane over $K$ with at
least one point.

1. Let $p\notin Z(Q)$. If the polar $p^\perp$ contains a point of $Z(Q)$, then it contains exactly two points $a$ and $b$ of $Z(Q)$, and
   exactly two tangents of $[Q]$ pass through $p$, namely $pa$ and $pb$. Otherwise no tangent passes through $p$.
1. Let $p_1,p_2,p_3,p_4$ be four different points of $Z(Q)$. The three diagonal points

   $$
   X=p_1p_2\cap p_3p_4,\qquad Y=p_1p_3\cap p_2p_4,\qquad Z=p_1p_4\cap p_2p_3
   $$

   form a self-polar triangle. So $X^\perp=YZ$, $Y^\perp=ZX$, and $Z^\perp=XY$.
:::

:::{prf:proof}

(1) By {prf:ref}`thm-polar-hyperplanes`(1) the tangent at a point $q$ of $Z(Q)$ passes through $p$ if and only if $q\in p^\perp$. Then it
is the line $pq$. By {prf:ref}`prop-degenerate-conics`(4) the line $p^\perp$ contains at most two points of $Z(Q)$. If it contained exactly
one point $q$, then it would be the tangent $T_q=q^\perp$ by {prf:ref}`prop-degenerate-conics`(2), and by
{prf:ref}`thm-polar-hyperplanes`(4) we would have $p=q$. If it contains $a$ and $b$, then the lines $pa$ and $pb$ are different, because
$p\notin p^\perp$.

(2) No three of the points are collinear. By the proof of {prf:ref}`thm-conic-through-five-points`(1) there are coordinates in which the
points are $[1,0,0]$, $[0,1,0]$, $[0,0,1]$, and $[1,1,1]$, and $Q=ax_0x_1+bx_1x_2+cx_2x_0$ with $a+b+c=0$. The diagonal points are
$X=[1,1,0]$, $Y=[1,0,1]$, and $Z=[0,1,1]$. The polar form is

$$
P_Q(x,y)=a(x_0y_1+x_1y_0)+b(x_1y_2+x_2y_1)+c(x_2y_0+x_0y_2).
$$

For $X$ and $Y$ its value is $a+b+c=0$, and for the other two pairs it is the same. So the three points are conjugate in pairs. By
{prf:ref}`thm-complete-quadrangle`(1) they are not collinear. So they form a self-polar triangle, and the last statement is
{prf:ref}`thm-self-polar-simplices`(1).
:::

By (2) the polar of a point $p\notin Z(Q)$ can be constructed with a straightedge, if two lines through $p$ are given that meet the conic
in two points each, namely in $a$ and $b$ and in $c$ and $d$. It is the line through the common points of $ac$ and $bd$ and of $ad$ and
$bc$.

:::{prf:theorem} Pencils of conics
:label: thm-pencils-of-conics

Let $K$ be a field, and let $[Q]$ and $[Q']$ be different conics in a projective plane $\mathbb{P}(V)$ over $K$. The *pencil* that they
span is the set of the conics $[sQ+tQ']$ with $[s,t]\in\mathbb{P}^1(K)$. Its *base points* are the points of $Z(Q)\cap Z(Q')$.

1. The set of the common points of any two different conics of the pencil is the set of the base points. Every point of $\mathbb{P}(V)$
   that is not a base point is a point of exactly one conic of the pencil.
1. If $Q$ and $Q'$ are not multiples of the same linear form, then the pencil has at most four base points.
1. Let $K$ have a characteristic different from $2$, and let the pencil contain a nondegenerate conic. Then it contains at most three
   degenerate conics. If $K$ is algebraically closed or $K=\mathbb{R}$, then it contains at least one.
1. Let $p_1,\dots,p_4$ be four points of $\mathbb{P}(V)$ of which no three are collinear. The conics that contain them form a pencil,
   and its base points are these four points. Its degenerate conics are exactly the three pairs of lines $p_1p_2\cup p_3p_4$, $p_1p_3\cup
  p_2p_4$, and $p_1p_4\cup p_2p_3$.
:::

:::{prf:proof}

(1) Two different conics of the pencil come from linearly independent elements of the space that is spanned by $Q$ and $Q'$. So they span
the same space, and a point is a zero of both if and only if it is a zero of $Q$ and $Q'$. If $(Q(v),Q'(v))\neq(0,0)$, then
$sQ(v)+tQ'(v)=0$ for exactly one point $[s,t]$.

(2) Let there be five different base points. By {prf:ref}`thm-conic-through-five-points`(2) four of them are on a line $H_\varphi$, since
$[Q]\neq[Q']$. By {prf:ref}`prop-degenerate-conics`(1) both forms are multiples of $\varphi$.

(3) Let $G$ and $G'$ be the matrices of the symmetric bilinear forms of $Q$ and $Q'$ with respect to a basis. Then $f(s,t)=\det(sG+tG')$ is
a binary form of degree $3$ or zero, and $[sQ+tQ']$ is degenerate if and only if $f(s,t)=0$. As the pencil contains a nondegenerate conic,
$f$ is not zero. So it has at most three zeros in $\mathbb{P}^1(K)$ by {prf:ref}`lem-linear-factors-of-binary-forms`(1). If $K$ is
algebraically closed, then $f$ is a product of linear forms, and it has a zero. Let $K=\mathbb{R}$. If $f(1,0)\neq0$, then $f(s,1)$ is a
polynomial of degree $3$ in $s$, and it has a zero in $\mathbb{R}$ by {prf:ref}`thm-real-closed-characterisations`.

(4) By {prf:ref}`thm-conic-through-five-points`(1) the conics are a pencil. In the coordinates of its proof let $Q=ax_0x_1+bx_1x_2+cx_2x_0$
with $a+b+c=0$. If $a$, $b$, or $c$ is zero, then $[Q]$ is one of the three pairs of lines. Let $a$, $b$, and $c$ be different from zero,
and let $[v]$ with $v=(x_0,x_1,x_2)$ be a singular point. The polar form with the three basis vectors gives

$$
ax_1+cx_2=0,\qquad ax_0+bx_2=0,\qquad bx_1+cx_0=0.
$$

From the first two equations $x_1=-\frac cax_2$ and $x_0=-\frac bax_2$, and the third one gives $2bcx_2=0$. If $2\neq0$ in $K$, then $v=0$.
If $2=0$, then $v$ is a multiple of $(b,c,a)$, and $Q(b,c,a)=3abc=abc\neq0$. So there is no singular point, and $[Q]$ is nondegenerate. The
pairs of lines $p_1p_2\cup p_3p_4$ and $p_1p_3\cup p_2p_4$ have only the points $p_1,\dots,p_4$ in common. So these are the base points.
:::

(sec-affine-and-euclidean-conics)=
## Conics of an affine and of a Euclidean plane

:::{prf:definition} Ellipses, parabolas, and hyperbolas
:label: def-ellipse-parabola-hyperbola

Let $K$ be a field of characteristic different from $2$, and let $P$ be an affine plane over $K$. Let $[F]$ be an affine quadric in $P$
whose projective completion $[\hat F]$ is a nondegenerate conic. Its *points at infinity* are the points of $[\hat F]$ on the line at
infinity $x_0=0$, that is, the points $[0,v]$ with $F_\infty(v)=0$. Then $[F]$ is

* an *ellipse* if it has no point at infinity;
* a *parabola* if it has exactly one point at infinity;
* a *hyperbola* if it has exactly two points at infinity.

The tangents of $[\hat F]$ at the points at infinity of a hyperbola are its *asymptotes*.
:::

:::{prf:theorem} Affine classification of conics
:label: thm-affine-conics

Let $K$ be a field of characteristic different from $2$, and let $[F]$ be an affine quadric in an affine plane $P$ over $K$ whose projective
completion is a nondegenerate conic.

1. The quadric $[F]$ is an ellipse, a parabola, or a hyperbola. In affine coordinates let

   $$
   F=ax^2+2bxy+cy^2+2dx+2ey+f,\qquad\delta=b^2-ac.
   $$

   Then $[F]$ is a parabola if $\delta=0$, a hyperbola if $\delta\neq0$ is a square in $K$, and an ellipse if $\delta$ is not a square in
   $K$.
1. Every parabola is given by the equation $y=x^2$ in suitable affine coordinates. The line at infinity is a tangent of $[\hat F]$, and
   there is no centre.
1. Every hyperbola is given by the equation $xy=1$ in suitable affine coordinates. It has exactly one centre. The asymptotes are the
   lines $x=0$ and $y=0$. They pass through the centre, and they contain no point of $[F]$.
1. Every ellipse has exactly one centre. If $K=\mathbb{R}$, then an ellipse that has at least one point is given by the equation
   $x^2+y^2=1$ in suitable affine coordinates. If $K$ is algebraically closed, then there are no ellipses.
:::

:::{prf:proof}

(1) The points of $[\hat F]$ on the line at infinity $x_0=0$ are the points $[0,x,y]$ with $ax^2+2bxy+cy^2=0$. So the statement is
{prf:ref}`prop-quadrics-and-lines`(1) for this line, since $F_\infty\neq0$.

Let $s$ be the rank of $F_\infty$. Since the rank of $\hat F$ is $3$, {prf:ref}`thm-affine-classification-of-quadrics`(1) gives the
equation $a_1x^2=y$ for $s=1$ and $a_1x^2+a_2y^2=1$ for $s=2$, in suitable coordinates. In these coordinates $\delta$ is $0$ in the first
case and $-a_1a_2$ in the second case. By the definition and by (1) the first equation belongs to the parabolas and the second one to the
hyperbolas and the ellipses. By {prf:ref}`thm-affine-classification-of-quadrics`(4) there is no centre in the first case and exactly one
in the second case.

(2) With $a_1^{-1}y$ in place of $y$ the equation is $y=x^2$. The line at infinity contains exactly one point of $[\hat F]$. So it is the
tangent at this point by {prf:ref}`prop-degenerate-conics`(2).

(3) Since $-a_1a_2$ is a square, $a_1x^2+a_2y^2$ is a product of two linearly independent linear forms by
{prf:ref}`prop-degenerate-quadrics`(3). We take them as new coordinates, and the equation becomes $xy=1$. Then $\hat F=xy-x_0^2$, and the
points at infinity are $[0,1,0]$ and $[0,0,1]$ in the coordinates $x_0,x,y$. The tangents there have the equations $y=0$ and $x=0$. They
meet in the point $[1,0,0]$, which is the centre, and $xy=1$ has no solution with $x=0$ or $y=0$.

(4) Let $K=\mathbb{R}$. Since $-a_1a_2$ is not a square, $a_1$ and $a_2$ have the same sign. They are positive, since otherwise there would
be no point. With $\sqrt{a_1}x$ and $\sqrt{a_2}y$ in place of $x$ and $y$ the equation is $x^2+y^2=1$. In an algebraically closed field
every element is a square.
:::

:::{prf:theorem} Canonical equations of conics
:label: thm-euclidean-conics

Let $E$ be a Euclidean plane.

1. Every ellipse in $E$ with at least one point, every hyperbola, and every parabola is given in suitable Cartesian coordinates by the
   equation

   $$
   \frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\qquad\frac{x^2}{a^2}-\frac{y^2}{b^2}=1,\qquad\text{or}\qquad y^2=2px,
   $$

   where $a\geq b>0$ for the ellipse, $a,b>0$ for the hyperbola, and $p>0$ for the parabola.
1. The numbers $a$ and $b$, or $p$, are determined by the conic. Two such conics are taken to each other by an isometry of $E$ if and
   only if they are of the same kind and have the same numbers.
1. For a hyperbola, and for an ellipse with $a>b$, the coordinates in (1) are determined up to the signs of $x$ and $y$. For a parabola
   they are determined up to the sign of $y$. For an ellipse with $a=b$ the origin is determined.
:::

:::{prf:proof}

(1), (2) The rank of $\hat F$ is $3$. By the proof of {prf:ref}`thm-affine-conics`(1) the rank of $F_\infty$ is $2$ for an ellipse and a
hyperbola, and it is $1$ for a parabola. By {prf:ref}`thm-euclidean-classification-of-quadrics`(1) there are Cartesian coordinates with
the equation $\lambda_1x^2+\lambda_2y^2=1$ or $\lambda_1x^2=y$, where the $\lambda_i$ are not zero. By part (2) of that theorem $\lambda_1$
and $\lambda_2$ are determined up to their order, and in the last case $\lambda_1$ is determined up to the sign. An isometry takes one
conic to the other if and only if these numbers are the same.

For an ellipse with a point both $\lambda_i$ are positive. We order them such that $\lambda_1\leq\lambda_2$ and put $a=\lambda_1^{-1/2}$
and $b=\lambda_2^{-1/2}$. For a hyperbola $\lambda_1$ and $\lambda_2$ have different signs by {prf:ref}`thm-affine-conics`(1). We order
them such that $\lambda_1>0$ and put $a=\lambda_1^{-1/2}$ and $b=(-\lambda_2)^{-1/2}$. For a parabola we can reach $\lambda_1>0$ by
changing the sign of the coordinate $y$. Then we exchange the two coordinates and put $p=\frac1{2\lambda_1}$.

(3) Let $x,y$ and $x',y'$ be Cartesian coordinates in which the conic has the equation in (1). Then
$\begin{pmatrix}x\\y\end{pmatrix}=A\begin{pmatrix}x'\\y'\end{pmatrix}+u$ with an orthogonal matrix $A$ and $u\in\mathbb{R}^2$. The function
$F$ of the conic is determined up to a factor.

For an ellipse and a hyperbola the origin is the only centre, so it is determined, and $u=0$. Let $D$ be the diagonal matrix with the
entries $\lambda_1$ and $\lambda_2$. The constant term of the equation is the same in both coordinate systems. So $A^{\mathsf T}DA=D$, and
therefore $DA=AD$. If $\lambda_1\neq\lambda_2$, then $A$ is diagonal, and its entries are $\pm1$.

For a parabola $F_\infty$ is a multiple of $y^2$ and of $y'^2$. So $y=\tau y'+v$ with $\tau=\pm1$ and $v\in\mathbb{R}$, and then
$x=\sigma x'+w$ with $\sigma=\pm1$ and $w\in\mathbb{R}$, because $A$ is orthogonal. We have

$$
y^2-2px=y'^2+2\tau vy'+v^2-2p\sigma x'-2pw,
$$

and this is $y'^2-2px'$. So $v=0$, $w=0$, and $\sigma=1$.
:::

:::{prf:definition} Foci, directrices, and eccentricity
:label: def-foci-of-a-conic

Let a conic in a Euclidean plane be given by its equation in {prf:ref}`thm-euclidean-conics`(1).

* For an ellipse let $c=\sqrt{a^2-b^2}$, and for a hyperbola let $c=\sqrt{a^2+b^2}$. The *eccentricity* is $e=\frac ca$, and the
  *foci* are the points $F_1=(c,0)$ and $F_2=(-c,0)$. If $e\neq0$, then the *directrices* are the lines $D_1$ and $D_2$ with the
  equations $x=\frac ae$ and $x=-\frac ae$.
* For a parabola the *eccentricity* is $e=1$, the *focus* is the point $F=(\frac p2,0)$, and the *directrix* is the line
  $D$ with the equation $x=-\frac p2$.

By {prf:ref}`thm-euclidean-conics`(3) these notions do not depend on the choice of the coordinates, up to the order of the two foci and
of the two directrices.
:::

:::{prf:theorem} Distances from the foci and the directrices
:label: thm-foci-of-conics

Let $E$ be a Euclidean plane with the distance $d$, and let the notation be as in {prf:ref}`def-foci-of-a-conic`.

1. An ellipse is the set of the points $P$ of $E$ with $d(P,F_1)+d(P,F_2)=2a$.
1. A hyperbola is the set of the points $P$ of $E$ with $|d(P,F_1)-d(P,F_2)|=2a$.
1. An ellipse with $a>b$ and a hyperbola are the set of the points $P$ of $E$ with $d(P,F_i)=e\,d(P,D_i)$, for $i=1$ and for $i=2$. A
   parabola is the set of the points $P$ of $E$ with $d(P,F)=d(P,D)$.
1. Let $D$ be a line of $E$, let $F$ be a point of $E$ that is not on $D$, and let $e>0$. The set of the points $P$ of $E$ with

   $$
   d(P,F)=e\,d(P,D)
   $$

   is an ellipse for $e<1$, a parabola for $e=1$, and a hyperbola for $e>1$. This conic has the eccentricity $e$, $F$ is a focus of it, and
   $D$ is the corresponding directrix.
:::

:::{prf:proof}

(1), (2), (3) Let $P=(x,y)$, $r_1=d(P,F_1)$, and $r_2=d(P,F_2)$. We have $c=ea$. We claim that $P$ is on the conic if and only if

$$
(x-c)^2+y^2=(a-ex)^2.
$$

Since $2c=2ea$, this equation is $(1-e^2)x^2+y^2=a^2-c^2$. For the ellipse $1-e^2=\frac{b^2}{a^2}$ and $a^2-c^2=b^2$. For the hyperbola
$1-e^2=-\frac{b^2}{a^2}$ and $a^2-c^2=-b^2$. In both cases a division by $a^2-c^2$ gives the equation of the conic. So $P$ is on the conic
if and only if $r_1=|a-ex|$. By the symmetry $x\mapsto-x$ this is also equivalent to $r_2=|a+ex|$. If $e\neq0$, then $|a-ex|=e\,d(P,D_1)$
and $|a+ex|=e\,d(P,D_2)$. This proves the first part of (3).

Let $P$ be on the ellipse. Then $|x|\leq a$ and $e<1$, so $r_1=a-ex$ and $r_2=a+ex$, and $r_1+r_2=2a$. Let $P$ be on the hyperbola. Then
$|x|\geq a$ and $e>1$, so $|ex|>a$. So $r_1$ and $r_2$ are $|ex|-a$ and $|ex|+a$ in some order, and $|r_1-r_2|=2a$.

Conversely, we always have $r_1^2-r_2^2=-4cx$. If $r_1+r_2=2a$, then $r_1-r_2=-2ex$, and $r_1=a-ex$. If $r_1-r_2=2a\sigma$ with
$\sigma\in\{1,-1\}$, then $r_1+r_2=-2\sigma ex$, and $r_1=\sigma(a-ex)$. In both cases $r_1=|a-ex|$, and $P$ is on the conic.

For the parabola $(x-\frac p2)^2+y^2=(x+\frac p2)^2$ is equivalent to $y^2=2px$.

(4) Let $f=d(F,D)>0$. We choose Cartesian coordinates with the origin $F$ in which $D$ is the line $x=f$. The condition is
$x^2+y^2=e^2(x-f)^2$, or

$$
(1-e^2)x^2+2e^2fx+y^2=e^2f^2.
$$

If $e=1$, this is $y^2=2fx'$ with $x'=\frac f2-x$. So it is a parabola with $p=f$. Its focus has the coordinate $x'=\frac f2$, which is
$x=0$, and its directrix is the line $x'=-\frac f2$, which is $x=f$. Let $e\neq1$, and let $x'=x+\frac{e^2f}{1-e^2}$. Then the equation is

$$
(1-e^2)x'^2+y^2=e^2f^2+\frac{e^4f^2}{1-e^2}=\frac{e^2f^2}{1-e^2}.
$$

Let $a=\frac{ef}{|1-e^2|}$. After a division by the right side the equation is

$$
\frac{x'^2}{a^2}+\frac{y^2}{(1-e^2)a^2}=1.
$$

For $e<1$ it is an ellipse with $b^2=(1-e^2)a^2$, and $c^2=a^2-b^2=e^2a^2$. For $e>1$ it is a hyperbola with $b^2=(e^2-1)a^2$, and
$c^2=a^2+b^2=e^2a^2$. So $c=ea$, and $e$ is the eccentricity. In the coordinates $x'$ and $y$ the point $F$ and the line $D$ are given by

$$
x'=\frac{e^2f}{1-e^2}=\pm ea\quad\text{and}\quad x'=f+\frac{e^2f}{1-e^2}=\frac f{1-e^2}=\pm\frac ae,
$$

with the sign $+$ for $e<1$ and the sign $-$ for $e>1$ in both cases. So $F$ is a focus, and $D$ is the corresponding directrix.
:::

% history

The focal distances of an ellipse and of a hyperbola are treated in the third book of the *Conics* of Apollonius, in the propositions 51
and 52, which are Proposition 73 of Heath's edition (p. 118 of {cite}`ApolloniusHeath1896`). According to the introduction of this edition,
the names parabola, ellipse, and hyperbola are attributed to Apollonius (p. lxxix of {cite}`ApolloniusHeath1896`), and a lemma of Pappus on
the *Surface-loci* of Euclid contains {prf:ref}`thm-foci-of-conics`(4) (pp. xxxvii–xxxviii of {cite}`ApolloniusHeath1896`).

Veblen and Young date Pascal's theorem to 1640 and Brianchon's theorem to 1806 (Section 41, p. 111 of {cite}`VeblenYoung1910`). Steiner's
book of 1832 defines a conic as a plane section of a circular cone. It proves for the circle that two of its points are the centres of
projective pencils, by the equality of the angles over an arc, and it carries this over to all conics by projection (Sections 37 and 38,
pp. 134–140 of {cite}`Steiner1832`). From this it obtains the conic through five points (Section 41, p. 148 of {cite}`Steiner1832`) and the
theorems of Pascal and Brianchon with their converses (Section 42, pp. 149–150 of {cite}`Steiner1832`). Chasles has the equality of the
cross-ratios, with a proof by the circle, in a note of his book of 1837 (Note XV, pp. 334–335 of {cite}`Chasles1837`). There he also says
that Braikenridge and Maclaurin found a form of Pascal's theorem. In this form, the sides of a triangle turn about three fixed points, and
two of its vertices move on fixed lines. Then the third vertex describes a conic (Note XV, p. 336 of {cite}`Chasles1837`).

Von Staudt defines a conic by a polarity. He proves the harmonic property of the polar and the theorems of Pascal and Brianchon without
coordinates (Nos. 246–249 and 257, pp. 137–144 of {cite}`Staudt1847`). Veblen and Young define a conic by two projective pencils, as in
{prf:ref}`thm-chasles-steiner`(2) (Section 41, p. 109 of {cite}`VeblenYoung1910`), and they compare the three definitions (Section 100, pp.
285–286 of {cite}`VeblenYoung1910`). They derive a parametrisation of degree $2$ from coordinates that are adapted to three points of the
conic (Section 82, pp. 234–235 of {cite}`VeblenYoung1910`). Their chapters on conics suppose that $1\neq-1$ in the field. They leave it as
an exercise to find the theorems that hold without this assumption (pp. 109, 205, and 261 of {cite}`VeblenYoung1910`). In the book of
Gruenberg and Weir a conic is a set of points (Section 5.6, p. 111 of {cite}`GruenbergWeir1977`).

The equation is the starting point in the books of Sernesi (Sections 30–32, pp. 355–377 of {cite}`Sernesi1989`), Reid (1.6–1.14 of
{cite}`Reid1988`), and Harris (Lecture 22, p. 284 of {cite}`Harris1992`). Sernesi treats the projective, affine, and Euclidean
classification and the foci. Reid treats the parametrisation, the conics through five points, and the pencils. He proves the theorem of
Pascal and its converse over infinite fields from a property of cubic curves: if two of them have exactly nine common points, then every
cubic curve through eight of these points contains the ninth (2.7 and 2.11 of {cite}`Reid1988`). Cox, Little, and O'Shea prove Pascal's
theorem over the complex numbers by Bézout's theorem: a suitable combination of the two products of three lines is divisible by the
equation of the conic (Chapter 8, Section 7, p. 463 of {cite}`CoxLittleOShea2015`).

% formalisation-note

The library Tau Ceti has the Veronese maps of all degrees between projective spaces over a field. They are in the file `Veronese.lean` of
its folder `TauCeti/LinearAlgebra/Projectivization` (by the Tau Ceti contributors). It has a proof that they are injective and, over the
complex numbers, the equations of the image. The parametrisation in {prf:ref}`thm-parametrisation-of-a-conic`(2) is the map of degree $2$ on
the projective line. For a circle of the Euclidean plane, Mathlib has the polars and the tangents from a point, in the files
`PolePolar.lean` and `Tangent.lean` of its folder `Mathlib/Geometry/Euclidean/Sphere` (by Joseph Myers). The theorems of Steiner, Pascal,
and Brianchon, pencils of conics, and the foci were not found in Mathlib or in Tau Ceti.
