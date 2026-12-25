---
description: "Kleinian groups: discrete groups of isometries of hyperbolic three-space, proper discontinuity, torsion, and the hyperbolic manifolds that are their quotients."
---

(sec-kleinian-groups)=
# Kleinian groups

A Kleinian group is a discrete subgroup of $\operatorname{PSL}_2(\mathbb{C})$. It acts on hyperbolic three-space by isometries, and the space of its orbits is a complete metric space. If the group has no elements of finite order except the identity, every point of
this space has a neighbourhood that is isometric to a ball of hyperbolic three-space ({prf:ref}`thm-kleinian-quotient`).

For example, let $\Lambda$ be the group of the complex numbers $m+ni$ with integers $m$ and $n$. The maps $(z,t)\mapsto(z+\lambda,t)$ with $\lambda\in\Lambda$ form a Kleinian group. The orbit of a point $(z,t)$ is determined by the height $t$ and by the class of $z$ in the torus
$\mathbb{C}/\Lambda$. So the space of the orbits is the product of a torus and a half-line ({prf:ref}`ex-kleinian-translations`).

This page contains:

- {prf:ref}`def-kleinian-group`: Kleinian groups;
- {prf:ref}`thm-kleinian-action`: they are the groups that act properly discontinuously on hyperbolic three-space;
- {prf:ref}`prop-kleinian-torsion`: fixed points, elements of finite order, and free actions;
- {prf:ref}`thm-kleinian-quotient`: the distance on the space of the orbits;
- {prf:ref}`ex-kleinian-translations`: groups of translations;
- {prf:ref}`ex-kleinian-cyclic`: cyclic groups;
- {prf:ref}`ex-fuchsian-kleinian`: Fuchsian groups are Kleinian groups.

Throughout, $\mathbb{H}^3=\{(z,t):z\in\mathbb{C},\ t>0\}$ is hyperbolic three-space with the hyperbolic distance $d$, and $B(p,r)=\{q\in\mathbb{H}^3:d(p,q)<r\}$. The letter $j$ denotes the point $(0,1)$, and the point $(z,t)$ is identified with the quaternion $z+tj$, as on
[](#sec-hyperbolic-three-space). The group $\operatorname{PSL}_2(\mathbb{C})=\operatorname{SL}_2(\mathbb{C})/\{1,-1\}$ has the quotient topology. If $g\in\operatorname{PSL}_2(\mathbb{C})$ is the class of the matrix $A$, then $gp=Ap$ for $p\in\mathbb{H}^3$. This is an action by isometries
({prf:ref}`thm-sl2c-isometries`). The stabiliser of $p$ in a group $\Gamma$ is $\Gamma_p=\{g\in\Gamma:gp=p\}$. A group is *torsion-free* if none of its elements except the identity has finite order. The letter $\mathbb{H}$ denotes the upper half-plane.

## Discrete groups

:::{prf:definition} Kleinian groups
:label: def-kleinian-group

A *Kleinian group* is a discrete subgroup of $\operatorname{PSL}_2(\mathbb{C})$.
:::

Every subgroup of a Kleinian group $\Gamma$ is a Kleinian group, and so is $g\Gamma g^{-1}$ for every $g\in\operatorname{PSL}_2(\mathbb{C})$. If two subgroups of $\operatorname{PSL}_2(\mathbb{C})$ are commensurable, for example if one of them has finite index in the other, and one of them is a Kleinian
group, then so is the other one ({prf:ref}`cor-commensurable-discrete`).

:::{prf:theorem} Kleinian groups act properly discontinuously
:label: thm-kleinian-action

1. A subgroup of $\operatorname{PSL}_2(\mathbb{C})$ is a Kleinian group if and only if it acts properly discontinuously on $\mathbb{H}^3$.
1. Let $\Gamma$ be a Kleinian group. Then $\Gamma$ is countable. For all $p,q\in\mathbb{H}^3$ and $r\ge0$ there are only finitely many $g\in\Gamma$ with $d(p,gq)\le r$. In particular, the stabiliser of every point is finite.
:::

:::{prf:proof}
(1) Let $\Gamma$ be a subgroup of $\operatorname{PSL}_2(\mathbb{C})$, and let $\widetilde\Gamma$ be its inverse image under the projection $\varpi\colon\operatorname{SL}_2(\mathbb{C})\to\operatorname{PSL}_2(\mathbb{C})$, which is continuous and open. We first show that $\Gamma$ is discrete if and only if $\widetilde\Gamma$
is discrete. If $\Gamma$ is discrete, there is an open set $W$ with $W\cap\Gamma=\{1\}$. Then $\varpi^{-1}(W)\cap\widetilde\Gamma=\{1,-1\}$. So $1$ is an isolated point of $\widetilde\Gamma$, and $\widetilde\Gamma$ is discrete. If $\widetilde\Gamma$ is discrete, there is an open set $V$ with
$V\cap\widetilde\Gamma=\{1\}$. The set $\varpi(V)$ is open. If $\varpi(A)\in\Gamma$ for some $A\in V$, then $A\in\widetilde\Gamma$, so $A=1$. Hence $\varpi(V)\cap\Gamma=\{1\}$, and $\Gamma$ is discrete.

Let $K$ and $L$ be compact subsets of $\mathbb{H}^3$. The set $\{A\in\widetilde\Gamma:AK\cap L\ne\varnothing\}$ is the inverse image of $\{g\in\Gamma:gK\cap L\ne\varnothing\}$. So one of these two sets is finite if and only if the other one is. Hence the statement follows from {prf:ref}`thm-sl2c-proper-action`(2).

(2) The closed ball with the centre $p$ and the radius $r$ is compact ({prf:ref}`cor-hyperbolic-space-topology`). So it meets $g\{q\}$ for only finitely many $g\in\Gamma$ by (1). The group $\Gamma$ is the union of the finite sets $\{g\in\Gamma:d(j,gj)\le n\}$ with $n\in\mathbb{N}$, so it is countable.
:::

The stabilisers in a Fuchsian group are cyclic. This does not hold for Kleinian groups. For example, the classes of the two matrices
$$
A=\begin{pmatrix}i&0\\0&-i\end{pmatrix}\qquad\text{and}\qquad B=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
$$
commute, since $AB=-BA$, and both have the order $2$. So they generate a group of order $4$ that is not cyclic. The two matrices are unitary, so the group fixes the point $j$ ({prf:ref}`prop-sl2c-stabiliser`).

:::{prf:proposition} Fixed points and elements of finite order
:label: prop-kleinian-torsion

Let $\Gamma$ be a Kleinian group.

1. An element of $\Gamma$ has a fixed point in $\mathbb{H}^3$ if and only if it has finite order.
1. The group $\Gamma$ acts freely on $\mathbb{H}^3$, that is, the stabiliser of every point is trivial, if and only if $\Gamma$ is torsion-free.
1. If $\Gamma$ is torsion-free, then all subgroups of $\Gamma$ and the groups $g\Gamma g^{-1}$ with $g\in\operatorname{PSL}_2(\mathbb{C})$ are torsion-free Kleinian groups.
:::

:::{prf:proof}
(1) If $g\in\Gamma$ fixes the point $p$, then $g$ belongs to the group $\Gamma_p$, which is finite by {prf:ref}`thm-kleinian-action`(2). So $g$ has finite order. Conversely, let $g^m=1$ with $m\ge1$, and let $g$ be the class of the matrix $A$. Then $A^m$ is $1$ or $-1$. If $A$ itself is not $1$ or $-1$, then $A$ has a fixed point by
{prf:ref}`thm-sl2c-fixed-points`(2).

(2) follows from (1), since the action is free if and only if no element except the identity has a fixed point. (3) is clear.
:::

By {prf:ref}`thm-sl2c-fixed-points`(1) the fixed points of an element $g\ne1$ of finite order form a line of $\mathbb{H}^3$.

## The space of the orbits

:::{prf:theorem} The quotient by a Kleinian group
:label: thm-kleinian-quotient

Let $\Gamma$ be a Kleinian group, and let $\pi\colon\mathbb{H}^3\to\Gamma\backslash\mathbb{H}^3$ be the projection.

1. The formula
   $$
   \delta(\pi(p),\pi(q))=\min_{g\in\Gamma}d(p,gq)
   $$
   defines a distance on $\Gamma\backslash\mathbb{H}^3$. Its topology is the quotient topology.
1. Let $p\in\mathbb{H}^3$ be a point with a trivial stabiliser. There is $r>0$ such that $\pi$ is an isometry from $B(p,r)$ onto the open ball of $\delta$ with the centre $\pi(p)$ and the radius $r$.
1. If $\Gamma$ is torsion-free, then (2) holds for every point $p\in\mathbb{H}^3$, and $\pi$ is a covering map.
:::

:::{prf:proof}
(1) The minimum exists by {prf:ref}`thm-kleinian-action`(2). For $g,h\in\Gamma$ we have $d(gp,hq)=d(p,g^{-1}hq)$. So the minimum depends only on the orbits of $p$ and $q$, and it is symmetric in $p$ and $q$. It is $0$ only if $p=gq$ for some $g\in\Gamma$. Let $p,q,w\in\mathbb{H}^3$, and let
$g,h\in\Gamma$ be such that $\delta(\pi(p),\pi(q))=d(p,gq)$ and $\delta(\pi(q),\pi(w))=d(q,hw)$. Then
$$
\delta(\pi(p),\pi(w))\le d(p,ghw)\le d(p,gq)+d(gq,ghw)=\delta(\pi(p),\pi(q))+\delta(\pi(q),\pi(w)).
$$
So $\delta$ is a distance. Since the minimum exists, $\pi(B(p,r))$ is the open ball of $\delta$ with the centre $\pi(p)$ and the radius $r$. So $\pi$ is continuous and open for the topology of $\delta$, and this topology is the quotient topology.

(2) By {prf:ref}`thm-kleinian-action`(2) there is $r>0$ with $d(p,gp)\ge4r$ for all $g\in\Gamma$ with $g\ne1$. Let $q,q'\in B(p,r)$. Then $d(q,q')<2r$, and for $g\ne1$
$$
d(q,gq')\ge d(p,gp)-d(p,q)-d(gp,gq')>4r-2r=2r.
$$
So $\delta(\pi(q),\pi(q'))=d(q,q')$. The image of $B(p,r)$ is the ball in (2), as shown in the proof of (1).

(3) By {prf:ref}`prop-kleinian-torsion`(2) all stabilisers are trivial. So $\pi$ is a covering map by {prf:ref}`thm-properly-discontinuous-covering`.
:::

The closed ball of $\delta$ with the centre $\pi(p)$ and the radius $r$ is the image of the closed ball of $d$ with the centre $p$ and the radius $r$. The latter ball is compact, so the former one is compact too. Hence $\Gamma\backslash\mathbb{H}^3$ is a proper metric space ({prf:ref}`def-proper-metric-space`). It is complete, because a
Cauchy sequence is contained in a closed ball.

If $\Gamma$ is torsion-free, the space $\Gamma\backslash\mathbb{H}^3$ is a *hyperbolic manifold* of dimension three: every point has a neighbourhood that is isometric to a ball of $\mathbb{H}^3$. In general, let $p\in\mathbb{H}^3$. There is $r>0$ such that $gB(p,r)$ meets $B(p,r)$ only for $g\in\Gamma_p$
({prf:ref}`prop-properly-discontinuous-stabilisers`). So the ball with the centre $\pi(p)$ and the radius $r$ is the space of the orbits of the finite group $\Gamma_p$ in the ball $B(p,r)$.

## Examples

:::{prf:example} Groups of translations
:label: ex-kleinian-translations

Let $\Lambda$ be a discrete subgroup of $\mathbb{C}$. For $\lambda\in\Lambda$ let $T_\lambda$ be the class of the matrix with the rows $(1,\lambda)$ and $(0,1)$, so that $T_\lambda(z,t)=(z+\lambda,t)$. These classes form a group $\Gamma$ that is isomorphic to $\Lambda$. If $K$ and $L$ are compact subsets of $\mathbb{H}^3$ and $T_\lambda K$ meets $L$, then
$\lambda$ belongs to a bounded set that depends only on $K$ and $L$. A bounded set contains only finitely many elements of $\Lambda$. So $\Gamma$ is a Kleinian group. It is torsion-free, because $\Lambda$ is torsion-free.

The map $(z,t)\mapsto(z+\Lambda,t)$ from $\mathbb{H}^3$ onto $(\mathbb{C}/\Lambda)\times(0,\infty)$ is continuous and open, and its fibres are the orbits of $\Gamma$. So $\Gamma\backslash\mathbb{H}^3$ is homeomorphic to $(\mathbb{C}/\Lambda)\times(0,\infty)$. If $\Lambda$ is generated by two numbers that are linearly independent over
$\mathbb{R}$, then $\mathbb{C}/\Lambda$ is a torus.

By {prf:ref}`prop-hyperbolic-space-formulas`(1)
$$
\cosh d\bigl((z,t),T_\lambda(z,t)\bigr)=1+\frac{|\lambda|^2}{2t^2}.
$$
This distance tends to $0$ as $t\to\infty$. So the number $r$ in {prf:ref}`thm-kleinian-quotient`(2) cannot be chosen independently of $p$ if $\Lambda\ne0$.
:::

:::{prf:example} Cyclic groups
:label: ex-kleinian-cyclic

Let $\mu$ be a complex number with $|\mu|>1$, and let $g$ be the class of the diagonal matrix with the entries $\mu$ and $\mu^{-1}$. Then $g^n(z,t)=(\mu^{2n}z,|\mu|^{2n}t)$ for $n\in\mathbb{Z}$, so $g^n$ multiplies the Euclidean norm of a point by $|\mu|^{2n}$. On a compact subset of $\mathbb{H}^3$ the norm lies between two
positive numbers. So $g$ generates a group $\Gamma$ that acts properly discontinuously, and $\Gamma$ is an infinite cyclic Kleinian group. It is torsion-free.

Let $S$ be the set of the points of $\mathbb{H}^3$ with the Euclidean norm $1$. It is an open half-sphere, which is homeomorphic to an open disc. We write $\mu^2=e^{\ell+i\theta}$ with $\ell=2\log|\mu|$ and $\theta\in\mathbb{R}$. The map
$$
\mathbb{R}\times S\to\mathbb{H}^3,\qquad(s,(z,t))\mapsto(e^{s(\ell+i\theta)}z,\,e^{s\ell}t),
$$
is a homeomorphism, and $g$ corresponds to the map $(s,q)\mapsto(s+1,q)$. So $\Gamma\backslash\mathbb{H}^3$ is homeomorphic to $(\mathbb{R}/\mathbb{Z})\times S$, the product of a circle and an open disc. The vertical half-line over $0$ is mapped to itself by $g$, and its points are moved by the distance $\ell$. So its image is a closed
curve of the length $\ell$.
:::

:::{prf:example} Fuchsian groups
:label: ex-fuchsian-kleinian

The group $\operatorname{PSL}_2(\mathbb{R})$ is a subgroup of $\operatorname{PSL}_2(\mathbb{C})$. Let $I$ be the open interval from $-\pi/2$ to $\pi/2$, and let
$$
\Phi\colon\mathbb{H}\times I\to\mathbb{H}^3,\qquad\Phi(x+yi,\theta)=(x+iy\sin\theta,\ y\cos\theta).
$$
This is a homeomorphism. The inverse map takes $(z,t)$ to the pair of the numbers $\operatorname{Re}z+i\sqrt{(\operatorname{Im}z)^2+t^2}$ and $\arctan(\operatorname{Im}z/t)$. We show that $\Phi(Aw,\theta)=A\Phi(w,\theta)$ for all $A\in\operatorname{SL}_2(\mathbb{R})$. The quaternion $u=i\sin\theta+j\cos\theta$ satisfies $u^2=-1$, since
$ij+ji=0$. So $x+yi\mapsto x+yu$ is a homomorphism from the field $\mathbb{C}$ to the quaternions. It takes $w$ to $\Phi(w,\theta)$ and fixes the real numbers. So it takes $(aw+b)(cw+d)^{-1}$ to $(a\Phi(w,\theta)+b)(c\Phi(w,\theta)+d)^{-1}$ for real numbers $a$, $b$, $c$, and $d$ with $ad-bc=1$, and the claim follows from
{prf:ref}`prop-sl2c-action`(1).

Let $\Gamma$ be a subgroup of $\operatorname{PSL}_2(\mathbb{R})$. By the claim, $\Gamma$ acts on $\mathbb{H}^3$ as on $\mathbb{H}\times I$, where it acts trivially on $I$. So $\Gamma$ acts properly discontinuously on $\mathbb{H}^3$ if and only if it does so on $\mathbb{H}$. Hence $\Gamma$ is a Kleinian group if and only if it is a Fuchsian group. In
this case $\Gamma\backslash\mathbb{H}^3$ is homeomorphic to the product of the surface $\Gamma\backslash\mathbb{H}$ and the interval $I$. The points with $\theta=0$ form the hyperbolic plane $\iota(\mathbb{H})$ of {prf:ref}`prop-hyperbolic-plane-in-three-space`.
:::

% history

Kleinian groups are named after Klein. Poincaré proposed the name in a note of 1881, in which he also extends the linear fractional substitutions of the plane to the half-space above it (pp. 44–45 of {cite}`Poincare1881`). He studied the groups in a memoir of 1883 {cite:p}`Poincare1883a`. There he calls a group of such substitutions discontinuous if it does not
contain substitutions that are arbitrarily close to the identity, and distinguishes the discontinuous groups from the properly discontinuous ones. He attributes a clear form of this distinction to Klein (p. 57 of {cite}`Poincare1883a`). He then shows that a discontinuous group is properly discontinuous at every point of the half-space
(pp. 60–62 of {cite}`Poincare1883a`). This is the implication of {prf:ref}`thm-kleinian-action` that is not obvious.

Poincaré called a group Kleinian only if it is also properly discontinuous at some points of the plane, since only these groups are of use in the theory of functions (pp. 62–63 of {cite}`Poincare1883a`). Now the term is used for all discrete groups, as in Voight's book (Definition 36.4.2 of {cite}`Voight2021`). Some authors
exclude the groups that have an abelian subgroup of finite index. An example is Martin's survey (Section 6.4 of {cite}`Martin2013`).

The distance on the space of the orbits is treated for all proper actions on metric spaces in the book of Bridson and Haefliger (Proposition I.8.5 of {cite}`BridsonHaefliger1999`), and Voight's book says that the projection is a local isometry at the points with a trivial stabiliser (Theorem 36.4.1 of {cite}`Voight2021`).

% formalisation-note

Kleinian groups are formalised in Tau Ceti (the Tau Ceti contributors), in the file `Basic.lean` of the folder `TauCeti/Geometry/Manifold/Riemannian/Hyperbolic/Kleinian`. In Lean a torsion-free Kleinian group is defined as a subgroup of $\operatorname{PSL}_2(\mathbb{C})$ that acts properly discontinuously and freely on the half-space, and it is
proved that this means that the group is discrete and torsion-free. The distance on the space of the orbits is defined for every action by isometries, in the file `TauCeti/Topology/MetricSpace/Orbit/Quotient.lean`.
