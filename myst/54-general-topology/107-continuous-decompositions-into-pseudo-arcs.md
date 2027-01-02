(sec-continuous-decompositions-into-pseudo-arcs)=
# Continuous decompositions into pseudo-arcs

A continuous decomposition of a compact metrizable space into pseudo-arcs is a partition into subspaces homeomorphic to the pseudo-arc that vary continuously in the Hausdorff metric. Equivalently, its members are the fibres of an open continuous map onto a Hausdorff space. The pseudo-arc has many such decompositions. If the size of a subcontinuum is measured by a Whitney map, the subcontinua of a given size between that of a point and that of the whole space form one, and the quotient space is a pseudo-arc again. For chainable continua the quotient space determines the decomposition: every homeomorphism between two quotient spaces lifts to a homeomorphism between the continua, and over any closed subset of the quotient space the lift can be prescribed. So homeomorphisms of the pseudo-arc can be changed fibre by fibre, with control of the points that they move and of the distance by which they move them.

This page contains

1. Whitney maps, and the decompositions of a hereditarily indecomposable continuum, in particular of the pseudo-arc, into the subcontinua of a given size ({prf:ref}`prop-whitney-levels` and {prf:ref}`thm-whitney-level-decomposition`);
2. terminal subcontinua, and the proof that the members of a continuous decomposition of a chainable continuum into subcontinua are terminal ({prf:ref}`prop-fibres-terminal-in-chainable-continua`);
3. a chainable continuum with a continuous decomposition into pseudo-arcs over every chainable continuum ({prf:ref}`prop-terminal-pseudo-arc-model`), and the chainability of every space with a continuous decomposition into terminal pseudo-arcs and a chainable quotient space ({prf:ref}`prop-chaining-across-pseudo-arc-fibres`);
4. the interpolation theorem, which finds a homeomorphism that preserves the fibres, has its graph in a given open set, and is prescribed over a closed set ({prf:ref}`thm-fibre-interpolation`);
5. the lifting of homeomorphisms between quotient spaces ({prf:ref}`thm-lifting-homeomorphisms-of-decompositions`), the uniqueness of the decomposition over a given chainable continuum ({prf:ref}`cor-decomposition-over-chainable-base`), and the product structure over zero-dimensional sets ({prf:ref}`cor-products-over-zero-dimensional-sets`);
6. the extension of homeomorphisms that preserve the fibres, with control of support and displacement, and a model of the decomposition in which the fibres over certain sets are identified with each other ({prf:ref}`thm-extending-fibre-preserving-homeomorphisms`, {prf:ref}`prop-pullback-model-of-a-decomposition`, and {prf:ref}`thm-extension-across-a-cut`);
7. the extension of homeomorphisms between proper subcontinua of the pseudo-arc, and the homeomorphisms with prescribed values at three points, two of which belong to the same composant ({prf:ref}`prop-extending-homeomorphisms-between-subcontinua` and {prf:ref}`thm-three-prescribed-points`).

Continua are compact connected metrizable spaces ({prf:ref}`def-continuum`), $I$ is the interval $[0,1]$, and the letter $d$ stands for any metric that defines the topology of the space in question. For maps $f$ and $g$ to a metric space, $\|f-g\|$ is the supremum of the distances $d(f(x),g(x))$. The set $\mathcal{C}(X)$ of subcontinua of a compact metrizable space $X$ has the topology of the Hausdorff metric. It is a compact space ({prf:ref}`thm-space-of-subcontinua`), and its topology does not depend on the metric of $X$ ({prf:ref}`thm-hausdorff-vietoris`). A homeomorphism $h\colon X\to X$ is supported in a set $A\subseteq X$ if $A$ contains the closure of $\{x\in X:h(x)\ne x\}$. The group $\mathrm{Homeo}(X)$ of homeomorphisms of a compact metrizable space $X$ onto itself has the topology of uniform convergence ({prf:ref}`def-homeomorphism-group`). A Hausdorff space that is a continuous image of a compact metrizable space is compact and metrizable, and the map is closed and a quotient map ({prf:ref}`thm-compact-metrizable` and {prf:ref}`thm-compact-to-hausdorff`).

(sec-whitney-levels)=
## Continuous decompositions and Whitney levels

:::{prf:definition} Continuous decomposition
:label: def-continuous-decomposition

Let $X$ be a nonempty compact metrizable space. A *continuous decomposition* of $X$ is a partition $\mathcal{D}$ of $X$ into nonempty closed sets such that the map from $X$ to the space $\mathcal{K}(X)$ of nonempty compact subsets of $X$ that sends each point to the member of $\mathcal{D}$ that contains it is continuous for the Hausdorff metric ({prf:ref}`def-hausdorff-metric`).
:::

:::{prf:lemma} Open maps and continuous decompositions
:label: lem-open-maps-and-continuous-decompositions

Let $X$ be a nonempty compact metrizable space.

1. Let $q\colon X\to B$ be a continuous surjective map to a Hausdorff space $B$. Then $q$ is open if and only if the map $b\mapsto q^{-1}(\{b\})$ from $B$ to $\mathcal{K}(X)$ is continuous. If this is so, the fibres of $q$ form a continuous decomposition of $X$.
2. Let $\mathcal{D}$ be a continuous decomposition of $X$. The quotient space $X/\mathcal{D}$ is compact and metrizable, and the quotient map $X\to X/\mathcal{D}$ is open.
:::

:::{prf:proof}
*Item (1).* The topology of $\mathcal{K}(X)$ is the Vietoris topology ({prf:ref}`thm-hausdorff-vietoris`). For a set $S\subseteq X$ we have

$$
\{b\in B:q^{-1}(\{b\})\subseteq S\}=B\setminus q(X\setminus S).
$$

If $S$ is open, this set is open, because $q$ is closed ({prf:ref}`thm-compact-to-hausdorff`). By {prf:ref}`prop-vietoris-maps`(5) the map $b\mapsto q^{-1}(\{b\})$ is continuous if and only if the set is closed for every closed $S$, that is, if and only if $q(U)$ is open for every open $U\subseteq X$. In this case the map $x\mapsto q^{-1}(\{q(x)\})$ is continuous as well.

*Item (2).* For $x\in X$ let $D(x)$ be the member of $\mathcal{D}$ that contains $x$. The map $D\colon X\to\mathcal{K}(X)$ is continuous, its image is $\mathcal{D}$, and its fibre over $K\in\mathcal{D}$ is $K$. By {prf:ref}`thm-compact-to-hausdorff` it is a quotient map onto the subspace $\mathcal{D}$ of $\mathcal{K}(X)$, and this subspace is compact and metrizable ({prf:ref}`thm-compact-metrizable`). By {prf:ref}`prop-quotient-maps` there is a homeomorphism of $X/\mathcal{D}$ onto it that turns the quotient map into $D$. The map that sends $K\in\mathcal{D}$ to the fibre $K$ of $D$ is an inclusion, hence continuous, so $D$ is open by (1).
:::

A continuous real function measures the size of the subcontinua.

:::{prf:definition} Whitney map
:label: def-whitney-map

Let $X$ be a continuum. A *Whitney map* on $\mathcal{C}(X)$ is a continuous function $w\colon\mathcal{C}(X)\to[0,\infty)$ with $w(\{x\})=0$ for all $x\in X$ such that $w(K)<w(L)$ for all $K,L\in\mathcal{C}(X)$ with $K\subseteq L$ and $K\ne L$. It is *normalised* if $w(X)=1$. The sets $w^{-1}(\{t\})$ for $0\le t\le w(X)$ are the *Whitney levels* of $w$.
:::

If $X$ has more than one point, then $w(X)>0$ for every Whitney map $w$ on $\mathcal{C}(X)$, and $w/w(X)$ is a normalised Whitney map with the same levels.

:::{prf:lemma} Existence of Whitney maps
:label: lem-whitney-map-exists

For every nondegenerate continuum $X$ there is a normalised Whitney map on $\mathcal{C}(X)$.
:::

:::{prf:proof}
Choose a dense sequence $(a_i)_{i\ge1}$ in $X$, and for $K\in\mathcal{C}(X)$ let

$$
v(K)=\sum_{i=1}^\infty2^{-i}\Bigl(\max_{x\in K}d(a_i,x)-\min_{x\in K}d(a_i,x)\Bigr).
$$

The functions $x\mapsto d(a_i,x)$ are $1$-Lipschitz, so their maximum and their minimum over $K$ change by at most $d_H(K,L)$ if $K$ is replaced by $L$. Hence every term is continuous in $K$. It is at most $2^{-i}\operatorname{diam}X$, so the series converges uniformly, and $v$ is continuous ({prf:ref}`thm-uniform-limits`). Clearly $v(\{x\})=0$, and no term becomes smaller if $K$ is enlarged. Let $K\subseteq L$ be subcontinua, and let $y\in L\setminus K$. Let $r=d(y,K)>0$, and choose $i$ with $d(a_i,y)<r/2$. The minimum of $d(a_i,\cdot)$ over $L$ is less than $r/2$, and its minimum over $K$ is greater than $r/2$. So the term with index $i$ is larger for $L$ than for $K$, and $v(K)<v(L)$. Thus $v$ is a Whitney map, and $w=v/v(X)$ is a normalised one.
:::

:::{prf:proposition} Whitney levels of hereditarily indecomposable continua
:label: prop-whitney-levels

Let $X$ be a nondegenerate hereditarily indecomposable continuum and $w$ a normalised Whitney map on $\mathcal{C}(X)$.

1. For every $x\in X$ and $t\in I$ there is exactly one subcontinuum $D_t(x)$ of $X$ with $x\in D_t(x)$ and $w(D_t(x))=t$. Every subcontinuum of $X$ that contains $x$ is one of the sets $D_t(x)$. We have $D_0(x)=\{x\}$, $D_1(x)=X$, and $D_s(x)\subseteq D_t(x)$ if $s\le t$.
2. For every $t\in I$ the sets $D_t(x)$ with $x\in X$ form a partition of $X$.
3. The map $(t,x)\mapsto D_t(x)$ from $I\times X$ to $\mathcal{C}(X)$ is continuous. In particular, for every $\varepsilon>0$ there is $s>0$ such that $\operatorname{diam}D_t(x)<\varepsilon$ for all $x\in X$ and $t\in[0,s]$.
:::

:::{prf:proof}
*Item (1).* Let $\mathcal{C}_x$ be the set of subcontinua of $X$ that contain $x$. It is closed in $\mathcal{C}(X)$, because $x\in K$ means that $d(x,K)=0$, and $d(x,K)$ is a continuous function of $K$ ({prf:ref}`prop-hausdorff-metric-maps`(2)). So $\mathcal{C}_x$ is compact ({prf:ref}`thm-space-of-subcontinua`). Of two elements of $\mathcal{C}_x$ one contains the other ({prf:ref}`prop-hereditarily-indecomposable`(1)). Hence $w$ is injective on $\mathcal{C}_x$, and $K\subseteq L$ if and only if $w(K)\le w(L)$, for $K,L\in\mathcal{C}_x$. It remains to prove that $w(\mathcal{C}_x)=I$. The set $w(\mathcal{C}_x)$ is closed and contains $0=w(\{x\})$ and $1=w(X)$. If it is not equal to $I$, there are $K,L\in\mathcal{C}_x$ with $w(K)<w(L)$ such that no value of $w$ on $\mathcal{C}_x$ lies strictly between $w(K)$ and $w(L)$. Then $K\subseteq L$ and $K\ne L$. Choose $y\in L\setminus K$. {prf:ref}`cor-growing-subcontinua`, applied in the continuum $L$ to $K$ and the open set $L\setminus\{y\}$, gives a subcontinuum $L'$ with $K\subseteq L'\subseteq L\setminus\{y\}$ and $L'\ne K$. So $w(K)<w(L')<w(L)$, a contradiction.

*Item (2).* If $y\in D_t(x)$, then $D_t(x)$ is a subcontinuum that contains $y$ and has the value $t$, so $D_t(x)=D_t(y)$. Hence two of the sets that have a common point are equal.

*Item (3).* Let $(t_n,x_n)$ converge to $(t,x)$, and suppose that $D_{t_n}(x_n)$ does not converge to $D_t(x)$. As $\mathcal{C}(X)$ is compact, a subsequence of $D_{t_n}(x_n)$ converges to some $K\ne D_t(x)$. Then $w(K)=t$, and $d(x,K)=0$ because $d(x_n,D_{t_n}(x_n))=0$ for all $n$ ({prf:ref}`prop-hausdorff-metric-maps`(2)). So $x\in K$ and $K=D_t(x)$, a contradiction. The diameter is a continuous function on $\mathcal{C}(X)$. So $(t,x)\mapsto\operatorname{diam}D_t(x)$ is uniformly continuous on $I\times X$ ({prf:ref}`thm-heine-cantor`), and it vanishes for $t=0$. This proves the last claim.
:::

:::{prf:theorem} Decomposition of the pseudo-arc into subcontinua of the same size
:label: thm-whitney-level-decomposition

Let $P$ be a pseudo-arc, $w$ a normalised Whitney map on $\mathcal{C}(P)$, and $0<t<1$. The subcontinua $K$ of $P$ with $w(K)=t$ are pseudo-arcs, and they form a continuous decomposition of $P$. Let $P_t$ be the quotient space of $P$ by this partition and $q_t\colon P\to P_t$ the quotient map. Then $P_t$ is a pseudo-arc, and $q_t$ is continuous and open.

Every proper nondegenerate subcontinuum $K$ of $P$ is a fibre of $q_t$ for $t=w(K)$.
:::

:::{prf:proof}
By {prf:ref}`prop-whitney-levels` the subcontinua with the value $t$ are the sets $D_t(x)$ with $x\in P$, they form a partition of $P$, and $x\mapsto D_t(x)$ is continuous. So they form a continuous decomposition. {prf:ref}`lem-open-maps-and-continuous-decompositions`(2) shows that $P_t$ is compact and metrizable and that $q_t$ is open. Since $w$ has the value $0$ at the points and the value $1$ only at $P$, every $D_t(x)$ has more than one point and is not equal to $P$. So it is a pseudo-arc by {prf:ref}`thm-pseudo-arc-subcontinua`(1), and $P_t$ has more than one point. The fibres of $q_t$ are connected, so $P_t$ is a pseudo-arc by {prf:ref}`thm-pseudo-arc-subcontinua`(2). A proper nondegenerate subcontinuum $K$ satisfies $0<w(K)<1$, and it is the fibre $D_t(x)$ for $t=w(K)$ and $x\in K$.
:::

(sec-terminal-subcontinua)=
## Terminal subcontinua

:::{prf:definition} Terminal subcontinuum
:label: def-terminal-subcontinuum

Let $X$ be a compact metrizable space. A subcontinuum $K$ of $X$ is *terminal* in $X$ if every subcontinuum of $X$ that meets both $K$ and $X\setminus K$ contains $K$. In other words, if a subcontinuum $L$ of $X$ meets $K$, then $L\subseteq K$ or $K\subseteq L$.
:::

A terminal subcontinuum of $X$ is also terminal in every closed subspace of $X$ that contains it.

:::{prf:lemma} Hereditarily indecomposable continua
:label: lem-terminal-in-hereditarily-indecomposable

A continuum $X$ is hereditarily indecomposable if and only if all its subcontinua are terminal in $X$.
:::

:::{prf:proof}
By the definition all subcontinua of $X$ are terminal if and only if of any two subcontinua that have a common point one contains the other. This is equivalent to hereditary indecomposability by {prf:ref}`prop-hereditarily-indecomposable`(1).
:::

:::{prf:lemma} Maps with terminal fibres
:label: lem-maps-with-terminal-fibres

Let $X$ be a compact metrizable space and $q\colon X\to B$ a continuous surjective map to a Hausdorff space $B$ whose fibres are terminal subcontinua of $X$.

1. If $L$ is a subcontinuum of $X$ and $q(L)$ has more than one point, then $L=q^{-1}(q(L))$.
2. If $B$ is a hereditarily indecomposable continuum and all fibres of $q$ are hereditarily indecomposable, then $X$ is a hereditarily indecomposable continuum.
:::

:::{prf:proof}
*Item (1).* Let $b\in q(L)$. Then $L$ meets $q^{-1}(\{b\})$ and is not contained in it. So $q^{-1}(\{b\})\subseteq L$, because this fibre is terminal.

*Item (2).* The space $X$ is a continuum, because $q$ is a quotient map with connected fibres onto a connected space ({prf:ref}`prop-connected-fibres`). Let $K$ and $L$ be subcontinua of $X$ with a common point $x$, and let $X_b$ be the fibre of $q$ that contains $x$. By {prf:ref}`prop-hereditarily-indecomposable`(1) we have to prove that one of the two contains the other. If $K$ and $L$ are both contained in $X_b$, this holds because $X_b$ is hereditarily indecomposable. If exactly one of them is contained in $X_b$, the other one contains $X_b$. If neither is contained in $X_b$, then $q(K)$ and $q(L)$ are subcontinua of $B$ with more than one point and with the common point $b$. One of them contains the other, and by (1) the same is true of $K=q^{-1}(q(K))$ and $L=q^{-1}(q(L))$.
:::

:::{prf:proposition} Fibres in chainable continua
:label: prop-fibres-terminal-in-chainable-continua

Let $X$ be a chainable continuum and $q\colon X\to B$ a continuous open surjective map to a Hausdorff space $B$ with connected fibres. Then every fibre of $q$ is a terminal subcontinuum of $X$.
:::

:::{prf:proof}
Write $X_b=q^{-1}(\{b\})$ for $b\in B$. Suppose that a subcontinuum $L$ of $X$ meets $X_b$ and $X\setminus X_b$ and does not contain $X_b$. Then $q(L)$ is a continuum with more than one point. The set $V=q(L)\cap q(X\setminus L)$ contains $b$, and it is open in $q(L)$ because $q$ is open. No point of a connected Hausdorff space with more than one point is isolated, so the nonempty open subset $V$ of $q(L)$ is infinite. Choose three different points $b_1,b_2,b_3\in V$ and points $x_i\in X_{b_i}\setminus L$ for $i=1,2,3$. Let $\varepsilon>0$ be smaller than the distance of $x_i$ from $L$ and from $X_{b_j}$ for all $i\ne j$. As $X$ is chainable and has more than one point, there is an $\varepsilon$-map $f\colon X\to I$ ({prf:ref}`prop-chainable-epsilon-maps`). Change the numbering so that $f(x_1)\le f(x_2)\le f(x_3)$. The set $S=X_{b_1}\cup L\cup X_{b_3}$ is connected, because $L$ meets $X_{b_1}$ and $X_{b_3}$. So $f(S)$ is an interval that contains $f(x_1)$ and $f(x_3)$, and there is $y\in S$ with $f(y)=f(x_2)$. Hence $d(y,x_2)<\varepsilon$, which contradicts the choice of $\varepsilon$.
:::

Chainability cannot be left out. If $P$ is a pseudo-arc, the projection of $P\times P$ to the first factor is open, and its fibres are pseudo-arcs. The continuum $P\times\{x\}$ meets all of them and contains none.

(sec-terminal-model)=
## A decomposition over every chainable continuum

:::{prf:proposition} A chainable continuum over a chainable base
:label: prop-terminal-pseudo-arc-model

Let $B$ be a chainable continuum. There are a chainable continuum $T$ and a continuous open surjective map $\rho\colon T\to B$ whose fibres are terminal pseudo-arcs in $T$. If $B$ is a pseudo-arc, then $T$ is a pseudo-arc.
:::

:::{prf:proof}
If $B$ is a point, let $T$ be a pseudo-arc ({prf:ref}`thm-hereditarily-indecomposable-exists`). Now let $B$ be nondegenerate.

*Construction.* For $n\in\mathbb{N}$ let $Q_n=B\times I$, with the metric in which the distance of $(b,x)$ and $(c,y)$ is the maximum of $d(b,c)$ and $|x-y|$. We construct continuous surjective maps $\beta_n\colon Q_{n+1}\to Q_n$ of the form

$$
\beta_n(b,x)=(b,f_{n,b}(x)).
$$

Suppose that $\beta_i$ is defined for $i<n$, and for $i\le n$ let $\beta_{i,n}=\beta_i\circ\dots\circ\beta_{n-1}\colon Q_n\to Q_i$, where $\beta_{n,n}$ is the identity. These maps are uniformly continuous, so there is $r_n\in(0,2^{-n}]$ such that

$$
d(b,c)<r_n\quad\text{implies}\quad d(\beta_{i,n}(b,y),\beta_{i,n}(c,y))<2^{-n}\quad\text{for all }y\in I\text{ and }i\le n .
$$

Let $v_n\colon B\to I$ be a surjective $r_n$-map ({prf:ref}`prop-chainable-epsilon-maps`). By {prf:ref}`prop-epsilon-maps`(1) there is $\eta_n\in(0,\frac12)$ such that $|v_n(b)-v_n(c)|\le2\eta_n$ implies $d(b,c)<r_n$. Let $g_n\colon\mathbb{R}\to I$ be the function with period $\eta_n/2$ that increases linearly from $0$ to $1$ on $[0,\eta_n/4]$ and decreases linearly from $1$ to $0$ on $[\eta_n/4,\eta_n/2]$. It maps every interval of length $\eta_n$ onto $I$. Put

$$
u_n(b,x)=(1-\eta_n)v_n(b)+\eta_nw_n(x),\qquad f_{n,b}(x)=g_n(u_n(b,x)),
$$

where $w_n\colon I\to I$ is a continuous surjective map that we choose now. For $i\le n$, $b\in B$, and $y\in I$ let

$$
\psi_{i,b}(y)=f_{i,b}\circ\dots\circ f_{n-1,b}\bigl(g_n((1-\eta_n)v_n(b)+\eta_ny)\bigr).
$$

This is a continuous function of $(b,y)$ for each of the finitely many $i\le n$. So there is $\theta_n>0$ such that $|\psi_{i,b}(s)-\psi_{i,b}(t)|\le2^{-n}$ for all $i\le n$, $b\in B$, and $s,t\in I$ with $|s-t|\le\theta_n$. Let $w_n$ be a $\theta_n$-crooked continuous surjective map ({prf:ref}`cor-crooked-maps-exist`). Then

$$
f_{i,b}\circ\dots\circ f_{n,b}=\psi_{i,b}\circ w_n\quad\text{is }2^{-n}\text{-crooked for all }i\le n\text{ and }b\in B
$$

by {prf:ref}`prop-crooked-maps`(2). The map $f_{n,b}$ is surjective, because $u_n(\{b\}\times I)$ is an interval of length $\eta_n$. So $\beta_n$ is surjective.

Let $T=\varprojlim(Q_n,\beta_n)$, with the projections $\pi_n\colon T\to Q_n$. The spaces $Q_n$ are continua, so $T$ is a continuum, and all $\pi_n$ are surjective ({prf:ref}`prop-inverse-limit-sequence`). The maps $\beta_n$ preserve the first coordinate. So the first coordinate of $\pi_n(x)$ is the same for all $n$, and we call it $\rho(x)$. This defines a continuous map $\rho\colon T\to B$.

*The map $\rho$ is open and surjective.* The sets $\pi_n^{-1}(U)$ with $n\in\mathbb{N}$ and $U\subseteq Q_n$ open form a base of $T$ ({prf:ref}`prop-inverse-limit-sequence`(2)). Since $\pi_n$ is surjective, $\rho(\pi_n^{-1}(U))$ is the projection of $U$ to $B$, which is open, and it is $B$ if $U=Q_n$.

*The fibres are pseudo-arcs.* The fibre of $\rho$ over $b$ is homeomorphic to the limit of the inverse sequence $(I,f_{n,b})_{n\in\mathbb{N}}$, whose bonding maps are surjective. It has more than one point and is chainable by {prf:ref}`thm-chainable-inverse-limit`(1). By the crookedness of the composites and {prf:ref}`thm-crooked-inverse-limit` it is hereditarily indecomposable. So it is a pseudo-arc.

*The continuum $T$ is chainable.* The formula

$$
d(x,x')=\sup_{i\in\mathbb{N}}\min\{2^{-i},d(\pi_i(x),\pi_i(x'))\}
$$

defines a metric for the topology of $T$. We show that the fibres of $u_n\circ\pi_{n+1}\colon T\to I$ have diameter at most $2^{-n}$. Let $u_n(\pi_{n+1}(x))=u_n(\pi_{n+1}(x'))=s$, and let $b=\rho(x)$ and $c=\rho(x')$. Then $\pi_n(x)=(b,g_n(s))$ and $\pi_n(x')=(c,g_n(s))$. From the definition of $u_n$ we get $(1-\eta_n)|v_n(b)-v_n(c)|\le\eta_n$, so $|v_n(b)-v_n(c)|\le2\eta_n$ and $d(b,c)<r_n$. By the choice of $r_n$ the points $\pi_i(x)=\beta_{i,n}(b,g_n(s))$ and $\pi_i(x')=\beta_{i,n}(c,g_n(s))$ have distance less than $2^{-n}$ for $i\le n$. Hence $d(x,x')\le2^{-n}$. The map $u_n\circ\pi_{n+1}$ is surjective, because $v_n$, $w_n$, and $\pi_{n+1}$ are. By {prf:ref}`prop-chainable-epsilon-maps` the continuum $T$ is chainable.

By {prf:ref}`prop-fibres-terminal-in-chainable-continua` the fibres of $\rho$ are terminal in $T$. If $B$ is a pseudo-arc, $T$ is hereditarily indecomposable by {prf:ref}`lem-maps-with-terminal-fibres`(2), so it is a pseudo-arc.
:::

(sec-chaining-across-fibres)=
## Chaining across pseudo-arc fibres

Conversely, a space with a continuous decomposition into terminal pseudo-arcs and a chainable quotient space is chainable. The proof joins chains that cover the parts of the space over the links of a chain in the quotient space, and it separates the parts by the following lemma.

:::{prf:lemma} Separation of closed sets by clopen sets
:label: lem-separating-closed-sets-by-clopen-sets

Let $K$ be a compact Hausdorff space and $E,F\subseteq K$ closed sets such that no connected component of $K$ meets both $E$ and $F$. There is a clopen set $D\subseteq K$ with $E\subseteq D$ and $D\cap F=\emptyset$.
:::

:::{prf:proof}
The component of a point $e\in E$ is contained in the open set $K\setminus F$, so {prf:ref}`cor-clopen-neighbourhoods-components` gives a clopen set $D_e$ with $e\in D_e\subseteq K\setminus F$. Finitely many of the sets $D_e$ cover the compact set $E$. Let $D$ be their union.
:::

:::{prf:proposition} Chaining across pseudo-arc fibres
:label: prop-chaining-across-pseudo-arc-fibres

Let $X$ be a compact metrizable space, $B$ a chainable continuum, and $q\colon X\to B$ a continuous open surjective map whose fibres are terminal pseudo-arcs in $X$. Then $X$ is a chainable continuum. If $B$ is hereditarily indecomposable, $X$ is a pseudo-arc.

In particular, if a hereditarily indecomposable continuum $X$ has a continuous open surjective map to a chainable continuum whose fibres are pseudo-arcs, then $X$ is a pseudo-arc.
:::

:::{prf:proof}
The space $X$ is a continuum by {prf:ref}`prop-connected-fibres`. Write $X_b=q^{-1}(\{b\})$ for $b\in B$, and fix $\varepsilon>0$. In this proof a *list* is a finite sequence $(L_1,\dots,L_n)$ of open subsets of $X$, which may be empty, of diameter less than $\varepsilon$ such that $L_i\cap L_j=\emptyset$ if $|i-j|\ge2$. If there is a list with union $X$ for every $\varepsilon$, then $X$ is chainable, by {prf:ref}`lem-chain-from-cover` and {prf:ref}`thm-lebesgue-number`.

*Step 1: lists around one fibre.* Let $b\in B$ and $x\in X_b$. As $X_b$ is a pseudo-arc, $x$ is an end point of $X_b$ ({prf:ref}`thm-hereditarily-indecomposable-end-points`(1)), so there is a surjective $\varepsilon$-map $X_b\to I$ with the value $0$ at $x$. By {prf:ref}`thm-tietze-extension` it has a continuous extension $a_x\colon X\to I$. We claim that there are an integer $n_x\ge1$ and an open neighbourhood $O_x$ of $b$ such that the sets

$$
A_{x,k}=\Bigl\{y\in q^{-1}(O_x):\frac{k-1}{n_x}-\frac1{4n_x}<a_x(y)<\frac k{n_x}+\frac1{4n_x}\Bigr\}\qquad(1\le k\le n_x)
$$

have diameter less than $\varepsilon$. Otherwise there are for every $n\ge1$ points $y_n,y'_n\in X$ with $d(q(y_n),b)<\frac1n$, $d(q(y'_n),b)<\frac1n$, $|a_x(y_n)-a_x(y'_n)|<\frac2n$, and $d(y_n,y'_n)>\varepsilon-\frac1n$. Limits $y$ and $y'$ of convergent subsequences belong to $X_b$ and satisfy $a_x(y)=a_x(y')$ and $d(y,y')\ge\varepsilon$. This contradicts the choice of $a_x$ on $X_b$.

So $(A_{x,1},\dots,A_{x,n_x})$ is a list with union $q^{-1}(O_x)$. Consider the open sets

$$
S_x=\Bigl\{y\in X:a_x(y)<\frac3{4n_x}\Bigr\},\qquad E_x=\Bigl\{y\in X:a_x(y)>1-\frac3{4n_x}\Bigr\}.
$$

Then $x\in S_x$, and $E_x$ meets $X_b$. The set $S_x\cap q^{-1}(O_x)$ is contained in the first link $A_{x,1}$ and disjoint from all other links, and $E_x\cap q^{-1}(O_x)$ is contained in the last link $A_{x,n_x}$ and disjoint from all other links.

*Step 2: a chain in the base.* Let $b\in B$. The compact set $X_b$ is covered by the sets $S_x$ with $x\in N_b$ for some finite set $N_b\subseteq X_b$. Since $q$ is closed and open, $b$ has an open neighbourhood $O_b$ such that

$$
\overline{O_b}\subseteq O_x\cap q(E_x)\ \text{ for all }x\in N_b,\qquad q^{-1}(\overline{O_b})\subseteq\bigcup_{x\in N_b}S_x .
$$

By {prf:ref}`thm-lebesgue-number` there is $\delta_b>0$ such that every nonempty subset of $q^{-1}(O_b)$ of diameter less than $\delta_b$ is contained in $S_x$ for some $x\in N_b$. Finitely many of the sets $O_b$ cover $B$. Let $\delta>0$ be the smallest of the corresponding numbers $\delta_b$.

Every $c\in B$ belongs to one of these finitely many sets, $O_b$ say. For each $x\in N_b$ the set $E_x$ meets $X_c$, so there is an open set $G\subseteq E_x$ of diameter less than $\delta$ that meets $X_c$. For the finitely many $x\in N_b$ the sets $q(G)$ are open and contain $c$. Hence $c$ has an open neighbourhood in $O_b$ that is contained in all of them. As $B$ is chainable, there is a chain $(U_1,\dots,U_m)$ with union $B$ each of whose links is contained in such a neighbourhood. Let $V_i=q^{-1}(U_i)$. So for every $i\le m$ there are a finite set $N_i\subseteq X$ and for every $x\in N_i$ an open set $G_{i,x}$ with the following properties.

- (a) For $x\in N_i$ the sets $A_{x,k}\cap V_i$ with $1\le k\le n_x$ form a list with union $V_i$. The set $S_x\cap V_i$ is disjoint from $A_{x,k}$ for $k>1$, and $E_x\cap V_i$ is contained in $A_{x,n_x}$ and disjoint from $A_{x,k}$ for $k<n_x$.
- (b) Every subset of $V_i$ of diameter less than $\delta$ is contained in $S_x$ for some $x\in N_i$.
- (c) For $x\in N_i$ the set $G_{i,x}$ is contained in $E_x$, has diameter less than $\delta$, and meets $X_b$ for every $b\in U_i$.

*Step 3: joining the lists.* For $0\le i\le m$ let $W_i=V_1\cup\dots\cup V_i$, and let $V_{m+1}=\emptyset$. If $j\ge i+2$, then $W_i\cap V_j=\emptyset$. We construct for $i=1,\dots,m$ a list $(L_1,\dots,L_l)$ with union $W_i$ and an open set $A_i\subseteq V_i$ such that

- (d) $A_i$ has diameter less than $\delta$ and meets $X_b$ for every $b\in U_i$, and $A_i\cap V_{i+1}$ is contained in $L_l$ and disjoint from $L_k$ for $k<l$.

For $i=m$ this is the list that we need. For $i=1$ choose any $x\in N_1$, and take the list $(A_{x,k}\cap V_1)_{1\le k\le n_x}$ and the set $A_1=G_{1,x}\cap V_1$.

Suppose that $i<m$ and that the list $(L_1,\dots,L_l)$ and $A_i$ are constructed. Consider the sets

$$
E=W_i\setminus V_{i+1},\quad F=X\setminus W_i,\quad U=A_i\cup(W_i\setminus\overline{V_{i+1}}),\quad K=X\setminus U .
$$

The set $E$ is the complement of $V_{i+1}\cup\dots\cup V_m$, so it is closed. The set $F$ is closed and disjoint from $E$, the set $U$ is open, and $K$ is closed. Since $A_i\subseteq V_i\subseteq W_i$, we have $U\subseteq W_i$ and hence $F\subseteq K$.

We claim that no component of $K$ meets both $E$ and $F$. Suppose that $C$ is such a component, and let $e\in C\cap E$. Since $e\in W_i$ and $e\notin U$, we have $e\in\overline{V_{i+1}}$. The open set $W_{i-1}$ is disjoint from $V_{i+1}$ and hence from its closure. So $e\in W_i\setminus W_{i-1}\subseteq V_i$. Let $b=q(e)\in U_i$. The continuum $C$ meets $X_b$ in $e$, and it is not contained in $X_b$, because $X_b\subseteq V_i$ is disjoint from $F$. As $X_b$ is terminal, $X_b\subseteq C\subseteq K$. But $X_b$ meets $A_i$, and $A_i\subseteq U$ is disjoint from $K$. This is a contradiction.

By {prf:ref}`lem-separating-closed-sets-by-clopen-sets` there is a clopen subset $D$ of $K$ with $E\cap K\subseteq D$ and $D\cap F=\emptyset$. The closed sets $E\cup D$ and $K\setminus D$ are disjoint. By {prf:ref}`thm-urysohn-lemma` there is a continuous function $u\colon X\to I$ that is $0$ on $E\cup D$ and $1$ on $K\setminus D$, and $F\subseteq K\setminus D$. The sets

$$
M=\{y\in X:u(y)<\tfrac23\},\qquad N=\{y\in X:u(y)>\tfrac13\}
$$

are open and cover $X$. We have $M\subseteq X\setminus F=W_i$ and $N\subseteq X\setminus E$. Moreover $M\cap N$ is disjoint from $E\cup K$. So it is contained in $U\subseteq W_i$ and in $X\setminus E$, and

$$
M\cap N\subseteq U\cap(W_i\setminus E)=U\cap W_i\cap V_{i+1}=A_i\cap V_{i+1}.
$$

By (d) and (b) there is $x\in N_{i+1}$ with $A_i\cap V_{i+1}\subseteq S_x$. We claim that

$$
(L_1\cap M,\dots,L_l\cap M,\ A_{x,1}\cap V_{i+1}\cap N,\dots,A_{x,n_x}\cap V_{i+1}\cap N)
$$

is a list with union $W_{i+1}$, and that it satisfies (d) for $i+1$ with the set $A_{i+1}=G_{i+1,x}\cap V_{i+1}$.

The union is $(W_i\cap M)\cup(V_{i+1}\cap N)$. A point $y\in W_{i+1}$ that is not in $M$ belongs to $N$, hence not to $E$, and so to $V_{i+1}$. A point of $M$ belongs to $W_i$. So the union is $W_{i+1}$. To see that the sequence is a list, it is enough to compare a set of the first part with one of the second part. By the inclusion for $M\cap N$ we have

$$
L_k\cap M\cap A_{x,j}\cap V_{i+1}\cap N\subseteq L_k\cap A_i\cap V_{i+1}\cap A_{x,j}.
$$

This is empty if $k<l$ by (d), and it is empty if $j>1$, because $A_i\cap V_{i+1}\subseteq S_x$ is disjoint from $A_{x,j}$ by (a). So only the last set of the first part can meet a set of the second part, and only the first one. Finally, $A_{i+1}$ has the first two properties of (d) by (c). The set $A_{i+1}\cap V_{i+2}$ is disjoint from $W_i$. So it does not meet the first part, and it is contained in $F\subseteq N$. By (a) it is contained in $A_{x,n_x}\cap V_{i+1}\cap N$ and disjoint from $A_{x,k}$ for $k<n_x$. This completes the construction, and $X$ is chainable.

If $B$ is hereditarily indecomposable, $X$ is hereditarily indecomposable by {prf:ref}`lem-maps-with-terminal-fibres`(2), so it is a pseudo-arc. Finally, let $X$ be a hereditarily indecomposable continuum and $q$ a map to a chainable continuum as in the last claim. Its fibres are terminal by {prf:ref}`lem-terminal-in-hereditarily-indecomposable`. So $X$ is chainable, and it has more than one point.
:::

:::{prf:corollary} Chainable components
:label: cor-chainable-components-and-terminal-fibres

Let $X$ be a nonempty compact metrizable space and $p\colon X\to Z$ a continuous open surjective map to a Hausdorff space $Z$ whose fibres are pseudo-arcs. The following conditions are equivalent.

- (a) All connected components of $X$ are chainable.
- (b) All connected components of $Z$ are chainable, and the fibres of $p$ are terminal in $X$.
:::

:::{prf:proof}
The map $p$ is a quotient map with connected fibres. By {prf:ref}`prop-components-quotient-maps` the components of $X$ are the sets $p^{-1}(C)$, where $C$ is a component of $Z$. They are continua. For each $C$ the restriction $p^{-1}(C)\to C$ of $p$ is continuous, open, and surjective ({prf:ref}`prop-open-closed-maps`(3)), and its fibres are fibres of $p$. A subcontinuum of $X$ that meets such a fibre is contained in $p^{-1}(C)$. So the fibre is terminal in $X$ if and only if it is terminal in $p^{-1}(C)$. Hence it is enough to compare $p^{-1}(C)$ and $C$. If $p^{-1}(C)$ is chainable, then $C$ is chainable by {prf:ref}`thm-chainable-permanence`(2), and the fibres are terminal by {prf:ref}`prop-fibres-terminal-in-chainable-continua`. The converse is {prf:ref}`prop-chaining-across-pseudo-arc-fibres`.
:::

(sec-light-maps-to-the-interval)=
## Light maps to the interval

:::{prf:definition} Light map
:label: def-light-map

A continuous map $f\colon X\to Y$ of topological spaces is *light* if $f^{-1}(\{y\})$ is totally disconnected for every $y\in Y$.
:::

If $X$ is compact and metrizable and $Y$ is a $T_1$ space, a continuous map $f\colon X\to Y$ is light if and only if it is constant on no nondegenerate subcontinuum of $X$, because the components of its fibres are continua.

:::{prf:lemma} Light maps with small fibres
:label: lem-light-maps-with-small-fibres

Let $B$ be a nonempty compact metric space all of whose connected components are chainable, and let $\varepsilon>0$.

1. There is a light $\varepsilon$-map $B\to I$. For every $\varepsilon$-map $f\colon B\to I$ and every $r>0$ there is a light $\varepsilon$-map $g\colon B\to I$ with $\|f-g\|<r$, where $\|f-g\|=\sup_{x\in B}|f(x)-g(x)|$.
2. Let $B$ be a nondegenerate continuum, $b_0\in B$, and $0<c<1$. There is a light surjective $\varepsilon$-map $\lambda\colon B\to I$ with $\lambda(b_0)=c$.
3. Let $B$ be a nondegenerate continuum and $b_0\in B$. There is a light continuous surjective map $\lambda\colon B\to I$ with $\lambda(b_0)=0$. If $b_0$ is an end point of $B$, in particular if $B$ is a pseudo-arc, there is a light surjective $\varepsilon$-map $\lambda\colon B\to I$ with $\lambda(b_0)=0$.
:::

:::{prf:proof}
*There is an $\varepsilon$-map $B\to I$.* Let $C$ be a component of $B$. It is a chainable continuum, so there is an $\frac\varepsilon2$-map $C\to I$ ({prf:ref}`prop-chainable-epsilon-maps`; if $C$ is a point, take a constant map). Extend it to a continuous map $a_C\colon B\to I$ ({prf:ref}`thm-tietze-extension`). The compact set of all $(x,y)\in B\times B$ with $a_C(x)=a_C(y)$ and $d(x,y)\ge\varepsilon/2$ does not meet $C\times C$. So there is an open set $V$ with $C\subseteq V$ such that it does not meet $V\times V$, and by {prf:ref}`cor-clopen-neighbourhoods-components` there is a clopen set $D_C$ with $C\subseteq D_C\subseteq V$. Finitely many of these clopen sets, $D_{C_1},\dots,D_{C_m}$ say, cover $B$. Choose disjoint closed intervals $J_1,\dots,J_m\subseteq I$ with more than one point, and let $\ell_i\colon I\to J_i$ be the increasing affine bijection. On $D_{C_i}\setminus(D_{C_1}\cup\dots\cup D_{C_{i-1}})$ let $f=\ell_i\circ a_{C_i}$. This defines a continuous map $f\colon B\to I$ whose fibres have diameter at most $\varepsilon/2$.

*Item (1).* The space $C(B,I)$ of continuous maps is a complete metric space with the distance $\|f-g\|$ ({prf:ref}`thm-function-space-complete`). For $n\ge1$ let $\mathcal{G}_n$ be the set of all $f\in C(B,I)$ that are constant on no subcontinuum of $B$ of diameter at least $\frac1n$.

The set $\mathcal{G}_n$ is open. To see this, let $f_k\to f$, and let $f_k$ be constant on the subcontinuum $K_k$ with $\operatorname{diam}K_k\ge\frac1n$. By {prf:ref}`thm-space-of-subcontinua` we may suppose that $K_k$ converges to a subcontinuum $K$. Then $\operatorname{diam}K\ge\frac1n$, and any two points of $K$ are limits of points $x_k,y_k\in K_k$. Since $f_k(x_k)=f_k(y_k)$, the map $f$ is constant on $K$, and $f\notin\mathcal{G}_n$.

The set $\mathcal{G}_n$ is dense. Let $f\in C(B,I)$ and $r>0$. Choose $\delta\in(0,\frac1n]$ such that $d(x,y)<\delta$ implies $|f(x)-f(y)|<\frac r4$, a $\delta$-map $\theta\colon B\to I$, and by {prf:ref}`prop-epsilon-maps`(1) a number $\sigma>0$ such that $|\theta(x)-\theta(y)|<\sigma$ implies $d(x,y)<\delta$. Choose $0=s_0<s_1<\dots<s_N=1$ with $s_j-s_{j-1}<\frac\sigma2$. For every $j$ for which there is a point $x_j\in B$ with $|\theta(x_j)-s_j|<\frac\sigma2$ choose such a point, and let $y_j=f(x_j)$. For the other $j$ let $y_j=0$. Choose $g(s_0),g(s_1),\dots,g(s_N)\in I$ one after the other such that $|g(s_j)-y_j|<\frac r4$ and $g(s_j)\ne g(s_{j-1})$, and extend $g$ to $I$ so that it is affine on every interval $[s_{j-1},s_j]$. If $x\in B$ and $\theta(x)\in[s_{j-1},s_j]$, then $x_{j-1}$ and $x_j$ are defined, $|\theta(x)-\theta(x_{j-1})|<\sigma$, and $|\theta(x)-\theta(x_j)|<\sigma$. So $g(s_{j-1})$ and $g(s_j)$ differ from $f(x)$ by less than $\frac r2$, and so does $g(\theta(x))$. Hence $\|g\circ\theta-f\|<r$. If $g\circ\theta$ is constant on a subcontinuum $K$, then $\theta(K)$ is a connected subset of a fibre of $g$, which is finite. So $\theta$ is constant on $K$, and $\operatorname{diam}K<\delta\le\frac1n$. Thus $g\circ\theta\in\mathcal{G}_n$.

By {prf:ref}`thm-baire-category` the intersection of the sets $\mathcal{G}_n$ is dense in $C(B,I)$, and its elements are light. The $\varepsilon$-maps form an open subset of $C(B,I)$ ({prf:ref}`prop-epsilon-maps`), which is not empty by the first part. This proves (1).

*Item (2).* Let $f\colon B\to I$ be a surjective $\varepsilon$-map. We first arrange that $f(b_0)$ is an inner point of the interval $f(B)$. Suppose that it is not. Replacing $f$ by $1-f$ if necessary, we have $f(b_0)=0$. By {prf:ref}`prop-epsilon-maps`(1) there is $s\in(0,\frac12)$ such that $|f(x)-f(y)|\le2s$ implies $d(x,y)<\varepsilon$. Let $f_1=|f-s|$. If $f_1(x)=f_1(y)$, then $f(x)=f(y)$ or $f(x)+f(y)=2s$, and so $|f(x)-f(y)|\le2s$ and $d(x,y)<\varepsilon$. As the fibres are compact, $f_1$ is an $\varepsilon$-map. Its image is $[0,1-s]$, and $f_1(b_0)=s$ is an inner point of it. We use $f_1$ in the place of $f$.

Now choose $x,y\in B$ with $f(x)<f(b_0)<f(y)$. By (1) there is a light $\varepsilon$-map $g\colon B\to I$ so close to $f$ that $g(x)<g(b_0)<g(y)$. Its image is an interval $J$ of which $g(b_0)$ is an inner point. Let $\kappa\colon J\to I$ be an increasing homeomorphism with $\kappa(g(b_0))=c$. Then $\lambda=\kappa\circ g$ has the required properties.

*Item (3).* If $g\colon B\to I$ is light and not constant, the map $g_1=|g-g(b_0)|$ is not constant, and $g_1(b_0)=0$. It is light: if it is constant on a subcontinuum $K$, then $g(K)$ is a connected set with at most two points, so $g$ is constant on $K$. The image of $g_1$ is an interval $[0,\beta]$ with $\beta>0$, and $\lambda=g_1/\beta$ is light and surjective with $\lambda(b_0)=0$. This proves the first claim, with any light surjective map $g$ from (2). If $b_0$ is an end point of $B$, there is a surjective $\varepsilon$-map $f\colon B\to I$ with $f(b_0)=0$. By (1) we can choose $g$ as close to $f$ as we like. Since $f=|f-f(b_0)|$, we have $\|g_1-f\|\le2\|g-f\|$. So $g_1$ is an $\varepsilon$-map if $g$ is close enough to $f$ ({prf:ref}`prop-epsilon-maps`), and then $\lambda$ is an $\varepsilon$-map. Every point of a pseudo-arc is an end point of it by {prf:ref}`thm-hereditarily-indecomposable-end-points`(1).
:::

:::{prf:lemma} Pullbacks along light maps
:label: lem-pullback-along-light-maps

Let $B$, $Z$, and $W$ be compact metrizable spaces, $\pi\colon Z\to W$ a continuous open surjective map whose fibres are terminal subcontinua of $Z$, and $\lambda\colon B\to W$ a light continuous map. Let

$$
A=\{(b,z)\in B\times Z:\lambda(b)=\pi(z)\},\qquad q\colon A\to B,\quad q(b,z)=b .
$$

Then $A$ is compact and metrizable, $q$ is continuous, open, and surjective, and for every $b\in B$ the fibre $q^{-1}(\{b\})=\{b\}\times\pi^{-1}(\{\lambda(b)\})$ is a terminal subcontinuum of $A$ homeomorphic to $\pi^{-1}(\{\lambda(b)\})$.
:::

:::{prf:proof}
The set $A$ is closed in $B\times Z$, so it is compact. The form of the fibres is clear, and $q$ is surjective because $\pi$ is. For open sets $O\subseteq B$ and $V\subseteq Z$ we have

$$
q(A\cap(O\times V))=O\cap\lambda^{-1}(\pi(V)),
$$

and this is open because $\pi$ is open. So $q$ is open.

Let $L$ be a subcontinuum of $A$ that contains a point $(b,z)$ and a point $(b',z')$ with $b'\ne b$, and let $\zeta\in\pi^{-1}(\{\lambda(b)\})$. We have to prove that $(b,\zeta)\in L$. For every integer $n$ with $\frac1n<d(b,b')$ let $H_n=\{(y,x)\in L:d(y,b)\le\frac1n\}$. This is a closed subset of $L$, and it is not equal to $L$. Let $K_n$ be the component of $H_n$ that contains $(b,z)$. By {prf:ref}`thm-boundary-bumping` it contains a point $(y,x)$ of the frontier of $H_n$ in $L$, and for such a point $d(y,b)=\frac1n$. So the continuum $q(K_n)$ contains $b$ and a point $y\ne b$. As $\lambda$ is light, it is not constant on $q(K_n)$. Let $L_n\subseteq Z$ be the projection of $K_n$. It is a subcontinuum of $Z$ that meets $\pi^{-1}(\{\lambda(b)\})$ in $z$, and $\pi(L_n)=\lambda(q(K_n))$ has more than one point. Since $\pi^{-1}(\{\lambda(b)\})$ is terminal, it is contained in $L_n$. So there is $b_n\in B$ with $(b_n,\zeta)\in K_n\subseteq L$, and $d(b_n,b)\le\frac1n$. As $L$ is closed, $(b,\zeta)\in L$.
:::

(sec-fibre-interpolation)=
## The interpolation theorem

Let $p\colon X\to Z$ and $q\colon Y\to Z$ be continuous open surjective maps with pseudo-arc fibres. A homeomorphism $h\colon X\to Y$ with $q\circ h=p$ consists of homeomorphisms between the fibres over the same points of $Z$. The theorem of this part constructs such an $h$ from homeomorphisms between single fibres that are not related to each other. The first lemma is used to pass from one approximation to another along a small set of fibres.

:::{prf:lemma} Small cuts of indecomposable fibres
:label: lem-small-cuts-of-indecomposable-fibres

Let $X$ be a compact metric space and $p\colon X\to Z$ a continuous open surjective map to a Hausdorff space $Z$ whose fibres are nondegenerate indecomposable continua, and let $\beta>0$. There is $\delta>0$ with the following property. Let $z\in Z$, let $X_z=p^{-1}(\{z\})$, and let $A$ and $A'$ be disjoint closed subsets of $X_z$ such that $X_z\setminus(A\cup A')$ has diameter less than $\delta$. Then one of the sets $A$ and $A'$ is *$\beta$-dense* in $X_z$, that is, every point of $X_z$ has distance less than $\beta$ from some point of this set.
:::

:::{prf:proof}
Suppose that there is no such $\delta$. For every $j\ge1$ there are $z_j\in Z$ and disjoint closed subsets $A_j$ and $A'_j$ of $X_j=X_{z_j}$ such that $X_j\setminus(A_j\cup A'_j)$ has diameter less than $\frac1j$ and neither $A_j$ nor $A'_j$ is $\beta$-dense in $X_j$. Let $K_j$ be the closure of $X_j\setminus(A_j\cup A'_j)$. It is not empty, because otherwise the connected space $X_j$ would be equal to $A_j$ or to $A'_j$. Put $E_j=A_j\cup K_j$ and $E'_j=A'_j\cup K_j$. These are compact sets with union $X_j$.

Every component of $E_j$ meets $K_j$. This is clear if $E_j=X_j$. Otherwise the component meets the frontier of $E_j$ in $X_j$ by {prf:ref}`thm-boundary-bumping`. A point of $E_j\setminus K_j$ lies in the set $X_j\setminus(K_j\cup A'_j)$, which is open in $X_j$ and contained in $A_j$. So it does not belong to the frontier of $E_j$, and this frontier is contained in $K_j$. The same is true of $E'_j$.

The space of nonempty compact subsets of $X$ is compact ({prf:ref}`thm-hausdorff-metric-compact`), and so is $Z$. So we may suppose that $z_j$, $K_j$, $E_j$, and $E'_j$ converge, to $z$, $K$, $E$, and $E'$ say. The set $K$ has diameter $0$, so $K=\{x_0\}$ for a point $x_0$. By {prf:ref}`lem-open-maps-and-continuous-decompositions`(1) the fibres $X_j$ converge to $X_z$, and so $E\cup E'=X_z$ ({prf:ref}`prop-hausdorff-metric-maps`(3)).

The set $E$ is connected. Suppose that $E$ is the union of two disjoint nonempty closed sets, and let $V$ and $V'$ be disjoint open subsets of $X$ that contain them. We may suppose that $x_0\in V$. For large $j$ we have $E_j\subseteq V\cup V'$, $E_j\cap V'\ne\emptyset$, and $K_j\subseteq V$. A component of $E_j$ that meets $V'$ is contained in $V'$, because it is connected. This contradicts the fact that it meets $K_j$. So $E$ is a continuum, and in the same way $E'$ is one. As $X_z$ is indecomposable, one of them is equal to $X_z$. By symmetry we may suppose that $E=X_z$.

Since $A_j$ is not $\beta$-dense in $X_j$, there is $x_j\in X_j$ whose distance from every point of $A_j$ is at least $\beta$. Passing to a subsequence, let $x_j$ converge to $x\in X_z$. The nondegenerate continuum $X_z$ has no isolated points, so there is $y\in X_z$ with $d(x,y)<\frac\beta2$ and $y\ne x_0$. As $y\in E$, there are $y_j\in E_j$ that converge to $y$. For large $j$ we have $y_j\notin K_j$, hence $y_j\in A_j$, and $d(x_j,y_j)<\beta$. This is a contradiction.
:::

The next lemma contains the main step. It replaces the given open set by a smaller one in which every point of $X$ has few partners in $Y$.

:::{prf:lemma} Refinement of a relation between the fibres
:label: lem-refinement-of-a-relation-between-fibres

Let $X$, $Y$, and $Z$ be nonempty compact metric spaces such that all connected components of $Z$ are chainable, and let $p\colon X\to Z$ and $q\colon Y\to Z$ be continuous open surjective maps whose fibres $X_z=p^{-1}(\{z\})$ and $Y_z=q^{-1}(\{z\})$ are terminal pseudo-arcs in $X$ and $Y$. Let $R$ be an open subset of

$$
T=\{(x,y)\in X\times Y:p(x)=q(y)\}
$$

such that for every $z\in Z$ there is a homeomorphism $X_z\to Y_z$ whose graph is contained in $R$. For every $\varepsilon>0$ there is an open subset $S$ of $T$ with closure $\overline{S}\subseteq R$ such that for every $z\in Z$ there is a homeomorphism $X_z\to Y_z$ whose graph is contained in $S$, and such that $\{y\in Y:(x,y)\in\overline{S}\}$ has diameter less than $\varepsilon$ for every $x\in X$.
:::

:::{prf:proof}
On $T$ we use the metric in which the distance of two pairs is the maximum of the distances of their coordinates. It is a compact space. The *margin* of a homeomorphism $g\colon X_z\to Y_z$ is the distance of its graph from $T\setminus R$. It is $\infty$ if $R=T$, and it is positive if the graph is contained in $R$. By {prf:ref}`lem-open-maps-and-continuous-decompositions`(1) the sets $X_z$ and $Y_z$ depend continuously on $z$ in the Hausdorff metric.

*Step 1: nearby fibres.* Let $z\in Z$, let $g\colon X_z\to Y_z$ be a homeomorphism, and let $\kappa>0$. As $X_s$ and $Y_s$ depend continuously on $s$, {prf:ref}`prop-homeomorphic-nearness`(1) gives a neighbourhood $V$ of $z$ such that for every $s\in V$ there are homeomorphisms $i_s\colon X_z\to X_s$ and $j_s\colon Y_z\to Y_s$ that move every point by less than $\kappa$. Let $g_s=j_s\circ g\circ i_s^{-1}\colon X_s\to Y_s$. For $x\in X_s$ and $x'=i_s^{-1}(x)$ we have $d(x,x')<\kappa$ and $d(g_s(x),g(x'))<\kappa$. So every point of the graph of $g_s$ has distance less than $\kappa$ from a point of the graph of $g$.

*Step 2: a common margin.* There is $\rho>0$ such that for every $z\in Z$ there is a homeomorphism $X_z\to Y_z$ of margin greater than $3\rho$. If $R=T$, every $\rho>0$ has this property. Otherwise choose for every $z$ a homeomorphism of positive margin $m_z$. By Step 1 there are homeomorphisms of margin at least $m_z/2$ over a neighbourhood of $z$. Finitely many of these neighbourhoods cover $Z$, and we can take for $\rho$ the minimum of the corresponding numbers $m_z/7$.

*Step 3: a fine function on $Y$.* The diameter of $Y_z$ is a positive continuous function of $z$, so it has a minimum $\mu>0$. By {prf:ref}`cor-chainable-components-and-terminal-fibres` the components of $Y$ are chainable. By {prf:ref}`lem-light-maps-with-small-fibres`(1) and {prf:ref}`prop-epsilon-maps`(1) there are a continuous map $v\colon Y\to I$ and $\gamma>0$ such that

$$
|v(y)-v(y')|<\gamma\quad\text{implies}\quad d(y,y')<\min\{\rho,\varepsilon,\mu\}.
$$

So $v$ is not constant on any $Y_z$, and $v(Y_z)$ is an interval of positive length. The length is continuous in $z$ ({prf:ref}`prop-hausdorff-metric-maps`(5)). Let $\nu>0$ be its minimum, and fix $\alpha>0$ with $25\alpha<\min\{\gamma,\nu\}$.

*Step 4: local approximations.* We say that a continuous function $a\colon X\to I$ is *valid* at $z\in Z$ if there is a homeomorphism $g\colon X_z\to Y_z$ of margin greater than $2\rho$ with $|a(x)-v(g(x))|<\alpha$ for all $x\in X_z$. We claim that every $z\in Z$ has a neighbourhood at all points of which one and the same function is valid. Let $g\colon X_z\to Y_z$ have margin greater than $3\rho$, and let $a\colon X\to I$ be a continuous extension of $v\circ g$ ({prf:ref}`thm-tietze-extension`). Choose $\kappa\in(0,\rho)$ such that $|a(x)-a(x')|<\frac\alpha2$ if $d(x,x')<\kappa$ and $|v(y)-v(y')|<\frac\alpha2$ if $d(y,y')<\kappa$. Let $V$ and $g_s$ be as in Step 1. The margin of $g_s$ is greater than $3\rho-\kappa>2\rho$. For $s\in V$, $x\in X_s$, and $x'=i_s^{-1}(x)$ we have $a(x')=v(g(x'))$, and so

$$
|a(x)-v(g_s(x))|\le|a(x)-a(x')|+|v(g(x'))-v(g_s(x))|<\alpha .
$$

Hence $a$ is valid at every $s\in V$.

*Step 5: an interval as parameter space.* By Step 4 there are an open cover $V_1,\dots,V_m$ of $Z$ and functions $a_1,\dots,a_m$ such that $a_i$ is valid at all points of $V_i$. Let $\zeta>0$ be a number such that every subset of $Z$ of diameter less than $\zeta$ is contained in some $V_i$ ({prf:ref}`thm-lebesgue-number`), and let $\lambda\colon Z\to I$ be a light $\zeta$-map ({prf:ref}`lem-light-maps-with-small-fibres`(1)). The sets $I\setminus\lambda(Z\setminus V_i)=\{t\in I:\lambda^{-1}(\{t\})\subseteq V_i\}$ are open in $I$ and cover $I$. By {prf:ref}`thm-lebesgue-number` there are $0=r_0<r_1<\dots<r_n=1$ and $\eta>0$ with $2\eta<r_l-r_{l-1}$ for $1\le l\le n$ such that for every $l$ the interval $I\cap[r_{l-1}-\eta,r_l+\eta]$ is contained in one of these open sets. So for every $l$ one of the functions $a_i$, which we call $c_l$, is valid at all $z\in Z$ with $r_{l-1}-\eta\le\lambda(z)\le r_l+\eta$. Let $\tau=\lambda\circ p\colon X\to I$, and for $1\le l<n$ let $M_l=\tau^{-1}([r_l-\eta,r_l+\eta])$. The sets $M_l$ are pairwise disjoint, and $c_l$ and $c_{l+1}$ are valid at all points of $p(M_l)$. Choose $\beta>0$ such that $d(x,x')<\beta$ implies $|c_l(x)-c_l(x')|<\alpha$ for all $l$.

*Step 6: passing from one function to the next.* Let $1\le l<n$. We construct a continuous function $w_l\colon M_l\to I$ with $w_l=0$ on $\tau^{-1}(\{r_l-\eta\})$ and $w_l=1$ on $\tau^{-1}(\{r_l+\eta\})$ such that

- (a) $|c_l(x)-c_{l+1}(x)|<3\alpha$ for all $x\in M_l$ with $0<w_l(x)<1$, and
- (b) for every $z\in p(M_l)$ one of the sets $\{x\in X_z:w_l(x)=0\}$ and $\{x\in X_z:w_l(x)=1\}$ is $\beta$-dense in $X_z$.

Let $r=r_l$, and let $\delta>0$ be given by {prf:ref}`lem-small-cuts-of-indecomposable-fibres` for $p$ and $\beta$. Let $z\in\lambda^{-1}(\{r\})$. On $X_z$ each of the functions $c_l$ and $c_{l+1}$ differs by less than $\alpha$ from the composite of $v$ with a homeomorphism $X_z\to Y_z$. So the minima of $c_l$ and $c_{l+1}$ on $X_z$ differ by less than $2\alpha$, and so do their maxima. At a point where $c_l$ has its minimum on $X_z$ we have $c_l-c_{l+1}<2\alpha$, and at a point where $c_l$ has its maximum we have $c_l-c_{l+1}>-2\alpha$. As $X_z$ is connected, there is $x_z\in X_z$ with $|c_l(x_z)-c_{l+1}(x_z)|<2\alpha$. Choose an open neighbourhood $G_z$ of $x_z$ in $X$ of diameter less than $\delta$ with $G_z\subseteq\tau^{-1}((r-\eta,r+\eta))$ and $|c_l-c_{l+1}|<3\alpha$ on $G_z$. The set $p(G_z)$ is open and contains $z$.

The compact space $\lambda^{-1}(\{r\})$ is totally disconnected, hence zero-dimensional ({prf:ref}`thm-locally-compact-totally-disconnected`). By {prf:ref}`thm-clopen-partitions` it is the union of finitely many pairwise disjoint closed sets $Q_1,\dots,Q_k$ such that $Q_i\subseteq p(G_{z_i})$ for some $z_i$; here $k=0$ if it is empty. Choose pairwise disjoint open sets $O_1,\dots,O_k$ in $Z$ with $Q_i\subseteq O_i\subseteq p(G_{z_i})$, and let

$$
G=\bigcup_{i=1}^k\bigl(G_{z_i}\cap p^{-1}(O_i)\bigr).
$$

This is an open subset of $X$ contained in $\tau^{-1}((r-\eta,r+\eta))$, and $|c_l-c_{l+1}|<3\alpha$ on $G$. For every $z\in Z$ the set $G\cap X_z$ is contained in one of the sets $G_{z_i}$ or empty, so its diameter is less than $\delta$. If $\lambda(z)=r$, then $z$ belongs to some $Q_i$, and $G\cap X_z$ is not empty.

No component of the compact space $M_l\setminus G$ meets both $\tau^{-1}(\{r-\eta\})$ and $\tau^{-1}(\{r+\eta\})$. Otherwise let $C$ be such a component. The interval $\tau(C)$ contains $r$, so $C$ meets $X_z$ for some $z$ with $\lambda(z)=r$, and $C$ is not contained in $X_z$. As $X_z$ is terminal in $X$, it is contained in $C$. This contradicts $G\cap X_z\ne\emptyset$. By {prf:ref}`lem-separating-closed-sets-by-clopen-sets` the space $M_l\setminus G$ is the union of two disjoint closed sets $A$ and $A'$ with $\tau^{-1}(\{r-\eta\})\subseteq A$ and $\tau^{-1}(\{r+\eta\})\subseteq A'$. Let $w_l\colon M_l\to I$ be a continuous function with the value $0$ on $A$ and the value $1$ on $A'$ ({prf:ref}`thm-urysohn-lemma`). If $0<w_l(x)<1$, then $x\in G$, which proves (a). For $z\in p(M_l)$ the sets $A\cap X_z$ and $A'\cap X_z$ are disjoint and closed, and $X_z\setminus(A\cup A')=G\cap X_z$ has diameter less than $\delta$. So one of them is $\beta$-dense in $X_z$, which proves (b).

*Step 7: a global approximation.* Let $f\colon X\to I$ be equal to $(1-w_l)c_l+w_lc_{l+1}$ on $M_l$ for $1\le l<n$, and equal to $c_l$ at the points $x\in X$ with $r_{l-1}\le\tau(x)\le r_l$ that belong to none of the sets $M_1,\dots,M_{n-1}$. By the values of the functions $w_l$ at the ends of $M_l$, the map $f$ is continuous on finitely many closed sets that cover $X$, hence on $X$ ({prf:ref}`prop-pasting`). We claim that for every $z\in Z$

- (c) for every $x\in X_z$ there is $y\in Y_z$ with $|f(x)-v(y)|<4\alpha$ such that the distance of $(x,y)$ from $T\setminus R$ is greater than $2\rho$, and
- (d) for every $y\in Y_z$ there is $x\in X_z$ with $|v(y)-f(x)|<2\alpha$.

To prove (c), note that there is $l$ such that $c_l$ is valid at $z$ and $|f(x)-c_l(x)|<3\alpha$. This is clear if $f(x)$ is $c_l(x)$ or $c_{l+1}(x)$, and it follows from (a) if $0<w_l(x)<1$. Let $g\colon X_z\to Y_z$ be a homeomorphism of margin greater than $2\rho$ with $|c_l-v\circ g|<\alpha$ on $X_z$, and take $y=g(x)$. To prove (d), suppose first that $z\in p(M_l)$ and that the set $\{w_l=0\}\cap X_z$ is $\beta$-dense in $X_z$. Let $g$ be a homeomorphism for $c_l$ as before, and let $x'=g^{-1}(y)$. There is $x\in X_z$ with $w_l(x)=0$ and $d(x,x')<\beta$, and

$$
|v(y)-f(x)|\le|v(g(x'))-c_l(x')|+|c_l(x')-c_l(x)|<2\alpha .
$$

If the set $\{w_l=1\}\cap X_z$ is $\beta$-dense, use $c_{l+1}$ in the place of $c_l$. If $z$ belongs to none of the sets $p(M_l)$, then $f=c_l$ on $X_z$ for some $l$ for which $c_l$ is valid at $z$, and we can take $x=g^{-1}(y)$.

*Step 8: the set $S$.* Let $S=\{(x,y)\in T:|f(x)-v(y)|<8\alpha\}$. It is open in $T$, and $|f(x)-v(y)|\le8\alpha$ for all $(x,y)\in\overline{S}$.

Let $(x,y)\in\overline{S}$, and let $y'$ be the point given by (c) for $x$. Then $|v(y)-v(y')|<12\alpha<\gamma$, so $d(y,y')<\rho$. As $(x,y')$ has distance greater than $2\rho$ from $T\setminus R$, we get $(x,y)\in R$. So $\overline{S}\subseteq R$. If $(x,y)$ and $(x,y'')$ belong to $\overline{S}$, then $|v(y)-v(y'')|\le16\alpha<\gamma$, so $d(y,y'')<\varepsilon$. As $\{y\in Y:(x,y)\in\overline{S}\}$ is compact, its diameter is less than $\varepsilon$.

Let $z\in Z$. The sets $f(X_z)$ and $v(Y_z)$ are intervals. By (c) and (d) their left end points differ by at most $4\alpha$, and so do their right end points. The length of $v(Y_z)$ is at least $\nu>8\alpha$, so $f(X_z)$ has more than one point. Let $\ell\colon f(X_z)\to v(Y_z)$ be the increasing affine bijection. Then $|\ell(s)-s|\le4\alpha$ for all $s\in f(X_z)$, because this is true of the end points. The maps $\ell\circ f\colon X_z\to v(Y_z)$ and $v\colon Y_z\to v(Y_z)$ are continuous and surjective. By {prf:ref}`prop-marked-interval-approximation`(1), applied after an affine bijection from $v(Y_z)$ to $I$, there is a homeomorphism $h\colon X_z\to Y_z$ with $|v(h(x))-\ell(f(x))|<\alpha$ for all $x\in X_z$. Hence $|f(x)-v(h(x))|<5\alpha$ for all $x\in X_z$, and the graph of $h$ is contained in $S$.
:::

:::{prf:theorem} Interpolation between homeomorphisms of the fibres
:label: thm-fibre-interpolation

Let $X$, $Y$, and $Z$ be nonempty compact metrizable spaces such that all connected components of $Z$ are chainable, and let $p\colon X\to Z$ and $q\colon Y\to Z$ be continuous open surjective maps whose fibres $X_z=p^{-1}(\{z\})$ and $Y_z=q^{-1}(\{z\})$ are terminal pseudo-arcs in $X$ and $Y$. Let $R$ be an open subset of

$$
\{(x,y)\in X\times Y:p(x)=q(y)\}
$$

such that for every $z\in Z$ there is a homeomorphism $X_z\to Y_z$ whose graph is contained in $R$. Let $F\subseteq Z$ be a closed set and $k\colon p^{-1}(F)\to q^{-1}(F)$ a homeomorphism with $q\circ k=p$ on $p^{-1}(F)$ whose graph is contained in $R$.

Then there is a homeomorphism $h\colon X\to Y$ with $q\circ h=p$ and $h=k$ on $p^{-1}(F)$ whose graph is contained in $R$.
:::

:::{prf:proof}
Choose metrics on the three spaces, and let $T=\{(x,y)\in X\times Y:p(x)=q(y)\}$. This is a compact space.

*The case $F=\emptyset$.* Let $R_0=R$. By {prf:ref}`lem-refinement-of-a-relation-between-fibres` there are open subsets $R_1,R_2,\dots$ of $T$ such that for every $n\ge1$ we have $\overline{R_n}\subseteq R_{n-1}$, for every $z\in Z$ the graph of some homeomorphism $X_z\to Y_z$ is contained in $R_n$, and

- if $n$ is odd, $\{y\in Y:(x,y)\in\overline{R_n}\}$ has diameter less than $2^{-n}$ for every $x\in X$;
- if $n$ is even, $\{x\in X:(x,y)\in\overline{R_n}\}$ has diameter less than $2^{-n}$ for every $y\in Y$.

For even $n$ we apply the lemma with the roles of $X$ and $Y$ interchanged, to the inverse relation. Let $\Gamma$ be the intersection of the sets $\overline{R_n}$ with $n\ge1$. It is compact and contained in $R$. For $x\in X$ the sets $\{y\in Y:(x,y)\in\overline{R_n}\}$ are compact and decreasing, and they are not empty, because $\overline{R_n}$ contains the graph of a homeomorphism that is defined at $x$. So their intersection is not empty ({prf:ref}`prop-compact-intersections`), and its diameter is $0$. Hence there is exactly one $y\in Y$ with $(x,y)\in\Gamma$. In the same way there is for every $y\in Y$ exactly one $x\in X$ with $(x,y)\in\Gamma$. So $\Gamma$ is the graph of a bijection $h\colon X\to Y$. The projections $\Gamma\to X$ and $\Gamma\to Y$ are continuous bijections of compact Hausdorff spaces, hence homeomorphisms ({prf:ref}`thm-compact-to-hausdorff`). So $h$ is a homeomorphism, and $q\circ h=p$ because $\Gamma\subseteq T$.

*The general case.* Let $F\ne\emptyset$. By the first case there is a homeomorphism $h_0\colon X\to Y$ with $q\circ h_0=p$ whose graph is contained in $R$. The graphs of $h_0$ and $k$ are compact. So $T$ has an open subset $R'$ that contains both of them and satisfies $\overline{R'}\subseteq R$. For $n\ge1$ let $U_n$ be the set of all $(x,y)\in T$ such that

$$
p(x)\notin F,\qquad\text{or}\qquad d(y,k(x))<2^{-n}\ \text{ and }\ d(x,k^{-1}(y))<2^{-n}.
$$

This is an open subset of $T$, because $p^{-1}(F)$ is closed and $k$ and $k^{-1}$ are continuous. We construct homeomorphisms $h_n\colon X\to Y$ for $n\ge1$ with $q\circ h_n=p$ and graph in $R'\cap U_n$ such that for all $n\ge1$, $x\in X$, and $y\in Y$

$$
d(h_{n+1}(x),h_n(x))<2^{-n},\qquad d(h_{n+1}^{-1}(y),h_n^{-1}(y))<2^{-n}.
$$ (eq-fibre-interpolation-steps)

The open set $R'\cap U_1$ contains the graph of the restriction of $k$ to $X_z$ if $z\in F$, and that of the restriction of $h_0$ to $X_z$ if $z\notin F$. So the first case gives $h_1$. Suppose that $h_n$ is constructed, and let $R''$ be the set of all

$$
(x,y)\in R'\cap U_{n+1}\quad\text{with}\quad d(y,h_n(x))<2^{-n}\ \text{ and }\ d(x,h_n^{-1}(y))<2^{-n}.
$$

It is open in $T$. If $z\notin F$, it contains the graph of the restriction of $h_n$ to $X_z$. We show that for $z\in F$ it contains the graph of the restriction of $k$ to $X_z$. Let $x\in X_z$ and $y=k(x)$. Clearly $(x,y)\in R'\cap U_{n+1}$. Since $(x,h_n(x))\in U_n$, we have $d(y,h_n(x))<2^{-n}$. Let $x'=h_n^{-1}(y)$. Since $(x',y)=(x',h_n(x'))\in U_n$, we have $d(x',x)=d(x',k^{-1}(y))<2^{-n}$. So $(x,y)\in R''$. Hence the first case, applied to $R''$, gives $h_{n+1}$.

By {eq}`eq-fibre-interpolation-steps` the maps $h_n$ and $h_n^{-1}$ converge uniformly to continuous maps $h\colon X\to Y$ and $h'\colon Y\to X$ ({prf:ref}`thm-uniform-limits`). Passing to the limit in $h_n(h_n^{-1}(y))=y$ and $h_n^{-1}(h_n(x))=x$ we see that $h$ and $h'$ are inverse to each other. So $h$ is a homeomorphism. We have $q\circ h=p$, and the graph of $h$ is contained in $\overline{R'}\subseteq R$. If $x\in p^{-1}(F)$, then $d(h_n(x),k(x))<2^{-n}$ for all $n$, so $h(x)=k(x)$.
:::

By {prf:ref}`cor-chainable-components-and-terminal-fibres` the hypotheses on $Z$, $p$, and $q$ are satisfied if $p$ and $q$ are continuous open surjective maps with pseudo-arc fibres and all components of $X$ and of $Y$ are chainable. In particular this is so if $X$ and $Y$ are chainable continua.

(sec-lifting-homeomorphisms-of-decompositions)=
## Lifting homeomorphisms of the quotient spaces

:::{prf:theorem} Lifting homeomorphisms between quotient spaces
:label: thm-lifting-homeomorphisms-of-decompositions

For $i=1,2$ let $X_i$ be a nonempty compact metrizable space all of whose connected components are chainable, for instance a chainable continuum, and let $q_i\colon X_i\to B_i$ be a continuous open surjective map to a Hausdorff space $B_i$ whose fibres are pseudo-arcs. Let $u\colon B_1\to B_2$ be a homeomorphism.

1. There is a homeomorphism $h\colon X_1\to X_2$ with $q_2\circ h=u\circ q_1$.
2. Let $F\subseteq B_1$ be a closed set and $k\colon q_1^{-1}(F)\to q_2^{-1}(u(F))$ a homeomorphism with $q_2\circ k=u\circ q_1$ on $q_1^{-1}(F)$. Then $h$ can be chosen such that $h=k$ on $q_1^{-1}(F)$.

If $X_1$ and $X_2$ are pseudo-arcs, it is enough to suppose that the fibres of $q_1$ and $q_2$ are connected and have more than one point, in the place of the hypothesis that they are pseudo-arcs.
:::

:::{prf:proof}
Item (1) is the case $F=\emptyset$ of (2). To prove (2), let $Z=B_2$, $p=u\circ q_1$, and $q=q_2$. These maps are continuous, open, and surjective, and their fibres are pseudo-arcs. By {prf:ref}`cor-chainable-components-and-terminal-fibres` the components of $Z$ are chainable, and the fibres of $p$ and $q$ are terminal in $X_1$ and $X_2$. Let $R=\{(x,y)\in X_1\times X_2:p(x)=q(y)\}$. Since any two pseudo-arcs are homeomorphic ({prf:ref}`thm-pseudo-arc-unique`), for every $z\in Z$ there is a homeomorphism from the fibre of $p$ to the fibre of $q$, and its graph is contained in $R$. Now apply {prf:ref}`thm-fibre-interpolation` to the closed set $u(F)$ and the map $k$.

If $X_i$ is a pseudo-arc, its nondegenerate subcontinua are pseudo-arcs by {prf:ref}`thm-pseudo-arc-subcontinua`(1).
:::

:::{prf:corollary} Existence and uniqueness over a chainable continuum
:label: cor-decomposition-over-chainable-base

Let $B$ be a chainable continuum. There are a chainable continuum $T$ and a continuous open surjective map $\rho\colon T\to B$ whose fibres are pseudo-arcs. If $T'$ is a chainable continuum and $\rho'\colon T'\to B$ is another such map, there is a homeomorphism $h\colon T\to T'$ with $\rho'\circ h=\rho$. The continuum $T$ is a pseudo-arc if and only if $B$ is hereditarily indecomposable.
:::

:::{prf:proof}
The first claim is {prf:ref}`prop-terminal-pseudo-arc-model`, and the second one is {prf:ref}`thm-lifting-homeomorphisms-of-decompositions`(1) for the identity of $B$. If $T$ is a pseudo-arc, then $B$ is hereditarily indecomposable by {prf:ref}`prop-hereditarily-indecomposable`(2). Conversely, the fibres of $\rho$ are terminal ({prf:ref}`prop-fibres-terminal-in-chainable-continua`). So if $B$ is hereditarily indecomposable, then $T$ is so by {prf:ref}`lem-maps-with-terminal-fibres`(2), and $T$ is a pseudo-arc.
:::

:::{prf:corollary} Decompositions of the pseudo-arc are equivalent
:label: cor-equivalence-of-decompositions-of-the-pseudo-arc

Let $P$ be a pseudo-arc, and let $\mathcal{D}$ and $\mathcal{D}'$ be continuous decompositions of $P$ into proper nondegenerate subcontinua. Let $D\in\mathcal{D}$ and $D'\in\mathcal{D}'$, and let $g\colon D\to D'$ be a homeomorphism. There is a homeomorphism $h\colon P\to P$ with $h(x)=g(x)$ for all $x\in D$ that maps the members of $\mathcal{D}$ onto the members of $\mathcal{D}'$.
:::

:::{prf:proof}
By {prf:ref}`lem-open-maps-and-continuous-decompositions`(2) the quotient spaces $B_1=P/\mathcal{D}$ and $B_2=P/\mathcal{D}'$ are Hausdorff spaces, and the quotient maps $q_1$ and $q_2$ are open. Their fibres are connected and not equal to $P$. So $B_1$ and $B_2$ are pseudo-arcs ({prf:ref}`thm-pseudo-arc-subcontinua`(2)). As the pseudo-arc is unique and homogeneous, there is a homeomorphism $u\colon B_1\to B_2$ that maps the point $q_1(D)$ to the point $q_2(D')$. Apply {prf:ref}`thm-lifting-homeomorphisms-of-decompositions`(2) to $F=q_1(D)$ and $k=g$.
:::

For example, $\mathcal{D}$ and $\mathcal{D}'$ can be the decompositions of $P$ given by {prf:ref}`thm-whitney-level-decomposition` for two different values of $t$, or for two different Whitney maps.

:::{prf:corollary} Product structure over zero-dimensional sets
:label: cor-products-over-zero-dimensional-sets

Let $X$ be a nonempty compact metrizable space all of whose connected components are chainable, $q\colon X\to B$ a continuous open surjective map to a Hausdorff space $B$ whose fibres are pseudo-arcs, $F\subseteq B$ a nonempty closed zero-dimensional set, and $P$ a pseudo-arc.

1. There is a homeomorphism $e\colon F\times P\to q^{-1}(F)$ with $q(e(b,x))=b$ for all $b\in F$ and $x\in P$.
2. For every continuous map $\varphi\colon F\to\mathrm{Homeo}(P)$ the map $(b,x)\mapsto(b,\varphi(b)(x))$ is a homeomorphism of $F\times P$ onto itself. All homeomorphisms of $F\times P$ that map $\{b\}\times P$ onto itself for every $b\in F$ have this form.
:::

:::{prf:proof}
*Item (1).* The restriction $q^{-1}(F)\to F$ of $q$ and the projection $F\times P\to F$ are continuous, open, and surjective ({prf:ref}`prop-open-closed-maps`(3) and {prf:ref}`prop-product-sections`), and their fibres are pseudo-arcs. As $F$ is totally disconnected ({prf:ref}`thm-locally-compact-totally-disconnected`), these fibres are the components of $q^{-1}(F)$ and of $F\times P$ ({prf:ref}`prop-components-quotient-maps`). So {prf:ref}`thm-lifting-homeomorphisms-of-decompositions`(1) for the identity of $F$ gives $e$.

*Item (2).* Let $\varphi$ be continuous. Then $(b,x)\mapsto\varphi(b)(x)$ is continuous on $F\times P$, because

$$
d(\varphi(b)(x),\varphi(b')(x'))\le d(\varphi(b)(x),\varphi(b)(x'))+d(\varphi(b)(x'),\varphi(b')(x')),
$$

and the second term is at most the distance of $\varphi(b)$ and $\varphi(b')$ in $\mathrm{Homeo}(P)$. So the map in (2) is a continuous bijection of a compact space, hence a homeomorphism. Conversely, let $k$ be a homeomorphism of $F\times P$ onto itself that maps every set $\{b\}\times P$ onto itself. Then $k(b,x)=(b,\varphi(b)(x))$ with $\varphi(b)\in\mathrm{Homeo}(P)$, and $k^{-1}(b,x)=(b,\varphi(b)^{-1}(x))$. By the uniform continuity of $k$ and $k^{-1}$ ({prf:ref}`thm-heine-cantor`) the suprema of $d(\varphi(b)(x),\varphi(b')(x))$ and of $d(\varphi(b)^{-1}(x),\varphi(b')^{-1}(x))$ over $x\in P$ tend to $0$ if $b'$ tends to $b$. So $\varphi$ is continuous.
:::

(sec-fibre-preserving-homeomorphisms)=
## Homeomorphisms that preserve the fibres

:::{prf:theorem} Extending homeomorphisms that preserve the fibres
:label: thm-extending-fibre-preserving-homeomorphisms

Let $X$ be a nonempty compact metric space all of whose connected components are chainable, and let $q\colon X\to B$ be a continuous open surjective map to a Hausdorff space $B$ whose fibres are pseudo-arcs. Let $F\subseteq B$ be closed, let $U\subseteq B$ be open with $F\subseteq U$, and let $k\colon q^{-1}(F)\to q^{-1}(F)$ be a homeomorphism with $q\circ k=q$ on $q^{-1}(F)$. A homeomorphism $h\colon X\to X$ is called supported in $A\subseteq X$ if $A$ contains the closure of $\{x\in X:h(x)\ne x\}$.

1. There is a homeomorphism $h\colon X\to X$ with $q\circ h=q$ and $h=k$ on $q^{-1}(F)$ that is supported in $q^{-1}(U)$.
2. If $\varepsilon>0$ and $d(k(x),x)<\varepsilon$ for all $x\in q^{-1}(F)$, then $h$ can be chosen such that also $d(h(x),x)<\varepsilon$ for all $x\in X$.
:::

:::{prf:proof}
Choose an open set $V\subseteq B$ with $F\subseteq V$ and $\overline{V}\subseteq U$. The closed sets $F$ and $B\setminus V$ are disjoint. So there is a homeomorphism $k'$ of $q^{-1}(F\cup(B\setminus V))$ onto itself that is equal to $k$ on $q^{-1}(F)$ and to the identity on $q^{-1}(B\setminus V)$, and $q\circ k'=q$. Let $T=\{(x,y)\in X\times X:q(x)=q(y)\}$. In (1) let $R=T$, and in (2) let $R=\{(x,y)\in T:d(x,y)<\varepsilon\}$. In both cases $R$ is open in $T$, and it contains the graph of $k'$ and the graph of the identity of every fibre. By {prf:ref}`cor-chainable-components-and-terminal-fibres` the components of $B$ are chainable, and the fibres of $q$ are terminal in $X$. So {prf:ref}`thm-fibre-interpolation`, with $X=Y$ and $p=q$, gives a homeomorphism $h$ of $X$ with $q\circ h=q$ that extends $k'$ and has its graph in $R$. The set of points that $h$ moves is contained in $q^{-1}(V)$, and its closure is contained in $q^{-1}(\overline{V})\subseteq q^{-1}(U)$.
:::

In (2) the same number $\varepsilon$ bounds the displacement of $k$ and that of $h$, whatever the sets $F$ and $U$ are. If $k$ is the identity on $q^{-1}(F')$ for some clopen subset $F'$ of $F$, one can apply the theorem to $F\setminus F'$ and $U\setminus F'$. Then $h$ is the identity near $q^{-1}(F')$.

The next proposition describes an open map with pseudo-arc fibres by a light map to the interval and a fixed space over the interval. In this description all fibres over a fibre of the light map are identified with one pseudo-arc.

:::{prf:proposition} Pullback model of a decomposition
:label: prop-pullback-model-of-a-decomposition

1. Let $X$ be a nonempty compact metrizable space all of whose connected components are chainable, and let $q\colon X\to B$ be a continuous open surjective map to a Hausdorff space $B$ whose fibres are pseudo-arcs. Let $Z$ be a chainable continuum, $\pi\colon Z\to I$ a continuous open surjective map whose fibres are pseudo-arcs, and $\lambda\colon B\to I$ a light continuous map. Let

   $$
   A=\{(b,z)\in B\times Z:\lambda(b)=\pi(z)\}.
   $$

   There is a homeomorphism $\Theta\colon A\to X$ with $q(\Theta(b,z))=b$ for all $(b,z)\in A$. If $F\subseteq B$ is closed and $k\colon A\cap(F\times Z)\to q^{-1}(F)$ is a homeomorphism with $q(k(b,z))=b$ for all $(b,z)$, then $\Theta$ can be chosen such that it extends $k$.
2. Let $P$ be a pseudo-arc, $q\colon P\to B$ a continuous open surjective map to a Hausdorff space $B$ with more than one point whose fibres are connected and have more than one point, $b_0\in B$, and $0\le c<1$. There are a chainable continuum $Z$, a continuous open surjective map $\pi\colon Z\to I$ whose fibres are terminal pseudo-arcs in $Z$, a light continuous surjective map $\lambda\colon B\to I$ with $\lambda(b_0)=c$, and a homeomorphism $\Theta$ as in (1) with $X=P$.
:::

:::{prf:proof}
*Item (1).* Let $q_A\colon A\to B$ be the projection. The fibres of $\pi$ are terminal in $Z$ by {prf:ref}`prop-fibres-terminal-in-chainable-continua`. By {prf:ref}`lem-pullback-along-light-maps` the map $q_A$ is continuous, open, and surjective, and its fibres are terminal pseudo-arcs in $A$. By {prf:ref}`cor-chainable-components-and-terminal-fibres`, applied to $q$, the components of $B$ are chainable. By the same corollary, applied to $q_A$, the components of $A$ are chainable. So {prf:ref}`thm-lifting-homeomorphisms-of-decompositions`, applied to $q_A$, $q$, and the identity of $B$, gives $\Theta$.

*Item (2).* By {prf:ref}`thm-pseudo-arc-subcontinua` the space $B$ and the fibres of $q$ are pseudo-arcs. {prf:ref}`prop-terminal-pseudo-arc-model` for the base $I$ gives $Z$ and $\pi$, and {prf:ref}`lem-light-maps-with-small-fibres` gives $\lambda$, by its part (2) if $c>0$ and by its part (3) if $c=0$. Now apply (1).
:::

:::{prf:theorem} Extension across a cut
:label: thm-extension-across-a-cut

Let $X$ be a nonempty compact metric space all of whose connected components are chainable, $q\colon X\to B$ a continuous open surjective map to a Hausdorff space $B$ whose fibres are pseudo-arcs, $Z$ a metric space that is a chainable continuum, $\pi\colon Z\to I$ a continuous open surjective map whose fibres are pseudo-arcs, $\lambda\colon B\to I$ a light continuous map, and

$$
\Theta\colon\{(b,z)\in B\times Z:\lambda(b)=\pi(z)\}\to X
$$

a homeomorphism with $q(\Theta(b,z))=b$. Let $c\in I$, let $B_c=\lambda^{-1}(\{c\})$ and $Z_c=\pi^{-1}(\{c\})$, and let $\varphi\colon B_c\to\mathrm{Homeo}(Z_c)$ be a continuous map. A homeomorphism $h\colon X\to X$ is called supported in $A\subseteq X$ if $A$ contains the closure of $\{x\in X:h(x)\ne x\}$.

1. For every open set $U\subseteq B$ with $B_c\subseteq U$ there is a homeomorphism $h\colon X\to X$ with $q\circ h=q$ that is supported in $q^{-1}(U)$ and satisfies

   $$
   h(\Theta(b,z))=\Theta(b,\varphi(b)(z))\qquad\text{for all }b\in B_c\text{ and }z\in Z_c .
   $$
2. For every $\varepsilon>0$ there is $\delta>0$, which depends only on $\varepsilon$, on $\Theta$, and on the metrics of $X$ and $Z$, with the following property. If $d(\varphi(b)(z),z)<\delta$ for all $b\in B_c$ and $z\in Z_c$, then $h$ in (1) can be chosen such that $d(h(x),x)<\varepsilon$ for all $x\in X$.
3. Let $C$ be a clopen subset of $B_c$ and $V\subseteq B$ an open set with $C\subseteq V$, and suppose that $\varphi(b)$ is the identity for all $b\in B_c\setminus C$. Then $h$ in (1) and in (2) can be chosen such that it is supported in $q^{-1}(U\cap V)$.
:::

:::{prf:proof}
The set $B_c$ is closed in $B$, and $\Theta$ maps $B_c\times Z_c$ onto $q^{-1}(B_c)$. The map

$$
k\colon q^{-1}(B_c)\to q^{-1}(B_c),\qquad k(\Theta(b,z))=\Theta(b,\varphi(b)(z)),
$$

is a bijection with $q\circ k=q$. It is continuous, because $(b,z)\mapsto\varphi(b)(z)$ is continuous on $B_c\times Z_c$. So it is a homeomorphism ({prf:ref}`thm-compact-to-hausdorff`), and (1) follows from {prf:ref}`thm-extending-fibre-preserving-homeomorphisms`(1) with $F=B_c$.

By {prf:ref}`thm-heine-cantor` there is $\delta>0$ such that $d(\Theta(b,z),\Theta(b,z'))<\varepsilon$ for all $b\in B$ and $z,z'\in\pi^{-1}(\{\lambda(b)\})$ with $d(z,z')<\delta$. If all $\varphi(b)$ move every point by less than $\delta$, then $d(k(x),x)<\varepsilon$ for all $x\in q^{-1}(B_c)$, and (2) follows from {prf:ref}`thm-extending-fibre-preserving-homeomorphisms`(2).

In (3) the sets $C$ and $B_c\setminus C$ are closed in $B$. Let $U'=(U\cap V)\setminus(B_c\setminus C)$. This is an open set that contains $C$. {prf:ref}`thm-extending-fibre-preserving-homeomorphisms`, applied to $F=C$, $U'$, and the restriction of $k$ to $q^{-1}(C)$, gives a homeomorphism $h$ with $q\circ h=q$ that is supported in $q^{-1}(U')$ and equal to $k$ on $q^{-1}(C)$, with displacement less than $\varepsilon$ in the situation of (2). It is the identity on $q^{-1}(B_c\setminus C)$, where $k$ is the identity as well.
:::

If $h$ is to be supported over the points $b$ with $s<\lambda(b)<t$, where $s<c<t$, take $U=\lambda^{-1}((s,t))$ in (1).

(sec-prescribed-values-on-subcontinua)=
## Prescribed values on subcontinua and at points

{prf:ref}`thm-lifting-homeomorphisms-of-decompositions` with two prescribed fibres gives homeomorphisms of the pseudo-arc that extend a given homeomorphism between two subcontinua and have a given value at one further point.

:::{prf:proposition} Extending homeomorphisms between subcontinua
:label: prop-extending-homeomorphisms-between-subcontinua

Let $P$ be a pseudo-arc, $K_1$ and $K_2$ proper subcontinua of $P$, and $g\colon K_1\to K_2$ a homeomorphism.

1. There is a homeomorphism $h\colon P\to P$ with $h(x)=g(x)$ for all $x\in K_1$.
2. Let $b_1,b_2\in P$ be points such that for $i=1,2$ no proper subcontinuum of $P$ that meets $K_i$ contains $b_i$. Then $h$ can be chosen such that also $h(b_1)=b_2$.
:::

:::{prf:proof}
We first show that there are always points $b_1$ and $b_2$ as in (2). For $i=1,2$ let $p_i\in K_i$, and let $b_i$ be a point of $P$ that does not belong to the composant of $p_i$ ({prf:ref}`def-composant`). Such a point exists by {prf:ref}`thm-composants`(2). If a proper subcontinuum $L$ of $P$ meets $K_i$, then $L\subseteq K_i$ or $K_i\subseteq L$ ({prf:ref}`prop-hereditarily-indecomposable`(1)), so $L\cup K_i$ is a proper subcontinuum of $P$ that contains $p_i$, and $b_i\notin L$. Hence it is enough to prove (2).

If $K_1$ has only one point, so has $K_2$. In this case the point of $K_i$ and $b_i$ belong to different composants of $P$, and (2) is {prf:ref}`thm-pseudo-arc-homogeneous`(2). Now let $K_1$ and $K_2$ be nondegenerate.

Let $w$ be a normalised Whitney map on $\mathcal{C}(P)$ ({prf:ref}`lem-whitney-map-exists`), and let $q_i\colon P\to B_i$ be the quotient map for the partition of $P$ into the subcontinua with the value $w(K_i)$. By {prf:ref}`thm-whitney-level-decomposition` the space $B_i$ is a pseudo-arc, $q_i$ is open, its fibres are pseudo-arcs, and $K_i$ is the fibre over a point $x_i\in B_i$. Let $y_i=q_i(b_i)$, and let $K'_i$ be the fibre of $q_i$ over $y_i$. Since $b_i\notin K_i$, we have $y_i\ne x_i$. The points $x_i$ and $y_i$ belong to different composants of $B_i$. Otherwise a proper subcontinuum $L$ of $B_i$ contains both, and $q_i^{-1}(L)$ is a proper subcontinuum of $P$ ({prf:ref}`prop-connected-fibres`) that contains $K_i$ and $b_i$.

By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`(2) there is a homeomorphism $u\colon B_1\to B_2$ with $u(x_1)=x_2$ and $u(y_1)=y_2$. By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`(1) there is a homeomorphism $g'\colon K'_1\to K'_2$ with $g'(b_1)=b_2$. The sets $K_1$ and $K'_1$ are disjoint and closed, and so are $K_2$ and $K'_2$. So $g$ and $g'$ together define a homeomorphism $k\colon K_1\cup K'_1\to K_2\cup K'_2$ with $q_2\circ k=u\circ q_1$. {prf:ref}`thm-lifting-homeomorphisms-of-decompositions`(2), applied to $u$, $F=\{x_1,y_1\}$, and $k$, gives $h$.
:::

A homeomorphism from a proper nondegenerate subcontinuum of $P$ onto $P$ does not extend to a homeomorphism of $P$, because it is surjective already. So it is necessary that both subcontinua are proper.

By homogeneity there are homeomorphisms of the pseudo-arc with prescribed values at one point, and at two points of different composants ({prf:ref}`thm-pseudo-arc-homogeneous`). The next theorem adds a third point in the composant of the first.

:::{prf:theorem} Three prescribed points, two of them in one composant
:label: thm-three-prescribed-points

Let $P$ be a pseudo-arc. For $i=1,2$ let $a_i,b_i,c_i\in P$ be points such that $c_i$ belongs to the composant of $a_i$ and $b_i$ does not. There is a homeomorphism $h\colon P\to P$ with $h(a_1)=a_2$, $h(b_1)=b_2$, and $h(c_1)=c_2$ if and only if the equalities $a_1=c_1$ and $a_2=c_2$ are both true or both false.
:::

:::{prf:proof}
The condition is necessary because $h$ is injective. If $a_1=c_1$ and $a_2=c_2$, {prf:ref}`thm-pseudo-arc-homogeneous`(2) gives $h$. Now let $a_1\ne c_1$ and $a_2\ne c_2$.

Let $w$ be a normalised Whitney map on $\mathcal{C}(P)$ ({prf:ref}`lem-whitney-map-exists`), and for $x\in P$ and $t\in I$ let $D_t(x)$ be the subcontinuum with $x\in D_t(x)$ and $w(D_t(x))=t$ ({prf:ref}`prop-whitney-levels`). Let $i\in\{1,2\}$. By the continuity of $t\mapsto D_t(a_i)$ the set of all $t\in I$ with $c_i\in D_t(a_i)$ is closed. Let $t_i$ be its minimum, and let $K_i=D_{t_i}(a_i)$. We have $t_i>0$ because $D_0(a_i)=\{a_i\}$, and $t_i<1$ because some proper subcontinuum of $P$ contains $a_i$ and $c_i$. So $K_i$ is a proper nondegenerate subcontinuum of $P$ and hence a pseudo-arc ({prf:ref}`thm-pseudo-arc-subcontinua`(1)). A proper subcontinuum of $K_i$ that contains $a_i$ is equal to $D_t(a_i)$ for some $t<t_i$, so it does not contain $c_i$. Thus $a_i$ and $c_i$ belong to different composants of $K_i$. By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`(2) there is a homeomorphism $g\colon K_1\to K_2$ with $g(a_1)=a_2$ and $g(c_1)=c_2$.

Let $L$ be a proper subcontinuum of $P$ that meets $K_i$. Then $L\subseteq K_i$ or $K_i\subseteq L$ ({prf:ref}`prop-hereditarily-indecomposable`(1)), so $L\cup K_i$ is a proper subcontinuum of $P$ that contains $a_i$. Since $b_i$ does not belong to the composant of $a_i$, we have $b_i\notin L$. So {prf:ref}`prop-extending-homeomorphisms-between-subcontinua`(2) gives a homeomorphism $h$ of $P$ that extends $g$ and satisfies $h(b_1)=b_2$.
:::

% history

In 1933 Whitney defined, for the nonempty subsets of a separable metric space, a function that vanishes at the points, depends continuously on the set, and is larger for a larger closed set, and used it to study families of curves (§§1–3, pp. 244–246 of {cite}`Whitney1933`). Kelley used such a function in 1942 to study the space of subcontinua, and proved the following. In a hereditarily indecomposable continuum, two subcontinua of the same size that have a common point are equal, and the map that sends every point to the subcontinuum of a given size that contains it is continuous and open (Lemma 8.3 and Theorem 8.5, pp. 34–35 of {cite}`Kelley1942`). This is the source of {prf:ref}`prop-whitney-levels`. Ward showed in 1981 that every Whitney map for the subcontinua of a continuum extends to all nonempty closed subsets (Corollary 3.3, p. 468 of {cite}`Ward1981`). Bing proved in 1951 that a nondegenerate quotient of the pseudo-arc by an upper semicontinuous decomposition into continua is a pseudo-arc (Theorem 4, p. 47 of {cite}`Bing1951Hereditarily`). Lewis pointed out in 1984 that the Whitney levels give continuous decompositions of the pseudo-arc into pseudo-arcs, and mentioned a second source of such decompositions, a continuous decomposition of the plane into pseudo-arcs that Lewis and Walsh had constructed (p. 231 of {cite}`Lewis1984Unique`).

Continuous decompositions into pseudo-arcs entered the theory of homogeneous continua in 1959. Bing and Jones constructed the circle of pseudo-arcs, a homogeneous plane continuum with a continuous decomposition into pseudo-arcs whose quotient space is a circle. For this they studied chainable continua with such a decomposition over an arc. They proved that a homeomorphism between the end fibres of two such continua extends to a homeomorphism that maps fibres onto fibres, and that the circle of pseudo-arcs is unique (Theorem 10 and Section 7 of {cite}`BingJones1959`). Rogers constructed a solenoid of pseudo-arcs over every solenoid, and Lewis proved that it is unique (p. 92 of {cite}`Lewis1985`; Theorem 3, p. 167 of {cite}`Lewis1983CircleLike`). For this purpose Lewis proved {prf:ref}`cor-products-over-zero-dimensional-sets`(1) for Cantor sets (Theorem 1, p. 165 of {cite}`Lewis1983CircleLike`). Lewis also showed that a hereditarily indecomposable continuum with a continuous decomposition into pseudo-arcs is a pseudo-arc if the quotient space is one (Theorem 3, p. 228 of {cite}`Lewis1984Unique`), and that every one-dimensional continuum $M$ is the quotient space of a one-dimensional continuum by a continuous decomposition into pseudo-arcs to which all homeomorphisms of $M$ lift (pp. 93–94 and Theorem 4, p. 95 of {cite}`Lewis1985`). Smith stated in 1985, as a corollary of these results, that for a continuous decomposition of a pseudo-arc into pseudo-arcs every homeomorphism of the quotient space lifts (Corollary B, p. 386 of {cite}`Smith1985`); see also Theorem 2.3 of {cite}`BoronskiSmith2020`. The theorem that the decomposed continuum is a pseudo-arc does not by itself give lifts for a given quotient map (§1.5 of {cite}`LupiniInterpolation2026`). {prf:ref}`thm-lifting-homeomorphisms-of-decompositions` gives them.

Lewis asked three questions about arbitrary continuous decompositions of one-dimensional continua $X$ and $Y$ into pseudo-arcs. If the quotient spaces are homeomorphic, are $X$ and $Y$ homeomorphic? Does every homeomorphism between the quotient spaces lift to a homeomorphism from $X$ to $Y$ (Questions 2 and 3, p. 231 of {cite}`Lewis1984Unique`)? Must the members of the decomposition be terminal (Question 1, p. 98 of {cite}`Lewis1985`)? Lewis remarked that the answer to the first question is positive if all members of the two decompositions are terminal (p. 80 of {cite}`Lewis1983Decompositions`; Problem 23, p. 368 of {cite}`Lewis1983Problems`). {prf:ref}`prop-fibres-terminal-in-chainable-continua` and {prf:ref}`thm-lifting-homeomorphisms-of-decompositions` answer the three questions positively for chainable continua $X$ and $Y$. Other one-dimensional continua are treated on Page [](#sec-arcs-of-pseudo-arcs). Kawamura and Prajs asked similar questions in 1991 about a pseudo-arc $P$ with a nontrivial continuous decomposition into pseudo-arcs. Does every homeomorphism of the quotient space lift to $P$, and does every homeomorphism of a member extend to a homeomorphism of $P$ that maps each member onto itself? Is there for any two such decompositions a homeomorphism of $P$ that maps the members of one onto the members of the other (p. 151 and Question 2, p. 155 of {cite}`KawamuraPrajs1991`)? {prf:ref}`thm-lifting-homeomorphisms-of-decompositions` and {prf:ref}`cor-equivalence-of-decompositions-of-the-pseudo-arc` answer these questions positively. For the first question this is also the corollary of Smith mentioned above.

These results and the interpolation theorem come from preprints posted on Zenodo, which have not been refereed. {prf:ref}`thm-fibre-interpolation` with finitely many prescribed fibres is in two preprints of Codenotti and Lupini (Theorem B.2 of {cite}`CodenottiLupiniGenerators2026`; Theorem D.4 of {cite}`CodenottiLupiniNormal2026`), the second of which treats pseudo-arcs $X$ and $Y$. A preprint of Lupini (Theorem A.3 and Lemma 2.1 of {cite}`LupiniInterpolation2026`) contains it for spaces with chainable components and for closed sets of prescribed fibres, and states the consequence for the lifting of homeomorphisms under the hypothesis that the members of the decompositions are terminal. That this hypothesis is satisfied in chainable continua is proved in Lemma 6.3 of {cite}`CodenottiLupiniNormal2026`. The model of {prf:ref}`prop-pullback-model-of-a-decomposition` and {prf:ref}`thm-extension-across-a-cut` are in these preprints of Codenotti and Lupini for decompositions of pseudo-arcs, and with a bound for the displacement in a third one (Lemma 13 of {cite}`CodenottiLupiniReconstruction2026`). There the homeomorphisms are constructed one after the other on thinner and thinner sets around the cut. Here they follow directly from the interpolation theorem with a closed set of prescribed fibres, as in Theorem 2.2 of {cite}`LupiniInterpolation2026`.

Lehner proved in 1961 that a homeomorphism between two unions of $n\ge2$ disjoint subcontinua of the pseudo-arc extends to the whole pseudo-arc if, on either side, no proper subcontinuum meets two of the $n$ subcontinua (Theorem 6, p. 369 of {cite}`Lehner1961`). {prf:ref}`prop-extending-homeomorphisms-between-subcontinua`(2) is a special case. {prf:ref}`thm-three-prescribed-points` goes back to the work of 1948 in which Bing proved that the pseudo-arc is homogeneous (Theorem 14, pp. 740–741 of {cite}`Bing1948`). Bing's proof compares chains. Rambla quoted this theorem without proof in 2006 (Theorem 2.7, p. 663 of {cite}`Rambla2006`). A preprint of Lupini posted on Zenodo, which has not been refereed, adds the case in which the points $a_i$ and $c_i$ are equal, and derives the theorem from Lehner's and from a theorem of Bing on two points (Proposition 4.1 of {cite}`LupiniCrooked2026`). The proof given here uses the lifting of homeomorphisms in the place of Lehner's theorem.
