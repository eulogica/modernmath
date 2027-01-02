(sec-connections-on-vector-bundles)=
# Connections on vector bundles

A connection on a vector bundle is a rule for the derivative of a section in the direction of a tangent vector. With a connection one can move the vectors of one fibre along a curve to
another fibre, and the curvature of the connection measures how the result depends on the curve. For example, the derivative of a field of tangent vectors along a curve on the unit sphere in
$\mathbb{R}^3$ need not be tangent to the sphere, and its orthogonal projection to the tangent plane gives a connection on the tangent bundle. Move a tangent vector along the circle of latitude with
the angular distance $\tau$ from the north pole in such a way that the projection of its derivative is zero. After one turn the vector has been rotated by the angle $2\pi(1-\cos\tau)$, which is the area of
the part of the sphere north of the circle ({prf:ref}`ex-parallel-transport-on-the-sphere`).

Levi-Civita connections on open subsets of $\mathbb{R}^n$ are defined on [](#sec-riemannian-metrics-open-sets). This page treats connections on all smooth vector bundles. It proves that parallel transport
exists, that the curvature is zero if and only if there are local parallel frames, and that the Levi-Civita connection of a submanifold of $\mathbb{R}^N$ is the projection of the derivative.

This page contains the following statements.

* {prf:ref}`def-connection-on-a-vector-bundle`: connections, covariant derivatives, and parallel sections.
* {prf:ref}`prop-local-form-of-a-connection`: the connection matrix in a frame, and Christoffel symbols.
* {prf:ref}`thm-existence-of-connections`: existence, and the difference of two connections.
* {prf:ref}`prop-induced-connections`: connections on sums, bundles of linear maps, tensor products, and pullbacks.
* {prf:ref}`thm-covariant-derivative-along-a-curve`: the covariant derivative along a curve.
* {prf:ref}`thm-parallel-transport`: parallel transport.
* {prf:ref}`def-curvature-of-a-connection`: curvature and flat connections.
* {prf:ref}`prop-curvature-is-a-two-form`: the curvature matrix, pullbacks, and bundles of linear maps.
* {prf:ref}`prop-second-bianchi-identity`: the second Bianchi identity.
* {prf:ref}`thm-flat-connections`: flat connections have local parallel frames, and their parallel transport depends only on the homotopy class of the curve.
* {prf:ref}`def-connection-compatible-with-a-metric`: connections that are compatible with a metric.
* {prf:ref}`prop-metric-connections`: skew-Hermitian connection matrices, isometric parallel transport, and projections to subbundles.
* {prf:ref}`def-torsion-of-a-connection`: torsion.
* {prf:ref}`prop-rules-for-the-torsion`: the structure equation for the torsion, and the first Bianchi identity.
* {prf:ref}`thm-levi-civita-connection-of-a-submanifold`: the Levi-Civita connection of a Riemannian manifold and of its submanifolds.
* {prf:ref}`ex-parallel-transport-on-the-sphere`: the sphere.
* {prf:ref}`ex-flat-connections-on-the-circle`: the circle, the Möbius bundle, and line bundles over the plane.

On this page $M$ is a smooth manifold ({prf:ref}`def-smooth-manifold`) and $E\to M$ is a smooth vector bundle of rank $r$ over $\mathbb{K}$ ({prf:ref}`def-smooth-vector-bundle`), with
$\mathbb{K}=\mathbb{R}$ or $\mathbb{K}=\mathbb{C}$. The fibre over $p\in M$ is $E_p$, and $\Gamma(E)$ is the set of the smooth sections. The derivative of a smooth function $f=f_1+if_2\colon M\to\mathbb{C}$ with real
$f_1$ and $f_2$ in the direction of a vector field $X$ is $Xf=Xf_1+iXf_2$.

For $k\ge1$ let $\Omega^k(M,E)$ be the set of the smooth sections of $\operatorname{Alt}^k(TM,E)$, where $E$ is regarded as a real vector bundle. Its elements are the *$k$-forms with values in $E$*. For
$E=M\times\mathbb{K}$ we write $\Omega^k(M,\mathbb{K})$. The exterior derivative and the exterior product of forms with values in $\mathbb{C}$ are defined by their real and imaginary parts. By
$\operatorname{End}E$ we mean the bundle $\mathcal{L}(E,E)$ of the endomorphisms of the fibres of $E$, which are linear over $\mathbb{K}$.

(sec-connections-and-connection-matrices)=
## Connections

:::{prf:definition} Connection on a vector bundle
:label: def-connection-on-a-vector-bundle

A *connection* on $E$ is a map $\nabla\colon\mathfrak{X}(M)\times\Gamma(E)\to\Gamma(E)$, $(X,s)\mapsto\nabla_Xs$, that is additive in $X$ and in $s$ and satisfies

$$
\nabla_{fX}s=f\,\nabla_Xs,\qquad\nabla_X(gs)=(Xg)\,s+g\,\nabla_Xs
$$

for all $X\in\mathfrak{X}(M)$, $s\in\Gamma(E)$, $f\in C^\infty(M)$, and $g\in C^\infty(M,\mathbb{K})$. The section $\nabla_Xs$ is the *covariant derivative* of $s$ in the direction of $X$. The section $s$ is *parallel* if $\nabla_Xs=0$ for all
$X\in\mathfrak{X}(M)$.
:::

The second rule with constant functions $g$ shows that $s\mapsto\nabla_Xs$ is linear over $\mathbb{K}$. The smooth sections of the product bundle $M\times\mathbb{K}^r$ are the smooth maps $s\colon M\to\mathbb{K}^r$, and the derivative of
the components $(X,s)\mapsto Xs$ is a connection, the *product connection*. Its parallel sections are the locally constant maps. For an open subset $M$ of $\mathbb{R}^n$ and the tangent bundle $E=TM$ the definition
above is the one of {prf:ref}`def-levi-civita-connection`.

:::{prf:proposition} Local form of a connection
:label: prop-local-form-of-a-connection

Let $\nabla$ be a connection on $E$.

1. Let $p\in M$ and $v\in T_pM$, and let $s$ be a smooth section of $E$ over an open neighbourhood of $p$. There is exactly one vector $\nabla_vs\in E_p$ with the following property. If $X\in\mathfrak{X}(M)$ has the value $v$ at $p$, and if $\tilde s\in\Gamma(E)$ is equal to
   $s$ on a neighbourhood of $p$, then $(\nabla_X\tilde s)(p)=\nabla_vs$. For every open set $W\subseteq M$ there is exactly one connection on the restriction of $E$ to $W$, again denoted by $\nabla$, such that $(\nabla_X\tilde s)|_W=\nabla_{X|_W}(\tilde s|_W)$ for all
   $X\in\mathfrak{X}(M)$ and $\tilde s\in\Gamma(E)$. It is given by $(\nabla_Ys)(p)=\nabla_{Y(p)}s$.
1. Let $e=(e_1,\dots,e_r)$ be a smooth frame of $E$ over an open set $U$. There is exactly one matrix $A=(A_{ij})$ of forms $A_{ij}\in\Omega^1(U,\mathbb{K})$ with $\nabla_Xe_j=\sum_iA_{ij}(X)e_i$ for all $X\in\mathfrak{X}(U)$. For smooth functions
   $s_1,\dots,s_r\colon U\to\mathbb{K}$ we have

   $$
   \nabla_X\Bigl(\sum_{j=1}^rs_je_j\Bigr)=\sum_{i=1}^r\Bigl(Xs_i+\sum_{j=1}^rA_{ij}(X)s_j\Bigr)e_i .
   $$

   Conversely, for every matrix $A$ of forms in $\Omega^1(U,\mathbb{K})$ this formula defines a connection on the restriction of $E$ to $U$. The matrix $A$ is the *connection matrix* of $\nabla$ in the frame $e$.
1. Let $g\colon U\to\mathrm{GL}_r(\mathbb{K})$ be smooth. The connection matrix in the frame $e'$ with $e'_j=\sum_ig_{ij}e_i$ is

   $$
   A'=g^{-1}Ag+g^{-1}\,dg .
   $$

If $E=TM$ and $\partial_1,\dots,\partial_n$ is the frame of a chart, the functions $\Gamma^k_{ij}$ with $\nabla_{\partial_i}\partial_j=\sum_k\Gamma^k_{ij}\partial_k$ are the *Christoffel symbols* of $\nabla$ in this chart. The connection matrix is then
$A_{kj}=\sum_i\Gamma^k_{ij}\,dx_i$.
:::

:::{prf:proof}
(1) Let $\tilde s\in\Gamma(E)$ be $0$ on a neighbourhood $V$ of $p$. There is a smooth function $\chi\colon M\to\mathbb{R}$ with $\chi(p)=1$ that is $0$ outside $V$ ({prf:ref}`prop-smooth-bump-functions`). Then $\chi\tilde s=0$, and the second rule gives

$$
0=\nabla_X(\chi\tilde s)(p)=(X\chi)(p)\,\tilde s(p)+\chi(p)(\nabla_X\tilde s)(p)=(\nabla_X\tilde s)(p).
$$

So $(\nabla_X\tilde s)(p)$ depends only on $X$ and on $\tilde s$ near $p$. For a fixed $\tilde s$ the map $X\mapsto\nabla_X\tilde s$ is linear over $C^\infty(M)$. By {prf:ref}`thm-tensoriality`(1) the value $(\nabla_X\tilde s)(p)$ depends only on $X(p)$. By
{prf:ref}`prop-existence-smooth-sections` there are $X\in\mathfrak{X}(M)$ with $X(p)=v$ and $\tilde s\in\Gamma(E)$ that is equal to $s$ near $p$. So $\nabla_vs$ exists and is unique.

Let $W\subseteq M$ be open, $Y\in\mathfrak{X}(W)$, and $s$ a smooth section over $W$. For $p\in W$ there are global $X$ and $\tilde s$ that are equal to $Y$ and $s$ near $p$. Then $\nabla_{Y(q)}s=(\nabla_X\tilde s)(q)$ for all $q$ near $p$. So
$q\mapsto\nabla_{Y(q)}s$ is a smooth section over $W$. In the same way the rules of a connection follow at $p$ from the rules for global sections, fields, and functions. This gives the connection on $W$. A connection on $W$ with the required property has the same values, by the part already proved for $W$ in
place of $M$.

(2) The coefficients of $\nabla_Xe_j$ in the frame $e$ are smooth functions, and they are linear over $C^\infty(U)$ in $X$. By {prf:ref}`thm-tensoriality`(3) with $k=1$ they are one-forms. The formula follows from the rules of a connection. Conversely, the right
side of the formula is additive in $X$ and in $s$ and linear over $C^\infty(U)$ in $X$, and since $X(gs_i)=(Xg)s_i+gXs_i$, it satisfies the second rule.

(3) We have

$$
\begin{gathered}
\nabla_Xe'_j=\sum_i(Xg_{ij})e_i+\sum_{i,k}g_{kj}A_{ik}(X)e_i,\\
\nabla_Xe'_j=\sum_kA'_{kj}(X)e'_k=\sum_{i,k}g_{ik}A'_{kj}(X)e_i .
\end{gathered}
$$

Therefore $gA'=dg+Ag$.
:::

:::{prf:theorem} Existence of connections
:label: thm-existence-of-connections

1. Let $\nabla^1,\dots,\nabla^m$ be connections on $E$, and let $f_1,\dots,f_m\in C^\infty(M,\mathbb{K})$ with $f_1+\dots+f_m=1$. Then $(X,s)\mapsto f_1\nabla^1_Xs+\dots+f_m\nabla^m_Xs$ is a connection on $E$.
1. Every smooth vector bundle has a connection.
1. Let $\nabla$ be a connection on $E$. For every $B\in\Omega^1(M,\operatorname{End}E)$ the map $(X,s)\mapsto\nabla_Xs+B(X)s$ is a connection on $E$, and every connection on $E$ arises in this way from exactly one $B$.
:::

:::{prf:proof}
(1) The map is additive in both arguments and linear over $C^\infty(M)$ in $X$. It satisfies the second rule, since $\sum_if_i\bigl((Xg)s+g\nabla^i_Xs\bigr)=(Xg)s+g\sum_if_i\nabla^i_Xs$.

(2) Let $(U_\alpha)$ be an open cover of $M$ such that $E$ has a smooth frame over every $U_\alpha$, and let $(\chi_\alpha)$ be a smooth partition of unity with $\operatorname{supp}\chi_\alpha\subseteq U_\alpha$ ({prf:ref}`thm-smooth-partition-of-unity`). By
{prf:ref}`prop-local-form-of-a-connection`(2) there is a connection $\nabla^\alpha$ over $U_\alpha$, for instance the one with the connection matrix $0$. Let

$$
\nabla_Xs=\sum_\alpha\chi_\alpha\,\nabla^\alpha_{X|_{U_\alpha}}(s|_{U_\alpha}),
$$

where a summand is $0$ outside $U_\alpha$. Every point has a neighbourhood on which only finitely many summands are not $0$. So $\nabla_Xs$ is smooth, and the computation in (1) shows that $\nabla$ is a connection.

(3) The first claim is clear. Let $\nabla'$ be a connection on $E$. The map $(X,s)\mapsto\nabla'_Xs-\nabla_Xs$ is linear over $C^\infty(M)$ in $X$ and linear over $C^\infty(M,\mathbb{K})$ in $s$, since the terms $(Xg)s$ cancel. By {prf:ref}`thm-tensoriality`(2) there is for
every $X$ exactly one $B(X)\in\Gamma(\operatorname{End}E)$ with $\nabla'_Xs-\nabla_Xs=B(X)s$ for all $s$. The map $X\mapsto B(X)$ is linear over $C^\infty(M)$, and by {prf:ref}`thm-tensoriality`(3) with $k=1$ it is an element of $\Omega^1(M,\operatorname{End}E)$.
:::

:::{prf:proposition} Induced connections
:label: prop-induced-connections

Let $E$ and $E'$ be smooth vector bundles over $M$ with connections, which are both denoted by $\nabla$.

1. The map $(X,(s,s'))\mapsto(\nabla_Xs,\nabla_Xs')$ is a connection on $E\oplus E'$.
1. There is exactly one connection on $\mathcal{L}(E,E')$ with

   $$
   \nabla_X(u(s))=(\nabla_Xu)(s)+u(\nabla_Xs)
   $$

   for all $X\in\mathfrak{X}(M)$, $u\in\Gamma(\mathcal{L}(E,E'))$, and $s\in\Gamma(E)$. In particular, with the product connection on $M\times\mathbb{K}$, the dual bundle $E^*$ has exactly one connection with $X(\lambda(s))=(\nabla_X\lambda)(s)+\lambda(\nabla_Xs)$.
1. There is exactly one connection on $E\otimes E'$ with $\nabla_X(s\otimes s')=\nabla_Xs\otimes s'+s\otimes\nabla_Xs'$ for all $X\in\mathfrak{X}(M)$, $s\in\Gamma(E)$, and $s'\in\Gamma(E')$.
1. Let $f\colon N\to M$ be a smooth map of smooth manifolds. For a smooth section $s$ of $E$ over an open set $W$ let $f^*s$ be the section $q\mapsto s(f(q))$ of $f^*E$ over $f^{-1}(W)$. There is exactly one connection $f^*\nabla$ on $f^*E$ with

   $$
   (f^*\nabla)_v(f^*s)=\nabla_{df_q(v)}s
   $$

   for all $q\in N$, $v\in T_qN$, and all smooth sections $s$ of $E$ over an open neighbourhood of $f(q)$. If $A$ is the connection matrix of $\nabla$ in the frame $e$, then $f^*A=(f^*A_{ij})$ is the connection matrix of $f^*\nabla$ in the frame $f^*e=(f^*e_1,\dots,f^*e_r)$.
:::

:::{prf:proof}
(1) The rules hold in both components.

(2) For given $X$ and $u$ let $\Phi(s)=\nabla_X(u(s))-u(\nabla_Xs)$. For $g\in C^\infty(M,\mathbb{K})$ we have

$$
\Phi(gs)=(Xg)u(s)+g\nabla_X(u(s))-u\bigl((Xg)s+g\nabla_Xs\bigr)=g\,\Phi(s).
$$

By {prf:ref}`thm-tensoriality`(2) there is exactly one $\nabla_Xu\in\Gamma(\mathcal{L}(E,E'))$ with $(\nabla_Xu)(s)=\Phi(s)$ for all $s$. It is additive in $X$ and $u$ and linear over $C^\infty(M)$ in $X$. From
$\nabla_X(gu(s))-gu(\nabla_Xs)=(Xg)u(s)+g(\nabla_Xu)(s)$ we obtain the second rule.

(3) Let $e$ and $e'$ be smooth frames of $E$ and $E'$ over $U$. The sections $e_i\otimes e'_k$ form a smooth frame of $E\otimes E'$ over $U$. So by {prf:ref}`prop-local-form-of-a-connection`(2) there is exactly one connection over $U$ with
$\nabla_X(e_i\otimes e'_k)=\nabla_Xe_i\otimes e'_k+e_i\otimes\nabla_Xe'_k$. For $s=\sum_ig_ie_i$ and $s'=\sum_kh_ke'_k$ it satisfies

$$
\begin{aligned}
\nabla_X(s\otimes s')&=\sum_{i,k}\bigl((Xg_i)h_k+g_i(Xh_k)\bigr)e_i\otimes e'_k+\sum_{i,k}g_ih_k\nabla_X(e_i\otimes e'_k)\\
&=\nabla_Xs\otimes s'+s\otimes\nabla_Xs'.
\end{aligned}
$$

So it is the only connection over $U$ with the required rule, and the connections over two such sets agree on the intersection. Therefore they define a connection on $E\otimes E'$ with this rule. It is unique, since a connection on $E\otimes E'$ with the rule for global sections satisfies the rule also for
sections over $U$, by {prf:ref}`prop-local-form-of-a-connection`(1) and {prf:ref}`prop-existence-smooth-sections`.

(4) Let $e$ be a smooth frame of $E$ over $U$ with the connection matrix $A$. For $s=e_j$ the condition says that

$$
(f^*\nabla)_v(f^*e_j)=\sum_iA_{ij}(df_q(v))\,e_i(f(q))=\sum_i(f^*A_{ij})(v)\,(f^*e_i)(q).
$$

So over $f^{-1}(U)$ at most the connection with the matrix $f^*A$ has the required property. This connection has it. Indeed, for $s=\sum_js_je_j$ the chain rule gives $v(s_i\circ f)=df_q(v)s_i$, and the claim follows from the formula in
{prf:ref}`prop-local-form-of-a-connection`(2). By the uniqueness the connections over the sets $f^{-1}(U)$ agree on the intersections, and they define $f^*\nabla$.
:::

(sec-parallel-transport-along-curves)=
## Parallel transport

Let $J\subseteq\mathbb{R}$ be an interval with more than one point, and let $c\colon J\to M$ be a continuously differentiable curve ({prf:ref}`def-continuously-differentiable-manifolds`). A *section of $E$ along $c$* is a map $s\colon J\to E$ with $s(t)\in E_{c(t)}$ for all
$t\in J$. In a smooth frame $e$ over $U$ we have $s(t)=\sum_is_i(t)e_i(c(t))$ for $t\in c^{-1}(U)$. The section $s$ is *continuous* or *continuously differentiable* if all these functions $s_i$ have this property, for all frames. It is enough to consider frames over the sets of an open
cover of $c(J)$, since a change of the frame multiplies the components by a matrix of continuously differentiable functions of $t$.

:::{prf:theorem} Covariant derivative along a curve
:label: thm-covariant-derivative-along-a-curve

Let $\nabla$ be a connection on $E$ and $c\colon J\to M$ a continuously differentiable curve.

1. There is exactly one map $D_t$ from the set of the continuously differentiable sections of $E$ along $c$ to the set of the continuous sections along $c$ with the following properties.

   1. We have $D_t(s+s')=D_ts+D_ts'$ and $D_t(gs)=g's+g\,D_ts$ for all continuously differentiable sections $s$ and $s'$ along $c$ and all continuously differentiable functions $g\colon J\to\mathbb{K}$.
   1. If $\sigma$ is a smooth section of $E$ over an open set $W\subseteq M$ and $s(t)=\sigma(c(t))$ for all $t$ in a neighbourhood of $t_0$ in $J$, then $(D_ts)(t_0)=\nabla_{c'(t_0)}\sigma$.

1. If $e$ is a smooth frame over $U$ with the connection matrix $A$ and $s=\sum_is_i\,(e_i\circ c)$ on $c^{-1}(U)$, then on $c^{-1}(U)$

   $$
   D_ts=\sum_{i=1}^r\Bigl(s_i'+\sum_{j=1}^rA_{ij}(c')s_j\Bigr)(e_i\circ c).
   $$
1. Let $\varphi\colon J'\to J$ be a continuously differentiable function on an interval with more than one point. If $s$ is a continuously differentiable section along $c$, then $s\circ\varphi$ is one along $c\circ\varphi$, and $D_u(s\circ\varphi)(u)=\varphi'(u)\,(D_ts)(\varphi(u))$
   for $u\in J'$.
:::

:::{prf:proof}
Let $D_t$ have the properties in (1), and let $t_0\in J$. If $s$ is $0$ near $t_0$, we choose a continuously differentiable function $\chi\colon J\to\mathbb{R}$ with $\chi(t_0)=1$ and $\chi s=0$. Then $0=D_t(\chi s)(t_0)=(D_ts)(t_0)$. So $(D_ts)(t_0)$ depends only on $s$ near
$t_0$. Let $c(t_0)\in U$. We multiply the functions $s_i$ and the sections $e_i\circ c$ by functions that are $1$ near $t_0$ and $0$ outside a small neighbourhood of $t_0$. This gives functions and sections on all of $J$ that are not changed near $t_0$. By (a) and (b)

$$
(D_ts)(t_0)=\sum_i\bigl(s_i'(t_0)\,e_i(c(t_0))+s_i(t_0)\nabla_{c'(t_0)}e_i\bigr),
$$

and this is the formula in (2). So there is at most one map $D_t$.

Let $I\subseteq J$ be an interval with more than one point, open in $J$, with $c(I)\subseteq U$. For sections along $c|_I$ the right side of the formula in (2) is continuous and has property (a). It has property (b) by {prf:ref}`prop-local-form-of-a-connection`(2), since $(\sigma_i\circ c)'(t)=c'(t)\sigma_i$ for
$\sigma=\sum_i\sigma_ie_i$. By the uniqueness, applied to $c|_I$, two frames give the same result on such intervals. These intervals cover $J$. So the formula defines a continuous section $D_ts$ along $c$, and $D_t$ has the properties (a) and (b). This proves (1) and (2).

(3) We have $(s_i\circ\varphi)'=\varphi'\,(s_i'\circ\varphi)$ and $(c\circ\varphi)'=\varphi'\,(c'\circ\varphi)$, and the claim follows from (2).
:::

If $J$ is open and $c$ is smooth, then $D_ts=(c^*\nabla)_{\partial_t}s$ for smooth sections $s$ along $c$, which are the smooth sections of $c^*E$. Indeed $(c^*\nabla)_{\partial_t}$ is given by the formula in (2).

:::{prf:theorem} Parallel transport
:label: thm-parallel-transport

Let $\nabla$ be a connection on $E$. A section $s$ along a continuously differentiable curve $c\colon J\to M$ is *parallel* if it is continuously differentiable and $D_ts=0$.

1. For $t_0\in J$ and $w\in E_{c(t_0)}$ there is exactly one parallel section $s$ along $c$ with $s(t_0)=w$. For $t\in J$ the map

   $$
   P^c_{t,t_0}\colon E_{c(t_0)}\to E_{c(t)},\qquad w\mapsto s(t),
   $$

   is a linear bijection over $\mathbb{K}$. It is called the *parallel transport* along $c$. For $t_0,t_1,t_2\in J$ we have $P^c_{t_2,t_1}P^c_{t_1,t_0}=P^c_{t_2,t_0}$, and $P^c_{t_0,t_0}$ is the identity.
1. If $\varphi\colon J'\to J$ is a continuously differentiable function on an interval with more than one point, then $P^{c\circ\varphi}_{u,u_0}=P^c_{\varphi(u),\varphi(u_0)}$ for $u,u_0\in J'$.
1. If $s$ is a continuously differentiable section along $c$, then for $t\in J$

   $$
   (D_ts)(t)=\frac{d}{dh}\Big|_{h=0}P^c_{t,t+h}\,s(t+h),
   $$

   where $h\mapsto P^c_{t,t+h}s(t+h)$ is a function with values in the vector space $E_{c(t)}$, and the derivative is one-sided if $t$ is an end of $J$. In particular $\nabla_v\sigma=\frac{d}{dh}\big|_{h=0}P^c_{0,h}\,\sigma(c(h))$ for a smooth section $\sigma$ of $E$ near $p$ and a smooth curve $c$ with $c(0)=p$ and $c'(0)=v$.
:::

:::{prf:proof}
(1) Suppose that $c(J)\subseteq U$ for an open set $U$ over which there is a smooth frame. By {prf:ref}`thm-covariant-derivative-along-a-curve`(2) the section $s$ is parallel if and only if its vector of components satisfies the linear differential equation $y'(t)=-A(c'(t))y(t)$, whose
coefficients are continuous. By {prf:ref}`thm-linear-time-dependent-equations` this equation has exactly one solution on $J$ with a given value at $t_0$.

In general let $s$ and $\tilde s$ be two parallel sections along $c$ that agree at $t_0$. The set of all $t\in J$ with $s(t)=\tilde s(t)$ is closed in $J$, and by the first case it is open in $J$. So it is $J$. For the existence let $[a,b]\subseteq J$ contain $t_0$. By
{prf:ref}`thm-lebesgue-number` there are points $a=t^0<t^1<\dots<t^m=b$, and $t_0$ is one of them, such that every set $c([t^{i-1},t^i])$ is contained in the domain of a smooth frame. By the first case we obtain one after another, in both directions from $t_0$, parallel sections on
these intervals that agree at the common end points. In a frame near a point $t^i$ the derivatives of the components from both sides are equal to $-A(c'(t^i))y(t^i)$. So the sections form a parallel section along $c|_{[a,b]}$. By the uniqueness the sections for different $[a,b]$
fit together to a parallel section along $c$.

Sums and multiples of parallel sections are parallel, so $P^c_{t,t_0}$ is linear. The rule for the composition follows from the uniqueness. In particular $P^c_{t_0,t}$ is the inverse of $P^c_{t,t_0}$.

(2) If $s$ is parallel along $c$, then $s\circ\varphi$ is parallel along $c\circ\varphi$ by {prf:ref}`thm-covariant-derivative-along-a-curve`(3).

(3) Let $w_1,\dots,w_r$ be a basis of $E_{c(t)}$, and let $\epsilon_i$ be the parallel section along $c$ with $\epsilon_i(t)=w_i$. By (1) the vectors $\epsilon_i(u)$ form a basis of $E_{c(u)}$ for every $u\in J$. So $s=\sum_ig_i\epsilon_i$ with functions $g_i$, which are
continuously differentiable since in a frame the components of the sections $\epsilon_i$ form an invertible matrix of continuously differentiable functions. Then $D_ts=\sum_ig_i'\epsilon_i$ and $P^c_{t,t+h}s(t+h)=\sum_ig_i(t+h)\,w_i$. This is the claim. The last sentence is
the case $s=\sigma\circ c$.
:::

Let $c\colon[a,b]\to M$ be a piecewise continuously differentiable curve, and let $P^c\colon E_{c(a)}\to E_{c(b)}$ be the composition of the parallel transports along the pieces. By the rule for the composition it does not depend on the subdivision of $[a,b]$. A continuous section along $c$ is
*parallel* if it is parallel on each of the pieces. By (2) the parallel transport does not depend on the parametrisation of the curve. Along the reversed curve it is the inverse map.

(sec-curvature-of-connections)=
## Curvature

:::{prf:definition} Curvature, flat connection
:label: def-curvature-of-a-connection

Let $\nabla$ be a connection on $E$. For $X,Y\in\mathfrak{X}(M)$ and $s\in\Gamma(E)$ let

$$
R(X,Y)s=\nabla_X\nabla_Ys-\nabla_Y\nabla_Xs-\nabla_{[X,Y]}s .
$$

The map $R$ is the *curvature* of $\nabla$. The connection $\nabla$ is *flat* if $R(X,Y)s=0$ for all $X$, $Y$, and $s$.
:::

A product connection is flat, since $XYs-YXs=[X,Y]s$ for functions $s$.

:::{prf:proposition} Curvature as a two-form
:label: prop-curvature-is-a-two-form

Let $\nabla$ be a connection on $E$ with curvature $R$.

1. There is exactly one form in $\Omega^2(M,\operatorname{End}E)$, which is also denoted by $R$, such that $(R(X,Y)s)(p)=R_p(X(p),Y(p))s(p)$ for all $X,Y\in\mathfrak{X}(M)$, $s\in\Gamma(E)$, and $p\in M$.
1. Let $A$ be the connection matrix in a smooth frame $e$ over $U$. Then $R(X,Y)e_j=\sum_iF_{ij}(X,Y)e_i$ for $X,Y\in\mathfrak{X}(U)$, where

   $$
   F_{ij}=dA_{ij}+\sum_{k=1}^rA_{ik}\wedge A_{kj},\qquad\text{in short}\quad F=dA+A\wedge A .
   $$

   The matrix $F$ of two-forms is the *curvature matrix* in the frame $e$. In the frame $e'$ with $e'_j=\sum_ig_{ij}e_i$ it is $F'=g^{-1}Fg$.
1. Let $f\colon N\to M$ be a smooth map. The curvature of $f^*\nabla$ at $q\in N$ is $(v,w)\mapsto R_{f(q)}(df_q(v),df_q(w))$. In particular let $Q\subseteq\mathbb{R}^2$ be open with the coordinates $t$ and $u$, let $H\colon Q\to M$ be smooth, and let $s$ be a smooth section of $H^*E$.
   With $D_t=(H^*\nabla)_{\partial_t}$ and $D_u=(H^*\nabla)_{\partial_u}$ we have

   $$
   D_tD_us-D_uD_ts=R(\partial_tH,\partial_uH)\,s .
   $$
1. Let $E'$ be another smooth vector bundle with a connection whose curvature is $R'$. The curvature of the connection on $\mathcal{L}(E,E')$ in {prf:ref}`prop-induced-connections`(2) is $(X,Y,u)\mapsto R'(X,Y)\circ u-u\circ R(X,Y)$.
:::

:::{prf:proof}
(1) The map $R$ is additive in every argument, and we have $R(Y,X)s=-R(X,Y)s$. Let $f\in C^\infty(M)$. By {prf:ref}`prop-lie-bracket-vector-fields`(3) we have $[X,fY]=(Xf)Y+f[X,Y]$, and therefore

$$
\begin{aligned}
R(X,fY)s={}&(Xf)\nabla_Ys+f\,\nabla_X\nabla_Ys-f\,\nabla_Y\nabla_Xs\\
&-(Xf)\nabla_Ys-f\,\nabla_{[X,Y]}s=f\,R(X,Y)s .
\end{aligned}
$$

For $g\in C^\infty(M,\mathbb{K})$ we have

$$
\nabla_X\nabla_Y(gs)=(XYg)s+(Yg)\nabla_Xs+(Xg)\nabla_Ys+g\,\nabla_X\nabla_Ys .
$$

The sum of the two terms in the middle is symmetric in $X$ and $Y$. So

$$
R(X,Y)(gs)=(XYg-YXg-[X,Y]g)s+g\,R(X,Y)s=g\,R(X,Y)s .
$$

By {prf:ref}`thm-tensoriality`(2) there is for all $X$ and $Y$ exactly one section $R(X,Y)$ of $\operatorname{End}E$ that gives the map $s\mapsto R(X,Y)s$.
The map $(X,Y)\mapsto R(X,Y)$ is alternating and linear over $C^\infty(M)$ in each argument, and (1) follows from {prf:ref}`thm-tensoriality`(3).

(2) We have

$$
\nabla_X\nabla_Ye_j=\nabla_X\Bigl(\sum_kA_{kj}(Y)e_k\Bigr)=\sum_i\Bigl(X(A_{ij}(Y))+\sum_kA_{ik}(X)A_{kj}(Y)\Bigr)e_i .
$$

So $R(X,Y)e_j=\sum_iF_{ij}(X,Y)e_i$ with

$$
\begin{aligned}
F_{ij}(X,Y)={}&X(A_{ij}(Y))-Y(A_{ij}(X))-A_{ij}([X,Y])\\
&+\sum_k\bigl(A_{ik}(X)A_{kj}(Y)-A_{ik}(Y)A_{kj}(X)\bigr).
\end{aligned}
$$

By {prf:ref}`thm-exterior-derivative-on-manifolds`(4) the first line is $dA_{ij}(X,Y)$. This is the formula. The endomorphism $R_p(v,w)$ of $E_p$ has the matrix $F_p(v,w)$ in the basis $e(p)$. So it has the matrix $g(p)^{-1}F_p(v,w)g(p)$ in the basis $e'(p)$.

(3) In the frame $f^*e$ the connection matrix of $f^*\nabla$ is $f^*A$. Its curvature matrix is $d(f^*A)+f^*A\wedge f^*A=f^*F$, since $f^*$ commutes with $d$ and with products. The last claim is the case $N=Q$ with the fields $\partial_t$ and $\partial_u$, whose bracket is $0$.

(4) Let $u\in\Gamma(\mathcal{L}(E,E'))$ and $s\in\Gamma(E)$. Then

$$
\nabla_X\nabla_Y(u(s))=(\nabla_X\nabla_Yu)(s)+(\nabla_Yu)(\nabla_Xs)+(\nabla_Xu)(\nabla_Ys)+u(\nabla_X\nabla_Ys).
$$

The sum of the two terms in the middle is symmetric in $X$ and $Y$. So $R'(X,Y)(u(s))=(R''(X,Y)u)(s)+u(R(X,Y)s)$, where $R''$ is the curvature on $\mathcal{L}(E,E')$.
:::

:::{prf:proposition} Second Bianchi identity
:label: prop-second-bianchi-identity

Let $\nabla$ be a connection on $E$ with curvature $R$. For $X,Y,Z\in\mathfrak{X}(M)$ we have

$$
\sum_{\mathrm{cyc}}\bigl(\nabla_X(R(Y,Z))-R([X,Y],Z)\bigr)=0,
$$

where the sum is over the three cyclic permutations of $(X,Y,Z)$ and $\nabla$ is the induced connection on $\operatorname{End}E$. In a smooth frame with the connection matrix $A$ and the curvature matrix $F$ this is the equation $dF=F\wedge A-A\wedge F$.
:::

:::{prf:proof}
We regard all terms as linear maps $\Gamma(E)\to\Gamma(E)$ and write $[S,T]=ST-TS$ for such maps. By {prf:ref}`prop-induced-connections`(2) we have $\nabla_X(S)=[\nabla_X,S]$ for $S\in\Gamma(\operatorname{End}E)$, and by definition $R(Y,Z)=[\nabla_Y,\nabla_Z]-\nabla_{[Y,Z]}$. The Jacobi
identity for the commutator gives

$$
\sum_{\mathrm{cyc}}\nabla_X(R(Y,Z))=-\sum_{\mathrm{cyc}}[\nabla_X,\nabla_{[Y,Z]}]=-\sum_{\mathrm{cyc}}\bigl(R(X,[Y,Z])+\nabla_{[X,[Y,Z]]}\bigr).
$$

The sum of the terms $\nabla_{[X,[Y,Z]]}$ is $0$ by the Jacobi identity for vector fields, and $-R(X,[Y,Z])=R([Y,Z],X)$. After a cyclic permutation this is the claim.

For the matrices we have $dF=dA\wedge A-A\wedge dA$, and $dA=F-A\wedge A$. The products $A\wedge A\wedge A$ cancel, and $dF=F\wedge A-A\wedge F$ remains. This is the first equation in the frame. Indeed, by the formula for the connection on $\mathcal{L}(E,E)$ the matrix of $\nabla_X(R(Y,Z))$ is
$X(F(Y,Z))+A(X)F(Y,Z)-F(Y,Z)A(X)$. So by {prf:ref}`thm-exterior-derivative-on-manifolds`(4) the matrix of the left side is $(dF+A\wedge F-F\wedge A)(X,Y,Z)$.
:::

:::{prf:theorem} Flat connections
:label: thm-flat-connections

Let $\nabla$ be a connection on $E$.

1. The following are equivalent.

   1. The connection $\nabla$ is flat.
   1. Every point of $M$ has an open neighbourhood over which $E$ has a smooth frame of parallel sections.
   1. For every $p\in M$ and $w\in E_p$ there is a parallel section $s$ over an open neighbourhood of $p$ with $s(p)=w$.

1. Let $\nabla$ be flat, and let $c_0,c_1\colon[0,1]\to M$ be piecewise continuously differentiable curves with the same initial point and the same end point that are homotopic as paths. Then $P^{c_0}=P^{c_1}$.
1. If $\nabla$ is flat and $M$ is simply connected, then $E$ has a smooth frame of parallel sections over $M$. In particular $E$ is smoothly trivial.
:::

:::{prf:proof}
(1) Suppose that (a) holds, and let $p\in M$. If $\dim M=0$, every section is parallel. Let $n=\dim M\ge1$. A chart maps an open neighbourhood $U$ of $p$ over which $E$ has a smooth frame $e$ onto an open set $V\subseteq\mathbb{R}^n$. We identify $U$ with $V$ and write $A=\sum_iA_i\,dx_i$ with smooth matrices $A_i$. By
{prf:ref}`prop-local-form-of-a-connection`(2) the section $\sum_jy_je_j$ is parallel if and only if the vector $y$ of its components is a solution of the system

$$
\partial_iy=-A_iy\qquad(i=1,\dots,n).
$$

We apply {prf:ref}`thm-overdetermined-systems`(1) with $F_i(x,y)=-A_i(x)y$ on $V\times\mathbb{K}^r$, where $\mathbb{C}^r$ is regarded as $\mathbb{R}^{2r}$. The condition (b) there is

$$
-(\partial_jA_i)y+A_iA_jy=-(\partial_iA_j)y+A_jA_iy .
$$

It says that $\partial_iA_j-\partial_jA_i+A_iA_j-A_jA_i=0$, and the left side is the value $F(\partial_i,\partial_j)$ of the curvature matrix ({prf:ref}`prop-curvature-is-a-two-form`(2)). So the condition holds, and for every vector $y_0$ there is a solution near $p$ with the value $y_0$ at $p$. The solutions for the
vectors of a basis of $\mathbb{K}^r$ are linearly independent at $p$, and therefore also near $p$. They give a parallel frame.

Linear combinations of parallel sections with constant coefficients are parallel. So (c) follows from (b). Suppose that (c) holds. Let $p\in M$, $w\in E_p$, and let $s$ be as in (c). Then $R(X,Y)s=0$ near $p$ for all vector fields $X$ and $Y$. So $R_p(v,v')w=0$ for all $v,v'\in T_pM$.

(2) Let $W\subseteq M$ be open and connected, and let $e_1,\dots,e_r$ be a parallel frame over $W$. By {prf:ref}`prop-local-form-of-a-connection`(2) and {prf:ref}`prop-derivative-zero-manifolds` the parallel sections over an open connected subset of $W$ are exactly the sections $\sum_ia_ie_i$ with constants
$a_i\in\mathbb{K}$. By (1) every point has such a neighbourhood $W$. So two parallel sections over open sets that agree at a point $q$ agree on a neighbourhood of $q$. Therefore the sets $\sigma(W')$, where $W'\subseteq M$ is open and $\sigma$ is a parallel section over $W'$, form a basis of a topology on the set $E$. Let $\hat E$ be the set $E$ with this
topology, and $\pi\colon\hat E\to M$ the projection.

Every parallel section $\sigma$ over an open set $W'$ is a homeomorphism from $W'$ to the open set $\sigma(W')$ with the inverse $\pi$. For $W$ as above $\pi^{-1}(W)$ is the disjoint union of the open sets $\sigma(W)$, where $\sigma=\sum_ia_ie_i$ and $(a_1,\dots,a_r)\in\mathbb{K}^r$. By (1) and since every point
has arbitrarily small connected neighbourhoods, these sets $W$ cover $M$. So $\pi$ is a covering map.

Let $s$ be a parallel section along a piecewise continuously differentiable curve $c\colon[0,1]\to M$, and let $c(t_0)\in W$. Near $t_0$ we have $s=\sum_ig_i\,(e_i\circ c)$ with continuous functions $g_i$, and $0=D_ts=\sum_ig_i'\,(e_i\circ c)$ on each of the pieces. So the functions $g_i$ are constant near $t_0$, and
$s=\sigma\circ c$ near $t_0$ with a parallel section $\sigma$ over $W$. Therefore $s\colon[0,1]\to\hat E$ is continuous, and it is the lift of $c$ with the initial point $s(0)$ ({prf:ref}`thm-uniqueness-of-lifts`). So $P^c(w)$ is the end point of the lift of $c$ with the initial point $w$, and the claim follows from
{prf:ref}`prop-lifts-of-homotopic-maps`(2).

(3) Let $p\in M$, and let $w_1,\dots,w_r$ be a basis of $E_p$. Every $q\in M$ is the end point of a piecewise continuously differentiable curve $c$ with the initial point $p$. Indeed the set of these end points is open, and so is its complement, since every point has a neighbourhood that a chart maps onto a ball. Any two such curves with
the end point $q$ are homotopic as paths, since $M$ is simply connected. So by (2) we can define $s_i(q)=P^c(w_i)$. Let $W$ be an open neighbourhood of a point $q_0$ that a chart maps onto a ball, such that there is a parallel frame $e_1,\dots,e_r$ over $W$, and write $s_i(q_0)=\sum_ja_{ij}e_j(q_0)$. We continue a curve from $p$ to
$q_0$ by smooth curves in $W$ and obtain $s_i=\sum_ja_{ij}e_j$ on $W$, since the sections $e_j$ are parallel along all curves in $W$. So $s_1,\dots,s_r$ are smooth and parallel, and they form a frame.
:::

If $\nabla$ is flat and $p\in M$, then by (2) the parallel transport along a loop at $p$ depends only on the homotopy class of the loop. The parallel transport along the loop that runs through $c$ and then through $c'$ is $P^{c'}P^c$. So the maps $(P^c)^{-1}$ form a representation of the fundamental group of $M$ at the
point $p$ in the space $E_p$. Here we use that in a manifold every path is homotopic to a piecewise continuously differentiable path. To see this, subdivide the path into pieces that lie in domains which charts map onto balls, and replace each piece by the preimage of a segment.

(sec-metric-connections-and-torsion)=
## Metrics and torsion

:::{prf:definition} Connections compatible with a metric
:label: def-connection-compatible-with-a-metric

Let $\langle\cdot,\cdot\rangle$ be a smooth metric on $E$ ({prf:ref}`thm-smooth-bundle-metrics`). A connection $\nabla$ on $E$ is *compatible* with the metric if

$$
X\langle s,s'\rangle=\langle\nabla_Xs,s'\rangle+\langle s,\nabla_Xs'\rangle\qquad(X\in\mathfrak{X}(M),\ s,s'\in\Gamma(E)).
$$
:::

:::{prf:proposition} Properties of metric connections
:label: prop-metric-connections

Let $\langle\cdot,\cdot\rangle$ be a smooth metric on $E$.

1. For a connection $\nabla$ on $E$ the following are equivalent.

   1. The connection $\nabla$ is compatible with the metric.
   1. In every smooth frame of orthonormal sections over an open set the connection matrix satisfies $A_{ij}+\overline{A_{ji}}=0$ for all $i$ and $j$.
   1. For every continuously differentiable curve $c\colon J\to M$ and all $t,t_0\in J$ the map $P^c_{t,t_0}$ is an isometry.

1. There is a connection on $E$ that is compatible with the metric. If $\nabla$ is such a connection and $B\in\Omega^1(M,\operatorname{End}E)$, then $\nabla+B$ is compatible with the metric if and only if $\langle B_p(v)w,w'\rangle=-\langle w,B_p(v)w'\rangle$ for all $p\in M$, $v\in T_pM$, and
   $w,w'\in E_p$.
1. If $\nabla$ is compatible with the metric, then $R_p(u,v)$ is skew-adjoint, that is, $\langle R_p(u,v)w,w'\rangle=-\langle w,R_p(u,v)w'\rangle$ for all $p\in M$, $u,v\in T_pM$, and $w,w'\in E_p$.
1. Let $D$ be a smooth subbundle of $E$, and let $\pi\colon E\to D$ be the fibrewise orthogonal projection. If $\nabla$ is a connection on $E$, then $(X,s)\mapsto\pi(\nabla_Xs)$ for $s\in\Gamma(D)$ is a connection on $D$. If $\nabla$ is compatible with the metric on $E$, this connection is compatible with the
   restriction of the metric to $D$.
:::

:::{prf:proof}
We take the metric to be linear in the first argument. In the other case the matrices below are replaced by their complex conjugates. By {prf:ref}`thm-smooth-bundle-metrics`(2) every point has an open neighbourhood with a smooth frame $e$ of orthonormal sections. For $s=\sum_is_ie_i$ and $s'=\sum_is'_ie_i$ we have
$\langle s,s'\rangle=\sum_is_i\overline{s'_i}$, and {prf:ref}`prop-local-form-of-a-connection`(2) gives

$$
\langle\nabla_Xs,s'\rangle+\langle s,\nabla_Xs'\rangle=X\langle s,s'\rangle+\sum_{i,j}\bigl(A_{ij}(X)+\overline{A_{ji}(X)}\bigr)s_j\overline{s'_i}.
$$

We call this the formula in the frame $e$.

(1) If (a) holds, it also holds for sections over open sets, by {prf:ref}`prop-local-form-of-a-connection`(1), and the formula in the frame for $s=e_j$ and $s'=e_i$ gives (b). Conversely (a) follows from (b) and the formula in the frame. Suppose that (b) holds. The same computation with
{prf:ref}`thm-covariant-derivative-along-a-curve`(2) shows that

$$
\frac d{dt}\langle s,s'\rangle=\langle D_ts,s'\rangle+\langle s,D_ts'\rangle
$$

for continuously differentiable sections $s$ and $s'$ along $c$. So $\langle s,s'\rangle$ is constant for parallel sections, and (c) holds. Suppose that (c) holds. Let $v\in T_pM$ and $s,s'\in\Gamma(E)$, and let $c$ be a smooth curve on an open interval with $c(0)=p$ and $c'(0)=v$. Then

$$
\langle s(c(h)),s'(c(h))\rangle=\bigl\langle P^c_{0,h}s(c(h)),P^c_{0,h}s'(c(h))\bigr\rangle .
$$

By {prf:ref}`thm-parallel-transport`(3) the derivative at $h=0$ is $\langle\nabla_vs,s'(p)\rangle+\langle s(p),\nabla_vs'\rangle$. This is (a).

(2) Over the domain of an orthonormal frame the connection with the matrix $0$ is compatible with the metric. In the proof of {prf:ref}`thm-existence-of-connections`(2) we choose these connections $\nabla^\alpha$. The functions $\chi_\alpha$ are real, and their sum is $1$, so

$$
\begin{aligned}
\langle\nabla_Xs,s'\rangle+\langle s,\nabla_Xs'\rangle&=\sum_\alpha\chi_\alpha\bigl(\langle\nabla^\alpha_Xs,s'\rangle+\langle s,\nabla^\alpha_Xs'\rangle\bigr)\\
&=\sum_\alpha\chi_\alpha\,X\langle s,s'\rangle=X\langle s,s'\rangle .
\end{aligned}
$$

The second claim is clear, since every $v$ is the value of a vector field and all $w$ and $w'$ are values of sections.

(3) In an orthonormal frame $\overline{A_{ji}}=-A_{ij}$. Therefore

$$
\begin{aligned}
\overline{F_{ji}}&=d\overline{A_{ji}}+\sum_k\overline{A_{jk}}\wedge\overline{A_{ki}}=-dA_{ij}+\sum_kA_{kj}\wedge A_{ik}\\
&=-dA_{ij}-\sum_kA_{ik}\wedge A_{kj}=-F_{ij}.
\end{aligned}
$$

(4) Every point has an open neighbourhood with an orthonormal frame $e$ of $E$ for which $e_1,\dots,e_k$ is a frame of $D$ ({prf:ref}`thm-smooth-bundle-metrics`(2)). There $\pi(s)=\sum_{i\le k}s_ie_i$. So $\pi$ is a smooth homomorphism. For $s\in\Gamma(D)$ we have $\pi(s)=s$, and the rules for
$\pi(\nabla_Xs)$ follow from those for $\nabla$. If $s$ and $s'$ are sections of $D$, then $\langle\pi(\nabla_Xs),s'\rangle=\langle\nabla_Xs,s'\rangle$, and the last claim follows.
:::

:::{prf:definition} Torsion
:label: def-torsion-of-a-connection

Let $\nabla$ be a connection on the tangent bundle $TM$. Its *torsion* is the map

$$
T\colon\mathfrak{X}(M)\times\mathfrak{X}(M)\to\mathfrak{X}(M),\qquad T(X,Y)=\nabla_XY-\nabla_YX-[X,Y].
$$

The connection is *torsion-free* if $T=0$.
:::

:::{prf:proposition} Torsion, structure equation, and first Bianchi identity
:label: prop-rules-for-the-torsion

Let $\nabla$ be a connection on $TM$ with curvature $R$ and torsion $T$.

1. The torsion is a two-form with values in $TM$. In a chart $T(\partial_i,\partial_j)=\sum_k(\Gamma^k_{ij}-\Gamma^k_{ji})\partial_k$. So $\nabla$ is torsion-free if and only if the Christoffel symbols in the charts of an atlas satisfy $\Gamma^k_{ij}=\Gamma^k_{ji}$.
1. Let $e$ be a smooth frame of $TM$ over $U$ with the connection matrix $A$, let $\theta_1,\dots,\theta_n\in\Omega^1(U)$ be the one-forms with $\theta_i(e_j)=\delta_{ij}$, and let $T=\sum_iT_ie_i$ with $T_i\in\Omega^2(U)$. Then

   $$
   T_i=d\theta_i+\sum_{j=1}^nA_{ij}\wedge\theta_j\qquad(i=1,\dots,n).
   $$
1. For $X,Y,Z\in\mathfrak{X}(M)$ we have

   $$
   \sum_{\mathrm{cyc}}R(X,Y)Z=\sum_{\mathrm{cyc}}\bigl(\nabla_X(T(Y,Z))+T(X,[Y,Z])\bigr).
   $$

   In particular $R(X,Y)Z+R(Y,Z)X+R(Z,X)Y=0$ if $\nabla$ is torsion-free.
1. Let $Q\subseteq\mathbb{R}^2$ be open with the coordinates $t$ and $u$, and let $H\colon Q\to M$ be smooth. Then $\partial_tH$ and $\partial_uH$ are smooth sections of $H^*TM$, and with the notation of {prf:ref}`prop-curvature-is-a-two-form`(3)

   $$
   D_t\,\partial_uH-D_u\,\partial_tH=T(\partial_tH,\partial_uH).
   $$
:::

:::{prf:proof}
(1) The map $T$ is additive and alternating, and

$$
T(X,fY)=(Xf)Y+f\,\nabla_XY-f\,\nabla_YX-(Xf)Y-f[X,Y]=f\,T(X,Y)
$$

for $f\in C^\infty(M)$. So $T$ is a two-form with values in $TM$ ({prf:ref}`thm-tensoriality`(3)). The formula follows from $[\partial_i,\partial_j]=0$.

(2) In the frame $e$ the vector field $\nabla_XY$ has the $i$-th component

$$
X(\theta_i(Y))+\sum_jA_{ij}(X)\theta_j(Y).
$$

So

$$
\begin{aligned}
T_i(X,Y)={}&X(\theta_i(Y))-Y(\theta_i(X))-\theta_i([X,Y])\\
&+\sum_j\bigl(A_{ij}(X)\theta_j(Y)-A_{ij}(Y)\theta_j(X)\bigr),
\end{aligned}
$$

and the first line is $d\theta_i(X,Y)$ by {prf:ref}`thm-exterior-derivative-on-manifolds`(4).

(3) In a sum over the cyclic permutations we may permute the letters of a summand cyclically. Therefore

$$
\begin{aligned}
\sum_{\mathrm{cyc}}R(X,Y)Z&=\sum_{\mathrm{cyc}}\bigl(\nabla_X\nabla_YZ-\nabla_X\nabla_ZY-\nabla_{[Y,Z]}X\bigr)\\
&=\sum_{\mathrm{cyc}}\bigl(\nabla_X(T(Y,Z))+\nabla_X[Y,Z]-\nabla_{[Y,Z]}X\bigr)\\
&=\sum_{\mathrm{cyc}}\bigl(\nabla_X(T(Y,Z))+T(X,[Y,Z])+[X,[Y,Z]]\bigr),
\end{aligned}
$$

and the sum of the last terms is $0$ by the Jacobi identity.

(4) Let $H_1,\dots,H_n$ be the components of $H$ in a chart. Then $\partial_uH=\sum_k(\partial_uH_k)\,H^*\partial_k$, and by {prf:ref}`prop-induced-connections`(4)

$$
D_t\,\partial_uH=\sum_k\Bigl(\partial_t\partial_uH_k+\sum_{i,j}(\Gamma^k_{ij}\circ H)\,\partial_tH_i\,\partial_uH_j\Bigr)H^*\partial_k .
$$

We subtract the same formula with $t$ and $u$ exchanged, and the claim follows from (1).
:::

:::{prf:theorem} Levi-Civita connections of manifolds and submanifolds
:label: thm-levi-civita-connection-of-a-submanifold

Let $(M,g)$ be a Riemannian manifold.

1. The Levi-Civita connection of $M$ in {prf:ref}`def-riemannian-manifold-curvature` is the only torsion-free connection on $TM$ that is compatible with $g$. Its curvature is the curvature tensor of $M$ in that definition.
1. Let $S$ be an embedded submanifold of $M$ with the inclusion $\iota\colon S\to M$ and the metric induced by $g$. Let $\nabla$ be the Levi-Civita connection of $M$, and for $p\in S$ let $\pi_p\colon T_pM\to T_pS$ be the orthogonal projection. The Levi-Civita connection of $S$ is

   $$
   (X,Y)\mapsto\pi\bigl((\iota^*\nabla)_XY\bigr)\qquad(X,Y\in\mathfrak{X}(S)),
   $$

   where $Y$ is regarded as a section of $\iota^*TM$.

In particular let $S$ be an embedded submanifold of $\mathbb{R}^N$ with the metric induced by the Euclidean inner product, and regard vector fields on $S$ as maps $S\to\mathbb{R}^N$. Then the Levi-Civita connection of $S$ is $\nabla_vY=\pi_p(dY_p(v))$ for $v\in T_pS$. A continuously differentiable field $t\mapsto Y(t)\in T_{c(t)}S$
along a curve $c$ in $S$ is parallel if and only if $Y'(t)$ is orthogonal to $T_{c(t)}S$ for all $t$.
:::

:::{prf:proof}
(1) Let $W$ be the domain of a chart of $M$. By {prf:ref}`prop-local-form-of-a-connection`(1) the restriction to $W$ of a torsion-free connection that is compatible with $g$ has the same two properties. In the chart these are the two conditions of {prf:ref}`def-levi-civita-connection`. By {prf:ref}`thm-levi-civita-connection` exactly one connection
on $W$ has them, and it is the one in {prf:ref}`def-riemannian-manifold-curvature`. So there is at most one such connection on $M$. By the uniqueness the connections on the domains of the charts agree on the intersections, and they define a connection on $M$ with the two properties. The curvatures are given by the same formula.

(2) Let $\nabla'$ be the map in (2). Let $c\colon J\to S$ be a continuously differentiable curve. By {prf:ref}`prop-induced-connections`(4) and {prf:ref}`thm-covariant-derivative-along-a-curve`(2) the parallel sections of $\iota^*TM$ along $c$ are the parallel sections of $TM$ along
$\iota\circ c$. So {prf:ref}`prop-metric-connections`(1), applied to $\nabla$ and then to $\iota^*\nabla$, shows that $\iota^*\nabla$ is compatible with the metric of $\iota^*TM$. By {prf:ref}`prop-metric-connections`(4), for the
subbundle $TS$ of $\iota^*TM$, the map $\nabla'$ is a connection on $TS$ that is compatible with the induced metric. Let $X,Y\in\mathfrak{X}(S)$. By {prf:ref}`prop-extension-from-submanifold`(2) there are vector fields $\tilde X$ and $\tilde Y$ on an open set $\tilde W\supseteq S$ of $M$ that extend $X$ and $Y$. Then $Y=\iota^*\tilde Y$ and $d\iota(X)=\iota^*\tilde X$, so
$(\iota^*\nabla)_XY=\iota^*(\nabla_{\tilde X}\tilde Y)$. Since $\nabla$ is torsion-free,

$$
(\iota^*\nabla)_XY-(\iota^*\nabla)_YX=\iota^*[\tilde X,\tilde Y]=[X,Y],
$$

where the last equation holds because $X$ and $\tilde X$, and also $Y$ and $\tilde Y$, are $\iota$-related ({prf:ref}`prop-related-vector-fields`(2)). We apply $\pi$ and see that $\nabla'$ is torsion-free. By (1) it is the Levi-Civita connection of $S$.

The Levi-Civita connection of $\mathbb{R}^N$ is the product connection. Its pullback to $S$ is the product connection on $S\times\mathbb{R}^N$, which gives the formula for $\nabla_vY$. Let $Y(t)=\sum_iy_i(t)e_i(c(t))$ in a smooth frame $e$ of $TS$. Then $Y'=\sum_i\bigl(y_i'\,(e_i\circ c)+y_i\,(de_i)_c(c')\bigr)$, and its projection to $T_{c(t)}S$ is
$\sum_i\bigl(y_i'\,(e_i\circ c)+y_i\nabla_{c'}e_i\bigr)=D_tY$.
:::

(sec-examples-of-connections)=
## Examples

:::{prf:example} The sphere
:label: ex-parallel-transport-on-the-sphere

Let $n\ge1$, and let $S^n\subseteq\mathbb{R}^{n+1}$ have the metric induced by the Euclidean inner product.

1. The tangent space $T_pS^n$ is the orthogonal complement of $p$. For a vector field $Y$ on $S^n$ we have $\langle Y(p),p\rangle=0$ for all $p$, and therefore $\langle dY_p(v),p\rangle=-\langle Y(p),v\rangle$. So

   $$
   \nabla_vY=dY_p(v)-\langle dY_p(v),p\rangle p=dY_p(v)+\langle v,Y(p)\rangle\,p .
   $$
1. The curvature is $R_p(u,v)w=\langle v,w\rangle u-\langle u,w\rangle v$. To see this, let $X,Y,Z$ be vector fields on $S^n$, and let $x\colon S^n\to\mathbb{R}^{n+1}$ be the inclusion. By (1) we have $\nabla_YZ=YZ+\langle Y,Z\rangle x$, where $YZ$ is the derivative of the map $Z$. Since $Xx=X$ and the projection $\pi$ maps multiples of $x$ to
   $0$, we obtain $\nabla_X\nabla_YZ=\pi(XYZ)+\langle Y,Z\rangle X$. Therefore

   $$
   \begin{aligned}
   R(X,Y)Z&=\pi(XYZ-YXZ-[X,Y]Z)+\langle Y,Z\rangle X-\langle X,Z\rangle Y\\
   &=\langle Y,Z\rangle X-\langle X,Z\rangle Y .
   \end{aligned}
   $$
1. Let $n=2$ and $0<\tau<\pi$, and consider the circle of latitude

   $$
   c(t)=(\sin\tau\cos t,\ \sin\tau\sin t,\ \cos\tau)\qquad(0\le t\le2\pi).
   $$

   The vectors

   $$
   e_1(t)=(\cos\tau\cos t,\cos\tau\sin t,-\sin\tau),\qquad e_2(t)=(-\sin t,\cos t,0)
   $$

   form an orthonormal basis of $T_{c(t)}S^2$. We have $e_1'=\cos\tau\,e_2$, and $\langle e_2',e_1\rangle=-\cos\tau$ and $\langle e_2',e_2\rangle=0$. So $D_te_1=\cos\tau\,e_2$ and $D_te_2=-\cos\tau\,e_1$. The field $ae_1+be_2$ is parallel if and only if
   $a'=b\cos\tau$ and $b'=-a\cos\tau$, that is,

   $$
   a(t)+ib(t)=e^{-it\cos\tau}\,(a(0)+ib(0)).
   $$

   The bases for $t=0$ and $t=2\pi$ are equal. So the parallel transport once around the circle is the rotation of the tangent plane by the angle $-2\pi\cos\tau$ in the direction from $e_1$ to $e_2$. This is also the rotation by the angle $2\pi(1-\cos\tau)=\int_0^\tau2\pi\sin\sigma\,d\sigma$, which is the area of the part of the sphere
   north of the circle. For the equator $\tau=\pi/2$ the parallel transport is the identity.
:::

:::{prf:example} The circle, the Möbius bundle, and line bundles over the plane
:label: ex-flat-connections-on-the-circle

We compute the parallel transport of three connections along closed curves.

1. Let $d\theta$ be the one-form on the circle $S^1\subseteq\mathbb{C}$ with $d\theta(c')=1$ for $c(t)=e^{it}$, and let $B\in\mathbb{K}^{r\times r}$. Let $\nabla$ be the connection on $S^1\times\mathbb{K}^r$ that has the connection matrix $B\,d\theta$ in the standard frame. It is flat, since every two-form on $S^1$ is $0$. A section $s$ along $c$ is parallel if and only if $s'=-Bs$, which means

   $$
   s(t)=\exp(-tB)\,s(0).
   $$

   So the parallel transport once around the circle is $\exp(-2\pi B)$. There is a parallel section over $S^1$ with the value $w$ at the point $1$ if and only if $\exp(2\pi B)w=w$, and there is a parallel frame over $S^1$ if and only if $\exp(2\pi B)$ is the identity matrix. For $r=1$ and $\mathbb{K}=\mathbb{C}$ this holds if and only if $B=ik$ with $k\in\mathbb{Z}$.
1. The *Möbius bundle* is the real line bundle $E=\{(e^{it},ae^{it/2}):t,a\in\mathbb{R}\}$ over $S^1$. It is a smooth subbundle of $S^1\times\mathbb{C}$, where $\mathbb{C}$ is regarded as a real vector space. Let $\nabla$ be the connection on $E$ that arises from the product connection by the orthogonal projection ({prf:ref}`prop-metric-connections`(4)).
   For a section $s(t)=a(t)e^{it/2}$ along $c(t)=e^{it}$ the derivative is $a'e^{it/2}+\tfrac12iae^{it/2}$, and its projection to $E_{c(t)}$ is $a'e^{it/2}$. So $s$ is parallel if and only if $a$ is constant. The connection is flat, and the parallel transport once around the circle is $-1$, since $e^{i\pi}=-1$. The bundle $E$ is not trivial. Indeed a
   continuous section $s$ over $S^1$ gives a continuous function $a\colon\mathbb{R}\to\mathbb{R}$ with $s(e^{it})=(e^{it},a(t)e^{it/2})$ and $a(t+2\pi)=-a(t)$, and $a$ has a zero.
1. Let $A\in\Omega^1(\mathbb{R}^2,\mathbb{C})$, and let $\nabla$ be the connection on $\mathbb{R}^2\times\mathbb{C}$ with the connection matrix $A$. The curvature matrix is $F=dA$, since $A\wedge A=0$ for $r=1$. Let $K\subseteq\mathbb{R}^2$ be a compact domain with smooth boundary, whose boundary is the image of a smooth closed curve $c\colon[0,1]\to\mathbb{R}^2$ that runs
   around $K$ once in the positive direction. A section $s$ along $c$ is parallel if and only if $s'=-A(c')s$. So the parallel transport along $c$ is the multiplication by

   $$
   \exp\Bigl(-\int_0^1A(c'(t))\,dt\Bigr)=\exp\Bigl(-\int_KF\Bigr),
   $$

   by {prf:ref}`thm-stokes-theorem-on-manifolds`. For $A=i\,x\,dy$ with the coordinates $x$ and $y$ it is $\exp(-i\operatorname{area}(K))$. The curvature $i\,dx\wedge dy$ is not $0$, and the parallel transport around small discs is not the identity.
:::

% history

Ricci and Levi-Civita form from a covariant system of functions, with the help of the coefficients
of a quadratic differential form, a covariant system with one more index (Chapitre I, pp. 138–139
of {cite}`RicciLeviCivita1900`). They write that the algorithm of their absolute differential
calculus is contained in a remark of Christoffel from 1869 (p. 127 of
{cite}`RicciLeviCivita1900`). The remark is a theorem that gives the components of this new system
by the derivatives and the symbols that are named after Christoffel (§6, pp. 56–57 of
{cite}`Christoffel1869`). In the language of this page it is the covariant derivative of a
covariant tensor field for the Levi-Civita connection. Christoffel also has the components of the
curvature and their symmetries, among them the first Bianchi identity (§5, pp. 54–55 of
{cite}`Christoffel1869`).

In 1917 Levi-Civita defined parallel directions along a curve. He considers a Riemannian manifold
as a submanifold of a Euclidean space and demands that the derivative of the direction is
orthogonal to the submanifold (Section 2 of {cite}`LeviCivita1917`). Then he derives from this the
linear differential equation with the Christoffel symbols, which does not contain the ambient
space (Section 3 of {cite}`LeviCivita1917`), and shows that parallel transport preserves angles
(Section 6 of {cite}`LeviCivita1917`). The English translation of the paper
{cite:p}`LeviCivita1917` was used here.

Marle describes the next steps: Weyl used a connection in a less general setting, and around 1923
Élie Cartan introduced affine connections on manifolds and defined their curvature and their
torsion (Section 1 of {cite}`Marle2007`). Lee ascribes the structure equations in
{prf:ref}`prop-curvature-is-a-two-form`(2) and {prf:ref}`prop-rules-for-the-torsion`(2) to Élie
Cartan (pp. 113 and 222 of {cite}`Lee2018`). The paper of Cartan of 1923 was not available for
this page.

In a talk of 1950 Ehresmann defined connections in fibre bundles by a field of subspaces that are
complementary to the tangent spaces of the fibres, with the condition that curves in the base can
be lifted (no. 3, p. 157 of {cite}`Ehresmann1952`). He calls a connection integrable if this field
is completely integrable. He states that such a connection gives a homomorphism from the
fundamental group of the base to a group of transformations of the fibre, and that the bundle is
determined by this homomorphism (no. 3, p. 158 of {cite}`Ehresmann1952`). For vector bundles this
is the situation of {prf:ref}`thm-flat-connections`(2).

Koszul's lectures of 1960 define a derivation law in a module over a commutative algebra by the
rules in {prf:ref}`def-connection-on-a-vector-bundle`, with the sections of a vector bundle as the
main case. They contain the curvature, the torsion, both Bianchi identities, and the Levi-Civita
connection in this algebraic form (Sections 1.2–1.12 of {cite}`Koszul1960`), and they derive the
rules from a connection on a principal bundle (Section 5.6 of {cite}`Koszul1960`). For principal
bundles they also prove that a connection is flat if and only if near every point it has a section
along which the connection form is zero, and that over a simply connected base such a section
exists on the whole base (Section 3.6, Theorems 5 and 6, pp. 43–45 of {cite}`Koszul1960`). Lee
uses the same definition and mentions the name Koszul connection (p. 89 of {cite}`Lee2018`).
Milnor and Stasheff define a connection as a map from the sections of a complex vector bundle to
the one-forms with values in the bundle (Appendix C of {cite}`MilnorStasheff1974`), and so does
Husemoller (Chapter 19, Section 2 of {cite}`Husemoller1994`). Kolář, Michor, and Slovák begin with
subspaces of the tangent spaces of the total space, as Ehresmann does, and obtain the covariant
derivative from them (11.11 and 11.12, p. 110 of {cite}`KolarMichorSlovak1993`). Do Carmo treats
the tangent bundle (Chapter 2 of {cite}`DoCarmo1992`), and his curvature has the opposite sign
(Chapter 4, Definition 2.1, p. 89 of {cite}`DoCarmo1992`).

% formalisation-note

Covariant derivatives on vector bundles were added to Mathlib by Patrick Massot, Michael Rothgang, and Heather Macbeth. They are in the folder `Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative`. The definition is in `Basic.lean`, the torsion in `Torsion.lean`, compatible connections in `Metric.lean`, and the existence and uniqueness of the Levi-Civita connection in `LeviCivita.lean`. This is continued in Tau Ceti, by the Tau Ceti contributors, in the folder `TauCeti/Geometry/Manifold/VectorBundle/CovariantDerivative`. It contains the existence of connections, the induced connections, and the derivative along maps, for all real bundles. The subfolder `Curvature` contains the curvature, both Bianchi identities, and the local parallel frames of flat connections.

Parallel transport along an arbitrary curve was not found in the two libraries. For connections that are compatible with a metric, Tau Ceti has the uniqueness of parallel fields along any curve, and it has parallel fields along geodesics. The dependence of the parallel transport on the homotopy class, for flat connections, was not found either.
