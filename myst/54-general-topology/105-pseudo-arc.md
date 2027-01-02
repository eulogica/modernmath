(sec-pseudo-arc)=
# The pseudo-arc

The pseudo-arc is, up to homeomorphism, the only compact connected metrizable space with more than one point that can be covered by arbitrarily fine chains of open sets and in which no compact connected subset is the union of two smaller ones. In other words, it is the only nondegenerate continuum that is both chainable ({prf:ref}`def-chainable-continuum`) and hereditarily indecomposable ({prf:ref}`def-hereditarily-indecomposable-continuum`). Like an arc, it can be embedded in the plane. It contains no arc, but it is homeomorphic to each of its nondegenerate subcontinua, and any of its points can be mapped to any other by a homeomorphism of the pseudo-arc onto itself. In the sense of Baire category, almost all continua in the plane are pseudo-arcs.

This page contains

1. the theorem that the homeomorphisms between two pseudo-arcs form a dense $G_\delta$ subset of the space of all continuous surjections ({prf:ref}`thm-pseudo-arc-surjections`);
1. its consequences, the uniqueness and the homogeneity of the pseudo-arc ({prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`) and the description of its subcontinua and of some of its images ({prf:ref}`thm-pseudo-arc-subcontinua`);
1. the theorem that the pseudo-arc maps onto every chainable continuum, and that any two such maps differ only by a homeomorphism of the pseudo-arc and an arbitrarily small error ({prf:ref}`thm-pseudo-arc-chainable-images`), and characterisations of the pseudo-arc among chainable continua ({prf:ref}`thm-pseudo-arc-characterisation`);
1. the theorem that most continua in a convex set of dimension at least two are pseudo-arcs ({prf:ref}`thm-pseudo-arcs-generic`).

Continua are compact connected metrizable spaces ({prf:ref}`def-continuum`), and $I$ is the interval $[0,1]$. For a continuum $X$ the letter $d$ stands for any metric that defines its topology, and $\|f-g\|$ is the supremum of the distances $d(f(a),g(a))$ for maps $f$ and $g$ to a metric space.

(sec-pseudo-arc-uniqueness)=
## Definition, uniqueness, and homogeneity

:::{prf:definition} Pseudo-arc
:label: def-pseudo-arc

A *pseudo-arc* is a nondegenerate hereditarily indecomposable chainable continuum ({prf:ref}`def-hereditarily-indecomposable-continuum` and {prf:ref}`def-chainable-continuum`).
:::

Pseudo-arcs exist by {prf:ref}`thm-hereditarily-indecomposable-exists`, and by {prf:ref}`thm-chainable-planar` there are pseudo-arcs in the plane. Limits of inverse sequences $(I,\varphi_n)_{n\in\mathbb{N}}$ with sufficiently crooked surjective maps $\varphi_n$ are pseudo-arcs ({prf:ref}`thm-crooked-inverse-limit`).

To obtain homeomorphisms with prescribed values at one or two points, we use marked continua. For $F\subseteq\{0,1\}$, an $F$-marked chainable continuum $X$ has a distinguished point $x_i$ for every $i\in F$, and for every $\varepsilon>0$ it has a surjective $\varepsilon$-map $f\colon X\to I$ with $f(x_i)=i$ for all $i\in F$. Marked maps send $x_i$ to $y_i$ ({prf:ref}`def-end-point-chainable`). By {prf:ref}`thm-hereditarily-indecomposable-end-points` a pseudo-arc $P$ becomes $\{0\}$-marked by any point $p_0\in P$, and $\{0,1\}$-marked by any two points $p_0,p_1\in P$ that belong to different composants.

The uniqueness and the homogeneity of the pseudo-arc and the results on its images all rest on the next lemma. If $Z=Q$ and $g$ is the identity, it says that a surjective map from $P$ to $Q$ can be approximated by surjective maps with small fibres.

:::{prf:lemma} Approximate factorisation
:label: lem-pseudo-arc-factorisation

Let $F\subseteq\{0,1\}$, let $P$ and $Q$ be $F$-marked pseudo-arcs and $Z$ an $F$-marked chainable continuum, and let $f\colon P\to Z$ and $g\colon Q\to Z$ be marked continuous surjective maps. For every $\varepsilon>0$ there is a marked continuous surjective map $v\colon P\to Q$ that is an $\varepsilon$-map and satisfies $\|g\circ v-f\|<\varepsilon$.
:::

:::{prf:proof}
Let $z\colon Z\to I$ be a marked surjective $\varepsilon$-map. By {prf:ref}`prop-epsilon-maps`(1) there is $\theta>0$ such that $|z(a)-z(b)|<\theta$ implies $d(a,b)<\varepsilon$. Let $\eta>0$ be the number given by {prf:ref}`lem-epsilon-map-factorisation` for $z\circ f$ and $\theta/4$. Since $P$ is $F$-marked, choose a marked surjective $\min\{\varepsilon,\eta\}$-map $x\colon P\to I$. It is both an $\varepsilon$-map and an $\eta$-map. At each marked point $p_i$ of $P$ we have $x(p_i)=z(f(p_i))=i$. Hence the lemma gives a continuous surjective map $\varphi\colon I\to I$ with $\varphi(i)=i$ for $i\in F$ and

$$
\|\varphi\circ x-z\circ f\|<\frac\theta4.
$$

As $Q$ is hereditarily indecomposable, {prf:ref}`thm-hereditarily-indecomposable-lifting`(1) gives a marked continuous surjective map $w\colon Q\to I$ with $\|\varphi\circ w-z\circ g\|<\frac\theta4$. Let $\rho>0$ be as in {prf:ref}`prop-epsilon-maps`(1) for $x$ and $\varepsilon$. By uniform continuity choose $0<\delta\le\rho/2$ such that $|s-t|<\delta$ implies $|\varphi(s)-\varphi(t)|<\theta/4$. As $P$ is hereditarily indecomposable and $Q$ is chainable, {prf:ref}`thm-hereditarily-indecomposable-surjections` gives a marked continuous surjective map $v\colon P\to Q$ with $\|w\circ v-x\|<\delta$. Since $\delta\le\rho/2$, {prf:ref}`prop-epsilon-maps`(2) shows that $v$ is an $\varepsilon$-map. Finally

$$
\|z\circ g\circ v-z\circ f\|\le\|z\circ g\circ v-\varphi\circ w\circ v\|+\|\varphi\circ w\circ v-\varphi\circ x\|+\|\varphi\circ x-z\circ f\|<3\theta/4<\theta,
$$

so $d(g(v(a)),f(a))<\varepsilon$ for all $a\in P$. As $P$ is compact, $\|g\circ v-f\|<\varepsilon$.
:::

:::{prf:theorem} Most surjections are homeomorphisms
:label: thm-pseudo-arc-surjections

Let $F\subseteq\{0,1\}$, and let $P$ and $Q$ be $F$-marked pseudo-arcs. The set $S$ of marked continuous surjective maps from $P$ to $Q$ is a nonempty complete metric space with the metric $(u,v)\mapsto\|u-v\|$, and the homeomorphisms in $S$ form a dense $G_\delta$ subset of $S$.
:::

:::{prf:proof}
The space $C(P,Q)$ of continuous maps is complete. We show that $S$ is closed in it. The conditions on the points are closed. If $u\in C(P,Q)$ is the limit of surjective maps $u_n$ and $b\in Q$, there are $a_n\in P$ with $u_n(a_n)=b$, and $d(u(a_n),b)\le\|u-u_n\|$ tends to $0$. So $b$ belongs to the compact set $u(P)$. The set $S$ is not empty by {prf:ref}`thm-hereditarily-indecomposable-surjections`, applied to marked continuous surjective maps $f\colon P\to I$ and $z\colon Q\to I$.

For $n\ge1$ let $S_n$ be the set of $\frac1n$-maps in $S$. It is open by {prf:ref}`prop-epsilon-maps`. Given $f\in S$ and $r>0$, apply {prf:ref}`lem-pseudo-arc-factorisation` with $Z=Q$, $g$ the identity of $Q$, and $\varepsilon=\min\{r,1/n\}$. This gives $v\in S_n$ with $\|v-f\|<r$, so $S_n$ is dense. By {prf:ref}`thm-baire-category` the intersection of the sets $S_n$ is a dense $G_\delta$ subset of $S$. Its elements are the injective maps in $S$, and these are homeomorphisms by {prf:ref}`thm-compact-to-hausdorff`.
:::

:::{prf:theorem} Uniqueness
:label: thm-pseudo-arc-unique

Any two pseudo-arcs are homeomorphic.
:::

:::{prf:proof}
By {prf:ref}`thm-pseudo-arc-surjections` with $F=\emptyset$ there are homeomorphisms between them, because a dense subset of a nonempty space is not empty.
:::

This justifies speaking of *the* pseudo-arc.

:::{prf:theorem} Homogeneity
:label: thm-pseudo-arc-homogeneous

Let $P$ be the pseudo-arc.

1. For all $p,q\in P$ there is a homeomorphism $h\colon P\to P$ with $h(p)=q$.
1. If $p_0,p_1\in P$ belong to different composants and $q_0,q_1\in P$ belong to different composants, there is a homeomorphism $h\colon P\to P$ with $h(p_0)=q_0$ and $h(p_1)=q_1$.

:::

:::{prf:proof}
By {prf:ref}`thm-hereditarily-indecomposable-end-points` the pseudo-arc $P$ is $\{0\}$-marked by $p$ and by $q$ in (1), and $\{0,1\}$-marked by $p_0,p_1$ and by $q_0,q_1$ in (2). In both cases {prf:ref}`thm-pseudo-arc-surjections` gives a marked homeomorphism.
:::

The pseudo-arc has uncountably many composants, and each of them has more than one point ({prf:ref}`thm-composants` and {prf:ref}`cor-growing-subcontinua`). Homeomorphisms map composants to composants. So no homeomorphism of $P$ maps two points of the same composant to two points of different composants, and the condition in (2) cannot be left out.

:::{prf:theorem} Subcontinua and images
:label: thm-pseudo-arc-subcontinua

Let $P$ be the pseudo-arc.

1. Every nondegenerate subcontinuum of $P$ is homeomorphic to $P$. No subspace of $P$ is an arc.
1. Let $f\colon P\to Y$ be a continuous surjective map to a Hausdorff space $Y$ with more than one point such that $f^{-1}(\{y\})$ is connected for every $y\in Y$. Then $Y$ is homeomorphic to $P$.

:::

:::{prf:proof}
By {prf:ref}`thm-chainable-permanence` and {prf:ref}`prop-hereditarily-indecomposable`(2) the nondegenerate subcontinua and the image $Y$ are chainable and hereditarily indecomposable, so they are pseudo-arcs, and $P$ contains no arc. The claims follow from {prf:ref}`thm-pseudo-arc-unique`.
:::

(sec-pseudo-arc-images)=
## Maps onto chainable continua

:::{prf:theorem} Chainable images
:label: thm-pseudo-arc-chainable-images

Let $P$ be the pseudo-arc and $Z$ a chainable continuum.

1. There is a continuous surjective map from $P$ to $Z$.
1. If $f,g\colon P\to Z$ are continuous surjective maps and $\varepsilon>0$, there is a homeomorphism $h\colon P\to P$ with $\|g\circ h-f\|<\varepsilon$.

:::

:::{prf:proof}
{prf:ref}`thm-hereditarily-indecomposable-surjections` contains (1). In (2) we may assume that $Z$ is nondegenerate. {prf:ref}`lem-pseudo-arc-factorisation` with $F=\emptyset$ gives a continuous surjective map $v\colon P\to P$ with $\|g\circ v-f\|<\frac\varepsilon2$. As $g$ is uniformly continuous, {prf:ref}`thm-pseudo-arc-surjections` gives a homeomorphism $h\colon P\to P$ so close to $v$ that $\|g\circ h-g\circ v\|<\frac\varepsilon2$.
:::

:::{prf:theorem} Characterisations
:label: thm-pseudo-arc-characterisation

The following are equivalent for a nondegenerate chainable continuum $X$.

1. $X$ is a pseudo-arc.
1. Every point of $X$ is an end point of $X$.
1. For all continuous surjective maps $f,g\colon X\to I$ and all $\varepsilon>0$ there is a homeomorphism $h\colon X\to X$ with $\|g\circ h-f\|<\varepsilon$.
1. For all continuous surjective maps $f\colon X\to I$ and $g\colon I\to I$ and all $\varepsilon>0$ there is a continuous surjective map $h\colon X\to I$ with $\|g\circ h-f\|<\varepsilon$.

:::

:::{prf:proof}
{prf:ref}`thm-hereditarily-indecomposable-end-points`(1) is the equivalence of (1) and (2), and (1) implies (3) by {prf:ref}`thm-pseudo-arc-chainable-images`(2) with $Z=I$. Let (3) hold, and let $f$, $g$, and $\varepsilon$ be as in (4). There is a continuous surjective map $x\colon X\to I$. By (3) for $f$ and $g\circ x$ there is a homeomorphism $k\colon X\to X$ with $\|g\circ x\circ k-f\|<\varepsilon$, and $h=x\circ k$ is a map as in (4). Finally (4) implies that $X$ is hereditarily indecomposable by {prf:ref}`thm-hereditarily-indecomposable-lifting`(2).
:::

:::{prf:remark} Homogeneous continua
:label: rem-homogeneous-continua

A continuum $X$ is *homogeneous* if for any two points $p,q\in X$ there is a homeomorphism $h\colon X\to X$ with $h(p)=q$. Homogeneity also characterises the pseudo-arc in some classes of continua. Every nondegenerate homogeneous chainable continuum is a pseudo-arc, and so is every nondegenerate homogeneous continuum in $\mathbb{R}^2$ with a connected complement. The proofs are left out here.
:::

(sec-pseudo-arcs-generic)=
## Most continua are pseudo-arcs

For a metric space $S$ let $\mathcal{C}(S)$ be the space of subcontinua of $S$ with the Hausdorff metric ({prf:ref}`thm-space-of-subcontinua`). To show that pseudo-arcs are dense in such a space, we move a given pseudo-arc such that it passes through finitely many given points. The next lemma makes this possible.

:::{prf:lemma} Moving finitely many points
:label: lem-moving-points

Let $V$ be a finite-dimensional real normed space with $\dim V\ge2$, let $U\subseteq V$ be a connected open set, and let $a_0,\dots,a_m$ and $b_0,\dots,b_m$ be points of $U$ such that $a_i\ne a_j$ and $b_i\ne b_j$ for $i\ne j$. There is a homeomorphism $H\colon V\to V$ with $H(a_i)=b_i$ for all $i$ and $H(x)=x$ for all $x\in V\setminus U$.
:::

:::{prf:proof}
Let $B$ be the open ball with centre $c$ and radius $r>0$, and let $w\in V$ with $\|w\|<r$. The map

$$
h_w(x)=x+\max\Bigl\{0,1-\frac{\|x-c\|}r\Bigr\}w
$$

is a homeomorphism of $V$. Indeed, $V$ is complete by {prf:ref}`thm-finite-dimensional-norms`, and the second summand is Lipschitz with a constant less than $1$, so for every $y$ the equation $h_w(x)=y$ has exactly one solution by {prf:ref}`thm-banach-fixed-point`, and the inverse map is Lipschitz too. It is the identity outside $B$, so it maps $B$ to itself, and $h_w(c)=c+w$. So for $u,v\in B$ the homeomorphism $h_{v-c}\circ h_{u-c}^{-1}$ maps $u$ to $v$, and it is the identity outside $B$.

Let $D\subseteq U$ be finite. For $u,v\in U\setminus D$ we write $u\sim v$ if there is a homeomorphism of $V$ that maps $u$ to $v$ and is the identity on $D\cup(V\setminus U)$. This is an equivalence relation, and its classes are open by the first step. We show that there is only one class. Otherwise $U\setminus D$ is the union of two disjoint nonempty open sets $A_1$ and $A_2$ that are unions of classes. For $c\in D$ let $B_c\subseteq U$ be an open ball with centre $c$ and $B_c\cap D=\{c\}$. The set $B_c\setminus\{c\}$ is connected, because for two of its points $u$ and $v$ either the segment from $u$ to $v$ does not contain $c$, or there is a point $w\in B_c$ outside the line through $u$ and $v$, and the segments from $u$ to $w$ and from $w$ to $v$ do not contain $c$. So $B_c\setminus\{c\}$ is contained in $A_1$ or in $A_2$, and if we add $c$ to this set, it remains open. After finitely many steps $U$ is the union of two disjoint nonempty open sets, which contradicts its connectedness.

Now we construct $H$ in $m+1$ steps. Suppose that $H_i$ is a homeomorphism of $V$ that is the identity outside $U$, with $H_i(a_j)=b_j$ for $j<i$; for $i=0$ we take the identity. The points $H_i(a_i)$ and $b_i$ belong to $U$, but not to $D=\{b_0,\dots,b_{i-1}\}$. So there is a homeomorphism $G$ of $V$ with $G(H_i(a_i))=b_i$ that is the identity on $D\cup(V\setminus U)$. Let $H_{i+1}=G\circ H_i$. Then $H=H_{m+1}$ has the required properties.
:::

:::{prf:theorem} Most continua are pseudo-arcs
:label: thm-pseudo-arcs-generic

Let $S$ be a convex subset of a real normed space that is not contained in a line, with the metric given by the norm. The pseudo-arcs form a dense $G_\delta$ subset of $\mathcal{C}(S)$. If $S$ is complete, $\mathcal{C}(S)$ is complete too, and the set of all subcontinua of $S$ that are not pseudo-arcs is meagre in $\mathcal{C}(S)$.
:::

So most continua in the plane, in $\mathbb{R}^n$ with $n\ge2$, in the cubes $[0,1]^n$ with $n\ge2$, and in every Banach space of dimension at least two are pseudo-arcs. The same is true in the Hilbert cube $[0,1]^{\mathbb{N}}$, because it is homeomorphic to a compact convex subset of $\ell^2$, and the topology of $\mathcal{C}(S)$ depends only on the topology of $S$ ({prf:ref}`thm-hausdorff-vietoris`).

:::{prf:proof}
*The pseudo-arcs form a $G_\delta$ set.* We describe the three conditions in the definition of a pseudo-arc.

The set of nondegenerate continua is open. For if $K\in\mathcal{C}(S)$ contains two points with disjoint open neighbourhoods $U$ and $V$ in $S$, then the set of all $L\in\mathcal{C}(S)$ that meet $U$ and $V$ is open by {prf:ref}`thm-hausdorff-vietoris`.

For $\varepsilon>0$ let $\mathcal{O}_\varepsilon$ be the set of all $K\in\mathcal{C}(S)$ for which there are finitely many open sets $V_1,\dots,V_m$ of $S$ with $K\subseteq V_1\cup\dots\cup V_m$ that have diameters less than $\varepsilon$ and satisfy $V_i\cap V_j=\emptyset$ for $|i-j|\ge2$. This set is open by {prf:ref}`thm-hausdorff-vietoris`. We show that $K$ is chainable if and only if it belongs to $\mathcal{O}_\varepsilon$ for all $\varepsilon>0$, so if and only if it belongs to $\mathcal{O}_{1/n}$ for all $n\ge1$. If $K$ belongs to all these sets, it is chainable by {prf:ref}`lem-chain-from-cover`, applied to the sets $V_i\cap K$. Conversely let $K$ be chainable and $\varepsilon>0$. We may assume that $K$ is nondegenerate. By {prf:ref}`prop-chainable-epsilon-maps` and {prf:ref}`prop-epsilon-maps`(1) there are a surjective $\frac\varepsilon2$-map $f\colon K\to I$ and $n\ge1$ such that the compact sets $P_i=f^{-1}([\frac{i-1}n,\frac in])$ with $1\le i\le n$ have diameters at most $\frac\varepsilon2$. If $|i-j|\ge2$, then $P_i$ and $P_j$ are disjoint. So for small $r\in(0,\frac\varepsilon4)$ the open sets $V_i=\{a\in S:d(a,P_i)<r\}$ show that $K\in\mathcal{O}_\varepsilon$.

For $n\ge1$ let $\mathcal{F}_n$ be the set of all $K\in\mathcal{C}(S)$ for which there are subcontinua $A$ and $B$ of $K$ and points $a\in A$ and $b\in B$ with $A\cap B\ne\emptyset$, $d(a,B)\ge\frac1n$, and $d(b,A)\ge\frac1n$. By {prf:ref}`prop-hereditarily-indecomposable`(1) a continuum is hereditarily indecomposable if and only if it belongs to none of these sets. We show that $\mathcal{F}_n$ is closed. Let $(K_j)_{j\in\mathbb{N}}$ be a sequence in $\mathcal{F}_n$ with a limit $K\in\mathcal{C}(S)$, and let $A_j$, $B_j$, $a_j$, and $b_j$ be as in the definition for $K_j$, and $c_j\in A_j\cap B_j$. The union of $K$ and all $K_j$ is a compact set $L$ by {prf:ref}`prop-vietoris-maps`(6), and $\mathcal{C}(L)$ is compact by {prf:ref}`thm-space-of-subcontinua`. So after passing to a subsequence we may assume that the sequences converge, $A_j\to A$ and $B_j\to B$ in $\mathcal{C}(L)$ and $a_j\to a$, $b_j\to b$, and $c_j\to c$ in $L$. The function $(x,C)\mapsto d(x,C)$ is continuous by {prf:ref}`prop-hausdorff-metric-maps`(2). So $a,c\in A$ and $b,c\in B$, $d(a,B)\ge\frac1n$, and $d(b,A)\ge\frac1n$. If $x\in A$, there are $x_j\in A_j\subseteq K_j$ with $x_j\to x$, so $d(x,K)=0$. Hence $A\subseteq K$, and in the same way $B\subseteq K$. So $K\in\mathcal{F}_n$.

The pseudo-arcs are the nondegenerate elements of $\bigcap_{n\ge1}(\mathcal{O}_{1/n}\setminus\mathcal{F}_n)$, so they form a $G_\delta$ set.

*The pseudo-arcs are dense.* Let $K\in\mathcal{C}(S)$ and $\varepsilon>0$. By compactness there is a finite set $E\subseteq K$ such that the open balls $B(e,\frac\varepsilon8)$ with $e\in E$ cover $K$. We join two points of $E$ by an edge if the balls around them meet, so their distance is less than $\frac\varepsilon4$. This graph is connected, because otherwise $K$ would be the union of two disjoint nonempty open subsets. So there is a sequence $e_0,\dots,e_m$ in which all points of $E$ occur such that $\|e_i-e_{i-1}\|<\frac\varepsilon4$ for $1\le i\le m$.

As $S$ is not contained in a line, there is a finite set $E'$ with $E\subseteq E'\subseteq S$ that is not contained in a line. Let $V_0$ be the affine subspace spanned by $E'$. We choose the origin in $V_0$, so that it becomes a finite-dimensional normed space of dimension at least $2$. Its topology is that of a Euclidean space by {prf:ref}`thm-finite-dimensional-norms`. The convex hull of $E'$ is contained in $S\cap V_0$, and it has an interior point $w$ in $V_0$. For $t\in(0,1]$ the points $e_i'=(1-t)e_i+tw$ are interior points of $S\cap V_0$ in $V_0$, and we choose $t$ so small that $\|e_i'-e_i\|<\frac\varepsilon8$ for all $i$. Let $T$ be the union of the segments from $e_{i-1}'$ to $e_i'$ for $1\le i\le m$, or $T=\{e_0'\}$ if $m=0$. Since $\|e_i'-e_{i-1}'\|<\frac\varepsilon4$, every point of $T$ has distance less than $\frac\varepsilon8$ from some $e_i'$. The interior of $S\cap V_0$ is convex, so it contains the compact set $T$. Hence there is $\varrho\in(0,\frac\varepsilon8)$ such that the set $U$ of all points of $V_0$ with distance less than $\varrho$ from $T$ is contained in $S$. The set $U$ is open in $V_0$, and it is connected, because it is a union of open balls with centres in the connected set $T$.

By {prf:ref}`thm-hereditarily-indecomposable-exists` and {prf:ref}`thm-chainable-planar` there is a pseudo-arc in $\mathbb{R}^2$. We embed $\mathbb{R}^2$ as a plane in $V_0$, and after a homothety and a translation we have a pseudo-arc $P\subseteq U$. It is infinite, so it has $m+1$ different points $a_0,\dots,a_m$. Let $b_0,\dots,b_m\in U$ be different points with $\|b_i-e_i'\|<\varrho$, and let $H$ be a homeomorphism of $V_0$ as in {prf:ref}`lem-moving-points`. Then $H(P)$ is a pseudo-arc with $b_0,\dots,b_m\in H(P)\subseteq U\subseteq S$.

Every point of $K$ has distance less than $\frac\varepsilon8$ from some $e_i$, and $\|e_i-b_i\|<\frac\varepsilon8+\varrho<\frac\varepsilon4$. Every point of $H(P)$ has distance less than $\varrho$ from $T$, so its distance from some $e_i'$ is less than $\frac\varepsilon4$, and its distance from $e_i\in K$ is less than $\frac38\varepsilon$. So the Hausdorff distance of $K$ and $H(P)$ is less than $\varepsilon$.

*The last claim.* If $S$ is complete, $\mathcal{C}(S)$ is complete by {prf:ref}`thm-space-of-subcontinua`. A dense $G_\delta$ set is an intersection of countably many open sets, which are dense too, so its complement is a union of countably many closed nowhere dense sets.
:::

% history

Two questions led to the pseudo-arc. Knaster and Kuratowski asked in 1920 whether a nondegenerate homogeneous continuum in the plane must be a simple closed curve (pp. 228–229 of {cite}`Nadler1992`), and Mazurkiewicz asked in 1921 whether a continuum in a Euclidean space that is homeomorphic to each of its nondegenerate subcontinua must be an arc {cite:p}`Mazurkiewicz1921`. In 1948 both questions received a negative answer. Moise constructed continua in the plane from chains of small sets that run through each other in a very crooked way, and proved that any two of them are homeomorphic, that they contain no decomposable continuum, and that they are homeomorphic to all their nondegenerate subcontinua (p. 583 and Theorems 5, 6, 7, and 13 of {cite}`Moise1948`). Moise called them pseudo-arcs, because an arc has the last property too (p. 50 of {cite}`Lewis2016`). Bing proved that a continuum constructed in a similar way is homogeneous (Theorem 13 of {cite}`Bing1948`), although Waraszkiewicz and Choquet had announced results that exclude such an example (p. 729 of {cite}`Bing1948`). In 1949 Moise published a second proof of the homogeneity (pp. 57–58 of {cite}`Moise1949`), (p. 53 of {cite}`Lewis2016`). One condition on the chains in this proof cannot be satisfied as it is printed. This is shown in a preprint of Lupini posted on Zenodo, which has not been refereed and which proves the conclusion from theorems of Bing (Proposition 1 and Theorem 2 of {cite}`LupiniQuasi2026`). The first nondegenerate hereditarily indecomposable continuum had been found by Knaster in 1922 {cite:p}`Knaster1922`, (p. 229 of {cite}`Nadler1992`).

Bing proved in 1951 that any two nondegenerate hereditarily indecomposable chainable continua are homeomorphic, so the continua of Knaster, Moise, and Bing are the same (p. 45 and Theorem 1 of {cite}`Bing1951Hereditarily`). The three properties now serve as the definition of the pseudo-arc (p. 50 of {cite}`Lewis2016`). The theorem also gives homeomorphisms with prescribed values at two points of different composants, as in {prf:ref}`thm-pseudo-arc-homogeneous`(2). The same work contains {prf:ref}`thm-pseudo-arc-subcontinua`(2), in the language of upper semicontinuous collections (Theorem 4 of {cite}`Bing1951Hereditarily`), and the theorem that most continua are pseudo-arcs, for Euclidean spaces of dimension at least two and for Hilbert space (Theorem 2 of {cite}`Bing1951Hereditarily`). For a disc, Mazurkiewicz had already shown that the continua that are not hereditarily indecomposable form a set of first category (pp. 45–46 of {cite}`Bing1951Hereditarily`). Nadler treats cells of dimension at least two and the Hilbert cube in an exercise (Exercise 12.70 of {cite}`Nadler1992`). {prf:ref}`thm-pseudo-arcs-generic` is stated for convex subsets of normed spaces and contains these cases. The characterisation by end points in {prf:ref}`thm-pseudo-arc-characterisation` is due to Bing as well (Theorem 16 of {cite}`Bing1951Snake`).

Mioduszewski proved in the early 1960s that every chainable continuum is a continuous image of the pseudo-arc (Theorem 4.4(i) of {cite}`IrwinSolecki2006`). In 1984 Lewis showed that the homeomorphisms onto their images form a dense $G_\delta$ subset of the space of all continuous maps from the pseudo-arc to itself (Theorem 1.4 of {cite}`Lewis1984`), and Lewis and Smith showed independently that every continuous surjection of the pseudo-arc onto itself is a uniform limit of homeomorphisms (p. 60 of {cite}`Lewis2016`), (p. 3090 of {cite}`IrwinSolecki2006`). Irwin and Solecki extended the second result in 2006 to surjections onto an arbitrary chainable continuum, which is {prf:ref}`thm-pseudo-arc-chainable-images`(2), and proved that no other nondegenerate chainable continuum has this property (Theorems 4.4(ii) and 4.9 of {cite}`IrwinSolecki2006`). They require the property for the maps onto all chainable continua, whereas condition (3) of {prf:ref}`thm-pseudo-arc-characterisation` requires it only for the maps onto the interval. Their proofs use the projective limits of [](#sec-projective-fraisse-limits); the proofs given here use approximate lifting instead.

The two characterisations of {prf:ref}`rem-homogeneous-continua` are quoted from a survey by Lewis. The first one was proved by Bing in 1959 (Characterization 4 of {cite}`Lewis2016`). The second one was completed by a theorem of Hoehn and Oversteegen, after work of Jones, Hagopian, Oversteegen, and Tymchatyn (Characterization 6 and p. 55 of {cite}`Lewis2016`). Concerning the question of Mazurkiewicz, Henderson proved that the arc is the only decomposable continuum that is homeomorphic to all its nondegenerate subcontinua (p. 50 of {cite}`Lewis2016`).
