---
description: "Riemann surfaces of Fuchsian groups: the compactified quotient, the signature and the area, the least coarea, subgroups of finite index and the ramification formula, and the number of automorphisms of a compact surface."
---

(sec-fuchsian-riemann-surfaces)=
# Riemann surfaces of Fuchsian groups

The quotient of the hyperbolic plane by a Fuchsian group is a Riemann surface, also at the images of the points with a nontrivial stabiliser. If the area of a fundamental domain is finite, it becomes a compact Riemann surface when one point is added for every class of cusps. The genus of this surface, the orders of the stabilisers, and the number of cusps form the signature of the group, and they determine the area
({prf:ref}`thm-fuchsian-signature-area`).

For example, the modular group $\operatorname{PSL}_2(\mathbb{Z})$ has one class of cusps and two orbits of points with a nontrivial stabiliser, of the orders $2$ and $3$. Its compactified quotient has the genus $0$, and the area formula gives $2\pi(-2+\frac12+\frac23+1)=\frac\pi3$. This is the smallest coarea of a Fuchsian group with a cusp ({prf:ref}`thm-least-coarea`).

This page contains:

- {prf:ref}`thm-fuchsian-quotient-riemann-surface`: the quotient of the hyperbolic plane is a Riemann surface;
- {prf:ref}`def-compactified-quotient`: the compactified quotient;
- {prf:ref}`thm-compactified-quotient-riemann-surface`: the compactified quotient is a Riemann surface;
- {prf:ref}`thm-compactified-quotient-compact`: it is compact if the coarea is finite;
- {prf:ref}`def-fuchsian-signature`: the signature;
- {prf:ref}`thm-fuchsian-signature-area`: the coarea in terms of the signature;
- {prf:ref}`prop-triangle-group-signature`: the signature of a triangle group;
- {prf:ref}`thm-least-coarea`: the least coarea, with and without cusps;
- {prf:ref}`thm-riemann-hurwitz-fuchsian`: subgroups of finite index, and the Riemann–Hurwitz formula;
- {prf:ref}`cor-genus-modular-subgroups`: the genus for a subgroup of the modular group;
- {prf:ref}`cor-hurwitz-bound`: Hurwitz's bound $84(g-1)$;
- {prf:ref}`ex-signatures-modular-subgroups`: subgroups of the modular group.

Throughout, $\Gamma$ is a Fuchsian group, that is, a discrete subgroup of $\operatorname{PSL}_2(\mathbb{R})$ ({prf:ref}`def-fuchsian-group`), and $\pi\colon\mathbb{H}\to\Gamma\backslash\mathbb{H}$ is the projection. The stabiliser of $z\in\mathbb{H}$ or of a cusp $\xi$ is $\Gamma_z$ or $\Gamma_\xi$. The group $\Gamma_z$ is finite and cyclic ({prf:ref}`prop-fuchsian-groups-action`), and $|\Gamma_z|$ is its order. The hyperbolic distance is $d$, the area is $\mu$, and the coarea of $\Gamma$ is the area of a fundamental domain ({prf:ref}`prop-coarea`). Scalings $\sigma$ of a cusp, the width, the horodiscs $U_\sigma(A)$, and the coordinate $q$ are those of [](#sec-fuchsian-cusps).

A Riemann surface is a connected complex manifold of dimension one. Let $f$ be a holomorphic map between Riemann surfaces that is not constant. The *multiplicity* of $f$ at $x$ is the integer $e\ge1$ such that $f$ is given by $u\mapsto u^e$ in suitable coordinates that vanish at $x$ and $f(x)$. If a continuous function on an open subset of $\mathbb{C}$ is holomorphic outside a discrete closed set, it is holomorphic. This is Riemann's theorem on removable singularities. A compact Riemann surface is a closed orientable surface. If it is divided into $a_0$ vertices, $a_1$ open edges, and $a_2$ open discs, its genus $g$ satisfies $2-2g=a_0-a_1+a_2$.

## The quotient of the hyperbolic plane

:::{prf:theorem} The quotient is a Riemann surface
:label: thm-fuchsian-quotient-riemann-surface

1. The quotient space $\Gamma\backslash\mathbb{H}$ has the structure of a Riemann surface for which $\pi$ is holomorphic.
1. The multiplicity of $\pi$ at a point $z\in\mathbb{H}$ is $|\Gamma_z|$.
1. Let $Y$ be a Riemann surface. A map $f\colon\Gamma\backslash\mathbb{H}\to Y$ is holomorphic if and only if $f\circ\pi$ is holomorphic.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-properly-discontinuous-quotient` the quotient space is a Hausdorff space with a countable basis, and $\pi$ is open. The space is connected, because $\mathbb{H}$ is connected.

Let $z_0\in\mathbb{H}$ and $m=|\Gamma_{z_0}|$. Since $\Gamma$ acts properly discontinuously, there is an open disc $B$ about $z_0$ in the hyperbolic plane such that $gB\cap B\ne\varnothing$ holds only for $g\in\Gamma_{z_0}$. The map $w(z)=(z-z_0)/(z-\bar z_0)$ takes $B$ onto a disc $\{|w|<\rho\}$. In the coordinate $w$ the elements of $\Gamma_{z_0}$ are the rotations about $0$ by the multiples of $2\pi/m$. So two points of $B$ belong to the same orbit of $\Gamma$ if and only if the function $w^m$ takes the same value at them. This function is a continuous open map from $B$ onto $\{|x|<\rho^m\}$. Hence there is a homeomorphism $\varphi$ from the open set $\pi(B)$ onto the disc $\{|x|<\rho^m\}$ with $\varphi(\pi(z))=w(z)^m$ for all $z\in B$. These maps $\varphi$ are the charts.

Let $\varphi_1$ and $\varphi_2$ be two charts of this kind for the points $z_1$ and $z_2$ and the discs $B_1$ and $B_2$. The map $\varphi_2\circ\varphi_1^{-1}$ is a homeomorphism between open subsets of $\mathbb{C}$. Let $x=\varphi_1(\pi(z))$ with $z\in B_1$ and $gz\in B_2$, where $g\in\Gamma$, and suppose that $\pi(z)$ is neither $\pi(z_1)$ nor $\pi(z_2)$. The derivatives of $\varphi_1\circ\pi$ at $z$ and of $\varphi_2\circ\pi$ at $gz$ are not zero. So near $x$ the map $\varphi_2\circ\varphi_1^{-1}$ is the composition of a local inverse of $\varphi_1\circ\pi$, the map $g$, and $\varphi_2\circ\pi$, and it is holomorphic. By the theorem on removable singularities it is holomorphic everywhere. So the charts define the structure of a Riemann surface. The projection is holomorphic, since $\varphi\circ\pi=w^m$.

(2) is clear from the formula $\varphi\circ\pi=w^m$, since $w$ is a coordinate at $z_0$.

(3) If $f\circ\pi$ is holomorphic, then $f$ is continuous, since $\pi$ is open and surjective. Near every point of the disc $\{0<|x|<\rho^m\}$ the map $w^m$ has a holomorphic local inverse. So $f\circ\varphi^{-1}$ is holomorphic outside $0$, and therefore everywhere. The converse is clear.
:::

By (3), the structure in (1) is unique. Indeed, let $X$ be the space $\Gamma\backslash\mathbb{H}$ with another structure of a Riemann surface for which $\pi$ is holomorphic. The identity map from $\Gamma\backslash\mathbb{H}$ to $X$ is holomorphic by (3), and a bijective holomorphic map between Riemann surfaces is biholomorphic.

:::{prf:definition} The compactified quotient
:label: def-compactified-quotient

The *compactified quotient* $X(\Gamma)$ is the disjoint union of $\Gamma\backslash\mathbb{H}$ and the set of the classes of equivalent cusps of $\Gamma$. The class of a cusp $\xi$ is written $[\xi]$. For a cusp $\xi$ with the scaling $\sigma$ and for $A>0$ let
$$
N_\sigma(A)=\{[\xi]\}\cup\pi(U_\sigma(A)).
$$
A subset $W$ of $X(\Gamma)$ is open if $W\cap(\Gamma\backslash\mathbb{H})$ is open in $\Gamma\backslash\mathbb{H}$ and if for every cusp $\xi$ with $[\xi]\in W$ there is a scaling $\sigma$ and a number $A>0$ with $N_\sigma(A)\subseteq W$.
:::

The last condition depends only on the class of $\xi$ and not on the scaling: if $\gamma\in\Gamma$, then $\gamma U_\sigma(A)=U_{\sigma\gamma^{-1}}(A)$ is a horodisc at $\gamma\xi$ with the same image under $\pi$, and every horodisc at $\xi$ has the form $U_\sigma(A)$ for each scaling $\sigma$. The sets $N_\sigma(A)$ are open, because $\pi$ is open and because every horodisc at a cusp that is equivalent to $\xi$ is the image of a horodisc at $\xi$. If $\Gamma$ has no cusps, then $X(\Gamma)=\Gamma\backslash\mathbb{H}$.

:::{prf:theorem} The compactified quotient is a Riemann surface
:label: thm-compactified-quotient-riemann-surface

1. The space $X(\Gamma)$ is a connected Hausdorff space with a countable basis, and $\Gamma\backslash\mathbb{H}$ is a dense open subset.
1. Let $\xi$ be a cusp with the scaling $\sigma$, the width $h$, and the coordinate $q$, and let $A\ge h$. There is a homeomorphism from $N_\sigma(A)$ onto the disc $\{x\in\mathbb{C}:|x|<e^{-2\pi A/h}\}$ that takes $[\xi]$ to $0$ and $\pi(z)$ to $q(z)$ for all $z\in U_\sigma(A)$.
1. The space $X(\Gamma)$ is a Riemann surface with the charts of $\Gamma\backslash\mathbb{H}$ and the maps in (2) as charts.
:::

:::{prf:proof}
(1) By the definition, $\Gamma\backslash\mathbb{H}$ is open, its topology is the topology of a subspace, and it is dense. It is connected, so $X(\Gamma)$ is connected. There are only countably many cusps, since $\Gamma$ is countable ({prf:ref}`prop-fuchsian-trivial-stabiliser`) and every parabolic element has one fixed point in $\partial\mathbb{H}$. For every cusp we choose a scaling. A countable basis of $\Gamma\backslash\mathbb{H}$ and the sets $N_\sigma(A)$ for these scalings and rational $A>0$ form a countable basis of $X(\Gamma)$.

Two points of $\Gamma\backslash\mathbb{H}$ have disjoint neighbourhoods. If $\xi$ and $\eta$ are cusps that are not equivalent, with the scalings $\sigma$ and $\tau$ and the widths $h$ and $k$, then $N_\sigma(h)$ and $N_\tau(k)$ are disjoint by {prf:ref}`thm-cusp-horodiscs-disjoint`(2). Let $\xi$ be a cusp with the scaling $\sigma$ and the width $h$, let $z\in\mathbb{H}$, and let $K$ be a compact neighbourhood of $z$. For $w\in K$ and $g\in\Gamma$ we have $\operatorname{Im}(\sigma gw)=\operatorname{Im}(\sigma w)$ if $g\in\Gamma_\xi$, and $\operatorname{Im}(\sigma gw)\le h^2/\operatorname{Im}(\sigma w)$ otherwise, by {prf:ref}`thm-cusp-horodiscs-disjoint`(1). So these numbers are smaller than some $A$, and $\pi(K)$ and $N_\sigma(A)$ are disjoint. Hence $X(\Gamma)$ is a Hausdorff space.

(2) By {prf:ref}`prop-cusp-coordinate` the function $q$ takes $U_\sigma(A)$ onto $\{0<|x|<e^{-2\pi A/h}\}$, and two points of $U_\sigma(A)$ have the same image under $\pi$ if and only if $q$ takes the same value at them. Since $\pi$ and $q$ are continuous and open, $\pi(z)\mapsto q(z)$ is a homeomorphism from $\pi(U_\sigma(A))$ onto the punctured disc. For $B\ge A$ it takes $\pi(U_\sigma(B))$ onto $\{0<|x|<e^{-2\pi B/h}\}$. The sets $N_\sigma(B)$ with $B\ge A$ form a basis of the neighbourhoods of $[\xi]$. So the extension by $[\xi]\mapsto0$ is a homeomorphism.

(3) The points of $U_\sigma(A)$ have trivial stabilisers by {prf:ref}`thm-cusp-horodiscs-disjoint`(3). So $\pi$ is locally biholomorphic on $U_\sigma(A)$, and the same holds for $q$, whose derivative has no zeros. Hence the chart in (2) is biholomorphic on $\pi(U_\sigma(A))$. So the transition maps between the charts of $\Gamma\backslash\mathbb{H}$ and the charts at the cusps are holomorphic. The transition map between two charts at the same class of cusps is a homeomorphism that is holomorphic outside $0$, so it is holomorphic.
:::

By the theorem on removable singularities, there is only one structure of a Riemann surface on the space $X(\Gamma)$ that extends the structure of $\Gamma\backslash\mathbb{H}$.

:::{prf:theorem} Compactness
:label: thm-compactified-quotient-compact

If $\Gamma$ has finite coarea, then $X(\Gamma)$ is a compact Riemann surface.
:::

:::{prf:proof}
Let $p\in\mathbb{H}$ be a point with a trivial stabiliser, and let $P=D(p)$ be the Dirichlet domain. It is a convex polygon with a side pairing in $\Gamma$ by {prf:ref}`thm-siegel-polygon` and {prf:ref}`thm-dirichlet-side-pairing`. By {prf:ref}`thm-cusps-ideal-vertices` its ideal vertices $v$ are cusps, and every class of cusps is represented by one of them. Let $\tau_v$ be a scaling of $v$, and let $k_v$ be the width. The chart of {prf:ref}`thm-compactified-quotient-riemann-surface`(2) for $A=k_v$ takes $N_{\tau_v}(2k_v)$ to $\{|x|<e^{-4\pi}\}$. So $N_{\tau_v}(2k_v)$ is contained in a compact subset $M_v$ of $X(\Gamma)$, the inverse image of $\{|x|\le e^{-4\pi}\}$. The set $K=P\setminus\bigcup_vU_{\tau_v}(2k_v)$ is compact by {prf:ref}`prop-convex-polygon-truncation`. Since the images of $P$ cover $\mathbb{H}$, the space $X(\Gamma)$ is the union of the compact sets $\pi(K)$ and $M_v$, and there are only finitely many $v$.
:::

Conversely, if $X(\Gamma)$ is compact, then $\Gamma$ has finite coarea. Indeed, $X(\Gamma)$ is then covered by finitely many sets $\pi(B)$ and $N_\sigma(h)$, where the sets $B$ are hyperbolic discs of the radius $1$, and $h$ is the width of a cusp with the scaling $\sigma$. Let $M$ be the union of these discs $B$ and of the strips $S_\sigma(h)$ of {prf:ref}`prop-cusp-horodiscs`. The images of $M$ under $\Gamma$ cover $\mathbb{H}$, and $\mu(M)<\infty$. If $F$ is a fundamental domain, then
$\mu(F)\le\sum_{g\in\Gamma}\mu(F\cap gM)=\sum_{g\in\Gamma}\mu(g^{-1}F\cap M)=\mu(M)$, because the sets $g^{-1}F$ cover $\mathbb{H}$ and overlap only in sets of the area $0$.

## The signature and the area

:::{prf:definition} Signature
:label: def-fuchsian-signature

Let $\Gamma$ have finite coarea. Let $g$ be the genus of the compact Riemann surface $X(\Gamma)$. Let $m_1\le\dots\le m_r$ be the orders of the nontrivial stabilisers in $\Gamma$, one for each of the finitely many orbits of points of $\mathbb{H}$ with a nontrivial stabiliser. Let $s$ be the number of cusps. The *signature* of $\Gamma$ is $(g;m_1,\dots,m_r;s)$.
:::

:::{prf:theorem} The coarea and the signature
:label: thm-fuchsian-signature-area

If $\Gamma$ has finite coarea and the signature $(g;m_1,\dots,m_r;s)$, its coarea is
$$
2\pi\Bigl(2g-2+\sum_{i=1}^r\Bigl(1-\frac1{m_i}\Bigr)+s\Bigr).
$$
In particular, the number in the brackets is positive.
:::

:::{prf:proof}
Let $p\in\mathbb{H}$ be a point with a trivial stabiliser. The Dirichlet domain $P=D(p)$ is a convex polygon with a side pairing $(\sigma,g_0,\dots,g_{n-1})$ in $\Gamma$ by {prf:ref}`thm-dirichlet-side-pairing`. Let $k$ be the number of the indices $i$ with $\sigma(i)=i$, and let $V$ be the number of the cycles of vertices in $\mathbb{H}$. By {prf:ref}`prop-coarea-formula` the coarea is
$$
2\pi\Bigl(\frac{n-k}2-1-V+\sum_{i=1}^r\Bigl(1-\frac1{m_i}\Bigr)\Bigr).
$$
So we have to show that $\frac{n-k}2-1-V=2g-2+s$.

Let $\overline P$ be the union of $P$ and the set of its ideal vertices. By {prf:ref}`thm-convex-polygon-disc` there is a homeomorphism from $\overline P$ onto a closed disc that takes the interior of $P$ onto the open disc. The map $\overline P\to X(\Gamma)$ that extends $\pi$ and takes every ideal vertex to its class is continuous (at the ideal vertices by {prf:ref}`prop-convex-polygon-truncation`) and surjective, and $\overline P$ is compact. So $X(\Gamma)$ is obtained from $\overline P$ by identifying the points with the same image.

We determine these points. An interior point of $P$ is identified with no other point. Let $z$ be a point of the side $s_i$ that is not a vertex. Near $z$ the plane is covered by $P$ and $g_i^{-1}P$. If $gz\in P$ with $g\in\Gamma$, then $z\in g^{-1}P$, and $g$ is $1$ or $g_i$. So $z$ is identified only with $g_iz$. If $\sigma(i)=i$, then $g_i$ exchanges the end points of $s_i$, and $g_iz=z$ holds only for the midpoint of $s_i$, where the midpoint of a side with an ideal end point is the fixed point of $g_i$. Two vertices in $\mathbb{H}$ are identified if and only if they belong to the same cycle, because the images $h_k^{-1}P$ in the proof of {prf:ref}`prop-fundamental-polygon-cycles` and their images under the stabiliser are the only ones that contain a given vertex. For two ideal vertices the same holds by {prf:ref}`thm-cusps-ideal-vertices`.

So $X(\Gamma)$ is divided into the following parts. There is one open disc, the image of the interior of $P$. There are $V+s+k$ vertices: the cycles in $\mathbb{H}$, the $s$ cycles of ideal vertices, and the images of the $k$ midpoints. There are $\frac{n-k}2+k$ open edges: one for every pair of sides $s_i$, $s_{\sigma(i)}$ with $\sigma(i)\ne i$, and one for every side with $\sigma(i)=i$, whose two halves are identified. Hence
$$
2-2g=(V+s+k)-\Bigl(\frac{n-k}2+k\Bigr)+1,
$$
and this is the equation that we have to show.
:::

:::{prf:proposition} The signature of a triangle group
:label: prop-triangle-group-signature

Let $p,q,r\in\{2,3,4,\dots\}\cup\{\infty\}$ with $\frac1p+\frac1q+\frac1r<1$. The triangle group $\Delta(p,q,r)$ has the signature $(0;m_1,\dots,m_t;s)$, where $m_1\le\dots\le m_t$ are the finite numbers among $p,q,r$, and $s=3-t$ is the number of those that are $\infty$.
:::

:::{prf:proof}
After a cyclic permutation of $p,q,r$ we may assume that $p\ge3$ and $q\ge3$. In this case the proof of {prf:ref}`thm-triangle-groups` gives a fundamental polygon of $\Delta(p,q,r)$, the union of the triangle $ABC$ and its image under $\rho_{AB}$. It has the vertices $A$, $C'$, $B$, and $C$, where $C'=\rho_{AB}(C)$. No side is paired with itself, and the cycles are $\{A\}$, $\{B\}$, and $\{C,C'\}$. Their angle sums are $2\pi/p$, $2\pi/q$, and $2\pi/r$, where $2\pi/\infty=0$ for ideal vertices. So the nontrivial stabilisers have the orders $m_1,\dots,m_t$ by {prf:ref}`prop-fundamental-polygon-stabilisers`, and there are $s=3-t$ cusps by {prf:ref}`thm-cusps-ideal-vertices`. The coarea is $2\pi(1-\frac1p-\frac1q-\frac1r)$. If $g$ is the genus, {prf:ref}`thm-fuchsian-signature-area` gives the coarea $2\pi(2g-2+3-\frac1p-\frac1q-\frac1r)$. Hence $g=0$.
:::

:::{prf:theorem} The least coarea
:label: thm-least-coarea

1. The coarea of every Fuchsian group is at least $\pi/21$. It is equal to $\pi/21$ if and only if the group has the signature $(0;2,3,7;0)$. The triangle group $\Delta(2,3,7)$ has this signature.
1. The coarea of every Fuchsian group with a cusp is at least $\pi/3$. It is equal to $\pi/3$ if and only if the group has the signature $(0;2,3;1)$. The modular group $\operatorname{PSL}_2(\mathbb{Z})$ has this signature.
:::

:::{prf:proof}
Let $(g;m_1,\dots,m_r;s)$ be the signature of a Fuchsian group of finite coarea. We put $m_i=\infty$ for $r<i\le t=r+s$. By {prf:ref}`thm-fuchsian-signature-area` the coarea is $2\pi E$ with
$$
E=2g-2+\sum_{i=1}^t\Bigl(1-\frac1{m_i}\Bigr)>0,
$$
and every term of the sum is at least $\frac12$, and equal to $1$ if $m_i=\infty$.

(1) If $g\ge2$, then $E\ge2$. If $g=1$, then $E>0$ implies $t\ge1$ and $E\ge\frac12$. Let $g=0$. Then $E=t-2-\sum1/m_i$, so $t\ge3$. If $t\ge5$, then $E\ge t-2-\frac t2\ge\frac12$. If $t=4$, not all $m_i$ are equal to $2$, so $E\ge2-\frac32-\frac13=\frac16$. Let $t=3$ and $m_1\le m_2\le m_3$. If $m_1\ge3$, not all $m_i$ are equal to $3$, so $E\ge1-\frac23-\frac14=\frac1{12}$. Let $m_1=2$. Then $m_2\ge3$. If $m_2\ge5$, then $E\ge\frac12-\frac25=\frac1{10}$. If $m_2=4$, then $E=\frac14-\frac1{m_3}$ and $m_3\ge5$, so $E\ge\frac1{20}$. If $m_2=3$, then $E=\frac16-\frac1{m_3}$ and $m_3\ge7$, so $E\ge\frac1{42}$, with equality only for $m_3=7$. All other lower bounds are greater than $\frac1{42}$. This proves the first two statements. The last one is {prf:ref}`prop-triangle-group-signature`.

(2) Let $s\ge1$. If $g\ge1$, then $E\ge1$. If $g=0$ and $t\ge4$, then $E\ge t-2-\frac{t-1}2\ge\frac12$. If $g=0$ and $t=3$, let $m_1\le m_2\le m_3=\infty$. Then $E=1-\frac1{m_1}-\frac1{m_2}>0$, so $m_2\ge3$ and $E\ge1-\frac12-\frac13=\frac16$, with equality only for $m_1=2$, $m_2=3$. The coarea of the modular group is $\pi/3$ ({prf:ref}`ex-modular-group-presentation`), and it has a cusp. So its signature is $(0;2,3;1)$.
:::

## Subgroups of finite index

:::{prf:theorem} Riemann–Hurwitz formula
:label: thm-riemann-hurwitz-fuchsian

Let $\Gamma$ have finite coarea, and let $\Delta$ be a subgroup of $\Gamma$ of finite index $n$.

1. The map $f\colon X(\Delta)\to X(\Gamma)$ that takes $\Delta z$ to $\Gamma z$, and the class of a cusp $\xi$ for $\Delta$ to its class for $\Gamma$, is holomorphic. Its multiplicity is $[\Gamma_z:\Delta_z]$ at the point $\Delta z$, and $[\Gamma_\xi:\Delta_\xi]$ at the class of $\xi$.
1. For every $y\in X(\Gamma)$ the sum of the multiplicities $e_x$ of $f$ at the points $x$ with $f(x)=y$ is $n$.
1. Let $g(\Delta)$ and $g(\Gamma)$ be the genera of $X(\Delta)$ and $X(\Gamma)$. Then
   $$
   2g(\Delta)-2=n(2g(\Gamma)-2)+\sum_{x\in X(\Delta)}(e_x-1).
   $$
:::

:::{prf:proof}
(1) The map is well defined, since both groups have the same cusps ({prf:ref}`prop-cusps-finite-index`(1)). Let $\pi_\Delta$ and $\pi_\Gamma$ be the projections of $\mathbb{H}$. Since $f\circ\pi_\Delta=\pi_\Gamma$, the map $f$ is holomorphic on $\Delta\backslash\mathbb{H}$ by {prf:ref}`thm-fuchsian-quotient-riemann-surface`(3). The multiplicity of a composition is the product of the multiplicities. So the multiplicity of $f$ at $\Delta z$ is $|\Gamma_z|/|\Delta_z|=[\Gamma_z:\Delta_z]$. Let $\xi$ be a cusp with the scaling $\sigma$, and let $m=[\Gamma_\xi:\Delta_\xi]$. By {prf:ref}`prop-cusp-coordinate`(4) the coordinates at $\xi$ for the two groups satisfy $q=q_\Delta^m$. So $f$ is given by $x\mapsto x^m$ in the charts of {prf:ref}`thm-compactified-quotient-riemann-surface`(2).

(2) If $y$ is a class of cusps, this is {prf:ref}`prop-cusps-finite-index`(3). For $y=\Gamma z$ with $z\in\mathbb{H}$ the proof is the same, with $z$ in the place of $\xi$: the group $\Gamma_z$ acts on the $n$ cosets $\Delta\gamma$ by multiplication from the right, the orbit of $\Delta\gamma$ has $[\Gamma_{\gamma z}:\Delta_{\gamma z}]$ elements, and the orbits correspond to the points $\Delta\gamma z$.

(3) For a point $y=\Gamma z$ of $\Gamma\backslash\mathbb{H}$ let $\theta(y)=1-1/|\Gamma_z|$, and for a class $y$ of cusps let $\theta(y)=1$. By {prf:ref}`thm-fuchsian-signature-area` the coarea of $\Gamma$ is $2\pi(2g(\Gamma)-2+\sum_y\theta(y))$. We define $\theta(x)$ for $x\in X(\Delta)$ in the same way with the group $\Delta$. Then $1-\theta(x)=e_x(1-\theta(y))$ for $f(x)=y$, by (1). Summing over all $x$ with $f(x)=y$ and using (2), we obtain
$$
\sum_{f(x)=y}\bigl(1-\theta(x)\bigr)=n\bigl(1-\theta(y)\bigr).
$$
Hence
$$
n\theta(y)-\sum_{f(x)=y}\theta(x)=n-\sum_{f(x)=y}1=\sum_{f(x)=y}(e_x-1).
$$
The coarea of $\Delta$ is the product of $n$ and the coarea of $\Gamma$ ({prf:ref}`prop-coarea`(3)). Therefore
$$
2g(\Delta)-2=n(2g(\Gamma)-2)+n\sum_y\theta(y)-\sum_x\theta(x)=n(2g(\Gamma)-2)+\sum_x(e_x-1).
$$
All these sums have only finitely many terms that are not zero.
:::

:::{prf:corollary} Genus of subgroups of the modular group
:label: cor-genus-modular-subgroups

Let $\Delta$ be a subgroup of $\operatorname{PSL}_2(\mathbb{Z})$ of finite index $n$. Let $\varepsilon_2$ and $\varepsilon_3$ be the numbers of the orbits of $\Delta$ in $\mathbb{H}$ whose points have a stabiliser of the order $2$ and $3$, and let $\varepsilon_\infty$ be the number of cusps of $\Delta$. The genus of $X(\Delta)$ is
$$
1+\frac n{12}-\frac{\varepsilon_2}4-\frac{\varepsilon_3}3-\frac{\varepsilon_\infty}2.
$$
:::

:::{prf:proof}
The stabilisers in $\operatorname{PSL}_2(\mathbb{Z})$ have the orders $1$, $2$, and $3$ by {prf:ref}`thm-least-coarea`(2), so the same holds for the stabilisers in $\Delta$. The coarea of $\Delta$ is $n\pi/3$. If $g$ is the genus, {prf:ref}`thm-fuchsian-signature-area` gives $\frac n6=2g-2+\frac{\varepsilon_2}2+\frac{2\varepsilon_3}3+\varepsilon_\infty$.
:::

:::{prf:corollary} Hurwitz's bound
:label: cor-hurwitz-bound

Let $\Gamma\backslash\mathbb{H}$ be compact, and let $\Delta$ be a normal subgroup of $\Gamma$ of finite index that contains no elliptic elements. The genus $g$ of the compact Riemann surface $\Delta\backslash\mathbb{H}$ is at least $2$. The finite group $\Gamma/\Delta$ acts faithfully on this surface by biholomorphic maps, and
$$
|\Gamma/\Delta|\le84(g-1).
$$
:::

:::{prf:proof}
The group $\Gamma$ has finite coarea and no parabolic elements by {prf:ref}`cor-cocompact-no-parabolic`. So $\Delta$ has the signature $(g;\,;0)$, and its coarea is $2\pi(2g-2)$. It is positive, so $g\ge2$. The coarea of $\Gamma$ is at least $\pi/21$ by {prf:ref}`thm-least-coarea`. Hence $4\pi(g-1)=|\Gamma/\Delta|$ times the coarea of $\Gamma$ is at least $|\Gamma/\Delta|\,\pi/21$, and this is the bound.

Since $\Delta$ is normal, every $\gamma\in\Gamma$ defines a map $\Delta z\mapsto\Delta\gamma z$. It is holomorphic by {prf:ref}`thm-fuchsian-quotient-riemann-surface`(3), and so is its inverse, which belongs to $\gamma^{-1}$. If it is the identity, let $z\in\mathbb{H}$ be a point with a trivial stabiliser in $\Gamma$. Then $\gamma z=\delta z$ for some $\delta\in\Delta$, so $\gamma=\delta$. So $\Gamma/\Delta$ acts faithfully.
:::

:::{prf:example} Subgroups of the modular group
:label: ex-signatures-modular-subgroups

The groups $\Gamma(N)$ and $\Gamma_0(N)$ are those of {prf:ref}`ex-congruence-subgroup-cusps`. An elliptic element of $\operatorname{PSL}_2(\mathbb{Z})$ is represented by a matrix $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ whose trace is an integer $t$ with $|t|<2$.

The group $\Gamma(2)$ has the index $6$ and three cusps. For a matrix as above that is congruent to the identity matrix modulo $2$, the numbers $a$ and $d$ are odd, so $t=0$ and $d=-a$. The numbers $b$ and $c$ are even, so $1=ad-bc\equiv-a^2\equiv-1$ modulo $4$, which is impossible. So $\Gamma(2)$ contains no elliptic elements. The genus is $1+\frac6{12}-\frac32=0$, and the signature is $(0;\,;3)$.

The group $\Gamma_0(11)$ has the index $12$ and two cusps. If $11$ divides $c$, then $a(t-a)=ad\equiv1$ modulo $11$, so $a^2-ta+1\equiv0$, and $t^2-4$ is a square modulo $11$. But $t^2-4$ is $-4\equiv7$ or $-3\equiv8$, and the squares modulo $11$ are $0,1,3,4,5,9$. So $\Gamma_0(11)$ contains no elliptic elements. The genus is $1+\frac{12}{12}-\frac22=1$, and the signature is $(1;\,;2)$.

The group of the side pairing in {prf:ref}`ex-surface-groups` has only trivial stabilisers and no cusps. Its signature is $(\gamma;\,;0)$, where $\gamma\ge2$ is the genus.
:::

% history

Poincaré defined the genus of a Fuchsian group in the memoir of 1882. He glued the paired sides of a generating polygon to obtain a closed surface, took the genus of this surface as the genus of the group, and computed it from the numbers of the vertices, the sides, and the cycles by the formula for the Euler characteristic (Section VIII of {cite}`Poincare1882`). If the polygon has sides on the real axis, he glued it to its mirror image first.

The formula for the area in terms of the signature is in Katok's lecture notes for groups with a compact quotient, with the proof that is given here, and in Voight's book for all groups of finite coarea (Theorem 15.1 of {cite}`Katok2010`) (Proposition 37.7.4 of {cite}`Voight2021`). The proof uses that the number of the vertices minus the number of the edges plus the number of the faces does not depend on the division of the surface, for which Hatcher's book is a reference (Theorem 2.44 of {cite}`Hatcher2002`). Martin's survey attributes it to Siegel, as a refinement of an area formula of Poincaré and Klein, together with the theorem that $\pi/21$ is the least coarea
(Theorems 2.1 and 2.2 of {cite}`Martin2013`). Conversely, for given numbers $g\ge0$ and $m_1,\dots,m_r\ge2$ for which the area in the formula with $s=0$ is positive, there is a Fuchsian group with the signature $(g;m_1,\dots,m_r;0)$. Katok's notes name this theorem after Poincaré, and say that a rigorous proof was given much later (Theorem 15.2 of {cite}`Katok2010`).

The survey of Martin derives Hurwitz's theorem on the symmetries of a compact Riemann surface from the least coarea, as in {prf:ref}`cor-hurwitz-bound`, and names Siegel and Macbeath for the connection between the two (Section 2 of {cite}`Martin2013`). Hurwitz's theorem says that such a surface of genus $g\ge2$ has at most $84(g-1)$ biholomorphic maps onto itself.

The compactification by the cusps is presented here as in the book of Diamond and Shurman, who treat the congruence subgroups of the modular group. They derive the formula for the genus from the Riemann–Hurwitz formula (Section 2.4 and Theorem 3.1.1 of {cite}`DiamondShurman2005`).

% formalisation-note

The Riemann surfaces of this page are formalised in Tau Ceti (the Tau Ceti contributors), in the folder `TauCeti/Analysis/Complex/Fuchsian`. The quotient of the half-plane is in the files `CoarseQuotient.lean`, `Ramification.lean`, and `Descent.lean`, and the compactified quotient in the folder `Compactification`, which also contains the area formula (`Signature.lean`) and the Riemann–Hurwitz formula. The least coarea is in `MinimalArea.lean`, and the
triangle groups are in the folder `TriangleOrder`. In Lean the genus is defined by the Euler characteristic. The sums over orbits are finite sums over the set of all orbits, and the number of cusps is the cardinality of the set of their classes. {prf:ref}`cor-hurwitz-bound` is not formalised in this form. The same bound for finite tame groups of automorphisms of an algebraic function field is in `TauCeti/FieldTheory/FunctionField/Automorphism/HurwitzBound.lean`.
