(sec-weierstrass-equations)=
# Weierstrass equations and elliptic curves

An elliptic curve over a field $K$ is given by a Weierstrass equation, that is, by a cubic equation $y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6$ with coefficients in $K$ whose discriminant $\Delta$ is not zero. The discriminant is a polynomial in the
coefficients. It is not zero if and only if the cubic curve of the equation has no singular point, that is, no point over an algebraic closure of $K$ at which both partial derivatives of the equation are zero. For example, the equation $y^2=x^3+Ax+B$ has the discriminant $-16(4A^3+27B^2)$. So over a field of
characteristic $2$ this equation never gives an elliptic curve, and every elliptic curve in Weierstrass form has at least one of $a_1$ and $a_3$ nonzero. The affine points of an elliptic curve, together with its point at infinity, form an abelian group. This is the subject of [](#sec-group-law-elliptic-curve).

This page contains

- the quantities $b_2,b_4,b_6,b_8,c_4,c_6$, and $\Delta$ of a Weierstrass equation ({prf:ref}`def-weierstrass-equation`) and the relations between them ({prf:ref}`lem-weierstrass-quantities`);
- the projective curve of a Weierstrass equation, its point at infinity, and its singular points ({prf:ref}`def-weierstrass-points` and {prf:ref}`prop-weierstrass-point-at-infinity`);
- the admissible changes of variables ({prf:ref}`def-weierstrass-change`), the transformation of the quantities ({prf:ref}`prop-weierstrass-transformation`), the group of these changes ({prf:ref}`prop-weierstrass-change-group`), and their characterisation among the linear maps of the projective plane ({prf:ref}`prop-weierstrass-change-projective`);
- the theorem that a Weierstrass equation has a singular point if and only if $\Delta=0$ ({prf:ref}`thm-weierstrass-singular-point`), and the two kinds of singular points ({prf:ref}`def-weierstrass-node-cusp` and {prf:ref}`prop-weierstrass-node-cusp`);
- normal forms in every characteristic ({prf:ref}`thm-weierstrass-normal-forms`);
- the definition of an elliptic curve ({prf:ref}`def-elliptic-curve`), its relation to other definitions ({prf:ref}`rem-elliptic-curve-definitions`), and examples ({prf:ref}`ex-weierstrass-equations`).

**Conventions.** Rings are commutative with an identity element, and $R^\times$ is the group of the invertible elements of a ring $R$. On this page $K$ is a field, $\overline K$ is an algebraic closure of $K$, and $L$ denotes an extension field of $K$. The
points of the projective plane over $L$ are the one-dimensional subspaces of $L^3$, as in {prf:ref}`thm-projective-plane-field`, and $(X:Y:Z)$ is the point that contains the vector $(X,Y,Z)\neq0$, that is, the point $[X,Y,Z]$ of {prf:ref}`def-projective-space`.

:::{prf:definition} Weierstrass equation
:label: def-weierstrass-equation

Let $R$ be a ring. A *Weierstrass equation* $E$ over $R$ is an equation

$$
y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6
$$

with coefficients $a_1,a_2,a_3,a_4,a_6\in R$. We write

$$
W_E(x,y)=y^2+a_1xy+a_3y-x^3-a_2x^2-a_4x-a_6\in R[x,y].
$$

The following elements of $R$ belong to $E$:

$$
\begin{aligned}
b_2&=a_1^2+4a_2,\qquad b_4=a_1a_3+2a_4,\qquad b_6=a_3^2+4a_6,\\
b_8&=a_1^2a_6-a_1a_3a_4+4a_2a_6+a_2a_3^2-a_4^2,\\
c_4&=b_2^2-24b_4,\qquad c_6=-b_2^3+36b_2b_4-216b_6,\\
\Delta&=-b_2^2b_8-8b_4^3-27b_6^2+9b_2b_4b_6 .
\end{aligned}
$$

The element $\Delta$ is the *discriminant* of $E$. If $\varphi\colon R\to S$ is a homomorphism of rings, then $\varphi E$ is the Weierstrass equation over $S$ with the coefficients $\varphi(a_i)$. Its quantities are the images of the quantities of $E$ under $\varphi$. If $R$ is
a subring of $S$, we regard $E$ also as a Weierstrass equation over $S$.
:::

The indices are weights: if every $a_i$ is replaced by $u^ia_i$ for some $u\in R$, then every $b_i$ and every $c_i$ is multiplied by $u^i$, and $\Delta$ is multiplied by $u^{12}$.

:::{prf:lemma} Relations between the quantities
:label: lem-weierstrass-quantities

Let $E$ be a Weierstrass equation over a ring $R$.

1. We have $4b_8=b_2b_6-b_4^2$ and $1728\Delta=c_4^3-c_6^2$.
1. In the ring $R[x,y]$ we have

   $$
   (2y+a_1x+a_3)^2=4x^3+b_2x^2+2b_4x+b_6+4W_E(x,y).
   $$

1. Let $R$ be a field with a characteristic different from $2$, and suppose that $4x^3+b_2x^2+2b_4x+b_6=4(x-e_1)(x-e_2)(x-e_3)$ with $e_1,e_2,e_3\in R$. Then

   $$
   \Delta=16(e_1-e_2)^2(e_1-e_3)^2(e_2-e_3)^2 .
   $$

:::

:::{prf:proof}
(1) The first equation follows from

$$
(a_1^2+4a_2)(a_3^2+4a_6)-(a_1a_3+2a_4)^2=4a_1^2a_6+4a_2a_3^2+16a_2a_6-4a_1a_3a_4-4a_4^2 .
$$

In $c_4^3-c_6^2=(b_2^2-24b_4)^3-(b_2^3-36b_2b_4+216b_6)^2$ the terms $b_2^6$ and $b_2^4b_4$ cancel, and

$$
c_4^3-c_6^2=432b_2^2b_4^2-432b_2^3b_6-13824b_4^3+15552b_2b_4b_6-46656b_6^2 .
$$

The first two terms are $-432b_2^2(b_2b_6-b_4^2)=-1728b_2^2b_8$. So the right side is $1728\Delta$.

(2) The left side is $4(y^2+a_1xy+a_3y)+(a_1x+a_3)^2$, and $4(x^3+a_2x^2+a_4x+a_6)+(a_1x+a_3)^2=4x^3+b_2x^2+2b_4x+b_6$.

(3) Let $s_1=e_1+e_2+e_3$, $s_2=e_1e_2+e_1e_3+e_2e_3$, and $s_3=e_1e_2e_3$. Then $b_2=-4s_1$, $b_4=2s_2$, and $b_6=-4s_3$, and (1) gives $b_8=4s_1s_3-s_2^2$. We insert this in the definition of $\Delta$ and obtain

$$
\Delta=16\bigl(s_1^2s_2^2-4s_2^3-4s_1^3s_3+18s_1s_2s_3-27s_3^2\bigr).
$$

The factor in brackets is the square of $(e_1-e_2)(e_1-e_3)(e_2-e_3)$, as one sees by multiplying out.
:::

:::{prf:definition} The curve of a Weierstrass equation, singular points
:label: def-weierstrass-points

Let $E$ be a Weierstrass equation over $K$, and let

$$
F_E(X,Y,Z)=Y^2Z+a_1XYZ+a_3YZ^2-X^3-a_2X^2Z-a_4XZ^2-a_6Z^3 .
$$

1. We write $E(L)$ for the set of the points $(X:Y:Z)$ of the projective plane over $L$ with $F_E(X,Y,Z)=0$.
1. A point of $E(L)$ is *singular* if the three partial derivatives of $F_E$ are zero at this point, and *nonsingular* otherwise.
1. The equation $E$ is *nonsingular* if no point of $E(\overline K)$ is singular.

:::

The polynomial $F_E$ and its derivatives are homogeneous, so these conditions do not depend on the choice of the vector $(X,Y,Z)$. In (3) it is not enough to look at the points of $E(K)$, as {prf:ref}`ex-weierstrass-equations`(4) shows. The partial derivatives of $W_E$ are

$$
\frac{\partial W_E}{\partial x}=a_1y-3x^2-2a_2x-a_4\qquad\text{and}\qquad\frac{\partial W_E}{\partial y}=2y+a_1x+a_3 .
$$

:::{prf:proposition} The point at infinity
:label: prop-weierstrass-point-at-infinity

Let $E$ be a Weierstrass equation over $K$.

1. We have $F_E(X,Y,0)=-X^3$. The point $O=(0:1:0)$ is the only point of $E(L)$ on the line $Z=0$, and it is nonsingular.
1. The map $(x,y)\mapsto(x:y:1)$ is a bijection from the set of all $(x,y)\in L^2$ with $W_E(x,y)=0$ onto $E(L)\setminus\{O\}$.
1. If $(x,y)\in L^2$ and $W_E(x,y)=0$, then $(x:y:1)$ is singular if and only if $\partial W_E/\partial x$ and $\partial W_E/\partial y$ are zero at $(x,y)$.

:::

:::{prf:proof}
(1) The formula for $F_E(X,Y,0)$ is clear, and it shows that $O$ is the only point on the line $Z=0$. The derivative of $F_E$ with respect to $Z$ is $Y^2+a_1XY+2a_3YZ-a_2X^2-2a_4XZ-3a_6Z^2$. At $(0,1,0)$ it has the value $1$.

(2) This follows from (1) and from $F_E(x,y,1)=W_E(x,y)$, because every point with $Z\neq0$ contains exactly one vector whose last coordinate is $1$.

(3) At $(x,y,1)$ the derivatives of $F_E$ with respect to $X$ and $Y$ are the derivatives of $W_E$ at $(x,y)$. Every homogeneous polynomial $F$ of degree $3$ satisfies $X\,\partial F/\partial X+Y\,\partial F/\partial Y+Z\,\partial F/\partial Z=3F$. So if $F_E$ and its
derivatives with respect to $X$ and $Y$ are zero at $(x,y,1)$, then its derivative with respect to $Z$ is also zero there.
:::

We write $(x,y)$ for the point $(x:y:1)$ of $E(L)$ and call it an *affine point*. So $E(L)$ consists of $O$ and of the affine points, which are the solutions of the equation in $L^2$. By part (1) of the proposition the line $Z=0$ meets the curve only in $O$, and the polynomial $F_E(X,Y,0)$ has a zero of order $3$ there.

:::{prf:definition} Admissible changes of variables
:label: def-weierstrass-change

Let $E$ be a Weierstrass equation over a ring $R$. An *admissible change of variables* over $R$ is a quadruple $\tau=(u,r,s,t)$ with $u\in R^\times$ and $r,s,t\in R$. For every ring $S$ that contains $R$ it gives the map

$$
\tau\colon S^2\to S^2,\qquad\tau(x,y)=(u^2x+r,\ u^3y+u^2sx+t).
$$

Let $E^\tau$ be the Weierstrass equation over $R$ with the coefficients

$$
\begin{aligned}
a_1'&=u^{-1}(a_1+2s),\\
a_2'&=u^{-2}(a_2-sa_1+3r-s^2),\\
a_3'&=u^{-3}(a_3+ra_1+2t),\\
a_4'&=u^{-4}(a_4-sa_3+2ra_2-(t+rs)a_1+3r^2-2st),\\
a_6'&=u^{-6}(a_6+ra_4+r^2a_2+r^3-ta_3-t^2-rta_1).
\end{aligned}
$$

Two Weierstrass equations $E$ and $E'$ over $R$ are *isomorphic* over $R$ if $E'=E^\tau$ for some admissible change of variables $\tau$ over $R$.
:::

:::{prf:proposition} Transformation of the quantities
:label: prop-weierstrass-transformation

Let $\tau=(u,r,s,t)$ be an admissible change of variables over $R$. In the ring $R[x,y]$ we have

$$
W_E(u^2x+r,\,u^3y+u^2sx+t)=u^6\,W_{E^\tau}(x,y),
$$

and $E^\tau$ is the only Weierstrass equation over $R$ with this property. The quantities of $E^\tau$ are

$$
\begin{aligned}
b_2'&=u^{-2}(b_2+12r),\\
b_4'&=u^{-4}(b_4+rb_2+6r^2),\\
b_6'&=u^{-6}(b_6+2rb_4+r^2b_2+4r^3),\\
b_8'&=u^{-8}(b_8+3rb_6+3r^2b_4+r^3b_2+3r^4),\\
c_4'&=u^{-4}c_4,\qquad c_6'=u^{-6}c_6,\qquad\Delta'=u^{-12}\Delta .
\end{aligned}
$$

:::

:::{prf:proof}
We insert $u^2x+r$ and $u^3y+u^2sx+t$ in $W_E$ and collect the coefficients of the monomials. The monomials $y^2$ and $x^3$ have the coefficients $u^6$ and $-u^6$, and the coefficients of $xy$, $x^2$, $y$, $x$, and $1$ are
$u^5(a_1+2s)$, $-u^4(a_2-sa_1+3r-s^2)$, $u^3(a_3+ra_1+2t)$, and so on. These are $u^6a_1'$, $-u^6a_2'$, $u^6a_3'$, $-u^6a_4'$, and $-u^6a_6'$. The equation $E^\tau$ is determined by $W_{E^\tau}$, and $u$ is invertible. So $E^\tau$ is unique.

The formulas for the $b_i'$ and for $c_4'$, $c_6'$, and $\Delta'$ are identities between polynomials in $a_1,a_2,a_3,a_4,a_6,r,s,t$ with integral coefficients, after a multiplication by a power of $u$. For $b_2'$, $b_4'$, and $b_6'$ they follow at once from the definitions.
For example, $(a_1+2s)^2+4(a_2-sa_1+3r-s^2)=b_2+12r$. To prove the other identities we may work in the polynomial ring $\mathbb{Z}[a_1,\dots,a_6,r,s,t]$, in which $4$ and $1728$ are not zero divisors. The formula for $b_8'$ follows from $4b_8'=b_2'b_6'-b_4'^2$. For $c_4'$
and $c_6'$ we have $(b_2+12r)^2-24(b_4+rb_2+6r^2)=b_2^2-24b_4$ and

$$
\begin{aligned}
-(b_2+12r)^3&+36(b_2+12r)(b_4+rb_2+6r^2)\\
&-216(b_6+2rb_4+r^2b_2+4r^3)=-b_2^3+36b_2b_4-216b_6,
\end{aligned}
$$

and the formula for $\Delta'$ follows from $1728\Delta'=c_4'^3-c_6'^2$.
:::

:::{prf:proposition} The group of the changes of variables
:label: prop-weierstrass-change-group

1. The admissible changes of variables over $R$ form a group. The product of $\tau=(u,r,s,t)$ and $\tau'=(u',r',s',t')$ is the change of variables of the composite map $\tau\circ\tau'$, and it is

   $$
   \tau\tau'=(uu',\ u^2r'+r,\ us'+s,\ u^3t'+u^2sr'+t).
   $$

   The identity element is $(1,0,0,0)$, and the inverse of $\tau$ is

   $$
   \tau^{-1}=(u^{-1},\ -u^{-2}r,\ -u^{-1}s,\ u^{-3}(rs-t)) .
   $$

1. We have $(E^\tau)^{\tau'}=E^{\tau\tau'}$. So isomorphism over $R$ is an equivalence relation on the set of the Weierstrass equations over $R$.
1. Let $E$ be a Weierstrass equation over $K$ and let $\tau$ be defined over $K$. The linear map

   $$
   (X,Y,Z)\mapsto(u^2X+rZ,\ u^3Y+u^2sX+tZ,\ Z)
   $$

   of $L^3$ gives a bijection $E^\tau(L)\to E(L)$, which we also denote by $\tau$. It maps $O$ to $O$ and an affine point $(x,y)$ to $\tau(x,y)$, and a point is singular if and only if its image is singular.

:::

:::{prf:proof}
(1) We compute $\tau(\tau'(x,y))$ with $\tau'(x,y)=(u'^2x+r',\,u'^3y+u'^2s'x+t')$. The first coordinate is $(uu')^2x+u^2r'+r$. The second one is

$$
\begin{aligned}
u^3(u'^3y+u'^2s'x+t')&+u^2s(u'^2x+r')+t\\
&=(uu')^3y+(uu')^2(us'+s)x+u^3t'+u^2sr'+t .
\end{aligned}
$$

This is the map of the quadruple that is given for $\tau\tau'$. Let $M_\tau$ be the matrix of the linear map in (3), with entries in $R$. The same calculation gives $M_{\tau\tau'}=M_\tau M_{\tau'}$. The matrix $M_\tau$ determines $\tau$, because $u=u^3\cdot(u^2)^{-1}$ and $s=(u^2)^{-1}(u^2s)$. So
the product of the quadruples is associative, and one checks the statements on the identity element and on $\tau^{-1}$ by inserting these quadruples in the formula for the product.

(2) By {prf:ref}`prop-weierstrass-transformation` applied to $E$ and $\tau$ and then to $E^\tau$ and $\tau'$ we get $W_E(\tau(\tau'(x,y)))=u^6u'^6\,W_{(E^\tau)^{\tau'}}(x,y)$. So (1) and the uniqueness of $E^{\tau\tau'}$ give the claim.

(3) Let $T$ be the linear map. It is bijective because $u\neq0$. The homogeneous form of {prf:ref}`prop-weierstrass-transformation` is $F_E\circ T=u^6F_{E^\tau}$. So $T$ gives a bijection $E^\tau(L)\to E(L)$. By the chain rule the vector of the partial derivatives of
$F_E\circ T$ at a vector $v$ is the product of the vector of the partial derivatives of $F_E$ at $T(v)$ and the invertible matrix of $T$. So one of them is zero if and only if the other one is. The image of $(0,1,0)$ is $(0,u^3,0)$.
:::

The next proposition shows that the admissible changes of variables are not a special choice: they are all linear changes of the homogeneous coordinates that respect the form of the equation and the point $O$.

:::{prf:proposition} Linear maps between Weierstrass equations
:label: prop-weierstrass-change-projective

Let $E$ and $E'$ be Weierstrass equations over $K$, and let $T\colon K^3\to K^3$ be a bijective linear map that maps the line spanned by $(0,1,0)$ onto itself and satisfies $F_E\circ T=cF_{E'}$ in $K[X,Y,Z]$ for some $c\in K^\times$. Then there are a unique admissible
change of variables $\tau=(u,r,s,t)$ over $K$ and a unique $d\in K^\times$ with

$$
T(X,Y,Z)=d\,(u^2X+rZ,\ u^3Y+u^2sX+tZ,\ Z),
$$

and $E'=E^\tau$.
:::

:::{prf:proof}
Let $T(0,1,0)=(0,\delta,0)$ and $T(1,0,0)=(\alpha,\beta,\gamma)$. By {prf:ref}`prop-weierstrass-point-at-infinity`(1) we have $F_E(T(X,Y,0))=-cX^3$. The coefficient of $XY^2$ in $F_E(\alpha X,\beta X+\delta Y,\gamma X)$ is $\gamma\delta^2$, and $\delta\neq0$. Hence $\gamma=0$, and the
formula gives $\alpha^3=c$. Since $T$ is bijective, the last coordinate of $T(X,Y,Z)$ is $dZ$ with $d\in K^\times$. If we replace $T$ by $d^{-1}T$ and $c$ by $d^{-3}c$, we may assume that $d=1$. Then

$$
T(X,Y,Z)=(\alpha X+rZ,\ \beta X+\delta Y+tZ,\ Z)
$$

with $r,t\in K$. The coefficient of $Y^2Z$ in $F_E\circ T$ is $\delta^2$, and in $cF_{E'}$ it is $c$. So $\delta^2=\alpha^3$. We put $u=\delta/\alpha$. Then $u^2=\alpha^3/\alpha^2=\alpha$ and $u^3=\alpha u=\delta$. With $s=u^{-2}\beta$ the map $T$ has the required form. The number $d$ and the quadruple
$\tau$ are determined by $T$. Finally $W_E(\tau(x,y))=F_E(T(x,y,1))=c\,W_{E'}(x,y)$ and $c=\alpha^3=u^6$. So $E'=E^\tau$ by {prf:ref}`prop-weierstrass-transformation`.
:::

:::{prf:theorem} The discriminant and singular points
:label: thm-weierstrass-singular-point

Let $E$ be a Weierstrass equation over $K$.

1. If $\Delta\neq0$, then for every extension field $L$ of $K$ all points of $E(L)$ are nonsingular.
1. If $\Delta=0$, then $E(\overline K)$ has exactly one singular point.
1. Let $\Delta=0$. If $c_4\neq0$, or if the characteristic of $K$ is not $2$ or $3$, or if $K$ is perfect, then the singular point belongs to $E(K)$.

In particular $E$ is nonsingular if and only if $\Delta\neq0$.
:::

:::{prf:proof}
(1) Suppose that $E(L)$ has a singular point. It is not $O$, so it is an affine point $(x_0,y_0)$. Let $\tau=(1,x_0,0,y_0)$. By {prf:ref}`prop-weierstrass-change-group`(3) the point $(0,0)$ is a singular point of $E^\tau(L)$. The values of $W_{E^\tau}$ and of its two derivatives at
$(0,0)$ are $-a_6'$, $-a_4'$, and $a_3'$. So these coefficients are $0$. Hence $b_4'=b_6'=b_8'=0$, and $\Delta=\Delta'=0$.

(2) First let the characteristic of $K$ be different from $2$. Let $g=4x^3+b_2x^2+2b_4x+b_6$. By {prf:ref}`lem-weierstrass-quantities`(2) we have $4W_E=\eta^2-g$ with $\eta=2y+a_1x+a_3$. We take derivatives and get $\partial W_E/\partial y=\eta$ and $4\,\partial W_E/\partial x=2a_1\eta-g'$. So a
point $(x_0,y_0)\in\overline K^2$ is a singular point of $E(\overline K)$ if and only if

$$
2y_0+a_1x_0+a_3=0\qquad\text{and}\qquad g(x_0)=g'(x_0)=0 .
$$

The second condition means that $x_0$ is a multiple root of $g$, and $y_0$ is determined by $x_0$. Over $\overline K$ we have $g=4(x-e_1)(x-e_2)(x-e_3)$. If $\Delta=0$, then two of the roots $e_i$ are equal, by {prf:ref}`lem-weierstrass-quantities`(3). A polynomial of degree $3$ has at most one multiple
root. So there is exactly one singular point.

Now let $K$ have characteristic $2$. Then the derivatives of $W_E$ are $a_1y+x^2+a_4$ and $a_1x+a_3$. Moreover $b_2=a_1^2$, $b_4=a_1a_3$, $b_6=a_3^2$, and

$$
\Delta=a_1^4b_8+a_3^4+a_1^3a_3^3 .
$$

If $a_1\neq0$, then both derivatives are zero only at the point with $x_0=a_3/a_1$ and $y_0=(x_0^2+a_4)/a_1$. A calculation gives $W_E(x_0,y_0)=\Delta/a_1^6$. So for $\Delta=0$ this is the only singular point. If $a_1=0$, then $\Delta=a_3^4$. For $\Delta=0$ we have $a_3=0$, and a point $(x_0,y_0)$ is singular if and
only if $x_0^2=a_4$ and $y_0^2=x_0^3+a_2x_0^2+a_4x_0+a_6$. In characteristic $2$ every element of $\overline K$ has exactly one square root. So there is exactly one singular point.

(3) Let $(x_0,y_0)$ be the singular point, and let $\tau=(1,x_0,0,y_0)$. As in (1) we have $b_4'=b_6'=0$, and so $c_4=b_2'^2$ and $c_6=-b_2'^3$ with $b_2'=b_2+12x_0$.

Let the characteristic of $K$ be neither $2$ nor $3$. If $c_4\neq0$, then $b_2'=-c_6/c_4$, and if $c_4=0$, then $b_2'=0$. In both cases $x_0=(b_2'-b_2)/12$ belongs to $K$, and so does $y_0=-(a_1x_0+a_3)/2$.

Let the characteristic be $3$. Again it suffices to show that $x_0\in K$. We have $b_4+b_2x_0=b_4'=0$ and $c_4=b_2^2$. If $c_4\neq0$, then $x_0=-b_4/b_2$. If $c_4=0$, then $b_2=0$, and hence $b_4=0$. Then $0=b_6'=b_6+x_0^3$. If $K$ is perfect, then $-b_6$ has a cube root in $K$ by {prf:ref}`thm-perfect-fields`(1), and it is the only one in $\overline K$.

Let the characteristic be $2$. Then $c_4=a_1^4$. If $c_4\neq0$, then the formulas in (2) show that $x_0,y_0\in K$. If $c_4=0$, then $x_0$ and $y_0$ are the square roots that are given in (2), and they belong to $K$ if $K$ is perfect.
:::

:::{prf:definition} Node and cusp
:label: def-weierstrass-node-cusp

Let $E$ be a Weierstrass equation over $K$ with $\Delta=0$, let $S=(x_0,y_0)$ be the singular point of $E(\overline K)$, and let $\tau=(1,x_0,0,y_0)$. Then $E^\tau$ is the equation $y^2+a_1xy=x^3+bx^2$ with $b=a_2+3x_0$. Let $\alpha,\beta\in\overline K$ be the roots of $T^2+a_1T-b$. Then $E^\tau$
is the equation

$$
(y-\alpha x)(y-\beta x)=x^3 .
$$

The lines $y-y_0=\alpha(x-x_0)$ and $y-y_0=\beta(x-x_0)$ are the *tangents* of $E$ at $S$. The point $S$ is a *node* if $\alpha\neq\beta$, and a *cusp* if $\alpha=\beta$.
:::

:::{prf:proposition} Criterion for a node
:label: prop-weierstrass-node-cusp

Let $E$ be a Weierstrass equation over $K$ with $\Delta=0$, and let $\alpha,\beta$ be as in {prf:ref}`def-weierstrass-node-cusp`. Then $c_4=(\alpha-\beta)^4$. So the singular point is a node if and only if $c_4\neq0$.
:::

:::{prf:proof}
For $E^\tau$ we have $a_3'=a_4'=0$, and so $b_4'=0$ and $c_4=c_4'=b_2'^2$. Moreover $b_2'=a_1^2+4b=(\alpha+\beta)^2-4\alpha\beta=(\alpha-\beta)^2$.
:::

:::{prf:theorem} Normal forms
:label: thm-weierstrass-normal-forms

Let $E$ be a Weierstrass equation over $K$.

1. If the characteristic of $K$ is not $2$, then $E$ is isomorphic over $K$ to

   $$
   y^2=x^3+\tfrac{b_2}4x^2+\tfrac{b_4}2x+\tfrac{b_6}4 .
   $$

1. If the characteristic of $K$ is not $2$ or $3$, then $E$ is isomorphic over $K$ to

   $$
   y^2=x^3-\tfrac{c_4}{48}x-\tfrac{c_6}{864} .
   $$

   The equation $y^2=x^3+Ax+B$ has $c_4=-48A$, $c_6=-864B$, and $\Delta=-16(4A^3+27B^2)$.
1. If the characteristic of $K$ is $3$, then $E$ is isomorphic over $K$ to one of the following equations:

   $$
   \begin{aligned}
   y^2&=x^3+a_2x^2+a_6\quad\text{with }a_2\neq0,&c_4&=a_2^2,&\Delta&=-a_2^3a_6 ;\\
   y^2&=x^3+a_4x+a_6,&c_4&=0,&\Delta&=-a_4^3 .
   \end{aligned}
   $$

1. If the characteristic of $K$ is $2$, then $E$ is isomorphic over $K$ to one of the following equations:

   $$
   \begin{aligned}
   y^2+xy&=x^3+a_2x^2+a_6,&c_4&=1,&\Delta&=a_6 ;\\
   y^2+a_3y&=x^3+a_4x+a_6,&c_4&=0,&\Delta&=a_3^4 .
   \end{aligned}
   $$

In (3) and (4) the first form occurs if $c_4\neq0$, and the second one if $c_4=0$.
:::

:::{prf:proof}
(1) We take $\tau=(1,0,-\tfrac{a_1}2,-\tfrac{a_3}2)$. Then $a_1'=a_3'=0$, and hence $b_2'=4a_2'$, $b_4'=2a_4'$, and $b_6'=4a_6'$. By {prf:ref}`prop-weierstrass-transformation` the $b_i'$ are equal to the $b_i$, because $r=0$ and $u=1$.

(2) We may start with an equation as in (1), because $c_4$ and $c_6$ do not change there. The change $(1,-\tfrac{b_2}{12},0,0)$ keeps $a_1'=a_3'=0$ and gives $b_2'=0$. So $a_2'=0$, $c_4=c_4'=-24b_4'=-48a_4'$, and $c_6=c_6'=-216b_6'=-864a_6'$. For the equation $y^2=x^3+Ax+B$ we have $b_2=0$, $b_4=2A$, $b_6=4B$,
and $b_8=-A^2$, which gives the formulas.

(3) By (1) we may assume that $a_1=a_3=0$. In characteristic $3$ we then have $b_2=a_2$, $b_4=-a_4$, $b_6=a_6$, $b_8=a_2a_6-a_4^2$, and $c_4=a_2^2$. If $a_2\neq0$, we apply the change $(1,r,0,0)$ with $r=a_4/a_2$. It gives $a_2'=a_2$ and $a_4'=a_4+2ra_2+3r^2=a_4-ra_2=0$. Then
$\Delta'=-b_2'^2b_8'=-a_2^3a_6'$, since $b_4'=0$ and $27=0$ in $K$. If $a_2=0$, then the equation has the second form, and $\Delta=-8b_4^3=-a_4^3$.

(4) In characteristic $2$ we have $c_4=a_1^4$. If $a_1\neq0$, we put $r=a_3/a_1$ and $t=(a_4+r^2)/a_1$. The change $(1,r,0,t)$ gives $a_1'=a_1$, $a_3'=a_3+ra_1=0$, and $a_4'=a_4+ta_1+r^2=0$. The change $(a_1,0,0,0)$ then gives an equation with $a_1=1$ and $a_3=a_4=0$. For such an equation $b_2=1$, $b_4=b_6=0$, and $b_8=a_6$, so
$\Delta=a_6$. If $a_1=0$, the change $(1,a_2,0,0)$ gives $a_1'=0$ and $a_2'=a_2+3a_2=0$. For an equation with $a_1=a_2=0$ we have $b_2=b_4=0$ and $b_6=a_3^2$, so $\Delta=a_3^4$.

The number $c_4$ is multiplied by a power of $u$. So the last claim follows from the values of $c_4$.
:::

:::{prf:definition} Elliptic curve
:label: def-elliptic-curve

An *elliptic curve* over $K$ is a Weierstrass equation $E$ over $K$ with $\Delta\neq0$. If $E$ is an elliptic curve over $K$, then it is an elliptic curve over every extension field $L$ of $K$, and $E(L)$ is the set of its points over $L$.
:::

:::{prf:remark} Other definitions of elliptic curves
:label: rem-elliptic-curve-definitions

In algebraic geometry an elliptic curve over $K$ is a smooth projective curve $C$ of genus $1$ together with a point $P$ of $C$ over $K$. By the Riemann–Roch theorem, for every such pair $(C,P)$ there are an elliptic curve $E$ in the sense of {prf:ref}`def-elliptic-curve` and an isomorphism from $C$ onto the projective curve of $E$ that maps $P$ to $O$. Conversely
the projective curve of $E$, with the point $O$, is such a pair, and two elliptic curves $E$ and $E'$ in the sense of {prf:ref}`def-elliptic-curve` give isomorphic pairs if and only if they are isomorphic in the sense of {prf:ref}`def-weierstrass-change`. In particular every nonsingular projective plane cubic curve with a point over $K$ has a Weierstrass equation, but the
isomorphism is not always given by a linear change of the coordinates of the plane. On the pages of this encyclopaedia on elliptic curves only {prf:ref}`def-elliptic-curve` is used, and nothing in this remark is needed for the proofs.
:::

:::{prf:example} Weierstrass equations
:label: ex-weierstrass-equations

(1) The equation $y^2+y=x^3-x$ over $\mathbb{Q}$ has $a_3=1$, $a_4=-1$, and $a_1=a_2=a_6=0$. So $b_2=0$, $b_4=-2$, $b_6=1$, $b_8=-1$, $c_4=48$, $c_6=-216$, and

$$
\Delta=-8\cdot(-2)^3-27=37 .
$$

It is an elliptic curve over $\mathbb{Q}$, and the same equation is an elliptic curve over the field $\mathbb{F}_p$ for every prime number $p\neq37$. Over $\mathbb{F}_{37}$ we have $\Delta=0$ and $c_4\neq0$. The singular point is the node $(5,18)$: we have $2\cdot18+1=37$, $3\cdot5^2-1=74$, and $18^2+18=342=5^3-5+6\cdot37$.
The change of variables $(\tfrac12,0,0,-\tfrac12)$ takes the equation over $\mathbb{Q}$ to $y^2=x^3-16x+16$, whose discriminant is $2^{12}\cdot37$.

(2) In characteristic $2$ the equation $y^2=x^3+Ax+B$ has $\Delta=0$ for all $A$ and $B$. The equation $y^2+y=x^3$ has $\Delta=-27$. It is an elliptic curve over every field of characteristic different from $3$.

(3) The equation $y^2=x^3$ has $\Delta=0$ and $c_4=0$ over every field, and its singular point $(0,0)$ is a cusp. The equation $y^2+xy=x^3$ has $\Delta=0$ and $c_4=1$ over every field. Its singular point $(0,0)$ is a node with the tangents $y=0$ and $y=-x$. The equation $y^2=x^3-x^2$ over $\mathbb{R}$ has
$c_4=16$, and its singular point $(0,0)$ is a node with the tangents $y=ix$ and $y=-ix$, which are not defined over $\mathbb{R}$. It is an isolated point of the set of the real solutions, because $x^3-x^2<0$ for all real numbers $x<1$ except $x=0$.

(4) Let $K=\mathbb{F}_2(t)$ be the field of rational functions, and let $E$ be the equation $y^2=x^3+t$ over $K$. Then $\Delta=0$ and $c_4=0$. In $\overline K$ let $w$ be the square root of $t$. By the proof of {prf:ref}`thm-weierstrass-singular-point` the singular point of $E(\overline K)$ is $(0,w)$, and it does not belong to $E(K)$, because $t$ is not a square in $K$. So all
points of $E(K)$ are nonsingular, but $E$ is not nonsingular. In the same way the only singular point of $y^2=x^3-t$ over $\mathbb{F}_3(t)$ is $(w,0)$ with $w^3=t$.
:::

% history

Tate's survey of the arithmetic of elliptic curves, which appeared in 1974, contains the general
equation with the coefficients $a_1$, $a_2$, $a_3$, $a_4$, and $a_6$, the quantities $b_i$, $c_i$,
and $\Delta$, the relations between them, and the rules for their transformation (Section 2, pp.
179–181 of {cite}`Tate1974`). Tate calls it a Weierstrass equation because, if the characteristic
is not $2$ or $3$, a linear change of the variables gives the equation of Weierstrass between the
function $\wp$ and its derivative (Section 2, p. 180 of {cite}`Tate1974`). He states that the
curve is nonsingular if and only if $\Delta\neq0$, and he describes the singular curves with a
node and with a cusp (Section 2, pp. 180–182 of {cite}`Tate1974`). Milne reports that Tate
wrote out these formulas for an arbitrary characteristic in a letter to Cassels (Chapter II,
Section 2, p. 54 of {cite}`Milne2006`).

The books of Milne and of Bombieri and Gubler obtain the Weierstrass equation from a curve of
genus $1$ by the Riemann–Roch theorem (Chapter II, Section 1, pp. 47–48 of {cite}`Milne2006`;
Section 8.3.4, pp. 241–242 of {cite}`BombieriGubler2006`). Diamond and Shurman define an elliptic
curve by its Weierstrass equation, as on this page, and leave the transformation formulas to the
reader as an exercise (Section 8.1, p. 310, and Exercise 8.1.1, pp. 314–315 of
{cite}`DiamondShurman2005`). Milne states that every isomorphism of elliptic curves that maps the
point $O$ to the point $O$ is given by an admissible change of variables (Chapter II, Theorem
2.4(b), p. 53 of {cite}`Milne2006`). {prf:ref}`prop-weierstrass-change-projective` is about linear
maps, and it holds also for equations with $\Delta=0$.

Angdinata and Xu prove that a singular point implies $\Delta=0$ by a translation of this point to
$(0,0)$ (Section 2.2, p. 6:5 of {cite}`AngdinataXu2023`). In the first printing of their book, Diamond and Shurman assert
that the singular point has coordinates in the ground field (Section 8.1, p. 313, and Exercise
8.1.5(a), p. 316 of {cite}`DiamondShurman2005`). Shurman's corrections to the third printing add
a perfectness hypothesis in characteristic $2$ (correction to p. 316, line $-15$ of that
printing), and also apply to earlier printings (pp. 1, 5 of {cite}`Shurman2016ModularFormsErrata`).
The analogous obstruction in characteristic $3$ is not covered by that correction (noted by ModernMath).
{prf:ref}`ex-weierstrass-equations`(4) gives counterexamples in both characteristics, and
{prf:ref}`thm-weierstrass-singular-point`(3) gives sufficient conditions for rationality.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The files of Mathlib are those of its folder `AlgebraicGeometry/EllipticCurve`. The Weierstrass equation is the structure `WeierstrassCurve` of the file `Weierstrass.lean` (by Kevin Buzzard and David Kurniadi Angdinata), and it consists of the five coefficients in a commutative ring. There an elliptic curve is a Weierstrass equation whose discriminant is a unit.
The changes of variables, their group, and the transformation formulas are in `VariableChange.lean` (by Kevin Buzzard, David Kurniadi Angdinata, and Jz Pan), and the normal forms are in `NormalForms.lean` (by Jz Pan). The affine points and their nonsingularity are treated in `Affine/Basic.lean` (by David Kurniadi Angdinata), where a point is called nonsingular if one of the
two partial derivatives of $W_E$ is not zero there.

That a Weierstrass equation with $\Delta=0$ has a singular point was not found in Mathlib at this commit, but it is in Tau Ceti for perfect fields, in the file `Affine/Singular.lean` of its folder with the same name (by the Tau Ceti contributors). The file `Projective/VariableChange.lean` of the same folder has the action of the changes of variables on the points of the projective plane.
