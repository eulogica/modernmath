(sec-point-stabilisers-of-the-pseudo-arc)=
# Point stabilisers of the pseudo-arc

The stabiliser of a point of the pseudo-arc is the group of the homeomorphisms that fix this point. It permutes the subcontinua that contain the point. These are linearly ordered by inclusion and form an interval, and this page describes the resulting action and its kernel. The action gives all increasing homeomorphisms of the interval. Its kernel is the closure of the group of homeomorphisms that are the identity near the point, and it is the only closed normal subgroup of the stabiliser other than the trivial group and the stabiliser itself.

This page contains

1. the rooted chain of a pseudo-arc $P$ at a point $p$, the action $\theta_p$ of the stabiliser $H_p$ on it, the kernel $N_p$ of this action, and the group $S_p$ of the homeomorphisms that are the identity near $p$ ({prf:ref}`def-rooted-chain` and {prf:ref}`prop-rooted-chain-basic-properties`);
2. the theorem that $\theta_p$ is a continuous and open homomorphism of $H_p$ onto the group of increasing homeomorphisms of $[0,1]$, also when a second point outside the composant of $p$ is fixed ({prf:ref}`thm-rooted-chain-action`);
3. the orbits of $N_p$ and of $H_p$ ({prf:ref}`thm-rooted-chain-kernel-orbits` and {prf:ref}`cor-orbits-of-point-stabiliser-pseudo-arc`), and the lemma that an element of $N_p$ can move any compact set that does not contain $p$ close to $p$ ({prf:ref}`lem-rooted-chain-kernel-compression`);
4. the theorem that $N_p$ is the closure of $S_p$ ({prf:ref}`thm-rooted-chain-kernel-closure`);
5. the theorem that $S_p$ is the least nontrivial normal subgroup of $H_p$ and that each of its elements is a commutator ({prf:ref}`thm-germ-trivial-subgroup`), an example that shows that $S_p$ is not simple ({prf:ref}`ex-germ-trivial-subgroup-not-simple`), and the list of the closed normal subgroups of $H_p$ ({prf:ref}`cor-closed-normal-subgroups-point-stabiliser`);
6. the involutions of $H_p$ ({prf:ref}`prop-involutions-generate-kernel`), and the permutations of the composants of finitely many subcontinua that $N_p$ induces ({prf:ref}`prop-restriction-to-finitely-many-levels`).

In this page $I$ is the interval $[0,1]$, and $d$ stands for any metric that defines the topology of a pseudo-arc $P$. For maps $f$ and $g$ with the same domain and with values in a metric space, $\|f-g\|$ is the supremum of the distances of $f(a)$ and $g(a)$. The group $\mathrm{Homeo}(X)$ of homeomorphisms of a compact metrizable space $X$ has the topology of uniform convergence, which is the compact-open topology, and is a Polish group ({prf:ref}`def-homeomorphism-group` and {prf:ref}`ex-polish-groups`(6)). So $h_j\to h$ in $\mathrm{Homeo}(P)$ if and only if $\|h_j-h\|\to0$. The identity map is denoted by $\mathrm{id}$. The support of a homeomorphism $h$ of $P$ is the closure of $\{x\in P:h(x)\ne x\}$, and $h$ is supported in a set $A$ if its support is contained in $A$. Commutators are written $[g,h]=ghg^{-1}h^{-1}$.

(sec-rooted-chain-pseudo-arc)=
## The rooted chain and the action of the stabiliser

A Whitney map on the space $\mathcal{C}(P)$ of subcontinua of $P$ is normalised if it takes the value $1$ at $P$ ({prf:ref}`def-whitney-map`).

:::{prf:definition} Rooted chain and its groups
:label: def-rooted-chain

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map.

1. For $t\in I$ let $D_t$ be the unique subcontinuum of $P$ with $p\in D_t$ and $w(D_t)=t$ ({prf:ref}`prop-whitney-levels`). The family $(D_t)_{t\in I}$ is the *rooted chain* of $(P,p)$. Its members are all the subcontinua of $P$ that contain $p$. In particular $D_0=\{p\}$ and $D_1=P$.
2. For $x\in P$ let $[p,x]$ be the least subcontinuum of $P$ that contains $p$ and $x$. It is the intersection of all subcontinua that contain both points, which is a subcontinuum by {prf:ref}`prop-hereditarily-indecomposable`(1) and {prf:ref}`prop-nested-continua`.
3. The *stabiliser* of $p$ is the group $H_p=\{h\in\mathrm{Homeo}(P):h(p)=p\}$. The *rooted-chain kernel* at $p$ is the group $N_p$ of all $h\in\mathrm{Homeo}(P)$ with $h(D)=D$ for every subcontinuum $D$ of $P$ that contains $p$. The *germ-trivial subgroup* at $p$ is the group $S_p$ of all $h\in\mathrm{Homeo}(P)$ that are the identity on a neighbourhood of $p$.
4. Let $\mathrm{Homeo}_+(I)$ be the group of increasing homeomorphisms of $I$, a closed subgroup of $\mathrm{Homeo}(I)$. For $h\in H_p$ and $t\in I$ put $\theta_p(h)(t)=w(h(D_t))$. Since $h(D_t)$ is a subcontinuum that contains $p$, this means that $h(D_t)=D_{\theta_p(h)(t)}$.

The groups $H_p$, $N_p$, and $S_p$ do not depend on $w$.
:::

The set $D=\{p\}$ is among the subcontinua in (3), so $N_p\subseteq H_p$. The next proposition shows that $\theta_p(h)$ belongs to $\mathrm{Homeo}_+(I)$.

:::{prf:proposition} Basic properties of the rooted chain
:label: prop-rooted-chain-basic-properties

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with the rooted chain $(D_t)_{t\in I}$, the groups $H_p$, $N_p$, $S_p$, and the map $\theta_p$ of {prf:ref}`def-rooted-chain`.

1. The map $t\mapsto D_t$ is a homeomorphism of $I$ onto the subspace of $\mathcal{C}(P)$ that consists of the subcontinua that contain $p$. If $s<t$, then $D_s\subsetneq D_t$, and $D_s$ is nowhere dense in $D_t$.
2. Let $x\in P$. Then $[p,x]=D_s$, where $s$ is the least $t\in I$ with $x\in D_t$. If $D$ is a nondegenerate subcontinuum that contains $p$, then $[p,x]=D$ if and only if $x$ belongs to $D$ but not to the composant of $p$ in $D$.
3. The map $\theta_p$ is a continuous homomorphism from $H_p$ to $\mathrm{Homeo}_+(I)$ with kernel $N_p$. If $w'$ is another normalised Whitney map, with the rooted chain $(D'_t)_{t\in I}$ and the homomorphism $\theta'_p$, then $\sigma(t)=w'(D_t)$ defines an element $\sigma$ of $\mathrm{Homeo}_+(I)$ with $D_t=D'_{\sigma(t)}$ for all $t\in I$ and $\theta'_p(h)=\sigma\circ\theta_p(h)\circ\sigma^{-1}$ for all $h\in H_p$.
4. The groups $H_p$ and $N_p$ are closed in $\mathrm{Homeo}(P)$, so they are Polish groups. The groups $N_p$ and $S_p$ are normal subgroups of $H_p$, and $S_p\subseteq N_p$.
5. If $u\colon P\to P'$ is a homeomorphism onto a pseudo-arc $P'$, then $uH_pu^{-1}=H_{u(p)}$, $uN_pu^{-1}=N_{u(p)}$, and $uS_pu^{-1}=S_{u(p)}$.
:::

:::{prf:proof}
*Item (1).* By {prf:ref}`prop-whitney-levels` the map is continuous, its image is the set of all subcontinua that contain $p$, and $D_s\subseteq D_t$ for $s\le t$. It is injective because $w(D_t)=t$. So it is a homeomorphism onto its image by {prf:ref}`thm-compact-to-hausdorff`, and $D_s\ne D_t$ for $s<t$. The continuum $D_t$ is indecomposable, so its proper subcontinuum $D_s$ is nowhere dense in it by {prf:ref}`prop-indecomposable-interior`.

*Item (2).* The function $t\mapsto d(x,D_t)$ is continuous by (1) and {prf:ref}`prop-hausdorff-metric-maps`(2). So $\{t\in I:x\in D_t\}$ is closed. It contains $1$, hence it has a least element $s$. Every subcontinuum that contains $p$ and $x$ is a set $D_t$ with $t\ge s$, and so contains $D_s$. This shows $[p,x]=D_s$. Let $D$ be as in the second sentence. The equality $[p,x]=D$ holds if and only if $x\in D$ and no proper subcontinuum of $D$ contains both $p$ and $x$. By the definition of a composant the second condition says that $x$ is not in the composant of $p$ in $D$.

*Item (3).* Let $g,h\in H_p$. The equalities

$$
g(h(D_t))=g(D_{\theta_p(h)(t)})=D_{\theta_p(g)(\theta_p(h)(t))}
$$

show that $\theta_p(gh)=\theta_p(g)\circ\theta_p(h)$. As $\theta_p(\mathrm{id})=\mathrm{id}$, the map $\theta_p(h)$ is a bijection of $I$ with inverse $\theta_p(h^{-1})$. If $s<t$, then $h(D_s)\subsetneq h(D_t)$, so $\theta_p(h)(s)<\theta_p(h)(t)$. An increasing bijection of $I$ is a homeomorphism. Hence $\theta_p$ is a homomorphism to $\mathrm{Homeo}_+(I)$. By the definition of $N_p$ its kernel is $N_p$.

For the continuity, let $\varepsilon>0$. The space $\mathcal{C}(P)$ is compact by {prf:ref}`thm-space-of-subcontinua`, so $w$ is uniformly continuous by {prf:ref}`thm-heine-cantor`: there is $\delta>0$ such that $|w(K)-w(L)|<\varepsilon$ whenever the Hausdorff distance of $K$ and $L$ is less than $\delta$. The Hausdorff distance of $g(D_t)$ and $h(D_t)$ is at most $\|g-h\|$ for all $t\in I$. So $\|g-h\|<\delta$ implies $\|\theta_p(g)-\theta_p(h)\|<\varepsilon$.

Let $w'$ be another normalised Whitney map. The function $\sigma$ is continuous by (1) and strictly increasing, with $\sigma(0)=w'(\{p\})=0$ and $\sigma(1)=w'(P)=1$. So $\sigma\in\mathrm{Homeo}_+(I)$. Since $p\in D_t$ and $w'(D_t)=\sigma(t)$, we have $D_t=D'_{\sigma(t)}$. For $h\in H_p$ it follows that

$$
h(D'_{\sigma(t)})=h(D_t)=D_{\theta_p(h)(t)}=D'_{\sigma(\theta_p(h)(t))},
$$

that is, $\theta'_p(h)\circ\sigma=\sigma\circ\theta_p(h)$.

*Item (4).* The group $H_p$ is closed because $h\mapsto h(p)$ is continuous, and $N_p$ is closed in $H_p$ by (3). Closed subgroups of Polish groups are Polish by {prf:ref}`prop-closed-subgroups`. As the kernel of a homomorphism, $N_p$ is normal in $H_p$. The set $S_p$ is a subgroup, because the intersection of two neighbourhoods of $p$ is a neighbourhood of $p$, and because the inverse of a homeomorphism is the identity wherever the homeomorphism is. If $s\in S_p$ is the identity on the neighbourhood $U$ of $p$ and $h\in H_p$, then $hsh^{-1}$ is the identity on the neighbourhood $h(U)$ of $p$. So $S_p$ is normal in $H_p$. Finally, let $s\in S_p$, and let $U$ be an open set with $p\in U$ on which $s$ is the identity. By {prf:ref}`lem-fixing-an-open-set` we have $s(D)=D$ for every subcontinuum $D$ that meets $U$, in particular for those that contain $p$. So $s\in N_p$.

*Item (5).* The homeomorphism $u$ maps the subcontinua of $P$ that contain $p$ onto the subcontinua of $P'$ that contain $u(p)$, and neighbourhoods of $p$ onto neighbourhoods of $u(p)$.
:::

To realise a given increasing homeomorphism of $I$ on the rooted chain, we compare homeomorphisms of $P$ with maps from $P$ to $I$. The link between the two is the maximum of a function on $D_t$, as a function of $t$.

:::{prf:lemma} Increasing maxima along the rooted chain
:label: lem-increasing-maxima-rooted-chain

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with $(D_t)_{t\in I}$, $H_p$, and $\theta_p$ as in {prf:ref}`def-rooted-chain`. For a continuous function $f\colon P\to I$ and $t\in I$ put $m_f(t)=\max_{a\in D_t}f(a)$.

1. The function $m_f\colon I\to I$ is continuous and nondecreasing, with $m_f(0)=f(p)$ and $m_f(1)=\max_{a\in P}f(a)$. If $g\colon P\to I$ is continuous, then $\|m_f-m_g\|\le\|f-g\|$. If $\rho\in\mathrm{Homeo}_+(I)$ and $h\in H_p$, then $m_{\rho\circ f}=\rho\circ m_f$ and $m_{f\circ h}=m_f\circ\theta_p(h)$.
2. Let $x\in P$ be a point outside the composant of $p$, and let $E$ be a compact subset of $P\setminus\{p,x\}$, which may be empty. Let $\mathcal{F}$ be the set of all continuous functions $f\colon P\to I$ with $f(p)=0$, $f(x)=1$, and $f(a)=0$ for all $a\in E$. With the metric $(f,g)\mapsto\|f-g\|$ the set $\mathcal{F}$ is a nonempty complete metric space, and $\{f\in\mathcal{F}:m_f\in\mathrm{Homeo}_+(I)\}$ is a dense $G_\delta$ subset of $\mathcal{F}$.
3. Let $x\in P$ be a point outside the composant of $p$, let $d$ be a metric that defines the topology of $P$, and let $\varepsilon>0$. There is a surjective $\varepsilon$-map $f\colon P\to I$ with $f(p)=0$, $f(x)=1$, and $m_f\in\mathrm{Homeo}_+(I)$.
:::

:::{prf:proof}
*Item (1).* The map $t\mapsto f(D_t)$ from $I$ to the space of nonempty compact subsets of $I$ is continuous, by {prf:ref}`prop-rooted-chain-basic-properties`(1) and {prf:ref}`prop-hausdorff-metric-maps`(5). If two nonempty compact subsets of $I$ have Hausdorff distance at most $r$, their maxima differ by at most $r$. So $m_f$ is continuous. It is nondecreasing because $D_s\subseteq D_t$ for $s\le t$, and the values at $0$ and $1$ are clear from $D_0=\{p\}$ and $D_1=P$. The inequality for $f$ and $g$ holds because it holds for the maxima on every set $D_t$. As $\rho$ is increasing and continuous, $\max_{D_t}\rho\circ f=\rho(\max_{D_t}f)$. Finally,

$$
m_{f\circ h}(t)=\max_{a\in h(D_t)}f(a)=m_f(\theta_p(h)(t)).
$$

*Item (2).* The set $\mathcal{F}$ is closed in the space of continuous functions from $P$ to $I$, which is complete ({prf:ref}`thm-function-space-complete`), so it is complete. It is not empty by {prf:ref}`thm-urysohn-lemma`, applied to the disjoint closed sets $E\cup\{p\}$ and $\{x\}$ of the normal space $P$.

Let $f\in\mathcal{F}$. By (1) the function $m_f$ is continuous and nondecreasing, with $m_f(0)=0$ and $m_f(1)=1$. So $m_f\in\mathrm{Homeo}_+(I)$ if and only if $m_f$ is strictly increasing, and this holds if and only if $f$ belongs to

$$
\mathcal{F}_{s,t}=\{f\in\mathcal{F}:m_f(s)<m_f(t)\}
$$

for all rational numbers $s$ and $t$ with $0<s<t<1$. By (1) each set $\mathcal{F}_{s,t}$ is open. By {prf:ref}`thm-baire-category` it remains to show that $\mathcal{F}_{s,t}$ is dense in $\mathcal{F}$.

Let $f\in\mathcal{F}\setminus\mathcal{F}_{s,t}$ and $0<\lambda<1$, and put $M=m_f(s)=m_f(t)$. There is a point $a\in D_s\setminus E$ with $f(a)=M$: if $M=0$ take $a=p$, and if $M>0$ take any point of $D_s$ at which $f$ takes the value $M$, which is not in $E$ since $f$ vanishes on $E$. The set $\{z\in D_t\setminus E:f(z)>M-\lambda\}$ is open in $D_t$ and contains $a$. Since $D_s$ is nowhere dense in $D_t$ ({prf:ref}`prop-rooted-chain-basic-properties`(1)), it contains a point $z\notin D_s$. The point $x$ is not in $D_s$, because $D_s$ is a proper subcontinuum that contains $p$. So $E\cup D_s$ and $\{x,z\}$ are disjoint closed sets, and {prf:ref}`thm-urysohn-lemma` gives a continuous function $v\colon P\to I$ with $v=0$ on $E\cup D_s$ and $v(x)=v(z)=1$. The function $f'=(1-\lambda)f+\lambda v$ belongs to $\mathcal{F}$, and $\|f'-f\|\le\lambda$. As $v$ vanishes on $D_s$,

$$
m_{f'}(s)=(1-\lambda)M,\qquad
m_{f'}(t)\ge f'(z)>(1-\lambda)(M-\lambda)+\lambda=(1-\lambda)M+\lambda^2 .
$$

So $f'\in\mathcal{F}_{s,t}$. Since $\lambda$ was arbitrary, $\mathcal{F}_{s,t}$ is dense.

*Item (3).* Let $\mathcal{F}$ be as in (2) with $E=\emptyset$. The $\varepsilon$-maps in $\mathcal{F}$ form an open subset by {prf:ref}`prop-epsilon-maps`. This subset is not empty, because $p$ and $x$ are opposite end points of $P$ by {prf:ref}`thm-hereditarily-indecomposable-end-points`(2). By (2) it contains a function $f$ with $m_f\in\mathrm{Homeo}_+(I)$. The set $f(P)$ is connected and contains $0$ and $1$. Hence $f$ is surjective.
:::

:::{prf:theorem} Action on the rooted chain
:label: thm-rooted-chain-action

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with $H_p$, $N_p$, and $\theta_p$ as in {prf:ref}`def-rooted-chain`.

1. The map $\theta_p\colon H_p\to\mathrm{Homeo}_+(I)$ is a continuous and open surjective homomorphism with kernel $N_p$. So it induces an isomorphism of topological groups from $H_p/N_p$ onto $\mathrm{Homeo}_+(I)$.
2. If $x\in P$ does not belong to the composant of $p$, the restriction of $\theta_p$ to the closed subgroup $\{h\in H_p:h(x)=x\}$ is a continuous and open homomorphism onto $\mathrm{Homeo}_+(I)$.
:::

:::{prf:proof}
By {prf:ref}`prop-rooted-chain-basic-properties`(3) the map $\theta_p$ is a continuous homomorphism with kernel $N_p$. We prove (2) first.

*Item (2).* The group $G=\{h\in H_p:h(x)=x\}$ is closed in $\mathrm{Homeo}(P)$, so it is a Polish group. Let $\theta$ be the restriction of $\theta_p$ to $G$. We claim that for every neighbourhood $U$ of the identity in $G$ the closure of $\theta(U)$ is a neighbourhood of the identity in $\mathrm{Homeo}_+(I)$.

Choose $\varepsilon>0$ such that every $h\in G$ with $\|h-\mathrm{id}\|<\varepsilon$ belongs to $U$. By {prf:ref}`lem-increasing-maxima-rooted-chain`(3) there is a surjective $\varepsilon$-map $f\colon P\to I$ with $f(p)=0$, $f(x)=1$, and $m=m_f\in\mathrm{Homeo}_+(I)$. By {prf:ref}`prop-epsilon-maps`(1) there is $\delta>0$ such that $|f(a)-f(b)|<\delta$ implies $d(a,b)<\varepsilon$. The elements $\rho$ of $\mathrm{Homeo}_+(I)$ with $\|m\circ\rho\circ m^{-1}-\mathrm{id}\|<\delta/2$ form a neighbourhood of the identity. Let $\rho$ be one of them, and put $\hat\rho=m\circ\rho\circ m^{-1}$. The continuous surjections $f$ and $\hat\rho\circ f$ from $P$ to $I$ both take the value $0$ at $p$ and the value $1$ at $x$, and $p$ and $x$ lie in different composants. So by {prf:ref}`prop-marked-interval-approximation` there are, for all $j\ge1$, homeomorphisms $h_j$ of $P$ with $h_j(p)=p$, $h_j(x)=x$, and

$$
\|f\circ h_j-\hat\rho\circ f\|<\frac1j .
$$

If $1/j<\delta/2$, then $\|f\circ h_j-f\|<\delta$, so $\|h_j-\mathrm{id}\|<\varepsilon$ and $h_j\in U$. By {prf:ref}`lem-increasing-maxima-rooted-chain`(1),

$$
\|m\circ\theta(h_j)-m\circ\rho\|=\|m_{f\circ h_j}-m_{\hat\rho\circ f}\|<\frac1j .
$$

As $m^{-1}$ is uniformly continuous, $\theta(h_j)\to\rho$. So $\rho$ belongs to the closure of $\theta(U)$, and the claim is proved.

The set $\theta(G)$ is not meagre in $\mathrm{Homeo}_+(I)$. Otherwise it is contained in the union of closed nowhere dense sets $F_1,F_2,\dots$, and the closed sets $\theta^{-1}(F_n)$ cover $G$. By {prf:ref}`thm-baire-closed-cover` one of them contains $gU$ for some $g\in G$ and some neighbourhood $U$ of the identity. Then $\theta(g)\theta(U)\subseteq F_n$, so the closure of $\theta(U)$ is contained in the nowhere dense set $\theta(g)^{-1}F_n$. This contradicts the claim.

By {prf:ref}`thm-automatic-continuity` the map $\theta$ is open. In particular $\theta(G)$ is an open subgroup of $\mathrm{Homeo}_+(I)$. Its complement is a union of cosets, so it is open too. The group $\mathrm{Homeo}_+(I)$ is connected, since for each of its elements $\rho$ the maps $(1-s)\mathrm{id}+s\rho$ with $s\in I$ form a path from $\mathrm{id}$ to $\rho$ in it. So $\theta(G)=\mathrm{Homeo}_+(I)$.

*Item (1).* By {prf:ref}`thm-composants`(2) there are points outside the composant of $p$. So $\theta_p$ is surjective by (2). As $H_p$ and $\mathrm{Homeo}_+(I)$ are Polish groups, {prf:ref}`cor-open-mapping` shows that $\theta_p$ is open and that the induced map from $H_p/N_p$ is an isomorphism of topological groups.
:::

(sec-orbits-rooted-chain-kernel)=
## Orbits

Every nondegenerate subcontinuum $D$ of a pseudo-arc is itself a pseudo-arc ({prf:ref}`thm-pseudo-arc-subcontinua`(1)). So {prf:ref}`def-rooted-chain` applies to $D$ and to a point $p\in D$. The next lemma compares the rooted-chain kernels of $P$ and of $D$.

:::{prf:lemma} Restriction to a subcontinuum
:label: lem-rooted-chain-kernel-restriction

Let $P$ be a pseudo-arc, $D$ a proper nondegenerate subcontinuum of $P$, and $p\in D$. Let $N_p$ be the rooted-chain kernel of $P$ at $p$, and $N_p(D)$ the rooted-chain kernel of the pseudo-arc $D$ at $p$.

1. For every $u\in N_p(D)$ there is $n\in N_p$ with $n|_D=u$ such that $n(K)=K$ and $n(C)=C$ for every subcontinuum $K$ of $P$ with $D\subsetneq K$ and every composant $C$ of $K$.
2. The map $n\mapsto n|_D$ is a continuous and open homomorphism from $N_p$ onto $N_p(D)$.
:::

:::{prf:proof}
*Item (1).* By {prf:ref}`cor-supported-extension-preserves-larger-continua`, applied with the open set $P$, the homeomorphism $u$ of $D$ extends to a homeomorphism $n$ of $P$ with $n(K)=K$ and $n(C)=C$ for all $K$ and $C$ as in the statement. Let $K$ be a subcontinuum of $P$ that contains $p$. By {prf:ref}`prop-hereditarily-indecomposable`(1) either $K\subseteq D$ or $D\subsetneq K$. In the first case $n(K)=u(K)=K$ because $u\in N_p(D)$, and in the second case $n(K)=K$ by the choice of $n$. So $n\in N_p$.

*Item (2).* Let $n\in N_p$. Then $n(D)=D$, and $n(K)=K$ for all subcontinua $K$ of $D$ that contain $p$. So $n|_D\in N_p(D)$. The map $n\mapsto n|_D$ is a continuous homomorphism, and it is surjective by (1). The groups $N_p$ and $N_p(D)$ are Polish by {prf:ref}`prop-rooted-chain-basic-properties`(4), so the map is open by {prf:ref}`cor-open-mapping`.
:::

:::{prf:theorem} Orbits of the rooted-chain kernel
:label: thm-rooted-chain-kernel-orbits

Let $P$ be a pseudo-arc and $p\in P$, with $N_p$ and $[p,x]$ as in {prf:ref}`def-rooted-chain`.

1. The orbits of $N_p$ on $P$ are the sets $O_D=\{x\in P:[p,x]=D\}$, where $D$ runs through the subcontinua of $P$ that contain $p$. So two points $x$ and $y$ of $P$ lie in the same orbit of $N_p$ if and only if $[p,x]=[p,y]$.
2. Each orbit $O_D$ is a $G_\delta$ subset of $P$, hence a Polish space, and it is dense in $D$. The point $p$ is the only point of $P$ that is fixed by all elements of $N_p$.
3. For every $x\in P$ the map $h\mapsto h(x)$ from $N_p$ onto the orbit of $x$ is open.
:::

:::{prf:proof}
*Item (1).* No set $O_D$ is empty. This is clear if $D=\{p\}$. If $D$ is nondegenerate, $O_D$ is the complement in $D$ of the composant of $p$ in $D$, by {prf:ref}`prop-rooted-chain-basic-properties`(2), and the indecomposable continuum $D$ has more than one composant ({prf:ref}`thm-composants`(2)). If $h\in N_p$ and $x\in P$, then $[p,h(x)]=h([p,x])=[p,x]$. So each orbit is contained in one of the sets $O_D$.

Conversely, let $x,y\in O_D$. We look for $n\in N_p$ with $n(x)=y$. If $D=\{p\}$, then $x=y=p$.

Let $D=P$. Then neither $x$ nor $y$ is in the composant of $p$. By {prf:ref}`thm-pseudo-arc-homogeneous`(2) there is a homeomorphism $h$ of $P$ with $h(p)=p$ and $h(x)=y$. Fix a normalised Whitney map on $\mathcal{C}(P)$ ({prf:ref}`lem-whitney-map-exists`). By {prf:ref}`thm-rooted-chain-action`(2), applied to the point $y$, there is $k\in H_p$ with $k(y)=y$ and $\theta_p(k)=\theta_p(h)$. Then $n=k^{-1}h$ belongs to $N_p$, and $n(x)=k^{-1}(y)=y$.

Let $D$ be a proper nondegenerate subcontinuum. It is a pseudo-arc by {prf:ref}`thm-pseudo-arc-subcontinua`(1), and neither $x$ nor $y$ is in the composant of $p$ in $D$. So the case already treated, applied to $D$, gives a homeomorphism $u$ of $D$ with $u(x)=y$ that belongs to the rooted-chain kernel of $D$ at $p$. By {prf:ref}`lem-rooted-chain-kernel-restriction`(1) it is the restriction of an element of $N_p$.

*Item (2).* The set $\{p\}$ is closed. Let $D$ be nondegenerate. By {prf:ref}`thm-composants`(1) the composant of $p$ in $D$ is the union of a sequence $(K_n)$ of closed sets. So $O_D=D\cap\bigcap_n(P\setminus K_n)$ is a $G_\delta$ subset of $P$ by {prf:ref}`prop-closed-gdelta` and {prf:ref}`prop-gdelta-operations`. Hence it is Polish ({prf:ref}`thm-gdelta-polish`). Different composants of $D$ are disjoint, so $O_D$ contains a composant of $D$, which is dense in $D$ by {prf:ref}`thm-composants`(1). A dense subset of the nondegenerate continuum $D$ has more than one point, so no point of $O_D$ is fixed by $N_p$.

*Item (3).* The space $P$ is a Polish $N_p$-space, and the orbit of $x$ is a $G_\delta$ set by (2). So by {prf:ref}`thm-effros` the map $h\mapsto h(x)$ induces a homeomorphism from the quotient of $N_p$ by the stabiliser of $x$ onto the orbit. The projection from $N_p$ to this quotient is open by {prf:ref}`thm-quotients`.
:::

The stabiliser $H_p$ permutes the sets $O_D$ with $D\ne\{p\}$ and $D\ne P$ transitively, so it has only three orbits. This is also a case of {prf:ref}`thm-three-prescribed-points`, which prescribes the images of three points.

:::{prf:corollary} Orbits of the stabiliser
:label: cor-orbits-of-point-stabiliser-pseudo-arc

Let $P$ be a pseudo-arc.

1. Let $p\in P$, and let $C$ be the composant of $p$. The orbits of $H_p$ on $P$ are $\{p\}$, $C\setminus\{p\}$, and $P\setminus C$.
2. The group $\mathrm{Homeo}(P)$ has three orbits on $P\times P$: the pairs $(x,x)$ with $x\in P$, the pairs of different points of the same composant, and the pairs of points of different composants.
:::

:::{prf:proof}
*Item (1).* Fix a normalised Whitney map ({prf:ref}`lem-whitney-map-exists`), with the rooted chain $(D_t)_{t\in I}$. Homeomorphisms map composants onto composants, so $H_p$ maps each of the three sets onto itself. They are not empty: $C$ contains the nondegenerate set $D_{1/2}$, and $P$ has more than one composant by {prf:ref}`thm-composants`(2). The set $P\setminus C$ consists of the points $x$ with $[p,x]=P$, by {prf:ref}`prop-rooted-chain-basic-properties`(2), so it is an orbit of $N_p$ by {prf:ref}`thm-rooted-chain-kernel-orbits`(1). Let $x,y\in C\setminus\{p\}$, and let $[p,x]=D_s$ and $[p,y]=D_t$. Then $0<s<1$ and $0<t<1$. By {prf:ref}`thm-rooted-chain-action`(1) there is $h\in H_p$ with $\theta_p(h)(s)=t$. So $[p,h(x)]=h(D_s)=D_t=[p,y]$, and by {prf:ref}`thm-rooted-chain-kernel-orbits`(1) some $n\in N_p$ has $n(h(x))=y$.

*Item (2).* The three sets of pairs are not empty and are invariant. Let $(x,y)$ and $(x',y')$ be two pairs in one of them. By {prf:ref}`thm-pseudo-arc-homogeneous`(1) there is $g\in\mathrm{Homeo}(P)$ with $g(x)=x'$. The points $g(y)$ and $y'$ lie in the same one of the three sets of (1) for $p=x'$. So some $h\in H_{x'}$ maps $g(y)$ to $y'$, and $hg$ maps $(x,y)$ to $(x',y')$.
:::

By {prf:ref}`thm-rooted-chain-kernel-orbits`(2) the point $p$ belongs to the closure of every orbit of $N_p$. The next lemma says more: a single element of $N_p$ can move a whole compact set close to $p$.

:::{prf:lemma} Compression towards the root
:label: lem-rooted-chain-kernel-compression

Let $P$ be a pseudo-arc, $p\in P$, and $N_p$ the rooted-chain kernel at $p$ ({prf:ref}`def-rooted-chain`). If $E$ is a compact subset of $P\setminus\{p\}$ and $V$ is a neighbourhood of $p$, there is $k\in N_p$ with $k(E)\subseteq V$.
:::

:::{prf:proof}
Fix a normalised Whitney map on $\mathcal{C}(P)$, which exists by {prf:ref}`lem-whitney-map-exists`, and let $C$ be the composant of $p$. By {prf:ref}`thm-composants` the set $P\setminus C$ contains another composant, so it is dense in $P$. As $E$ is closed and does not contain $p$, there is a point $x\in P\setminus(C\cup E)$. Choose $\varepsilon>0$ such that $V$ contains all points $a$ with $d(a,p)<\varepsilon$.

By {prf:ref}`lem-increasing-maxima-rooted-chain`(3) there is a surjective $\varepsilon$-map $f\colon P\to I$ with $f(p)=0$, $f(x)=1$, and $m_f\in\mathrm{Homeo}_+(I)$. By {prf:ref}`lem-increasing-maxima-rooted-chain`(2) there is a continuous function $g\colon P\to I$ with $g(p)=0$, $g(x)=1$, $g=0$ on $E$, and $m_g\in\mathrm{Homeo}_+(I)$. Put $F=m_f\circ m_g^{-1}\circ g$. This is a continuous surjection from $P$ to $I$ with $F(p)=0$ and $F=0$ on $E$, and {prf:ref}`lem-increasing-maxima-rooted-chain`(1) gives $m_F=m_f\circ m_g^{-1}\circ m_g=m_f$.

By {prf:ref}`prop-marked-interval-approximation` there are homeomorphisms $h_j$ of $P$ with $h_j(p)=p$ and $\|f\circ h_j-F\|<1/j$, for all $j\ge1$. By {prf:ref}`lem-increasing-maxima-rooted-chain`(1)

$$
\|m_f\circ\theta_p(h_j)-m_f\|=\|m_{f\circ h_j}-m_F\|<\frac1j ,
$$

so $\theta_p(h_j)\to\mathrm{id}$, because $m_f^{-1}$ is uniformly continuous. The homomorphism $\theta_p$ is open and surjective by {prf:ref}`thm-rooted-chain-action`(1). So for every neighbourhood $U$ of $\mathrm{id}$ in $H_p$ the set $\theta_p(U)$ contains $\theta_p(h_j)$ for all large $j$. As $H_p$ is metrizable, there are $b_j\in H_p$ with $\theta_p(b_j)=\theta_p(h_j)$ for all $j$ and $b_j\to\mathrm{id}$. The homeomorphisms $k_j=b_j^{-1}h_j$ belong to $N_p$, and

$$
\|f\circ k_j-F\|\le\|f\circ b_j^{-1}\circ h_j-f\circ h_j\|+\|f\circ h_j-F\|\le\|f\circ b_j^{-1}-f\|+\frac1j .
$$

The right-hand side tends to $0$, since $b_j^{-1}\to\mathrm{id}$ and $f$ is uniformly continuous. By {prf:ref}`prop-epsilon-maps`(1) there is $\delta>0$ such that $|f(a)-f(b)|<\delta$ implies $d(a,b)<\varepsilon$. Choose $j$ with $\|f\circ k_j-F\|<\delta$. For $a\in E$ we have $F(a)=0=f(p)$, so $|f(k_j(a))-f(p)|<\delta$ and $d(k_j(a),p)<\varepsilon$. Hence $k_j(E)\subseteq V$.
:::

(sec-germ-trivial-subgroup)=
## Homeomorphisms that are the identity near the point

An element of the rooted-chain kernel $N_p$ preserves every subcontinuum that contains $p$, and there are arbitrarily small ones, but it need not fix any point other than $p$ ({prf:ref}`prop-involutions-generate-kernel`(2)). The next theorem says that it is a limit of homeomorphisms that fix all points near $p$. The proof decomposes $P$ into subcontinua that are very small near $p$ and very large away from $p$. An element of $N_p$ almost preserves each of them, so it can be corrected on all of them at once.

:::{prf:theorem} Density of the germ-trivial subgroup
:label: thm-rooted-chain-kernel-closure

Let $P$ be a pseudo-arc and $p\in P$, with $H_p$, $N_p$, and $S_p$ as in {prf:ref}`def-rooted-chain`. The group $S_p$ is a normal subgroup of $H_p$ and is contained in $N_p$, and the closure of $S_p$ in $\mathrm{Homeo}(P)$ is $N_p$.
:::

:::{prf:proof}
By {prf:ref}`prop-rooted-chain-basic-properties`(4) the group $S_p$ is normal in $H_p$, it is contained in $N_p$, and $N_p$ is closed. So let $n\in N_p$ and $\varepsilon>0$. We construct $h\in S_p$ with $\|h-n\|<\varepsilon$. Fix a normalised Whitney map $w$ on $\mathcal{C}(P)$ ({prf:ref}`lem-whitney-map-exists`). For $x\in P$ and $t\in I$ let $D_t(x)$ be the subcontinuum with $x\in D_t(x)$ and $w(D_t(x))=t$ ({prf:ref}`prop-whitney-levels`), so that $D_t(p)=D_t$.

*Decompositions.* For $j\ge3$ put $a_j=1/j$ and $s_j=1-1/j$, and for a subcontinuum $E$ of $P$ put

$$
r_j(E)=a_j+(s_j-a_j)\min\{1,\,j\,d(p,E)\}.
$$

The function $r_j$ is continuous on $\mathcal{C}(P)$ by {prf:ref}`prop-hausdorff-metric-maps`(2), with values in $[a_j,s_j]$, and $r_j(E)\ge r_j(E')$ if $E\subseteq E'$. Let $x\in P$. The function $t\mapsto t-r_j(D_t(x))$ on $I$ is continuous and strictly increasing, since $D_t(x)$ increases with $t$. Its value at $0$ is negative, and its value at $1$ is $1-r_j(P)=1-a_j>0$. So it has exactly one zero, which we call $t_j(x)$. Put $q_j(x)=D_{t_j(x)}(x)$. By construction $q_j(x)$ is the only subcontinuum $E$ of $P$ with

$$
x\in E\qquad\text{and}\qquad w(E)=r_j(E).
$$ (eq-rooted-chain-cells)

If $x_i\to x$ in $P$ and $t_j(x_i)\to t$, then $t=r_j(D_t(x))$ by continuity, so $t=t_j(x)$. As $I$ is compact, this shows that $t_j$ is continuous. Hence the map $q_j\colon P\to\mathcal{C}(P)$ is continuous, and its image $B_j$ is compact.

If $E\in B_j$ and $y\in E$, then $E$ satisfies {eq}`eq-rooted-chain-cells` for $y$, so $q_j(y)=E$. This means that the fibre of $q_j$ over the point $E$ of $B_j$ is the set $E$ itself. So the fibres are connected, and $B_j$ is a chainable continuum by {prf:ref}`thm-chainable-permanence`(2). The fibres have values $w(E)\in[a_j,s_j]$, so they are proper and nondegenerate. They are pseudo-arcs by {prf:ref}`thm-pseudo-arc-subcontinua`(1), and terminal in $P$ by {prf:ref}`lem-terminal-in-hereditarily-indecomposable`. The map $q_j\colon P\to B_j$ is open. To see this, let $U\subseteq P$ be open, $E\in q_j(U)$, and $E_i\to E$ in $B_j$. The set $E$ meets $U$, so $E_i$ meets $U$ for all large $i$, and for $y\in E_i\cap U$ we have $E_i=q_j(y)\in q_j(U)$. Finally, $q_j(p)$ contains $p$, so $w(q_j(p))=r_j(q_j(p))=a_j$ and $q_j(p)=D_{a_j}$.

*Correction on each fibre.* We claim that for all large $j$ and for every $E\in B_j$ there is a homeomorphism $u$ of $E$ with $d(u(x),n(x))<\varepsilon$ for all $x\in E$. Suppose that this is false. Then there are infinitely many $j$ for which some $E_j\in B_j$ has no such homeomorphism. By {prf:ref}`thm-space-of-subcontinua` we may pass to a subsequence and assume that $E_j$ converges to a subcontinuum $D$ of $P$.

The set $D$ contains $p$. Indeed, if $d(p,D)>0$, then $j\,d(p,E_j)\ge1$ for all large $j$, so $w(E_j)=r_j(E_j)=s_j\to1$. Hence $w(D)=1$ and $D=P$, which contradicts $d(p,D)>0$.

Let $D=\{p\}$. As $n$ is continuous and $n(p)=p$, for large $j$ we have $d(x,n(x))<\varepsilon$ for all $x\in E_j$. So the identity of $E_j$ is a homeomorphism as required, which is a contradiction.

Let $D\ne\{p\}$. Then $D$ is a pseudo-arc, and $n(D)=D$ because $n\in N_p$. By {prf:ref}`prop-homeomorphic-nearness` there are homeomorphisms $i_j\colon D\to E_j$ with $\eta_j=\sup_{z\in D}d(i_j(z),z)\to0$. Put $u_j=i_j\circ n|_D\circ i_j^{-1}$. This is a homeomorphism of $E_j$, and for $x=i_j(z)$ with $z\in D$ we have

$$
d(u_j(x),n(x))\le d\bigl(i_j(n(z)),n(z)\bigr)+d\bigl(n(z),n(i_j(z))\bigr)\le\eta_j+d\bigl(n(z),n(i_j(z))\bigr).
$$

The right-hand side tends to $0$ uniformly in $z$, since $n$ is uniformly continuous. This is again a contradiction, and the claim is proved.

*Interpolation.* As $n(p)=p$, there is an open neighbourhood $W$ of $p$ with $d(x,n(x))<\varepsilon$ for all $x\in W$. Since $D_{a_j}\to D_0=\{p\}$, we can fix $j$ such that the claim holds for $j$ and $D_{a_j}\subseteq W$. Write $q=q_j$ and $B=B_j$. The set $\{E\in B:E\subseteq W\}$ is open in $B$ by {prf:ref}`thm-hausdorff-vietoris`, and it contains $q(p)=D_{a_j}$. Choose a closed neighbourhood $F$ of $q(p)$ in $B$ that is contained in it. Then $q^{-1}(F)$ is a closed neighbourhood of $p$ in $P$ that is contained in $W$.

The set

$$
R=\{(x,y)\in P\times P:q(x)=q(y),\ d(n(x),y)<\varepsilon\}
$$

is relatively open in $\{(x,y)\in P\times P:q(x)=q(y)\}$. By the claim each fibre of $q$ has a homeomorphism onto itself whose graph is contained in $R$. The graph of the identity of $q^{-1}(F)$ is contained in $R$, since $q^{-1}(F)\subseteq W$. So we can apply {prf:ref}`thm-fibre-interpolation` to the open surjection $q\colon P\to B$, in the role of both maps of that theorem, and to the identity of $q^{-1}(F)$. It gives a homeomorphism $h$ of $P$ whose graph is contained in $R$ and which is the identity on $q^{-1}(F)$. So $h\in S_p$, and $d(n(x),h(x))<\varepsilon$ for all $x\in P$. As $P$ is compact, $\|h-n\|<\varepsilon$.
:::

:::{prf:theorem} The least normal subgroup of the stabiliser
:label: thm-germ-trivial-subgroup

Let $P$ be a pseudo-arc and $p\in P$, with $H_p$ and $S_p$ as in {prf:ref}`def-rooted-chain`.

1. Every element of $S_p$ is a commutator of two elements of $S_p$.
2. The group $S_p$ is not trivial, and it is contained in every nontrivial normal subgroup of $H_p$.
:::

:::{prf:proof}
A homeomorphism of $P$ belongs to $S_p$ if and only if its support is contained in the open set $U=P\setminus\{p\}$.

*Item (1).* Since $U\ne P$, {prf:ref}`prop-commutators-with-prescribed-support` shows that every homeomorphism supported in $U$ is a commutator of two homeomorphisms supported in $U$.

*Item (2).* By {prf:ref}`cor-growing-subcontinua` the set $U$ contains a nondegenerate subcontinuum $F$. It is a pseudo-arc ({prf:ref}`thm-pseudo-arc-subcontinua`(1)), so it has a homeomorphism that is not the identity ({prf:ref}`thm-pseudo-arc-homogeneous`(1)). By {prf:ref}`cor-supported-extension-preserves-larger-continua` this homeomorphism extends to a homeomorphism of $P$ supported in $U$. So $S_p$ is not trivial.

Let $J$ be a nontrivial normal subgroup of $H_p$, and let $s\in S_p$. Choose $g\in J$ and $z\in P$ with $g(z)\ne z$. By continuity $z$ has an open neighbourhood $V$ with $V\cap g(V)=\emptyset$. By (1) we have $s=[c,b]$ with $c,b\in S_p$. The union $K$ of the supports of $c$ and $b$ is a compact subset of $P\setminus\{p\}$. By {prf:ref}`lem-pseudo-arc-compression` there is $h\in H_p$ with $h(K)\subseteq V$. The homeomorphisms $c_1=hch^{-1}$ and $b_1=hbh^{-1}$ belong to $H_p$ and are supported in $V$. The homeomorphism $c_2=gc_1^{-1}g^{-1}$ is supported in $g(V)$, which is disjoint from $V$. So $c_2$ commutes with $b_1$. Put

$$
e=c_1gc_1^{-1}g^{-1}=c_1c_2 .
$$

As $J$ is normal in $H_p$ and $g\in J$, we have $e\in J$, and therefore $[e,b_1]=e\,(b_1e^{-1}b_1^{-1})\in J$. On the other hand

$$
[e,b_1]=c_1c_2b_1c_2^{-1}c_1^{-1}b_1^{-1}=c_1b_1c_1^{-1}b_1^{-1}=h[c,b]h^{-1}=hsh^{-1}.
$$

So $hsh^{-1}\in J$, and $s\in J$ because $J$ is normal in $H_p$.
:::

:::{prf:example} The germ-trivial subgroup is not simple
:label: ex-germ-trivial-subgroup-not-simple

Let $P$ be a pseudo-arc, $p\in P$, and $D$ a proper nondegenerate subcontinuum of $P$ that contains $p$. The group $M_D$ of all $h\in S_p$ with $h(x)=x$ for all $x\in D$ is a normal subgroup of $N_p$, and $\{\mathrm{id}\}\ne M_D\ne S_p$. So $S_p$ is not simple, although it is the least nontrivial normal subgroup of $H_p$.
:::

:::{prf:proof}
Let $h\in M_D$ and $n\in N_p$. Then $nhn^{-1}\in S_p$ by {prf:ref}`prop-rooted-chain-basic-properties`(4). For $x\in D$ we have $n^{-1}(x)\in D$, so $nhn^{-1}(x)=x$. Hence $M_D$ is normal in $N_p$.

Let $U$ be a nonempty open subset of $P$. By {prf:ref}`cor-growing-subcontinua` it contains a nondegenerate subcontinuum, which has a homeomorphism other than the identity by {prf:ref}`thm-pseudo-arc-subcontinua`(1) and {prf:ref}`thm-pseudo-arc-homogeneous`(1). By {prf:ref}`cor-supported-extension-preserves-larger-continua` the latter extends to a homeomorphism of $P$ supported in $U$. For $U=P\setminus D$ this gives an element of $M_D$ other than the identity. In the same way, the nonempty open subset $D\setminus\{p\}$ of the nondegenerate continuum $D$ contains a nondegenerate subcontinuum $F$, and a homeomorphism of $F$ other than the identity extends to a homeomorphism of $P$ supported in $P\setminus\{p\}$. This is an element of $S_p$ that does not belong to $M_D$.
:::

(sec-closed-normal-subgroups-point-stabiliser)=
## Closed normal subgroups

The next lemma concerns the image of the action on the rooted chain.

:::{prf:lemma} Normal subgroups of the increasing homeomorphisms
:label: lem-normal-subgroups-increasing-homeomorphisms

Let $J$ be a nontrivial normal subgroup of the group $\mathrm{Homeo}_+(I)$ of increasing homeomorphisms of $I$. If $0<t_1<\dots<t_m<1$ and $0<v_1<\dots<v_m<1$, there is $\gamma\in J$ with $\gamma(t_i)=v_i$ for $i=1,\dots,m$. In particular $J$ is dense in $\mathrm{Homeo}_+(I)$.
:::

:::{prf:proof}
Choose $\alpha\in J$ and $s\in(0,1)$ with $\alpha(s)\ne s$. Replacing $\alpha$ by its inverse if necessary, we may assume $\alpha(s)>s$. Let $c$ and $c'$ be numbers with $\max\{t_m,v_m\}<c<c'<1$. Choose $\tau\in\mathrm{Homeo}_+(I)$ with $\tau(s)=t_1$ and $\tau(\alpha(s))=c'$. Then $\alpha_1=\tau\alpha\tau^{-1}$ belongs to $J$, and $\alpha_1(t_i)\ge\alpha_1(t_1)=c'>c$ for all $i$. Choose $\sigma\in\mathrm{Homeo}_+(I)$ with $\sigma(t_i)=v_i$ for all $i$ and $\sigma(t)=t$ for $t\ge c$. Both choices are possible with piecewise linear maps. The homeomorphism $\gamma=(\sigma\alpha_1^{-1}\sigma^{-1})\alpha_1$ belongs to $J$. Since $\sigma^{-1}$ fixes $\alpha_1(t_i)$,

$$
\gamma(t_i)=\sigma\bigl(\alpha_1^{-1}(\alpha_1(t_i))\bigr)=\sigma(t_i)=v_i .
$$

Let $\beta\in\mathrm{Homeo}_+(I)$ and $\varepsilon>0$. As $\beta$ is uniformly continuous, there is $k\ge2$ with $\beta(i/k)-\beta((i-1)/k)<\varepsilon$ for $i=1,\dots,k$. Choose $\gamma\in J$ with $\gamma(i/k)=\beta(i/k)$ for $0<i<k$. On each interval $[(i-1)/k,i/k]$ both $\beta$ and $\gamma$ take values in $[\beta((i-1)/k),\beta(i/k)]$. So $\|\gamma-\beta\|<\varepsilon$.
:::

:::{prf:corollary} Closed normal subgroups of the stabiliser
:label: cor-closed-normal-subgroups-point-stabiliser

Let $P$ be a pseudo-arc and $p\in P$, with $H_p$ and $N_p$ as in {prf:ref}`def-rooted-chain`.

1. The groups $\{\mathrm{id}\}$, $N_p$, and $H_p$ are different from each other, and they are the only closed normal subgroups of $H_p$.
2. The commutator subgroup of $N_p$ is dense in $N_p$, and the commutator subgroup of $H_p$ is dense in $H_p$.
:::

:::{prf:proof}
*Item (1).* The three groups are closed and normal by {prf:ref}`prop-rooted-chain-basic-properties`(4). We have $N_p\ne\{\mathrm{id}\}$ because $N_p$ contains the nontrivial group $S_p$, and $N_p\ne H_p$ by {prf:ref}`thm-rooted-chain-action`(1). Let $J\ne\{\mathrm{id}\}$ be a closed normal subgroup of $H_p$. It contains $S_p$ by {prf:ref}`thm-germ-trivial-subgroup`(2), and so it contains $N_p$ by {prf:ref}`thm-rooted-chain-kernel-closure`. Let $J\ne N_p$. Fix a normalised Whitney map ({prf:ref}`lem-whitney-map-exists`). Since $\theta_p$ is surjective, $\theta_p(J)$ is a normal subgroup of $\mathrm{Homeo}_+(I)$, and it is not trivial. By {prf:ref}`lem-normal-subgroups-increasing-homeomorphisms` it is dense. As $J$ contains the kernel of $\theta_p$, the complement of $\theta_p(J)$ is the image of the open set $H_p\setminus J$, which is open by {prf:ref}`thm-rooted-chain-action`(1). So $\theta_p(J)$ is closed, hence $\theta_p(J)=\mathrm{Homeo}_+(I)$ and $J=H_p$.

*Item (2).* By {prf:ref}`thm-germ-trivial-subgroup`(1) the commutator subgroup of $N_p$ contains $S_p$, which is dense in $N_p$. The closure of the commutator subgroup of $H_p$ is a closed normal subgroup of $H_p$ that contains $S_p$. If it were $N_p$, the group $H_p/N_p$ would be abelian, but $\mathrm{Homeo}_+(I)$ is not. So it is $H_p$ by (1).
:::

(sec-involutions-point-stabiliser)=
## Involutions

:::{prf:proposition} Involutions generate a dense subgroup of the kernel
:label: prop-involutions-generate-kernel

Let $P$ be a pseudo-arc and $p\in P$, with $H_p$, $N_p$, and $S_p$ as in {prf:ref}`def-rooted-chain`. An involution is a homeomorphism $h$ with $h^2=\mathrm{id}$ ({prf:ref}`def-periodic-homeomorphism`).

1. Every element of finite order of $H_p$ belongs to $N_p$. So all groups $K$ with $N_p\subseteq K\subseteq H_p$ have the same involutions.
2. The group $N_p$ contains an involution whose only fixed point is $p$. In particular $S_p\ne N_p$.
3. The subgroup of $H_p$ that is generated by all involutions of $H_p$ is a normal subgroup of $H_p$. It contains $S_p$, and it is a dense subgroup of $N_p$.
:::

:::{prf:proof}
*Item (1).* The only element of finite order of $\mathrm{Homeo}_+(I)$ is the identity. Indeed, if $\rho(t)>t$, then $\rho^k(t)>\rho^{k-1}(t)>\dots>t$ for all $k\ge1$, and similarly if $\rho(t)<t$. So every element of finite order of $H_p$ is in the kernel $N_p$ of $\theta_p$, for any normalised Whitney map.

*Item (2).* By {prf:ref}`thm-pseudo-arc-involution`(1) there is a homeomorphism of $P$ of period two whose only fixed point is $p$. It is an involution in $H_p$, so it belongs to $N_p$ by (1). It is not the identity on a neighbourhood of $p$, because no neighbourhood of $p$ is equal to $\{p\}$. So it is not in $S_p$.

*Item (3).* Conjugates of involutions are involutions, so the subgroup $T$ generated by the involutions of $H_p$ is normal in $H_p$. It is contained in $N_p$ by (1), and it is not trivial by (2). So it contains $S_p$ by {prf:ref}`thm-germ-trivial-subgroup`(2), and it is dense in $N_p$ by {prf:ref}`thm-rooted-chain-kernel-closure`.
:::

(sec-finitely-many-levels)=
## Restriction to finitely many levels

Let $D$ be a nondegenerate subcontinuum of $P$ that contains $p$. Every element of $N_p$ maps $D$ onto $D$ and so permutes the composants of $D$. The composant of $p$ is mapped to itself, and $N_p$ permutes the others transitively by {prf:ref}`thm-rooted-chain-kernel-orbits`(1). The next proposition says that the permutations at finitely many levels can be prescribed independently of each other.

:::{prf:proposition} Independence of finitely many levels
:label: prop-restriction-to-finitely-many-levels

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with $(D_t)_{t\in I}$, $H_p$, $N_p$, and $\theta_p$ as in {prf:ref}`def-rooted-chain`. For $0<t\le1$ and $n\in N_p$ let $\pi_t(n)$ be the permutation $C\mapsto n(C)$ of the set of composants of $D_t$, and let $W_t=\{\pi_t(n):n\in N_p\}$, a group of permutations. Let $0<t_1<\dots<t_m\le1$.

1. The homomorphism $n\mapsto(\pi_{t_1}(n),\dots,\pi_{t_m}(n))$ from $N_p$ to $W_{t_1}\times\dots\times W_{t_m}$ is surjective.
2. Let $K$ be a normal subgroup of $H_p$ with $\theta_p(K)\ne\{\mathrm{id}\}$, and let $t_m<1$. The restriction of the homomorphism in (1) to $K\cap N_p$ is surjective.
:::

:::{prf:proof}
*Item (1).* Let $n_1,\dots,n_m\in N_p$. For each $i$ we construct $r_i\in N_p$ with $\pi_{t_i}(r_i)=\pi_{t_i}(n_i)$ and with $\pi_{t_l}(r_i)$ trivial for all $l\ne i$. Then the product $r_1r_2\cdots r_m$ is mapped to $(\pi_{t_1}(n_1),\dots,\pi_{t_m}(n_m))$, which proves the claim.

Put $t_0=0$ and choose $s$ with $t_{i-1}<s<t_i$. The restriction of $n_i^{-1}$ to $D_s$ belongs to the rooted-chain kernel of $D_s$ at $p$. By {prf:ref}`lem-rooted-chain-kernel-restriction`(1) it is the restriction of some $c\in N_p$ that maps every composant of $D_{t_i}$ onto itself, since $D_s\subsetneq D_{t_i}$. So $n_ic$ is the identity on $D_s$, and $\pi_{t_i}(n_ic)=\pi_{t_i}(n_i)$. If $t_i=1$, put $r_i=n_ic$. If $t_i<1$, apply {prf:ref}`lem-rooted-chain-kernel-restriction`(1) to the restriction of $n_ic$ to $D_{t_i}$. This gives $r_i\in N_p$ that agrees with $n_ic$ on $D_{t_i}$ and maps every composant of $D_t$ onto itself for all $t>t_i$.

In both cases $\pi_{t_i}(r_i)=\pi_{t_i}(n_i)$, and $\pi_{t_l}(r_i)$ is trivial for $l>i$. If $l<i$, then $D_{t_l}\subseteq D_{t_{i-1}}\subseteq D_s$, and $r_i$ is the identity on $D_s$. So $\pi_{t_l}(r_i)$ is trivial for $l<i$ too.

*Item (2).* Let $\sigma_i\in W_{t_i}$ for $i=1,\dots,m$. Choose numbers $0<v_1<\dots<v_m<1$ none of which is one of the numbers $t_1,\dots,t_m$. As $\theta_p$ is surjective ({prf:ref}`thm-rooted-chain-action`(1)), $\theta_p(K)$ is a nontrivial normal subgroup of $\mathrm{Homeo}_+(I)$. By {prf:ref}`lem-normal-subgroups-increasing-homeomorphisms` there is $k\in K$ with $\theta_p(k)(v_i)=t_i$ for all $i$, that is, $k(D_{v_i})=D_{t_i}$. By (1), applied to the $2m$ different levels $t_i$ and $v_i$, there is $n\in N_p$ such that $\pi_{t_i}(n)=\sigma_i^{-1}$ and $\pi_{v_i}(n)$ is trivial for all $i$.

Put $c=[k,n]=k(nk^{-1}n^{-1})$. Then $c\in K$ because $K$ is normal in $H_p$, and $c\in N_p$ because $c=(knk^{-1})n^{-1}$ and $N_p$ is normal in $H_p$. Let $C$ be a composant of $D_{t_i}$. Then $k^{-1}(C)$ is a composant of $D_{v_i}$, so $n$ maps it onto itself, and $knk^{-1}(C)=C$. Hence $\pi_{t_i}(knk^{-1})$ is trivial and $\pi_{t_i}(c)=\pi_{t_i}(n)^{-1}=\sigma_i$.
:::

% history

In a list of problems of continuum theory that Lewis published in 1983, the question of the structure of the collection of homeomorphisms that leave a given point of the pseudo-arc fixed is attributed to Jones (Problem 73, p. 378 of {cite}`Lewis1983Problems`). Lewis repeated it in the survey of 1991 (Question 9, p. 120 of {cite}`Lewis1991`). Some facts about these homeomorphisms were known. Bing proved in 1948 that a homeomorphism of the pseudo-arc can take two different points of one composant and a point of another composant to any three points in the same position (Theorem 14, pp. 740–741 of {cite}`Bing1948`). So the orbits of the stabiliser of a point are those of {prf:ref}`cor-orbits-of-point-stabiliser-pseudo-arc`. In 1951 Bing proved that for any two nondegenerate hereditarily indecomposable chainable continua there is a homeomorphism that takes two given points of different composants of one to two given points of different composants of the other (Theorem 1, p. 44 of {cite}`Bing1951Hereditarily`). In 1961 Lehner studied which homeomorphisms between closed subsets of the pseudo-arc with finitely many components extend to the whole space (Theorems 6 and 7, p. 369 of {cite}`Lehner1961`). In 1963 Jones sketched the construction of a homeomorphism of the pseudo-arc of period two with exactly one fixed point, and a conjugation that makes any given point the fixed point (p. 73 of {cite}`Jones1963`). In 1979 Lewis observed that a homeomorphism that is the identity on a nonempty open set $U$ maps every subcontinuum that meets the closure of $U$ onto itself (p. 364 of {cite}`Lewis1979`), and constructed such homeomorphisms that are not the identity (Theorem 8, p. 372 of {cite}`Lewis1979`). In the terms of this page, the group $S_p$ is contained in $N_p$, and it is not trivial.

Uspenskij remarked in 2000 that the subcontinua of the pseudo-arc that contain $p$ form a maximal chain of closed sets and that the stabiliser of $p$ maps this chain onto itself (Remark 2.4, p. 305 of {cite}`Uspenskij2000`). The remark motivated the question whether the pseudo-arc is the universal minimal flow of its homeomorphism group (Question 1.3, p. 303 of {cite}`Uspenskij2000`). In work on Banach spaces of continuous functions, Kawamura showed in 2005 that if $f$ and $g$ are continuous functions from the pseudo-arc onto $[0,1]$ that vanish at $p$, there are homeomorphisms $h$ that fix $p$ for which $g\circ h$ is arbitrarily close to $f$ (Section 2, p. 4 of {cite}`Kawamura2005`). Approximations of this kind are the means by which the action on the rooted chain is computed here.

The results on the rooted chain come from three preprints of Codenotti and Lupini posted on Zenodo in 2026, on the normal subgroups of the point stabilisers {cite:p}`CodenottiLupiniNormal2026`, on the reconstruction of the pseudo-arc from them {cite:p}`CodenottiLupiniReconstruction2026`, and on the universal minimal flow {cite:p}`CodenottiLupiniMinimal2026`. They have not been refereed. All three contain a proof of {prf:ref}`thm-rooted-chain-action`(1) (Proposition C.2 of {cite}`CodenottiLupiniNormal2026`; Lemma 2 of {cite}`CodenottiLupiniReconstruction2026`; Lemma 2.4 of {cite}`CodenottiLupiniMinimal2026`), and the second proves the statement with a second fixed point outside the composant of $p$. The orbits of the kernel, the lemma on compression, and the statement that the involutions generate a dense subgroup of the kernel are from the second preprint (Proposition 8 and Lemmas 15 and 19 of {cite}`CodenottiLupiniReconstruction2026`), and the independence of finitely many levels is from the first (Proposition 4.5 of {cite}`CodenottiLupiniNormal2026`). The first two contain {prf:ref}`thm-rooted-chain-kernel-closure` and {prf:ref}`thm-germ-trivial-subgroup` (Proposition F.2 and Corollary 6.6 of {cite}`CodenottiLupiniNormal2026`; Proposition 14 and Lemma 11 of {cite}`CodenottiLupiniReconstruction2026`). The proof of {prf:ref}`thm-rooted-chain-kernel-closure` given here uses the decompositions of the second preprint and the approximation on each of their members, which is in the first two preprints. It replaces the patching of these approximations by the interpolation theorem for decompositions into pseudo-arcs ({prf:ref}`thm-fibre-interpolation`). The first two preprints present their results as partial answers to the question of Jones.

Fine and Schweigert determined in 1955 all normal subgroups of the group of increasing homeomorphisms of the interval. Besides the trivial group and the whole group, they are the group of the homeomorphisms that are the identity near $0$, the group of those that are the identity near $1$, and the intersection of these two groups (Theorem 14, p. 247 of {cite}`FineSchweigert1955`). So every nontrivial normal subgroup contains this intersection, and {prf:ref}`lem-normal-subgroups-increasing-homeomorphisms` follows. The proof given here is direct and does not use their classification.
