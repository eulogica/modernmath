(sec-vector-fields-integral-curves)=
# Vector fields and integral curves

A vector field on a smooth manifold assigns to every point a tangent vector at this point that
depends smoothly on the point, and an integral curve is a curve whose velocity at every time is
the value of the vector field at the place that it has reached. So a vector field is an ordinary
differential equation on the manifold, and its integral curves are the solutions. For example, the
vector field on the plane with the value $(-y,x)$ at the point $(x,y)$ has the integral curves
$t\mapsto(a\cos t-b\sin t,\,a\sin t+b\cos t)$, which run on circles around the origin if $(a,b)\ne(0,0)$. This page
describes vector fields by their components and as derivations of the algebra of smooth functions,
introduces the Lie bracket, and proves the existence and the uniqueness of maximal integral
curves.

This page contains the following statements.

* {prf:ref}`def-vector-field-manifold`: vector fields and their components.
* {prf:ref}`prop-vector-field-components`: criteria for smoothness, operations, and extension of a tangent vector.
* {prf:ref}`thm-vector-fields-derivations`: vector fields are the derivations of the algebra of smooth functions.
* {prf:ref}`def-lie-bracket-vector-fields`: the Lie bracket.
* {prf:ref}`prop-lie-bracket-vector-fields`: the Lie bracket in coordinates, and the Lie algebra of vector fields.
* {prf:ref}`def-related-vector-fields`: vector fields that are related by a smooth map.
* {prf:ref}`prop-related-vector-fields`: related vector fields, their brackets, and diffeomorphisms.
* {prf:ref}`def-integral-curve-manifold`: integral curves and complete vector fields.
* {prf:ref}`lem-local-integral-curves`: local existence and local uniqueness.
* {prf:ref}`thm-maximal-integral-curves`: maximal integral curves.
* {prf:ref}`cor-complete-vector-fields`: vector fields with compact support are complete.
* {prf:ref}`prop-integral-curves-related`: integral curves of related and of rescaled vector fields.
* {prf:ref}`prop-smooth-global-flows`: vector fields that belong to smooth actions of $\mathbb{R}$.
* {prf:ref}`ex-vector-fields`: complete and incomplete vector fields, vector fields on spheres, and linear vector fields.
* {prf:ref}`ex-integral-curves-line-two-origins`: integral curves that are not unique on a space that is not Hausdorff.

Smooth manifolds are those of {prf:ref}`def-smooth-manifold`. The countable base is not used on this page. The Hausdorff property is used in
two ways. {prf:ref}`prop-vector-field-components`(4) and {prf:ref}`thm-vector-fields-derivations`, and with it the definition of the Lie
bracket, need smooth functions on the whole manifold that are $1$ near a point and $0$ outside a given neighbourhood, and
{prf:ref}`thm-maximal-integral-curves`(1) needs that two continuous maps agree on a closed set. How integral curves depend on the starting
point is not treated here. For complete vector fields see {prf:ref}`thm-complete-fields-and-smooth-flows`.

(sec-vector-fields-derivations)=
## Vector fields and derivations

:::{prf:definition} Vector field
:label: def-vector-field-manifold

Let $M$ be a smooth manifold of dimension $n$. A *vector field* on $M$ is a smooth map $M\to TM$ of the form $p\mapsto(p,X_p)$ with $X_p\in T_pM$ for all $p\in M$. It is denoted by $X$, and $\mathfrak{X}(M)$ is the set of all vector fields on $M$. The *support* of $X$ is the closure of the set $\{p\in M:X_p\ne0\}$.

More generally let $X=(X_p)_{p\in M}$ be a family of tangent vectors $X_p\in T_pM$. For a chart $\varphi\colon U\to\varphi(U)$ of $M$ the *component* of $X$ in $\varphi$ is the map $X_\varphi\colon U\to\mathbb{R}^n$ whose value at $p$ is the coordinate vector of $X_p$ in $\varphi$. If $W\subseteq M$ is open, $E$ is a finite-dimensional real vector space, and $f\colon W\to E$ is smooth,
let $Xf\colon W\to E$ be the map $p\mapsto df_p(X_p)$.
:::

Let $W$ be an open subset of a finite-dimensional real vector space $E$. By {prf:ref}`prop-tangent-map-smooth`(2) the vector fields on $W$ correspond to the smooth maps $W\to E$. With this identification $Xf$ is the derivative of $f$ in the direction of $X$, as on [](#sec-riemannian-metrics-open-sets), where it is denoted by $\partial_Xf$.

:::{prf:proposition} Components of vector fields
:label: prop-vector-field-components

Let $M$ be a smooth manifold of dimension $n$.

1. Let $X=(X_p)_{p\in M}$ be a family of tangent vectors $X_p\in T_pM$. For a chart $\varphi=(x_1,\dots,x_n)\colon U\to\varphi(U)$ let $X_\varphi=(X_1,\dots,X_n)$. Then $X_i=Xx_i$ for all $i$, and

   $$
   Xf=\sum_{i=1}^nX_i\,\frac{\partial f}{\partial x_i}\quad\text{on }U\cap W,\qquad\text{where }\frac{\partial f}{\partial x_i}=\partial_i(f\circ\varphi^{-1})\circ\varphi,
   $$

   for every smooth function $f$ on an open set $W\subseteq M$.
1. The following conditions on such a family are equivalent.
   - (a) $X$ is a vector field.
   - (b) For every chart $\varphi$ of $M$ the component $X_\varphi$ is smooth.
   - (c) Every point of $M$ belongs to the domain of a chart $\varphi$ for which $X_\varphi$ is smooth.
   - (d) For every open set $W\subseteq M$ and every $f\in C^\infty(W)$ the function $Xf$ on $W$ is smooth.
1. If $X,Y\in\mathfrak{X}(M)$ and $f,g\in C^\infty(M)$, then $p\mapsto f(p)X_p+g(p)Y_p$ is a vector field $fX+gY$. So $\mathfrak{X}(M)$ is a module over the ring $C^\infty(M)$ and a real vector space. The restriction $X|_W$ of $X\in\mathfrak{X}(M)$ to an open set $W\subseteq M$ is a vector field on $W$.
1. Let $p\in M$, let $v\in T_pM$, and let $U$ be a neighbourhood of $p$. There is a vector field $X$ on $M$ with $X_p=v$ whose support is compact and contained in $U$.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-tangent-vectors-derivations`(1) at the points of $U\cap W$.

(2) Let $T\varphi$ be the chart of $TM$ that belongs to the chart $\varphi\colon U\to\varphi(U)$ of $M$ ({prf:ref}`thm-tangent-bundle-manifold`). The map $p\mapsto T\varphi(p,X_p)=(\varphi(p),X_\varphi(p))$ is smooth on $U$ if and only if $X_\varphi$ is smooth. This shows that (a), (b), and (c) are equivalent. If (b) holds, then (d) follows from the formula in (1). If (d) holds, the components
$X_i=Xx_i$ are smooth, and this is (b).

(3) We have $(fX+gY)_\varphi=fX_\varphi+gY_\varphi$ and $(X|_W)_\psi=X_\varphi|_{U\cap W}$ for the restriction $\psi$ of a chart $\varphi\colon U\to\varphi(U)$ to $U\cap W$. So these families are vector fields by (2).

(4) Let $\varphi\colon V\to\varphi(V)$ be a chart at $p$ with $V\subseteq U$, and let $\rho$ be a function as in {prf:ref}`prop-smooth-bump-functions`(2) whose support is compact and contained in $V$. For $q\in V$ let $X_q\in T_qM$ be the vector with the coordinate vector $\rho(q)v_\varphi$ in $\varphi$, and for $q\in M\setminus V$ let $X_q=0$. The restrictions of $X$ to the open sets $V$ and
$M\setminus\operatorname{supp}(\rho)$ are vector fields by (2), so $X$ is a vector field. The support of $X$ is a closed subset of $\operatorname{supp}(\rho)$, and $X_p=v$.
:::

:::{prf:theorem} Vector fields as derivations
:label: thm-vector-fields-derivations

Let $M$ be a smooth manifold. A *derivation* of the algebra $C^\infty(M)$ is a linear map $D\colon C^\infty(M)\to C^\infty(M)$ over $\mathbb{R}$ with

$$
D(fg)=f\,D(g)+g\,D(f)\qquad\text{for all }f,g\in C^\infty(M).
$$

For $X\in\mathfrak{X}(M)$ the map $D_X\colon C^\infty(M)\to C^\infty(M)$, $D_X(f)=Xf$, is a derivation. The map $X\mapsto D_X$ is a linear bijection of $\mathfrak{X}(M)$ onto the vector space of all derivations of $C^\infty(M)$, and $D_{gX}=g\,D_X$ for $g\in C^\infty(M)$.
:::

:::{prf:proof}
The function $Xf$ is smooth by {prf:ref}`prop-vector-field-components`(2). By {prf:ref}`thm-tangent-vectors-derivations`(1) $D_X$ is a derivation, and $D_X$ depends linearly on $X$, with $D_{gX}=gD_X$, because $df_p$ is linear.

Let $D$ be a derivation of $C^\infty(M)$. For $p\in M$ the map $f\mapsto D(f)(p)$ satisfies the condition in {prf:ref}`prop-smooth-bump-functions`(3). So there is exactly one vector $X_p\in T_pM$ with $D(f)(p)=df_p(X_p)$ for all $f\in C^\infty(M)$. In particular there is at most one $X\in\mathfrak{X}(M)$ with $D_X=D$. It remains to show that the family $X=(X_p)_{p\in M}$ is a vector field. Let
$p\in M$, let $\varphi=(x_1,\dots,x_n)$ be a chart at $p$ with the domain $U$, and let $\rho\in C^\infty(M)$ be a function whose support is contained in $U$ and that is equal to $1$ on an open neighbourhood $W\subseteq U$ of $p$. The function $h_i$ that is $\rho x_i$ on $U$ and $0$ on $M\setminus U$ is smooth ({prf:ref}`prop-smooth-bump-functions`(1)). It is equal to $x_i$ on $W$, so for $q\in W$
the number $D(h_i)(q)=d(h_i)_q(X_q)=d(x_i)_q(X_q)$ is the $i$th component of $X_\varphi(q)$. Hence $X_\varphi$ is smooth on $W$, and $X$ is a vector field by {prf:ref}`prop-vector-field-components`(2), applied to the charts $\varphi|_W$.
:::

(sec-lie-bracket-vector-fields)=
## The Lie bracket

:::{prf:definition} Lie bracket of vector fields
:label: def-lie-bracket-vector-fields

Let $X$ and $Y$ be vector fields on a smooth manifold $M$. For $f,g\in C^\infty(M)$ we have

$$
X(Y(fg))=X(f\,Yg+g\,Yf)=f\,X(Yg)+g\,X(Yf)+(Xf)(Yg)+(Xg)(Yf).
$$

The sum of the last two terms does not change if $X$ and $Y$ are exchanged. So the linear map $f\mapsto X(Yf)-Y(Xf)$ is a derivation of $C^\infty(M)$. By {prf:ref}`thm-vector-fields-derivations` there is exactly one vector field $[X,Y]$ on $M$, the *Lie bracket* of $X$ and $Y$, with

$$
[X,Y]f=X(Yf)-Y(Xf)\qquad\text{for all }f\in C^\infty(M).
$$
:::

:::{prf:proposition} Properties of the Lie bracket
:label: prop-lie-bracket-vector-fields

Let $X$ and $Y$ be vector fields on a smooth manifold $M$ of dimension $n$.

1. If $W\subseteq M$ is open, then $[X,Y]f=X(Yf)-Y(Xf)$ for all $f\in C^\infty(W)$, and $[X|_W,Y|_W]=[X,Y]|_W$.
1. Let $\varphi=(x_1,\dots,x_n)$ be a chart of $M$, $X_\varphi=(X_1,\dots,X_n)$, and $Y_\varphi=(Y_1,\dots,Y_n)$. The $j$th component of $[X,Y]$ in $\varphi$ is

   $$
   X(Y_j)-Y(X_j)=\sum_{i=1}^n\Bigl(X_i\,\frac{\partial Y_j}{\partial x_i}-Y_i\,\frac{\partial X_j}{\partial x_i}\Bigr).
   $$

   In particular, if $W$ is an open subset of a finite-dimensional real vector space $E$ and $X$ and $Y$ are regarded as smooth maps $W\to E$, then $[X,Y](a)=DY(a)X(a)-DX(a)Y(a)$ for $a\in W$.
1. With this bracket the real vector space $\mathfrak{X}(M)$ is a Lie algebra over $\mathbb{R}$. For $f,g\in C^\infty(M)$ we have

   $$
   [fX,gY]=fg\,[X,Y]+f\,(Xg)\,Y-g\,(Yf)\,X.
   $$
:::

:::{prf:proof}
(1) Let $f\in C^\infty(W)$ and $p\in W$. By {prf:ref}`prop-smooth-bump-functions`(3) there is $\tilde f\in C^\infty(M)$ that agrees with $f$ on an open neighbourhood of $p$. There $Yf=Y\tilde f$ and $Xf=X\tilde f$, because the derivative at a point depends only on the germ. So $X(Yf)$, $Y(Xf)$, and $[X,Y]f$ have the same values at $p$ as $X(Y\tilde f)$, $Y(X\tilde f)$, and
$[X,Y]\tilde f$. This shows the first claim. The vector field $[X,Y]|_W$ satisfies the condition that determines $[X|_W,Y|_W]$, and so the two are equal.

(2) By {prf:ref}`prop-vector-field-components`(1) the $j$th component of $[X,Y]$ is $[X,Y]x_j$, and by (1) this is $X(Yx_j)-Y(Xx_j)=X(Y_j)-Y(X_j)$. The formula follows from {prf:ref}`prop-vector-field-components`(1). For $W\subseteq E$ let $T\colon E\to\mathbb{R}^n$ be a linear bijection. In the chart $T|_W$ the components of $X$ and $Y$ are $T\circ X$ and $T\circ Y$, so the component of $[X,Y]$ at
$a$ is $D(T\circ Y)(a)X(a)-D(T\circ X)(a)Y(a)=T\bigl(DY(a)X(a)-DX(a)Y(a)\bigr)$.

(3) The bracket is bilinear over $\mathbb{R}$, and $[X,X]=0$. We write $D_X$ for the linear map $f\mapsto Xf$ on $C^\infty(M)$. Then $D_{[X,Y]}=D_XD_Y-D_YD_X$. For linear maps $A$, $B$, and $C$ of a vector space to itself and $[A,B]=AB-BA$, the sum $[A,[B,C]]+[B,[C,A]]+[C,[A,B]]$ is $0$, because each of the six products of $A$, $B$, and $C$ occurs once with each sign. As $X\mapsto D_X$ is linear and
injective, the Jacobi identity holds in $\mathfrak{X}(M)$. For $h\in C^\infty(M)$ we have

$$
fX(g\,Yh)-gY(f\,Xh)=f(Xg)(Yh)+fg\,X(Yh)-g(Yf)(Xh)-gf\,Y(Xh),
$$

and this is the last claim.
:::

The bracket of two complete vector fields is zero if and only if their flows commute ({prf:ref}`thm-commuting-flows-on-manifolds`).

If $\varphi=(x_1,\dots,x_n)$ is a chart with the domain $U$, the vector fields $\frac\partial{\partial x_1},\dots,\frac\partial{\partial x_n}$ on $U$ have constant components. So their brackets are $0$, which expresses the symmetry of second derivatives.

:::{prf:definition} Related vector fields
:label: def-related-vector-fields

Let $f\colon M\to N$ be a smooth map between smooth manifolds. Vector fields $X\in\mathfrak{X}(M)$ and $Y\in\mathfrak{X}(N)$ are *$f$-related* if $df_p(X_p)=Y_{f(p)}$ for all $p\in M$.
:::

:::{prf:proposition} Related vector fields
:label: prop-related-vector-fields

Let $f\colon M\to N$ be a smooth map between smooth manifolds.

1. Vector fields $X\in\mathfrak{X}(M)$ and $Y\in\mathfrak{X}(N)$ are $f$-related if and only if $X(h\circ f)=(Yh)\circ f$ on $f^{-1}(V)$ for every open set $V\subseteq N$ and every $h\in C^\infty(V)$.
1. If $X_1$ and $Y_1$ are $f$-related and $X_2$ and $Y_2$ are $f$-related, then $[X_1,X_2]$ and $[Y_1,Y_2]$ are $f$-related.
1. Let $f$ be a diffeomorphism. For every $X\in\mathfrak{X}(M)$ there is exactly one vector field $f_*X$ on $N$ such that $X$ and $f_*X$ are $f$-related. The map $f_*\colon\mathfrak{X}(M)\to\mathfrak{X}(N)$ is a linear bijection with $f_*[X,Y]=[f_*X,f_*Y]$ for all $X,Y\in\mathfrak{X}(M)$.

:::

:::{prf:proof}
(1) Let $p\in M$. For a smooth function $h$ on an open neighbourhood of $f(p)$ we have $X(h\circ f)(p)=dh_{f(p)}(df_p(X_p))$ by the chain rule, and $(Yh)(f(p))=dh_{f(p)}(Y_{f(p)})$. By {prf:ref}`thm-tangent-vectors-derivations`(2) these numbers are equal for all $h$ if and only if $df_p(X_p)=Y_{f(p)}$.

(2) Let $h\in C^\infty(V)$ for an open set $V\subseteq N$. By (1) we have $X_1(X_2(h\circ f))=X_1((Y_2h)\circ f)=(Y_1(Y_2h))\circ f$. We subtract the same equation with the indices $1$ and $2$ exchanged. By {prf:ref}`prop-lie-bracket-vector-fields`(1) this gives $[X_1,X_2](h\circ f)=([Y_1,Y_2]h)\circ f$, and the claim follows from (1).

(3) The vector $(f_*X)_q$ has to be $df_p(X_p)$ for $p=f^{-1}(q)$. The map $q\mapsto(q,(f_*X)_q)$ is the composite of $f^{-1}$, the map $p\mapsto(p,X_p)$, and $Tf$, so it is smooth ({prf:ref}`prop-tangent-map-smooth`(1)). The map $f_*$ is linear, and its inverse is $(f^{-1})_*$, because $d(f^{-1})_{f(p)}$ is the inverse of $df_p$. By (2) $[X,Y]$ and $[f_*X,f_*Y]$ are $f$-related.
:::

(sec-integral-curves)=
## Integral curves

:::{prf:definition} Integral curve, complete vector field
:label: def-integral-curve-manifold

Let $X$ be a vector field on a smooth manifold $M$. An *integral curve* of $X$ is a smooth map $c\colon J\to M$ on a nonempty open interval $J\subseteq\mathbb{R}$ with $c'(t)=X_{c(t)}$ for all $t\in J$. It *starts* at $p\in M$ if $0\in J$ and $c(0)=p$. It is *maximal* if it is not the restriction of an integral curve on a larger open interval. The vector field $X$ is
*complete* if for every $p\in M$ there is an integral curve $\mathbb{R}\to M$ of $X$ that starts at $p$.
:::

If $c\colon J\to M$ is an integral curve of $X$ and $s\in\mathbb{R}$, then $t\mapsto c(s+t)$ is an integral curve of $X$ on the interval $J-s=\{t:s+t\in J\}$, because its velocity at $t$ is $c'(s+t)$.

In a chart the next lemma is the theorem on the local existence and uniqueness of solutions of ordinary differential equations. For fields on Banach spaces that may also depend on the time, see {prf:ref}`thm-picard-lindelof` and {prf:ref}`thm-ode-uniqueness`.

:::{prf:lemma} Local existence and uniqueness of integral curves
:label: lem-local-integral-curves

Let $X$ be a vector field on a smooth manifold $M$ and $p\in M$.

1. There are an open neighbourhood $U$ of $p$ and a number $\varepsilon>0$ such that for every $q\in U$ there is an integral curve $(-\varepsilon,\varepsilon)\to M$ of $X$ that starts at $q$.
1. If $b$ and $c$ are integral curves of $X$ on an open interval $J$ and $b(t_0)=c(t_0)$ for a number $t_0\in J$, then $b$ and $c$ agree on a neighbourhood of $t_0$.

:::

:::{prf:proof}
Let $\varphi\colon V\to\varphi(V)$ be a chart at $p$ with $\varphi(p)=0$, and let $F=X_\varphi\circ\varphi^{-1}\colon\varphi(V)\to\mathbb{R}^n$, a smooth map. By {prf:ref}`prop-velocity-curves`(1) a smooth map $c\colon J\to V$ is an integral curve of $X$ if and only if $x=\varphi\circ c$ satisfies $x'(t)=F(x(t))$ for all $t\in J$. Every differentiable map $x\colon J\to\varphi(V)$ with
this property is smooth: if $x$ is of class $C^k$, then so is $x'=F\circ x$, and $x$ is of class $C^{k+1}$. By the fundamental theorem of calculus the property is equivalent to

$$
x(t)=x(t_0)+\int_{t_0}^tF(x(s))\,ds\qquad\text{for all }t\in J
$$

for continuous maps $x\colon J\to\varphi(V)$ and one number $t_0\in J$.

Let $r>0$ be such that $\varphi(V)$ contains the closed ball $B$ with the centre $0$ and the radius $2r$. The set $B$ is compact and convex. So there are numbers $K,L\ge0$ with $|F(x)|\le K$ and $\|DF(x)\|\le L$ for all $x\in B$ ({prf:ref}`thm-extreme-values`), and $|F(x)-F(y)|\le L|x-y|$ for $x,y\in B$ by {prf:ref}`thm-mean-value-inequality-normed`(3).

(1) Let $\varepsilon>0$ be such that $\varepsilon K\le r$ and $\varepsilon L\le\frac12$, and let $U=\varphi^{-1}(\{x:|x|<r\})$. Let $q\in U$ and $a=\varphi(q)$. The set $Z$ of all continuous maps $x\colon[-\varepsilon,\varepsilon]\to B$ is not empty, and with the distance $\max_t|x(t)-y(t)|$ it is a complete metric space ({prf:ref}`prop-bounded-continuous-maps` and {prf:ref}`prop-complete-subspaces`(1)). For
$x\in Z$ let

$$
\Phi(x)(t)=a+\int_0^tF(x(s))\,ds\qquad\text{for }|t|\le\varepsilon.
$$

We have $|\Phi(x)(t)|\le r+\varepsilon K\le2r$, so $\Phi(x)\in Z$. For $x,y\in Z$ and $|t|\le\varepsilon$ the norm of $\Phi(x)(t)-\Phi(y)(t)$ is at most $\varepsilon L\max_s|x(s)-y(s)|\le\frac12\max_s|x(s)-y(s)|$. By {prf:ref}`thm-banach-fixed-point` there is $x\in Z$ with $\Phi(x)=x$. Then $t\mapsto\varphi^{-1}(x(t))$ is an integral curve of $X$ on $(-\varepsilon,\varepsilon)$ that starts at $q$.

(2) We may suppose that $p=b(t_0)=c(t_0)$. Let $\delta>0$ be such that $\delta L\le\frac12$ and such that for $|t-t_0|\le\delta$ we have $t\in J$, $b(t)\in V$, $c(t)\in V$, and the points $x(t)=\varphi(b(t))$ and $y(t)=\varphi(c(t))$ belong to $B$. Let $m$ be the maximum of $|x(t)-y(t)|$ for $|t-t_0|\le\delta$. As $x(t_0)=y(t_0)$, for these $t$ the point $x(t)-y(t)$ is the integral of $F(x(s))-F(y(s))$ from
$t_0$ to $t$. So $m\le\delta Lm\le\frac12m$, and $m=0$.
:::

:::{prf:theorem} Maximal integral curves
:label: thm-maximal-integral-curves

Let $X$ be a vector field on a smooth manifold $M$.

1. If two integral curves of $X$ on an open interval $J$ agree at a point of $J$, they are equal.
1. For every $p\in M$ there is exactly one maximal integral curve $c_p\colon J_p\to M$ of $X$ that starts at $p$. Every integral curve of $X$ that starts at $p$ is a restriction of $c_p$.
1. If $p\in M$, $s\in J_p$, and $q=c_p(s)$, then $J_q=\{t:s+t\in J_p\}$ and $c_q(t)=c_p(s+t)$ for all $t\in J_q$.
1. Let $p\in M$, and let $K\subseteq M$ be compact. If $b=\sup J_p$ is finite, there is a number $\varepsilon>0$ with $c_p(t)\notin K$ for all $t\in J_p$ with $t>b-\varepsilon$. If $a=\inf J_p$ is finite, there is a number $\varepsilon>0$ with $c_p(t)\notin K$ for all $t\in J_p$ with $t<a+\varepsilon$.

:::

:::{prf:proof}
(1) Let $b$ and $c$ be integral curves on $J$ that agree at a point. The set $\{t\in J:b(t)=c(t)\}$ is not empty, and it is open by {prf:ref}`lem-local-integral-curves`(2). It is closed in $J$, because it is the inverse image of the diagonal of $M\times M$ under the continuous map $t\mapsto(b(t),c(t))$, and the diagonal is closed as $M$ is a Hausdorff space ({prf:ref}`thm-hausdorff-criteria`). Since $J$ is connected ({prf:ref}`thm-connected-subsets-line`), it is equal to $J$.

(2) By {prf:ref}`lem-local-integral-curves`(1) there is an integral curve that starts at $p$. Let $J_p$ be the union of the domains of all such curves. It is an open interval. By (1) two of them agree on the intersection of their domains, which is an open interval that contains $0$. So there is a map $c_p\colon J_p\to M$ whose restriction to the domain of each of them is this curve. It is an
integral curve, and it has the claimed properties.

(3) The curve $t\mapsto c_p(s+t)$ on the interval $J_p-s=\{t:s+t\in J_p\}$ is an integral curve that starts at $q$. So by (2) $J_p-s\subseteq J_q$ and $c_q(t)=c_p(s+t)$ for $t\in J_p-s$. In particular $-s\in J_q$ and $c_q(-s)=p$. The same argument for $q$ and $-s$ shows that $J_q+s\subseteq J_p$.

(4) By {prf:ref}`lem-local-integral-curves`(1) and the compactness of $K$ there is $\varepsilon>0$ such that $(-\varepsilon,\varepsilon)\subseteq J_q$ for all $q\in K$. If $t\in J_p$ and $c_p(t)\in K$, then $t+u\in J_p$ for $|u|<\varepsilon$ by (3), and so $a+\varepsilon\le t\le b-\varepsilon$.
:::

:::{prf:corollary} Complete vector fields
:label: cor-complete-vector-fields

Let $X$ be a vector field on a smooth manifold $M$.

1. If there is a number $\varepsilon>0$ such that for every $p\in M$ an integral curve $(-\varepsilon,\varepsilon)\to M$ of $X$ starts at $p$, then $X$ is complete.
1. If the support of $X$ is compact, then $X$ is complete. In particular every vector field on a compact smooth manifold is complete.

:::

:::{prf:proof}
(1) Let $p\in M$, and suppose that $b=\sup J_p$ is finite. Let $s\in J_p$ with $s>b-\varepsilon$ and $q=c_p(s)$. By {prf:ref}`thm-maximal-integral-curves`(3) we have $s+t\in J_p$ for all $t\in J_q$, and by assumption $(-\varepsilon,\varepsilon)\subseteq J_q$. This contradicts $s+\varepsilon>b$. So $\sup J_p=\infty$, and in the same way $\inf J_p=-\infty$.

(2) Let $K$ be the support of $X$. By {prf:ref}`lem-local-integral-curves`(1) and the compactness of $K$ there is $\varepsilon>0$ such that for every $p\in K$ an integral curve on $(-\varepsilon,\varepsilon)$ starts at $p$. If $p\notin K$, then $X_p=0$, and the constant map $\mathbb{R}\to M$ with the value $p$ is an integral curve. So (1) can be applied.
:::

:::{prf:proposition} Integral curves of related and of rescaled vector fields
:label: prop-integral-curves-related

Let $f\colon M\to N$ be a smooth map between smooth manifolds, $X\in\mathfrak{X}(M)$, and $Y\in\mathfrak{X}(N)$.

1. The vector fields $X$ and $Y$ are $f$-related if and only if $f\circ c$ is an integral curve of $Y$ for every integral curve $c$ of $X$.
1. Let $f$ be a diffeomorphism. If $c_p\colon J_p\to M$ is the maximal integral curve of $X$ that starts at $p$, then $f\circ c_p$ is the maximal integral curve of $f_*X$ that starts at $f(p)$.
1. Let $a\in\mathbb{R}$, and let $c\colon J\to M$ be an integral curve of $X$. The map $t\mapsto c(at)$ on the open interval $\{t:at\in J\}$, if this set is not empty, is an integral curve of $aX$.

:::

:::{prf:proof}
(1) For an integral curve $c$ of $X$ we have $(f\circ c)'(t)=df_{c(t)}(c'(t))=df_{c(t)}(X_{c(t)})$. If $X$ and $Y$ are $f$-related, this is $Y_{f(c(t))}$. Conversely let $p\in M$, and let $c$ be an integral curve of $X$ that starts at $p$ ({prf:ref}`lem-local-integral-curves`(1)). If $f\circ c$ is an integral curve of $Y$, then $df_p(X_p)=(f\circ c)'(0)=Y_{f(p)}$.

(2) By (1) $f\circ c_p$ is an integral curve of $f_*X$. If an integral curve $b$ of $f_*X$ on a larger interval extends it, then $f^{-1}\circ b$ is an integral curve of $X$ that extends $c_p$, and this is not possible.

(3) By the chain rule the velocity of $t\mapsto c(at)$ at $t$ is $a\,c'(at)=aX_{c(at)}$.
:::

:::{prf:proposition} Smooth actions of the real line
:label: prop-smooth-global-flows

Let $M$ be a smooth manifold and $\theta\colon\mathbb{R}\times M\to M$ a smooth map with $\theta(0,p)=p$ and $\theta(s,\theta(t,p))=\theta(s+t,p)$ for all $s,t\in\mathbb{R}$ and $p\in M$. For $p\in M$ let $X_p$ be the velocity of the curve $t\mapsto\theta(t,p)$ at $0$. Then $X$ is a complete vector field on $M$, and $t\mapsto\theta(t,p)$ is its maximal integral curve that starts at $p$.
:::

:::{prf:proof}
Let $W\subseteq M$ be open, $f\in C^\infty(W)$, and $p\in W$. By {prf:ref}`prop-velocity-curves`(1) the number $Xf(p)=df_p(X_p)$ is the derivative of $t\mapsto f(\theta(t,p))$ at $0$. The function $(t,q)\mapsto f(\theta(t,q))$ is smooth on the open set $\theta^{-1}(W)$, which contains $\{0\}\times W$. In the coordinates of a chart of $M$ its partial derivative with respect to $t$ is a smooth
function. So $Xf$ is smooth, and $X$ is a vector field by {prf:ref}`prop-vector-field-components`(2). Let $c(t)=\theta(t,p)$. Then $c(t+s)=\theta(s,c(t))$ for all $s\in\mathbb{R}$, and the derivative with respect to $s$ at $0$ gives $c'(t)=X_{c(t)}$.
:::

Conversely, the integral curves of every complete vector field form a smooth action of the real line
({prf:ref}`thm-complete-fields-and-smooth-flows`).

(sec-vector-fields-examples)=
## Examples

:::{prf:example} Vector fields and their integral curves
:label: ex-vector-fields

1. On the manifold $\mathbb{R}$ the vector field with the constant value $1$ has the integral curves $t\mapsto p+t$ and is complete. Its restriction to the open submanifold $\mathbb{R}\setminus\{0\}$ is not complete, because for $p<0$ the maximal integral curve that starts at $p$ has the domain $(-\infty,-p)$.
1. On $\mathbb{R}$ let $X_x=x^2$. For $p\in\mathbb{R}$ the function $c(t)=\frac p{1-tp}$ satisfies $c'=c^2$ and $c(0)=p$. For $p>0$ the maximal integral curve that starts at $p$ is this function on $(-\infty,\frac1p)$, because it is not bounded near $\frac1p$. So $X$ is not complete.
1. Let $E$ be a complex vector space of finite dimension $n\ge1$ with an inner product, and let $S=\{x\in E:|x|=1\}$, a sphere of the odd dimension $2n-1$. The map $\theta(t,x)=\exp(it)x$ of $\mathbb{R}\times S$ to $S$ is smooth by {prf:ref}`prop-smooth-maps-sphere`, and it satisfies the conditions in {prf:ref}`prop-smooth-global-flows`. The vector field $X$ that belongs to it is
   complete, and the image of $X_x$ in $E$ is $ix$. So $X_x\ne0$ for all $x\in S$: every sphere of odd dimension has a vector field without zeros.
1. Let $E$ be a finite-dimensional real vector space. For a linear map $A\colon E\to E$ let $X^A$ be the vector field on $E$ with the value $Ax$ at $x$. The map $\theta(t,x)=\exp(tA)x$ is smooth, because $t\mapsto\exp(tA)$ is smooth, with the derivative $t\mapsto A\exp(tA)$ ({prf:ref}`thm-exponential-derivative`(1)). It satisfies the conditions in
   {prf:ref}`prop-smooth-global-flows`, and it belongs to $X^A$. For linear maps $A$ and $B$ the value of $[X^A,X^B]$ at $x$ is $BAx-ABx$ by {prf:ref}`prop-lie-bracket-vector-fields`(2). So $[X^A,X^B]=-X^{[A,B]}$ with $[A,B]=AB-BA$. For $E=\mathbb{R}^2$ and $A(x,y)=(-y,x)$ the integral curves are those in the introduction of this page.

:::

:::{prf:example} Integral curves on the line with two origins
:label: ex-integral-curves-line-two-origins

Let $M=(\mathbb{R}\setminus\{0\})\cup\{o_1,o_2\}$ be the line with two origins and $\varphi_i\colon U_i\to\mathbb{R}$, for $i=1,2$, its two charts ({prf:ref}`ex-smooth-manifolds`(3)). The transition maps between them are identities. So in both charts the constant component $1$ defines the same vector field on $M$, in the sense in which tangent vectors are defined for a space with a smooth atlas. The
maps $c_i=\varphi_i^{-1}\colon\mathbb{R}\to M$ are integral curves of it. We have $c_1(t)=t=c_2(t)$ for $t\ne0$, but $c_1(0)=o_1\ne o_2=c_2(0)$. So {prf:ref}`thm-maximal-integral-curves`(1) does not hold without the assumption that the space is a Hausdorff space.
:::

% history

In a work that was published from his papers in 1862, Jacobi shows for two differential
expressions $A(f)=\sum_iA_i\,\partial f/\partial x_i$ and
$B(f)=\sum_iB_i\,\partial f/\partial x_i$ that $A(B(f))-B(A(f))$ contains no second derivatives of
$f$ and is again an expression of this form (§23 of {cite}`Jacobi1862`). He derives from this the
identity $[[f,\varphi],\psi]+[[\varphi,\psi],f]+[[\psi,f],\varphi]=0$ for functions of variables
$q_i$ and $p_i$, where
$[R,S]=\sum_i\bigl(\frac{\partial R}{\partial q_i}\frac{\partial S}{\partial p_i}-\frac{\partial R}{\partial p_i}\frac{\partial S}{\partial q_i}\bigr)$
(§26, Theorem V of {cite}`Jacobi1862`). Lie and Engel regard expressions such as $A(f)$ as
infinitesimal transformations. In their book of 1888 they introduce a symbol for the bracket
$X(Yf)-Y(Xf)$ and verify the identity $[[X,Y],Z]+[[Y,Z],X]+[[Z,X],Y]=0$, which they call a special
case of the identity of Jacobi (§26 of {cite}`LieEngel1888`).

In 1890 Picard gave a proof by successive approximations of what he calls the fundamental theorem
on the existence of solutions: the equation $y'=f(x,y)$ has a solution near $x_0$ with a given
value at $x_0$, if $f$ is continuous and satisfies a Lipschitz condition in $y$ (Chapter V, no. 1,
pp. 197–200 of {cite}`Picard1890`). Lindelöf treated systems of equations in 1894 under the same
conditions. He proved that there is at most one solution with given initial values, and he derived
the existence from the method of Picard (nos. 1 and 2, pp. 118–122 of {cite}`Lindelof1894`).

The proof of the local existence with a contraction of a space of curves and the statement on
compact sets in {prf:ref}`thm-maximal-integral-curves`(4) are found in the textbook of Lang
(Chapter IV, §§1–2 of {cite}`Lang1999`), for manifolds that are modelled on Banach spaces. The
treatment of derivations, the Lie bracket, and related vector fields is that of Lee (Chapter 8 of
{cite}`Lee2013`), whose Chapter 9 contains the smoothness of the flow, which is not proved on this
page. The origins of the description of vector fields by derivations and of the notion of related
vector fields were not traced.

% formalisation-note

In Mathlib a vector field is a section of the tangent bundle whose smoothness is a separate hypothesis. The Lie bracket is `VectorField.mlieBracket` in `Mathlib/Geometry/Manifold/VectorField/LieBracket.lean` by Sébastien Gouëzel; it is defined by pulling back the bracket of a normed space along charts and not by derivations. Integral curves are in the folder
`Mathlib/Geometry/Manifold/IntegralCurve` by Winston Yin. Three results that were not found in Mathlib are formalised in Tau Ceti by the Tau Ceti contributors, in the folder `TauCeti/Geometry/Manifold`: the correspondence of vector fields and derivations in `VectorField/Derivation.lean`, the maximal integral curves in
`IntegralCurve/Maximal.lean`, and the complete vector fields in `Flow/Complete.lean`.
