(sec-submersions-and-constant-rank)=
# Submersions and the constant rank theorem

A submersion is a smooth map between smooth manifolds whose derivative is surjective at every point. For example, the projection of a
product $M\times N$ onto $M$ is a submersion, and in suitable charts every submersion has the form
$(x_1,\dots,x_m)\mapsto(x_1,\dots,x_n)$ of such a projection. More generally, if the derivatives of a smooth map have the same rank at all
points, the map looks like a linear map of this rank in suitable charts. This page proves this constant rank theorem and derives from it
that submersions are open maps with smooth local sections, that bijective smooth maps of constant rank are diffeomorphisms, and that a
surjective submersion determines the smooth structure of its target.

This page contains the following statements.

* {prf:ref}`def-rank-regular-points`: the rank of a smooth map at a point, regular points and values, and submersions.
* {prf:ref}`prop-rank-semicontinuous`: the rank does not decrease near a point.
* {prf:ref}`thm-constant-rank`: the constant rank theorem.
* {prf:ref}`cor-local-form-submersion`: the local form of a map at a regular point.
* {prf:ref}`thm-submersion-local-sections`: smooth local sections, and submersions as open maps.
* {prf:ref}`thm-global-rank`: injective, surjective, and bijective maps of constant rank.
* {prf:ref}`thm-submersion-quotient`: smooth maps on the target of a surjective submersion.
* {prf:ref}`cor-submersion-quotient-unique`: uniqueness of the smooth structure on a quotient.
* {prf:ref}`prop-submersion-operations`: composites, products, and bundle projections.
* {prf:ref}`ex-submersions`: spheres, projective spaces, and the Hopf fibration.
* {prf:ref}`ex-constant-rank-hypotheses`: maps for which the conclusions fail.

Smooth manifolds are those of {prf:ref}`def-smooth-manifold`, so they are Hausdorff spaces with a countable base. Most proofs are local. In {prf:ref}`thm-global-rank`(2) the countable base is used for the source, and {prf:ref}`ex-constant-rank-hypotheses`(4) shows that it cannot be omitted. A
chart of $M$ *at* $p$ is a chart whose domain contains $p$.

(sec-rank-and-regular-points)=
## Rank and regular points

:::{prf:definition} Rank, regular points, and submersions
:label: def-rank-regular-points

Let $f\colon M\to N$ be a smooth map between smooth manifolds.

1. The *rank* of $f$ at $p\in M$ is the dimension of the image of $df_p\colon T_pM\to T_{f(p)}N$. If $\varphi$ and $\psi$ are charts at $p$ and at $f(p)$, it is the rank of the matrix of the partial derivatives of $\psi\circ f\circ\varphi^{-1}$ at $\varphi(p)$. The map $f$ has *constant rank* $r$ if it has the rank $r$ at every point of $M$.
1. A point $p\in M$ is a *regular point* of $f$ if $df_p$ is surjective, and otherwise it is a *critical point*. A point $q\in N$ is a *regular value* of $f$ if every point of $f^{-1}(q)$ is a regular point, and otherwise it is a *critical value*. In particular every point of $N\setminus f(M)$ is a regular value.
1. The map $f$ is a *submersion* if every point of $M$ is a regular point of $f$.

:::

The rank at $p$ is at most $\min(\dim M,\dim N)$. A submersion has the constant rank $\dim N$, and if $M$ is not empty, then $\dim M\ge\dim N$. An
immersion ({prf:ref}`def-immersion-embedding-manifolds`) has the constant rank $\dim M$. A smooth map is a local diffeomorphism if and
only if it is an immersion and a submersion ({prf:ref}`thm-inverse-function-manifolds`(2)).

:::{prf:proposition} Behaviour of the rank near a point
:label: prop-rank-semicontinuous

Let $f\colon M\to N$ be a smooth map between smooth manifolds of the dimensions $m$ and $n$.

1. For every $r\ge0$ the set of the points at which $f$ has a rank of at least $r$ is open in $M$.
1. If $f$ has the rank $\min(m,n)$ at $p$, then it has this rank at all points of a neighbourhood of $p$. In particular the set of the regular points of $f$ is open, and so is the set of the points $p$ for which $df_p$ is injective.
1. The points that have a neighbourhood on which the rank of $f$ is constant form a dense open subset of $M$.

:::

:::{prf:proof}
(1) Let $f$ have a rank of at least $r$ at $p$. Let $\varphi$ and $\psi$ be charts at $p$ and $f(p)$, and let $J(x)$ be the matrix of the partial derivatives of $\psi\circ f\circ\varphi^{-1}$ at $x$. By {prf:ref}`prop-rank-and-minors` there are $s\ge r$ rows and $s$ columns for which the determinant of the entries of $J(\varphi(p))$ in these rows and columns is not
$0$. The corresponding determinant for $J(x)$ is a continuous function of $x$. So it is not $0$ for all $x$ near $\varphi(p)$, and $J(x)$ has a rank of at least $s$ there.

(2) The first claim follows from (1), because no point has a larger rank than $\min(m,n)$. The point $p$ is regular if and only if $f$ has the rank $n$ at $p$, and $df_p$ is injective if and only if $f$ has the rank $m$ at $p$. So the other claims are cases of (1).

(3) The set is open by its definition. Let $W\subseteq M$ be a nonempty open set, and let $p\in W$ be a point at which the rank of $f$ has its largest value on $W$. By (1) the rank is equal to this value at all points of a neighbourhood of $p$. So $p$ is a point of $W$ that belongs to the set.
:::

(sec-constant-rank-theorem)=
## The constant rank theorem

:::{prf:theorem} Constant rank theorem
:label: thm-constant-rank

Let $f\colon M\to N$ be a smooth map between smooth manifolds of the dimensions $m$ and $n$, let $p\in M$, and suppose that $f$ has the same rank $r$ at all points of a neighbourhood of $p$. There are $\varepsilon>0$, a chart $\varphi\colon U\to(-\varepsilon,\varepsilon)^m$ of $M$, and a chart $\psi\colon V\to(-\varepsilon,\varepsilon)^n$ of $N$ with
$p\in U$, $\varphi(p)=0$, $\psi(f(p))=0$, and $f(U)\subseteq V$ such that

$$
\psi\bigl(f(\varphi^{-1}(x_1,\dots,x_m))\bigr)=(x_1,\dots,x_r,0,\dots,0)\qquad\text{for all }x\in(-\varepsilon,\varepsilon)^m.
$$

:::

:::{prf:proof}
Let $\alpha$ and $\beta$ be charts at $p$ and at $f(p)$ with $\alpha(p)=0$ and $\beta(f(p))=0$. The map $g=\beta\circ f\circ\alpha^{-1}$ is defined and smooth on an open neighbourhood $W$ of $0$ in $\mathbb{R}^m$, and we choose $W$ so small that $Dg(x)$ has the rank $r$ for all $x\in W$. By {prf:ref}`prop-rank-and-minors` there are $r$ rows
and $r$ columns of the matrix $Dg(0)$ whose common entries form an invertible matrix. After a permutation of the coordinates in $\mathbb{R}^m$ and in $\mathbb{R}^n$, which changes $\alpha$ and $\beta$ to other charts, these are the first $r$ rows and the first $r$ columns.

*A chart of the source.* We write the points of $\mathbb{R}^m$ as $(x,y)$ with $x\in\mathbb{R}^r$ and $y\in\mathbb{R}^{m-r}$, and $g=(g',g'')$ with values in $\mathbb{R}^r\times\mathbb{R}^{n-r}$. Let $\Phi\colon W\to\mathbb{R}^m$ be the map $\Phi(x,y)=(g'(x,y),y)$. Then $\Phi(0)=0$, and

$$
D\Phi(0)=\begin{pmatrix}\partial_xg'(0)&\partial_yg'(0)\\0&1\end{pmatrix}
$$

is invertible by {prf:ref}`prop-block-triangular-matrices`(2), because $\partial_xg'(0)$ is invertible. By {prf:ref}`thm-inverse-function`(2) there are an open neighbourhood $W_0\subseteq W$ of $0$ and $\delta>0$ such that $\Phi$ is a bijection of $W_0$ onto the cube $Q=(-\delta,\delta)^m$ with a smooth inverse. For $(s,y)\in Q$ the second component of
$\Phi^{-1}(s,y)$ is $y$, and $g'(\Phi^{-1}(s,y))=s$. So the map $h=g\circ\Phi^{-1}\colon Q\to\mathbb{R}^n$ has the form

$$
h(s,y)=(s,h''(s,y))\qquad\text{with a smooth map }h''\colon Q\to\mathbb{R}^{n-r}.
$$

*The rank.* By the chain rule $Dh(s,y)$ is the composite of $Dg(\Phi^{-1}(s,y))$ and an invertible linear map, so it has the rank $r$. It is the linear map

$$
(u,v)\mapsto\bigl(u,\ \partial_sh''(s,y)u+\partial_yh''(s,y)v\bigr).
$$

The vectors $(u,\partial_sh''(s,y)u)$ with $u\in\mathbb{R}^r$ form a subspace of dimension $r$ of its image, so the image is equal to this subspace. For $u=0$ this gives $\partial_yh''(s,y)v=0$ for all $v$. Hence $\partial_yh''=0$ on $Q$, and by {prf:ref}`cor-zero-derivative`(2) the map $h''(s,\cdot)$ is constant on the cube $(-\delta,\delta)^{m-r}$ for every
$s\in(-\delta,\delta)^r$. So $h(s,y)=(s,k(s))$ with the smooth map $k(s)=h''(s,0)$, and $k(0)=0$.

*A chart of the target.* The map $\Psi(s,t)=(s,t-k(s))$ of $(-\delta,\delta)^r\times\mathbb{R}^{n-r}$ to itself is smooth, and it has the smooth inverse $(s,t)\mapsto(s,t+k(s))$. We have $\Psi(h(s,y))=(s,0)$ for all $(s,y)\in Q$. By {prf:ref}`prop-maximal-smooth-atlas`(3) the map $\varphi_0=\Phi\circ\alpha$ on $U_0=\alpha^{-1}(W_0)$ is a chart of $M$, and
$\psi_0=\Psi\circ\beta$ on the set $V_0$ of all $q$ in the domain of $\beta$ with $\beta(q)\in(-\delta,\delta)^r\times\mathbb{R}^{n-r}$ is a chart of $N$. They satisfy $\varphi_0(p)=0$, $\psi_0(f(p))=0$, and $f(U_0)\subseteq V_0$, and $\psi_0\circ f\circ\varphi_0^{-1}$ is the map $(x_1,\dots,x_m)\mapsto(x_1,\dots,x_r,0,\dots,0)$ on $Q$.

Finally let $0<\varepsilon\le\delta$ be so small that $(-\varepsilon,\varepsilon)^n\subseteq\psi_0(V_0)$. The restrictions $\varphi$ of $\varphi_0$ to $\varphi_0^{-1}((-\varepsilon,\varepsilon)^m)$ and $\psi$ of $\psi_0$ to $\psi_0^{-1}((-\varepsilon,\varepsilon)^n)$ have the required properties.
:::

For $r=m$ the theorem is the local form of immersions ({prf:ref}`prop-immersion-local-form`(1)). For $r=n$ it can be improved, because the chart
of the target can be prescribed.

:::{prf:corollary} Local form at a regular point
:label: cor-local-form-submersion

Let $f\colon M\to N$ be a smooth map between smooth manifolds of the dimensions $m$ and $n$, and let $p\in M$. The following are equivalent.

- (a) The point $p$ is a regular point of $f$.
- (b) We have $m\ge n$, and for every chart $\psi\colon V\to\psi(V)$ of $N$ at $f(p)$ there is a chart $\varphi\colon U\to\varphi(U)$ of $M$ at $p$ with $f(U)\subseteq V$ such that $\psi\circ f\circ\varphi^{-1}$ is the restriction of the projection $(x_1,\dots,x_m)\mapsto(x_1,\dots,x_n)$ to $\varphi(U)$.
- (c) We have $m\ge n$, and there are charts $\varphi$ and $\psi$ with the properties in (b).

:::

:::{prf:proof}
Suppose (a). By {prf:ref}`prop-rank-semicontinuous`(2) the map $f$ has the rank $n$ at all points of a neighbourhood of $p$. So there are charts $\varphi_1\colon U_1\to\varphi_1(U_1)$ at $p$ and $\psi_1\colon V_1\to\psi_1(V_1)$ at $f(p)$ as in {prf:ref}`thm-constant-rank`, with $r=n$. Let $\psi\colon V\to\psi(V)$ be a chart of $N$ at $f(p)$, let
$U=U_1\cap f^{-1}(V)$, and let $\chi$ be the map

$$
\chi\colon\psi_1(V\cap V_1)\times\mathbb{R}^{m-n}\to\psi(V\cap V_1)\times\mathbb{R}^{m-n},\qquad\chi(s,y)=\bigl(\psi(\psi_1^{-1}(s)),y\bigr).
$$

It is a smooth bijection between open subsets of $\mathbb{R}^m$ with a smooth inverse. For $x\in U$ the first $n$ coordinates of $\varphi_1(x)$ are those of $\psi_1(f(x))$. So $\chi$ is defined on $\varphi_1(U)$, the map $\varphi=\chi\circ\varphi_1|_U$ is a chart of $M$ by {prf:ref}`prop-maximal-smooth-atlas`(3), and the first $n$ coordinates of $\varphi(x)$ are those of
$\psi(f(x))$. This is (b).

Clearly (b) implies (c). If (c) holds, then the derivative of $\psi\circ f\circ\varphi^{-1}$ at $\varphi(p)$ is the projection $\mathbb{R}^m\to\mathbb{R}^n$, which is surjective. So $df_p$ is surjective.
:::

(sec-sections-of-submersions)=
## Local sections, and maps of constant rank

:::{prf:theorem} Smooth local sections
:label: thm-submersion-local-sections

Let $f\colon M\to N$ be a smooth map between smooth manifolds.

1. A point $p\in M$ is a regular point of $f$ if and only if there are an open neighbourhood $V$ of $f(p)$ in $N$ and a smooth map $\sigma\colon V\to M$ with $f\circ\sigma=\mathrm{id}_V$ and $\sigma(f(p))=p$.
1. If $f$ is a submersion, it is an open map. If moreover it is surjective, it is a quotient map.
1. If $f$ is a submersion, $M$ is compact and not empty, and $N$ is connected, then $f$ is surjective and $N$ is compact. In particular there is no submersion of a nonempty compact manifold to $\mathbb{R}^k$ for $k\ge1$.

:::

:::{prf:proof}
(1) Let $p$ be regular, and let $\varphi\colon U\to\varphi(U)$ and $\psi\colon V_0\to\psi(V_0)$ be charts as in {prf:ref}`cor-local-form-submersion`(b), with $\psi(f(p))=0$ and, after a translation of the last $m-n$ coordinates, with $\varphi(p)=0$. The set $V$ of all $q\in V_0$ with $(\psi(q),0)\in\varphi(U)$ is an open neighbourhood of $f(p)$. The map
$\sigma(q)=\varphi^{-1}(\psi(q),0)$ is smooth on $V$, with $\sigma(f(p))=p$, and $\psi(f(\sigma(q)))=\psi(q)$, so $f(\sigma(q))=q$. Conversely let $\sigma$ be given. By {prf:ref}`thm-chain-rule-manifolds` the composite $df_p\circ d\sigma_{f(p)}$ is the identity of $T_{f(p)}N$. So $df_p$ is surjective.

(2) Let $O\subseteq M$ be open, $p\in O$, and let $\sigma\colon V\to M$ be as in (1). The set $\sigma^{-1}(O)$ is an open neighbourhood of $f(p)$, and it is contained in $f(O)$, because $q=f(\sigma(q))$ for $q\in V$. So $f(O)$ is open. The second claim is {prf:ref}`prop-quotient-criteria`(1).

(3) The set $f(M)$ is open by (2), and it is compact and hence closed ({prf:ref}`prop-compact-sets`(3) and {prf:ref}`thm-compact-sets-hausdorff`(2)). It is not empty, so it is equal to the connected space $N$. The space $\mathbb{R}^k$ is connected, and for $k\ge1$ it is not compact by {prf:ref}`thm-heine-borel`.
:::

:::{prf:theorem} Global rank theorem
:label: thm-global-rank

Let $f\colon M\to N$ be a smooth map of constant rank between smooth manifolds.

1. If $f$ is injective, it is an immersion.
1. If $f$ is surjective, it is a submersion.
1. If $f$ is bijective, it is a diffeomorphism.

:::

:::{prf:proof}
Let $m=\dim M$, $n=\dim N$, and let $r$ be the rank of $f$. If $M$ is empty, there is nothing to prove in (1), and in (2) and (3) also $N$ is empty. So let $M\ne\emptyset$.

(1) Suppose that $f$ is not an immersion. Then $r<m$. For charts as in {prf:ref}`thm-constant-rank` the points $\varphi^{-1}(0,\dots,0,t)$ with $|t|<\varepsilon$ have the same image under $f$. So $f$ is not injective.

(2) Suppose that $f$ is not a submersion. Then $r<n$. For $p\in M$ let $\varphi_p\colon U_p\to(-\varepsilon_p,\varepsilon_p)^m$ and $\psi_p\colon V_p\to(-\varepsilon_p,\varepsilon_p)^n$ be charts as in {prf:ref}`thm-constant-rank`, and let $C_p=\varphi_p^{-1}([-\frac{\varepsilon_p}2,\frac{\varepsilon_p}2]^m)$. This is a compact neighbourhood of $p$. So
$f(C_p)$ is compact, and it is closed in the Hausdorff space $N$. It is contained in the set of the points of $V_p$ at which the last coordinate of $\psi_p$ is $0$. This set contains no nonempty open set, and hence the interior of $f(C_p)$ is empty. Since $M$ has a countable base, countably many of the sets $C_p$ cover $M$ ({prf:ref}`thm-second-countable-lindelof`). The images of
these sets do not cover $N$: the nonempty space $N$ is locally compact and Hausdorff, so it is a Baire space by {prf:ref}`thm-baire-locally-compact`, and by {prf:ref}`thm-baire-closed-cover` it is not a countable union of closed sets without interior points. So $f$ is not surjective.

(3) By (1) and (2) all derivatives $df_p$ are bijective. So $f$ is a bijective local diffeomorphism ({prf:ref}`thm-inverse-function-manifolds`(2)), and this is a diffeomorphism by {prf:ref}`prop-local-diffeomorphisms`(2).
:::

(sec-submersions-as-quotient-maps)=
## Surjective submersions as quotient maps

:::{prf:theorem} Smooth maps on a quotient
:label: thm-submersion-quotient

Let $\pi\colon M\to N$ be a surjective submersion, and let $P$ be a smooth manifold.

1. A map $g\colon N\to P$ is smooth if and only if $g\circ\pi$ is smooth.
1. Let $f\colon M\to P$ be a smooth map that is constant on every fibre $\pi^{-1}(q)$ with $q\in N$. There is exactly one map $g\colon N\to P$ with $g\circ\pi=f$. It is smooth, and for every $p\in M$ the rank of $g$ at $\pi(p)$ is equal to the rank of $f$ at $p$.

:::

:::{prf:proof}
(1) If $g$ is smooth, then so is $g\circ\pi$. Conversely let $g\circ\pi$ be smooth, let $q\in N$, and let $p\in\pi^{-1}(q)$. By {prf:ref}`thm-submersion-local-sections`(1) there are an open neighbourhood $V$ of $q$ and a smooth map $\sigma\colon V\to M$ with $\pi\circ\sigma=\mathrm{id}_V$. So $g|_V=(g\circ\pi)\circ\sigma$ is smooth. Hence $g$ is smooth by
{prf:ref}`prop-smooth-maps-operations`(3).

(2) Since $\pi$ is surjective and $f$ is constant on its fibres, there is exactly one map $g$ with $g\circ\pi=f$, and it is smooth by (1). We have $df_p=dg_{\pi(p)}\circ d\pi_p$, and $d\pi_p$ is surjective. So $df_p$ and $dg_{\pi(p)}$ have the same image.
:::

:::{prf:corollary} Uniqueness of smooth quotients
:label: cor-submersion-quotient-unique

Let $M$ be a smooth manifold.

1. Let $\pi_1\colon M\to N_1$ and $\pi_2\colon M\to N_2$ be surjective submersions such that $\pi_1(x)=\pi_1(y)$ if and only if $\pi_2(x)=\pi_2(y)$, for all $x,y\in M$. There is exactly one map $g\colon N_1\to N_2$ with $g\circ\pi_1=\pi_2$, and it is a diffeomorphism.
1. Let $\pi\colon M\to X$ be a surjective map onto a nonempty set $X$. There is at most one way to make $X$ a smooth manifold, with a topology and a smooth structure, such that $\pi$ is a submersion.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-submersion-quotient`(2) there are unique maps $g\colon N_1\to N_2$ with $g\circ\pi_1=\pi_2$ and $g'\colon N_2\to N_1$ with $g'\circ\pi_2=\pi_1$, and both are smooth. Since $g'\circ g\circ\pi_1=\pi_1$ and $\pi_1$ is surjective, $g'\circ g$ is the identity of $N_1$. In the same way $g\circ g'$ is the identity of $N_2$.

(2) Let $N_1$ and $N_2$ be two smooth manifolds with the underlying set $X$ for which $\pi$ is a submersion. By (1) the identity of $X$ is a diffeomorphism $N_1\to N_2$. So the two manifolds have the same open sets and the same charts ({prf:ref}`prop-diffeomorphisms-charts`).
:::

:::{prf:proposition} Composites, products, and bundle projections
:label: prop-submersion-operations

1. Let $f\colon M\to N$ and $g\colon N\to P$ be smooth maps between smooth manifolds. If $f$ and $g$ are submersions, then so is $g\circ f$. If $g\circ f$ is a submersion and $f$ is surjective, then $g$ is a submersion.
1. If $f\colon M\to N$ and $g\colon P\to Q$ are submersions, then so is $f\times g\colon M\times P\to N\times Q$.
1. Let $f\colon M\to N$ be a continuous map between smooth manifolds with the following property: every point of $N$ has an open neighbourhood $V$ for which there are a smooth manifold $F$ and a diffeomorphism $h\colon f^{-1}(V)\to V\times F$ whose first component is $f$. Then $f$ is a submersion.

:::

:::{prf:proof}
(1) We have $d(g\circ f)_p=dg_{f(p)}\circ df_p$. A composite of surjective maps is surjective, and if a composite is surjective, then so is its last factor. If $f$ is surjective, every point of $N$ has the form $f(p)$.

(2) With the identification of {prf:ref}`prop-tangent-space-identifications`(3) the derivative of $f\times g$ at $(p,q)$ is $df_p\times dg_q$.

(3) The projection $V\times F\to V$ is smooth, and its derivative at $(q,z)$ is the projection $T_qN\times T_zF\to T_qN$, which is surjective. So it is a submersion, and $f|_{f^{-1}(V)}$ is its composite with the diffeomorphism $h$. The sets $f^{-1}(V)$ are open and cover $M$. So $f$ is smooth and a submersion.
:::

(sec-submersion-examples)=
## Examples

:::{prf:example} Spheres, projective spaces, and the Hopf fibration
:label: ex-submersions

1. The projections of a product $M\times N$ onto $M$ and $N$ are submersions by {prf:ref}`prop-submersion-operations`(3). So is the projection $\pi\colon TM\to M$ of the tangent bundle: over the domain $U$ of a chart $\varphi$ the map $(p,v)\mapsto(p,v_\varphi)$ is a diffeomorphism $\pi^{-1}(U)\to U\times\mathbb{R}^m$ ({prf:ref}`thm-tangent-bundle-manifold`).
1. Local diffeomorphisms are submersions. For the map $e\colon\mathbb{R}\to S^1$, $e(t)=\exp(it)$, of {prf:ref}`ex-smooth-maps`(3), {prf:ref}`thm-submersion-quotient` says that $g\mapsto g\circ e$ is a bijection from the smooth maps $S^1\to P$ to the smooth maps $\mathbb{R}\to P$ that have the period $2\pi$.
1. Let $E$ be a real inner product space of dimension $n+1$ with the unit sphere $S$. The map $\rho\colon E\setminus\{0\}\to S$, $\rho(x)=x/|x|$, is smooth by {prf:ref}`prop-smooth-maps-sphere`(1), and it is a submersion: the point $x=|x|\rho(x)$ lies in the image of the smooth section $v\mapsto|x|v$ of $\rho$. The projection $S\to\mathbb{P}(E)$ is a surjective local
   diffeomorphism ({prf:ref}`ex-smooth-maps`(4)). The projection $\pi\colon E\setminus\{0\}\to\mathbb{P}(E)$, $\pi(x)=\mathbb{R}x$, is the composite of these two maps, so it is a surjective submersion. Its fibres are the sets $\{tx:t\ne0\}$. So the smooth structure of $\mathbb{P}(E)$ is the only one for which $\pi$ is a submersion, and the smooth maps
   $\mathbb{P}(E)\to P$ correspond to the smooth maps $f$ on $E\setminus\{0\}$ with $f(tx)=f(x)$ for all real numbers $t\ne0$.
1. Consider the Hopf fibration $p\colon S^3\to S^2$, $p(z,w)=(2z\bar w,|z|^2-|w|^2)$, for the spheres $S^3\subset\mathbb{C}^2$ and $S^2\subset\mathbb{C}\times\mathbb{R}$. The formulas for the local trivialisations $p^{-1}(U)\to U\times S^1$ and for their inverses in {prf:ref}`ex-fibre-bundles`(3) are given by smooth functions on open subsets of the surrounding
   vector spaces, because $z\ne0$ on $p^{-1}(U)$ and $t\ne-1$ on $U$, and similarly for $U'$. So these maps are diffeomorphisms by {prf:ref}`prop-smooth-maps-sphere`, and $p$ is a surjective submersion by {prf:ref}`prop-submersion-operations`(3). Its fibres are the sets $\{(uz,uw):u\in S^1\}$. Hence the smooth maps $S^2\to P$ correspond
   to the smooth maps on $S^3$ that are invariant under the multiplication by complex numbers of absolute value $1$.

:::

:::{prf:example} Where the hypotheses are needed
:label: ex-constant-rank-hypotheses

1. The map $f\colon\mathbb{R}\to\mathbb{R}$, $f(x)=x^3$, is smooth and bijective, and its inverse is not differentiable at $0$. It has the rank $0$ at $0$ and the rank $1$ at all other points. So in {prf:ref}`thm-global-rank` the rank must be constant.
1. The map $\pi\colon\mathbb{R}^2\to\mathbb{R}$, $\pi(x,y)=xy$, is smooth and surjective. The origin is its only critical point, and $0$ is its only critical value. Nevertheless a map $g\colon\mathbb{R}\to P$ is smooth if $g\circ\pi$ is smooth, because $g(x)=g(\pi(x,1))$. So the property in {prf:ref}`thm-submersion-quotient`(1) does not characterise the surjective
   submersions. But the point $(0,0)$ does not lie in the image of a smooth local section: if $\sigma$ maps a neighbourhood of $0$ to $\mathbb{R}^2$, with $\sigma(0)=(0,0)$ and $\pi(\sigma(s))=s$, then $\sigma$ is not differentiable at $0$, because the derivative of $\pi$ at $(0,0)$ is $0$.
1. The maps $f\colon\mathbb{R}\to\mathbb{R}^2$, $f(t)=(t,t^2)$, and $g\colon\mathbb{R}^2\to\mathbb{R}$, $g(x,y)=y$, have constant rank $1$. Their composite $t\mapsto t^2$ has the rank $0$ at $0$ and the rank $1$ elsewhere. So composites of maps of constant rank need not have constant rank.
1. Let $L$ be the disjoint union of the lines $\mathbb{R}\times\{y\}$ with $y\in\mathbb{R}$. It is a Hausdorff space with a smooth atlas of dimension $1$, but it has no countable base. The identity $L\to\mathbb{R}^2$ is smooth and bijective, and it has the constant rank $1$. It is not a submersion. So {prf:ref}`thm-global-rank`(2) is false without the assumption that $M$ has a
   countable base.

:::

% history

The page follows the fourth chapter of the book of Lee {cite:p}`Lee2013`, where also most of the
examples are given, partly as problems. {prf:ref}`thm-constant-rank` is called the rank theorem
there. For maps of class $C^1$ between open subsets of the spaces $\mathbb{R}^n$ it is in the
textbook of Rudin (Theorem 9.32 of {cite}`Rudin1976`). He changes the coordinates only in the
source: if the derivatives of $F$ have the same rank and $A$ is the derivative at a point, then
$F\circ H=A+\varphi\circ A$ near this point for a diffeomorphism $H$ and a map $\varphi$ of class
$C^1$ from an open subset of the image of $A$ to a complement of the image. The proof here needs
one more change of coordinates in the target, by the map $\Psi$, which removes the term that
corresponds to $\varphi$.

Lang defines submersions by their local form, for manifolds modelled on Banach spaces, and proves
that a map is a submersion at a point if and only if its derivative is surjective there and the
kernel has a closed complement (Chapter II, §2, Propositions 2.2 and 2.3 of {cite}`Lang1999`). On
manifolds of finite dimension the condition on the kernel always holds. That the coordinates of
the target can be prescribed at a regular point ({prf:ref}`cor-local-form-submersion`) is pointed
out in the book of Prasolov (Theorem 5.2 of {cite}`Prasolov2006`).

In a paper of 1954 Thom defines the critical points, the critical values, and the regular values
of a differentiable map as in {prf:ref}`def-rank-regular-points`, and he uses that at a regular
point $p$ the functions $y_i\circ f$, for coordinates $y_1,\dots,y_n$ of $N$ at $f(p)$, are a part
of a system of coordinates of $M$ (Chapter I, nos. 1 and 2, pp. 18–19 of {cite}`Thom1954`). This
is {prf:ref}`cor-local-form-submersion`. The origins of the constant rank theorem and of the
notion of a submersion were not traced.

% formalisation-note

In Mathlib, submersions are defined in the file `Mathlib/Geometry/Manifold/Submersion.lean` by Michael Rothgang and Samantha Naranjo Guevara. As in the book of Lang, the definition is the local form of {prf:ref}`cor-local-form-submersion`, and not a condition on the derivative. The equivalence of the two conditions is in Tau Ceti, in the folder `TauCeti/Geometry/Manifold/Submersion`
by the Tau Ceti contributors. The same folder contains the smooth local sections, the smooth maps on the target of a surjective submersion, and the uniqueness of smooth quotients. The rank of a map and regular values are in `RegularValue.lean` and `RegularValue/Rank.lean`, and the constant rank theorem is in `ConstantRank/Basic.lean`, all in the folder `TauCeti/Geometry/Manifold` by the
same contributors. There the constant rank theorem says that the map is equal to its derivative at the point in suitable charts, and it is also proved for analytic manifolds over fields such as the $p$-adic numbers.
