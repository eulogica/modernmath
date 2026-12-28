(sec-tangent-bundle-smooth-manifold)=
# The tangent bundle of a smooth manifold

A tangent vector of a smooth manifold at a point is given in every chart at this point by a vector
of $\mathbb{R}^n$, and the vectors that belong to two charts correspond to each other under the
derivative of the transition map. The tangent vectors at a point form a vector space, the tangent
space, and the derivative of a smooth map between manifolds is a linear map between tangent
spaces. For example, the velocity of a smooth curve in the manifold is a tangent vector, and it is
given in a chart by the derivative of the curve in this chart. The tangent vectors of the sphere
$\{x\in\mathbb{R}^{n+1}:|x|=1\}$ at $x$ correspond to the vectors that are orthogonal to $x$. This
page defines tangent spaces and derivatives, and it makes the set of all tangent vectors a smooth
manifold and a vector bundle.

This page contains the following statements.

* {prf:ref}`def-tangent-space-manifold`: tangent vectors and tangent spaces.
* {prf:ref}`prop-tangent-space-coordinates`: coordinates of tangent vectors, and the linear map defined by a smooth map.
* {prf:ref}`def-derivative-smooth-map`: the derivative of a smooth map.
* {prf:ref}`thm-chain-rule-manifolds`: the chain rule.
* {prf:ref}`prop-tangent-space-identifications`: tangent spaces of open submanifolds, vector spaces, and products.
* {prf:ref}`prop-velocity-curves`: tangent vectors as velocities of curves.
* {prf:ref}`def-germ-derivation-manifold`: germs of smooth functions and their derivations.
* {prf:ref}`lem-hadamard`: Hadamard's lemma.
* {prf:ref}`thm-tangent-vectors-derivations`: tangent vectors are the derivations of the germs of smooth functions.
* {prf:ref}`thm-inverse-function-manifolds`: the inverse function theorem for manifolds.
* {prf:ref}`cor-dimension-invariance-smooth`: diffeomorphic manifolds have the same dimension.
* {prf:ref}`prop-derivative-zero-manifolds`: maps with derivative zero.
* {prf:ref}`thm-tangent-bundle-manifold`: the tangent bundle as a smooth manifold and as a vector bundle.
* {prf:ref}`prop-tangent-map-smooth`: the tangent map of a smooth map.
* {prf:ref}`prop-tangent-bundle-sphere`: the tangent bundles of spheres.

Smooth manifolds and smooth maps are those of [](#sec-smooth-manifolds) and [](#sec-smooth-maps-diffeomorphisms). The derivative of a map $F$ between open subsets of finite-dimensional real vector spaces at a point $x$ is denoted by $DF(x)$. All statements about tangent vectors at a point are local. The Hausdorff property and the
countable base are used only in {prf:ref}`thm-tangent-bundle-manifold`, to prove that the tangent bundle again has these properties.

(sec-tangent-spaces-derivatives)=
## Tangent spaces and derivatives

:::{prf:definition} Tangent vector, tangent space
:label: def-tangent-space-manifold

Let $M$ be a smooth manifold of dimension $n$ and $p\in M$. A *tangent vector* of $M$ at $p$ is a family $v=(v_\varphi)$ of vectors $v_\varphi\in\mathbb{R}^n$, one for every chart $\varphi$ of $M$ at $p$, such that

$$
v_\psi=D(\psi\circ\varphi^{-1})(\varphi(p))\,v_\varphi\qquad\text{for all charts }\varphi\text{ and }\psi\text{ of }M\text{ at }p.
$$

The vector $v_\varphi$ is the *coordinate vector* of $v$ in the chart $\varphi$. Since derivatives are linear maps, sums and multiples of tangent vectors, formed in every chart, are tangent vectors. So the set $T_pM$ of all tangent vectors of $M$ at $p$ is a real vector space, the *tangent space* of $M$ at $p$.
:::

:::{prf:proposition} Coordinates of tangent vectors
:label: prop-tangent-space-coordinates

Let $M$ and $N$ be smooth manifolds of the dimensions $m$ and $n$, let $p\in M$, and let $f\colon M\to N$ be a smooth map.

1. For every chart $\varphi$ of $M$ at $p$ the map $T_pM\to\mathbb{R}^m$, $v\mapsto v_\varphi$, is a linear bijection. So $\dim T_pM=m$.
1. Let $\varphi=(x_1,\dots,x_m)$ and $\psi=(y_1,\dots,y_m)$ be charts of $M$ at $p$. Let $\frac\partial{\partial x_i}\big|_p\in T_pM$ be the tangent vector whose coordinate vector in $\varphi$ is the unit vector $e_i$ of $\mathbb{R}^m$. These vectors form a basis of $T_pM$, and

   $$
   \frac\partial{\partial x_i}\Big|_p=\sum_{j=1}^m\partial_i(y_j\circ\varphi^{-1})(\varphi(p))\,\frac\partial{\partial y_j}\Big|_p.
   $$

1. There is exactly one linear map $L\colon T_pM\to T_{f(p)}N$ such that

   $$
   (Lv)_\psi=D(\psi\circ f\circ\varphi^{-1})(\varphi(p))\,v_\varphi
   $$

   for all $v\in T_pM$, all charts $\varphi$ of $M$ at $p$, and all charts $\psi$ of $N$ at $f(p)$.

:::

:::{prf:proof}
(1) The map is linear and injective, because $v_\varphi$ determines $v_\psi$ for every chart $\psi$ at $p$. Let $u\in\mathbb{R}^m$. For a chart $\psi$ at $p$ let $v_\psi=D(\psi\circ\varphi^{-1})(\varphi(p))u$. If $\psi$ and $\chi$ are charts at $p$, then $\chi\circ\varphi^{-1}=(\chi\circ\psi^{-1})\circ(\psi\circ\varphi^{-1})$ near $\varphi(p)$, and the chain rule ({prf:ref}`thm-chain-rule-normed`) gives
$v_\chi=D(\chi\circ\psi^{-1})(\psi(p))v_\psi$. So $v=(v_\psi)$ is a tangent vector with $v_\varphi=u$.

(2) By (1) the vectors form a basis. The coordinate vector of $\frac\partial{\partial x_i}\big|_p$ in the chart $\psi$ is $D(\psi\circ\varphi^{-1})(\varphi(p))e_i$, and its components are the partial derivatives in the formula ({prf:ref}`thm-partial-derivatives`(1)).

(3) By {prf:ref}`prop-smooth-map-charts`(1) the maps $\psi\circ f\circ\varphi^{-1}$ are smooth on open sets. Choose charts $\varphi$ at $p$ and $\psi$ at $f(p)$. By (1) there is exactly one linear map $L$ with the required equation for these two charts. Let $\varphi'$ and $\psi'$ be other charts at $p$ and $f(p)$. Near $\varphi'(p)$ we have

$$
\psi'\circ f\circ\varphi'^{-1}=(\psi'\circ\psi^{-1})\circ(\psi\circ f\circ\varphi^{-1})\circ(\varphi\circ\varphi'^{-1}).
$$

We apply the derivative of the left-hand side at $\varphi'(p)$ to $v_{\varphi'}$. By the chain rule and {prf:ref}`def-tangent-space-manifold` the three factors on the right-hand side give successively $v_\varphi$, then $(Lv)_\psi$, and then $(Lv)_{\psi'}$. So the equation holds for $\varphi'$ and $\psi'$ as well.
:::

:::{prf:definition} Derivative of a smooth map
:label: def-derivative-smooth-map

Let $f\colon M\to N$ be a smooth map between smooth manifolds and $p\in M$. The *derivative*, or *differential*, of $f$ at $p$ is the linear map $df_p\colon T_pM\to T_{f(p)}N$ of {prf:ref}`prop-tangent-space-coordinates`(3). So

$$
(df_pv)_\psi=D(\psi\circ f\circ\varphi^{-1})(\varphi(p))\,v_\varphi
$$

for $v\in T_pM$ and charts $\varphi$ of $M$ at $p$ and $\psi$ of $N$ at $f(p)$.
:::

The matrix of $df_p$ with respect to the bases in {prf:ref}`prop-tangent-space-coordinates`(2) is the Jacobian matrix of the coordinate expression $\psi\circ f\circ\varphi^{-1}$ at $\varphi(p)$.

:::{prf:theorem} Chain rule for manifolds
:label: thm-chain-rule-manifolds

Let $f\colon M\to N$ and $g\colon N\to P$ be smooth maps between smooth manifolds, and let $p\in M$.

1. We have $d(g\circ f)_p=dg_{f(p)}\circ df_p$.
1. The derivative of the identity of $M$ at $p$ is the identity of $T_pM$. If $f$ is constant near $p$, then $df_p=0$. If two smooth maps agree on a neighbourhood of $p$, they have the same derivative at $p$.
1. If $f$ is a diffeomorphism, then $df_p$ is bijective, and its inverse is $d(f^{-1})_{f(p)}$.

:::

:::{prf:proof}
(1) The map $g\circ f$ is smooth by {prf:ref}`prop-smooth-maps-operations`(1). Let $\varphi$, $\psi$, and $\chi$ be charts at $p$, $f(p)$, and $g(f(p))$. Near $\varphi(p)$ we have $\chi\circ g\circ f\circ\varphi^{-1}=(\chi\circ g\circ\psi^{-1})\circ(\psi\circ f\circ\varphi^{-1})$, and the claim follows from {prf:ref}`thm-chain-rule-normed`.

(2) The coordinate expression of the identity in a chart $\varphi$ and the same chart $\varphi$ is the identity, and the coordinate expressions of a map that is constant near $p$ are constant near $\varphi(p)$. The last claim holds because the derivative of a map at a point depends only on its values near this point.

(3) By (1) and (2) we have $d(f^{-1})_{f(p)}\circ df_p=\mathrm{id}$ and $df_p\circ d(f^{-1})_{f(p)}=\mathrm{id}$.
:::

:::{prf:proposition} Tangent spaces of open subsets and products
:label: prop-tangent-space-identifications

1. Let $W$ be an open submanifold of a smooth manifold $M$, let $\iota\colon W\to M$ be the inclusion, and let $p\in W$. Then $d\iota_p\colon T_pW\to T_pM$ is bijective. We identify $T_pW$ with $T_pM$ by this map. If $f\colon M\to N$ is smooth, then $d(f|_W)_p=df_p$.
1. Let $W$ be an open subset of a finite-dimensional real vector space $E$ and $a\in W$. For $u\in E$ there is exactly one tangent vector $u_a\in T_aW$ whose coordinate vector is $Tu$ in the chart $T|_W$, for every linear bijection $T\colon E\to\mathbb{R}^n$. The map $E\to T_aW$, $u\mapsto u_a$, is a linear bijection, by which we identify $T_aW$ with $E$. If $f$ is a smooth map of $W$ to a
   finite-dimensional real vector space, then $df_a=Df(a)$ with these identifications. If $\varphi$ is a chart of a smooth manifold at $p$, then $d\varphi_p(v)=v_\varphi$ for all tangent vectors $v$ at $p$.
1. Let $M$ and $N$ be smooth manifolds with the projections $\pi_1$ and $\pi_2$ of $M\times N$, and let $(p,q)\in M\times N$. The map $T_{(p,q)}(M\times N)\to T_pM\times T_qN$, $v\mapsto(d(\pi_1)_{(p,q)}v,d(\pi_2)_{(p,q)}v)$, is a linear bijection, by which we identify the two spaces. If $f\colon M\times N\to P$ is smooth, then

   $$
   df_{(p,q)}(v,w)=d(f(\cdot,q))_pv+d(f(p,\cdot))_qw\qquad\text{for }v\in T_pM\text{ and }w\in T_qN.
   $$
:::

:::{prf:proof}
(1) A chart $\varphi$ of $W$ at $p$ is also a chart of $M$ at $p$, and in these charts $\iota$ has the coordinate expression $\mathrm{id}$. So $(d\iota_pv)_\varphi=v_\varphi$, and $d\iota_p$ is bijective by {prf:ref}`prop-tangent-space-coordinates`(1). By the chain rule $d(f|_W)_p=d(f\circ\iota)_p=df_p\circ d\iota_p$.

(2) Let $T$ and $T'$ be linear bijections $E\to\mathbb{R}^n$. The transition map from $T|_W$ to $T'|_W$ is a restriction of the linear map $T'\circ T^{-1}$, and this is its derivative at every point. So the tangent vector with the coordinate vector $Tu$ in the chart $T|_W$ has the coordinate vector $T'u$ in the chart $T'|_W$. This defines $u_a$, and the map $u\mapsto u_a$ is a linear bijection by
{prf:ref}`prop-tangent-space-coordinates`(1). Let $S$ be a linear bijection of the target space of $f$ onto $\mathbb{R}^k$. By {prf:ref}`thm-chain-rule-normed` the coordinate vector of $df_a(u_a)$ in the chart $S$ is $D(S\circ f\circ T^{-1})(Ta)Tu=S(Df(a)u)$. So $df_a(u_a)$ is the vector $Df(a)u$. The coordinate expression of a chart $\varphi$, as a smooth map to $\mathbb{R}^n$, in the
charts $\varphi$ and $\mathrm{id}$ is the identity, and hence $d\varphi_p(v)=v_\varphi$.

(3) Let $i(x)=(x,q)$ and $j(y)=(p,y)$. The maps $i\colon M\to M\times N$ and $j\colon N\to M\times N$ are smooth, $\pi_1\circ i$ and $\pi_2\circ j$ are identities, and $\pi_1\circ j$ and $\pi_2\circ i$ are constant. By the chain rule the given map takes $di_pv+dj_qw$ to $(v,w)$. So it is surjective, and since the dimensions are equal by
{prf:ref}`prop-tangent-space-coordinates`(1), it is bijective, and its inverse is $(v,w)\mapsto di_pv+dj_qw$. The formula follows from the chain rule for $f\circ i$ and $f\circ j$.
:::

:::{prf:proposition} Velocities of curves
:label: prop-velocity-curves

Let $M$ be a smooth manifold, $J\subseteq\mathbb{R}$ an open interval, and $c\colon J\to M$ a smooth map. The *velocity* of $c$ at $t\in J$ is the tangent vector $c'(t)=dc_t(1)\in T_{c(t)}M$.

1. If $\varphi$ is a chart of $M$ at $c(t)$, then $c'(t)_\varphi=(\varphi\circ c)'(t)$. If $f\colon M\to N$ is a smooth map, then $(f\circ c)'(t)=df_{c(t)}(c'(t))$.
1. For every $p\in M$ and $v\in T_pM$ there are $\varepsilon>0$ and a smooth map $c\colon(-\varepsilon,\varepsilon)\to M$ with $c(0)=p$ and $c'(0)=v$. So $df_p(v)=(f\circ c)'(0)$ for every smooth map $f$ on $M$.
1. Let $c$ and $\tilde c$ be smooth maps of open intervals that contain $0$ to $M$, with $c(0)=\tilde c(0)=p$. We have $c'(0)=\tilde c'(0)$ if and only if $(h\circ c)'(0)=(h\circ\tilde c)'(0)$ for every smooth function $h$ on an open neighbourhood of $p$.

:::

:::{prf:proof}
(1) The first formula is the formula for $dc_t$ in the charts $\mathrm{id}$ of $J$ and $\varphi$, because $D(\varphi\circ c)(t)1=(\varphi\circ c)'(t)$ ({prf:ref}`prop-frechet-derivative-basic`(3)). The second one is the chain rule.

(2) Let $\varphi$ be a chart at $p$. For small $\varepsilon>0$ the map $c(t)=\varphi^{-1}(\varphi(p)+tv_\varphi)$ is defined on $(-\varepsilon,\varepsilon)$. It is smooth, and $c'(0)_\varphi=v_\varphi$ by (1).

(3) If the velocities are equal, the equation follows from (1), applied to the restrictions of $c$ and $\tilde c$ to an interval on which $h\circ c$ and $h\circ\tilde c$ are defined. Conversely let $\varphi=(x_1,\dots,x_n)$ be a chart at $p$. By (1) the components of $c'(0)_\varphi$ are the numbers $(x_i\circ c)'(0)$. So the condition for the functions $h=x_i$ implies
$c'(0)_\varphi=\tilde c'(0)_\varphi$.
:::

(sec-tangent-vectors-as-derivations)=
## Tangent vectors as derivations

:::{prf:definition} Germs of smooth functions, derivations
:label: def-germ-derivation-manifold

Let $M$ be a smooth manifold and $p\in M$. We consider smooth functions that are defined on open neighbourhoods of $p$, and call two of them equivalent if they agree on some neighbourhood of $p$. The equivalence classes are the *germs* of smooth functions at $p$. With the operations that are induced by the addition and the multiplication of functions on common domains, they form a commutative
algebra $C^\infty_p(M)$ over $\mathbb{R}$. A germ has a value at $p$. We denote a germ and a function that represents it by the same letter.

A *derivation* of $C^\infty_p(M)$ is a linear map $D\colon C^\infty_p(M)\to\mathbb{R}$ with

$$
D(fg)=f(p)\,D(g)+g(p)\,D(f)\qquad\text{for all }f,g\in C^\infty_p(M).
$$
:::

:::{prf:lemma} Hadamard's lemma
:label: lem-hadamard

Let $W\subseteq\mathbb{R}^n$ be a convex open set, $a\in W$, and let $f\colon W\to\mathbb{R}$ be a smooth function. There are smooth functions $g_1,\dots,g_n$ on $W$ with $g_i(a)=\partial_if(a)$ for all $i$ and

$$
f(x)=f(a)+\sum_{i=1}^n(x_i-a_i)\,g_i(x)\qquad\text{for all }x\in W.
$$
:::

:::{prf:proof}
For $x\in W$ and $t\in[0,1]$ let $x_t=a+t(x-a)$, a point of $W$. We define $g_i(x)=\int_0^1\partial_if(x_t)\,dt$. By the chain rule $\frac d{dt}f(x_t)=\sum_i(x_i-a_i)\,\partial_if(x_t)$. The integral of this function over $[0,1]$ is $f(x)-f(a)$ by the fundamental theorem of calculus, and this is the required equation. Also $g_i(a)=\partial_if(a)$. It remains to show that the functions $g_i$ are
smooth.

Let $k\ge0$ be an integer, $F$ a smooth function on $W$, and $G(x)=\int_0^1t^kF(x_t)\,dt$. We claim that $G$ is of class $C^1$ and

$$
\partial_jG(x)=\int_0^1t^{k+1}\,\partial_jF(x_t)\,dt.
$$

Since the right-hand side is of the same form as $G$, with the smooth function $\partial_jF$ in the place of $F$, the claim and induction show that $G$ has continuous partial derivatives of all orders. So $G$ is smooth, and for $k=0$ and $F=\partial_if$ we obtain that $g_i$ is smooth.

Let $B\subseteq W$ be a closed ball with a centre $x$. The set $K=\{y_t:y\in B,\ t\in[0,1]\}$ is compact, because it is the image of the compact set $B\times[0,1]$ under a continuous map. A continuous function $H$ on $W$ is uniformly continuous on $K$ ({prf:ref}`thm-heine-cantor`(1)), and $|y_t-x_t|\le|y-x|$. So $H(y_t)$ tends to $H(x_t)$ uniformly in $t$ as $y$ tends to $x$. In particular the
functions $x\mapsto\int_0^1t^kH(x_t)\,dt$ are continuous. We apply this to $H=\partial_jF$. Let $h\in\mathbb{R}^n$ be small and $y=x+h$. The function $s\mapsto F((x+sh)_t)$ on $[0,1]$ has the derivative $t\,DF((x+sh)_t)h$, so by {prf:ref}`thm-mean-value-inequality-normed`(1)

$$
|F(y_t)-F(x_t)-t\,DF(x_t)h|\le|h|\sup_{0\le s\le1}\|DF((x+sh)_t)-DF(x_t)\|.
$$

The supremum tends to $0$ uniformly in $t$ as $h$ tends to $0$. We multiply by $t^k$ and integrate over $[0,1]$. So $G$ is differentiable at $x$, and its derivative takes $h$ to $\int_0^1t^{k+1}DF(x_t)h\,dt$. The partial derivatives of $G$ are the functions in the claim, and these are continuous. So $G$ is of class $C^1$ by {prf:ref}`thm-partial-derivatives`(3).
:::

:::{prf:theorem} Tangent vectors as derivations
:label: thm-tangent-vectors-derivations

Let $M$ be a smooth manifold of dimension $n$ and $p\in M$. For $v\in T_pM$ and a germ $f\in C^\infty_p(M)$ let $D_v(f)=df_p(v)\in\mathbb{R}$.

1. The map $D_v$ is a derivation of $C^\infty_p(M)$. If $\varphi=(x_1,\dots,x_n)$ is a chart at $p$ and $v_\varphi=(v_1,\dots,v_n)$, then

   $$
   D_v(f)=\sum_{i=1}^nv_i\,\partial_i(f\circ\varphi^{-1})(\varphi(p)),
   $$

   and in particular $v_i=D_v(x_i)$.
1. The map $v\mapsto D_v$ is a linear bijection of $T_pM$ onto the vector space of all derivations of $C^\infty_p(M)$.
1. If $f\colon M\to N$ is a smooth map and $v\in T_pM$, then the derivation that belongs to $df_p(v)$ is $h\mapsto D_v(h\circ f)$.

:::

:::{prf:proof}
(1) The number $df_p(v)$ depends only on the germ of $f$ ({prf:ref}`thm-chain-rule-manifolds`(2)). By {prf:ref}`def-derivative-smooth-map`, with the identity as the chart of $\mathbb{R}$, it is $D(f\circ\varphi^{-1})(\varphi(p))v_\varphi$. This is the formula by {prf:ref}`thm-partial-derivatives`(1). It shows that $D_v$ is linear, and that it is a derivation, by the product rule
({prf:ref}`cor-product-rule`). For $f=x_i$ the function $f\circ\varphi^{-1}$ is the $i$-th coordinate function of $\mathbb{R}^n$, and the formula gives $D_v(x_i)=v_i$.

(2) The map is linear, and it is injective because $v_i=D_v(x_i)$. Let $D$ be a derivation. Then $D(1)=D(1\cdot1)=2D(1)$, so $D(1)=0$, and $D$ vanishes on all constant functions. Let $\varphi=(x_1,\dots,x_n)$ be a chart at $p$ with $\varphi(p)=0$ whose image is a ball $B$ ({prf:ref}`prop-maximal-smooth-atlas`(4)), and let $v\in T_pM$ be the vector with the coordinates $v_i=D(x_i)$. A
germ at $p$ is represented by a function $f$ on the domain of $\varphi$, if this domain is chosen small enough; and the numbers $D(x_i)$ do not change if $\varphi$ is replaced by its restriction to $\varphi^{-1}(B')$ for a smaller ball $B'$ with the centre $0$. By {prf:ref}`lem-hadamard` there are smooth functions $g_i$ on $B$ with $f=f(p)+\sum_ix_i\,(g_i\circ\varphi)$ and
$g_i(0)=\partial_i(f\circ\varphi^{-1})(0)$. Since $x_i(p)=0$, we obtain

$$
D(f)=\sum_{i=1}^n\bigl(x_i(p)\,D(g_i\circ\varphi)+g_i(0)\,D(x_i)\bigr)=\sum_{i=1}^nv_i\,\partial_i(f\circ\varphi^{-1})(0)=D_v(f).
$$

(3) By the chain rule $dh_{f(p)}(df_p(v))=d(h\circ f)_p(v)$.
:::

By this theorem tangent vectors may be regarded as derivations, and they are often defined in this way. The vector $\frac\partial{\partial x_i}\big|_p$ is then the derivation that takes $f$ to the partial derivative $\partial_i(f\circ\varphi^{-1})(\varphi(p))$, which explains the notation.

(sec-inverse-function-manifolds)=
## The inverse function theorem

:::{prf:theorem} Inverse function theorem for manifolds
:label: thm-inverse-function-manifolds

Let $f\colon M\to N$ be a smooth map between smooth manifolds.

1. Let $p\in M$ be a point for which $df_p\colon T_pM\to T_{f(p)}N$ is bijective. Then $p$ has an open neighbourhood $U$ such that $f(U)$ is open in $N$ and $f|_U\colon U\to f(U)$ is a diffeomorphism.
1. The map $f$ is a local diffeomorphism if and only if $df_p$ is bijective for every $p\in M$. If moreover $f$ is injective, then $f$ is a diffeomorphism of $M$ onto the open submanifold $f(M)$ of $N$.

:::

:::{prf:proof}
(1) Let $\varphi\colon U_0\to\varphi(U_0)$ and $\psi\colon V\to\psi(V)$ be charts at $p$ and $f(p)$ with $f(U_0)\subseteq V$, and let $F=\psi\circ f\circ\varphi^{-1}\colon\varphi(U_0)\to\psi(V)$. By {prf:ref}`prop-tangent-space-coordinates`(1) the linear map $DF(\varphi(p))$ is bijective, because $df_p$ is. By {prf:ref}`thm-inverse-function`(2) there is an open neighbourhood
$O\subseteq\varphi(U_0)$ of $\varphi(p)$ such that $F(O)$ is open and $F|_O\colon O\to F(O)$ is a bijection with a smooth inverse. Let $U=\varphi^{-1}(O)$. Then $f(U)=\psi^{-1}(F(O))$ is open, and $f|_U=\psi^{-1}\circ F|_O\circ\varphi|_U$ is a composite of diffeomorphisms ({prf:ref}`prop-diffeomorphisms-charts`).

(2) If $f$ is a local diffeomorphism, then $df_p$ is bijective by {prf:ref}`thm-chain-rule-manifolds`(3) and {prf:ref}`prop-tangent-space-identifications`(1). The converse follows from (1), and the last claim is {prf:ref}`prop-local-diffeomorphisms`(2).
:::

:::{prf:corollary} Invariance of the dimension
:label: cor-dimension-invariance-smooth

Let $M$ and $N$ be smooth manifolds and $M\ne\varnothing$. If there is a local diffeomorphism $M\to N$, in particular if $M$ and $N$ are diffeomorphic, then $\dim M=\dim N$.
:::

:::{prf:proof}
Let $f\colon M\to N$ be a local diffeomorphism and $p\in M$. By {prf:ref}`thm-inverse-function-manifolds`(2) the spaces $T_pM$ and $T_{f(p)}N$ are isomorphic, and by {prf:ref}`prop-tangent-space-coordinates`(1) their dimensions are $\dim M$ and $\dim N$.
:::

:::{prf:proposition} Maps with derivative zero
:label: prop-derivative-zero-manifolds

For a smooth map $f\colon M\to N$ between smooth manifolds the following conditions are equivalent.

- (a) $df_p=0$ for every $p\in M$.
- (b) $f$ is locally constant.
- (c) $f$ is constant on every connected component of $M$.

:::

:::{prf:proof}
Let (a) hold and $p\in M$. Let $\psi\colon V\to\psi(V)$ be a chart of $N$ at $f(p)$ and $\varphi$ a chart of $M$ at $p$ whose domain $U$ satisfies $f(U)\subseteq V$ and whose image is a ball ({prf:ref}`prop-maximal-smooth-atlas`(4)). The derivative of $\psi\circ f\circ\varphi^{-1}$ is $0$ at every point of the ball by {prf:ref}`prop-tangent-space-coordinates`(1), so this map is constant by
{prf:ref}`cor-zero-derivative`(2). Hence $f$ is constant on $U$. If (b) holds, then $df_p=0$ for all $p$ by {prf:ref}`thm-chain-rule-manifolds`(2). The conditions (b) and (c) are equivalent by {prf:ref}`prop-locally-constant-connected`(2), because $M$ is locally connected ({prf:ref}`prop-smooth-manifold-topology`(1) and {prf:ref}`thm-locally-path-connected-components`(1)).
:::

(sec-tangent-bundle-structure)=
## The tangent bundle

:::{prf:theorem} Tangent bundle
:label: thm-tangent-bundle-manifold

Let $M$ be a smooth manifold of dimension $n$. Let $TM$ be the set of all pairs $(p,v)$ with $p\in M$ and $v\in T_pM$, and let $\pi\colon TM\to M$ be the map $(p,v)\mapsto p$. For a chart $\varphi\colon U\to\varphi(U)$ of $M$ let

$$
T\varphi\colon\pi^{-1}(U)\to\varphi(U)\times\mathbb{R}^n\subseteq\mathbb{R}^{2n},\qquad T\varphi(p,v)=(\varphi(p),v_\varphi).
$$

1. There is exactly one structure of a smooth manifold of dimension $2n$ on the set $TM$ for which all maps $T\varphi$ are charts. The manifold $TM$ is the *tangent bundle* of $M$.
1. The map $\pi$ is smooth, and it is a real vector bundle of rank $n$ over $M$ with the atlas that consists of the linear local trivialisations $h_\varphi\colon\pi^{-1}(U)\to U\times\mathbb{R}^n$, $(p,v)\mapsto(p,v_\varphi)$, for the charts $\varphi\colon U\to\varphi(U)$ of $M$.
1. The zero section $M\to TM$, $p\mapsto(p,0)$, and the map $\mathbb{R}\times TM\to TM$, $(t,(p,v))\mapsto(p,tv)$, are smooth. If $W$ is an open submanifold of $M$, then $TW$ is the open submanifold $\pi^{-1}(W)$ of $TM$, with the identification of {prf:ref}`prop-tangent-space-identifications`(1).

:::

:::{prf:proof}
(1) By {prf:ref}`prop-tangent-space-coordinates`(1) the map $T\varphi$ is a bijection onto the open set $\varphi(U)\times\mathbb{R}^n$. Let $\psi\colon V\to\psi(V)$ be another chart. The set $T\varphi(\pi^{-1}(U)\cap\pi^{-1}(V))=\varphi(U\cap V)\times\mathbb{R}^n$ is open, and with $\tau=\psi\circ\varphi^{-1}$ we have

$$
T\psi\circ(T\varphi)^{-1}\colon(x,u)\mapsto(\tau(x),D\tau(x)u).
$$

The map $D\tau$ is smooth, because $\tau$ is smooth, and $(A,u)\mapsto Au$ is bilinear. So $T\psi\circ(T\varphi)^{-1}$ is smooth by {prf:ref}`prop-ck-maps`. We apply {prf:ref}`thm-smooth-structure-from-charts`. Countably many domains of charts of $M$ cover $M$ ({prf:ref}`prop-smooth-manifold-topology`(2)), so countably many of the sets $\pi^{-1}(U)$ cover $TM$. Let $(p,v)$ and $(q,w)$ be
different points of $TM$. If $p=q$, they belong to $\pi^{-1}(U)$ for every chart at $p$. If $p\ne q$, there are charts at $p$ and $q$ with disjoint domains $U$ and $V$, because $M$ is a Hausdorff space ({prf:ref}`prop-maximal-smooth-atlas`(4)), and then $\pi^{-1}(U)$ and $\pi^{-1}(V)$ are disjoint. So the maps $T\varphi$ define a smooth manifold. The topology is unique by
{prf:ref}`thm-smooth-structure-from-charts`(1), and the smooth structure by {prf:ref}`prop-maximal-smooth-atlas`(1).

(2) In the charts $T\varphi$ and $\varphi$ the map $\pi$ is $(x,u)\mapsto x$. It is continuous, because the sets $\pi^{-1}(U)$ are open, and so it is smooth by {prf:ref}`prop-smooth-map-charts`(2). For two charts $\varphi$ and $\psi$ we have $v_\psi=g(p)v_\varphi$ with $g(p)=D(\psi\circ\varphi^{-1})(\varphi(p))$, and $g$ is a continuous map from $U\cap V$ to the space of the linear maps of $\mathbb{R}^n$. By
{prf:ref}`thm-vector-bundle-from-trivialisations` there is exactly one topology on $TM$ for which $\pi$ is a vector bundle with the atlas of the maps $h_\varphi$. For this topology the sets $\pi^{-1}(U)$ are open, and the maps $T\varphi=(\varphi\times\mathrm{id})\circ h_\varphi$ are homeomorphisms onto open subsets of $\mathbb{R}^{2n}$. So it is the topology in (1), by the uniqueness in
{prf:ref}`thm-smooth-structure-from-charts`(1).

(3) In the charts $\varphi$ and $T\varphi$ the two maps are $x\mapsto(x,0)$ and $(t,x,u)\mapsto(x,tu)$. They are continuous, because they map $U$ to $\pi^{-1}(U)$ and $\mathbb{R}\times\pi^{-1}(U)$ to $\pi^{-1}(U)$, and they are smooth by {prf:ref}`prop-smooth-map-charts`(2). For the charts $\varphi$ of $M$ with a domain contained in $W$ the maps $T\varphi$ are charts of $TW$ and of $\pi^{-1}(W)$. So the two
smooth structures on this set are the same.
:::

:::{prf:proposition} Tangent map
:label: prop-tangent-map-smooth

Let $M$ and $N$ be smooth manifolds.

1. Let $f\colon M\to N$ be a smooth map. The *tangent map* $Tf\colon TM\to TN$, $(p,v)\mapsto(f(p),df_pv)$, is smooth. We have $T(g\circ f)=Tg\circ Tf$ for every smooth map $g$ on $N$, and $T(\mathrm{id}_M)=\mathrm{id}_{TM}$. If $f$ is a diffeomorphism, so is $Tf$.
1. Let $W$ be an open subset of a finite-dimensional real vector space $E$. The map $W\times E\to TW$, $(a,u)\mapsto(a,u_a)$, with the vectors $u_a$ of {prf:ref}`prop-tangent-space-identifications`(2), is a diffeomorphism.
1. The map $(T\pi_1,T\pi_2)\colon T(M\times N)\to TM\times TN$ is a diffeomorphism, where $\pi_1$ and $\pi_2$ are the projections of $M\times N$.

:::

:::{prf:proof}
(1) Let $\varphi\colon U\to\varphi(U)$ and $\psi\colon V\to\psi(V)$ be charts of $M$ and $N$ with $f(U)\subseteq V$, and let $F=\psi\circ f\circ\varphi^{-1}$. Then $Tf$ maps $\pi^{-1}(U)$ to $\pi^{-1}(V)$, and in the charts $T\varphi$ and $T\psi$ it is the map $(x,u)\mapsto(F(x),DF(x)u)$. This is smooth by {prf:ref}`prop-ck-maps`. Such charts $\varphi$ exist at every point of $M$. The other claims follow from
{prf:ref}`thm-chain-rule-manifolds`.

(2) Let $T\colon E\to\mathbb{R}^n$ be a linear bijection. In the charts $T|_W\times T$ of $W\times E$ and $T(T|_W)$ of $TW$ the map is the identity of $T(W)\times\mathbb{R}^n$.

(3) The map is smooth by (1) and {prf:ref}`prop-smooth-maps-operations`(4), and it is bijective by {prf:ref}`prop-tangent-space-identifications`(3). Let $\varphi$ and $\psi$ be charts of $M$ and $N$. In the charts $T(\varphi\times\psi)$ and $T\varphi\times T\psi$ the map is $(x,y,u,w)\mapsto(x,u,y,w)$. So its inverse is smooth.
:::

The tangent map of a continuously differentiable map is continuous ({prf:ref}`lem-continuity-of-the-tangent-map`).

:::{prf:proposition} Tangent bundles of spheres
:label: prop-tangent-bundle-sphere

Let $E$ be a real inner product space of dimension $n+1$ with $n\ge0$, let $S=\{x\in E:|x|=1\}$, and let $\iota\colon S\to E$ be the inclusion.

1. For $x\in S$ the map $d\iota_x\colon T_xS\to E$ is injective, and its image is the space $x^\perp$ of all vectors that are orthogonal to $x$.
1. Let $n\ge1$ and $E=\mathbb{R}^{n+1}$, so that $S=S^n$. The map $(x,v)\mapsto(x,d\iota_xv)$ is an isomorphism of the vector bundle $TS\to S$ of {prf:ref}`thm-tangent-bundle-manifold` onto the vector bundle $\{(x,u)\in S^n\times\mathbb{R}^{n+1}:\langle x,u\rangle=0\}\to S^n$ of {prf:ref}`ex-vector-bundles`(2).
1. Let $S^1=\{z\in\mathbb{C}:|z|=1\}$, and for $z\in S^1$ let $X(z)\in T_zS^1$ be the vector with $d\iota_zX(z)=iz$. The map $S^1\times\mathbb{R}\to TS^1$, $(z,t)\mapsto(z,tX(z))$, is a diffeomorphism.

:::

:::{prf:proof}
(1) The function $q(x)=|x|^2$ on $E$ has the derivative $Dq(x)u=2\langle x,u\rangle$, and $q\circ\iota$ is constant. So $0=d(q\circ\iota)_xv=2\langle x,d\iota_xv\rangle$ for $v\in T_xS$, and the image of $d\iota_x$ is contained in $x^\perp$. Let $w=-x$. The stereographic projection $\sigma_w$ is the composite of $\iota$ with the smooth map $y\mapsto(1-\langle y,w\rangle)^{-1}(y-\langle y,w\rangle w)$ on an
open subset of $E$. Up to a linear bijection $w^\perp\to\mathbb{R}^n$ it is a chart of $S$, so $d(\sigma_w)_x$ is injective. By the chain rule $d\iota_x$ is injective. Since $\dim T_xS=n=\dim x^\perp$, its image is $x^\perp$.

(2) By {prf:ref}`prop-tangent-map-smooth`(1) and (2) the map $TS\to S\times E$, $(x,v)\mapsto(x,d\iota_xv)$, is continuous. By (1) it is linear and bijective from every fibre $T_xS$ onto the fibre $x^\perp$ of the other bundle. So it is a homomorphism of vector bundles by {prf:ref}`prop-vector-bundle-homomorphisms`(2), and an isomorphism by {prf:ref}`thm-vector-bundle-isomorphism`(2).

(3) The map $a\colon\mathbb{R}\times S^1\to S^1$, $a(s,z)=\exp(is)z$, is smooth by {prf:ref}`prop-smooth-maps-sphere`(1), and $X(z)$ is the velocity of $s\mapsto a(s,z)$ at $0$, because the derivative of $s\mapsto\exp(is)z$ at $0$ is $iz$ ({prf:ref}`prop-velocity-curves`(1)). So $(z,tX(z))$ is the value of the tangent map $Ta$ at the point $((0,t),(z,0))$ of $T\mathbb{R}\times TS^1$. Hence the
given map is smooth, by {prf:ref}`thm-tangent-bundle-manifold`(3) and {prf:ref}`prop-tangent-map-smooth`. By (1) it is bijective, and its inverse is $(z,v)\mapsto(z,\langle iz,d\iota_zv\rangle)$, which is smooth as well.
:::

% history

In 1935 Stiefel studied how many linearly independent continuous fields of directions there are on
a closed differentiable manifold. He calls a manifold of dimension $n$ parallelisable if there are
$n$ such fields, and he names the circle as a trivial example (Introduction, nos. 5 and 6, and §4,
no. 1 of {cite}`Stiefel1935`); compare {prf:ref}`prop-tangent-bundle-sphere`(3). In his address of
1937 Whitney speaks of the tangent vectors at a point of a differentiable manifold of dimension
$n$, which form a vector space of dimension $n$, the tangent space, and of the spheres of the unit
vectors at all points, which together form his tangent sphere-space (§1, pp. 785–786 of
{cite}`Whitney1937`).

Lee describes several equivalent definitions of the tangent space, among them the one by
derivations of the algebra of smooth functions, which he prefers, the one by derivations of germs,
the one by velocities of curves, and the one of this page, by vectors that are given in all charts
and correspond under the derivatives of the transition maps. He calls the last one the oldest (pp.
71–73 of {cite}`Lee2013`). Lang defines tangent vectors of manifolds that are modelled on Banach
spaces in the same way, as classes of triples that consist of a chart, a point, and a vector
(Chapter II, §2 of {cite}`Lang1999`). The proofs of this page follow Lee in the main lines. The
function that is constructed in {prf:ref}`lem-hadamard` is the remainder of order $0$ in the form
that Lee gives to Taylor's theorem (Theorem C.15 of {cite}`Lee2013`). The origins of this lemma,
which is named after Hadamard, and of the description of tangent vectors by derivations were not
traced.

% formalisation-note

In Mathlib the tangent space of a manifold at a point is the normed space on which the manifold is modelled, that is, it consists of the coordinate vectors in the preferred chart at this point. The derivative of a map is called `mfderiv`, and it is $0$ by convention if the map is not differentiable. It is treated in the folder `Mathlib/Geometry/Manifold/MFDeriv` by Sébastien Gouëzel and Floris van Doorn, and the
tangent bundle in `VectorBundle/Tangent.lean` by Floris van Doorn and Heather Macbeth. The inverse function theorem for manifolds, the identification of tangent vectors with derivations, and the statement on maps with derivative zero were not found in Mathlib. They are formalised in Tau Ceti by the Tau Ceti contributors, in the files `LocalDiffeomorph/Basic.lean`,
`DerivationBundle.lean`, and `MFDeriv/Constancy.lean` of the folder `TauCeti/Geometry/Manifold`. Hadamard's lemma is in `TauCeti/Analysis/Calculus/Hadamard/Basic.lean`.
