---
description: "Fundamental domains and covolume of Kleinian groups: subgroups of finite index, Dirichlet domains, generators, compact quotients, and the thick part."
---

(sec-covolume-kleinian-groups)=
# The covolume of a Kleinian group

The covolume of a Kleinian group is the hyperbolic volume of a set that contains one point of almost every orbit. It does not depend on the choice of this set, and for a subgroup it is multiplied by the index ({prf:ref}`thm-kleinian-covolume-index`). If the covolume is finite, the points that are moved by at least a
given distance by all elements of the group except the identity form a compact set in the space of the orbits ({prf:ref}`thm-kleinian-thick-part`).

For example, let the group consist of the maps $(z,t)\mapsto(z+m+ni,t)$ with integers $m$ and $n$. The set of the points $(x+iy,t)$ with $0\le x<1$ and $0\le y<1$ contains exactly one point of every orbit. The part of this set above the height $a$ has the volume $1/(2a^2)$, which is finite. The whole set has
infinite volume. So the covolume is infinite ({prf:ref}`ex-covolume-translations`). The group of the matrices with Gaussian integers as entries has the finite covolume $0.3053\ldots$ ({prf:ref}`thm-picard-group-domain`).

This page contains:

- {prf:ref}`def-kleinian-fundamental-domain`: fundamental domains;
- {prf:ref}`prop-kleinian-trivial-stabiliser`: almost every point has a trivial stabiliser;
- {prf:ref}`thm-kleinian-fundamental-domain-existence`: the existence of fundamental domains;
- {prf:ref}`prop-kleinian-covolume-independence`: all fundamental domains have the same volume;
- {prf:ref}`def-kleinian-covolume`: the covolume;
- {prf:ref}`thm-kleinian-covolume-index`: the covolume of conjugate groups and of subgroups;
- {prf:ref}`cor-kleinian-covolume-commensurable`: finite covolume, subgroups, and commensurable groups;
- {prf:ref}`lem-hyperbolic-three-space-bisector`: the half-space of the points that are nearer to one of two points;
- {prf:ref}`def-kleinian-dirichlet-domain`: Dirichlet domains;
- {prf:ref}`thm-kleinian-dirichlet-domain`: they are convex, locally finite, and fundamental domains;
- {prf:ref}`thm-kleinian-generators`: generators of the group;
- {prf:ref}`thm-kleinian-cocompact`: Dirichlet domains are compact if the quotient is compact;
- {prf:ref}`def-kleinian-thick-part`: the thick part;
- {prf:ref}`thm-kleinian-thick-part`: the thick part of a quotient of finite volume is compact;
- {prf:ref}`ex-covolume-translations`: groups of translations;
- {prf:ref}`ex-covolume-fuchsian`: Fuchsian groups.

Throughout, $\Gamma$ is a Kleinian group ({prf:ref}`def-kleinian-group`). It acts on hyperbolic three-space $\mathbb{H}^3=\{(z,t):z\in\mathbb{C},\ t>0\}$, and $\pi\colon\mathbb{H}^3\to\Gamma\backslash\mathbb{H}^3$ is the projection. The hyperbolic distance is $d$, and $\operatorname{vol}$ is the hyperbolic volume
({prf:ref}`prop-hyperbolic-volume`). The space $\Gamma\backslash\mathbb{H}^3$ has the distance $\delta(\pi(p),\pi(q))=\min_{g\in\Gamma}d(p,gq)$ of {prf:ref}`thm-kleinian-quotient`. The open ball with the centre $p$ and the radius $r$ is $B(p,r)$. The stabiliser of $p$ in $\Gamma$ is $\Gamma_p$, and $|\Gamma_p|$ is its order.
Almost every point means every point outside a set of volume $0$. The letter $\mathbb{H}$ denotes the upper half-plane.

## Fundamental domains and the covolume

:::{prf:definition} Fundamental domains
:label: def-kleinian-fundamental-domain

A *fundamental domain* of $\Gamma$ is a Borel set $F\subseteq\mathbb{H}^3$ with the following properties:

1. almost every point of $\mathbb{H}^3$ belongs to $gF$ for some $g\in\Gamma$;
1. $\operatorname{vol}(F\cap gF)=0$ for every $g\in\Gamma$ with $g\ne1$.
:::

For example, let $F$ be a closed set whose images under $\Gamma$ cover $\mathbb{H}^3$. If the interiors of $F$ and $gF$ are disjoint for all $g\ne1$ and the boundary of $F$ has the volume $0$, then $F$ is a fundamental domain. In dimension two these are the conditions in {prf:ref}`def-hyperbolic-fundamental-domain`.

:::{prf:proposition} Points with a trivial stabiliser
:label: prop-kleinian-trivial-stabiliser

1. Let $g\in\operatorname{PSL}_2(\mathbb{C})$ and $g\ne1$. The set of the points of $\mathbb{H}^3$ that are fixed by $g$ has the volume $0$.
1. The set of the points of $\mathbb{H}^3$ whose stabiliser in $\Gamma$ is not trivial has the volume $0$. In particular, there are points with a trivial stabiliser in every nonempty open subset of $\mathbb{H}^3$.
:::

:::{prf:proof}
(1) If there are fixed points, they form a line of $\mathbb{H}^3$ by {prf:ref}`thm-sl2c-fixed-points`(1). A line is a vertical half-line or a half-circle ({prf:ref}`thm-hyperbolic-space-lines`(1)), so it is contained in a Euclidean plane and has the volume $0$.

(2) The group $\Gamma$ is countable by {prf:ref}`thm-kleinian-action`(2). So the set is a countable union of sets as in (1). A nonempty open set has a positive volume.
:::

:::{prf:theorem} Existence of fundamental domains
:label: thm-kleinian-fundamental-domain-existence

There is a fundamental domain $F$ of $\Gamma$ such that the sets $gF$ with $g\in\Gamma$ are pairwise disjoint.
:::

:::{prf:proof}
Let $U$ be the set of the points with a trivial stabiliser. By {prf:ref}`prop-properly-discontinuous-stabilisers` every point of $U$ is the centre of a ball $B$ with $B\cap gB=\varnothing$ for all $g\in\Gamma$ with $g\ne1$. The space $\mathbb{H}^3$ has a countable basis, so $U$ is covered by countably many such balls
$B_1,B_2,\dots$ Let
$$
F=\bigcup_{n\ge1}\Bigl(B_n\setminus\bigcup_{m<n}\ \bigcup_{h\in\Gamma}hB_m\Bigr).
$$
This is a Borel set. For a point $p$ that belongs to $hB_n$ for some $h$ and $n$, let $n(p)$ be the least such $n$. This number depends only on the orbit of $p$, and $p\in F$ if and only if $p\in B_{n(p)}$. If $p\in F\cap gF$ with $g\ne1$, then $p$ and $g^{-1}p$ belong to $B_n$ with $n=n(p)$, so $p\in B_n\cap gB_n=\varnothing$, which is
impossible. So the sets $gF$ are pairwise disjoint. If $p\in U$, there is $h\in\Gamma$ with $p\in hB_{n(p)}$. Then $h^{-1}p\in F$ and $p\in hF$. So the sets $gF$ cover $U$, which contains almost every point by {prf:ref}`prop-kleinian-trivial-stabiliser`(2).
:::

:::{prf:proposition} Independence of the fundamental domain
:label: prop-kleinian-covolume-independence

All fundamental domains of $\Gamma$ have the same volume, which is a number in $(0,\infty]$.
:::

:::{prf:proof}
Let $F$ and $F'$ be fundamental domains. The group $\Gamma$ is countable, and the volume is invariant under $\Gamma$ ({prf:ref}`prop-hyperbolic-volume`(2)). So
$$
\operatorname{vol}(F)=\sum_{g\in\Gamma}\operatorname{vol}(F\cap gF')=\sum_{g\in\Gamma}\operatorname{vol}(g^{-1}F\cap F')=\operatorname{vol}(F').
$$
The volume is not $0$, since countably many images of $F$ contain almost every point of $\mathbb{H}^3$.
:::

:::{prf:definition} Covolume
:label: def-kleinian-covolume

The *covolume* $\operatorname{covol}(\Gamma)$ of $\Gamma$ is the volume of its fundamental domains. The group $\Gamma$ has *finite covolume* if $\operatorname{covol}(\Gamma)<\infty$.
:::

:::{prf:theorem} Conjugate groups and subgroups
:label: thm-kleinian-covolume-index

1. For every $h\in\operatorname{PSL}_2(\mathbb{C})$ the groups $\Gamma$ and $h\Gamma h^{-1}$ have the same covolume.
1. Let $\Delta$ be a subgroup of $\Gamma$, and let $[\Gamma:\Delta]$ be its index, which is a natural number or $\infty$. Then
   $$
   \operatorname{covol}(\Delta)=[\Gamma:\Delta]\cdot\operatorname{covol}(\Gamma).
   $$
:::

:::{prf:proof}
(1) If $F$ is a fundamental domain of $\Gamma$, then $hF$ is a fundamental domain of $h\Gamma h^{-1}$, and it has the same volume.

(2) Let $F$ be a fundamental domain of $\Gamma$ such that the sets $gF$ are pairwise disjoint ({prf:ref}`thm-kleinian-fundamental-domain-existence`). Let $R$ be a set of representatives, so that every element of $\Gamma$ is $gh$ for exactly one $g\in\Delta$ and one $h\in R$. The number of the elements of $R$ is $[\Gamma:\Delta]$. Let
$E=\bigcup_{h\in R}hF$. The sets $gE$ with $g\in\Delta$ are pairwise disjoint, and their union is the union of the images of $F$ under $\Gamma$. So $E$ is a fundamental domain of $\Delta$. Its volume is the sum of the volumes of the sets $hF$ with $h\in R$, which are all equal to $\operatorname{covol}(\Gamma)$.
:::

:::{prf:corollary} Finite covolume and commensurable groups
:label: cor-kleinian-covolume-commensurable

1. A subgroup $\Delta$ of $\Gamma$ has finite covolume if and only if $\Gamma$ has finite covolume and $\Delta$ has finite index in $\Gamma$.
1. Let $\Gamma'$ be a Kleinian group that is commensurable with $\Gamma$, that is, $\Gamma\cap\Gamma'$ has finite index in $\Gamma$ and in $\Gamma'$. Then
   $$
   [\Gamma:\Gamma\cap\Gamma']\cdot\operatorname{covol}(\Gamma)=[\Gamma':\Gamma\cap\Gamma']\cdot\operatorname{covol}(\Gamma').
   $$
   In particular, $\Gamma$ has finite covolume if and only if $\Gamma'$ has finite covolume.
:::

:::{prf:proof}
Both statements follow from {prf:ref}`thm-kleinian-covolume-index`(2), since the covolumes are positive. In (2) both sides are the covolume of $\Gamma\cap\Gamma'$.
:::

## Dirichlet domains

:::{prf:lemma} The points that are nearer to one of two points
:label: lem-hyperbolic-three-space-bisector

Let $p$ and $p'$ be distinct points of $\mathbb{H}^3$, and let $H=\{q\in\mathbb{H}^3:d(q,p)\le d(q,p')\}$.

1. The set $H$ is closed and convex: if it contains two points of a line, it contains the segment between them.
1. The interior of $H$ is the set $\{q\in\mathbb{H}^3:d(q,p)<d(q,p')\}$. The boundary of $H$ is the set $\{q\in\mathbb{H}^3:d(q,p)=d(q,p')\}$, and it has the volume $0$.
:::

:::{prf:proof}
There is an isometry of $\mathbb{H}^3$ that takes $p$ and $p'$ to points of the vertical half-line over $0$ ({prf:ref}`lem-hyperbolic-space-two-points`). So we may assume that $p=(0,s)$ and $p'=(0,s')$ with $s\ne s'$. For $q=(z,t)$ let $|q|^2=|z|^2+t^2$. By {prf:ref}`prop-hyperbolic-space-formulas`(1)
$$
\cosh d(q,p)=\frac{|q|^2+s^2}{2st}.
$$
So $d(q,p)\le d(q,p')$ means that $s'(|q|^2+s^2)\le s(|q|^2+s'^2)$, that is, $(s'-s)(|q|^2-ss')\le0$. Hence $H$ is the set of the points $q$ with $|q|^2\le ss'$ if $s<s'$, and the set of the points $q$ with $|q|^2\ge ss'$ if $s>s'$. In the same way, $d(q,p)=d(q,p')$ means that $|q|^2=ss'$. This proves (2).

For (1) we show that $|q|^2$ is a monotone function along every line. On the vertical half-line over $a$ it is $|a|^2+t^2$. On the half-circle of the points $(c+\rho\cos\varphi\,e,\rho\sin\varphi)$ with $0<\varphi<\pi$, as in {prf:ref}`thm-hyperbolic-space-lines`(1), it is $|c|^2+\rho^2+2\rho\cos\varphi\operatorname{Re}(c\bar e)$. Both
functions are monotone. So the intersection of $H$ with a line is connected.
:::

:::{prf:definition} Dirichlet domain
:label: def-kleinian-dirichlet-domain

Let $p\in\mathbb{H}^3$. The *Dirichlet domain* of $\Gamma$ with the *centre* $p$ is the set
$$
D(p)=\{q\in\mathbb{H}^3:d(q,p)\le d(q,gp)\text{ for all }g\in\Gamma\}.
$$
:::

A point $q$ belongs to $D(p)$ if and only if $d(q,p)=\delta(\pi(q),\pi(p))$.

:::{prf:theorem} Properties of Dirichlet domains
:label: thm-kleinian-dirichlet-domain

Let $p\in\mathbb{H}^3$.

1. The set $D(p)$ is closed and convex, and $p$ is an interior point.
1. We have $gD(p)=D(gp)$ for every $g\in\Gamma$. The sets $gD(p)$ with $g\in\Gamma$ cover $\mathbb{H}^3$, and every compact subset of $\mathbb{H}^3$ meets $gD(p)$ for only finitely many $g\in\Gamma$.
1. The interior of $D(p)$ is the set of the points $q\in\mathbb{H}^3$ with $d(q,p)<d(q,gp)$ for all $g\in\Gamma$ with $gp\ne p$. The boundary of $D(p)$ has the volume $0$. If $gp\ne p$, the interiors of $D(p)$ and $gD(p)$ are disjoint.
1. If the stabiliser of $p$ is trivial, $D(p)$ is a fundamental domain of $\Gamma$.
:::

:::{prf:proof}
For $g\in\Gamma$ with $gp\ne p$ let $H_g$ be the set of the points $q$ with $d(q,p)\le d(q,gp)$. Then $D(p)$ is the intersection of the sets $H_g$.

*Claim.* If $K$ is a bounded set, then $K$ is contained in the interior of $H_g$ for all but finitely many $g$. Let $d(q,p)\le R$ for all $q\in K$. If $q\in K$ is not in the interior of $H_g$, then $d(q,gp)\le d(q,p)\le R$, so $d(p,gp)\le2R$. This holds for only finitely many $g$ by {prf:ref}`thm-kleinian-action`(2).

(1) By {prf:ref}`lem-hyperbolic-three-space-bisector` the sets $H_g$ are closed and convex, and $p$ is an interior point of each of them. By the claim for $K=B(p,1)$, the point $p$ is an interior point of $D(p)$.

(2) We have $q\in gD(p)$ if and only if $d(g^{-1}q,p)\le d(g^{-1}q,hp)$ for all $h\in\Gamma$, that is, $d(q,gp)\le d(q,ghp)$ for all $h\in\Gamma$. This means that $q\in D(gp)$. For every $q\in\mathbb{H}^3$ there is $g\in\Gamma$ for which $d(q,gp)$ is as small as possible, and then $q\in D(gp)=gD(p)$. Let $K$ be compact, and let
$d(q,p)\le R$ for all $q\in K$. If $q\in K\cap gD(p)$, then $d(q,gp)\le d(q,p)\le R$, so $d(p,gp)\le2R$, which holds for only finitely many $g$.

(3) Let $q\in D(p)$. If $d(q,p)<d(q,gp)$ for all $g$ with $gp\ne p$, then $q$ is an interior point of all sets $H_g$, and all but finitely many of them contain $B(q,1)$ by the claim. So $q$ is an interior point of $D(p)$. If $d(q,p)=d(q,gp)$ and $gp\ne p$, then $q$ is a boundary point of $H_g$ by
{prf:ref}`lem-hyperbolic-three-space-bisector`(2), and it is not an interior point of $D(p)$. So the boundary of $D(p)$ is contained in a countable union of sets of the volume $0$. Let $gp\ne p$, and let $q$ be an interior point of $D(p)$ and of $gD(p)=D(gp)$. Then $d(q,p)<d(q,gp)$ and $d(q,gp)<d(q,p)$, a contradiction.

(4) follows from (2) and (3), since $gp\ne p$ for all $g\ne1$.
:::

In general, the volume of $D(p)$ is $|\Gamma_p|\operatorname{covol}(\Gamma)$. Indeed, let $F$ be a fundamental domain. By {prf:ref}`thm-kleinian-dirichlet-domain`(2) and (3) almost every point $q$ belongs to $gD(p)$ for exactly $|\Gamma_p|$ elements $g\in\Gamma$. So
$$
\operatorname{vol}(D(p))=\sum_{g\in\Gamma}\operatorname{vol}(D(p)\cap gF)=\sum_{g\in\Gamma}\operatorname{vol}(g^{-1}D(p)\cap F)=|\Gamma_p|\operatorname{vol}(F).
$$

:::{prf:theorem} Generators
:label: thm-kleinian-generators

Let $F\subseteq\mathbb{H}^3$ be a closed set such that the sets $gF$ with $g\in\Gamma$ cover $\mathbb{H}^3$ and every compact subset of $\mathbb{H}^3$ meets $gF$ for only finitely many $g\in\Gamma$. Then $\Gamma$ is generated by the elements $g$ with $gF\cap F\ne\varnothing$.
:::

:::{prf:proof}
Let $\Delta$ be the subgroup of $\Gamma$ that is generated by these elements, and let
$$
A=\bigcup_{g\in\Delta}gF\qquad\text{and}\qquad B=\bigcup_{h\in\Gamma\setminus\Delta}hF.
$$
Both sets are closed, since every compact set meets only finitely many of the closed sets $gF$, and $A\cup B=\mathbb{H}^3$. If there were $q\in gF\cap hF$ with $g\in\Delta$ and $h\notin\Delta$, then $g^{-1}q\in F\cap g^{-1}hF$. So $g^{-1}h\in\Delta$ and $h\in\Delta$, a contradiction. Hence $A$ and $B$ are disjoint. The space
$\mathbb{H}^3$ is connected, and $A$ is not empty, so $B$ is empty. Since $F$ is not empty, this means that $\Delta=\Gamma$.
:::

By {prf:ref}`thm-kleinian-dirichlet-domain` this applies to $F=D(p)$ for every $p\in\mathbb{H}^3$.

:::{prf:theorem} Compact quotients
:label: thm-kleinian-cocompact

If the space $\Gamma\backslash\mathbb{H}^3$ is compact, then the Dirichlet domain $D(p)$ is compact for every $p\in\mathbb{H}^3$.
:::

:::{prf:proof}
The continuous function $x\mapsto\delta(x,\pi(p))$ on the compact space $\Gamma\backslash\mathbb{H}^3$ is bounded by a number $R$. If $q\in D(p)$, then $d(q,p)=\delta(\pi(q),\pi(p))\le R$. So $D(p)$ is closed and bounded, and it is compact by {prf:ref}`cor-hyperbolic-space-topology`.
:::

Conversely, if $D(p)$ is compact for one point $p$, then $\Gamma\backslash\mathbb{H}^3=\pi(D(p))$ is compact. In this case $\Gamma$ has finite covolume, since the volume of a compact set is finite, and $\Gamma$ is finitely generated by {prf:ref}`thm-kleinian-generators`.

## The thick part

:::{prf:definition} Thick part
:label: def-kleinian-thick-part

Let $\varepsilon>0$. The *$\varepsilon$-thick part* of $\mathbb{H}^3$ for the group $\Gamma$ is the set
$$
\{q\in\mathbb{H}^3:d(gq,q)\ge\varepsilon\text{ for all }g\in\Gamma\text{ with }g\ne1\}.
$$
Its image under $\pi$ is the $\varepsilon$-thick part of the quotient $\Gamma\backslash\mathbb{H}^3$.
:::

The thick part of $\mathbb{H}^3$ is closed. It is invariant under $\Gamma$, since $d(ghq,hq)=d(h^{-1}ghq,q)$ for $g,h\in\Gamma$. For subgroups of $\operatorname{PSL}_2(\mathbb{R})$ that act on the upper half-plane the thick part is defined in the same way ({prf:ref}`def-thick-part`).

:::{prf:theorem} The thick part is compact
:label: thm-kleinian-thick-part

Let $\Gamma$ have finite covolume, and let $\varepsilon>0$ and $p\in\mathbb{H}^3$. The intersection of the Dirichlet domain $D(p)$ with the $\varepsilon$-thick part of $\mathbb{H}^3$ is compact. The $\varepsilon$-thick part of the quotient $\Gamma\backslash\mathbb{H}^3$ is compact.
:::

:::{prf:proof}
Let $Y$ be the $\varepsilon$-thick part of $\mathbb{H}^3$. Suppose that $D(p)\cap Y$ is not bounded. Then there are points $q_1,q_2,\dots$ in $D(p)\cap Y$ with $d(q_{n+1},p)\ge d(q_n,p)+\varepsilon$ for all $n$. Since $q_n\in D(p)$, we have $d(q_n,p)=\delta(\pi(q_n),\pi(p))$. So $\delta(\pi(q_m),\pi(q_n))\ge\varepsilon$ for $m\ne n$ by the triangle
inequality. This means that $d(gq_m,hq_n)\ge\varepsilon$ for all $g,h\in\Gamma$. If $g\ne h$, we also have $d(gq_n,hq_n)\ge\varepsilon$, because $q_n\in Y$. So the balls $gB(q_n,\varepsilon/2)$ with $g\in\Gamma$ and $n\ge1$ are pairwise disjoint.

Let $E$ be the union of the balls $B(q_n,\varepsilon/2)$ with $n\ge1$, and let $F$ be a fundamental domain. The sets $gE$ with $g\in\Gamma$ are pairwise disjoint. Hence
$$
\operatorname{vol}(E)=\sum_{g\in\Gamma}\operatorname{vol}(E\cap gF)=\sum_{g\in\Gamma}\operatorname{vol}(g^{-1}E\cap F)\le\operatorname{vol}(F)<\infty.
$$
But all balls of the radius $\varepsilon/2$ have the same positive volume, since $\operatorname{PSL}_2(\mathbb{C})$ acts transitively on $\mathbb{H}^3$ by isometries ({prf:ref}`prop-sl2c-action`(3)). So $\operatorname{vol}(E)=\infty$, a contradiction. Hence $D(p)\cap Y$ is bounded. It is also closed, so it is compact
({prf:ref}`cor-hyperbolic-space-topology`). The images of $D(p)$ under $\Gamma$ cover $\mathbb{H}^3$, and $Y$ is invariant under $\Gamma$. So $\pi(Y)=\pi(D(p)\cap Y)$ is compact.
:::

Let $\Gamma$ be torsion-free with finite covolume. Then $\Gamma\ne1$, since the volume of $\mathbb{H}^3$ is infinite. The quotient $\Gamma\backslash\mathbb{H}^3$ is compact if and only if there is $\varepsilon>0$ such that every $g\ne1$ in $\Gamma$ moves every point by at least $\varepsilon$. If there is such an $\varepsilon$, the thick part is the whole space, and the
quotient is compact by the theorem. Conversely, the number $m(q)=\min\{d(gq,q):g\in\Gamma,\ g\ne1\}$ is positive, since $\Gamma$ acts freely. The function $m$ is continuous, because $|d(gq,q)-d(gq',q')|\le2d(q,q')$, and it is constant on the orbits. So it has a positive minimum if the quotient is compact.

## Examples

:::{prf:example} Groups of translations
:label: ex-covolume-translations

Let $\Lambda$ be a subgroup of $\mathbb{C}$ that is generated by two numbers $\lambda_1$ and $\lambda_2$ that are linearly independent over $\mathbb{R}$. Let $\Gamma$ be the Kleinian group of the translations $(z,t)\mapsto(z+\lambda,t)$ with $\lambda\in\Lambda$ ({prf:ref}`ex-kleinian-translations`). Let $P$ be the set of the numbers
$x\lambda_1+y\lambda_2$ with $0\le x<1$ and $0\le y<1$, and let $|P|$ be its area. Then $P\times(0,\infty)$ is a fundamental domain. By {prf:ref}`prop-hyperbolic-volume`(3)
$$
\operatorname{vol}\{(z,t):z\in P,\ t\ge a\}=\frac{|P|}{2a^2}\qquad(a>0).
$$
This number tends to $\infty$ as $a\to0$. So the covolume of $\Gamma$ is infinite.

Let $\ell$ be the least absolute value of an element $\lambda\ne0$ of $\Lambda$. A translation by $\lambda$ moves a point of the height $t$ by the distance $2\operatorname{arsinh}(|\lambda|/(2t))$. So the $\varepsilon$-thick part is the set of the points of a height at most $\ell/(2\sinh(\varepsilon/2))$.
:::

:::{prf:example} Fuchsian groups
:label: ex-covolume-fuchsian

Let $\Gamma$ be a Fuchsian group. By {prf:ref}`ex-fuchsian-kleinian` it is a Kleinian group, and it acts on $\mathbb{H}^3$ as on $\mathbb{H}\times I$, where $I$ is the open interval from $-\pi/2$ to $\pi/2$. The coordinates $(x+yi,\theta)$ of a point $(z,t)$ are given by $z=x+iy\sin\theta$ and $t=y\cos\theta$. The volume in these
coordinates is
$$
\frac{y\,dx\,dy\,d\theta}{t^3}=\frac{dx\,dy}{y^2}\cdot\frac{d\theta}{\cos^3\theta}.
$$
Let $F$ be a fundamental domain of $\Gamma$ in $\mathbb{H}$. Then $F\times I$ is a fundamental domain of $\Gamma$ in $\mathbb{H}^3$, and its volume is the product of the area of $F$ and the integral of $\cos^{-3}\theta$ over $I$, which is infinite. So the covolume of $\Gamma$ in $\mathbb{H}^3$ is infinite, even if the coarea of $\Gamma$ is
finite.
:::

% history

The page takes the Dirichlet domains and the theorem on generators from Voight's book. There they are treated for discrete groups of isometries of metric spaces in which the closed balls are compact and any two points are joined by a geodesic, and then for hyperbolic space of the dimensions two and three
(Sections 37.4 and 37.5 of {cite}`Voight2021`). The theorem on generators is stated there for locally finite fundamental sets (Theorem 37.4.2 of {cite}`Voight2021`). The proof here uses the same argument. Poincaré described how the half-space is divided into regions that correspond to the elements of a properly discontinuous
group in the memoir of 1883 (p. 62 of {cite}`Poincare1883a`).

By a theorem of Jørgensen and Thurston, there are only finitely many groups of finite covolume with a given covolume, up to conjugation, and the set of all covolumes is well-ordered. Martin's survey states this theorem, and says that the least covolume was found in the work of Gehring, Marshall, and Martin
(Theorems 2.3 and 2.5 and Corollary 2.6 of {cite}`Martin2013`).

% formalisation-note

The covolume of Kleinian groups is formalised in Tau Ceti (the Tau Ceti contributors), in the file `Covolume.lean` of the folder `TauCeti/Geometry/Manifold/Riemannian/Hyperbolic/Kleinian`. The fundamental domains are those of Mathlib, which are defined for a countable group that acts on a space with a measure. The covolume of a group without a
fundamental domain is $0$ by convention, and the file proves that every discrete group has one. The Dirichlet domains are defined for every action on a metric space, in the folder `TauCeti/MeasureTheory/Group/DirichletDomain`, and the thick part in the file `TauCeti/Topology/MetricSpace/ThickPart.lean`. {prf:ref}`lem-hyperbolic-three-space-bisector` and {prf:ref}`thm-kleinian-generators` are not among the declarations linked here.
