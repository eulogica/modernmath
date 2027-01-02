(sec-reconstruction-of-the-pseudo-arc-from-point-stabilisers)=
# Reconstruction of the pseudo-arc from point stabilisers

The stabiliser of a point of the pseudo-arc determines, as an abstract group, the pseudo-arc and the point. The same is true for every group that lies between the stabiliser and the kernel of its action on the chain of subcontinua that contain the point. So every isomorphism between two such groups is conjugation by a homeomorphism, and the groups are classified, up to isomorphism, by the conjugacy classes of the subgroups of the group of increasing homeomorphisms of the interval.

This page contains

1. a theorem on locally moving groups of homeomorphisms, with a complete proof: an isomorphism between two such groups is induced by an isomorphism of the Boolean algebras of regular open sets ({prf:ref}`thm-rubin-locally-moving`), and by a closed relation between the points when the spaces are compact and metrizable ({prf:ref}`lem-point-relation-of-an-isomorphism`);
2. the reconstruction theorem for the groups between the rooted-chain kernel $N_p$ and the stabiliser $H_p$ of a point $p$ of a pseudo-arc ({prf:ref}`thm-reconstruction-above-the-rooted-chain-kernel`);
3. the correspondence of these groups with the subgroups of the group $\mathrm{Homeo}_+(I)$ of increasing homeomorphisms of the interval, their isomorphisms, and their automorphism groups ({prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel` and Corollaries {prf:ref}`cor-automorphisms-of-the-rooted-chain-kernel` and {prf:ref}`cor-automorphism-tower-above-the-rooted-chain-kernel`);
4. the theorem that every homomorphism from $\mathrm{Homeo}_+(I)$ to a separable topological group is continuous, with a complete proof ({prf:ref}`thm-automatic-continuity-interval-homeomorphisms`), the theorem that the homeomorphism group of a pseudo-arc contains no continuum with more than one point ({prf:ref}`prop-continua-in-the-homeomorphism-group-of-the-pseudo-arc`), and the consequence that every homomorphism from $\mathrm{Homeo}_+(I)$ to this group is trivial ({prf:ref}`thm-no-section-of-the-rooted-chain-action`);
5. the continuous homomorphisms from the groups between $N_p$ and $H_p$ to torsion-free groups and to Lie groups, which are trivial on $N_p$ ({prf:ref}`prop-torsion-free-quotients-above-the-rooted-chain-kernel` and {prf:ref}`thm-homomorphisms-to-groups-without-small-subgroups`);
6. the closed derived series of these groups ({prf:ref}`thm-closed-derived-series-above-the-rooted-chain-kernel`).

In this page $I$ is the interval $[0,1]$, and $\mathrm{Homeo}(X)$ is the group of homeomorphisms of a topological space $X$. If $X$ is compact and metrizable, it has the topology of uniform convergence and is a Polish group ({prf:ref}`def-homeomorphism-group`). The identity map, or the neutral element of a group, is denoted by $1$. Products $gh$ of homeomorphisms are compositions, $[g,h]=ghg^{-1}h^{-1}$, and $C_G(A)$ is the centraliser of a subset $A$ in a group $G$. For a pseudo-arc $P$ and $p\in P$ the groups $S_p\subseteq N_p\subseteq H_p\subseteq\mathrm{Homeo}(P)$, the homomorphism $\theta_p\colon H_p\to\mathrm{Homeo}_+(I)$ with kernel $N_p$, and the subcontinua $[p,x]$ are those of {prf:ref}`def-rooted-chain`. The homomorphism $\theta_p$ depends on a normalised Whitney map on $\mathcal{C}(P)$. For every pseudo-arc $P$ we fix one such map $w_P$ ({prf:ref}`lem-whitney-map-exists`), and $\theta_p$ is always formed with $w_P$. The choice does not matter for the results. Another normalised Whitney map $w'$ gives another parametrisation of the same rooted chain $(D_t)_{t\in I}$, and by {prf:ref}`prop-rooted-chain-basic-properties`(3) it replaces $\theta_p$ by $h\mapsto\sigma\circ\theta_p(h)\circ\sigma^{-1}$, where $\sigma\in\mathrm{Homeo}_+(I)$ is the map $\sigma(t)=w'(D_t)$. The groups $S_p$, $N_p$, and $H_p$ and the subcontinua $[p,x]$ do not depend on the map. For two points $y$ and $z$ of $P$ the least subcontinuum that contains $y$ and $z$ is denoted by $[y,z]$; it exists by {prf:ref}`prop-hereditarily-indecomposable`(1) and {prf:ref}`prop-nested-continua`.

(sec-locally-moving-groups)=
## Locally moving groups

:::{prf:definition} Locally moving groups
:label: def-locally-moving-group

Let $X$ be a Hausdorff space and $G$ a subgroup of $\mathrm{Homeo}(X)$. The *moved set* of $g\in\mathrm{Homeo}(X)$ is the open set $\mathrm{mov}(g)=\{x\in X:g(x)\ne x\}$. For an open set $V\subseteq X$ let $G[V]$ be the subgroup of all $g\in G$ with $g(x)=x$ for all $x\in X\setminus V$. The group $G$ is *locally moving* on $X$ if $G[V]\ne\{1\}$ for every nonempty open set $V\subseteq X$.
:::

Two homeomorphisms with disjoint moved sets commute, and $\mathrm{mov}(hgh^{-1})=h(\mathrm{mov}(g))$. A group that contains a locally moving group is locally moving. Nothing is asked about the orbits of $G$: a locally moving group may fix many points.

:::{prf:lemma} First properties of locally moving groups
:label: lem-locally-moving-groups

Let $X$ be a Hausdorff space and $G$ a locally moving group on $X$.

1. Let $V$ be a nonempty open subset of $X$ and $n\ge1$. There are $h\in G[V]$ and a nonempty open set $W\subseteq V$ such that $W,h(W),\dots,h^n(W)$ are pairwise disjoint. In particular $h^n\ne1$.
2. For regular open subsets $U$ and $V$ of $X$ we have $G[U]\subseteq G[V]$ if and only if $U\subseteq V$.
3. The only homeomorphism of $X$ that commutes with all elements of $G$ is the identity.
:::

:::{prf:proof}
(1) We use induction on $n$. For $n=1$ take $h\in G[V]$ with $h\ne1$ and a point $x$ with $h(x)\ne x$. Then $x\in V$, and a sufficiently small open set $W$ with $x\in W\subseteq V$ satisfies $W\cap h(W)=\emptyset$. Suppose that $h$ and $W$ have the property for some $n\ge1$.

If $h^{n+1}(x)\ne x$ for some $x\in W$, choose an open set $W'$ with $x\in W'\subseteq W$ and $W'\cap h^{n+1}(W')=\emptyset$. The sets $W',\dots,h^n(W')$ are pairwise disjoint. Applying $h$, we see that $h(W'),\dots,h^{n+1}(W')$ are pairwise disjoint too. So $h$ and $W'$ have the property for $n+1$.

Suppose now that $h^{n+1}(x)=x$ for all $x\in W$. Take $k\in G[W]$ with $k\ne1$ and a nonempty open set $W'\subseteq W$ with $W'\cap k(W')=\emptyset$, and let $h'=kh\in G[V]$. Let $x\in W$. For $1\le i\le n$ the point $h^i(x)$ does not lie in $W$, so it is fixed by $k$. Hence $(h')^i(x)=h^i(x)$ for $i\le n$, and $(h')^{n+1}(x)=k(h^{n+1}(x))=k(x)$. So the sets $(h')^i(W')=h^i(W')$ for $0\le i\le n$ are contained in the pairwise disjoint sets $h^i(W)$, and $(h')^{n+1}(W')=k(W')$ is contained in $W$ and disjoint from $W'$. All these sets are pairwise disjoint.

(2) If $U\subseteq V$, then $G[U]\subseteq G[V]$. Let $U\not\subseteq V$. Then $U\not\subseteq\overline{V}$, since otherwise $U\subseteq\operatorname{int}(\overline{V})=V$. So $U\setminus\overline{V}$ is a nonempty open set, and there is $g\in G[U\setminus\overline{V}]$ with $g\ne1$. Then $g\in G[U]$ and $g\notin G[V]$.

(3) Let $v\in\mathrm{Homeo}(X)$ and $v(x)\ne x$. Choose an open set $V\ni x$ with $v(V)\cap V=\emptyset$ and $g\in G[V]$ with $g\ne1$. The moved set of $vgv^{-1}$ is contained in $v(V)$ and is not empty, so $vgv^{-1}\ne g$.
:::

The next lemma expresses in the language of groups that the moved sets of two elements are disjoint, up to the passage to a power.

:::{prf:lemma} Moved sets and commutators
:label: lem-moved-sets-and-commutators

Let $X$ be a Hausdorff space and $G$ a locally moving group on $X$. For $f\in G$ let $D(f)$ be the set of all $g\in G$ with the following property: for every $h\in G$ with $fh\ne hf$ there are $f_1,f_2\in C_G(\{g\})$ such that the element $[f_1,[f_2,h]]$ belongs to $C_G(\{g\})$ and is not $1$.

1. If $\mathrm{mov}(f)\cap\mathrm{mov}(g)=\emptyset$, then $g\in D(f)$.
2. If $g\in D(f)$, then $\mathrm{mov}(f)\cap\mathrm{mov}(g^{12})=\emptyset$.
3. Let $r(f)=\operatorname{int}(\overline{\mathrm{mov}(f)})$. Then $C_G(\{g^{12}:g\in D(f)\})=G[r(f)]$.
:::

:::{prf:proof}
(1) Let $h\in G$ with $fh\ne hf$. Then $\mathrm{mov}(f)\cap\mathrm{mov}(h)\ne\emptyset$, since homeomorphisms with disjoint moved sets commute. Choose a point $x$ in this intersection and an open set $V$ with $x\in V\subseteq\mathrm{mov}(f)$ and $h(V)\cap V=\emptyset$. Choose $f_2\in G[V]$ with $f_2\ne1$, then a nonempty open set $W\subseteq V$ with $f_2(W)\cap W=\emptyset$, and then $f_1\in G[W]$ with $f_1\ne1$. Since $V$ is disjoint from $\mathrm{mov}(g)$, all elements of $G[V]$ commute with $g$, in particular $f_1$ and $f_2$.

Let $k=[f_2,h]=f_2\cdot hf_2^{-1}h^{-1}$. The moved set of $hf_2^{-1}h^{-1}$ is contained in $h(V)$, so $k(y)=f_2(y)$ for all $y\in V$. Now $[f_1,k]=f_1\cdot kf_1^{-1}k^{-1}$, and the moved set of $kf_1^{-1}k^{-1}$ is contained in $k(W)=f_2(W)$, which is disjoint from $W$. So $[f_1,k]$ agrees with $f_1$ on $W$, hence it is not $1$, and its moved set is contained in $W\cup f_2(W)\subseteq V$. So $[f_1,k]\in G[V]$ commutes with $g$.

(2) Suppose that $x\in\mathrm{mov}(f)\cap\mathrm{mov}(g^{12})$. The points $x,g(x),\dots,g^4(x)$ are different from each other: if $g^i(x)=g^j(x)$ with $0\le i<j\le4$, then $g^{j-i}(x)=x$, and $g^{12}(x)=x$ because $j-i$ divides $12$. So there is an open set $V\ni x$ such that $V,g(V),\dots,g^4(V)$ are pairwise disjoint and $f(V)\cap V=\emptyset$. Take $h\in G[V]$ with $h\ne1$. The moved set of $fhf^{-1}$ is contained in $f(V)$ and is not empty, so $fhf^{-1}\ne h$. Since $g\in D(f)$, there are $f_1,f_2\in C_G(\{g\})$ such that $k=[f_1,[f_2,h]]$ commutes with $g$ and is not $1$. The moved set of $c=[f_2,h]=f_2hf_2^{-1}\cdot h^{-1}$ is contained in $f_2(V)\cup V$, and $k=f_1cf_1^{-1}\cdot c^{-1}$. So

$$
\mathrm{mov}(k)\subseteq V\cup f_1(V)\cup f_2(V)\cup f_1f_2(V).
$$

Let $y\in\mathrm{mov}(k)$. Since $k$ and $g$ commute, the five points $y,g(y),\dots,g^4(y)$ belong to $\mathrm{mov}(k)$. By the pigeonhole principle there are $0\le i<j\le4$ and $u\in\{1,f_1,f_2,f_1f_2\}$ such that $g^i(y)$ and $g^j(y)$ belong to $u(V)$. Since $u$ commutes with $g$, the point $z=u^{-1}(y)$ satisfies $g^i(z)\in V$ and $g^j(z)\in V$. So $g^j(z)=g^{j-i}(g^i(z))$ belongs to $V\cap g^{j-i}(V)$, which is empty, a contradiction.

(3) Let $h\in G[r(f)]$ and $g\in D(f)$. By (2) the open set $\mathrm{mov}(g^{12})$ is disjoint from $\mathrm{mov}(f)$, hence from its closure and from $r(f)$. So $h$ and $g^{12}$ have disjoint moved sets and commute.

Conversely, let $h\in G$ with $h\notin G[r(f)]$. The open set $\mathrm{mov}(h)$ is not contained in $\overline{\mathrm{mov}(f)}$, since otherwise it would be contained in the interior $r(f)$. So there is a nonempty open set $V\subseteq\mathrm{mov}(h)\setminus\overline{\mathrm{mov}(f)}$ with $h(V)\cap V=\emptyset$. By {prf:ref}`lem-locally-moving-groups`(1) there is $g\in G[V]$ with $g^{12}\ne1$. By (1) we have $g\in D(f)$. The moved set of $hg^{12}h^{-1}$ is contained in $h(V)$ and is not empty, so $hg^{12}h^{-1}\ne g^{12}$, and $h$ does not centralise $\{g^{12}:g\in D(f)\}$.
:::

:::{prf:theorem} Reconstruction of the regular open sets
:label: thm-rubin-locally-moving

Let $X$ and $Y$ be Hausdorff spaces, $G$ a locally moving group on $X$, and $H$ a locally moving group on $Y$. Let $\mathrm{RO}(X)$ and $\mathrm{RO}(Y)$ be the complete Boolean algebras of regular open sets. For every isomorphism $\alpha\colon G\to H$ of abstract groups there is exactly one isomorphism $\beta\colon\mathrm{RO}(X)\to\mathrm{RO}(Y)$ of Boolean algebras such that

$$
\beta(g(U))=\alpha(g)(\beta(U))\qquad(g\in G,\ U\in\mathrm{RO}(X)).
$$
:::

:::{prf:proof}
For $f\in G$ or $f\in H$ let $D(f)$ and $r(f)=\operatorname{int}(\overline{\mathrm{mov}(f)})$ be as in {prf:ref}`lem-moved-sets-and-commutators`. The set $r(f)$ is regular open. Let $\mathcal{B}_X=\{r(f):f\in G\}$ and $\mathcal{B}_Y=\{r(f):f\in H\}$.

The set $D(f)$ is defined by the multiplication of $G$. So $\alpha(D(f))=D(\alpha(f))$ for $f\in G$, and {prf:ref}`lem-moved-sets-and-commutators`(3) gives $\alpha(G[r(f)])=H[r(\alpha(f))]$. By {prf:ref}`lem-locally-moving-groups`(2), for $f,f'\in G$ we have $r(f)\subseteq r(f')$ if and only if $G[r(f)]\subseteq G[r(f')]$, if and only if $H[r(\alpha(f))]\subseteq H[r(\alpha(f'))]$, if and only if $r(\alpha(f))\subseteq r(\alpha(f'))$. So $\beta_0(r(f))=r(\alpha(f))$ defines an order isomorphism $\beta_0\colon\mathcal{B}_X\to\mathcal{B}_Y$, and $\beta_0(\emptyset)=\emptyset$.

*Every $U\in\mathrm{RO}(X)$ is the supremum of the $B\in\mathcal{B}_X$ with $B\subseteq U$.* If $U\ne\emptyset$, there is $f\in G[U]$ with $f\ne1$, and then $\emptyset\ne r(f)\subseteq\operatorname{int}(\overline{U})=U$. So every nonempty regular open set contains a nonempty member of $\mathcal{B}_X$. Let $U'$ be the supremum of the $B\in\mathcal{B}_X$ with $B\subseteq U$. If $U'\ne U$, the regular open set $U\setminus\overline{U'}$ is not empty, and it contains a nonempty $B\in\mathcal{B}_X$. Then $B\subseteq U$, so $B\subseteq U'$, a contradiction. The same holds for $Y$.

For $U\in\mathrm{RO}(X)$ let $\beta(U)$ be the supremum in $\mathrm{RO}(Y)$ of the sets $\beta_0(B)$ with $B\in\mathcal{B}_X$ and $B\subseteq U$.

*For $B\in\mathcal{B}_X$ and $U\in\mathrm{RO}(X)$ we have $B\subseteq U$ if and only if $\beta_0(B)\subseteq\beta(U)$.* One direction is clear. Let $B\not\subseteq U$. Then $B\setminus\overline{U}$ is a nonempty regular open set. Let $B'\in\mathcal{B}_X$ be a nonempty subset of it. Let $B''\in\mathcal{B}_X$ with $B''\subseteq U$. If $\beta_0(B')\cap\beta_0(B'')$ were not empty, it would contain a nonempty member $\beta_0(C)$ of $\mathcal{B}_Y$, and then $C$ would be a nonempty subset of $B'\cap B''=\emptyset$. So the open set $\beta_0(B')$ is disjoint from the union of all these sets $\beta_0(B'')$, and hence from the interior $\beta(U)$ of its closure. Since $\emptyset\ne\beta_0(B')\subseteq\beta_0(B)$, the set $\beta_0(B)$ is not contained in $\beta(U)$.

For $U,V\in\mathrm{RO}(X)$ it follows that $U\subseteq V$ if and only if $\beta(U)\subseteq\beta(V)$: if $\beta(U)\subseteq\beta(V)$, then every $B\in\mathcal{B}_X$ with $B\subseteq U$ is contained in $V$, and so is their supremum $U$. The map $\beta$ is surjective. Indeed, for $W\in\mathrm{RO}(Y)$ let $U$ be the supremum of the sets $\beta_0^{-1}(C)$ with $C\in\mathcal{B}_Y$ and $C\subseteq W$. By the claim, applied to $\beta_0^{-1}$, we have $\beta_0^{-1}(C)\subseteq U$ if and only if $C\subseteq W$. So $\beta(U)$ is the supremum of the $C\in\mathcal{B}_Y$ with $C\subseteq W$, which is $W$. So $\beta$ is an order isomorphism, hence an isomorphism of Boolean algebras, and it extends $\beta_0$. An order isomorphism that extends $\beta_0$ is determined by $\beta_0$, because every element of $\mathrm{RO}(X)$ is a supremum of members of $\mathcal{B}_X$.

For $g,f\in G$ we have $r(gfg^{-1})=g(r(f))$, so

$$
\beta_0(g(r(f)))=r(\alpha(g)\alpha(f)\alpha(g)^{-1})=\alpha(g)(\beta_0(r(f))).
$$

Hence $U\mapsto\alpha(g)^{-1}(\beta(g(U)))$ is an order isomorphism that extends $\beta_0$, and it is equal to $\beta$.

*Uniqueness.* Let $\beta'$ be another isomorphism with the stated property. Then $\gamma=\beta^{-1}\beta'$ is an automorphism of $\mathrm{RO}(X)$ with $\gamma(g(U))=g(\gamma(U))$ for all $g\in G$ and $U\in\mathrm{RO}(X)$, and $\gamma^{-1}$ has the same property. Suppose that $\gamma\ne1$. Then one of $\gamma$ and $\gamma^{-1}$, which we call $\delta$, has an element $U\in\mathrm{RO}(X)$ with $U\not\subseteq\delta(U)$: if $\gamma(U)\ne U$ and $U\subseteq\gamma(U)$, then $\gamma(U)\not\subseteq U=\gamma^{-1}(\gamma(U))$. The regular open set $V=U\setminus\overline{\delta(U)}$ is not empty, and $\delta(V)\subseteq\delta(U)$ is disjoint from $V$. Take $f\in G[V]$ with $f\ne1$ and a nonempty open set $W_0\subseteq V$ with $f(W_0)\cap W_0=\emptyset$, and let $W=\operatorname{int}(\overline{W_0})\subseteq V$. The regular open sets $W$ and $f(W)=\operatorname{int}(\overline{f(W_0)})$ are disjoint, because $W_0$ and $f(W_0)$ are disjoint open sets. On the other hand $\delta(W)\subseteq\delta(V)$ is disjoint from $V$, so $\delta(f(W))=f(\delta(W))=\delta(W)$ and $f(W)=W$. This is a contradiction, since $W\ne\emptyset$.
:::

:::{prf:lemma} The relation between the points
:label: lem-point-relation-of-an-isomorphism

Let $X$ and $Y$ be nonempty compact metrizable spaces, $G$ a locally moving group on $X$, $H$ a locally moving group on $Y$, $\alpha\colon G\to H$ an isomorphism of abstract groups, and $\beta\colon\mathrm{RO}(X)\to\mathrm{RO}(Y)$ the isomorphism of {prf:ref}`thm-rubin-locally-moving`. Let $R$ be the set of all $(x,y)\in X\times Y$ such that $\beta(U)\cap V\ne\emptyset$ for all regular open sets $U\subseteq X$ and $V\subseteq Y$ with $x\in U$ and $y\in V$. For $x\in X$ let $R(x)=\{y\in Y:(x,y)\in R\}$.

1. The set $R$ is closed in $X\times Y$. The set $\{(y,x):(x,y)\in R\}$ is obtained from $\alpha^{-1}$ in the same way as $R$ from $\alpha$. For $g\in G$ and $x\in X$ we have $R(g(x))=\alpha(g)(R(x))$.
2. For every $x\in X$ the set $R(x)$ is the intersection of the sets $\overline{\beta(U)}$, where $U$ runs through the regular open sets with $x\in U$. It is compact and not empty.
3. The set $X_0$ of all $x\in X$ for which $R(x)$ has exactly one element is comeagre in $X$, and $\bigcup_{x\in X_0}R(x)$ is dense in $Y$.
4. If $U$ is a regular open subset of $X$ and $g\in G$ is the identity on $U$, then $\alpha(g)$ is the identity on $\overline{\beta(U)}$. In particular, if $g$ is the identity on a neighbourhood of a point $x$, then $\alpha(g)$ is the identity on $R(x)$.
:::

:::{prf:proof}
In a compact metrizable space the regular open sets form a base: if $O$ is open and $x\in O$, there is an open set $O'\ni x$ with $\overline{O'}\subseteq O$, and then $x\in\operatorname{int}(\overline{O'})\subseteq O$. Two regular open sets $U$ and $U'$ are disjoint if and only if $\beta(U)$ and $\beta(U')$ are disjoint, since $\beta$ is an isomorphism and the meet of two regular open sets is their intersection.

(1) If $(x,y)\notin R$, there are regular open sets $U\ni x$ and $V\ni y$ with $\beta(U)\cap V=\emptyset$, and then $(U\times V)\cap R=\emptyset$. So $R$ is closed. The isomorphism of {prf:ref}`thm-rubin-locally-moving` for $\alpha^{-1}$ is $\beta^{-1}$, and $\beta(U)\cap V\ne\emptyset$ if and only if $U\cap\beta^{-1}(V)\ne\emptyset$. This is the second claim. The third one follows from $\beta(g(U))=\alpha(g)(\beta(U))$.

(2) Since the regular open sets form a base of $Y$, a point $y$ belongs to $R(x)$ if and only if it belongs to $\overline{\beta(U)}$ for every regular open $U\ni x$. For two such sets $U$ and $U'$ we have $\beta(U)\cap\beta(U')=\beta(U\cap U')\ne\emptyset$. So the compact sets $\overline{\beta(U)}$ have the finite intersection property, and $R(x)\ne\emptyset$.

(3) Fix a metric on $Y$. For $n\ge1$ let $X_n$ be the set of all $x\in X$ that belong to some regular open set $U$ such that the diameter of $\beta(U)$ is less than $1/n$. This set is open. It is dense: if $U'$ is a nonempty regular open subset of $X$, there is a nonempty regular open set $V\subseteq\beta(U')$ of diameter less than $1/n$, and the nonempty set $\beta^{-1}(V)$ is contained in $U'\cap X_n$. By (2) the set $R(x)$ has diameter at most $1/n$ for $x\in X_n$. So $\bigcap_nX_n\subseteq X_0$, and $X_0$ is comeagre. Let $V$ be a nonempty open subset of $Y$. Choose a nonempty regular open set $V'$ with $\overline{V'}\subseteq V$. By the Baire category theorem there is $x\in X_0\cap\beta^{-1}(V')$, and $R(x)\subseteq\overline{V'}\subseteq V$ by (2).

(4) Suppose that $\alpha(g)(y)\ne y$ for some $y\in\overline{\beta(U)}$. Then $\alpha(g)$ moves some point of the open set $\beta(U)$, and there is a nonempty regular open set $V\subseteq\beta(U)$ with $\alpha(g)(V)\cap V=\emptyset$. The set $W=\beta^{-1}(V)$ is a nonempty subset of $U$, so $g(W)=W$ and $\alpha(g)(V)=\beta(g(W))=V$, a contradiction. The second claim follows from the first and (2), since the point $x$ has a regular open neighbourhood on which $g$ is the identity.
:::

(sec-reconstruction-theorem-above-the-rooted-chain-kernel)=
## The reconstruction theorem

:::{prf:lemma} The germ-trivial subgroup is locally moving
:label: lem-germ-trivial-subgroup-locally-moving

Let $P$ be a pseudo-arc and $p\in P$. Every subgroup of $\mathrm{Homeo}(P)$ that contains $S_p$ is locally moving on $P$. In particular every group $K$ with $N_p\subseteq K\subseteq H_p$ is locally moving on $P$.
:::

:::{prf:proof}
Let $V$ be a nonempty open subset of $P$. Since $P$ has no isolated points, $V\setminus\{p\}$ is a nonempty open set. By {prf:ref}`cor-growing-subcontinua` it contains a nondegenerate subcontinuum $C$, which is a proper subcontinuum of $P$. Let $x$ and $y$ be different points of $C$. By {prf:ref}`prop-motion-away-from-a-closed-set`, applied to $C$ and the closed set $(P\setminus V)\cup\{p\}$, there is $h\in\mathrm{Homeo}(P)$ with $h(x)=y$ that is supported in $V\setminus\{p\}$ ({prf:ref}`def-support-of-a-homeomorphism`). Since the support is closed and does not contain $p$, the homeomorphism $h$ is the identity on a neighbourhood of $p$. So $h\in S_p$, $h\ne1$, and $h$ fixes all points of $P\setminus V$. The last claim follows from $S_p\subseteq N_p$ ({prf:ref}`prop-rooted-chain-basic-properties`(4)).
:::

:::{prf:theorem} Reconstruction above the rooted-chain kernel
:label: thm-reconstruction-above-the-rooted-chain-kernel

Let $P$ and $P'$ be pseudo-arcs, $p\in P$, and $p'\in P'$. Let $K$ and $K'$ be groups with $N_p\subseteq K\subseteq H_p$ and $N_{p'}\subseteq K'\subseteq H_{p'}$, and let $\alpha\colon K\to K'$ be an isomorphism of abstract groups. Then there is exactly one homeomorphism $u\colon P\to P'$ such that

$$
\alpha(g)=ugu^{-1}\qquad\text{for all }g\in K.
$$

Moreover $u(p)=p'$. In particular $\alpha$ is a homeomorphism, $\alpha(N_p)=N_{p'}$, and $uH_pu^{-1}=H_{p'}$.
:::

:::{prf:proof}
There is a homeomorphism $v\colon P'\to P$ with $v(p')=p$, by {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`. By {prf:ref}`prop-rooted-chain-basic-properties`(5) it is enough to prove the theorem for $K$, $vK'v^{-1}$, and $g\mapsto v\alpha(g)v^{-1}$. So we assume that $P'=P$ and $p'=p$, and we write $S=S_p$, $N=N_p$, and $H=H_p$.

By {prf:ref}`lem-germ-trivial-subgroup-locally-moving` the groups $K$ and $K'$ are locally moving on $P$. Let $\beta$ and $R\subseteq P\times P$ be as in {prf:ref}`thm-rubin-locally-moving` and {prf:ref}`lem-point-relation-of-an-isomorphism`, and for $y\in P$ let $R^{-1}(y)=\{x\in P:(x,y)\in R\}$. By {prf:ref}`lem-point-relation-of-an-isomorphism`(1) everything that we prove about $\alpha$ and $R$ holds also for $\alpha^{-1}$ and the sets $R^{-1}(y)$. We show that $R$ is the graph of a homeomorphism.

*Step 1: $\alpha(N)=N$, and $\alpha|_N\colon N\to N$ is a homeomorphism.* For $n,h\in\mathrm{Homeo}(P)$ let $(n\times h)(x,y)=(n(x),h(y))$. The set

$$
L=\{(n,h)\in N\times H:(n\times h)(R)=R\}
$$

is a subgroup of $N\times H$, which is a Polish group ({prf:ref}`prop-rooted-chain-basic-properties`(4) and {prf:ref}`prop-products`). It is closed: if $(n_j,h_j)\in L$ converges to $(n,h)$, then $(n\times h)(R)\subseteq R$, since $R$ is closed, and the same argument for the inverses gives equality. So $L$ is a Polish group ({prf:ref}`prop-closed-subgroups`). By {prf:ref}`lem-point-relation-of-an-isomorphism`(1) we have $(n,\alpha(n))\in L$ for $n\in N$. Let $(1,h)\in L$. If $R(x)$ has exactly one element $y$, then $(x,h(y))\in R$, so $h(y)=y$. By {prf:ref}`lem-point-relation-of-an-isomorphism`(3) such points $y$ are dense in $P$, so $h=1$. Now let $(n,h)\in L$. Then $(1,\alpha(n)^{-1}h)\in L$, so $h=\alpha(n)$. We have shown that $L$ is the graph of $\alpha|_N$. The projection $L\to N$ is a continuous bijective homomorphism of Polish groups, so its inverse is continuous ({prf:ref}`cor-open-mapping`). Hence $\alpha|_N\colon N\to H$ is continuous.

Let $J$ be the subgroup of $H$ that is generated by all involutions of $H$. By {prf:ref}`prop-involutions-generate-kernel`, $J$ is a dense subgroup of $N$, and the involutions of $K$ and those of $K'$ are all the involutions of $H$. Since $\alpha$ maps the involutions of $K$ onto the involutions of $K'$, we have $\alpha(J)=J$. By continuity $\alpha(N)\subseteq\overline{\alpha(J)}=\overline{J}=N$. The same argument for $\alpha^{-1}$ gives $\alpha^{-1}(N)\subseteq N$, so $\alpha(N)=N$, and $\alpha^{-1}|_N$ is continuous too.

*Step 2: $R(p)=\{p\}$ and $R^{-1}(p)=\{p\}$.* Let $g\in S$. Then $g$ is the identity on a neighbourhood of $p$, and by {prf:ref}`lem-point-relation-of-an-isomorphism`(4) the map $\alpha(g)$ fixes every point of $R(p)$. By {prf:ref}`thm-rooted-chain-kernel-closure` and Step 1, $\alpha(S)$ is dense in $N$. So all elements of $N$ fix every point of $R(p)$. Since $p$ is the only point that is fixed by all elements of $N$ ({prf:ref}`thm-rooted-chain-kernel-orbits`(2)) and $R(p)\ne\emptyset$, we have $R(p)=\{p\}$. The second equality is the same statement for $\alpha^{-1}$.

*Step 3: for every $x\in P$ the set $R(x)$ is connected.* By Step 2 we can assume $x\ne p$, and then $p\notin R(x)$. It is enough to show that $[y,z]\subseteq R(x)$ for any two different points $y$ and $z$ of $R(x)$. Let $D=[y,z]$. No proper subcontinuum of $D$ contains $y$ and $z$, so $z$ does not belong to the composant of $y$ in $D$. Since $D$ is indecomposable, the composants of $y$ and of $z$ in $D$ are disjoint ({prf:ref}`thm-composants`), so at least one of them does not contain $p$. By symmetry we can assume that $p$ does not belong to the composant $C$ of $y$ in $D$. Let $w\in C$. There is a proper subcontinuum $E$ of $D$ with $y,w\in E$. Then $E\subseteq C$, so $p\notin E$ and $z\notin E$. By {prf:ref}`prop-motion-away-from-a-closed-set` there is $h\in\mathrm{Homeo}(P)$ with $h(y)=w$ that is supported in $P\setminus\{p,z\}$. So $h$ is the identity on a neighbourhood of $p$ and on a neighbourhood of $z$. In particular $h\in S\subseteq N$, and $g=\alpha^{-1}(h)$ is defined and belongs to $N$. {prf:ref}`lem-point-relation-of-an-isomorphism`(4) for $\alpha^{-1}$ shows that $g$ fixes every point of $R^{-1}(z)$, and in particular $g(x)=x$. So $R(x)=R(g(x))=h(R(x))$ contains $h(y)=w$. Hence $C\subseteq R(x)$. Since $C$ is dense in $D$ and $R(x)$ is closed, $D\subseteq R(x)$.

*Step 4: for $x\ne p$ the subcontinuum $[p,y]$ is the same for all $y\in R(x)$.* By Steps 2 and 3 the set $E=R(x)$ is a subcontinuum that does not contain $p$. Let $y,z\in E$. The subcontinua $E$ and $[p,y]$ have the point $y$ in common, so one of them contains the other ({prf:ref}`prop-hereditarily-indecomposable`(1)). Since $p\notin E$, we have $E\subseteq[p,y]$. So $z\in[p,y]$ and $[p,z]\subseteq[p,y]$. By symmetry $[p,z]=[p,y]$. The same statement for $\alpha^{-1}$ says that for $y\ne p$ the subcontinuum $[p,x]$ is the same for all $x\in R^{-1}(y)$.

*Step 5: for every $x\in P$ the set $R(x)$ has exactly one element.* Suppose that the set $E=R(x)$ has more than one element. Then $x\ne p$, and $E$ is a nondegenerate subcontinuum with $p\notin E$. Let $y\in E$. By Step 4, $E$ is a proper subset of $[p,y]$. Let $w$ be a normalised Whitney map on $\mathcal{C}(P)$ ({prf:ref}`lem-whitney-map-exists`), choose $t$ with $w(E)<t<w([p,y])$, and let $C$ be the subcontinuum with $y\in C$ and $w(C)=t$ ({prf:ref}`prop-whitney-levels`). Since $E$, $C$, and $[p,y]$ contain $y$, they are comparable, and so $E\subsetneq C\subsetneq[p,y]$. Hence $p\notin C$, because $[p,y]$ is the least subcontinuum that contains $p$ and $y$. The continuum $C$ is a pseudo-arc ({prf:ref}`thm-pseudo-arc-subcontinua`). Fix a metric $d$ on $P$ and a point $r\in C\setminus E$. For $j\ge1$ let $V_j=\{c\in C:d(c,y)<1/j\}$. By {prf:ref}`lem-pseudo-arc-compression`, applied to the pseudo-arc $C$, there is a homeomorphism $f_j$ of $C$ with $f_j(E)\subseteq V_j$. By {prf:ref}`cor-supported-extension-preserves-larger-continua` it extends to a homeomorphism $u_j$ of $P$ that is supported in $P\setminus\{p\}$. So $u_j\in S\subseteq N$.

Let $g_j=\alpha^{-1}(u_j)\in N$ and $x_j=g_j(x)$. Then $R(x_j)=u_j(E)\subseteq V_j$. After passing to a subsequence we can assume that $x_j$ converges to a point $x_\infty$. Since $R(x_j)\ne\emptyset$, the points of $R(x_j)$ converge to $y$, and $R$ is closed, we have $(x_\infty,y)\in R$. So $x$ and $x_\infty$ belong to $R^{-1}(y)$, and Step 4 gives $[p,x]=[p,x_\infty]$. Let $O$ be the orbit of $x$ under $N$. By {prf:ref}`thm-rooted-chain-kernel-orbits`(1) it contains $x_\infty$, and it contains all $x_j$. By {prf:ref}`thm-rooted-chain-kernel-orbits`(3) the map $k\mapsto k(x_\infty)$ from $N$ to $O$ is open. So there are $k_j\in N$ with $k_j\to1$ and $k_j(x_\infty)=x_j$ for all sufficiently large $j$. By Step 1, $\alpha(k_j)\to1$. Now

$$
R(x_\infty)=\alpha(k_j)^{-1}(R(x_j))\subseteq\alpha(k_j)^{-1}(V_j),
$$

and the distances of the points of $\alpha(k_j)^{-1}(V_j)$ from $y$ tend to $0$ uniformly. So $R(x_\infty)=\{y\}$. Since $x=k(x_\infty)$ for some $k\in N$, the set $R(x)=\alpha(k)(R(x_\infty))$ has only one element, a contradiction.

*End of the proof.* By Step 5, applied to $\alpha$ and to $\alpha^{-1}$, the closed set $R$ is the graph of a bijection $u\colon P\to P$. A map between compact metrizable spaces with a closed graph is continuous, so $u$ is a homeomorphism. By Step 2, $u(p)=p$. By {prf:ref}`lem-point-relation-of-an-isomorphism`(1), $u(g(x))=\alpha(g)(u(x))$ for $g\in K$ and $x\in P$, that is, $\alpha(g)=ugu^{-1}$. If $u'$ is another homeomorphism with this property, then $u^{-1}u'$ commutes with all elements of $K$, and $u'=u$ by {prf:ref}`lem-locally-moving-groups`(3). The last sentence of the theorem follows from {prf:ref}`prop-rooted-chain-basic-properties`(5).
:::

The reconstruction theorem needs more than local movement. In many spaces the points can be recovered because, for every point $x$ and every neighbourhood $V$ of $x$, the orbit of $x$ under the elements of the group that are the identity outside $V$ is somewhere dense. In a pseudo-arc $P$ this fails at every point $x$, even for the group of all homeomorphisms. Indeed, let $V$ be a neighbourhood of $x$ that is not dense in $P$. The composant of $x$ is dense in $P$ ({prf:ref}`thm-composants`(1)), so it contains a point $z$ outside $\overline{V}$, and $[z,x]$ is a proper subcontinuum of $P$. A homeomorphism that is the identity outside $V$ is the identity on the open set $P\setminus\overline{V}$, which contains $z$, so it maps $[z,x]$ onto itself ({prf:ref}`lem-fixing-an-open-set`). Hence the orbit of $x$ under these homeomorphisms is contained in $[z,x]$, which is nowhere dense in $P$ ({prf:ref}`prop-indecomposable-interior`).

(sec-overgroups-and-interval-groups)=
## Subgroups of the group of increasing homeomorphisms

By the reconstruction theorem, the isomorphisms between the groups above $N_p$ can be read off from the action on the rooted chain.

:::{prf:theorem} Overgroups of the rooted-chain kernel
:label: thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel

Let $P$ be a pseudo-arc and $p\in P$. Let $Q=\mathrm{Homeo}_+(I)$ and $\theta=\theta_p\colon H_p\to Q$. For a subgroup $\Gamma$ of $Q$ let $K_\Gamma=\theta^{-1}(\Gamma)$, and let $N_Q(\Gamma)=\{q\in Q:q\Gamma q^{-1}=\Gamma\}$.

1. The map $\Gamma\mapsto K_\Gamma$ is a bijection from the set of subgroups of $Q$ onto the set of groups $K$ with $N_p\subseteq K\subseteq H_p$. The group $K_\Gamma$ is closed in $H_p$ if and only if $\Gamma$ is closed in $Q$. The restriction $\theta|_{K_\Gamma}\colon K_\Gamma\to\Gamma$ is open, so it induces an isomorphism of topological groups from $K_\Gamma/N_p$ onto $\Gamma$.
2. For subgroups $\Gamma$ and $\Delta$ of $Q$ the following are equivalent: the abstract groups $K_\Gamma$ and $K_\Delta$ are isomorphic; the topological groups $K_\Gamma$ and $K_\Delta$ are isomorphic; $K_\Gamma$ and $K_\Delta$ are conjugate in $H_p$; $\Gamma$ and $\Delta$ are conjugate in $Q$.
3. For $h\in\theta^{-1}(N_Q(\Gamma))$ let $c_h(g)=hgh^{-1}$ for $g\in K_\Gamma$. The map $h\mapsto c_h$ is an isomorphism from $\theta^{-1}(N_Q(\Gamma))$ onto the group $\mathrm{Aut}(K_\Gamma)$ of automorphisms of the abstract group $K_\Gamma$. It maps $K_\Gamma$ onto the group $\mathrm{Inn}(K_\Gamma)$ of inner automorphisms. So $\mathrm{Out}(K_\Gamma)=\mathrm{Aut}(K_\Gamma)/\mathrm{Inn}(K_\Gamma)$ is isomorphic to $N_Q(\Gamma)/\Gamma$.
4. Let $\mathrm{Sub}(Q)$ be the set of closed subgroups of $Q$ and $\mathrm{Sub}_{N_p}(H_p)$ the set of closed subgroups $K$ of $H_p$ with $N_p\subseteq K$, with the $\sigma$-algebras induced by the Effros Borel spaces $F(Q)$ and $F(H_p)$. The bijection $\Gamma\mapsto K_\Gamma$ from $\mathrm{Sub}(Q)$ onto $\mathrm{Sub}_{N_p}(H_p)$ and its inverse are measurable.
:::

:::{prf:proof}
By {prf:ref}`thm-rooted-chain-action` the map $\theta\colon H_p\to Q$ is a continuous and open surjective homomorphism with kernel $N_p$.

(1) The first claim holds for every surjective homomorphism with kernel $N_p$. If $\Gamma$ is closed, so is $K_\Gamma=\theta^{-1}(\Gamma)$. If $K_\Gamma$ is closed, the set $Q\setminus\Gamma=\theta(H_p\setminus K_\Gamma)$ is open. If $U$ is open in $H_p$, then $\theta(U\cap K_\Gamma)=\theta(U)\cap\Gamma$, because $K_\Gamma$ is a full preimage. So $\theta|_{K_\Gamma}$ is open onto $\Gamma$.

(2) If $\Delta=q\Gamma q^{-1}$ with $q\in Q$, choose $h\in H_p$ with $\theta(h)=q$. Then $hK_\Gamma h^{-1}=K_\Delta$. Conjugate subgroups of $H_p$ are isomorphic as topological groups, hence as abstract groups. Let finally $\alpha\colon K_\Gamma\to K_\Delta$ be an isomorphism of abstract groups. By {prf:ref}`thm-reconstruction-above-the-rooted-chain-kernel` there is $u\in H_p$ with $K_\Delta=uK_\Gamma u^{-1}$, so $\Delta=\theta(u)\Gamma\theta(u)^{-1}$.

(3) An element $h$ of $H_p$ normalises $K_\Gamma$ if and only if $\theta(h)\in N_Q(\Gamma)$. By {prf:ref}`thm-reconstruction-above-the-rooted-chain-kernel` every automorphism of $K_\Gamma$ is of the form $c_h$ with $h\in H_p$, and then $h$ normalises $K_\Gamma$. If $c_h$ is the identity, then $h=1$ by {prf:ref}`lem-locally-moving-groups`(3) and {prf:ref}`lem-germ-trivial-subgroup-locally-moving`. So $h\mapsto c_h$ is an isomorphism. It maps $K_\Gamma$ onto $\mathrm{Inn}(K_\Gamma)$, and the last claim follows by passing to the quotients, since $\theta^{-1}(N_Q(\Gamma))/K_\Gamma$ is isomorphic to $N_Q(\Gamma)/\Gamma$.

(4) For an open set $U\subseteq H_p$ the set $\theta(U)$ is open, and $K_\Gamma\cap U\ne\emptyset$ if and only if $\Gamma\cap\theta(U)\ne\emptyset$. For an open set $V\subseteq Q$ we have $\Gamma\cap V\ne\emptyset$ if and only if $K_\Gamma\cap\theta^{-1}(V)\ne\emptyset$. So both maps are measurable.
:::

:::{prf:corollary} Automorphisms of the rooted-chain kernel
:label: cor-automorphisms-of-the-rooted-chain-kernel

Let $P$ be a pseudo-arc and $p\in P$.

1. Every automorphism of the abstract group $N_p$ is the restriction of an inner automorphism of $H_p$ by exactly one element of $H_p$. So $\mathrm{Aut}(N_p)\cong H_p$, $\mathrm{Inn}(N_p)\cong N_p$, and $\mathrm{Out}(N_p)\cong\mathrm{Homeo}_+(I)$.
2. The centre of $H_p$ is trivial, and every automorphism of the abstract group $H_p$ is inner.
3. The groups $N_p$ and $H_p$ are not isomorphic as abstract groups.
:::

:::{prf:proof}
Let $Q=\mathrm{Homeo}_+(I)$. We apply {prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel`. For (1) take $\Gamma=\{1\}$, for which $N_Q(\Gamma)=Q$. For (2) take $\Gamma=Q$. Then $h\mapsto c_h$ is an isomorphism from $H_p$ onto $\mathrm{Aut}(H_p)$, and every $c_h$ is inner. An element of the centre is mapped to the identity, so it is $1$. For (3) note that the subgroups $\{1\}$ and $Q$ of $Q$ are not conjugate.
:::

A group $G$ with trivial centre is isomorphic to $\mathrm{Inn}(G)$, and $\mathrm{Aut}(G)$ has again trivial centre. So one can iterate the formation of the automorphism group, and continue through the limit ordinals with direct limits. This transfinite sequence is the automorphism tower of $G$.

:::{prf:corollary} Automorphism towers
:label: cor-automorphism-tower-above-the-rooted-chain-kernel

Let $P$ be a pseudo-arc, $p\in P$, and $Q=\mathrm{Homeo}_+(I)$. For a subgroup $\Gamma$ of $Q$ define subgroups $\Gamma_\alpha$ of $Q$ for all ordinals $\alpha$ by $\Gamma_0=\Gamma$, $\Gamma_{\alpha+1}=N_Q(\Gamma_\alpha)$, and $\Gamma_\lambda=\bigcup_{\alpha<\lambda}\Gamma_\alpha$ for limit ordinals $\lambda$. Then the groups $K_\alpha=\theta_p^{-1}(\Gamma_\alpha)$ with their inclusions form the automorphism tower of $K_0=\theta_p^{-1}(\Gamma)$: for every ordinal $\alpha$ the map that sends $h\in K_{\alpha+1}$ to the automorphism $g\mapsto hgh^{-1}$ of $K_\alpha$ is an isomorphism onto $\mathrm{Aut}(K_\alpha)$ that maps $K_\alpha$ onto $\mathrm{Inn}(K_\alpha)$, and $K_\lambda=\bigcup_{\alpha<\lambda}K_\alpha$ for limit ordinals $\lambda$. In particular the automorphism tower of $N_p$ is $N_p,H_p,H_p,\dots$
:::

:::{prf:proof}
The claim for successor ordinals is {prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel`(3) for $\Gamma_\alpha$. Preimages commute with unions, which gives the claim for limit ordinals. For $\Gamma=\{1\}$ we have $\Gamma_\alpha=Q$ for all $\alpha\ge1$.
:::

(sec-homomorphisms-from-interval-homeomorphisms)=
## Homomorphisms from the group of increasing homeomorphisms

:::{prf:theorem} Automatic continuity for increasing homeomorphisms of the interval
:label: thm-automatic-continuity-interval-homeomorphisms

Let $L$ be a separable topological group, that is, a topological group with a countable dense subset. Every homomorphism from the abstract group $\mathrm{Homeo}_+(I)$ to $L$ is continuous.
:::

:::{prf:proof}
Let $Q=\mathrm{Homeo}_+(I)$. For an open set $U\subseteq(0,1)$ let $Q(U)$ be the group of all $g\in Q$ with $g(x)=x$ for all $x\in I\setminus U$. An element of $Q(U)$ maps every component of $U$ onto itself. Conversely, if an increasing homeomorphism of $J$ onto itself is given for every component $J$ of $U$, then these maps and the identity of $I\setminus U$ form an increasing bijection of $I$, which is an element of $Q(U)$. The sets $\{g\in Q:|g(x)-x|<\varepsilon\text{ for all }x\in I\}$ with $\varepsilon>0$ form a base of neighbourhoods of $1$ in $Q$.

*Reduction.* Let $W\subseteq Q$ be a set with $1\in W=W^{-1}$ such that $Q=\bigcup_nk_nW$ for a sequence $(k_n)$ in $Q$. We show that $W^{180}$ contains a neighbourhood of $1$. This implies the theorem. Indeed, let $\pi\colon Q\to L$ be a homomorphism and $V$ a neighbourhood of $1$ in $L$. Let $V_0$ be an open neighbourhood of $1$ with $V_0=V_0^{-1}$ and $V_0^{360}\subseteq V$, and let $\{l_n\}$ be a countable dense subset of $L$. Then $L=\bigcup_nl_nV_0$. For every $n$ such that $\pi(Q)$ meets $l_nV_0$ choose $k_n\in Q$ with $\pi(k_n)\in l_nV_0$. If $\pi(g)\in l_nV_0$, then $\pi(k_n^{-1}g)\in V_0^{-1}V_0=V_0^2$. So $W=\pi^{-1}(V_0^2)$ has the required properties, and $\pi(W^{180})\subseteq V$. So $\pi$ is continuous at $1$, hence everywhere.

*Step 1. Let $U_0,U_1,\dots$ be pairwise disjoint open subsets of $(0,1)$. For some $n$ every $g\in Q(U_n)$ agrees on $U_n$ with an element of $W^2$.* Suppose that this is false. Then for every $n$ there is $h_n\in Q(U_n)$ that does not agree on $U_n$ with any element of $k_nW$. To see this, let $g\in Q(U_n)$ be an element that does not agree on $U_n$ with any element of $W^2$. If $1$ and $g$ agreed on $U_n$ with $k_nw$ and $k_nw'$, where $w,w'\in W$, then $w^{-1}w'=(k_nw)^{-1}(k_nw')\in W^2$ would agree with $g$ on $U_n$, because $g(U_n)=U_n$. So $h_n$ can be taken as $1$ or as $g$. By the remark at the beginning there is $h\in Q$ that agrees with $h_n$ on $U_n$ for every $n$. But $h\in k_nW$ for some $n$, a contradiction.

We say that an open set $U\subseteq(0,1)$ is full if every $g\in Q(U)$ agrees on $U$ with an element of $W^2$.

*Step 2. If $U$ is full, then $Q(U)\subseteq W^{12}$.* For every component $J$ of $U$ fix an increasing homeomorphism $\psi_J\colon\mathbb{R}\to J$. For $t\in\mathbb{R}$ let $f_t\in Q(U)$ be the map with $f_t(\psi_J(s))=\psi_J(s+t)$ for all $J$ and $s$. Since $\mathbb{R}$ is uncountable, there are $n$ and $s<t$ with $f_s,f_t\in k_nW$. So $f=f_{t-s}=f_s^{-1}f_t$ belongs to $W^2$, and $f(x)>x$ for all $x\in U$.

Let $e\in Q(U)$ with $e(x)>x$ for all $x\in U$. There is $a\in Q(U)$ with $afa^{-1}=e$: on a component $J$ choose $x_0\in J$ and an increasing homeomorphism from $[x_0,f(x_0)]$ onto $[x_0,e(x_0)]$, and extend it by the rule $a(f^m(x))=e^m(a(x))$ for $m\in\mathbb{Z}$. Since $U$ is full, $a$ agrees on $U$ with some $b\in W^2$. Then $b(U)=U$, so $bfb^{-1}$ is the identity outside $U$, and it agrees with $afa^{-1}=e$ on $U$. Hence $e=bfb^{-1}\in W^6$.

Let now $g\in Q(U)$. In the coordinate $\psi_J$ of each component $J$ the function $s\mapsto\max(s,g^{-1}(s))+1$ is an increasing homeomorphism of $\mathbb{R}$. These functions define $e\in Q(U)$ with $e(x)>x$ and $e(x)>g^{-1}(x)$ for all $x\in U$. So $ge(x)>x$ for all $x\in U$, and $g=(ge)e^{-1}\in W^{12}$.

*Step 3. The choice of $\varepsilon$ and of the points $q_i$.* Since $Q$ is a Polish group, the Baire category theorem gives an $n$ such that $k_nW$ is dense in some nonempty open set. So $W$ is dense in a nonempty open set $O$, and the closure of $W^2=W^{-1}W$ contains the neighbourhood $O^{-1}O$ of $1$. So there is $\varepsilon>0$ such that $W^2$ is dense in the open set $B=\{g\in Q:|g(x)-x|<\varepsilon\text{ for all }x\in I\}$. Choose points $0=q_0<q_1<\dots<q_m=1$ with $m\ge2$ and $q_i-q_{i-1}<\varepsilon$ for $1\le i\le m$, and let $Q_0$ be the group of all $g\in Q$ with $g(q_i)=q_i$ for all $i$. Then $Q_0\subseteq B$.

*Step 4. For $1\le i\le m$ and $k\in\mathbb{Z}$ let $E_{i,k}$ be a nonempty open interval with closure contained in $(q_{i-1},q_i)$, such that $\sup E_{i,k}<\inf E_{i,k+1}$ and such that $E_{i,k}$ converges to $q_i$ for $k\to\infty$ and to $q_{i-1}$ for $k\to-\infty$. Let $X$ be the union of all these intervals. Then $Q(X)\subseteq W^{44}$.* Partition $\mathbb{Z}$ into infinitely many sets $A_0,A_1,\dots$, each of which is unbounded from above and from below. By Step 1, applied to the sets $\bigcup_{i}\bigcup_{k\in A_n}E_{i,k}$, there is $n$ such that the set $U=\bigcup_i\bigcup_{k\in A_n}E_{i,k}$ is full. Let $\Lambda$ be the countable set of all pairs $\lambda=(i,k)$ with $1\le i\le m$ and $k\in A_n$. For $\lambda=(i,k)\in\Lambda$ let $k'$ be the least element of $A_n$ with $k'>k$, let $C_\lambda=[\sup E_{i,k},\inf E_{i,k'}]$, and let $M_\lambda$ be the open interval from the midpoint of $E_{i,k}$ to the midpoint of $E_{i,k'}$. The intervals $M_\lambda$ are pairwise disjoint and contained in $I\setminus\{q_0,\dots,q_m\}$, $C_\lambda\subseteq M_\lambda$, and $M_\lambda\setminus C_\lambda\subseteq U$. Every interval $E_{i,k}$ that is not contained in $U$ is contained in one of the sets $C_\lambda$. Let $\rho$ be an element of $Q(\bigcup_\lambda M_\lambda)$ that maps the left end point of each $C_\lambda$ to a point to the right of $C_\lambda$. Then the sets $\rho^j(C_\lambda)$ with $j\in\mathbb{Z}$ are pairwise disjoint subsets of $M_\lambda$, so $\rho^j(C_\lambda)\subseteq U$ for $j\ne0$.

Let $\lambda_0,\lambda_1,\dots$ be an enumeration of $\Lambda$ without repetitions, and for every $l$ let $e_l\colon\{0,1\}^l\to\mathbb{Z}$ be an injective map. For $x\in\{0,1\}^{\mathbb{N}}$ let $h_x\in Q(\bigcup_\lambda M_\lambda)$ be the element that agrees on $M_{\lambda_l}$ with $\rho^{e_l(x_0,\dots,x_{l-1})}$ for every $l$. Since $\{0,1\}^{\mathbb{N}}$ is uncountable, there are $x\ne y$ and $n'$ with $h_x,h_y\in k_{n'}W$, and then $h=h_x^{-1}h_y\in W^2$. For all but finitely many $l$ the map $h$ agrees on $M_{\lambda_l}$ with a power $\rho^j$ with $j\ne0$, so $h(C_{\lambda_l})\subseteq U$. Let $\Lambda_1$ be the set of the $\lambda\in\Lambda$ with $h(C_\lambda)\subseteq U$, and $\Lambda_2=\Lambda\setminus\Lambda_1$, a finite set. Let $\rho'\in Q(\bigcup_\lambda M_\lambda)$ agree with $\rho$ on $M_\lambda$ for $\lambda\in\Lambda_2$ and with the identity on the other sets $M_\lambda$. Then $\rho'\in Q_0\subseteq B$, and $\rho'$ maps the compact set $\bigcup_{\lambda\in\Lambda_2}C_\lambda$ into the open set $U$. Since $W^2$ is dense in $B$, there is $h'\in W^2$ with $h'(C_\lambda)\subseteq U$ for all $\lambda\in\Lambda_2$.

Every $g\in Q(X)$ is a product $g=g_0g_1g_2$ with $g_0\in Q(U)$, $g_1\in Q(X\cap\bigcup_{\lambda\in\Lambda_1}\operatorname{int}C_\lambda)$, and $g_2\in Q(X\cap\bigcup_{\lambda\in\Lambda_2}\operatorname{int}C_\lambda)$. By Step 2, $g_0\in W^{12}$. The element $hg_1h^{-1}$ is the identity outside $h(\bigcup_{\lambda\in\Lambda_1}C_\lambda)\subseteq U$, so it belongs to $Q(U)\subseteq W^{12}$, and $g_1\in W^{16}$. In the same way $h'g_2(h')^{-1}\in W^{12}$ and $g_2\in W^{16}$. So $g\in W^{44}$.

*Step 5. $Q_0\subseteq W^{88}$.* Let $g\in Q_0$. In each interval $(q_{i-1},q_i)$ there are points $x_{i,k}$, $k\in\mathbb{Z}$, with $x_{i,k-1}<g(x_{i,k})<x_{i,k+1}$ and $x_{i,k}<x_{i,k+1}$ for all $k$ that converge to $q_i$ for $k\to\infty$ and to $q_{i-1}$ for $k\to-\infty$: start with any $x_{i,0}$, choose $x_{i,k+1}$ for $k\ge0$ greater than $x_{i,k}$, $g(x_{i,k})$, and $g^{-1}(x_{i,k})$, and $x_{i,k-1}$ for $k\le0$ smaller than these three points, and close enough to $q_i$ and to $q_{i-1}$. Then $g$ maps $[x_{i,4k},x_{i,4k+1}]$ into $(x_{i,4k-1},x_{i,4k+2})$. So there is $u\in Q$ that agrees with $g$ on all intervals $[x_{i,4k},x_{i,4k+1}]$ and is the identity outside the intervals $(x_{i,4k-1},x_{i,4k+2})$. The element $u^{-1}g$ is the identity on the intervals $[x_{i,4k},x_{i,4k+1}]$, so it is the identity outside the intervals $(x_{i,4k+1},x_{i,4k+4})$. Step 4 applies to both families of intervals. So $u$ and $u^{-1}g$ belong to $W^{44}$, and $g\in W^{88}$.

*Step 6. The set $W^{180}$ contains a neighbourhood of $1$.* The open set $B$ contains elements $g$ with $q_i<g(q_i)<q_{i+1}$ for $1\le i\le m-1$. Since $W^2$ is dense in $B$, there is such an element $h_1$ in $W^2$. The set $O_1$ of all $f\in Q$ with $q_i<h_1f(q_i)<q_{i+1}$ for $1\le i\le m-1$ is an open neighbourhood of $1$. Let $f\in O_1$. For $1\le i\le m-1$ the points $h_1(q_i)$ and $h_1f(q_i)$ lie in $(q_i,q_{i+1})$, so there is $a\in Q_0$ with $a(h_1(q_i))=h_1f(q_i)$ for all these $i$. Then $b=(ah_1)^{-1}h_1f$ fixes all points $q_i$. So $h_1f=ah_1b\in W^{88}W^2W^{88}$, and $f\in W^{180}$. Hence $O_1\subseteq W^{180}$.
:::

No subspace of a pseudo-arc is an arc ({prf:ref}`thm-pseudo-arc-subcontinua`(1)), while the image of a path between two different points of a Hausdorff space contains an arc ({prf:ref}`thm-arc-theorem`). So every continuous map from $I$ to a pseudo-arc is constant. The next proposition gives a stronger property of the group of homeomorphisms.

:::{prf:proposition} Continua in the homeomorphism group of the pseudo-arc
:label: prop-continua-in-the-homeomorphism-group-of-the-pseudo-arc

Let $P$ be a pseudo-arc. Every subcontinuum of $\mathrm{Homeo}(P)$ has exactly one point. In particular every continuous map from $I$ to $\mathrm{Homeo}(P)$ is constant.
:::

:::{prf:proof}
Suppose that $M$ is a subcontinuum of $\mathrm{Homeo}(P)$ with two different elements $m_0$ and $m_1$. Choose $x\in P$ with $m_0(x)\ne m_1(x)$, and let $y=m_0^{-1}(m_1(x))$. Then $m_0(y)=m_1(x)\ne m_0(x)$, so $y\ne x$. For $z\in P$ let $e_z\colon M\to P$ be the map $e_z(m)=m(z)$. It is continuous, so $e_x(M)$ and $e_y(M)$ are subcontinua of $P$ ({prf:ref}`thm-connected-image` and {prf:ref}`thm-compact-metrizable`). Both contain the point $m_1(x)=m_0(y)$. So one of them contains the other ({prf:ref}`prop-hereditarily-indecomposable`(1)).

Let $B$ be the larger one. It is a chainable continuum ({prf:ref}`thm-chainable-permanence`(1)). So $e_x$ and $e_y$ are continuous maps from the continuum $M$ to $B$, and one of them is surjective. By {prf:ref}`thm-chainable-coincidence` there is $m\in M$ with $e_x(m)=e_y(m)$, that is, $m(x)=m(y)$. This contradicts the injectivity of $m$.

The image of a continuous map from $I$ to $\mathrm{Homeo}(P)$ is a subcontinuum, so it has exactly one point.
:::

:::{prf:theorem} The action on the rooted chain has no section
:label: thm-no-section-of-the-rooted-chain-action

Let $P$ be a pseudo-arc.

1. Every homomorphism from the abstract group $\mathrm{Homeo}_+(I)$ to the group $\mathrm{Homeo}(P)$ is trivial.
2. For $p\in P$ there is no homomorphism $\sigma\colon\mathrm{Homeo}_+(I)\to H_p$ of abstract groups such that $\theta_p\sigma$ is the identity. So $H_p$ is not a semidirect product of $N_p$ and a subgroup that $\theta_p$ maps isomorphically onto $\mathrm{Homeo}_+(I)$.
:::

:::{prf:proof}
(1) Let $\varphi\colon\mathrm{Homeo}_+(I)\to\mathrm{Homeo}(P)$ be a homomorphism. The group $\mathrm{Homeo}(P)$ is Polish, hence separable. By {prf:ref}`thm-automatic-continuity-interval-homeomorphisms`, $\varphi$ is continuous. Let $g\in\mathrm{Homeo}_+(I)$. For $t\in I$ the map $g_t(x)=(1-t)x+tg(x)$ is an increasing homeomorphism of $I$, and $t\mapsto g_t$ is a continuous map from $I$ to $\mathrm{Homeo}_+(I)$ with $g_0=1$ and $g_1=g$. By {prf:ref}`prop-continua-in-the-homeomorphism-group-of-the-pseudo-arc` the map $t\mapsto\varphi(g_t)$ is constant, so $\varphi(g)=\varphi(1)=1$.

(2) By (1) the homomorphism $\theta_p\sigma$ is trivial for every homomorphism $\sigma\colon\mathrm{Homeo}_+(I)\to H_p$, while $\mathrm{Homeo}_+(I)$ is not trivial.
:::

(sec-homomorphisms-to-lie-groups)=
## Homomorphisms to torsion-free groups and to Lie groups

For a group $K$ between $N_p$ and $H_p$ we ask which continuous homomorphisms of $K$ come from the action on the rooted chain, that is, which of them are trivial on $N_p$.

:::{prf:proposition} Homomorphisms to torsion-free groups
:label: prop-torsion-free-quotients-above-the-rooted-chain-kernel

Let $P$ be a pseudo-arc, $p\in P$, and $K$ a group with $N_p\subseteq K\subseteq H_p$.

1. Let $L$ be a Hausdorff topological group without elements of order $2$, for instance a torsion-free one. Every continuous homomorphism $\varphi\colon K\to L$ has the form $\varphi=\psi\circ\theta_p|_K$ with exactly one homomorphism $\psi\colon\theta_p(K)\to L$, and $\psi$ is continuous.
2. The group $N_p$ is the intersection of the kernels of all continuous homomorphisms from $K$ to torsion-free Hausdorff groups.
:::

:::{prf:proof}
(1) The homomorphism $\varphi$ maps every involution to $1$. By {prf:ref}`prop-involutions-generate-kernel` the involutions of $N_p$ generate a dense subgroup of $N_p$. Since the kernel of $\varphi$ is closed in $K$, it contains $N_p$. By {prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel`(1) the map $\theta_p|_K\colon K\to\theta_p(K)$ is continuous, open, and surjective with kernel $N_p$. So $\varphi$ factors through it in exactly one way, and the factor is continuous.

(2) By (1) the intersection contains $N_p$. The group $\theta_p(K)$ is torsion-free: if $g\in\mathrm{Homeo}_+(I)$ and $g(x)>x$ for some $x$, then $g^n(x)>x$ for all $n\ge1$, and the same holds with the reversed inequality. So $\theta_p|_K$ is one of the homomorphisms, and its kernel is $N_p$.
:::

A topological group has no small subgroups if some neighbourhood of $1$ contains no subgroup other than $\{1\}$.

:::{prf:example} Lie groups have no small subgroups
:label: ex-lie-groups-no-small-subgroups

Let $L$ be a real Lie group of finite dimension with Lie algebra $\mathfrak{l}$, and let $\|\cdot\|$ be a norm on $\mathfrak{l}$. There is $r>0$ such that the exponential map is injective on $\{X\in\mathfrak{l}:\|X\|<2r\}$ and maps every open subset of this set onto an open subset of $L$. The neighbourhood $V=\exp(\{X:\|X\|<r\})$ of $1$ contains no subgroup other than $\{1\}$. Indeed, let $J\subseteq V$ be a subgroup and $1\ne g\in J$. Then $g=\exp(X)$ with $0<\|X\|<r$. Let $n$ be the largest integer with $\|nX\|<r$. Then $r\le\|(n+1)X\|<2r$. Since $\exp((n+1)X)=g^{n+1}\in J\subseteq V$, there is $Y$ with $\|Y\|<r$ and $\exp(Y)=\exp((n+1)X)$. This contradicts the injectivity.
:::

:::{prf:theorem} Homomorphisms to groups without small subgroups
:label: thm-homomorphisms-to-groups-without-small-subgroups

Let $P$ be a pseudo-arc and $p\in P$.

1. Every continuous homomorphism from $N_p$ to a Hausdorff topological group without small subgroups is trivial.
2. Let $K$ be a group with $N_p\subseteq K\subseteq H_p$, and let $L$ be a topological group such that the continuous homomorphisms from $L$ to Hausdorff groups without small subgroups separate the points of $L$. For instance, $L$ is a projective limit of Lie groups of finite dimension, or any other subgroup of a product of such groups. Every continuous homomorphism $\varphi\colon K\to L$ has the form $\varphi=\psi\circ\theta_p|_K$ with exactly one homomorphism $\psi\colon\theta_p(K)\to L$, and $\psi$ is continuous.
3. For a topological group $G$ let $R(G)$ be the intersection of the kernels of all continuous homomorphisms from $G$ to Lie groups of finite dimension. If $K$ is a group with $N_p\subseteq K\subseteq H_p$, then $R(K)=K\cap\theta_p^{-1}(R(\theta_p(K)))$. In particular $R(K)=N_p$ if $\theta_p(K)$, with the topology of $\mathrm{Homeo}_+(I)$, is isomorphic as a topological group to a subgroup of a product of Lie groups of finite dimension.
:::

:::{prf:proof}
(1) Let $\varphi\colon N_p\to L$ be a continuous homomorphism, where $L$ is a Hausdorff group with a neighbourhood $V_0$ of $1$ that contains no subgroup other than $\{1\}$. Fix a metric $d$ on $P$. There is $\varepsilon>0$ such that $\varphi(n)\in V_0$ for all $n\in N_p$ with $d(n(x),x)<\varepsilon$ for all $x\in P$. Let $V$ be an open neighbourhood of $p$ of diameter less than $\varepsilon$, and let $M$ be the group of all $n\in N_p$ that fix every point of $P\setminus V$. An element $n$ of $M$ maps $V$ onto itself, so $d(n(x),x)<\varepsilon$ for all $x\in P$. Hence $\varphi(M)$ is a subgroup that is contained in $V_0$, and $\varphi(M)=\{1\}$.

Let $s\in S_p$. The support $E$ of $s$ is a compact subset of $P\setminus\{p\}$. By {prf:ref}`lem-rooted-chain-kernel-compression` there is $k\in N_p$ with $k(E)\subseteq V$. Then $ksk^{-1}\in M$, because $S_p\subseteq N_p$. So $\varphi(s)=\varphi(k)^{-1}\varphi(ksk^{-1})\varphi(k)=1$. Since the kernel of $\varphi$ is closed and $S_p$ is dense in $N_p$ ({prf:ref}`thm-rooted-chain-kernel-closure`), $\varphi$ is trivial.

(2) Let $n\in N_p$. By (1) every continuous homomorphism from $L$ to a Hausdorff group without small subgroups maps $\varphi(n)$ to $1$. So $\varphi(n)=1$. By {prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel`(1) the map $\theta_p|_K$ is a continuous and open homomorphism onto $\theta_p(K)$ with kernel $N_p$, and the claim follows. The coordinate projections show that the examples have the required property, by {prf:ref}`ex-lie-groups-no-small-subgroups`.

(3) By (2) and {prf:ref}`ex-lie-groups-no-small-subgroups` the continuous homomorphisms from $K$ to Lie groups are the maps $\psi\circ\theta_p|_K$, where $\psi$ is a continuous homomorphism from $\theta_p(K)$ to a Lie group. So the intersection of their kernels is the preimage of $R(\theta_p(K))$ in $K$. If $\theta_p(K)$ is isomorphic as a topological group to a subgroup of a product of Lie groups, the coordinate projections show that $R(\theta_p(K))=\{1\}$.
:::

(sec-closed-derived-series)=
## The closed derived series

:::{prf:definition} Closed derived series
:label: def-closed-derived-series

Let $G$ be a topological group. The *closed derived series* of $G$ is the decreasing family of closed normal subgroups $G^{[\alpha]}$ of $G$, where $\alpha$ runs through the ordinals, that is defined by $G^{[0]}=G$,

$$
G^{[\alpha+1]}=\overline{[G^{[\alpha]},G^{[\alpha]}]},\qquad G^{[\lambda]}=\bigcap_{\alpha<\lambda}G^{[\alpha]}\quad(\lambda\text{ a limit ordinal}).
$$

Here $[A,A]$ is the commutator subgroup of $A$, and the closures are taken in $G$.
:::

If $G$ is discrete, the groups $G^{[n]}$ with $n\in\mathbb{N}$ are the members $G^{(n)}$ of the derived series.

:::{prf:theorem} Closed derived series above the rooted-chain kernel
:label: thm-closed-derived-series-above-the-rooted-chain-kernel

Let $P$ be a pseudo-arc, $p\in P$, and $K$ a group with $N_p\subseteq K\subseteq H_p$. Let $\Gamma=\theta_p(K)$. Then for every ordinal $\alpha$

$$
K^{[\alpha]}=\theta_p^{-1}\bigl(\Gamma^{[\alpha]}\bigr).
$$

In particular $N_p\subseteq K^{[\alpha]}$, and $K^{[\alpha]}=N_p$ if and only if $\Gamma^{[\alpha]}=\{1\}$.
:::

:::{prf:proof}
We use induction on $\alpha$. For $\alpha=0$ the formula is $K=\theta_p^{-1}(\Gamma)$, which holds because $N_p\subseteq K$. Preimages commute with intersections, so the formula for a limit ordinal follows from the formula for smaller ordinals.

Let the formula hold for $\alpha$, and let $A=[K^{[\alpha]},K^{[\alpha]}]$. Since $S_p\subseteq N_p\subseteq K^{[\alpha]}$ and every element of $S_p$ is a commutator of two elements of $S_p$ ({prf:ref}`thm-germ-trivial-subgroup`(1)), we have $S_p\subseteq A$. By {prf:ref}`thm-rooted-chain-kernel-closure` the closure $\overline{A}$ of $A$ in $K$ contains $N_p$. So $\overline{A}=\theta_p^{-1}(\theta_p(\overline{A}))$. The map $\theta_p|_K\colon K\to\Gamma$ is continuous, open, and surjective ({prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel`(1)), and the complement of $\overline{A}$ in $K$ is a union of cosets of $N_p$. So $\theta_p(\overline{A})$ is closed in $\Gamma$. It contains $\theta_p(A)$ and is contained in the closure of $\theta_p(A)$. Hence it is this closure. By the formula for $\alpha$ we have $\theta_p(A)=[\Gamma^{[\alpha]},\Gamma^{[\alpha]}]$. So $\theta_p(\overline{A})=\Gamma^{[\alpha+1]}$, and $K^{[\alpha+1]}=\overline{A}=\theta_p^{-1}(\Gamma^{[\alpha+1]})$.
:::

% history

The structure of the group of homeomorphisms of the pseudo-arc that fix a given point is the subject of a problem in the list of Lewis of 1983, where it is attributed to Jones (Problem 73, p. 378 of {cite}`Lewis1983Problems`). Lewis repeated it in his survey of 1991 (Question 9, p. 120 of {cite}`Lewis1991`). The reconstruction theorem, the description of the automorphisms, and the results on homomorphisms and on the closed derived series come from a preprint of Codenotti and Lupini posted on Zenodo {cite:p}`CodenottiLupiniReconstruction2026`, which has not been refereed. They describe the isomorphisms between the groups above the rooted-chain kernel. The preprint presents them as a partial answer to the problem.

Rubin proved in 1989 that an isomorphism between locally moving groups on Hausdorff spaces is induced by an isomorphism of the algebras of regular open sets, under an additional hypothesis on the groups, and asked whether this hypothesis can be left out (Theorem 0.2, p. 488, and Question 0.1, p. 489 of {cite}`Rubin1989`). A theorem that he published in 1996 shows that it can: a locally moving group of automorphisms of a complete atomless Boolean algebra determines the algebra and the action (Corollary 1.4, p. 122 of {cite}`Rubin1996`). A preprint of McCleary and Rubin of 2005 adds that the isomorphism of the algebras is unique (Theorem 6.13, p. 57 of {cite}`McClearyRubin2005`). Rubin showed more in 1996: the order of the regularised moved sets and the action of the group on them are defined in the group by formulas of first-order logic (Theorem 1.3, p. 122 of {cite}`Rubin1996`). The characterisation of disjoint moved sets by commutators and twelfth powers in {prf:ref}`lem-moved-sets-and-commutators` is his. To recover the points of a space one needs information on the orbits. Rubin's theorem for locally compact spaces asks that for each point $x$ and each neighbourhood $V$ of $x$ the orbit of $x$ under the elements supported in $V$ is somewhere dense (Theorem 3.1, p. 137 of {cite}`Rubin1996`). Ben-Ami proved in 2010 that an isomorphism between locally moving groups on completely metrizable spaces is induced by a homeomorphism between comeagre invariant subsets, and between the spaces themselves if no orbit is meagre (Theorems 1.1 and 1.2, pp. 1–2 of {cite}`BenAmi2010`). Neither condition holds for a point stabiliser of the pseudo-arc, where the fixed point is an orbit.

Kallman proved in 1986 that many groups of homeomorphisms have only one topology that makes them Polish groups (Theorem 1.1, p. 389 of {cite}`Kallman1986`). His hypothesis, which has no name there, is that for every open set with more than one point some element of the group other than the identity is the identity outside this set. In a space without isolated points this means that the group is locally moving. For closed groups $K$ and $K'$ the preprint mentions that this theorem gives the continuity of an isomorphism. The argument in Step 1 of the proof of {prf:ref}`thm-reconstruction-above-the-rooted-chain-kernel` applies also to groups that are not closed.

{prf:ref}`thm-automatic-continuity-interval-homeomorphisms` was proved by Rosendal and Solecki, who proved the same for the homeomorphism groups of the Cantor space, of the line, and of the circle, and for the automorphism group of the ordered set of rational numbers (Theorem 4, p. 351, and Corollary 5, p. 352 of {cite}`RosendalSolecki2007`). Their proof for the line uses the existence of a comeagre conjugacy class in the group of increasing homeomorphisms (p. 366 of {cite}`RosendalSolecki2007`). The proof on this page follows theirs, but it uses groups of translations in place of this class. Mann proved in 2016 that the identity component of the homeomorphism group of every compact manifold, possibly with boundary, has the same property (Theorem 1.2, p. 3034 of {cite}`Mann2016`).

Brechner noted that the group of homeomorphisms of the pseudo-arc contains no arc, and asked whether it is totally disconnected and whether it contains a pseudo-arc (p. 392, with Questions (1) and (2) of {cite}`Brechner1982`). Lewis answered the second question in 1983 by proving that the group contains no continuum with more than one point, and concluded that all its compact subsets are zero-dimensional (pp. 745–746 of {cite}`Lewis1983Connectedness`). This is {prf:ref}`prop-continua-in-the-homeomorphism-group-of-the-pseudo-arc`, and the proof on this page is that of Lewis. A survey by Lewis of 1999 outlines the proof and repeats the first question (Theorem 6.13 and Question 6.14, p. 59 of {cite}`Lewis1999`). The local properties of the exponential map that {prf:ref}`ex-lie-groups-no-small-subgroups` uses are in the lectures of Serre (Part II, Chapter V, §7, pp. 150–151 of {cite}`Serre2006`).
