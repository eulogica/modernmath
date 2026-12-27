(sec-frechet-derivative)=
# The derivative of maps between normed spaces

The derivative of a map between normed spaces at a point is the bounded linear map that best approximates the increments of the map near
the point. For maps from $\mathbb{R}^n$ to $\mathbb{R}^m$ it is given by the matrix of the partial derivatives. For example, on a real
inner product space the derivative of $f(x)=\|x\|^2$ at $x$ is the linear functional $h\mapsto2\langle x,h\rangle$. The rules for functions of one
variable extend to this setting, and the mean value theorem becomes an inequality.

This page contains the following statements.

* {prf:ref}`def-differentiability-normed-spaces`: differentiable, strictly differentiable, and continuously differentiable maps.
* {prf:ref}`prop-frechet-derivative-basic`: continuity, directional derivatives, and local extrema.
* {prf:ref}`prop-derivative-linear-bilinear`: linear maps, bilinear maps, pairs, and sums.
* {prf:ref}`thm-chain-rule-normed` and {prf:ref}`cor-product-rule`: the chain rule and the product rule.
* {prf:ref}`thm-mean-value-inequality-normed` and {prf:ref}`cor-zero-derivative`: the mean value inequality, Lipschitz maps, and maps
  with derivative zero.
* {prf:ref}`thm-continuous-derivatives`: strict differentiability of maps whose directional derivatives are given by bounded
  operators that depend continuously on the point.
* {prf:ref}`thm-partial-derivatives`: partial derivatives.
* {prf:ref}`def-higher-frechet-derivatives` and {prf:ref}`prop-ck-maps`: higher derivatives and maps of class $C^k$.
* {prf:ref}`thm-symmetric-second-derivative`: the second derivative is symmetric.
* {prf:ref}`ex-frechet-derivative`: examples and counterexamples.

Throughout, $X$, $Y$, and $Z$ are real normed spaces ({prf:ref}`def-normed-space`), $W\subseteq X$ is an open set, and $B(X,Y)$ is the
space of bounded linear maps with the operator norm ({prf:ref}`def-operator-norm`). A finite product of normed spaces has the norm
$\|(x_1,\dots,x_n)\|=\max_i\|x_i\|$. If one passes to equivalent norms, neither the differentiable maps nor their derivatives change. So by
{prf:ref}`thm-finite-dimensional-norms` it does not matter which norm is used on $\mathbb{R}^n$. For $x,y\in X$ the *segment*
$[x,y]$ is the set of the points $x+t(y-x)$ with $0\le t\le1$. For $f\colon W\to Y$, $x\in W$, and $u\in X$, the *directional derivative* of
$f$ at $x$ in the direction $u$ is the limit $f'(x;u)=\lim_{t\to0}\frac{f(x+tu)-f(x)}t$, if it exists, as in {prf:ref}`def-gateaux-derivative`.

:::{prf:definition} Differentiable maps between normed spaces
:label: def-differentiability-normed-spaces

Let $f\colon W\to Y$ be a map and $x\in W$.

1. The map $f$ is *differentiable* at $x$ if there is an operator $T\in B(X,Y)$ with the following property. For every $\varepsilon>0$ there is $\delta>0$ such that all $h\in X$ with
   $\|h\|<\delta$ and $x+h\in W$ satisfy

   $$
   \|f(x+h)-f(x)-Th\|\le\varepsilon\|h\|.
   $$

   There is at most one such $T$, because $Tu$ is the limit of $\frac{f(x+tu)-f(x)}t$ as $t\to0$, for every $u\in X$. The operator $T$ is the *derivative*, or
   *Fréchet derivative*, of $f$ at $x$, and it is denoted by $Df(x)$.
1. The map $f$ is *strictly differentiable* at $x$ with the derivative $T$ if for every $\varepsilon>0$ there is $\delta>0$ such that all $y,z\in W$ with
   $\|y-x\|<\delta$ and $\|z-x\|<\delta$ satisfy

   $$
   \|f(y)-f(z)-T(y-z)\|\le\varepsilon\|y-z\|.
   $$

   The case $z=x$ shows that $f$ is then differentiable at $x$, with $Df(x)=T$.
1. The map $f$ is *differentiable* if it is differentiable at every point of $W$. It is of *class $C^1$*, or *continuously differentiable*,
   if moreover the map $Df\colon W\to B(X,Y)$ is continuous.
:::

Item (1) is the Fréchet differentiability of {prf:ref}`def-frechet-derivative` for real scalars, and $Df(x)$ is the same operator there. A map between complex normed
spaces that is Fréchet differentiable at $x$ in the sense of that definition is also differentiable at $x$ as a map between real normed spaces, with the same derivative.

:::{prf:proposition} First properties of the derivative
:label: prop-frechet-derivative-basic

Let $f\colon W\to Y$ be a map and $x\in W$.

1. If $T\in B(X,Y)$ satisfies the condition in {prf:ref}`def-differentiability-normed-spaces`(1), then $f'(x;u)=Tu$ for all $u\in X$. If $X$ and $Y$ are
   Banach spaces and $f$ is differentiable at $x$, then $f$ is Gâteaux differentiable at $x$ with the same derivative.
1. If $f$ is differentiable at $x$ and $C>\|Df(x)\|$, then $\|f(y)-f(x)\|\le C\|y-x\|$ for all $y$ near $x$. So $f$ is continuous at $x$. If $f$ is strictly
   differentiable at $x$, then $f$ is $C$-Lipschitz on a neighbourhood of $x$.
1. Let $X=\mathbb{R}$. Then $f$ is differentiable at $x$ if and only if its restriction to an open interval in $W$ that contains $x$ has a derivative $f'(x)\in Y$ at $x$ as in {prf:ref}`def-derivative`. In this case
   $Df(x)t=t\,f'(x)$ for $t\in\mathbb{R}$.
1. If $Y=\mathbb{R}$, and $f$ is differentiable at $x$ and has a local extremum at $x$, then $Df(x)=0$.
:::

:::{prf:proof}
(1) Let $\varepsilon>0$, $u\in X$, and let $\delta$ be as in the definition. For $t\ne0$ with $|t|\,\|u\|<\delta$ and $x+tu\in W$, the choice $h=tu$ gives
$\bigl\|\frac{f(x+tu)-f(x)}t-Tu\bigr\|\le\varepsilon\|u\|$. So $f'(x;u)=Tu$. The second claim follows.

(2) Take $\varepsilon=C-\|Df(x)\|$ in the two definitions.

(3) The linear maps from $\mathbb{R}$ to $Y$ are the maps $t\mapsto tv$ with $v\in Y$, and they are bounded. For $h\in\mathbb{R}\setminus\{0\}$ the inequality
$\|f(x+h)-f(x)-hv\|\le\varepsilon|h|$ means that the distance of the difference quotient $\frac{f(x+h)-f(x)}h$ from $v$ is at most $\varepsilon$.

(4) Let $u\in X$. The function $t\mapsto f(x+tu)$, defined on an open interval around $0$, has a local extremum at $0$, and its derivative there is $Df(x)u$ by (1). So $Df(x)u=0$ by
{prf:ref}`prop-derivative-local-extremum`.
:::

:::{prf:proposition} Linear maps, bilinear maps, and pairs
:label: prop-derivative-linear-bilinear

1. A constant map has the derivative $0$ at every point. An operator $T\in B(X,Y)$ is strictly differentiable at every $x\in X$, with $DT(x)=T$.
1. Let $b\colon X\times Y\to Z$ be a bilinear map with $\|b(x,y)\|\le C\|x\|\,\|y\|$ for all $x\in X$ and $y\in Y$. Then $b$ is of class $C^1$ and strictly differentiable at every point, and

   $$
   Db(x,y)(h,k)=b(h,y)+b(x,k)\qquad\text{for }x,h\in X\text{ and }y,k\in Y.
   $$

1. Let $f_1\colon W\to Y$ and $f_2\colon W\to Z$ be maps. The map $f=(f_1,f_2)\colon W\to Y\times Z$ is differentiable, or strictly differentiable, at $x\in W$ if and only if $f_1$ and $f_2$ are. Then
   $Df(x)h=(Df_1(x)h,Df_2(x)h)$.
1. If $f,g\colon W\to Y$ are differentiable at $x\in W$ and $\lambda\in\mathbb{R}$, then so are $f+g$ and $\lambda f$, with $D(f+g)(x)=Df(x)+Dg(x)$ and
   $D(\lambda f)(x)=\lambda Df(x)$.
:::

:::{prf:proof}
(1) The left-hand sides of the inequalities in the definition are $0$.

(2) The map $L(x,y)\colon(h,k)\mapsto b(h,y)+b(x,k)$ is linear with $\|L(x,y)\|\le2C\|(x,y)\|$, and it depends linearly on $(x,y)$. So $L$ is a bounded linear map from $X\times Y$ to
$B(X\times Y,Z)$, and in particular it is continuous. For $(x',y')$ and $(x'',y'')$ in $X\times Y$ let $h=x'-x''$ and $k=y'-y''$. Then

$$
b(x',y')-b(x'',y'')-L(x,y)(h,k)=b(h,y'-y)+b(x''-x,k).
$$

If $(x',y')$ and $(x'',y'')$ have distance less than $\delta$ from $(x,y)$, the norm of this is at most $2C\delta\,\|(h,k)\|$. So $b$ is strictly differentiable at $(x,y)$
with the derivative $L(x,y)$.

(3) follows from the definition of the norm on $Y\times Z$, because $T\in B(X,Y\times Z)$ is a pair of operators in $B(X,Y)$ and $B(X,Z)$.

(4) follows from the triangle inequality.
:::

The bilinear maps in (2) are the bounded bilinear maps of {prf:ref}`def-bounded-multilinear-map`, by {prf:ref}`prop-bounded-multilinear-maps`. The derivatives of bounded
multilinear maps in any number of variables are given in {prf:ref}`thm-derivative-multilinear-map`.

:::{prf:theorem} Chain rule
:label: thm-chain-rule-normed

Let $V\subseteq Y$ be an open set, and let $f\colon W\to Y$ and $g\colon V\to Z$ be maps with $f(W)\subseteq V$. If $f$ is differentiable at $x\in W$ and $g$ is differentiable at $f(x)$, then
$g\circ f$ is differentiable at $x$, and

$$
D(g\circ f)(x)=Dg(f(x))\circ Df(x).
$$

If $f$ is strictly differentiable at $x$ and $g$ is strictly differentiable at $f(x)$, then $g\circ f$ is strictly differentiable at $x$. If $f$ and $g$ are of class
$C^1$, then so is $g\circ f$.
:::

:::{prf:proof}
Let $T=Df(x)$ and $S=Dg(f(x))$. For $y,z\in W$ we have

$$
g(f(y))-g(f(z))-ST(y-z)=e_1+Se_2,
$$

where $e_1=g(f(y))-g(f(z))-S(f(y)-f(z))$ and $e_2=f(y)-f(z)-T(y-z)$. Let $\varepsilon>0$. We first take $z=x$. If $y$ is near $x$, then $\|f(y)-f(x)\|\le(\|T\|+1)\|y-x\|$ by {prf:ref}`prop-frechet-derivative-basic`(2), and $f(y)$ is near $f(x)$. So $\|e_1\|\le\varepsilon(\|T\|+1)\|y-x\|$ and $\|Se_2\|\le\|S\|\varepsilon\|y-x\|$. This proves the first claim. If the maps are strictly
differentiable, the same estimates hold for all $y$ and $z$ near $x$, with $\|y-z\|$ in place of $\|y-x\|$.

The composition of operators is a bilinear map from $B(Y,Z)\times B(X,Y)$ to $B(X,Z)$ with $\|RQ\|\le\|R\|\,\|Q\|$ ({prf:ref}`prop-composition-bilinear`(1)). It is continuous by
{prf:ref}`prop-derivative-linear-bilinear`(2) and {prf:ref}`prop-frechet-derivative-basic`(2). So if $f$ and $g$ are of class $C^1$, then $x\mapsto Dg(f(x))\circ Df(x)$ is continuous.
:::

:::{prf:corollary} Product rule
:label: cor-product-rule

Let $Y_1$ and $Y_2$ be real normed spaces and $b\colon Y_1\times Y_2\to Z$ a bilinear map with $\|b(u,v)\|\le C\|u\|\,\|v\|$ for all $u$ and $v$. If $f\colon W\to Y_1$ and $g\colon W\to Y_2$ are differentiable at
$x\in W$, then $p\colon y\mapsto b(f(y),g(y))$ is differentiable at $x$, and

$$
Dp(x)h=b(Df(x)h,g(x))+b(f(x),Dg(x)h)\qquad\text{for }h\in X.
$$
:::

:::{prf:proof}
Apply {prf:ref}`thm-chain-rule-normed` to $b\circ(f,g)$, with the derivatives in {prf:ref}`prop-derivative-linear-bilinear`(2) and (3).
:::

:::{prf:theorem} Mean value inequality in normed spaces
:label: thm-mean-value-inequality-normed

Let $f\colon W\to Y$ be a map, and let $x,y\in W$ with $[x,y]\subseteq W$. Suppose that the directional derivative $f'(z;y-x)$ exists for all $z\in[x,y]$.

1. Let $v\in Y$ and $C\ge0$. If $\|f'(z;y-x)-v\|\le C$ for all $z\in[x,y]$, then $\|f(y)-f(x)-v\|\le C$.
1. If $Y=\mathbb{R}$, there is $z\in[x,y]$ with $f(y)-f(x)=f'(z;y-x)$.
1. Let $f$ be differentiable at every point of $[x,y]$, let $T\in B(X,Y)$, and let $C\ge0$. If $\|Df(z)-T\|\le C$ for all $z\in[x,y]$, then
   $\|f(y)-f(x)-T(y-x)\|\le C\|y-x\|$. In particular $\|f(y)-f(x)\|\le C\|y-x\|$ if $\|Df(z)\|\le C$ for all $z\in[x,y]$.
:::

:::{prf:proof}
The function $\varphi(t)=f(x+t(y-x))$ on $[0,1]$ has at $t$ the derivative $f'(x+t(y-x);y-x)$. So it is continuous by {prf:ref}`prop-differentiable-continuous`(2). Now (1) is
{prf:ref}`thm-mean-value-inequality`(2), and (2) is {prf:ref}`thm-mean-value`(1), for $\varphi$ on $[0,1]$. In (3) we have $f'(z;y-x)=Df(z)(y-x)$ by
{prf:ref}`prop-frechet-derivative-basic`(1), and (1) with $v=T(y-x)$ and the bound $C\|y-x\|$ gives the claim.
:::

:::{prf:corollary} Lipschitz maps and maps with derivative zero
:label: cor-zero-derivative

Let $f\colon W\to Y$ be differentiable.

1. If $W$ is convex and $\|Df(z)\|\le C$ for all $z\in W$, then $f$ is $C$-Lipschitz.
1. If $W$ is connected and $Df(z)=0$ for all $z\in W$, then $f$ is constant.
:::

:::{prf:proof}
(1) is {prf:ref}`thm-mean-value-inequality-normed`(3).

(2) Let $x_0\in W$ and $A=\{x\in W:f(x)=f(x_0)\}$. By (1) with $C=0$ the map $f$ is constant on every open ball that is contained in $W$. So $A$ and $W\setminus A$ are open. Since $W$ is connected and $x_0\in A$, we have
$A=W$.
:::

:::{prf:theorem} Continuous derivatives and strict differentiability
:label: thm-continuous-derivatives

Let $f\colon W\to Y$ be a map and $x\in W$.

1. Suppose that for all $z$ in a neighbourhood of $x$ there is $T(z)\in B(X,Y)$ with $f'(z;u)=T(z)u$ for all $u\in X$, and that $z\mapsto T(z)$ is continuous at $x$. Then $f$ is strictly
   differentiable at $x$, with $Df(x)=T(x)$.
1. Let $f$ be differentiable at all points of a neighbourhood of $x$. Then $f$ is strictly differentiable at $x$ if and only if $Df$ is continuous at $x$. In particular, maps of
   class $C^1$ are strictly differentiable at every point.
1. If $X$ and $Y$ are Banach spaces, the maps of class $C^1$ are the same as in {prf:ref}`def-gateaux-derivative`.
:::

:::{prf:proof}
(1) Let $\varepsilon>0$. There is an open ball $B\subseteq W$ with the centre $x$ such that $T(z)$ is defined and $\|T(z)-T(x)\|\le\varepsilon$ for all $z\in B$. Let $y,z\in B$. The segment $[z,y]$ is contained in $B$, and
$\|f'(w;y-z)-T(x)(y-z)\|\le\varepsilon\|y-z\|$ for $w\in[z,y]$. So
$\|f(y)-f(z)-T(x)(y-z)\|\le\varepsilon\|y-z\|$ by {prf:ref}`thm-mean-value-inequality-normed`(1).

(2) If $Df$ is continuous at $x$, the claim follows from (1) with $T(z)=Df(z)$. Conversely, let $f$ be strictly differentiable at $x$, let $\varepsilon>0$, and let $\delta$ be as in
{prf:ref}`def-differentiability-normed-spaces`(2), so small that $f$ is differentiable at all points of the open ball $B$ with the centre $x$ and the radius $\delta$. For $z\in B$, $u\in X$, and small $t\ne0$ we have
$\bigl\|\frac{f(z+tu)-f(z)}t-Df(x)u\bigr\|\le\varepsilon\|u\|$. As $t$ tends to $0$, this gives $\|Df(z)u-Df(x)u\|\le\varepsilon\|u\|$. Hence $\|Df(z)-Df(x)\|\le\varepsilon$.

(3) If $f$ is of class $C^1$ in the sense of {prf:ref}`def-differentiability-normed-spaces`, then it is so in the sense of {prf:ref}`def-gateaux-derivative` by {prf:ref}`prop-frechet-derivative-basic`(1). The
converse follows from (1).
:::

:::{prf:theorem} Partial derivatives
:label: thm-partial-derivatives

Let $X=X_1\times\dots\times X_n$ be a product of normed spaces and $f\colon W\to Y$ a map. For $z\in W$ let $f_{z,i}$ be the map that takes $t\in X_i$ to the value of $f$ at the point $z$ with $z_i$ replaced by $t$, if this point belongs to $W$.
The *partial derivative* $D_if(z)\in B(X_i,Y)$ is the derivative of $f_{z,i}$ at $z_i$, if it exists. Let $x\in W$.

1. If $f$ is differentiable at $x$, then all partial derivatives $D_if(x)$ exist, and $Df(x)h=\sum_{i=1}^nD_if(x)h_i$ for $h=(h_1,\dots,h_n)\in X$.
1. If $D_1f,\dots,D_nf$ exist at all points of a neighbourhood of $x$ and are continuous at $x$, then $f$ is strictly differentiable at $x$.
1. The map $f$ is of class $C^1$ if and only if $D_1f,\dots,D_nf$ exist at all points of $W$ and are continuous maps on $W$.
:::

:::{prf:proof}
Let $\iota_i\colon X_i\to X$ be the inclusion of the $i$-th factor and $\pi_i\colon X\to X_i$ the projection.

(1) The map $f_{x,i}$ is the composition of $f$ with $t\mapsto x+\iota_i(t-x_i)$, whose derivative is $\iota_i$. So $D_if(x)=Df(x)\circ\iota_i$ by {prf:ref}`thm-chain-rule-normed`. The
formula follows because $h=\sum_i\iota_i(h_i)$.

(2) Let $\varepsilon>0$. There is $\delta>0$ such that the ball $B(x,\delta)$ is contained in $W$ and $D_if(z)$ exists with $\|D_if(z)-D_if(x)\|\le\varepsilon$ for all $i$ and $z\in B(x,\delta)$. Let $y,z\in B(x,\delta)$, and
let $z^{(i)}=(y_1,\dots,y_i,z_{i+1},\dots,z_n)$ for $0\le i\le n$. These points belong to $B(x,\delta)$ because of the choice of the norm, and $z^{(i)}$ and $z^{(i-1)}$ differ only in the $i$-th coordinate. By
{prf:ref}`thm-mean-value-inequality-normed`(3) for the map $f_{w,i}$ with $w=z^{(i)}$,

$$
\|f(z^{(i)})-f(z^{(i-1)})-D_if(x)(y_i-z_i)\|\le\varepsilon\|y_i-z_i\|.
$$

The sum over $i$ gives $\|f(y)-f(z)-T(y-z)\|\le n\varepsilon\|y-z\|$ for the operator $T=\sum_iD_if(x)\circ\pi_i$.

(3) If $f$ is of class $C^1$, then $D_if(z)=Df(z)\circ\iota_i$ depends continuously on $z$. Conversely, if the partial derivatives exist and are continuous on $W$, then $f$ is differentiable by (2), and
$Df(z)=\sum_iD_if(z)\circ\pi_i$ depends continuously on $z$.
:::

For $X=\mathbb{R}^n$ the operator $D_if(x)$ is given by the vector $\partial_if(x)=D_if(x)1\in Y$, the partial derivative in the usual sense, and $Df(x)h=\sum_ih_i\,\partial_if(x)$. If moreover
$Y=\mathbb{R}^m$ and $f=(f_1,\dots,f_m)$, then $Df(x)$ is given by the *Jacobian matrix* $(\partial_jf_i(x))_{i,j}$ with $m$ rows and $n$ columns.

:::{prf:definition} Higher derivatives, class $C^k$
:label: def-higher-frechet-derivatives

A map $f\colon W\to Y$ is of *class $C^0$* if it is continuous. For $k\ge1$ it is of *class $C^k$* if it is differentiable and $Df\colon W\to B(X,Y)$ is of class $C^{k-1}$. It is of
*class $C^\infty$* if it is of class $C^k$ for all $k$.

The map $f$ is *twice differentiable* at $x\in W$ if it is differentiable at all points of a neighbourhood of $x$ and $Df$ is differentiable at $x$. Then the *second derivative* of $f$ at $x$ is the bilinear map

$$
D^2f(x)\colon X\times X\to Y,\qquad D^2f(x)(h,k)=\bigl(D(Df)(x)h\bigr)k.
$$

It satisfies $\|D^2f(x)(h,k)\|\le\|D(Df)(x)\|\,\|h\|\,\|k\|$.
:::

For $k=1$ this is the class $C^1$ of {prf:ref}`def-differentiability-normed-spaces`. If $W$ is an open interval of $\mathbb{R}$, the classes $C^k$ are those of
{prf:ref}`def-higher-derivatives`, because $v\mapsto(t\mapsto tv)$ is an isometric isomorphism of $Y$ onto $B(\mathbb{R},Y)$ that takes $f'(x)$ to $Df(x)$. With the identifications in
{prf:ref}`thm-multilinear-currying`, the map $f$ is of class $C^k$ if and only if the derivative $D^kf$ of {prf:ref}`def-frechet-derivative` is defined on $W$ and continuous; for $k=2$ it is
the second derivative above, and the maps of class $C^\infty$ are the maps that are called smooth there.

:::{prf:proposition} Operations on maps of class $C^k$
:label: prop-ck-maps

Let $0\le k\le\infty$.

1. Every map of class $C^{k+1}$ is of class $C^k$.
1. Constant maps, operators in $B(X,Y)$, and bilinear maps as in {prf:ref}`prop-derivative-linear-bilinear`(2) are of class $C^\infty$.
1. Let $f\colon W\to Y$ be of class $C^k$ and $T\in B(Y,Z)$. Then $T\circ f$ is of class $C^k$. A map $(f_1,f_2)\colon W\to Y\times Z$ is of class $C^k$ if and only if $f_1$ and $f_2$ are.
1. Let $V\subseteq Y$ be open, and let $f\colon W\to Y$ and $g\colon V\to Z$ be of class $C^k$ with $f(W)\subseteq V$. Then $g\circ f$ is of class $C^k$.
:::

:::{prf:proof}
It suffices to consider finite $k$, and we use induction on $k$, for all spaces and maps at the same time.

(1) Differentiable maps are continuous ({prf:ref}`prop-frechet-derivative-basic`(2)); this is the case $k=0$. If $f$ is of class $C^{k+2}$, then $Df$ is of class $C^{k+1}$, and so of class $C^k$ by the inductive
hypothesis. Hence $f$ is of class $C^{k+1}$.

(2) We use {prf:ref}`prop-derivative-linear-bilinear`. The derivative of a constant map is the constant map $0$, so constant maps are of class $C^k$ for all $k$. The derivative of an operator is a constant map, and the
derivative of a bilinear map $b$ is an operator in $B(X\times Y,B(X\times Y,Z))$.

(3) For $k=0$ this is clear. By {prf:ref}`thm-chain-rule-normed`, $D(T\circ f)(x)=T\circ Df(x)$, and $R\mapsto T\circ R$ is an operator from $B(X,Y)$ to $B(X,Z)$. So if $f$ is of class $C^{k+1}$, the inductive
hypothesis shows that $D(T\circ f)$ is of class $C^k$. If $f_1$ and $f_2$ are of class $C^{k+1}$, then $D(f_1,f_2)$ is the composition of $(Df_1,Df_2)$, which is of class $C^k$ by the
inductive hypothesis, with the operator from $B(X,Y)\times B(X,Z)$ to $B(X,Y\times Z)$ that takes $(R_1,R_2)$ to $h\mapsto(R_1h,R_2h)$. So $(f_1,f_2)$ is of class $C^{k+1}$. The converse follows by composition with the projections.

(4) For $k=0$ this is clear. Let $f$ and $g$ be of class $C^{k+1}$. By {prf:ref}`thm-chain-rule-normed`, $D(g\circ f)$ is the composition of $((Dg)\circ f,Df)$ with the bilinear map $(R,Q)\mapsto RQ$, which is bounded ({prf:ref}`prop-composition-bilinear`(1)). By (1) and the
inductive hypothesis $(Dg)\circ f$ is of class $C^k$, so the pair is of class $C^k$ by (3). The bilinear map is of class $C^k$ by (2), and the inductive hypothesis shows that $D(g\circ f)$ is of class $C^k$.
:::

:::{prf:theorem} Symmetry of the second derivative
:label: thm-symmetric-second-derivative

1. (Young's theorem) Let $W\subseteq\mathbb{R}^2$ be open, $x\in W$, and let $f\colon W\to Y$ be a map whose partial derivatives $\partial_1f$ and $\partial_2f$ exist at all points of a neighbourhood of $x$. If the maps $\partial_1f$ and $\partial_2f$ are
   differentiable at $x$, then $\partial_1\partial_2f(x)=\partial_2\partial_1f(x)$.
1. If $f\colon W\to Y$ is twice differentiable at $x\in W$, then $D^2f(x)(h,k)=D^2f(x)(k,h)$ for all $h,k\in X$.
:::

:::{prf:proof}
(1) For small $t>0$ let

$$
\Delta(t)=f(x_1+t,x_2+t)-f(x_1+t,x_2)-f(x_1,x_2+t)+f(x_1,x_2).
$$

Let $g=\partial_2f$ and $\varepsilon>0$. Since $g$ is differentiable at $x$, we have for $v\in\mathbb{R}^2$ near $0$

$$
g(x+v)=g(x)+v_1\,\partial_1g(x)+v_2\,\partial_2g(x)+\rho(v),\qquad\|\rho(v)\|\le\varepsilon\max(|v_1|,|v_2|).
$$

The function $\varphi(s)=f(x_1+t,x_2+s)-f(x_1,x_2+s)$ on $[0,t]$ has the derivative

$$
\varphi'(s)=g(x_1+t,x_2+s)-g(x_1,x_2+s)=t\,\partial_1g(x)+\rho(t,s)-\rho(0,s),
$$

so $\|\varphi'(s)-t\,\partial_1g(x)\|\le2\varepsilon t$. Since $\Delta(t)=\varphi(t)-\varphi(0)$, {prf:ref}`thm-mean-value-inequality`(2) gives $\|\Delta(t)-t^2\,\partial_1g(x)\|\le2\varepsilon t^2$ for all small $t>0$. Hence
$\Delta(t)/t^2$ tends to $\partial_1\partial_2f(x)$ as $t$ tends to $0$. The expression $\Delta(t)$ does not change when the two coordinates are exchanged. So $\Delta(t)/t^2$ also tends to
$\partial_2\partial_1f(x)$.

(2) The map $F(s,t)=f(x+sh+tk)$ is defined near $0$ in $\mathbb{R}^2$. By {prf:ref}`thm-chain-rule-normed` it has the partial derivatives

$$
\partial_1F(s,t)=Df(x+sh+tk)h,\qquad\partial_2F(s,t)=Df(x+sh+tk)k.
$$

They are compositions of $(s,t)\mapsto x+sh+tk$, the map $Df$, and an operator $R\mapsto Rh$ or $R\mapsto Rk$ from $B(X,Y)$ to $Y$. So they are differentiable at $0$, and the chain rule gives
$\partial_1\partial_2F(0)=(D(Df)(x)h)k=D^2f(x)(h,k)$ and $\partial_2\partial_1F(0)=D^2f(x)(k,h)$. By (1) the two are equal.
:::

:::{prf:example}
:label: ex-frechet-derivative

1. Let $H$ be a real inner product space ({prf:ref}`def-hilbert-space`). By {prf:ref}`cor-product-rule` and the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`) the function $f(x)=\langle x,x\rangle=\|x\|^2$ on $H$ has the derivative $Df(x)h=2\langle x,h\rangle$. Its second derivative is $D^2f(x)(h,k)=2\langle h,k\rangle$.
1. Let $f(x,y)=\frac{x^2y}{x^2+y^2}$ for $(x,y)\ne(0,0)$ and $f(0,0)=0$. Since $f(tu)=tf(u)$ for $t\in\mathbb{R}$ and $u\in\mathbb{R}^2$, all directional derivatives at $0$ exist, and $f'(0;u)=f(u)$. This is not linear in
   $u$, so $f$ is not differentiable at $0$.
1. Let $f(x,y)=1$ if $x\ne0$ and $y=x^2$, and $f(x,y)=0$ otherwise. Every line through $0$ meets the parabola in at most one point other than $0$. So $f$ is Gâteaux differentiable at $0$ with the derivative $0$, but it is not continuous at
   $0$, and so it is not differentiable there.
1. The function $f(t)=t^2\sin\frac1t$ with $f(0)=0$ is differentiable on $\mathbb{R}$, and its derivative is not continuous at $0$ ({prf:ref}`ex-derivatives`(2)). By {prf:ref}`thm-continuous-derivatives`(2) it is not strictly
   differentiable at $0$.
1. Let $f(x,y)=xy\,\frac{x^2-y^2}{x^2+y^2}$ for $(x,y)\ne(0,0)$ and $f(0,0)=0$. Then $\partial_1f(0,y)=-y$ and $\partial_2f(x,0)=x$ for all $x,y\in\mathbb{R}$. So $\partial_2\partial_1f(0,0)=-1$ and $\partial_1\partial_2f(0,0)=1$.
   By {prf:ref}`thm-symmetric-second-derivative`(1) the partial derivatives of $f$ are not both differentiable at $0$.
:::

% history

In his tract of 1910 on the differential calculus W. H. Young gave a central place to the definition of the differential of a function of several variables, as a linear function
that approximates the increment up to a small multiple of the distance (Article 17 of {cite}`Young1910`). He proved there that the mixed second derivatives are equal at a point if both first
partial derivatives have a differential at that point (Article 19 of {cite}`Young1910`).

Fréchet extended the notion to maps between spaces of functions and other general spaces. In a memoir of 1925 he defined the differential for maps between normed
spaces, and proved that it is unique, that a differentiable map is continuous, and that compositions have the expected differential (pp. 308–311 of {cite}`Frechet1925`). He mentions there that he had already used such a
differential for functionals in 1911 (p. 296 of {cite}`Frechet1925`).

The page follows the lecture notes of Freed (Lectures 5–8, 11, and 13 of {cite}`Freed2019`) and the book of Benyamini and Lindenstrauss (Section 4.1 of {cite}`BenyaminiLindenstrauss2000`), where the relation between the derivatives of
Gâteaux and Fréchet is discussed. Freed proves the symmetry of the second derivative directly for normed spaces; here it is reduced to Young's theorem.
Rudin treats the case of maps between the spaces $\mathbb{R}^n$ (Chapter 9 of {cite}`Rudin1976`).

The book of Andrews and Hopper also contains a proof that a Gâteaux derivative that is continuous at a point is a derivative there (Proposition A.3 of {cite}`AndrewsHopper2011`). Arora, Browne, and Daners show that the
derivative of a differentiable map between Banach spaces is continuous at a point $x$ if and only if the increments can be written as $f(z)-f(y)=\Phi(y,z)(z-y)$ with operators $\Phi(y,z)$ that tend to $\Phi(y,y)$ as $z$ tends to $y$, for every $y$, and that depend continuously on $(y,z)$ at $(x,x)$
(Theorem 4.1 of {cite}`AroraBrowneDaners2021`). For Banach spaces this contains one direction of {prf:ref}`thm-continuous-derivatives`(2): a map whose derivative is continuous at $x$ is strictly differentiable at $x$.

% formalisation-note

In Mathlib the derivative is defined in the folder `Mathlib/Analysis/Calculus/FDeriv`, for maps between topological vector spaces over a nontrivially normed field, by Jeremy Avigad, Sébastien Gouëzel, and Yury Kudryashov. The
function `fderiv` has the value $0$ at points at which the map is not differentiable. The predicate `HasStrictFDerivAt` is the strict differentiability of this page. The mean value inequality is in the
file `MeanValue.lean` by Sébastien Gouëzel and Yury Kudryashov, the symmetry of the second derivative in `FDeriv/Symmetric.lean` by Sébastien Gouëzel, and the theorem on partial derivatives, for products of two spaces, in
`FDeriv/Partial.lean` by A. Tucker. The classes $C^k$ are defined there by Taylor series, in the folder `ContDiff`, and the predicate `ContDiff` is shown to be equivalent to the inductive condition of
{prf:ref}`def-higher-frechet-derivatives`.

Two parts of this page were not found in Mathlib, but they are in Tau Ceti, in the folder `TauCeti/Analysis/Calculus`, by the Tau Ceti contributors. That the derivative of a differentiable map is continuous at every point at which the map is strictly differentiable ({prf:ref}`thm-continuous-derivatives`(2)) is in
`ContDiff/Differentiable.lean`, and {prf:ref}`thm-partial-derivatives`(3) for maps on $\mathbb{R}^n$ is in `FDeriv/PartialDerivatives.lean`.
