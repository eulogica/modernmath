---
description: "Rigidity of hyperbolic manifolds of finite volume, their isometry groups, the set of their volumes, and surfaces in hyperbolic manifolds of dimension three."
---

(sec-hyperbolic-rigidity-volume)=
# Rigidity and volume of hyperbolic manifolds

The volume of a hyperbolic manifold is defined by its metric. In dimension at least three, however, a manifold of finite volume has at most one hyperbolic metric up to isometry, and this metric is determined by the fundamental group ({prf:ref}`thm-mostow-rigidity`). So the volume, like every other quantity that is defined by the metric, is a topological invariant of the manifold.

For example, there is a compact hyperbolic manifold of dimension three with the volume $0.9427\ldots$ Every compact manifold of dimension three that is homotopy equivalent to it and has a hyperbolic metric is isometric to it. No compact orientable hyperbolic manifold of dimension three has a smaller volume ({prf:ref}`thm-weeks-manifold`).

This page contains:

- {prf:ref}`lem-bounded-displacement`: isometries of hyperbolic space that move all points by a bounded distance;
- {prf:ref}`prop-closed-hyperbolic-isometries`: the isometry group of a compact hyperbolic manifold is finite;
- {prf:ref}`thm-mostow-rigidity`: rigidity;
- {prf:ref}`thm-hyperbolic-homotopy-equivalences`: homotopy equivalences and isometries;
- {prf:ref}`cor-hyperbolic-outer-automorphisms`: isometries and automorphisms of the fundamental group;
- {prf:ref}`ex-rigidity-dimension-two`: surfaces are not rigid;
- {prf:ref}`thm-hyperbolic-degree-volume`: the degree of a map and the volume;
- {prf:ref}`thm-hyperbolic-volumes-dimension-three`: the volumes in dimension three;
- {prf:ref}`thm-hyperbolic-volumes-finiteness`: the volumes in higher dimensions;
- {prf:ref}`thm-weeks-manifold`: the smallest volume of a compact manifold of dimension three;
- {prf:ref}`def-haken-manifold`: incompressible surfaces and Haken manifolds;
- {prf:ref}`thm-virtual-haken`: finite coverings by Haken manifolds;
- {prf:ref}`thm-hyperbolic-surface-subgroups`: surface groups in the fundamental group.

Throughout, $n\ge2$, and hyperbolic manifolds are connected and complete ({prf:ref}`def-hyperbolic-manifold`). By {prf:ref}`thm-hyperbolic-manifold-quotient` we may write them as $\Gamma\backslash\mathbb{H}^n$, where $\Gamma$ is a discrete subgroup of $\operatorname{Isom}(\mathbb{H}^n)$ that acts freely. Then $\pi\colon\mathbb{H}^n\to\Gamma\backslash\mathbb{H}^n$ is the projection, and the fundamental group is isomorphic to $\Gamma$. If $\varphi\in\operatorname{Isom}(\mathbb{H}^n)$ satisfies $\varphi\Gamma\varphi^{-1}=\Gamma'$, the isometry of $\Gamma\backslash\mathbb{H}^n$ onto $\Gamma'\backslash\mathbb{H}^n$ that maps $\Gamma p$ to $\Gamma'\varphi(p)$ is called the isometry induced by $\varphi$. Several deep theorems on this page are given without proof.

## Isometries of compact hyperbolic manifolds

:::{prf:lemma} Bounded displacement
:label: lem-bounded-displacement

Let $\varphi\in\operatorname{Isom}(\mathbb{H}^n)$.

1. If the function $p\mapsto d(p,\varphi(p))$ on $\mathbb{H}^n$ is bounded, then $\varphi$ is the identity.
1. Let $\Gamma$ be a discrete subgroup of $\operatorname{Isom}(\mathbb{H}^n)$ with a compact quotient $\Gamma\backslash\mathbb{H}^n$. If $\varphi$ commutes with every element of $\Gamma$, then $\varphi$ is the identity.
:::

:::{prf:proof}
(1) We use the hyperboloid model $\mathbb{L}^n$, in which $\varphi$ is given by a linear map $A\in\operatorname{O}^+(n,1)$ ({prf:ref}`prop-hyperbolic-isometry-group`). Let $u\in\mathbb{R}^n$ be a unit vector, and let $\ell=(1,u)$ and $\ell'=(1,-u)$. Then $q(\ell)=0$, and for $t\ge0$ the point
$$
x_t=\tfrac12e^t\ell+\tfrac12e^{-t}\ell'
$$
belongs to $\mathbb{L}^n$. By {prf:ref}`prop-hyperboloid-model` the number $-\langle x_t,Ax_t\rangle=\cosh d(x_t,Ax_t)$ is bounded for $t\to\infty$. We multiply it by $4e^{-2t}$ and obtain $\langle\ell,A\ell\rangle=0$ in the limit. The vector $A\ell=\lim2e^{-t}Ax_t$ is not zero, it satisfies $q(A\ell)=0$, and its first coordinate is not negative. So $A\ell=(a,v)$ with $a=|v|>0$. The equation $\langle\ell,A\ell\rangle=0$ means that $u\cdot v=a=|u||v|$. Hence $v=au$ and $A\ell=a\ell$.

So for every unit vector $u$ there is a number $a(u)>0$ with $A(1,u)=a(u)(1,u)$. For $u\ne w$ we have $\langle(1,u),(1,w)\rangle=u\cdot w-1\ne0$. Since $A$ preserves the form, $a(u)a(w)=1$. There are at least three different unit vectors, because $n\ge2$. So $a(u)=1$ for all $u$. The vectors $(1,u)$ span $\mathbb{R}^{n+1}$, and $A$ is the identity.

(2) The function $p\mapsto d(p,\varphi(p))$ is continuous, and it is constant on the orbits of $\Gamma$, since $d(\gamma p,\varphi(\gamma p))=d(\gamma p,\gamma\varphi(p))$. So it defines a continuous function on the compact space $\Gamma\backslash\mathbb{H}^n$, and it is bounded. Now (1) applies.
:::

:::{prf:proposition} Isometries of compact hyperbolic manifolds
:label: prop-closed-hyperbolic-isometries

Let $M$ and $N$ be compact hyperbolic manifolds of dimension $n$.

1. Homotopic isometries $M\to N$ are equal.
1. The group $\operatorname{Isom}(M)$ is finite.
:::

:::{prf:proof}
Let $M=\Gamma\backslash\mathbb{H}^n$ and $N=\Gamma'\backslash\mathbb{H}^n$ with the projections $\pi$ and $\pi'$.

(1) Let $g_s$ with $0\le s\le1$ be a homotopy from an isometry $g_0$ to an isometry $g_1$. By {prf:ref}`thm-hyperbolic-manifold-quotient`(3) $g_0$ is induced by some $\varphi_0\in\operatorname{Isom}(\mathbb{H}^n)$. The space $\mathbb{H}^n\times[0,1]$ is simply connected. So the map $(p,s)\mapsto g_s(\pi(p))$ has a lift $(p,s)\mapsto H_s(p)$ through $\pi'$ with $H_0=\varphi_0$ ({prf:ref}`thm-lifting-criterion` and {prf:ref}`thm-uniqueness-of-lifts`). Let $\gamma\in\Gamma$ and $\gamma'=\varphi_0\gamma\varphi_0^{-1}$, which is an element of $\Gamma'$. The maps $(p,s)\mapsto H_s(\gamma p)$ and $(p,s)\mapsto\gamma'H_s(p)$ are lifts of the same map, and they agree for $s=0$. So they are equal by {prf:ref}`thm-uniqueness-of-lifts`.
Since $H_1$ is a lift of $g_1\circ\pi$, it is an isometry $\varphi_1$ that induces $g_1$. We have shown that
$$
\varphi_1\gamma\varphi_1^{-1}=\varphi_0\gamma\varphi_0^{-1}\qquad(\gamma\in\Gamma).
$$
So $\varphi_0^{-1}\varphi_1$ commutes with every element of $\Gamma$. By {prf:ref}`lem-bounded-displacement`(2) $\varphi_0=\varphi_1$, and $g_0=g_1$.

(2) By {prf:ref}`prop-hyperbolic-manifold-isometries` $\operatorname{Isom}(M)$ is isomorphic to $N(\Gamma)/\Gamma$, where $N(\Gamma)$ is the normaliser of $\Gamma$. We first show that $N(\Gamma)$ is discrete. The group $\Gamma$ acts properly discontinuously on $\mathbb{H}^n$ with a compact quotient, so it is generated by a finite set $S$ ({prf:ref}`thm-svarc-milnor`). Let $\varphi_k$ be a sequence in $N(\Gamma)$ that converges to the identity. For $\gamma\in S$ the elements $\varphi_k\gamma\varphi_k^{-1}$ of the discrete group $\Gamma$ converge to $\gamma$. So for large $k$ they are equal to $\gamma$ for all $\gamma\in S$, and $\varphi_k$ commutes with every element of $\Gamma$. By {prf:ref}`lem-bounded-displacement`(2) $\varphi_k$ is the identity for large $k$. Hence $N(\Gamma)$ is discrete, and it acts properly discontinuously ({prf:ref}`prop-hyperbolic-isometry-group`(3)).

Let $p\in\mathbb{H}^n$, and let $r$ be a number such that every orbit of $\Gamma$ meets the ball $\{y:d(p,y)\le r\}$. It exists since the quotient is compact. Every coset of $\Gamma$ in $N(\Gamma)$ contains an element $\varphi$ with $d(p,\varphi(p))\le r$, and there are only finitely many such elements in $N(\Gamma)$. So $N(\Gamma)/\Gamma$ is finite.
:::

## Rigidity

:::{prf:theorem} Rigidity
:label: thm-mostow-rigidity

Let $n\ge3$. Let $\Gamma$ and $\Gamma'$ be discrete subgroups of $\operatorname{Isom}(\mathbb{H}^n)$ that act freely, such that $\Gamma\backslash\mathbb{H}^n$ and $\Gamma'\backslash\mathbb{H}^n$ have finite volume. Let $\theta\colon\Gamma\to\Gamma'$ be an isomorphism.

1. There is $\varphi\in\operatorname{Isom}(\mathbb{H}^n)$ with $\theta(\gamma)=\varphi\gamma\varphi^{-1}$ for all $\gamma\in\Gamma$.
1. All elements $\varphi$ with this property induce the same isometry from $\Gamma\backslash\mathbb{H}^n$ onto $\Gamma'\backslash\mathbb{H}^n$.
:::

The theorem is given here without proof. If the quotients are compact, (2) is a consequence of {prf:ref}`lem-bounded-displacement`(2), which shows that $\varphi$ is even unique. The volume must be finite: for different numbers $\lambda>1$ the cyclic groups in {prf:ref}`ex-hyperbolic-manifolds`(1) are isomorphic but not conjugate, because $\log\lambda$ is the smallest distance between a point and its image under a generator.

:::{prf:theorem} Homotopy equivalences and isometries
:label: thm-hyperbolic-homotopy-equivalences

Let $n\ge3$, and let $M$ and $N$ be hyperbolic manifolds of dimension $n$ with finite volume.

1. If the fundamental groups of $M$ and $N$ are isomorphic, then $M$ and $N$ are isometric.
1. Every homotopy equivalence $M\to N$ is homotopic to exactly one isometry.

In particular, any two hyperbolic metrics of finite volume on the same manifold are isometric.
:::

:::{prf:proof}
Let $M=\Gamma\backslash\mathbb{H}^n$ and $N=\Gamma'\backslash\mathbb{H}^n$ with the projections $\pi$ and $\pi'$. The fundamental groups are isomorphic to $\Gamma$ and $\Gamma'$. So (1) follows from {prf:ref}`thm-mostow-rigidity`(1).

(2) Let $f\colon M\to N$ be a homotopy equivalence. Since $\mathbb{H}^n$ is simply connected, there is a lift $F\colon\mathbb{H}^n\to\mathbb{H}^n$ of $f\circ\pi$ through $\pi'$ ({prf:ref}`thm-lifting-criterion`). Let $\gamma\in\Gamma$. The maps $F\circ\gamma$ and $F$ are both lifts of $f\circ\pi$. The group $\Gamma'$ acts transitively on the fibres of $\pi'$, so there is exactly one $\theta(\gamma)\in\Gamma'$ with
$$
F\circ\gamma=\theta(\gamma)\circ F
$$
by {prf:ref}`thm-uniqueness-of-lifts`. The map $\theta\colon\Gamma\to\Gamma'$ is a homomorphism. Let $p\in\mathbb{H}^n$. {prf:ref}`thm-fundamental-group-orbit-space` identifies $\Gamma$ with $\pi_1(M,\pi(p))$: the element $\gamma$ belongs to the class of $\pi\circ c$, where $c$ is a path from $p$ to $\gamma p$. The path $F\circ c$ goes from $F(p)$ to $\theta(\gamma)F(p)$. So $\theta$ is the homomorphism that $f$ induces on the fundamental groups. It is an isomorphism, since $f$ is a homotopy equivalence.

By {prf:ref}`thm-mostow-rigidity`(1) there is $\varphi\in\operatorname{Isom}(\mathbb{H}^n)$ with $\varphi\circ\gamma=\theta(\gamma)\circ\varphi$ for all $\gamma\in\Gamma$. Let $g\colon M\to N$ be the isometry induced by $\varphi$. In the hyperboloid model let
$$
u_s(p)=(1-s)F(p)+s\varphi(p),\qquad H_s(p)=\frac{u_s(p)}{\sqrt{-q(u_s(p))}}\qquad(0\le s\le1).
$$
The set $\{y:q(y)<0,\ y_0>0\}$ is convex, so $H_s(p)$ is a point of $\mathbb{L}^n$. The isometries are linear in this model, and they preserve $q$. So $H_s\circ\gamma=\theta(\gamma)\circ H_s$, and $H$ defines a homotopy from $f$ to $g$.

It remains to show that homotopic isometries $g_0,g_1\colon M\to N$ are equal. Let $\varphi_0$ induce $g_0$. As in the proof of {prf:ref}`prop-closed-hyperbolic-isometries`(1) there is an isometry $\varphi_1$ that induces $g_1$ and satisfies $\varphi_1\gamma\varphi_1^{-1}=\varphi_0\gamma\varphi_0^{-1}$ for all $\gamma\in\Gamma$. By {prf:ref}`thm-mostow-rigidity`(2) $g_0=g_1$.

Two hyperbolic metrics on the same manifold define hyperbolic manifolds with the same fundamental group. So the last assertion follows from (1).
:::

For a group $\Gamma$ let $\operatorname{Out}(\Gamma)$ be the quotient of the group of all automorphisms of $\Gamma$ by the normal subgroup of the inner automorphisms $\gamma\mapsto\delta\gamma\delta^{-1}$ with $\delta\in\Gamma$.

:::{prf:corollary} Isometries and outer automorphisms
:label: cor-hyperbolic-outer-automorphisms

Let $n\ge3$, and let $M=\Gamma\backslash\mathbb{H}^n$ be a hyperbolic manifold of finite volume. For an isometry $g$ of $M$ that is induced by $\varphi$ let $\Theta(g)$ be the class of the automorphism $\gamma\mapsto\varphi\gamma\varphi^{-1}$ of $\Gamma$. Then $\Theta$ is an isomorphism from $\operatorname{Isom}(M)$ onto $\operatorname{Out}(\Gamma)$. If $M$ is compact, both groups are finite.
:::

:::{prf:proof}
By {prf:ref}`prop-hyperbolic-manifold-isometries` $g$ determines $\varphi\in N(\Gamma)$ up to a factor in $\Gamma$, so $\Theta$ is a well-defined homomorphism. It is surjective by {prf:ref}`thm-mostow-rigidity`(1) with $\Gamma'=\Gamma$. Let $\Theta(g)$ be trivial. Then there is $\delta\in\Gamma$ such that $\varphi\gamma\varphi^{-1}=\delta\gamma\delta^{-1}$ for all $\gamma\in\Gamma$. By {prf:ref}`thm-mostow-rigidity`(2) $\varphi$ and $\delta$ induce the same isometry of $M$, which is the identity. So $g$ is the identity. The last assertion is {prf:ref}`prop-closed-hyperbolic-isometries`(2).
:::

The groups $\operatorname{Isom}(M)$ and $\operatorname{Out}(\Gamma)$ are finite also if $M$ has finite volume and is not compact. This is not proved here.

:::{prf:example} Surfaces are not rigid
:label: ex-rigidity-dimension-two

Hyperbolic surfaces of finite area with isomorphic fundamental groups need not be isometric (compare {prf:ref}`thm-hyperbolic-homotopy-equivalences`). The modular group $\operatorname{PSL}_2(\mathbb{Z})$ is the free product of its subgroups generated by $S$, of order $2$, and by $U=ST$, of order $3$, where $T$ is the class of $z\mapsto z+1$ ({prf:ref}`ex-modular-group-presentation`). Let $\Gamma(2)$ be the principal congruence subgroup of level $2$, and let $\Delta$ be the commutator subgroup of the modular group. The quotient by $\Delta$ is the direct product of cyclic groups of the orders $2$ and $3$. So both subgroups are normal and have the index $6$. Neither of them contains an element of finite order except $1$. For $\Gamma(2)$ this is shown in {prf:ref}`ex-hyperbolic-manifolds`(3). An element of finite order in a free product is conjugate to an element of a factor ({prf:ref}`thm-kurosh`, applied to the cyclic group that it generates), and the factors are mapped injectively to the quotient by $\Delta$. So {prf:ref}`lem-free-product-subgroup-rank` shows that both groups are free groups of rank $1+6(1-\frac12-\frac13)=2$.

Hence $\Gamma(2)\backslash\mathbb{H}$ and $\Delta\backslash\mathbb{H}$ are hyperbolic surfaces of the area $2\pi$ with isomorphic fundamental groups. The group $\Gamma(2)$ has three classes of equivalent cusps ({prf:ref}`ex-congruence-subgroup-cusps`). The class of $T=S^{-1}U$ in the quotient by $\Delta$ has the order $6$. So the stabiliser of $\infty$ in $\Delta$ has the index $6$ in the stabiliser in the modular group, and $\Delta$ has only one class of cusps ({prf:ref}`prop-cusps-finite-index`(3)). Conjugation by an isometry of $\mathbb{H}$ maps parabolic elements to parabolic elements. So the two groups are not conjugate in $\operatorname{Isom}(\mathbb{H})$, and the surfaces are not isometric ({prf:ref}`thm-hyperbolic-manifold-quotient`(4)).
:::

Compact surfaces are not rigid either: on every compact orientable surface of genus $g\ge2$ there are infinitely many hyperbolic metrics of which no two are isometric. This is not proved here.

## Volume

:::{prf:theorem} Degree and volume
:label: thm-hyperbolic-degree-volume

Let $M$ and $N$ be compact oriented hyperbolic manifolds of dimension $n\ge2$.

1. Every continuous map $f\colon M\to N$ satisfies $|\deg(f)|\operatorname{vol}(N)\le\operatorname{vol}(M)$.
1. If $M$ and $N$ are homotopy equivalent, they have the same volume.
1. Every continuous map $M\to M$ has the degree $-1$, $0$, or $1$.
:::

:::{prf:proof}
By {prf:ref}`thm-hyperbolic-manifold-quotient` and {prf:ref}`prop-hyperboloid-model` $M$ and $N$ are closed oriented hyperbolic manifolds in the sense of {prf:ref}`def-closed-hyperbolic-manifold`. So their volumes are the products of the simplicial volumes with the same positive number $v_n$ ({prf:ref}`thm-simplicial-volume-hyperbolic`). Now (1) and (2) are {prf:ref}`prop-simplicial-volume-degree`(1) and (2), and (3) follows from (1), because $\operatorname{vol}(M)>0$.
:::

A compact orientable hyperbolic surface of genus $g$ has the area $4\pi(g-1)$ ({prf:ref}`thm-hyperbolic-surfaces-genus`). So the areas of these surfaces are the multiples of $4\pi$, and by (1) a map of nonzero degree between two such surfaces does not increase the genus. The volumes in dimension three form a more complicated set.

:::{prf:theorem} Volumes in dimension three
:label: thm-hyperbolic-volumes-dimension-three

Let $V$ be the set of the volumes of the hyperbolic manifolds of dimension three with finite volume.

1. The set $V$ is a well-ordered closed subset of $\mathbb{R}$. So every nonempty subset of $V$ has a smallest element.
1. The order type of $V$ is the ordinal number $\omega^\omega$. In particular $V$ is not discrete.
1. For every $v\in V$ there are only finitely many hyperbolic manifolds of dimension three with the volume $v$, up to isometry.
:::

:::{prf:theorem} Volumes in higher dimensions
:label: thm-hyperbolic-volumes-finiteness

Let $n\ge4$ and $x>0$. Up to isometry there are only finitely many hyperbolic manifolds of dimension $n$ whose volume is at most $x$.
:::

Both theorems are given here without proof. By the second one the volumes in a dimension $n\ge4$ form a discrete closed subset of $\mathbb{R}$.

:::{prf:theorem} The Weeks manifold
:label: thm-weeks-manifold

Up to isometry there is exactly one compact orientable hyperbolic manifold of dimension three with the smallest volume. It is called the *Weeks manifold*, and its volume is $0.9427\ldots$ Every compact orientable hyperbolic manifold of dimension three whose volume is at most $0.943$ is isometric to it.
:::

The theorem is given here without proof. Its proof uses computer calculations with rigorous bounds for the errors of the floating-point arithmetic. By {prf:ref}`thm-hyperbolic-homotopy-equivalences` compact hyperbolic manifolds of dimension three that are homeomorphic are isometric. So it is enough to determine the manifold up to homeomorphism.

## Surfaces in manifolds of dimension three

:::{prf:definition} Haken manifolds
:label: def-haken-manifold

Let $M$ be a compact connected orientable manifold of dimension three without boundary.

1. A *two-sided surface* in $M$ is a subset of the form $j(\Sigma\times\{0\})$, where $\Sigma$ is a compact connected orientable surface without boundary and $j$ is a homeomorphism from $\Sigma\times(-1,1)$ onto an open subset of $M$.
1. The manifold $M$ is *irreducible* if every two-sided surface in $M$ that is homeomorphic to the sphere $S^2$ is the boundary of a subset of $M$ that is homeomorphic to the closed ball of dimension three.
1. A two-sided surface $S$ in $M$ is *incompressible* if it is not homeomorphic to $S^2$ and the inclusion $S\to M$ induces an injective homomorphism of the fundamental groups.
1. The manifold $M$ is a *Haken manifold* if it is irreducible and contains an incompressible surface.
:::

Incompressible surfaces are often defined by a condition on discs in $M$ whose boundary lies on the surface. For two-sided surfaces the two definitions are equivalent.

:::{prf:theorem} Finite coverings by Haken manifolds
:label: thm-virtual-haken

Every compact hyperbolic manifold $M$ of dimension three has a finite covering by a Haken manifold. This means that there are a Haken manifold $\widetilde M$ and a covering map $\widetilde M\to M$ with finitely many sheets.
:::

:::{prf:theorem} Surface groups
:label: thm-hyperbolic-surface-subgroups

Let $M$ be a compact hyperbolic manifold of dimension three. There are a compact hyperbolic surface $S$ and a continuous map $S\to M$ that induces an injective homomorphism of the fundamental groups.
:::

Both theorems are given here without proof. The map in the second theorem need not be injective. A stronger form of the first one is {prf:ref}`thm-agol-virtual-fibering`: a compact hyperbolic manifold of dimension three has a finite covering by a manifold that is a fibre bundle over the circle.

% history

Mostow proved in 1968 that two hyperbolic manifolds of finite volume and of the same dimension $n\ge3$ are isometric if there is a quasi-conformal homeomorphism between them. In particular, this holds for compact manifolds that are diffeomorphic (Corollaries 12.2 and 12.3 of {cite}`Mostow1968`). Mostow remarked that the theorem is false in dimension two (Section 12, p. 102 of {cite}`Mostow1968`). There the hyperbolic metrics on a compact orientable surface of genus $g\ge2$ are described by $6g-6$ real parameters (Section 5.3 of {cite}`Thurston2002`). Thurston states the theorem for all isomorphisms of the fundamental groups, credits it to Mostow, and writes that Prasad completed the proof for the manifolds that are not compact (Section 5.7 of {cite}`Thurston2002`). Gromov found another proof, which uses the simplicial volume. Thurston gives it for dimension three (Chapter 6 of {cite}`Thurston2002`). The proof of Gromov extends to all higher dimensions by the theorem of Haagerup and Munkholm on the simplices of largest volume (Section 13.3.5 of {cite}`Martelli2022`).

{prf:ref}`thm-hyperbolic-volumes-dimension-three` is due to Thurston, who used a theorem of Jørgensen on the convergence of hyperbolic manifolds (Section 6.6 of {cite}`Thurston2002`). Gromov credits {prf:ref}`thm-hyperbolic-volumes-finiteness` to Wang (Section 0 of {cite}`Gromov1981Bourbaki`). The Weeks manifold is obtained from the complement of the Whitehead link by Dehn filling with the coefficients $(5,1)$ and $(5,2)$ (Section 1 of {cite}`GabaiMeyerhoffMilley2009`). Gabai, Meyerhoff, and Milley proved that a smaller compact orientable manifold would be a Dehn filling of one of $21$ manifolds with two or three cusps (Theorem 1.1 and Section 2 of {cite}`Milley2009`). Milley examined these fillings, and stated the result up to homeomorphism (Theorem 1.3 of {cite}`Milley2009`). Together this gives {prf:ref}`thm-weeks-manifold` (Corollary 1.3 of {cite}`GabaiMeyerhoffMilley2009`).

Agol proved {prf:ref}`thm-virtual-haken` for all compact aspherical manifolds of dimension three, and says that it resolves a question of Waldhausen (Theorem 9.1 of {cite}`Agol2013`). The proof rests on the surfaces that Kahn and Markovic constructed for {prf:ref}`thm-hyperbolic-surface-subgroups` {cite:p}`KahnMarkovic2012`, on a theorem of Bergeron and Wise, by which the fundamental group of a compact hyperbolic manifold of dimension three acts freely and cocompactly on a $\operatorname{CAT}(0)$ cube complex (Theorem 9.3 of {cite}`Agol2013`), and on results of Haglund and Wise on cube complexes {cite:p}`Agol2013`.

% formalisation-note

The statements of {prf:ref}`thm-hyperbolic-homotopy-equivalences` for two metrics on one compact manifold, of {prf:ref}`thm-weeks-manifold`, and of {prf:ref}`thm-virtual-haken` are written in Lean in Tau Ceti (the Tau Ceti contributors), in the files `Mostow.lean`, `Weeks.lean`, and `VirtualHaken.lean` of the folder `TauCeti/Geometry/Manifold/Riemannian/Hyperbolic`. They are stated there without proof. Haken manifolds are defined in the file `TauCeti/Geometry/Manifold/Haken.lean`.
