(sec-fundamental-group-circle)=
# The fundamental group of the circle

A loop in the circle runs around the circle a certain number of times. This number, which is negative if the loop runs in the opposite direction, is its winding number. Two loops with the same base point are homotopic if and only if they have the same winding number, and every integer occurs. So the fundamental group of the circle is isomorphic to $\mathbb{Z}$ ({prf:ref}`thm-fundamental-group-circle`).

For the proof a loop $\gamma$ in $\mathbb{T}_p=\mathbb{R}/p\mathbb{Z}$ is lifted to a path $\Gamma$ in $\mathbb{R}$. The difference $\Gamma(1)-\Gamma(0)$ is a multiple of $p$, and it does not change if $\gamma$ is replaced by a homotopic loop. In the same way a loop in the plane that does not pass through a point $a$ has a winding number about $a$ ({prf:ref}`def-winding-number`). Its properties are collected in {prf:ref}`prop-winding-number-properties`. They imply that the fundamental group of the punctured plane is isomorphic to $\mathbb{Z}$ too ({prf:ref}`cor-punctured-plane`), and that every continuous map of a closed disc to itself has a fixed point ({prf:ref}`thm-brouwer-disc`).

A *loop* in a topological space $X$ is a path $\gamma$ in $X$ with $\gamma(0)=\gamma(1)$, and it is a loop at the point $\gamma(0)$. The group $\mathbb{T}_p$ and its projection $\pi_p\colon\mathbb{R}\to\mathbb{T}_p$ are treated on [](#sec-circle-group), covering maps and lifts on [](#sec-covering-maps) and [](#sec-covering-lifts). Let $\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$ and $e(t)=e^{2\pi it}$ for $t\in\mathbb{R}$. The map $e\colon\mathbb{R}\to\mathbb{S}$ is a covering map ({prf:ref}`ex-covering-maps`(1)), and $e(s)=e(t)$ if and only if $s-t\in\mathbb{Z}$.

## Winding numbers

:::{prf:definition} Winding number
:label: def-winding-number

Let $p>0$ be a real number and $\gamma$ a loop in $\mathbb{T}_p$. The projection $\pi_p$ is a covering map ({prf:ref}`ex-quotient-covering-maps`(1)), so there is a continuous map $\Gamma\colon[0,1]\to\mathbb{R}$ with $\pi_p\circ\Gamma=\gamma$ ({prf:ref}`thm-path-lifting`). The *winding number* of $\gamma$ is
$$
w(\gamma)=\frac{\Gamma(1)-\Gamma(0)}p.
$$
It is an integer, because $\pi_p(\Gamma(1))=\pi_p(\Gamma(0))$. It does not depend on $\Gamma$: if $\Gamma'$ is another lift of $\gamma$, then $\frac{\Gamma'-\Gamma}p$ is a continuous function on $[0,1]$ with values in $\mathbb{Z}$, so it is constant.

Let $a\in\mathbb{C}$ and let $\gamma$ be a loop in $\mathbb{C}\setminus\{a\}$. Since $e$ is a covering map ({prf:ref}`ex-covering-maps`(1)), there is a continuous function $\theta\colon[0,1]\to\mathbb{R}$ with
$$
\gamma(s)=a+|\gamma(s)-a|\,e(\theta(s))\qquad(0\le s\le1).
$$
The *winding number* of $\gamma$ about $a$ is the integer $w(\gamma,a)=\theta(1)-\theta(0)$. It does not depend on $\theta$ for the same reason. It is the winding number of the loop $s\mapsto\theta(s)+\mathbb{Z}$ in $\mathbb{T}_1=\mathbb{R}/\mathbb{Z}$.
:::

:::{prf:definition} Free homotopy of loops
:label: def-free-homotopy

Let $\gamma$ and $\delta$ be loops in a topological space $X$. They are *freely homotopic* in $X$ if there is a homotopy $h\colon[0,1]\times[0,1]\to X$ from $\gamma$ to $\delta$ such that $h(0,t)=h(1,t)$ for every $t\in[0,1]$. So the maps $s\mapsto h(s,t)$ are loops, but their base point may change.
:::

:::{prf:proposition} Properties of the winding number
:label: prop-winding-number-properties

Let $a\in\mathbb{C}$, and let $\gamma$ and $\delta$ be loops in $\mathbb{C}\setminus\{a\}$.

1. The loops $\gamma$ and $\delta$ are freely homotopic in $\mathbb{C}\setminus\{a\}$ if and only if $w(\gamma,a)=w(\delta,a)$. If $\gamma$ and $\delta$ are loops at the same point, they are homotopic as paths ({prf:ref}`def-path-homotopy`) if and only if $w(\gamma,a)=w(\delta,a)$. In the same way loops in $\mathbb{T}_p$ are freely homotopic if and only if their winding numbers are equal.
1. If $|\gamma(s)-\delta(s)|<|\gamma(s)-a|+|\delta(s)-a|$ for all $s\in[0,1]$, then $w(\gamma,a)=w(\delta,a)$.
1. The winding number of a constant loop is $0$, and $w(\overline{\gamma},a)=-w(\gamma,a)$. If $\gamma(0)=\delta(0)$, then $w(\gamma\cdot\delta,a)=w(\gamma,a)+w(\delta,a)$.
1. If $a=0$, the loop $s\mapsto\gamma(s)\delta(s)$ in $\mathbb{C}\setminus\{0\}$ has the winding number $w(\gamma,0)+w(\delta,0)$ about $0$.
1. Let $\varepsilon$ be a loop in $\mathbb{C}$. The function $b\mapsto w(\varepsilon,b)$ is locally constant on $\mathbb{C}\setminus\varepsilon([0,1])$, and $w(\varepsilon,b)=0$ if $|b|>|\varepsilon(s)|$ for all $s\in[0,1]$.

:::

:::{prf:proof}
Let $\gamma=a+\rho\,e(\theta)$ and $\delta=a+\sigma\,e(\eta)$ with continuous functions $\rho,\sigma\colon[0,1]\to(0,\infty)$ and $\theta,\eta\colon[0,1]\to\mathbb{R}$.

(1) Let $h$ be a free homotopy from $\gamma$ to $\delta$ in $\mathbb{C}\setminus\{a\}$. The map $(s,t)\mapsto(h(s,t)-a)/|h(s,t)-a|$ to $\mathbb{S}$ has a lift $H\colon[0,1]\times[0,1]\to\mathbb{R}$ through $e$ with $H(s,0)=\theta(s)$, by {prf:ref}`thm-homotopy-lifting`. For every $t$ the number $H(1,t)-H(0,t)$ is the winding number of the loop $s\mapsto h(s,t)$ about $a$. It is an integer that depends continuously on $t$, so it is constant. Hence $w(\gamma,a)=w(\delta,a)$. If $\gamma$ and $\delta$ are homotopic paths with the same end points, a homotopy of paths is a free homotopy.

Conversely let $w(\gamma,a)=w(\delta,a)$. Put
$$
h(s,t)=a+\rho(s)^{1-t}\sigma(s)^t\,e((1-t)\theta(s)+t\eta(s))\qquad(s,t\in[0,1]).
$$
This is a homotopy from $\gamma$ to $\delta$ in $\mathbb{C}\setminus\{a\}$. The numbers $(1-t)\theta(1)+t\eta(1)$ and $(1-t)\theta(0)+t\eta(0)$ differ by the integer $w(\gamma,a)$, and $\rho$ and $\sigma$ have the same values at $0$ and at $1$. So $h(0,t)=h(1,t)$, and $h$ is a free homotopy. If $\gamma(0)=\delta(0)$, then $\rho(0)=\sigma(0)$, and $\theta(0)-\eta(0)$ is an integer. We can add this integer to $\eta$, and then $\theta(0)=\eta(0)$. In this case $h(0,t)=\gamma(0)=h(1,t)$ for all $t$, so $h$ is a homotopy of paths.

For loops in $\mathbb{T}_p$ the proof is the same, with the covering map $\pi_p$ in place of $e$ and without the factors $\rho$ and $\sigma$.

(2) If $a=(1-t)\gamma(s)+t\delta(s)$ for some $s,t\in[0,1]$, then $a$ belongs to the segment from $\gamma(s)$ to $\delta(s)$, and $|\gamma(s)-\delta(s)|=|\gamma(s)-a|+|a-\delta(s)|$. This is excluded. So $(s,t)\mapsto(1-t)\gamma(s)+t\delta(s)$ is a free homotopy from $\gamma$ to $\delta$ in $\mathbb{C}\setminus\{a\}$, and the assertion follows from (1).

(3) For a constant loop $\theta$ can be chosen constant. The function $s\mapsto\theta(1-s)$ belongs to $\overline{\gamma}$. If $\gamma(0)=\delta(0)$, then $\theta(1)-\eta(0)$ is an integer $k$. The function that is $\theta(2s)$ for $s\le\frac12$ and $\eta(2s-1)+k$ for $s\ge\frac12$ is continuous, and it belongs to $\gamma\cdot\delta$. The difference of its values at $1$ and $0$ is $\eta(1)+k-\theta(0)=\eta(1)-\eta(0)+\theta(1)-\theta(0)$.

(4) If $a=0$, then $\gamma\delta=\rho\sigma\,e(\theta+\eta)$.

(5) For $b\notin\varepsilon([0,1])$ we have $w(\varepsilon,b)=w(\varepsilon-b,0)$. Let $r>0$ be the minimum of $|\varepsilon(s)-b|$ for $s\in[0,1]$. If $|c-b|<r$, then $|(\varepsilon(s)-b)-(\varepsilon(s)-c)|=|c-b|<|\varepsilon(s)-b|$ for all $s$, so $w(\varepsilon-c,0)=w(\varepsilon-b,0)$ by (2). If $|b|>|\varepsilon(s)|$ for all $s$, we apply (2) to the point $b$, the loop $\varepsilon$, and the constant loop $0$. Since $|\varepsilon(s)-0|<|0-b|$, the winding number of $\varepsilon$ about $b$ is that of a constant loop, which is $0$.
:::

By (5) the winding number $w(\varepsilon,b)$ is constant on every connected component of $\mathbb{C}\setminus\varepsilon([0,1])$, and it is $0$ on the unbounded component.

## Fundamental groups

:::{prf:theorem} Fundamental group of the circle
:label: thm-fundamental-group-circle

Let $p>0$ be a real number and $u\in\mathbb{T}_p$.

1. The map $[\gamma]\mapsto w(\gamma)$ is an isomorphism from $\pi_1(\mathbb{T}_p,u)$ onto $\mathbb{Z}$.
1. Let $x\in\mathbb{R}$ be a number with $\pi_p(x)=u$ and $n\in\mathbb{Z}$. The loop $s\mapsto\pi_p(x+nps)$ has the winding number $n$. So $\pi_1(\mathbb{T}_p,u)$ is an infinite cyclic group, and it is generated by the class of the loop $s\mapsto\pi_p(x+ps)$.
1. The group $\pi_n(\mathbb{T}_p,u)$ is trivial for every $n\ge2$.

:::

:::{prf:proof}
Let $x\in\mathbb{R}$ with $\pi_p(x)=u$. If $\alpha\colon[0,1]^n\to\mathbb{R}$ is a continuous map with the constant value $x$ on the boundary of $[0,1]^n$, then $(s,t)\mapsto(1-t)\alpha(s)+tx$ is a homotopy relative to the boundary from $\alpha$ to a constant map. So $\pi_n(\mathbb{R},x)$ is trivial for every $n\ge1$. In particular $\mathbb{R}$ is simply connected, and (3) follows from {prf:ref}`thm-covering-fundamental-group`(2).

The projection $\pi_p$ is a quotient covering map with the group $p\mathbb{Z}$, which acts by translations ({prf:ref}`ex-quotient-covering-maps`(1)). By {prf:ref}`thm-fundamental-group-orbit-space`(2) and (4) there is an isomorphism $\varphi_x\colon\pi_1(\mathbb{T}_p,u)\to p\mathbb{Z}$ with $x\cdot\alpha=x+\varphi_x(\alpha)$ for all $\alpha\in\pi_1(\mathbb{T}_p,u)$. If $\Gamma$ is the lift of a loop $\gamma$ at $u$ with $\Gamma(0)=x$, then $x\cdot[\gamma]=\Gamma(1)$ by {prf:ref}`def-monodromy`. So $\varphi_x([\gamma])=\Gamma(1)-\Gamma(0)=p\,w(\gamma)$. This proves (1). The path $s\mapsto x+nps$ is a lift of the loop in (2), so this loop has the winding number $n$, and the rest of (2) follows from (1).
:::

:::{prf:corollary} The unit circle and the punctured plane
:label: cor-punctured-plane

1. Let $a\in\mathbb{C}$ and $z\in\mathbb{C}\setminus\{a\}$. The map $[\gamma]\mapsto w(\gamma,a)$ is an isomorphism from $\pi_1(\mathbb{C}\setminus\{a\},z)$ onto $\mathbb{Z}$. The group is generated by the class of the loop $s\mapsto a+(z-a)e(s)$.
1. Let $z\in\mathbb{S}$. The map $[\gamma]\mapsto w(\gamma,0)$ is an isomorphism from $\pi_1(\mathbb{S},z)$ onto $\mathbb{Z}$. The group is generated by the class of the loop $s\mapsto z\,e(s)$. The groups $\pi_n(\mathbb{S},z)$ with $n\ge2$ are trivial.
1. The spaces $\mathbb{S}$ and $\mathbb{C}\setminus\{a\}$ are not simply connected, and they are not contractible.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-winding-number-properties`(1) the map is well defined and injective, and by {prf:ref}`prop-winding-number-properties`(3) it is a homomorphism. The loop $s\mapsto a+(z-a)e(s)$ has the winding number $1$ about $a$.

(2) The map $t+\mathbb{Z}\mapsto e(t)$ is a homeomorphism from $\mathbb{T}_1=\mathbb{R}/\mathbb{Z}$ onto $\mathbb{S}$ ({prf:ref}`thm-circle-isomorphism`(1)). It maps the loop $s\mapsto\Gamma(s)+\mathbb{Z}$ to the loop $e\circ\Gamma$, whose winding number about $0$ is $\Gamma(1)-\Gamma(0)$. So the assertions follow from {prf:ref}`thm-fundamental-group-circle`.

(3) The fundamental groups are not trivial, and contractible spaces are simply connected ({prf:ref}`prop-simply-connected-permanence`(2)).
:::

:::{prf:corollary} Tori
:label: cor-fundamental-group-torus

Let $p>0$ be a real number, let $n\ge1$, and let $u\in\mathbb{T}_p^n$. The map that sends the class of a loop $\gamma=(\gamma_1,\dots,\gamma_n)$ to $(w(\gamma_1),\dots,w(\gamma_n))$ is an isomorphism from $\pi_1(\mathbb{T}_p^n,u)$ onto $\mathbb{Z}^n$. The groups $\pi_k(\mathbb{T}_p^n,u)$ with $k\ge2$ are trivial. If $m\ge1$ is an integer different from $n$, the spaces $\mathbb{T}_p^m$ and $\mathbb{T}_p^n$ are not homotopy equivalent.
:::

:::{prf:proof}
The first assertion follows from {prf:ref}`thm-fundamental-group-circle`(1) and {prf:ref}`prop-fundamental-group-products`. The second assertion follows from {prf:ref}`thm-fundamental-group-circle`(3) and {prf:ref}`prop-homotopy-groups-functorial`(3). The groups $\mathbb{Z}^m$ and $\mathbb{Z}^n$ are not isomorphic for $m\ne n$, because $\mathbb{Z}^n/2\mathbb{Z}^n$ has $2^n$ elements. So the last assertion follows from {prf:ref}`thm-fundamental-group-homotopy`(2).
:::

## Maps of the disc

:::{prf:theorem} Brouwer's fixed point theorem for the disc
:label: thm-brouwer-disc

Let $D=\{z\in\mathbb{C}:|z|\le1\}$. Every continuous map $f\colon D\to D$ has a fixed point, that is, there is a $z\in D$ with $f(z)=z$.
:::

:::{prf:proof}
Suppose that $f(z)\ne z$ for all $z\in D$. For $t\in[0,1]$ let $\gamma_t(s)=t\,e(s)-f(t\,e(s))$. The map $(s,t)\mapsto\gamma_t(s)$ is a free homotopy in $\mathbb{C}\setminus\{0\}$ from the constant loop $\gamma_0$ to $\gamma_1$. So $w(\gamma_1,0)=0$ by {prf:ref}`prop-winding-number-properties`(1) and (3). The loop $e$ on $[0,1]$ has the winding number $1$ about $0$, and
$$
|\gamma_1(s)-e(s)|=|f(e(s))|\le1=|e(s)|<|\gamma_1(s)|+|e(s)|\qquad(0\le s\le1),
$$
because $\gamma_1(s)\ne0$. So $w(\gamma_1,0)=1$ by {prf:ref}`prop-winding-number-properties`(2). This is a contradiction.
:::

:::{prf:corollary} No retraction of the disc onto the circle
:label: cor-no-retraction-disc

Let $D=\{z\in\mathbb{C}:|z|\le1\}$. There is no continuous map $r\colon D\to\mathbb{S}$ with $r(z)=z$ for all $z\in\mathbb{S}$.
:::

:::{prf:proof}
Let $r$ be such a map. By {prf:ref}`thm-brouwer-disc` there is a $z\in D$ with $-r(z)=z$. Then $|z|=1$, so $r(z)=z$ and $z=-z$, which is impossible.
:::

% history

The number of times that a closed curve winds around a point is a special case of the degree of a
map. Brouwer defined the degree of a continuous map of a closed orientable manifold to a manifold
of the same dimension in 1911, by means of approximations by simplicial maps, and he showed that
two maps which can be deformed continuously into each other have the same degree (p. 105 of
{cite}`Brouwer1911`). According to Brown he introduced it as a replacement for the index of
Kronecker from 1869, which is defined for differentiable maps (Section 2 of
{cite}`Brown1999FixedPoint`).

At the end of the same paper Brouwer derives the theorem that a continuous map of an
$n$-dimensional ball to itself has a fixed point (Satz 4 of {cite}`Brouwer1911`).
{prf:ref}`thm-brouwer-disc` is the case $n=2$; for all $n$ see also {prf:ref}`thm-brouwer-fixed-point`. Brown reports that Bohl had published in 1904, with
a proof for differentiable maps, a result that is equivalent to Brouwer's theorem in every
dimension. It says that a cube in the $n$-dimensional space has no map to the complement of its
centre that is the identity on the boundary. He credits Borsuk with the observation, made in 1931,
that the fixed point theorem is equivalent to the absence of retractions as in
{prf:ref}`cor-no-retraction-disc` (Section 2 of {cite}`Brown1999FixedPoint`).

The proof of {prf:ref}`thm-fundamental-group-circle` by lifts to the real line is in the books of
Hatcher (Section 1.1 of {cite}`Hatcher2002`) and Munkres (Section 54 of {cite}`Munkres2000`). Tom
Dieck computes the fundamental group of the circle from an open covering by two intervals instead,
and he defines the winding number as a degree (Section 2.7 of {cite}`tomDieck2008`). The
definition of the winding number by lifts is that of Munkres (Section 66 of {cite}`Munkres2000`).

% formalisation-note

{prf:ref}`thm-fundamental-group-circle`(1) and the first assertion of {prf:ref}`thm-fundamental-group-circle`(2) are formalised in Mathlib, in the file `Topology/Covering/FundamentalGroupCircle.lean`, by Ruize Chen. There the isomorphism is defined by the action of $p\mathbb{Z}$ on $\mathbb{R}$, and the formula for the winding number of {prf:ref}`def-winding-number` is a theorem. The higher homotopy groups, the winding numbers of loops in the plane, and the other results of this page are not in this file.
