(sec-splitting-of-a-hyperbolic-set)=
# The splitting of a hyperbolic set

The splitting of a hyperbolic set of a diffeomorphism consists of the stable subspaces of the tangent spaces, which the iterates of the
derivative contract exponentially, and of the unstable subspaces, which the iterates of its inverse contract exponentially. These subspaces
depend continuously on the point, although the definition of a hyperbolic set does not require it. Consequently their dimensions are locally
constant, and the angle between the two subspaces, at the points where neither of them is $0$, is bounded from below by a positive number.

For example, let $f$ be the diffeomorphism of the circle $\mathbb{R}/\mathbb{Z}$ that is given by $x\mapsto x+\frac1{4\pi}\sin(2\pi x)$. It
has the fixed points $0$ and $\frac12$, with the derivatives $\frac32$ and $\frac12$, and the two points together form a hyperbolic set. The
unstable subspace has dimension $1$ at the first point and dimension $0$ at the second one. On a connected hyperbolic set the dimensions are
constant.

This page contains, as its main results, the theorem that the stable vectors of a hyperbolic set form a closed subset of the tangent bundle,
and so do the unstable vectors ({prf:ref}`thm-stable-and-unstable-bundles-are-closed`), from which the continuity of the splitting follows
({prf:ref}`thm-continuity-of-the-hyperbolic-splitting`); a common bound for the projections onto the two subspaces
({prf:ref}`thm-bounded-projections-of-the-hyperbolic-splitting`); the extension of a hyperbolic splitting over a set to the closure of the
set ({prf:ref}`thm-hyperbolic-splitting-over-the-closure`); the existence of adapted metrics, for which the stable vectors are contracted by
the first power of the derivative and the unstable vectors by the first power of its inverse ({prf:ref}`thm-adapted-metric`); and the
theorem that an Anosov diffeomorphism of a manifold of positive dimension has stable and unstable vectors other than $0$ at every point
({prf:ref}`thm-stable-and-unstable-directions-of-anosov-diffeomorphisms`).

It also contains a criterion for the continuity of families of complementary subspaces of the fibres of a vector bundle
({prf:ref}`thm-complementary-families-of-subspaces`), its converse and the existence of local bases
({prf:ref}`prop-local-bases-of-complementary-families`), and its consequence for the dimensions
({prf:ref}`cor-dimensions-of-complementary-families`); the definition of the stable and the unstable bundle
({prf:ref}`def-stable-and-unstable-bundle`); the continuity of the tangent map of a continuously differentiable map
({prf:ref}`lem-continuity-of-the-tangent-map`); local bases of the stable and the unstable subspaces, by which the two bundles are vector
bundles if the dimensions are constant ({prf:ref}`cor-local-bases-of-the-hyperbolic-splitting`); and the fact that the dimensions of the
stable and the unstable subspaces are locally constant ({prf:ref}`cor-dimensions-of-the-stable-and-unstable-subspaces`).

**Conventions.** The conventions are those of [](#sec-hyperbolic-sets). For a set $\Lambda\subseteq M$ let $TM|_\Lambda$ be the restriction
of the tangent bundle $TM\to M$ to $\Lambda$ ({prf:ref}`def-pullback-bundle`(2)). It is a vector bundle over $\Lambda$ by
{prf:ref}`prop-pullback-vector-bundles`(1), applied to the inclusion $\Lambda\to M$, and a continuous Riemannian metric on $M$ restricts to
a Riemannian metric on $TM|_\Lambda$. The elements of $TM$ are the pairs $(x,v)$ with $x\in M$ and $v\in T_xM$. If a vector space is a
direct sum $V\oplus W$, then the *projection onto $V$ along $W$* is the linear map $v+w\mapsto v$ for $v\in V$ and $w\in W$.

(sec-sh-complementary-families)=
## Complementary families of subspaces

Let the fibres of a vector bundle be direct sums of two subspaces. The two families of subspaces may depend on the point in an irregular
way. The following theorem says that they depend continuously on it if each of the two families forms a closed set. The converse holds as
well ({prf:ref}`prop-local-bases-of-complementary-families`). The theorem gives the continuity of a hyperbolic splitting, because the stable
and the unstable vectors are described by inequalities between continuous functions.

:::{prf:theorem} Complementary families of subspaces
:label: thm-complementary-families-of-subspaces

Let $p\colon E\to B$ be a real vector bundle of finite rank. For every $b\in B$ let $V_b$ and $W_b$ be linear subspaces of $E_b$ with
$E_b=V_b\oplus W_b$, and let $P_b\colon E_b\to E_b$ be the projection onto $V_b$ along $W_b$. If the sets $V=\bigcup_{b\in B}V_b$ and
$W=\bigcup_{b\in B}W_b$ are closed in $E$, then the map $P\colon E\to E$ that agrees with $P_b$ on $E_b$ for every $b\in B$ is a
homomorphism of vector bundles.
:::

:::{prf:proof}
Let $h$ be an element of the atlas of $p$ over an open set $O$, let $F$ be the fibre of $p$, and for $b\in O$ let $\hat h_b\colon E_b\to F$
be the restriction of $\hat h$ to $E_b$ and let $A_b=\hat h_b\circ P_b\circ\hat h_b^{-1}$, a linear map $F\to F$. We show that
$b\mapsto A_b$ is a continuous map $O\to\mathcal{L}(F)$. By {prf:ref}`prop-vector-bundle-homomorphisms`(1) this implies the claim. Let

$$
\begin{aligned}
Z=\{(b,t,A)\in O\times\mathbb{R}\times\mathcal{L}(F):{}&h^{-1}(b,Aa)\in V\text{ and}\\
&h^{-1}(b,ta-Aa)\in W\text{ for every }a\in F\}.
\end{aligned}
$$

For a fixed $a\in F$ the maps $(b,t,A)\mapsto h^{-1}(b,Aa)$ and $(b,t,A)\mapsto h^{-1}(b,ta-Aa)$ to $E$ are continuous. So $Z$ is closed. A
triple $(b,t,A)$ belongs to $Z$ if and only if $A=tA_b$, because for $e=h^{-1}(b,a)$ the only decomposition of $te$ into an element of $V_b$
and an element of $W_b$ is $te=tP_be+(te-tP_be)$. Let

$$
K=\{(t,A)\in\mathbb{R}\times\mathcal{L}(F):t\geq0,\ t+\|A\|=1\}.
$$

This is a closed and bounded subset of a vector space of finite dimension, and so it is compact ({prf:ref}`thm-finite-dimensional-norms` and
{prf:ref}`thm-heine-borel`(3)). For $b\in O$ let $r_b=1+\|A_b\|$. The pair $(r_b^{-1},r_b^{-1}A_b)$ is the only element $(t,A)$ of $K$ with
$(b,t,A)\in Z$, because $A=tA_b$ and $t+\|A\|=1$ give $tr_b=1$. So the map $O\to K$, $b\mapsto(r_b^{-1},r_b^{-1}A_b)$, has the closed graph
$Z\cap(O\times K)$, and it is continuous by {prf:ref}`prop-closed-graph`(1). Since $r_b^{-1}>0$, also $b\mapsto A_b$ is continuous.
:::

For one family of subspaces, closedness does not imply continuity. In the product bundle $\mathbb{R}\times\mathbb{R}\to\mathbb{R}$ let
$V_0=\mathbb{R}$ and $V_b=0$ for $b\neq0$. The union of these subspaces is closed, but the dimension of $V_b$ is not constant near $0$. The
union of the complementary subspaces $W_0=0$ and $W_b=\mathbb{R}$ for $b\neq0$ is not closed.

:::{prf:proposition} Local bases of complementary families
:label: prop-local-bases-of-complementary-families

Let $p\colon E\to B$ be a real vector bundle of finite rank $m$. For every $b\in B$ let $V_b$ and $W_b$ be linear subspaces of $E_b$ with
$E_b=V_b\oplus W_b$, and let $P\colon E\to E$ be the map that agrees on $E_b$ with the projection onto $V_b$ along $W_b$ for every $b\in B$.
The following conditions are equivalent.

- (a) The map $P$ is a homomorphism of vector bundles.
- (b) Every point of $B$ belongs to an open set $O$ for which there are a number $k\in\{0,\dots,m\}$ and sections $s_1,\dots,s_m$ of $p$
  over $O$ such that for every $b\in O$ the vectors $s_1(b),\dots,s_k(b)$ are a basis of $V_b$ and the vectors $s_{k+1}(b),\dots,s_m(b)$ are
  a basis of $W_b$.

In this case the sets $V=\bigcup_{b\in B}V_b$ and $W=\bigcup_{b\in B}W_b$ are closed in $E$.
:::

:::{prf:proof}
Let (a) hold. Let $b_0\in B$, let $h$ be an element of the atlas of $p$ over an open set $O$ with $b_0\in O$, and let $e_1,\dots,e_m$ be a
basis of $E_{b_0}$ with $e_1,\dots,e_k\in V_{b_0}$ and $e_{k+1},\dots,e_m\in W_{b_0}$. For $b\in O$ let $c_i(b)=h^{-1}(b,\hat h(e_i))$. We
put $s_i(b)=P(c_i(b))$ for $i\leq k$ and $s_i(b)=c_i(b)-P(c_i(b))$ for $i>k$. Since $P$ is continuous
({prf:ref}`prop-vector-bundle-homomorphisms`(2)), these are sections of $p$ over $O$ ({prf:ref}`prop-vector-bundle-fibres`(4)), and
$s_i(b_0)=e_i$. By {prf:ref}`prop-vector-bundle-frames`(3) we may assume, after replacing $O$ by a smaller open set that contains $b_0$,
that $s_1(b),\dots,s_m(b)$ is a basis of $E_b$ for every $b\in O$. We have $s_i(b)\in V_b$ for $i\leq k$ and $s_i(b)\in W_b$ for $i>k$. So
$\dim V_b\geq k$ and $\dim W_b\geq m-k$. The sum of the two dimensions is $m$, and so both are equalities. This proves (b).

Let (b) hold, and let $O$, $k$, and $s_1,\dots,s_m$ be as in (b). By {prf:ref}`prop-vector-bundle-frames`(1) the coefficients
$t_1,\dots,t_m$ of $e=t_1s_1(b)+\dots+t_ms_m(b)$ are continuous functions of $e\in p^{-1}(O)$. The set $V\cap p^{-1}(O)$ is given by the
equations $t_i=0$ for $i>k$, and $W\cap p^{-1}(O)$ by the equations $t_i=0$ for $i\leq k$. So both are closed in $p^{-1}(O)$. The open sets
$p^{-1}(O)$ cover $E$, and hence $V$ and $W$ are closed. By {prf:ref}`thm-complementary-families-of-subspaces` this implies (a).
:::

:::{prf:corollary} Dimensions of complementary families
:label: cor-dimensions-of-complementary-families

Let $p\colon E\to B$ be a real vector bundle of finite rank, and for every $b\in B$ let $V_b$ and $W_b$ be linear subspaces of $E_b$ with
$E_b=V_b\oplus W_b$. If the sets $\bigcup_{b\in B}V_b$ and $\bigcup_{b\in B}W_b$ are closed in $E$, then the functions $b\mapsto\dim V_b$
and $b\mapsto\dim W_b$ are locally constant on $B$.
:::

:::{prf:proof}
By {prf:ref}`thm-complementary-families-of-subspaces` the projections onto $V_b$ along $W_b$ form a homomorphism of vector bundles. So
condition (b) of {prf:ref}`prop-local-bases-of-complementary-families` holds, and on the set $O$ in this condition the two dimensions have
the constant values $k$ and $m-k$, where $m$ is the rank of $p$.
:::

(sec-sh-bundles)=
## The stable and the unstable bundle

:::{prf:definition} Stable bundle, unstable bundle
:label: def-stable-and-unstable-bundle

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, and let $E^s_x$ and $E^u_x$ be a
hyperbolic splitting of $f$ over a set $\Lambda$. The sets

$$
\begin{aligned}
E^s_\Lambda&=\{(x,v)\in TM:x\in\Lambda,\ v\in E^s_x\},\\
E^u_\Lambda&=\{(x,v)\in TM:x\in\Lambda,\ v\in E^u_x\}
\end{aligned}
$$

are the *stable bundle* and the *unstable bundle* of the splitting.
:::

The two bundles are subsets of $TM$, on which the powers of $f$ act by their derivatives. This action is continuous.

:::{prf:lemma} Continuity of the tangent map
:label: lem-continuity-of-the-tangent-map

Let $h\colon M\to N$ be a continuously differentiable map of smooth manifolds. The map $TM\to TN$, $(x,v)\mapsto(h(x),Dh(x)v)$, is
continuous. It is called the *tangent map* of $h$.
:::

:::{prf:proof}
Let $m$ and $n$ be the dimensions of $M$ and $N$, and let $\varphi\colon W\to\varphi(W)$ and $\psi\colon W'\to\psi(W')$ be charts of $M$ and
$N$ with $h(W)\subseteq W'$. Since $h$ is continuous, the domains $W$ of such charts cover $M$ ({prf:ref}`prop-maximal-smooth-atlas`(4)). By
{prf:ref}`thm-tangent-bundle-manifold`(1) the maps $(x,v)\mapsto(\varphi(x),v_\varphi)$ and $(y,w)\mapsto(\psi(y),w_\psi)$ are charts of
$TM$ and $TN$. Their domains are the sets of the tangent vectors at the points of $W$ and of $W'$, and the images are
$\varphi(W)\times\mathbb{R}^m$ and $\psi(W')\times\mathbb{R}^n$. Let $G=\psi\circ h\circ\varphi^{-1}$. By
{prf:ref}`def-continuously-differentiable-manifolds` the map $G$ is continuously differentiable, and $(Dh(x)v)_\psi=DG(\varphi(x))v_\varphi$
for $x\in W$ and $v\in T_xM$. So in these charts the map $(x,v)\mapsto(h(x),Dh(x)v)$ is $(a,u)\mapsto(G(a),DG(a)u)$, and this is continuous,
because $G$ and $DG$ are. The domains of the charts of $TM$ that we have used are open and cover $TM$.
:::

If $h$ is smooth, then its tangent map is smooth as well ({prf:ref}`prop-tangent-map-smooth`(1)).

For an arbitrary diffeomorphism a limit of tangent vectors with bounded forward orbits need not have a bounded forward orbit. In
{prf:ref}`ex-hyperbolic-sets`(3) all tangent vectors at the points $x+\mathbb{Z}$ with $0<x<\frac12$ have bounded forward orbits, but at the
point $0+\mathbb{Z}$ only the vector $0$ has one. The following theorem describes the stable vectors of a hyperbolic splitting by
inequalities with constants that are the same for all vectors and all points, and such inequalities are preserved under limits.

:::{prf:theorem} The stable and the unstable bundle are closed
:label: thm-stable-and-unstable-bundles-are-closed

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, and let $E^s_x$ and $E^u_x$ be a
hyperbolic splitting of $f$ over a set $\Lambda$, with the constant $C$ and the rate $\lambda$.

1. For every $x\in\Lambda$

   $$
   E^s_x=\{v\in T_xM:\|Df^n(x)v\|\leq C\lambda^n\|v\|\text{ for every }n\geq0\}.
   $$

1. If $\Lambda$ is closed in $M$, then $E^s_\Lambda$ and $E^u_\Lambda$ are closed subsets of $TM$.
:::

:::{prf:proof}
(1) The vectors in $E^s_x$ satisfy the inequalities by {prf:ref}`def-hyperbolic-splitting`. If $v$ satisfies them, then the numbers
$\|Df^n(x)v\|$ with $n\geq0$ are bounded by $C\|v\|$, and $v\in E^s_x$ by {prf:ref}`thm-stable-and-unstable-vectors`(1).

(2) By (1) the set $E^s_\Lambda$ is the intersection of the inverse image of $\Lambda$ under the continuous projection $TM\to M$ with the
sets $\{(x,v)\in TM:\|Df^n(x)v\|\leq C\lambda^n\|v\|\}$ for $n\geq0$. The tangent map of $f^n$ is continuous
({prf:ref}`lem-continuity-of-the-tangent-map`), and so is the norm on $TM$ ({prf:ref}`prop-riemannian-metric-continuity`(2)). So all these
sets are closed. By {prf:ref}`prop-hyperbolic-sets-of-inverses-and-powers`(1) the set $E^u_\Lambda$ is the stable bundle of a hyperbolic
splitting of $f^{-1}$, and so it is closed as well.
:::

If $E^s_\Lambda$ or $E^u_\Lambda$ is closed, then so is $\Lambda$, because $\Lambda$ is the inverse image of this set under the zero section
$x\mapsto(x,0)$.

:::{prf:theorem} Continuity of the hyperbolic splitting
:label: thm-continuity-of-the-hyperbolic-splitting

Let $\Lambda$ be a hyperbolic set of a $C^1$ diffeomorphism $f\colon M\to M$ of a smooth manifold with a continuous Riemannian metric, and
for $x\in\Lambda$ let $P^s_x\colon T_xM\to T_xM$ be the projection onto $E^s_x$ along $E^u_x$. The map
$P^s\colon TM|_\Lambda\to TM|_\Lambda$, $(x,v)\mapsto(x,P^s_xv)$, is a homomorphism of vector bundles. In particular it is continuous.
:::

:::{prf:proof}
The set $\Lambda$ is compact, and so it is closed in the Hausdorff space $M$ ({prf:ref}`thm-compact-sets-hausdorff`(2)). By
{prf:ref}`thm-stable-and-unstable-bundles-are-closed`(2) the sets $E^s_\Lambda$ and $E^u_\Lambda$ are closed in $TM$, and hence in
$TM|_\Lambda$. So the first claim is {prf:ref}`thm-complementary-families-of-subspaces` for the vector bundle $TM|_\Lambda\to\Lambda$.
Homomorphisms of vector bundles are continuous ({prf:ref}`prop-vector-bundle-homomorphisms`(2)).
:::

The projection onto $E^u_x$ along $E^s_x$ is $v\mapsto v-P^s_xv$, and so it depends continuously on $x$ as well.

The continuity of the splitting can also be expressed by bases of the two subspaces that depend continuously on the point. The bases exist
near every point.

:::{prf:corollary} Local bases of the stable and the unstable subspaces
:label: cor-local-bases-of-the-hyperbolic-splitting

Let $\Lambda$ be a hyperbolic set of a $C^1$ diffeomorphism $f\colon M\to M$ of a smooth manifold of dimension $m$ with a continuous
Riemannian metric.

1. Every point of $\Lambda$ belongs to a set $O$ that is open in $\Lambda$ and for which there are a number $k\in\{0,\dots,m\}$ and sections
   $e_1,\dots,e_m$ of $TM|_\Lambda$ over $O$ such that for every $x\in O$ the vectors $e_1(x),\dots,e_k(x)$ are a basis of $E^s_x$ and the
   vectors $e_{k+1}(x),\dots,e_m(x)$ are a basis of $E^u_x$.
1. If there is a number $k\in\{0,\dots,m\}$ with $\dim E^s_x=k$ for all $x\in\Lambda$, then the projections $E^s_\Lambda\to\Lambda$ and
   $E^u_\Lambda\to\Lambda$ are real vector bundles of the ranks $k$ and $m-k$, where $E^s_\Lambda$ and $E^u_\Lambda$ have the subspace
   topologies of $TM$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-continuity-of-the-hyperbolic-splitting` the vector bundle $TM|_\Lambda\to\Lambda$ with the subspaces $E^s_x$ and
$E^u_x$ satisfies condition (a) of {prf:ref}`prop-local-bases-of-complementary-families`. Condition (b) of this proposition is the claim.

(2) Let $O$ be a set as in (1) that is not empty, with the sections $e_1,\dots,e_m$. The number in (1) is then $k$. By
{prf:ref}`prop-vector-bundle-frames`(1) the map

$$
\Bigl(x,\sum_{i=1}^mt_ie_i(x)\Bigr)\mapsto\bigl(x,(t_1,\dots,t_m)\bigr)\qquad(x\in O,\ t_1,\dots,t_m\in\mathbb{R})
$$

is a linear local trivialisation of $TM|_\Lambda$ over $O$. In particular it is a homeomorphism from the set of the tangent vectors at the
points of $O$ onto $O\times\mathbb{R}^m$. It maps the vectors in $E^s_\Lambda$ at the points of $O$ onto $O\times(\mathbb{R}^k\times\{0\})$
and those in $E^u_\Lambda$ onto $O\times(\{0\}\times\mathbb{R}^{m-k})$. So its restrictions to these two sets are linear local
trivialisations of $E^s_\Lambda\to\Lambda$ and of $E^u_\Lambda\to\Lambda$ over $O$, with the fibres $\mathbb{R}^k$ and $\mathbb{R}^{m-k}$.
By (1) the sets $O$ cover $\Lambda$, and {prf:ref}`prop-linear-coordinate-changes`(2) gives the claim.
:::

:::{prf:corollary} Dimensions of the stable and the unstable subspaces
:label: cor-dimensions-of-the-stable-and-unstable-subspaces

Let $\Lambda$ be a hyperbolic set of a $C^1$ diffeomorphism $f\colon M\to M$ of a smooth manifold with a continuous Riemannian metric. The
functions $x\mapsto\dim E^s_x$ and $x\mapsto\dim E^u_x$ are locally constant on $\Lambda$. In particular they are constant if $\Lambda$ is
connected.
:::

:::{prf:proof}
The compact set $\Lambda$ is closed in $M$ ({prf:ref}`thm-compact-sets-hausdorff`(2)). By
{prf:ref}`thm-stable-and-unstable-bundles-are-closed`(2) we may apply {prf:ref}`cor-dimensions-of-complementary-families` to the vector
bundle $TM|_\Lambda\to\Lambda$. The last claim is {prf:ref}`prop-locally-constant-connected`(1).
:::

The two dimensions are also constant along every orbit, because $Df(x)$ maps $E^s_x$ bijectively onto $E^s_{f(x)}$. If $M$ is connected,
they are constant for every Anosov diffeomorphism of $M$.

In a vector space with an inner product, two complementary subspaces can form a very small angle, and then the projection onto one of them
along the other has a large norm. By the following theorem the angles between $E^s_x$ and $E^u_x$ do not become arbitrarily small on a
hyperbolic set.

:::{prf:theorem} Bounded projections
:label: thm-bounded-projections-of-the-hyperbolic-splitting

Let $\Lambda$ be a hyperbolic set of a $C^1$ diffeomorphism $f\colon M\to M$ of a smooth manifold with a continuous Riemannian metric. For
$x\in\Lambda$ let $P^s_x$ be the projection of $T_xM$ onto $E^s_x$ along $E^u_x$, and $P^u_x$ the projection onto $E^u_x$ along $E^s_x$.
There is a number $D>0$ with the following properties.

1. For all $x\in\Lambda$ and $v\in T_xM$ we have $\|P^s_xv\|\leq D\|v\|$ and $\|P^u_xv\|\leq D\|v\|$.
1. For all $x\in\Lambda$, $v\in E^s_x$, and $w\in E^u_x$ we have $\|v\|\leq D\|v+w\|$ and $\|w\|\leq D\|v+w\|$.
:::

:::{prf:proof}
Let $x_0\in\Lambda$, and let $\varphi$ be a chart of $M$ at $x_0$. By {prf:ref}`prop-riemannian-metric-comparison`(2) there are $c>0$ and an
open neighbourhood $O$ of $x_0$ in the domain of $\varphi$ with $c^{-1}\|v\|\leq|v_\varphi|\leq c\|v\|$ for all $x\in O$ and $v\in T_xM$. By
{prf:ref}`thm-continuity-of-the-hyperbolic-splitting` there is a continuous map $x\mapsto A_x$ from $\Lambda\cap O$ to the space of linear
maps of $\mathbb{R}^m$, where $m=\dim M$, with $(P^s_xv)_\varphi=A_xv_\varphi$. After a change of $O$ we may assume that the norms $\|A_x\|$
for $x\in\Lambda\cap O$ are bounded by a number $a$. Then $\|P^s_xv\|\leq c^2a\|v\|$ for all $x\in\Lambda\cap O$ and $v\in T_xM$. Finitely
many of these neighbourhoods cover the compact set $\Lambda$. So there is $D_0>0$ with $\|P^s_xv\|\leq D_0\|v\|$ for all $x\in\Lambda$ and
$v\in T_xM$. Since $P^u_xv=v-P^s_xv$, the number $D=1+D_0$ satisfies (1). For $v\in E^s_x$ and $w\in E^u_x$ we have $v=P^s_x(v+w)$ and
$w=P^u_x(v+w)$, and (2) follows.
:::

A hyperbolic splitting is defined for every set $\Lambda$ with $f(\Lambda)=\Lambda$, for example for a single orbit. The estimates pass to
the limit points of such a set.

:::{prf:theorem} Extension to the closure
:label: thm-hyperbolic-splitting-over-the-closure

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, and let $\Lambda\subseteq M$ be a
set with $f(\Lambda)=\Lambda$ over which $f$ has a hyperbolic splitting with the constant $C$ and the rate $\lambda$. Then
$f(\overline\Lambda)=\overline\Lambda$, and there is exactly one hyperbolic splitting of $f$ over the closure $\overline\Lambda$. It has the
constant $C$ and the rate $\lambda$, and it agrees with the given splitting at the points of $\Lambda$. In particular, if $\overline\Lambda$
is compact, then it is a hyperbolic set of $f$.
:::

:::{prf:proof}
Since $f$ is a homeomorphism, $f(\overline\Lambda)=\overline\Lambda$. The uniqueness of the splitting over $\overline\Lambda$, and its
agreement with the given one, follow from {prf:ref}`cor-uniqueness-of-the-hyperbolic-splitting`. It remains to construct it. For
$x\in\overline\Lambda$ let

$$
\begin{aligned}
G^s_x&=\Bigl\{v\in T_xM:\sup_{n\geq0}\|Df^n(x)v\|<\infty\Bigr\},\\
G^u_x&=\Bigl\{v\in T_xM:\sup_{n\geq0}\|Df^{-n}(x)v\|<\infty\Bigr\}.
\end{aligned}
$$

These are linear subspaces of $T_xM$. The numbers $\|Df^n(f(x))Df(x)v\|$ for $n\geq0$ are the numbers $\|Df^n(x)v\|$ for $n\geq1$, and so
$Df(x)G^s_x=G^s_{f(x)}$. In the same way $Df(x)G^u_x=G^u_{f(x)}$. We show that $T_xM=G^s_x\oplus G^u_x$, with the estimates of
{prf:ref}`def-hyperbolic-splitting`(iii).

Fix $x\in\overline\Lambda$, and let $m=\dim M$. The space $M$ is metrizable ({prf:ref}`prop-smooth-manifold-topology`(4)). So there is a
sequence of points $x_j\in\Lambda$ with $x_j\to x$, and we may assume that $\dim E^s_{x_j}$ is the same number $k$ for every $j$. By
{prf:ref}`prop-orthonormal-frames`(2) there is a linear local trivialisation $h$ of $TM$ with fibre $\mathbb{R}^m$ over an open set that
contains $x$ such that $\hat h$ preserves the inner products of the tangent spaces at the points of this set, and we may assume that this
set contains all points $x_j$. Let $a_{j,1},\dots,a_{j,k}$ be an orthonormal basis of $\hat h(E^s_{x_j})$ and $a_{j,k+1},\dots,a_{j,m}$ an
orthonormal basis of $\hat h(E^u_{x_j})$. These are unit vectors of $\mathbb{R}^m$, and by {prf:ref}`thm-heine-borel`(3) we may assume,
after passing to a subsequence, that $a_{j,i}$ converges to a vector $a_i$ for every $i$. The vectors $a_1,\dots,a_k$ are orthonormal, and
so are $a_{k+1},\dots,a_m$. Let $S$ be the subspace of $T_xM$ that is spanned by $h^{-1}(x,a_1),\dots,h^{-1}(x,a_k)$, and let $U$ be the
subspace that is spanned by $h^{-1}(x,a_{k+1}),\dots,h^{-1}(x,a_m)$. Then $\dim S=k$ and $\dim U=m-k$. A vector
$v=\sum_{i\leq k}t_ih^{-1}(x,a_i)$ in $S$ is the limit in $TM$ of the vectors $v_j=\sum_{i\leq k}t_ih^{-1}(x_j,a_{j,i})\in E^s_{x_j}$. The
numbers $\|Df^n(x_j)v_j\|$ converge to $\|Df^n(x)v\|$ for every $n\in\mathbb{Z}$, because the tangent map of $f^n$ and the norm on $TM$ are
continuous ({prf:ref}`lem-continuity-of-the-tangent-map` and {prf:ref}`prop-riemannian-metric-continuity`(2)). So
{prf:ref}`def-hyperbolic-splitting`(iii) and {prf:ref}`prop-lower-bounds-on-a-hyperbolic-splitting` for the vectors $v_j$ give

$$
\|Df^n(x)v\|\leq C\lambda^n\|v\|\quad\text{and}\quad\|v\|\leq C\lambda^n\|Df^{-n}(x)v\|\qquad(v\in S,\ n\geq0).
$$

In the same way

$$
\|Df^{-n}(x)v\|\leq C\lambda^n\|v\|\quad\text{and}\quad\|v\|\leq C\lambda^n\|Df^n(x)v\|\qquad(v\in U,\ n\geq0).
$$

The first inequalities say that $S\subseteq G^s_x$ and $U\subseteq G^u_x$. By the second ones a vector in $S\cap G^u_x$ is $0$, and so is a
vector in $U\cap G^s_x$. In particular $S\cap U=0$, and since $\dim S+\dim U=m$, we have $T_xM=S\oplus U$. Let $v\in G^s_x$, and let $v=s+u$
with $s\in S$ and $u\in U$. Then $u=v-s\in U\cap G^s_x$, and so $u=0$. Hence $G^s_x=S$, and in the same way $G^u_x=U$. So
$T_xM=G^s_x\oplus G^u_x$, and the first inequalities are the estimates that we need.
:::

It follows that for every hyperbolic splitting, whether or not $\Lambda$ is compact, the projections onto the stable subspaces depend
continuously on $x\in\Lambda$, the two subspaces have local bases, and the dimensions are locally constant. Indeed the stable and the
unstable bundle over $\overline\Lambda$ are closed by {prf:ref}`thm-stable-and-unstable-bundles-are-closed`(2), and
{prf:ref}`thm-complementary-families-of-subspaces`, {prf:ref}`prop-local-bases-of-complementary-families`, and
{prf:ref}`cor-dimensions-of-complementary-families` apply to the vector bundle $TM|_{\overline\Lambda}$.

(sec-sh-adapted-metrics)=
## Adapted metrics

If the constant $C$ of a hyperbolic splitting is greater than $1$, then the first powers of the derivative may expand some stable vectors.
For example, let $A$ be the linear map of $\mathbb{R}^2$ whose matrix has the rows $(\frac12,1)$ and $(0,\frac12)$. All vectors are stable
at the fixed point $0$, but $A$ maps $(0,1)$ to $(1,\frac12)$, whose Euclidean norm is greater than $1$. The constant depends on the metric,
and there are metrics for which it is $1$. They are called *adapted metrics*.

:::{prf:theorem} Adapted metrics
:label: thm-adapted-metric

Let $\Lambda$ be a hyperbolic set of a $C^1$ diffeomorphism $f\colon M\to M$ of a smooth manifold with a continuous Riemannian metric, let
$\lambda$ be a rate of its splitting, and let $\lambda<\mu<1$. There is a smooth Riemannian metric on $M$ in the sense of
{prf:ref}`def-riemannian-manifold` whose norms $|v|$ satisfy

$$
|Df(x)v|\leq\mu|v|\ \text{ for }v\in E^s_x,\qquad|Df^{-1}(x)v|\leq\mu|v|\ \text{ for }v\in E^u_x
$$

for every $x\in\Lambda$. So for this metric the splitting has the constant $1$ and the rate $\mu$.
:::

:::{prf:proof}
Let $C$ be a constant of the splitting for the rate $\lambda$ and the given continuous Riemannian metric $\langle\cdot,\cdot\rangle$. We
choose $\mu_0$ with $\lambda<\mu_0<\mu$ and $N\geq1$ with $C\lambda^N\leq\mu_0^N$. For $x\in\Lambda$ and $v\in T_xM$ let $v=v^s+v^u$ with
$v^s\in E^s_x$ and $v^u\in E^u_x$, and for $v,w\in T_xM$ let

$$
\langle v,w\rangle'=\sum_{j=0}^{N-1}\mu_0^{-2j}\Bigl(\langle Df^j(x)v^s,Df^j(x)w^s\rangle+\langle Df^{-j}(x)v^u,Df^{-j}(x)w^u\rangle\Bigr).
$$

The terms with $j=0$ show that this is an inner product on $T_xM$. By {prf:ref}`thm-continuity-of-the-hyperbolic-splitting` the maps
$v\mapsto v^s$ and $v\mapsto v^u$ are continuous on $TM|_\Lambda$, and so are the tangent maps of the powers of $f$
({prf:ref}`lem-continuity-of-the-tangent-map`) and the given metric. So $\langle\cdot,\cdot\rangle'$ is continuous, and by
{prf:ref}`prop-riemannian-metric-continuity`(3) it is a Riemannian metric on the vector bundle $TM|_\Lambda$. Let $\|v\|'$ be its norms. For
$x\in\Lambda$ and $v\in E^s_x$ we have $Df(x)v\in E^s_{f(x)}$ and

$$
\begin{aligned}
\|Df(x)v\|'^2&=\sum_{j=0}^{N-1}\mu_0^{-2j}\|Df^{j+1}(x)v\|^2=\mu_0^2\sum_{j=1}^N\mu_0^{-2j}\|Df^j(x)v\|^2\\
&=\mu_0^2\bigl(\|v\|'^2-\|v\|^2+\mu_0^{-2N}\|Df^N(x)v\|^2\bigr)\leq\mu_0^2\,\|v\|'^2,
\end{aligned}
$$

because $\|Df^N(x)v\|\leq C\lambda^N\|v\|\leq\mu_0^N\|v\|$. In the same way $\|Df^{-1}(x)v\|'\leq\mu_0\|v\|'$ for $v\in E^u_x$.

It remains to approximate this metric on $TM|_\Lambda$ by a smooth Riemannian metric on $M$. Let $r=(\mu/\mu_0)^{1/2}$, so that $r>1$, and
let $m=\dim M$. For every $p\in\Lambda$ we choose a chart $\varphi_p$ of $M$ at $p$ and the inner product $\beta_p$ on $\mathbb{R}^m$ with
$\beta_p(v_{\varphi_p},w_{\varphi_p})=\langle v,w\rangle'$ for $v,w\in T_pM$. By {prf:ref}`prop-riemannian-metric-comparison`(1), applied to
$TM|_\Lambda$, there is an open neighbourhood $O_p$ of $p$ in $M$, contained in the domain of $\varphi_p$, with

$$
r^{-2}\|v\|'^2\leq\beta_p(v_{\varphi_p},v_{\varphi_p})\leq r^2\|v\|'^2\qquad(x\in\Lambda\cap O_p,\ v\in T_xM).
$$

For every $p\in M\setminus\Lambda$ we choose a chart $\varphi_p$ at $p$ whose domain $O_p$ does not meet $\Lambda$, which is closed
({prf:ref}`thm-compact-sets-hausdorff`(2)), and we let $\beta_p$ be the Euclidean inner product. By {prf:ref}`thm-smooth-partition-of-unity`
there is a partition of unity $(\chi_p)_{p\in M}$ on $M$ that is subordinate to $(O_p)_{p\in M}$ and consists of smooth functions. For
$x\in M$ and $v,w\in T_xM$ let

$$
g_x(v,w)=\sum_{p\in M,\ \chi_p(x)>0}\chi_p(x)\,\beta_p(v_{\varphi_p},w_{\varphi_p}).
$$

This is an inner product on $T_xM$. Near every point only finitely many of the functions $\chi_p$ are not $0$, and coordinate vectors in two
charts correspond to each other under the derivatives of the transition maps, which are smooth. So $g$ is a smooth Riemannian metric on $M$.
Let $|v|$ be its norms. If $x\in\Lambda$ and $\chi_p(x)>0$, then $p\in\Lambda$. So $r^{-1}\|v\|'\leq|v|\leq r\|v\|'$ for $x\in\Lambda$ and
$v\in T_xM$. For $x\in\Lambda$ and $v\in E^s_x$ it follows that

$$
|Df(x)v|\leq r\|Df(x)v\|'\leq r\mu_0\|v\|'\leq r^2\mu_0|v|=\mu|v| ,
$$

and in the same way $|Df^{-1}(x)v|\leq\mu|v|$ for $v\in E^u_x$. By induction the $n$-th powers of the derivative satisfy the estimates of
{prf:ref}`def-hyperbolic-splitting`(iii) with the constant $1$ and the rate $\mu$.
:::

A rate of a splitting is a rate for every continuous Riemannian metric ({prf:ref}`cor-hyperbolic-sets-and-the-metric`). So a number $\mu$
with $0<\mu<1$ for which there is a metric as in the theorem is itself a rate of the splitting, and the theorem gives such metrics for all
$\mu<1$ that are greater than the infimum of the rates.

(sec-sh-anosov)=
## Anosov diffeomorphisms

For a hyperbolic set one of the two subspaces can be $0$ at all points, for example for a fixed point at which all eigenvalues of the
derivative have an absolute value less than $1$. For an Anosov diffeomorphism of a manifold of positive dimension this is not possible.

:::{prf:theorem} Stable and unstable directions of Anosov diffeomorphisms
:label: thm-stable-and-unstable-directions-of-anosov-diffeomorphisms

Let $f\colon M\to M$ be an Anosov diffeomorphism of a compact smooth manifold of dimension $m\geq1$ with a continuous Riemannian metric.
Then $E^s_x\neq0$ and $E^u_x\neq0$ for every $x\in M$. In particular there is no Anosov diffeomorphism of a nonempty compact smooth manifold
of dimension $1$.
:::

:::{prf:proof}
Suppose that $E^u_x=0$ for some $x\in M$. The connected components of $M$ are open ({prf:ref}`prop-smooth-manifold-topology`(1)), and since
$M$ is compact, there are only finitely many of them. The homeomorphism $f$ permutes them. Let $M_1$ be the component that contains $x$.
There is $N\geq1$ with $f^N(M_1)=M_1$. For every $j$ the point $f^j(x)$ belongs to the component $f^j(M_1)$, and
$E^u_{f^j(x)}=Df^j(x)E^u_x=0$. The function $y\mapsto\dim E^u_y$ is locally constant on $M$
({prf:ref}`cor-dimensions-of-the-stable-and-unstable-subspaces`), and so it is constant on every component
({prf:ref}`prop-locally-constant-connected`(1)). Hence $E^u_y=0$ and $E^s_y=T_yM$ for all points $y$ of the components $f^j(M_1)$.

By {prf:ref}`thm-adapted-metric` there are $\mu<1$ and a smooth Riemannian metric on $M$ with $|Df(y)v|\leq\mu|v|$ for all $y\in M$ and
$v\in E^s_y$. So the restriction $g\colon M_1\to M_1$ of $f^N$ satisfies $|Dg(y)v|\leq\mu^N|v|$ for all $y\in M_1$ and $v\in T_yM$. The
component $M_1$ is open and closed in $M$, and so it is a compact connected Riemannian manifold. Let $d$ be its Riemannian distance. If
$\gamma$ is a piecewise continuously differentiable curve in $M_1$ from $y$ to $z$, then $g\circ\gamma$ is such a curve from $g(y)$ to
$g(z)$, and its length is at most $\mu^N\ell(\gamma)$. Hence $d(g(y),g(z))\leq\mu^Nd(y,z)$ for all $y,z\in M_1$. The distance $d$ gives the
topology of $M_1$ ({prf:ref}`thm-riemannian-manifold-distance`), and so the diameter $\delta$ of $M_1$ is a real number. Since $g$ is
surjective, $\delta\leq\mu^N\delta$. So $\delta=0$, and $M_1$ is a point. But $M_1$ is a nonempty open subset of $M$, and it contains an
open set that is homeomorphic to a ball of $\mathbb{R}^m$ with $m\geq1$ ({prf:ref}`prop-maximal-smooth-atlas`(4)). This is a contradiction,
and so $E^u_x\neq0$ for every $x\in M$.

The map $f^{-1}$ is an Anosov diffeomorphism whose unstable subspaces are the spaces $E^s_x$
({prf:ref}`prop-hyperbolic-sets-of-inverses-and-powers`(1)). So $E^s_x\neq0$ as well, and $m=\dim E^s_x+\dim E^u_x\geq2$ if $M$ is not
empty.
:::

In dimension $2$ the cat map is an Anosov diffeomorphism ({prf:ref}`ex-hyperbolic-sets`(1)). For the diffeomorphism of the circle in
{prf:ref}`ex-hyperbolic-sets`(3) the set of the two fixed points is a hyperbolic set on which $\dim E^s_x$ takes the two values $0$ and $1$.

% history

In a survey of 1967 Smale required the stable and the unstable subspaces of an Anosov diffeomorphism and of a hyperbolic set to depend
continuously on the point, and noted that their dimensions are locally constant on a hyperbolic set, but need not be constant (p. 759 and p.
776 of {cite}`Smale1967`). The survey reports that Anosov had examples which show that the Anosov diffeomorphisms of a compact manifold
would not form an open set of diffeomorphisms if the splitting were required to be smooth (p. 760 of {cite}`Smale1967`). In the book of
Arnold and Avez of 1968 the continuity is not a part of the definition of the diffeomorphisms of compact connected manifolds that are now
called Anosov diffeomorphisms. The book remarks that it is easy to show that the two subspaces are uniquely determined, that their
dimensions do not depend on the point, and that they depend continuously on it (Remark 13.4, p. 56 of {cite}`ArnoldAvez1968`). It requires
in the definition that the two subspaces are not $0$ (Definition 13.3, p. 55 of {cite}`ArnoldAvez1968`), and so does Godbillon's report of
November 1968 on the work of Anosov and Smale (Definition 5, p. 28 of {cite}`Godbillon1971`); compare
{prf:ref}`thm-stable-and-unstable-directions-of-anosov-diffeomorphisms`. For the hyperbolic sets of diffeomorphisms of compact manifolds the
continuity of a splitting that is only given at every point is an exercise in Shub's lectures of 1978 (Exercise 4.1, pp. 39–40 of
{cite}`Shub1978`). At the places cited here none of these works says who first proved the continuity.

For a linear map of a Euclidean space all of whose eigenvalues $\lambda_i$ satisfy $0<|\lambda_i|<1$, Smale's paper of 1963 on stable
manifolds gives a norm of the space for which the norm of the map is less than $1$ (Theorem 3.1, p. 102 of {cite}`Smale1963`). For vector
bundles Smale's survey of 1967 reports that Mather had shown how to choose the norms so that the constant of a contracting automorphism
becomes $1$ (p. 759 of {cite}`Smale1967`). A paper of Hirsch, Palis, Pugh, and Shub of 1970 uses a metric with this property in the
definition of compact hyperbolic sets of diffeomorphisms of compact manifolds, which it recalls from earlier works (p. 121 and Section 2, p.
123 of {cite}`HirschPalisPughShub1970`). Shub's lectures prove, also for compact manifolds, that there are a smooth Riemannian metric on the
manifold and a number $\sigma<1$ such that the derivative and its inverse contract the stable and the unstable vectors by a factor less than
$\sigma$ (Proposition 4.2, pp. 26–27 of {cite}`Shub1978`). The proof adds the squares of the norms of a vector and of its first $n-1$
images, for a large $n$. On this page the summands have weights, and this gives all factors that are greater than a rate of the splitting.

% formalisation-note

The results on the stable and the unstable bundle are formalised in Tau Ceti (by the Tau Ceti contributors), in the folder
`TauCeti/Dynamics/HyperbolicSet`. The bundles and their closedness are in `Closed.lean`, the local constancy of the dimensions is in
`Dimension.lean`, and the bounds for the projections are in `Projection.lean`. For manifolds that are modelled on spaces of infinite
dimension the closedness is proved there as well. The results on complementary subspaces of the fibres of a vector bundle are in the folder
`TauCeti/Topology/VectorBundle`. In `Complementary/Projection.lean` it is proved that, if both families are closed, the projections are
continuous in every linear local trivialisation and the dimensions are locally constant. In `ConstantRank.lean` it is proved that the images
and the kernels of a homomorphism of constant rank have local bases that depend continuously on the point, and in `Subbundle.lean` that a
family of subspaces with such local bases, all with the same number of elements, is a vector bundle with the subspace topology. That
families with such local bases are closed, the continuity of the splitting of a hyperbolic set and the existence of its local bases as
statements of their own, the extension to the closure, adapted metrics, and
{prf:ref}`thm-stable-and-unstable-directions-of-anosov-diffeomorphisms` were not found in these files. The continuity of the tangent map is
in Mathlib, in `Mathlib/Geometry/Manifold/ContMDiffMFDeriv.lean` (by Sébastien Gouëzel and Floris van Doorn).
