(sec-classification-of-covering-spaces)=
# Classification of covering spaces

The connected covering spaces of a sufficiently regular space correspond to the subgroups of its fundamental group, up to conjugation. The trivial subgroup belongs to the universal covering space, which is simply connected and covers every other connected covering space. The whole group belongs to the space itself. More generally a covering space, connected or not, is determined by the action of the paths of the base on its fibres, and every such action occurs.

The condition on the space is that it is locally path-connected and that small loops can be contracted in the whole space ({prf:ref}`def-semilocally-simply-connected-space`). Over the small sets of such a space every covering map is trivial ({prf:ref}`prop-semilocally-simply-connected-spaces`), and CW complexes satisfy the condition ({prf:ref}`prop-cw-locally-contractible`). The main result is {prf:ref}`thm-coverings-and-groupoid-actions`, which says that the covering maps to such a space $X$ are equivalent to the functors from the fundamental groupoid of $X$ to sets, and to the sets with an action of the fundamental group if $X$ is path-connected. The other results are derived from it. {prf:ref}`prop-maps-between-coverings` treats maps between covering spaces and composites of covering maps. The universal covering space is constructed in {prf:ref}`thm-universal-covering-space`, and its universal property is {prf:ref}`prop-universal-property-of-universal-covering`. {prf:ref}`thm-classification-of-connected-coverings` is the correspondence with subgroups, and {prf:ref}`prop-coverings-with-finitely-many-sheets` counts coverings with finitely many sheets. Covering spaces of CW complexes are CW complexes ({prf:ref}`thm-coverings-of-cw-complexes`). In dimension $1$ this gives a topological proof that subgroups of free groups are free ({prf:ref}`cor-coverings-of-graphs`). {prf:ref}`ex-coverings-of-circle-and-torus`, {prf:ref}`ex-coverings-of-figure-eight`, and {prf:ref}`ex-hawaiian-earring` contain the coverings of the circle, the torus, and the figure eight, and a space without a universal covering space.

Covering maps need not be surjective ({prf:ref}`def-covering-map`). Path-connected spaces are not empty. The action $e\cdot[\gamma]$ of the paths on the fibres of a covering map is that of {prf:ref}`def-monodromy`. The product in the fundamental group is $[\alpha][\beta]=[\alpha\cdot\beta]$, where $\alpha$ is traversed first. In the fundamental groupoid $\Pi(X)$ the class $[\gamma\cdot\delta]$ is the composite $[\delta]\circ[\gamma]$. If $T$ is a functor from $\Pi(X)$ to the category of sets and $\gamma$ is a path from $y$ to $z$, we write $s\cdot[\gamma]$ for $T([\gamma])(s)$, where $s\in T(y)$. So $(s\cdot[\gamma])\cdot[\delta]=s\cdot[\gamma\cdot\delta]$. Let $p\colon E\to X$ and $p'\colon E'\to X$ be covering maps. A *map over $X$* from $E$ to $E'$ is a continuous map $f\colon E\to E'$ with $p'\circ f=p$. The covering maps $p$ and $p'$ are *isomorphic* if there is a homeomorphism over $X$ from $E$ to $E'$.

## Semilocally simply connected spaces

:::{prf:definition} Semilocally simply connected space
:label: def-semilocally-simply-connected-space

A topological space $X$ is *semilocally simply connected* if every point $x\in X$ has a neighbourhood $U$ such that every loop at $x$ in $U$ is null-homotopic in $X$. An open subset $U$ of $X$ is *relatively simply connected* in $X$ if it is path-connected and any two paths in $U$ with the same end points are homotopic in $X$.
:::

The homotopies may leave $U$. So a simply connected space is semilocally simply connected, whatever it looks like near its points.

:::{prf:proposition} Semilocally simply connected spaces
:label: prop-semilocally-simply-connected-spaces

1. A locally path-connected space $X$ is semilocally simply connected if and only if the relatively simply connected open subsets form a basis of its topology.
1. Locally contractible spaces are locally path-connected and semilocally simply connected.
1. Let $X$ be locally path-connected, let $U$ be a relatively simply connected open subset of $X$, and let $p\colon E\to X$ be a covering map. Then $U$ is evenly covered by $p$. The sheet over $U$ that contains a point $e$ with $p(e)\in U$ is the set of the points $e\cdot[\eta]$, where $\eta$ is a path in $U$ with $\eta(0)=p(e)$.
1. Let $p\colon E\to X$ be a surjective covering map. Then $E$ is semilocally simply connected if and only if $X$ is.

:::

:::{prf:proof}
(1) If the condition on the basis holds, every point has a neighbourhood as in {prf:ref}`def-semilocally-simply-connected-space`. Conversely let $X$ be semilocally simply connected, let $x\in X$, and let $W$ be an open neighbourhood of $x$. There is an open neighbourhood $W'\subseteq W$ of $x$ such that all loops at $x$ in $W'$ are null-homotopic in $X$. Let $U$ be the path component of $x$ in $W'$. It is open ({prf:ref}`thm-locally-path-connected-components`(2)). Let $\gamma$ and $\delta$ be paths in $U$ from $y$ to $z$, and let $\varepsilon$ be a path in $U$ from $x$ to $y$. The loop $\varepsilon\cdot\gamma\cdot\overline{\delta}\cdot\overline{\varepsilon}$ at $x$ is null-homotopic in $X$, so $\gamma$ and $\delta$ are homotopic in $X$.

(2) Locally contractible spaces are locally path-connected ({prf:ref}`prop-locally-contractible-spaces`(1)). Let $U$ be a neighbourhood of $x$ for which there is a homotopy $h\colon U\times[0,1]\to X$ from the inclusion to a constant map. Let $\alpha$ be a loop at $x$ in $U$ and $\beta(t)=h(x,t)$. By {prf:ref}`thm-fundamental-groupoid-functor`(2) the loop $\alpha\cdot\beta$ is homotopic to $\beta$, so $\alpha$ is null-homotopic in $X$.

(3) Let $e\in p^{-1}(U)$ and $x=p(e)$. For $z\in U$ let $s_e(z)=e\cdot[\eta]$, where $\eta$ is a path in $U$ from $x$ to $z$. The class $[\eta]$ and the point $s_e(z)$ depend only on $e$ and $z$, and $p(s_e(z))=z$. Let $V_e=s_e(U)$. We show that $V_e$ is open and that $s_e$ is a homeomorphism onto $V_e$. Its inverse map is the restriction of $p$, which is continuous. Let $z\in U$. By {prf:ref}`prop-local-triviality`(2) there is a path-connected open neighbourhood $W\subseteq U$ of $z$ that is evenly covered by $p$. Let $S$ be the sheet over $W$ that contains $s_e(z)$, and let $\sigma\colon W\to S$ be the inverse map of the restriction of $p$ to $S$. For $w\in W$ let $\zeta$ be a path in $W$ from $z$ to $w$. Its lift with the initial point $s_e(z)$ is $\sigma\circ\zeta$, so $s_e(w)=s_e(z)\cdot[\zeta]=\sigma(w)$. Hence $s_e$ agrees with $\sigma$ on $W$. So $s_e$ is continuous at $z$, and $V_e$ contains the open neighbourhood $S$ of $s_e(z)$.

If $V_e$ and $V_{e'}$ have a common point $e\cdot[\eta]=e'\cdot[\eta']$, then $e'=e\cdot[\eta\cdot\overline{\eta'}]\in V_e$, and it follows that $V_{e'}=V_e$. So the sets $V_e$ form a partition of $p^{-1}(U)$ into open sets that are mapped homeomorphically onto $U$ by $p$.

(4) Let $X$ be semilocally simply connected, $e\in E$, and $x=p(e)$. Let $U$ be a neighbourhood of $x$ as in the definition. If $\alpha$ is a loop at $e$ in $p^{-1}(U)$, then $p\circ\alpha$ is null-homotopic in $X$, so $\alpha$ is null-homotopic in $E$ ({prf:ref}`thm-covering-fundamental-group`(1)). Conversely let $E$ be semilocally simply connected, $x\in X$, and $e$ a point of the fibre over $x$. Let $U$ be an evenly covered open neighbourhood of $x$, let $S$ be the sheet over $U$ that contains $e$, and let $V$ be a neighbourhood of $e$ in $E$ such that all loops at $e$ in $V$ are null-homotopic in $E$. The set $p(S\cap V)$ is a neighbourhood of $x$. A loop at $x$ in it is the image of a loop at $e$ in $S\cap V$, and so it is null-homotopic in $X$.
:::

By (2), topological manifolds are semilocally simply connected, since every point has a neighbourhood that is homeomorphic to a Euclidean space.

:::{prf:proposition} CW complexes are locally contractible
:label: prop-cw-locally-contractible

Every CW complex is strongly locally contractible. In particular it is locally path-connected and semilocally simply connected.
:::

:::{prf:proof}
Let $X$ be a CW complex, $x\in X$, and $O$ an open neighbourhood of $x$. Let $e$ be the cell that contains $x$, let $m$ be its dimension, and let $\Phi_e(u)=x$ with $u\in E^m$. There is a closed ball $B\subseteq E^m$ with the centre $u$ such that $\Phi_e(B)\subseteq O$. For $m=0$ let $B=E^0$. Let $B'$ be the open ball with the same radius, or $B'=B$ if $m=0$, and let $N_m=\Phi_e(B')$. The set $N_m$ is open in $X_m$, because $X_m$ has the quotient topology of {prf:ref}`thm-cw-decomposition`(1). It is homeomorphic to $B'$, and its closure is contained in $\Phi_e(B)\subseteq O$.

Let $n>m$, and suppose that a set $N_{n-1}\subseteq X_{n-1}$ has been constructed that is open in $X_{n-1}$ and whose closure $C$ in $X_{n-1}$ is contained in $O$. For an $n$-cell with the characteristic map $\Phi\colon D^n\to X$ the set $K=\{z\in S^{n-1}\mid\Phi(z)\in C\}$ is compact, and $\Phi^{-1}(O)$ is an open set that contains $K$. So there is a number $\varepsilon$ with $0<\varepsilon<1$, which depends on the cell, such that $\Phi(rz)\in O$ for $z\in K$ and $1-\varepsilon\le r\le1$. Let $N_n$ be the union of $N_{n-1}$ and of the sets

$$
\{\Phi(rz)\mid z\in S^{n-1},\ \Phi(z)\in N_{n-1},\ 1-\varepsilon<r\le1\}
$$

for all $n$-cells. The inverse images of $N_n$ in $X_{n-1}$ and in the discs are open, so $N_n$ is open in $X_n$. The union of $C$ and of the sets $\{\Phi(rz)\mid z\in K,\ 1-\varepsilon\le r\le1\}$ is closed in $X_n$ and contained in $O$, and it contains $N_n$. We have $N_n\cap X_{n-1}=N_{n-1}$. The formula $k^n(\Phi(rz),t)=\Phi(((1-t)r+t)z)$ defines a homotopy $k^n\colon N_n\times[0,1]\to N_n$ relative to $N_{n-1}$ from the identity map to a retraction onto $N_{n-1}$. It is continuous by {prf:ref}`thm-quotient-map-product`, since $N_n$ is an open subset of $X_n$ and so has the quotient topology of its inverse image.

Let $N=\bigcup_{n\ge m}N_n$. Since $N\cap X_n=N_n$ for $n\ge m$ and $N\cap X_n$ is empty for $n<m$, the set $N$ is open in $X$, and $x\in N\subseteq O$. For $y\in N_n$ let $h(y,t)=y$ if $0\le t\le2^{m-n}$, and let $h(y,t)=k^{m+l}(h(y,2^{-l}),2^lt-1)$ if $2^{-l}\le t\le2^{-l+1}$ and $l=n-m,\dots,1$. Since $k^n$ is constant on $N_{n-1}$, these maps agree for different $n$, and they define a map $h\colon N\times[0,1]\to N$. The space $X\times[0,1]$ is a CW complex ({prf:ref}`prop-cw-basic`(4)), so a subset of $N\times[0,1]$ is open if its intersections with all sets $X_n\times[0,1]$ are open in these. Hence $h$ is continuous. It is a homotopy relative to $N_m$ from the identity map to a retraction onto $N_m$. Since $N_m$ is homeomorphic to a ball, $N$ is contractible. The last assertion follows from {prf:ref}`prop-locally-contractible-spaces`(1) and {prf:ref}`prop-semilocally-simply-connected-spaces`(2).
:::

## Coverings and the fundamental groupoid

:::{prf:theorem} Coverings as actions of the fundamental groupoid
:label: thm-coverings-and-groupoid-actions

Let $X$ be a locally path-connected space.

1. Let $p\colon E\to X$ and $p'\colon E'\to X$ be covering maps. For every point $x\in X$ let $f_x$ be a map from the fibre of $p$ over $x$ to the fibre of $p'$ over $x$. The map $f\colon E\to E'$ that consists of the maps $f_x$ is continuous if and only if $f(e\cdot[\gamma])=f(e)\cdot[\gamma]$ for every path $\gamma$ in $X$ and every point $e$ of the fibre of $p$ over $\gamma(0)$.
1. Let $X$ be semilocally simply connected, and let $T$ be a functor from $\Pi(X)$ to the category of sets. Let $E_T$ be the set of the pairs $(y,s)$ with $y\in X$ and $s\in T(y)$. There is exactly one topology on $E_T$ for which $p_T\colon E_T\to X$, $(y,s)\mapsto y$, is a covering map with $(y,s)\cdot[\gamma]=(\gamma(1),s\cdot[\gamma])$ for all paths $\gamma$ in $X$, where $y=\gamma(0)$ and $s\in T(y)$. The sets

   $$
   U[y,s]=\{(\eta(1),s\cdot[\eta])\mid\eta\text{ is a path in }U\text{ with }\eta(0)=y\},
   $$

   where $U$ is a relatively simply connected open subset of $X$, $y\in U$, and $s\in T(y)$, form a basis of this topology.
1. Let $X$ be semilocally simply connected and path-connected, and let $x\in X$. Every set with a right action of $\pi_1(X,x)$ is isomorphic to the fibre over $x$ of a covering map to $X$. If $p$ and $p'$ are covering maps as in (1), then every map from the fibre of $p$ over $x$ to the fibre of $p'$ over $x$ that commutes with the actions of $\pi_1(X,x)$ is the restriction of exactly one map over $X$ from $E$ to $E'$. A covering space of $X$ is path-connected if and only if $\pi_1(X,x)$ acts transitively on its fibre over $x$ and this fibre is not empty.

:::

:::{prf:proof}
(1) If $f$ is continuous and $\Gamma$ is a lift of $\gamma$ through $p$, then $f\circ\Gamma$ is a lift of $\gamma$ through $p'$. So the condition is satisfied. Conversely suppose that it holds. Let $e\in E$ and $x=p(e)$. There is a path-connected open neighbourhood $U$ of $x$ that is evenly covered by $p$ and by $p'$. Let $S$ be the sheet of $p$ over $U$ that contains $e$, and $S'$ the sheet of $p'$ over $U$ that contains $f(e)$. Let $e_1\in S$, and let $\gamma$ be a path in $U$ from $x$ to $p(e_1)$. The lift of $\gamma$ to $S$ ends at $e_1$, so $e_1=e\cdot[\gamma]$. Hence $f(e_1)=f(e)\cdot[\gamma]$, which is the point of $S'$ over $p(e_1)$. So on $S$ the map $f$ is the composite of $p$ and of the inverse map of the homeomorphism $S'\to U$, and it is continuous at $e$.

(2) Let $\mathcal B$ be the set of the relatively simply connected open subsets of $X$, which is a basis of the topology of $X$ ({prf:ref}`prop-semilocally-simply-connected-spaces`(1)). Let $U\in\mathcal B$. Since the class of a path $\eta$ in $U$ depends only on its end points, $p_T$ maps $U[y,s]$ bijectively onto $U$. If $(z,r)\in U[y,s]$, then $U[z,r]=U[y,s]$. If in addition $U'\in\mathcal B$ and $z\in U'\subseteq U$, then

$$
U'[z,r]=U[y,s]\cap p_T^{-1}(U').
$$

For two such sets $U[y,s]$ and $U_1[y_1,s_1]$ and a point $(z,r)$ in both of them we choose $U'\in\mathcal B$ with $z\in U'\subseteq U\cap U_1$. Then $(z,r)\in U'[z,r]\subseteq U[y,s]\cap U_1[y_1,s_1]$. So these sets form a basis of a topology on $E_T$. By the displayed formula $p_T$ restricts to a homeomorphism from $U[y,s]$ onto $U$. For fixed $y\in U$ the sets $U[y,s]$ with $s\in T(y)$ are disjoint, and their union is $p_T^{-1}(U)$, because a point $(z,r)$ over $z\in U$ belongs to $U[y,r\cdot[\overline{\eta}]]$ for every path $\eta$ in $U$ from $y$ to $z$. So $U$ is evenly covered, and $p_T$ is a covering map.

Let $\gamma$ be a path in $X$, $y=\gamma(0)$, and $s\in T(y)$. For $0\le t\le1$ let $\gamma_t$ be the path $u\mapsto\gamma(tu)$, and let $\Gamma(t)=(\gamma(t),s\cdot[\gamma_t])$. There is a subdivision $0=t_0<\dots<t_n=1$ such that every set $\gamma([t_{k-1},t_k])$ is contained in a set $U_k\in\mathcal B$ ({prf:ref}`thm-lebesgue-number`). For $t\in[t_{k-1},t_k]$ the point $\Gamma(t)$ belongs to $U_k[\Gamma(t_{k-1})]$, so $\Gamma$ is continuous on this interval. Hence $\Gamma$ is the lift of $\gamma$ with the initial point $(y,s)$, and its end point is $(\gamma(1),s\cdot[\gamma])$. The topology is the only one with the required properties, because by (1) the identity map of $E_T$ is a homeomorphism between any two such topologies.

(3) Let $A$ be a set with a right action of $\pi_1(X,x)$. For every $y\in X$ choose a path $\delta_y$ from $x$ to $y$, with $\delta_x=c_x$. Let $T(y)=A$ for all $y\in X$, and for a path $\gamma$ from $y$ to $z$ let $a\cdot[\gamma]=a\cdot[\delta_y\cdot\gamma\cdot\overline{\delta_z}]$, where the right-hand side is the given action. This is a functor, and for loops at $x$ it is the given action. So the fibre of $p_T$ over $x$ is isomorphic to $A$.

Let $g$ be a map from the fibre of $p$ over $x$ to the fibre of $p'$ over $x$ that commutes with the actions. If $f$ is a map over $X$ that extends $g$, then by (1) we have $f(e)=g(e\cdot[\overline{\delta_y}])\cdot[\delta_y]$ for every point $e$ of the fibre of $p$ over $y$. So $f$ is unique. Define $f$ by this formula. For a path $\gamma$ from $y$ to $z$ let $\alpha=[\delta_y\cdot\gamma\cdot\overline{\delta_z}]$. Then

$$
f(e\cdot[\gamma])=g\bigl((e\cdot[\overline{\delta_y}])\cdot\alpha\bigr)\cdot[\delta_z]=g(e\cdot[\overline{\delta_y}])\cdot\alpha\cdot[\delta_z]=f(e)\cdot[\gamma].
$$

So $f$ is continuous by (1).

By {prf:ref}`thm-path-lifting` every point of a covering space $E$ of $X$ can be joined to a point of the fibre over $x$. So the last assertion follows from {prf:ref}`thm-monodromy-functor`(3).
:::

By (1) and (2) the category of the covering maps to $X$ and of the maps over $X$ is equivalent to the category of the functors from $\Pi(X)$ to sets. By (3) it is equivalent to the category of the right $\pi_1(X,x)$-sets if $X$ is path-connected. The disjoint union of covering spaces corresponds to the disjoint union of sets with an action, and the decomposition of a covering space into its path components corresponds to the decomposition of a set into orbits.

:::{prf:proposition} Maps between coverings, composites
:label: prop-maps-between-coverings

Let $X$ be a topological space, let $q\colon Y\to X$ be a covering map, and let $f\colon E\to Y$ be a continuous map.

1. If $X$ is locally path-connected and $q\circ f$ is a covering map, then $f$ is a covering map. If in addition $Y$ is connected and $E$ is not empty, $f$ is surjective.
1. Let $f$ be a covering map. If $X$ is locally path-connected and semilocally simply connected, or if the fibres of $q$ are finite, then $q\circ f$ is a covering map.
1. If $f$ is a covering map with $m$ sheets over every point of $Y$ and $q$ has $n$ sheets over a point $x\in X$, then the fibre of $q\circ f$ over $x$ has $mn$ points.

:::

:::{prf:proof}
(1) Let $p=q\circ f$, $y\in Y$, and $x=q(y)$. There is a path-connected open neighbourhood $U$ of $x$ that is evenly covered by $p$ and by $q$. Let $V$ be the sheet of $q$ over $U$ that contains $y$. A sheet $S$ of $p$ over $U$ is connected, so $f(S)$ is contained in one sheet of $q$ over $U$. Hence $f^{-1}(V)$ is the union of the sheets $S$ with $f(S)\subseteq V$. On such a sheet $f$ is the composite of $p$ and of the inverse map of the homeomorphism $V\to U$. So $f$ maps $S$ homeomorphically onto $V$, and $V$ is evenly covered by $f$. The second assertion follows from {prf:ref}`prop-covering-map-properties`(3).

(2) Suppose first that $X$ is locally path-connected and semilocally simply connected. Let $U$ be a relatively simply connected open subset of $X$. It is evenly covered by $q$ ({prf:ref}`prop-semilocally-simply-connected-spaces`(3)). Let $V$ be a sheet over $U$. It is path-connected. Two paths in $V$ with the same end points have images in $U$ that are homotopic in $X$, so they are homotopic in $Y$ ({prf:ref}`thm-covering-fundamental-group`(1)). Hence $V$ is relatively simply connected in $Y$. The space $Y$ is locally path-connected ({prf:ref}`prop-covering-map-properties`(4)), so $V$ is evenly covered by $f$. It follows that $U$ is evenly covered by $q\circ f$.

Now let the fibre of $q$ over $x\in X$ be finite, and let $y_1,\dots,y_n$ be its points. Let $U$ be an evenly covered open neighbourhood of $x$, and let $V_i$ be the sheet over $U$ that contains $y_i$. These are all sheets over $U$. Choose open neighbourhoods $W_i\subseteq V_i$ of $y_i$ that are evenly covered by $f$. The intersection $U'$ of $U$ and of the sets $q(W_i)$ is an open neighbourhood of $x$, and it is evenly covered by $q\circ f$.

(3) The fibre of $q\circ f$ over $x$ is the disjoint union of the fibres of $f$ over the points of the fibre of $q$ over $x$.
:::

## The universal covering space

:::{prf:definition} Universal covering
:label: def-universal-covering-space

Let $X$ be a path-connected space. A *universal covering* of $X$ is a covering map $p\colon E\to X$ with a simply connected space $E$. The space $E$ is then called a *universal covering space* of $X$.
:::

:::{prf:theorem} Existence of universal coverings
:label: thm-universal-covering-space

Let $X$ be a path-connected and locally path-connected space. Then $X$ has a universal covering if and only if it is semilocally simply connected.

In this case let $x\in X$, and let $\widetilde X$ be the set of the homotopy classes $[\gamma]$ of paths in $X$ with the initial point $x$. The map $p\colon\widetilde X\to X$, $[\gamma]\mapsto\gamma(1)$, is a universal covering for the topology on $\widetilde X$ with the basis of the sets

$$
\{[\gamma\cdot\eta]\mid\eta\text{ is a path in }U\text{ with }\eta(0)=\gamma(1)\},
$$

where $U$ is a relatively simply connected open subset of $X$ and $\gamma$ is a path from $x$ to a point of $U$. The group $\pi_1(X,x)$ acts on $\widetilde X$ by $(\alpha,[\gamma])\mapsto\alpha[\gamma]=[\alpha\cdot\gamma]$, and $p$ is a quotient covering map with this group.
:::

:::{prf:proof}
A simply connected space is semilocally simply connected, and a covering map from a nonempty space to a path-connected space is surjective ({prf:ref}`thm-path-lifting`(3)). So the condition is necessary by {prf:ref}`prop-semilocally-simply-connected-spaces`(4).

Let $X$ be semilocally simply connected. For $y\in X$ let $T(y)$ be the set of the classes of the paths from $x$ to $y$, with $[\gamma]\cdot[\delta]=[\gamma\cdot\delta]$. This is a functor from $\Pi(X)$ to sets, and $\widetilde X$ with the map $p$ is the covering space $E_T$ of {prf:ref}`thm-coverings-and-groupoid-actions`(2). The lift of a path $\gamma$ from $x$ to $y$ with the initial point $[c_x]$ ends at $[c_x]\cdot[\gamma]=[\gamma]$. So $\widetilde X$ is path-connected. The stabiliser of $[c_x]$ in $\pi_1(X,x)$ is trivial, because $[c_x]\cdot\alpha=\alpha$. By {prf:ref}`thm-covering-fundamental-group`(1) and (3) the group $\pi_1(\widetilde X,[c_x])$ is trivial. So $\widetilde X$ is simply connected.

For $\alpha\in\pi_1(X,x)$ the map $[\gamma]\mapsto\alpha[\gamma]$ preserves the fibres of $p$ and commutes with the monodromy, so it is continuous by {prf:ref}`thm-coverings-and-groupoid-actions`(1). The action is free. Its orbits are the fibres, since $[\gamma]=[\gamma\cdot\overline{\delta}][\delta]$ for two paths $\gamma$ and $\delta$ from $x$ to $y$. By {prf:ref}`prop-quotient-covering-maps`(2) the map $p$ is a quotient covering map with the group $\pi_1(X,x)$.
:::

:::{prf:proposition} Universal property
:label: prop-universal-property-of-universal-covering

Let $X$ be a path-connected and locally path-connected space, let $p\colon E\to X$ be a universal covering, $e\in E$, and $x=p(e)$.

1. Let $q\colon Y\to X$ be a covering map and $y$ a point of its fibre over $x$. There is exactly one map $f\colon E\to Y$ over $X$ with $f(e)=y$, and $f$ is a covering map. If $Y$ is path-connected, $f$ is a universal covering of $Y$.
1. Let $p'\colon E'\to X$ be another universal covering and $e'$ a point of its fibre over $x$. There is exactly one homeomorphism $f\colon E\to E'$ over $X$ with $f(e)=e'$.
1. The map $p$ is a quotient covering map with the group $\operatorname{Aut}(p)$ of its deck transformations, and $\operatorname{Aut}(p)$ is isomorphic to $\pi_1(X,x)$.

:::

:::{prf:proof}
(1) The space $E$ is locally path-connected ({prf:ref}`prop-covering-map-properties`(4)) and simply connected. So $p$ has exactly one lift $f$ through $q$ with $f(e)=y$ ({prf:ref}`thm-lifting-criterion`). It is a covering map by {prf:ref}`prop-maps-between-coverings`(1).

(2) By (1) there are maps $f\colon E\to E'$ and $f'\colon E'\to E$ over $X$ with $f(e)=e'$ and $f'(e')=e$. The composites $f'\circ f$ and $f\circ f'$ are the identity maps by {prf:ref}`thm-uniqueness-of-lifts`(1).

(3) The map $p$ is surjective ({prf:ref}`thm-path-lifting`(3)). So the assertion follows from {prf:ref}`thm-deck-transformation-group`(3) and {prf:ref}`prop-deck-transformations`(3).
:::

## Coverings and subgroups

:::{prf:theorem} Classification of connected coverings
:label: thm-classification-of-connected-coverings

Let $X$ be a path-connected, locally path-connected, and semilocally simply connected space, and let $x\in X$. For a covering map $p\colon E\to X$ and a point $e$ of its fibre over $x$ let $C(E,e)=p_*\pi_1(E,e)\subseteq\pi_1(X,x)$.

1. For every subgroup $H$ of $\pi_1(X,x)$ there are a covering map $p\colon E\to X$ with a path-connected space $E$ and a point $e\in E$ with $p(e)=x$ and $C(E,e)=H$. One can take for $E$ the orbit space $H\backslash\widetilde X$ of the universal covering space of {prf:ref}`thm-universal-covering-space` and for $e$ the orbit of $[c_x]$.
1. Let $p\colon E\to X$ and $p'\colon E'\to X$ be covering maps with path-connected spaces $E$ and $E'$, and let $e\in E$ and $e'\in E'$ be points over $x$. There is a map $f\colon E\to E'$ over $X$ with $f(e)=e'$ if and only if $C(E,e)\subseteq C(E',e')$. In this case $f$ is unique, and it is a surjective covering map. It is a homeomorphism if and only if $C(E,e)=C(E',e')$.
1. Let $p$ and $p'$ be as in (2). They are isomorphic if and only if $C(E,e)$ and $C(E',e')$ are conjugate subgroups of $\pi_1(X,x)$.

So $E\mapsto C(E,e)$ defines a bijection from the set of the isomorphism classes of the coverings of $X$ with a path-connected covering space onto the set of the conjugacy classes of subgroups of $\pi_1(X,x)$.
:::

:::{prf:proof}
(1) The group $\pi_1(X,x)$ acts transitively from the right on the set of the right cosets of $H$. By {prf:ref}`thm-coverings-and-groupoid-actions`(3) there is a covering map $p\colon E\to X$ with a path-connected space $E$ whose fibre over $x$ is isomorphic to this set. Let $e$ be the point that corresponds to the coset $H$. The stabiliser of $e$ is $H$, so $C(E,e)=H$ ({prf:ref}`thm-covering-fundamental-group`(3)).

By {prf:ref}`prop-universal-property-of-universal-covering`(1) there is a map $f\colon\widetilde X\to E$ over $X$ with $f([c_x])=e$, and it is a surjective covering map. We have $f([\gamma])=f([c_x]\cdot[\gamma])=e\cdot[\gamma]$ for every path $\gamma$ with $\gamma(0)=x$. So $f([\gamma])=f([\delta])$ if and only if $\gamma(1)=\delta(1)$ and $e\cdot[\gamma\cdot\overline{\delta}]=e$, that is, if and only if $[\gamma]=\alpha[\delta]$ for some $\alpha\in H$. Hence the fibres of $f$ are the orbits of $H$, which acts freely on $\widetilde X$. By {prf:ref}`prop-quotient-covering-maps`(2) and (4) the space $E$ is homeomorphic to $H\backslash\widetilde X$, by a homeomorphism over $X$.

(2) The space $E$ is locally path-connected ({prf:ref}`prop-covering-map-properties`(4)). The existence and the uniqueness of $f$ are the lifting criterion ({prf:ref}`thm-lifting-criterion`(1)). The map $f$ is a surjective covering map by {prf:ref}`prop-maps-between-coverings`(1). If the two subgroups are equal, there is also a map $f'\colon E'\to E$ over $X$ with $f'(e')=e$, and $f$ and $f'$ are inverse to each other by {prf:ref}`thm-uniqueness-of-lifts`(1). If $f$ is a homeomorphism over $X$, its inverse map gives the other inclusion.

(3) Let $f\colon E\to E'$ be a homeomorphism over $X$. Since $E'$ is path-connected, there is $\alpha\in\pi_1(X,x)$ with $f(e)=e'\cdot\alpha$ ({prf:ref}`thm-monodromy-functor`(3)). By (2) and {prf:ref}`thm-covering-fundamental-group`(3) we have $C(E,e)=C(E',e'\cdot\alpha)=\alpha^{-1}C(E',e')\alpha$. Conversely let $C(E,e)=\alpha^{-1}C(E',e')\alpha$. Then $C(E,e)=C(E',e'\cdot\alpha)$, and (2) gives a homeomorphism over $X$. The last assertion follows from (1) and (3).
:::

In this correspondence the number of sheets is the index of the subgroup $H$ ({prf:ref}`thm-covering-fundamental-group`(4)). The covering is normal if and only if $H$ is a normal subgroup, and the group of its deck transformations is isomorphic to $N/H$, where $N$ is the normaliser of $H$ ({prf:ref}`thm-deck-transformation-group`). By (2) the coverings that lie between $\widetilde X$ and $E$ correspond to the subgroups of $H$.

:::{prf:proposition} Coverings with finitely many sheets
:label: prop-coverings-with-finitely-many-sheets

Let $X$ be a path-connected, locally path-connected, and semilocally simply connected space, let $x\in X$, and let $d\ge1$ be an integer.

1. The isomorphism classes of the coverings of $X$ with $d$ sheets correspond bijectively to the homomorphisms from $\pi_1(X,x)$ to the symmetric group $\mathrm{Sym}(d)$, up to conjugation in $\mathrm{Sym}(d)$. The covering space is path-connected if and only if the image of the homomorphism acts transitively on $\{1,\dots,d\}$.
1. Let $\pi_1(X,x)$ be generated by $r$ elements. Then there are at most $(d!)^r$ isomorphism classes of coverings of $X$ with $d$ sheets, and $\pi_1(X,x)$ has at most $(d!)^r$ subgroups of index $d$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-coverings-and-groupoid-actions`(3) the isomorphism classes of the coverings with $d$ sheets correspond to the isomorphism classes of the right actions of $\pi_1(X,x)$ on sets with $d$ elements, and so on the set $\{1,\dots,d\}$. A right action corresponds to the homomorphism $\varphi\colon\pi_1(X,x)\to\mathrm{Sym}(d)$ with $\varphi(\alpha)(i)=i\cdot\alpha^{-1}$. An isomorphism between the actions that belong to $\varphi$ and $\varphi'$ is a permutation $\sigma$ with $\varphi'(\alpha)=\sigma\varphi(\alpha)\sigma^{-1}$ for all $\alpha$.

(2) A homomorphism is determined by its values at the $r$ generators, so there are at most $(d!)^r$ of them. Let $H$ be a subgroup of index $d$. If we number its right cosets in such a way that $H$ has the number $1$, the action on the cosets becomes a right action on $\{1,\dots,d\}$ in which $H$ is the stabiliser of $1$. So $H$ is determined by a homomorphism to $\mathrm{Sym}(d)$.
:::

## Coverings of CW complexes

:::{prf:theorem} Coverings of CW complexes
:label: thm-coverings-of-cw-complexes

Let $X$ be a CW complex with the characteristic maps $\Phi_e\colon D^n\to X$, and let $p\colon E\to X$ be a covering map.

1. The space $E$ is a CW complex whose $n$-skeleton is $p^{-1}(X_n)$. The characteristic maps of its $n$-cells are the lifts $D^n\to E$ of the maps $\Phi_e$ for the $n$-cells $e$ of $X$. Every cell of $E$ is mapped homeomorphically onto a cell of $X$ by $p$.
1. Let $X$ be a finite CW complex with $k_n$ cells of dimension $n$, and let $p$ have $d$ sheets over every point, where $d$ is finite. Then $E$ is a finite CW complex with $dk_n$ cells of dimension $n$.
1. Every deck transformation of $p$ maps every cell of $E$ onto a cell.

:::

:::{prf:proof}
(1) The disc $D^n$ is simply connected and locally path-connected. So for every $n$-cell $e$, every $v\in D^n$, and every $z\in E$ with $p(z)=\Phi_e(v)$ there is exactly one lift $\Psi\colon D^n\to E$ of $\Phi_e$ with $\Psi(v)=z$ ({prf:ref}`thm-lifting-criterion`(1)). In particular, for every $z\in p^{-1}(e)$ there is exactly one pair of a lift $\Psi$ of $\Phi_e$ and a point $v\in E^n$ with $\Psi(v)=z$.

Let $E_n=p^{-1}(X_n)$. This is a closed subset of $E$, and $E_{-1}$ is empty. We show that $E_n$ is obtained from $E_{n-1}$ by attaching $n$-cells with the lifts $\Psi$ as characteristic maps. The condition (a) of {prf:ref}`def-cw-decomposition` has just been verified. For the condition (b) let $O\subseteq E_n$ be a set for which $O\cap E_{n-1}$ is open in $E_{n-1}$ and $\Psi^{-1}(O)$ is open in $D^n$ for all lifts $\Psi$. We have to show that $O$ is open in $E_n$. Let $z\in O$, let $U$ be an evenly covered open neighbourhood of $p(z)$, and let $S$ be the sheet over $U$ that contains $z$. The map $p$ restricts to a homeomorphism from $S\cap E_n$ onto the open subset $U\cap X_n$ of $X_n$. So it is enough to show that $O'=p(O\cap S)$ is open in $X_n$. The set $O'\cap X_{n-1}=p(O\cap S\cap E_{n-1})$ is open in $X_{n-1}$. Let $e$ be an $n$-cell of $X$ and $v\in\Phi_e^{-1}(O')$. Then $\Phi_e(v)=p(z')$ with a point $z'\in O\cap S$, and there is a lift $\Psi$ of $\Phi_e$ with $\Psi(v)=z'$. The set $\Psi^{-1}(O)\cap\Psi^{-1}(S)$ is an open neighbourhood of $v$, and it is contained in $\Phi_e^{-1}(O')$ because $p\circ\Psi=\Phi_e$. So $\Phi_e^{-1}(O')$ is open. By {prf:ref}`thm-cw-decomposition`(1) the set $O'$ is open in $X_n$.

The topology of $E$ is coherent with the subspaces $E_n$. Indeed let $O\subseteq E$ be a set such that $O\cap E_n$ is open in $E_n$ for all $n$, and let $z$, $U$, and $S$ be as above. Then $p(O\cap S)\cap X_n=p(O\cap S\cap E_n)$ is open in $X_n$ for all $n$, so $p(O\cap S)$ is open in $X$, and $O\cap S$ is open in $E$. By {prf:ref}`thm-cw-decomposition`(2) the space $E$ is a CW complex with the skeletons $E_n$ and with the characteristic maps $\Psi$. For a lift $\Psi$ of $\Phi_e$ the map $p$ restricts to the homeomorphism $\Phi_e\circ(\Psi|_{E^n})^{-1}$ from $\Psi(E^n)$ onto $e$.

(2) For an $n$-cell $e$ the lifts of $\Phi_e$ correspond to the $d$ points of the fibre over $\Phi_e(0)$.

(3) If $h$ is a deck transformation and $\Psi$ a lift of $\Phi_e$, then $h\circ\Psi$ is a lift of $\Phi_e$, and $h$ maps the cell $\Psi(E^n)$ onto the cell $(h\circ\Psi)(E^n)$.
:::

:::{prf:corollary} Coverings of graphs and free groups
:label: cor-coverings-of-graphs

1. Every covering space of a graph is a graph. So the fundamental group of every path-connected covering space of a connected graph is free.
1. Let $F$ be a free group with the basis $S$, and let $H$ be a subgroup of $F$. Then $H$ is isomorphic to the fundamental group of a path-connected covering space $Y$ of the wedge $\bigvee_{s\in S}S^1_s$ of circles, and so $H$ is free. The number of the $0$-cells of $Y$ is the index of $H$ in $F$. If $S$ has $r$ elements and $H$ has the finite index $d$, then $Y$ has $dr$ cells of dimension $1$, and $H$ is free of rank $1+d(r-1)$.

:::

:::{prf:proof}
(1) A graph is a CW complex whose cells have dimension at most $1$. So the assertion follows from {prf:ref}`thm-coverings-of-cw-complexes`(1) and {prf:ref}`thm-fundamental-group-graph`.

(2) The wedge $X$ of the circles is a graph with one $0$-cell $*$ and with one $1$-cell for every $s\in S$, and $\pi_1(X,*)\cong F$ ({prf:ref}`thm-fundamental-group-wedge`). By {prf:ref}`prop-cw-locally-contractible` and {prf:ref}`thm-classification-of-connected-coverings`(1) there is a covering map $p\colon Y\to X$ with a path-connected space $Y$ such that $p_*\pi_1(Y,y)$ corresponds to $H$, and $p_*$ is injective ({prf:ref}`thm-covering-fundamental-group`(1)). The $0$-cells of $Y$ are the points of the fibre over $*$, and their number is the index of $H$. If $S$ has $r$ elements and the index is $d$, then $Y$ has $d$ cells of dimension $0$ and $dr$ cells of dimension $1$. By {prf:ref}`thm-fundamental-group-graph`(3) its fundamental group is free of rank $1-d+dr$.
:::

This is a topological proof of the Nielsen–Schreier theorem ({prf:ref}`thm-schreier`).

## Examples

:::{prf:example} Coverings of the circle and of the torus
:label: ex-coverings-of-circle-and-torus

1. The group $\pi_1(S^1,1)$ is infinite cyclic, and its subgroups are the trivial group and the subgroups of index $m\ge1$. So up to isomorphism the covering maps from path-connected spaces onto the circle are $\mathbb{R}\to S^1$, $t\mapsto e^{2\pi it}$, and $S^1\to S^1$, $z\mapsto z^m$, for $m\ge1$.
1. The map $\mathbb{R}^2\to S^1\times S^1$, $(s,t)\mapsto(e^{2\pi is},e^{2\pi it})$, is a universal covering of the torus. The group of its deck transformations is $\mathbb{Z}^2$, which acts by translations. Up to isomorphism, the covering spaces of the torus that are path-connected are the spaces $\mathbb{R}^2/\Lambda$ for the subgroups $\Lambda$ of $\mathbb{Z}^2$. Since every such $\Lambda$ is generated by linearly independent vectors, $\mathbb{R}^2/\Lambda$ is homeomorphic to $\mathbb{R}^2$, to $S^1\times\mathbb{R}$, or to $S^1\times S^1$.
1. The coverings of the torus with $d$ sheets and with a path-connected covering space correspond to the subgroups $\Lambda$ of index $d$ in $\mathbb{Z}^2$, since conjugate subgroups of a commutative group are equal. For such a $\Lambda$ let $a\ge1$ be the integer with $\Lambda\cap(\mathbb{Z}\times\{0\})=a\mathbb{Z}\times\{0\}$, and let $c\ge1$ be the integer for which $c\mathbb{Z}$ is the image of $\Lambda$ under the second projection. There is exactly one integer $b$ with $0\le b<a$ and $(b,c)\in\Lambda$. Then $\Lambda$ is generated by $(a,0)$ and $(b,c)$, and its index is $ac$. Conversely all $a,c\ge1$ and $b$ with $0\le b<a$ occur. So the number of these coverings is the sum of the divisors $a$ of $d$. For $d=2$ there are three.

:::

:::{prf:example} Coverings of the figure eight
:label: ex-coverings-of-figure-eight

Let $X=S^1\vee S^1$. Its fundamental group is the free group $F$ with the basis $a$, $b$, where $a$ and $b$ are the classes of the two circles. By {prf:ref}`prop-coverings-with-finitely-many-sheets` a covering of $X$ with $d$ sheets is given by two arbitrary permutations of $\{1,\dots,d\}$. Its covering space is the graph with the $0$-cells $1,\dots,d$ and with two $1$-cells that begin at each $i$ and end at $i\cdot a$ and $i\cdot b$.

1. Let $a$ act on $\{1,2,3\}$ by the cycle $(1\,2\,3)$ and let $b$ act trivially. The action is transitive, and its image is a group of order $3$ in which only the identity has fixed points. So the stabiliser of $1$ is the kernel of the action, a normal subgroup of $F$, and the covering is normal. Its group of deck transformations has order $3$.
1. Let $a$ act by $(1\,2)$ and $b$ by $(2\,3)$. These permutations generate $\mathrm{Sym}(3)$, so the action is transitive. A deck transformation gives a permutation that commutes with $(1\,2)$ and with $(2\,3)$. It fixes the point $3$, which is the only fixed point of the first permutation, and the point $1$, which is the only fixed point of the second. So it is the identity, and the covering is not normal.
1. Let $Y$ be the set of the points $(s,t)\in\mathbb{R}^2$ for which $s$ or $t$ is an integer. The map $\mathbb{R}^2\to S^1\times S^1$, $(s,t)\mapsto(e^{2\pi is},e^{2\pi it})$, restricts to a covering map from $Y$ onto $(S^1\times\{1\})\cup(\{1\}\times S^1)$, and this space is homeomorphic to $X$. It is a normal covering with the group $\mathbb{Z}^2$. So $\pi_1(Y)$ is isomorphic to the kernel of the homomorphism $F\to\mathbb{Z}^2$ with $a\mapsto(1,0)$ and $b\mapsto(0,1)$, which is the commutator subgroup of $F$. The union of the line $t=0$ and of the lines on which $s$ is an integer is a maximal tree of the graph $Y$, and infinitely many $1$-cells lie outside it. So the commutator subgroup of $F$ is not finitely generated.

In (1) and (2) the covering space has $3$ cells of dimension $0$ and $6$ cells of dimension $1$, and its fundamental group is free of rank $4$.
:::

:::{prf:example} Hawaiian earring
:label: ex-hawaiian-earring

For $n\ge1$ let $C_n$ be the circle in $\mathbb{R}^2$ with the centre $(\frac1n,0)$ and the radius $\frac1n$. The union $X$ of these circles is called the *Hawaiian earring*. It is path-connected. It is also locally path-connected. Indeed, any two different circles meet only in the point $o=(0,0)$, and a disc around $o$ with the radius $\varepsilon$ contains $C_n$ if $n>2/\varepsilon$ and meets each other circle in an arc that contains $o$. For every $n$ the map $r_n\colon X\to C_n$ that is the identity on $C_n$ and maps all other circles to $o$ is continuous, because the inverse image of $C_n\setminus\{o\}$ is an open subset of $X$ on which $r_n$ is the identity, $r_n$ is constant on the open set $X\setminus C_n$, and $r_n$ maps the disc with the radius $\varepsilon$ around $o$ into itself. So a loop that runs once around $C_n$ is not null-homotopic in $X$, because its image under $r_n$ is not null-homotopic in $C_n$. Every neighbourhood of $o$ contains such loops. Hence $X$ is not semilocally simply connected, and it has no universal covering ({prf:ref}`thm-universal-covering-space`).

Let $CX=(X\times[0,1])/(X\times\{1\})$ be the cone over $X$. It is contractible, so it is semilocally simply connected. But a neighbourhood of the point $(o,0)$ that does not meet $X\times[\frac12,1]$ is never simply connected, since it is mapped to $X$ by the projection and contains loops around circles $C_n$. So in {prf:ref}`def-semilocally-simply-connected-space` it is essential that the homotopies may leave the set $U$.
:::

% history

The construction of the universal covering surface by homotopy classes of paths goes back to the
uniformisation of functions. Poincaré defined a surface over a given one in 1883 in this way, by
means of the closed paths along which many-valued functions are continued {cite:p}`Poincare1883`
(p. 179 of {cite}`Hawkins1999`), and he returned to it in 1907 {cite:p}`Poincare1907` (pp. 180–181
of {cite}`Hawkins1999`). According to Hawkins, Weyl's book of 1913 contains the description that
has become customary. The points of the universal covering surface are the classes of the curves
from a fixed point, and a neighbourhood of such a point is obtained by attaching all curves in a
neighbourhood of the end point (pp. 47–51 of {cite}`Weyl1913`) (p. 183 of {cite}`Hawkins1999`).
This is the topology in {prf:ref}`thm-universal-covering-space`. Hawkins also reports that
Schreier constructed the universal covering group of a topological group in 1925 in a different
way {cite:p}`Schreier1925` (p. 171 of {cite}`Hawkins1999`).

That every subgroup of a free group is free is proved in Schreier's paper of 1927, together with
the formula for the rank of a subgroup of finite index in {prf:ref}`cor-coverings-of-graphs` (pp.
161–162 of {cite}`Schreier1927`). Schreier writes that Nielsen had proved the theorem in 1921 for
subgroups with finitely many generators {cite:p}`Nielsen1921` (p. 161 of {cite}`Schreier1927`).
The topological proof in {prf:ref}`cor-coverings-of-graphs` is that of Hatcher's book
{cite:p}`Hatcher2002`.

The equivalence of covering maps with functors on the fundamental groupoid is the first of the
three forms in which tom Dieck's book states the classification {cite:p}`tomDieck2008`. The
present text starts from it as well and derives the universal covering and the coverings with a
given subgroup as special cases. In the books of Munkres {cite:p}`Munkres2000` and Hatcher
{cite:p}`Hatcher2002` the universal covering or the covering with a given subgroup is constructed
directly from paths. The Hawaiian earring is treated in both books, by Munkres under the name
infinite earring and by Hatcher as the shrinking wedge of circles.

% formalisation-note

In Mathlib, covering maps are defined by Thomas Browning in the file `Covering/Basic.lean` of the folder `Topology`, and the lifting of paths and homotopies and the monodromy are treated by Junyan Xu in `Homotopy/Lifting.lean` of the same folder. The universal covering space and the classification are formalised in Tau Ceti, in the folder `TauCeti/AlgebraicTopology/UniversalCover`. Its files `Basic.lean`, `Covering.lean`, and `Action.lean`, with the construction and the action of the fundamental group, are by Kim Morrison. Its folder `Classification`, with the subgroups and the monodromy, is by the Tau Ceti contributors. Coverings of CW complexes are in the file `Classical/Covering.lean` of the folder `TauCeti/Topology/CWComplex`, also by the Tau Ceti contributors. That subgroups of free groups are free is proved in Mathlib by David Wärn, in the file `NielsenSchreier.lean` of the folder `GroupTheory/FreeGroup`. The formula for the rank of a subgroup of finite index is in Tau Ceti, in the file `Schreier.lean` of the folder `TauCeti/GroupTheory/FreeGroup`. Covering spaces of the circle and of tori are treated there in the file `Torus/Cover.lean` of the folder `UniversalCover`, as covering spaces of quotients of commutative topological groups. Of {prf:ref}`prop-cw-locally-contractible` only the local path-connectedness was found. The bounds in {prf:ref}`prop-coverings-with-finitely-many-sheets`, the count of the coverings of the torus, and the examples of the figure eight and the Hawaiian earring were not found in Mathlib or in Tau Ceti at the commits used here.
