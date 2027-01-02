(sec-arcs-of-pseudo-arcs)=
# Arcs of pseudo-arcs

An arc of pseudo-arcs is a chainable continuum with a continuous open map onto the interval $[0,1]$ whose fibres are pseudo-arcs. It can be thought of as an arc in which every point has been replaced by a pseudo-arc. Any two arcs of pseudo-arcs are homeomorphic, and every homeomorphism between their end fibres extends to a homeomorphism of the whole spaces. Curves of pseudo-arcs are defined in the same way over other one-dimensional continua $D$. If one requires that the fibres are terminal, that is, that every subcontinuum that meets a fibre and is not contained in it contains it, there is exactly one curve of pseudo-arcs over every $D$ up to homeomorphism, and it is homogeneous if $D$ is homogeneous. The most important example is the circle of pseudo-arcs, a homogeneous continuum in the plane.

Several statements on chains in arcs of pseudo-arcs need a condition on the size of an open set, on marked closed sets, or on the limits of the fibres. Examples show that these conditions cannot be omitted.

This page contains

1. the existence of arcs of pseudo-arcs, and the extension of homeomorphisms from the end fibres ({prf:ref}`thm-extension-from-end-fibres`);
2. the separation of the end fibres by a small neighbourhood of a point, such that on every fibre one of the two sides is large ({prf:ref}`prop-small-cuts-in-arcs`);
3. chains that run through a given chain in a prescribed pattern, for a pseudo-arc with marked closed sets ({prf:ref}`thm-patterns-with-marked-sets`) and for all fibres of an arc at once ({prf:ref}`thm-patterns-in-arcs` and {prf:ref}`cor-three-consecutive-links`), and an arc with shrinking fibres for which the second result fails ({prf:ref}`prop-arc-with-shrinking-fibres`);
4. homeomorphisms between arcs of pseudo-arcs that follow a given map of chains up to a bounded error ({prf:ref}`prop-homeomorphisms-following-chain-maps`), and the proof that the error cannot be avoided ({prf:ref}`ex-chain-maps-not-followed`);
5. the characterisation of the compact metrizable spaces of dimension at most one by maps to finite graphs ({prf:ref}`prop-one-dimensional-spaces-and-graphs`), and functions that are almost injective on all fibres of a decomposition into terminal pseudo-arcs over such a space ({prf:ref}`thm-terminal-fibres-have-fine-coordinates`);
6. an extension theorem for homeomorphisms between single fibres over such spaces ({prf:ref}`thm-extension-over-one-dimensional-spaces`), and with it the existence and uniqueness of curves of pseudo-arcs with terminal fibres, the lifting of maps to them, and their homogeneity ({prf:ref}`thm-pseudo-arcs-over-one-dimensional-spaces` and {prf:ref}`thm-lifting-to-spaces-of-pseudo-arcs` and {prf:ref}`cor-curves-of-pseudo-arcs`), in particular for the circle of pseudo-arcs ({prf:ref}`thm-circle-of-pseudo-arcs`);
7. the description of homeomorphisms between limits of inverse sequences by maps between the terms of the sequences ({prf:ref}`thm-homeomorphism-from-approximate-diagram` and {prf:ref}`thm-approximate-diagram-of-homeomorphism`).

Continua are compact connected metrizable spaces ({prf:ref}`def-continuum`), $I$ is the interval $[0,1]$, and the letter $d$ stands for any metric that defines the topology of the space in question. The distance of two points of a product $X\times Y$ of metric spaces is the maximum of the distances of their coordinates. For maps $f$ and $g$ to a metric space, $\|f-g\|$ is the supremum of the distances $d(f(x),g(x))$. If $\pi\colon X\to B$ is a map, $b\in B$, and $S\subseteq B$, we write $X_b=\pi^{-1}(\{b\})$ and $X_S=\pi^{-1}(S)$. If two maps, such as $p\colon X\to D$ and $q\colon Y\to D$, have the same target, $X_b$ refers to $p$ and $Y_b$ to $q$. The set $\mathcal{K}(X)$ of nonempty compact subsets of a compact metric space $X$ carries the Hausdorff metric $d_H$ ({prf:ref}`def-hausdorff-metric`) and is compact ({prf:ref}`thm-hausdorff-metric-compact`).

If $X$ is compact and metrizable and $\pi$ is a continuous open surjective map to a Hausdorff space $B$, then $B$ is compact and metrizable, and $X_b$ depends continuously on $b$ ({prf:ref}`thm-compact-metrizable` and {prf:ref}`lem-open-maps-and-continuous-decompositions`). So for every continuous function $f\colon X\to\mathbb{R}$ the numbers $\operatorname{diam}X_b$, $\min_{X_b}f$, and $\max_{X_b}f$ depend continuously on $b$ ({prf:ref}`prop-hausdorff-metric-maps`). In particular, if all fibres have more than one point, their diameters have a positive minimum.

(sec-arcs-of-continua)=
## Arcs of continua

:::{prf:definition} Arc of continua and arc of pseudo-arcs
:label: def-arc-of-pseudo-arcs

An *arc of continua* is a continuum $Z$ with a continuous surjective map $\pi\colon Z\to I$ whose fibres are connected. We write $Z_J=\pi^{-1}(J)$ for $J\subseteq I$ and $Z_t=\pi^{-1}(\{t\})$ for $t\in I$. The fibres $Z_0$ and $Z_1$ are its *end fibres*. The arc of continua is *continuous* if $\pi$ is open.

An *arc of pseudo-arcs* is a continuous arc of continua $(Z,\pi)$ such that $Z$ is chainable and all fibres of $\pi$ are pseudo-arcs.
:::

If $(Z,\pi)$ is an arc of continua and $J\subseteq I$ is a closed interval, then $Z_J$ is a continuum, because $\pi$ is a quotient map with connected fibres ({prf:ref}`prop-connected-fibres`). If $Z$ is chainable, so is $Z_J$ ({prf:ref}`thm-chainable-permanence`(1)).

:::{prf:proposition} Existence
:label: prop-arcs-of-pseudo-arcs-exist

There is an arc of pseudo-arcs. Every fibre of an arc of pseudo-arcs $(Z,\pi)$ is a terminal subcontinuum of $Z$.
:::

:::{prf:proof}
The interval $I$ is chainable, because its identity is an $\varepsilon$-map for every $\varepsilon>0$ ({prf:ref}`prop-chainable-epsilon-maps`). {prf:ref}`prop-terminal-pseudo-arc-model` with $B=I$ gives an arc of pseudo-arcs. The second claim is a case of {prf:ref}`prop-fibres-terminal-in-chainable-continua`.
:::

:::{prf:theorem} Extension of homeomorphisms from the end fibres
:label: thm-extension-from-end-fibres

Let $(Z,\pi)$ and $(Z',\pi')$ be arcs of pseudo-arcs. Every homeomorphism $k\colon Z_0\cup Z_1\to Z'_0\cup Z'_1$ extends to a homeomorphism $h\colon Z\to Z'$. If $k(Z_0)=Z'_0$, we can choose $h$ such that $\pi'\circ h=\pi$, that is, $h(Z_t)=Z'_t$ for all $t\in I$. Otherwise $k(Z_0)=Z'_1$, and we can choose $h$ such that $h(Z_t)=Z'_{1-t}$ for all $t\in I$. In particular any two arcs of pseudo-arcs are homeomorphic.
:::

:::{prf:proof}
The connected components of $Z_0\cup Z_1$ are $Z_0$ and $Z_1$, and the same holds for $Z'$. So $k$ either maps $Z_0$ onto $Z'_0$ and $Z_1$ onto $Z'_1$, or it maps $Z_0$ onto $Z'_1$ and $Z_1$ onto $Z'_0$. Let $u\colon I\to I$ be the identity in the first case, and $u(t)=1-t$ in the second case. In both cases $\pi'\circ k=u\circ\pi$ on $Z_0\cup Z_1$. The fibres of $\pi$ and $\pi'$ are terminal ({prf:ref}`prop-arcs-of-pseudo-arcs-exist`). By {prf:ref}`thm-lifting-homeomorphisms-of-decompositions`, applied to $\pi$, $\pi'$, $u$, and the homeomorphism $k$ over the closed set $\{0,1\}$, there is a homeomorphism $h\colon Z\to Z'$ that extends $k$ and satisfies $\pi'\circ h=u\circ\pi$. Since all pseudo-arcs are homeomorphic ({prf:ref}`thm-pseudo-arc-unique`), there is always a homeomorphism $k$.
:::

(sec-cuts-in-arcs)=
## Separation of the end fibres by small sets

In a chainable arc of continua the end fibres are separated by arbitrarily small neighbourhoods of any point that lies between them.

:::{prf:lemma} Cuts between two fibres
:label: lem-cuts-between-fibres

Let $(Z,\pi)$ be an arc of continua such that $Z$ is chainable. Let $0\le a<t<b\le1$, let $x\in Z_t$, and let $U$ be a neighbourhood of $x$ in $Z$. There are an open set $V\subseteq Z$ and disjoint closed sets $L,R\subseteq Z$ with

$$
x\in V,\qquad\overline V\subseteq U\cap Z_{(a,b)},\qquad Z\setminus V=L\cup R,\qquad Z_{[0,a]}\subseteq L,\qquad Z_{[b,1]}\subseteq R .
$$
:::

:::{prf:proof}
Let $S=Z_{[a,b]}$. This is a nondegenerate chainable continuum. Choose $\varepsilon>0$ such that $B(x,\varepsilon)\subseteq U\cap Z_{(a,b)}$ and such that $\varepsilon$ is smaller than the distance of $Z_a$ from $Z_{[t,b]}$ and than the distance of $Z_b$ from $Z_{[a,t]}$. Let $g\colon S\to I$ be a surjective $\varepsilon$-map ({prf:ref}`prop-chainable-epsilon-maps`), and let $s=g(x)$.

By the choice of $\varepsilon$ the interval $g(Z_a)$ is disjoint from the interval $g(Z_{[t,b]})$, which contains $s$ and $g(Z_b)$. In the same way $g(Z_b)$ is disjoint from $g(Z_{[a,t]})$, which contains $s$ and $g(Z_a)$. So neither of the two disjoint intervals $g(Z_a)$ and $g(Z_b)$ lies between the other one and $s$. Since they do not contain $s$, they lie on different sides of $s$. We replace $g$ by $1-g$ if necessary, and have $g<s$ on $Z_a$ and $g>s$ on $Z_b$.

By {prf:ref}`prop-epsilon-maps`(1) there is $\delta>0$ such that $|g(y)-s|<2\delta$ implies $d(y,x)<\varepsilon$. Let $V=\{y\in S:|g(y)-s|<\delta\}$. Then $\overline V\subseteq B(x,\varepsilon)\subseteq U\cap Z_{(a,b)}$. The set $V$ is open in $S$ and contained in the open subset $Z_{(a,b)}$ of $Z$, so it is open in $Z$. Put

$$
L=Z_{[0,a]}\cup\{y\in S:g(y)\le s-\delta\},\qquad R=Z_{[b,1]}\cup\{y\in S:g(y)\ge s+\delta\}.
$$

These sets are closed, and their union is $Z\setminus V$, because $V$ does not meet $Z_a$ and $Z_b$. They are disjoint, because $g<s$ on $Z_a$ and $g>s$ on $Z_b$.
:::

A small set $V$ cuts an indecomposable continuum into two parts of which one is almost everything. By {prf:ref}`lem-small-cuts-of-indecomposable-fibres` this is so uniformly for the fibres of an open map. Therefore we can choose a cut such that on every fibre one of the two sides is large.

:::{prf:proposition} Small cuts in continuous arcs
:label: prop-small-cuts-in-arcs

Let $(Z,\pi)$ be a continuous arc of continua such that $Z$ is chainable and the fibres of $\pi$ are nondegenerate and indecomposable. Let $0\le a<t<b\le1$, let $x\in Z_t$, and let $U$ be a neighbourhood of $x$ in $Z$. Let $W_1,\dots,W_s$ be open subsets of $Z$ each of which meets every fibre of $\pi$. There are an open set $V\subseteq Z$ and disjoint closed sets $L,R\subseteq Z$ with

$$
x\in V,\qquad\overline V\subseteq U\cap Z_{(a,b)},\qquad Z\setminus V=L\cup R,\qquad Z_{[0,a]}\subseteq L,\qquad Z_{[b,1]}\subseteq R,
$$

such that for every $u\in I$ at least one of the sets $L\cap Z_u$ and $R\cap Z_u$ meets all the sets $W_1,\dots,W_s$.
:::

:::{prf:proof}
For $1\le j\le s$ and $z\in Z$ let $v_j(z)=\min\{1,d(z,Z\setminus W_j)\}$, and $v_j(z)=1$ if $W_j=Z$. The function $v_j$ is continuous and is positive exactly on $W_j$. So $u\mapsto\max_{Z_u}v_j$ is a continuous positive function on $I$. Let $\lambda>0$ be smaller than the minima of these $s$ functions, and let $\sigma$ be the number that {prf:ref}`lem-small-cuts-of-indecomposable-fibres` gives for $\pi$ and $\lambda$. By {prf:ref}`lem-cuts-between-fibres`, applied to the neighbourhood $U\cap B(x,\sigma/3)$ of $x$, there are $V$, $L$, and $R$ with the required properties such that $\operatorname{diam}V<\sigma$.

Let $u\in I$. The sets $L\cap Z_u$ and $R\cap Z_u$ are disjoint and closed, and the rest of $Z_u$ is $V\cap Z_u$. So for one of the two sets, which we call $A$, every point of $Z_u$ has a distance less than $\lambda$ from some point of $A$. For $1\le j\le s$ choose $y\in Z_u$ with $v_j(y)>\lambda$ and then $z\in A$ with $d(y,z)<\lambda$. Since the distance of $y$ from $Z\setminus W_j$ is greater than $\lambda$, we have $z\in W_j$.
:::

The cut $V$ has to be small. A set that contains a fibre cannot have the last property.

:::{prf:example} Cuts that contain a fibre
:label: ex-cuts-that-contain-a-fibre

Let $(Z,\pi)$ be an arc of continua with nondegenerate fibres, let $a$ and $b$ be different points of $Z_0$, and let $W_1=Z\setminus\{a\}$, $W_2=Z\setminus\{b\}$, and $U=Z_{(1/3,2/3)}$. Then $(W_1,W_2)$ is a chain with union $Z$, and both links meet every fibre. The set $U$ is open and nonempty, its closure is contained in $W_1$, and it does not meet $Z_0\cup Z_1$. If $L$ and $R$ are any sets with $Z\setminus U=L\cup R$ and if $\frac13<u<\frac23$, then neither $L\cap Z_u$ nor $R\cap Z_u$ meets $W_1$ or $W_2$.
:::

:::{prf:proof}
The sets $W_1$ and $W_2$ are open and cover $Z$, and both contain $Z_1$. So $(W_1,W_2)$ is a chain. Each fibre $Z_u$ has more than one point, and at most one of its points is missing in $W_1$ and at most one in $W_2$. So both sets meet $Z_u$. The closure of $U$ is contained in $Z_{[1/3,2/3]}$, and $a\in Z_0$. So $\overline U\subseteq W_1$. If $\frac13<u<\frac23$, then $Z_u\subseteq U$, and $L\cap Z_u$ and $R\cap Z_u$ are empty.
:::

(sec-chains-that-follow-a-pattern)=
## Chains that follow a pattern

Let a chain cover a pseudo-arc. We look for finer chains that run through its links in a prescribed order, possibly forwards and backwards many times.

:::{prf:definition} Separated chain
:label: def-separated-chain

Let $X$ be a compact Hausdorff space. A *separated chain* in $X$ is a chain $(C_1,\dots,C_n)$ in $X$, with $n\ge1$, such that $\overline{C_i}\cap\overline{C_j}=\emptyset$ whenever $|i-j|\ge2$. It *properly covers* a set $A\subseteq X$ if $A\subseteq C_1\cup\dots\cup C_n$ and $A\cap C_i\ne\emptyset$ for all $i\le n$.
:::

Taut chains ({prf:ref}`def-taut-chain`) are separated. But a separated chain need not cover the space, and its first link can be contained in the closure of the second one.

Patterns are those of {prf:ref}`def-pattern-in-a-chain`. So a pattern is a map $h\colon\{1,\dots,m\}\to\{1,\dots,n\}$ with $|h(i+1)-h(i)|\le1$ for $1\le i<m$, and a chain $(E_1,\dots,E_m)$ follows it in a chain $(D_1,\dots,D_n)$ if $E_i\subseteq D_{h(i)}$ for all $i\le m$. It is convenient to have patterns that begin in the first link and end in the last one.

:::{prf:lemma} Prolonged patterns
:label: lem-prolonged-patterns

Let $h\colon\{1,\dots,m\}\to\{1,\dots,n\}$ be a surjective pattern, and let $h(r)=1$ and $h(s)=n$.

1. There are $M\ge m$ and a surjective pattern $\kappa\colon\{1,\dots,M\}\to\{1,\dots,m\}$ with $\kappa(1)=r$ and $\kappa(M)=s$. The map $h\circ\kappa$ is a surjective pattern with $h(\kappa(1))=1$ and $h(\kappa(M))=n$.
2. Let $\kappa$ be as in (1), and let $(F_1,\dots,F_M)$ be a separated chain in a compact Hausdorff space that follows $h\circ\kappa$ in a separated chain $(D_1,\dots,D_n)$. Let $E_i$ be the union of the sets $F_l$ with $\kappa(l)=i$. Then $(E_1,\dots,E_m)$ is a separated chain with the same union that follows $h$ in $(D_1,\dots,D_n)$.
:::

:::{prf:proof}
(1) Let $\kappa$ take the values $r,r-1,\dots,2$, then $1,2,\dots,m$, and then $m-1,m-2,\dots,s$ in this order. The first part is empty if $r=1$, and the last one if $s=m$. Composites of surjective patterns are surjective patterns.

(2) The sets $E_i$ are open and nonempty, and $E_i\subseteq D_{h(i)}$. If $|i-i'|\ge2$, $\kappa(l)=i$, and $\kappa(l')=i'$, then $|l-l'|\ge2$, because $\kappa$ changes by at most $1$ in each step. So $\overline{F_l}\cap\overline{F_{l'}}=\emptyset$, and hence $\overline{E_i}\cap\overline{E_{i'}}=\emptyset$. Let $i<m$. Since $\kappa$ takes the values $i$ and $i+1$ and changes by at most $1$ in each step, there is $l$ with $\{\kappa(l),\kappa(l+1)\}=\{i,i+1\}$. So $E_i\cap E_{i+1}$ contains the nonempty set $F_l\cap F_{l+1}$.
:::

:::{prf:theorem} Patterns with marked sets
:label: thm-patterns-with-marked-sets

Let $(D_1,\dots,D_n)$ be a separated chain with union $P$ in a pseudo-arc $P$, and let $h\colon\{1,\dots,m\}\to\{1,\dots,n\}$ be a surjective pattern with $h(r)=1$ and $h(s)=n$. Let $A\subseteq D_1$ and $B\subseteq D_n$ be disjoint nonempty closed subsets of $P$. There is a separated chain $(E_1,\dots,E_m)$ with union $P$ that follows $h$ in $(D_1,\dots,D_n)$ such that

$$
A\subseteq E_r\setminus\bigcup_{i\ne r}\overline{E_i},\qquad B\subseteq E_s\setminus\bigcup_{i\ne s}\overline{E_i}.
$$
:::

:::{prf:proof}
*Reduction.* If $m=1$, let $E_1=P$. Let $m\ge2$. Choose $M$ and $\kappa$ as in {prf:ref}`lem-prolonged-patterns`(1). If the theorem holds for the pattern $h\circ\kappa$, with $1$ and $M$ in place of $r$ and $s$, it gives a separated chain $(F_1,\dots,F_M)$. The chain $(E_1,\dots,E_m)$ of {prf:ref}`lem-prolonged-patterns`(2) has the required properties. Indeed $A\subseteq F_1\subseteq E_r$, and $A$ does not meet the closures of the other sets $F_l$. So it does not meet $\overline{E_i}$ for $i\ne r$, and the same argument applies to $B$. Hence we may suppose that $m\ge2$, $r=1$, and $s=m$, so that $h(1)=1$ and $h(m)=n$.

*The case $n=1$.* There is a continuous function $v\colon P\to[1,m]$ with the value $1$ on $A$ and the value $m$ on $B$ ({prf:ref}`thm-urysohn-lemma`). It is surjective, because $P$ is connected. The sets

$$
E_i=v^{-1}\bigl((i-\tfrac23,i+\tfrac23)\bigr)\qquad(1\le i\le m)
$$

cover $P$, and $\overline{E_i}\subseteq v^{-1}([i-\frac23,i+\frac23])$. So they have the required properties.

*The case $n\ge2$.* Let $C_1=D_1\setminus B$, $C_n=D_n\setminus A$, and $C_j=D_j\setminus(A\cup B)$ for $1<j<n$. These open sets cover $P$, because $A\subseteq C_1$ and $B\subseteq C_n$. We have $C_i\cap C_j=\emptyset$ for $|i-j|\ge2$, and $C_1$ and $C_n$ are not empty. So $(C_1,\dots,C_n)$ is a chain ({prf:ref}`lem-chain-from-cover`). Moreover $A\subseteq C_1\setminus C_2$ and $B\subseteq C_n\setminus C_{n-1}$. By {prf:ref}`lem-pattern-realisation` there is a taut chain $(E_1,\dots,E_m)$ with union $P$ and $E_i\subseteq C_{h(i)}\subseteq D_{h(i)}$ for all $i$ such that $A$ is contained in $E_1$ and does not meet $\overline{E_i}$ for $i\ne1$, and $B$ is contained in $E_m$ and does not meet $\overline{E_i}$ for $i\ne m$.
:::

For every surjective pattern $h$ there is a separated chain with union $P$ that follows it in $(D_1,\dots,D_n)$. To see this, apply the theorem to one-point sets $A=\{a\}$ and $B=\{b\}$ with $a\in D_1$, $b\in D_n$, and $a\ne b$. Such points exist, because nonempty open subsets of a nondegenerate continuum are infinite. The assumptions on $A$ and $B$ cannot be omitted.

:::{prf:example} Impossible choices of marked sets
:label: ex-marks-that-cannot-be-prescribed

Let $P$ be a pseudo-arc.

1. Let $(D_1,D_2)$ be a separated chain with union $P$, let $c\in D_1\cap D_2$, and let $h\colon\{1,2,3,4\}\to\{1,2\}$ be the pattern with the values $1,2,1,2$. Then $h(1)=1$ and $h(4)=2$, and $\{c\}$ is a closed subset of $D_1$ and of $D_2$. There is no separated chain $(E_1,E_2,E_3,E_4)$ with $c\in E_1$ and $c\in E_4$.
2. Let $h\colon\{1,2,3\}\to\{1\}$ be the constant pattern. The sets $A=P$ and $B=\emptyset$ are disjoint closed subsets of the only link of the chain $(P)$. There is no separated chain $(E_1,E_2,E_3)$ in $P$ with $A\subseteq E_1$.
:::

:::{prf:proof}
In a separated chain the links $E_1$ and $E_4$ are disjoint, and so are $E_1$ and the nonempty set $E_3$.
:::

(sec-patterns-in-arcs)=
## Patterns in arcs of pseudo-arcs

Let $(Z,\pi)$ be a chainable arc of continua whose fibres are pseudo-arcs, and let $(D_1,\dots,D_n)$ be a separated chain that properly covers every fibre. Given a surjective pattern, we ask for a chain that follows it and properly covers every fibre as well. For this it is not enough that all fibres are pseudo-arcs. They must not become too small.

:::{prf:proposition} An arc with shrinking fibres
:label: prop-arc-with-shrinking-fibres

There are an arc of continua $(X,\pi)$ such that $X$ is chainable and all fibres of $\pi$ are pseudo-arcs, and a point $o\in X_0$, such that every neighbourhood of $o$ contains $X_t$ for all sufficiently small $t>0$. Let $a$ and $b$ be different points of $X_0\setminus\{o\}$, and let $D_1=X\setminus\{a\}$ and $D_2=X\setminus\{b\}$. Then $(D_1,D_2)$ is a separated chain that properly covers $X$ and every fibre of $\pi$, and the following holds.

1. No separated chain that properly covers every fibre follows the pattern with the values $1,2,1$ in $(D_1,D_2)$.
2. For every separated chain $(F_1,\dots,F_u)$ with union $X$ there are an index $i$ and a number $t>0$ with $X_t\subseteq F_i$.
:::

:::{prf:proof}
*The base.* Let $P$ be a pseudo-arc and $c\in P$, and let

$$
B=(P\times\{0\})\cup(\{c\}\times I)\subseteq P\times I.
$$

This is a continuum, because $P\times\{0\}$ and $\{c\}\times I$ are continua with the common point $(c,0)$. It is chainable. Indeed, let $\varepsilon>0$. By {prf:ref}`thm-hereditarily-indecomposable-end-points`(1) there is a surjective $\varepsilon$-map $g\colon P\to I$ with $g(c)=0$. Define $G\colon B\to[-1,1]$ by $G(y,0)=-g(y)$ and $G(c,s)=s$. This is a well-defined continuous surjective map, and it is an $\varepsilon$-map, because the fibre over $-r\le0$ is $g^{-1}(\{r\})\times\{0\}$ and the fibre over $s>0$ is a point. So $B$ is chainable by {prf:ref}`prop-chainable-epsilon-maps`.

*The space $X$.* Let $T$ be a chainable continuum and $\rho\colon T\to B$ a continuous open surjective map whose fibres are pseudo-arcs ({prf:ref}`prop-terminal-pseudo-arc-model`). We collapse the fibres of $\rho$ over $P\times\{0\}$ to points. By {prf:ref}`thm-compact-metrizable` we may assume that $T$ is a subspace of the product $I^{\mathbb{N}}$. For $y\in T$ with $\rho(y)=(e,s)$ let $\kappa(y)=(e,s,sy)\in P\times I\times I^{\mathbb{N}}$, where $sy$ is the sequence $y$ multiplied by $s$. The map $\kappa$ is continuous. Let $X=\kappa(T)$, and let $\bar\rho\colon X\to B$ and $\pi\colon X\to I$ be the maps that send $(e,s,z)$ to $(e,s)$ and to $s$. So $\bar\rho\circ\kappa=\rho$. If $s>0$, then $\kappa$ maps the fibre $T_{(c,s)}$ bijectively onto $\bar\rho^{-1}(\{(c,s)\})=X_s$. If $s=0$, it maps every fibre $T_{(e,0)}$ to the point $(e,0,0)$. So the fibres of $\kappa$ are points or fibres of $\rho$, and they are connected. By {prf:ref}`thm-chainable-permanence`(2) the space $X$ is a chainable continuum. The fibre $X_0=\{(e,0,0):e\in P\}$ is homeomorphic to $P$, and for $s>0$ the fibre $X_s$ is homeomorphic to the pseudo-arc $T_{(c,s)}$ ({prf:ref}`thm-compact-to-hausdorff`). In particular $(X,\pi)$ is an arc of continua, and its fibres are pseudo-arcs.

*The fibres shrink.* Let $o=(c,0,0)$, and let $O$ be an open neighbourhood of $o$ in $X$. The set $\bar\rho(X\setminus O)$ is closed, and it does not contain $(c,0)$, because $o$ is the only point of $X$ over $(c,0)$. So there is $r>0$ with $(c,s)\notin\bar\rho(X\setminus O)$ for $0\le s<r$. This means that $X_s\subseteq O$ for $0<s<r$.

*The chain $(D_1,D_2)$.* The open sets $D_1$ and $D_2$ cover $X$ because $a\ne b$, and every fibre has infinitely many points and so meets $D_1$, $D_2$, and $D_1\cap D_2$.

*Item (1).* Let $(E_1,E_2,E_3)$ be a separated chain. The disjoint compact sets $\overline{E_1}$ and $\overline{E_3}$ have a positive distance $\delta$. By the preceding paragraphs there is $s>0$ with $X_s\subseteq B(o,\delta/2)$. This fibre has a diameter less than $\delta$, so it cannot meet both $E_1$ and $E_3$.

*Item (2).* One of the links $F_i$ contains $o$, and so it contains $X_t$ for small $t>0$.
:::

The map $\pi$ of the proposition is not open. If $O\subseteq X$ is an open set that meets $X_0$ and whose closure does not contain $o$, then $\pi(O)$ contains $0$ but no small number $t>0$. Item (2) will be compared with {prf:ref}`cor-three-consecutive-links`. The next theorem shows that shrinking fibres, and fibres that leave one of the extreme links in the limit, are the only obstruction.

:::{prf:theorem} Patterns in arcs of pseudo-arcs
:label: thm-patterns-in-arcs

Let $(Z,\pi)$ be an arc of continua such that $Z$ is chainable and all fibres of $\pi$ are pseudo-arcs. Let $(D_1,\dots,D_n)$ be a separated chain with union $Z$ each of whose links meets every fibre. Suppose that every nonempty compact set $K\subseteq Z$ that is the limit of a sequence of fibres in the Hausdorff metric has more than one point and meets $D_1$ and $D_n$. This is the case if $\pi$ is open, in particular if $(Z,\pi)$ is an arc of pseudo-arcs.

For every surjective pattern $h\colon\{1,\dots,m\}\to\{1,\dots,n\}$ there is a separated chain $(E_1,\dots,E_m)$ with union $Z$ that follows $h$ in $(D_1,\dots,D_n)$ and each of whose links meets every fibre.
:::

:::{prf:proof}
If $\pi$ is open, every limit of a sequence of fibres is a fibre, because $I$ is compact and $Z_t$ depends continuously on $t$. So the hypothesis is satisfied.

If $m=1$, then $n=1$, and we take $E_1=Z$. Let $m\ge2$. By {prf:ref}`lem-prolonged-patterns` it is enough to consider surjective patterns with $h(1)=1$ and $h(m)=n$, because unions of links that meet every fibre meet every fibre.

*Step 1: two open sets that meet every fibre.* We construct open sets $U_A,U_B\subseteq Z$ that meet every fibre such that

$$
\overline{U_A}\subseteq D_1,\qquad\overline{U_B}\subseteq D_n,\qquad\overline{U_A}\cap\overline{U_B}=\emptyset .
$$

For $j\in\{1,n\}$ let $v_j(z)=\min\{1,d(z,Z\setminus D_j)\}$ for $z\in Z$, and $v_j=1$ if $D_j=Z$. This is a $1$-Lipschitz function that is positive exactly on $D_j$. The closure of the set of fibres in $\mathcal{K}(Z)$ is compact. The functions $K\mapsto\operatorname{diam}K$ and $K\mapsto\max_Kv_j$ are continuous, and by hypothesis they are positive on this closure. So there is $\rho>0$ such that $\operatorname{diam}Z_t>2\rho$ and $\max_{Z_t}v_j>4\rho$ for all $t\in I$ and $j\in\{1,n\}$.

For all $t\in I$ and $j\in\{1,n\}$ there is a subcontinuum $K$ of $Z_t$ of diameter at least $\rho$ with $v_j>2\rho$ on $K$. To see this, let $z\in Z_t$ with $v_j(z)>4\rho$, let $F=\{y\in Z_t:d(y,z)\le\rho\}$, and let $K$ be the component of $F$ that contains $z$. Since $\operatorname{diam}Z_t>2\rho$, we have $F\ne Z_t$. By {prf:ref}`thm-boundary-bumping` the set $K$ meets the frontier of $F$ in $Z_t$, whose points have distance $\rho$ from $z$. On $K$ we have $v_j>4\rho-\rho$.

Let $\varphi\colon Z\to I$ be a $\rho$-map ({prf:ref}`prop-chainable-epsilon-maps`). By {prf:ref}`prop-epsilon-maps`(1) there is an integer $N\ge1$ such that $|\varphi(y)-\varphi(y')|<\frac1N$ implies $d(y,y')<\rho$. So if $K$ is a subcontinuum of diameter at least $\rho$, then $\varphi(K)$ is an interval of length at least $\frac1N$. Such an interval contains one of the numbers $a_k=\frac{4k+1}{4N}$ and one of the numbers $b_k=\frac{4k+3}{4N}$ with $0\le k<N$. Let $W_A$ and $W_B$ be the sets of all $s\in I$ that have a distance less than $\frac1{8N}$ from some $a_k$ and from some $b_k$, respectively. Since $|a_k-b_l|\ge\frac1{2N}$ for all $k$ and $l$, we have $\overline{W_A}\cap\overline{W_B}=\emptyset$. Put

$$
U_A=\{z\in Z:v_1(z)>2\rho,\ \varphi(z)\in W_A\},\qquad U_B=\{z\in Z:v_n(z)>2\rho,\ \varphi(z)\in W_B\}.
$$

By the previous remarks these open sets meet every fibre. On $\overline{U_A}$ we have $v_1\ge2\rho$, and on $\overline{U_B}$ we have $v_n\ge2\rho$. So the closures are contained in $D_1$ and $D_n$, and they are disjoint.

*Step 2: chains near one fibre.* Let $t\in I$. We show that there are open sets $C_1,\dots,C_m$ in $Z$ with $C_k\subseteq D_{h(k)}$ and with $\overline{C_k}\cap\overline{C_l}=\emptyset$ for $|k-l|\ge2$, and an open neighbourhood $J$ of $t$ in $I$ such that

- (a) $Z_J\subseteq C_1\cup\dots\cup C_m$;
- (b) $Z_J\cap\overline{U_A}$ is contained in $C_1$ and does not meet $\overline{C_k}$ for $k\ge2$;
- (c) $Z_J\cap\overline{U_B}$ is contained in $C_m$ and does not meet $\overline{C_k}$ for $k\le m-1$.

The sets $D_j\cap Z_t$ are nonempty, and they form a separated chain in the pseudo-arc $Z_t$ by {prf:ref}`lem-chain-from-cover`. By {prf:ref}`thm-patterns-with-marked-sets` there is a separated chain $(C'_1,\dots,C'_m)$ with union $Z_t$ that follows $h$ in it, such that $\overline{U_A}\cap Z_t$ is contained in $C'_1$ and does not meet $\overline{C'_k}$ for $k\ge2$, and $\overline{U_B}\cap Z_t$ is contained in $C'_m$ and does not meet $\overline{C'_k}$ for $k\le m-1$. For $\delta>0$ let $C_k$ be the set of all $z\in D_{h(k)}$ with

$$
d(z,C'_k)<\delta\quad\text{and}\quad d(z,C'_k)<d(z,Z_t\setminus C'_k),
$$

where the second condition is void if $C'_k=Z_t$. These sets are open in $Z$, and $C_k\cap Z_t=C'_k$, because $C'_k$ is open in $Z_t$. We have $\overline{C_k}\subseteq\{z\in Z:d(z,C'_k)\le\delta\}$. So if $\delta$ is small enough, $\overline{C_k}\cap\overline{C_l}=\emptyset$ for $|k-l|\ge2$, and the closed sets $\overline{U_A}\cap Z_t$ and $\overline{U_B}\cap Z_t$ do not meet the sets $\overline{C_k}$ from which they have to be disjoint. Then the closed sets

$$
Z\setminus(C_1\cup\dots\cup C_m),\quad\overline{U_A}\setminus C_1,\quad\overline{U_A}\cap\overline{C_k}\ (k\ge2),\quad\overline{U_B}\setminus C_m,\quad\overline{U_B}\cap\overline{C_k}\ (k\le m-1)
$$

do not meet $Z_t$. Their images under $\pi$ are closed and do not contain $t$, and we let $J$ be the complement of the union of these images.

*Step 3: a partition of $Z$.* By {prf:ref}`thm-lebesgue-number` there are numbers $0=\tau_0<\tau_1<\dots<\tau_\ell=1$ such that each interval $[\tau_{i-1},\tau_i]$ is contained in a set $J_i$ that belongs to sets $C^i_1,\dots,C^i_m$ as in Step 2. For $0<i<\ell$ choose $\alpha_i<\tau_i<\beta_i$ with $[\alpha_i,\beta_i]\subseteq J_i\cap J_{i+1}$ such that $\beta_i<\alpha_{i+1}$ for $0<i<\ell-1$. Let $\alpha_0=0$ and $\beta_\ell=1$. Then $[\alpha_{i-1},\beta_i]\subseteq J_i$ for $1\le i\le\ell$.

Let $0<i<\ell$. Choose a point $x_i\in U_A\cap Z_{\tau_i}$. {prf:ref}`lem-cuts-between-fibres` gives an open set $V_i$ and disjoint closed sets $L_i$ and $R_i$ with

$$
\overline{V_i}\subseteq U_A\cap Z_{(\alpha_i,\beta_i)},\qquad Z\setminus V_i=L_i\cup R_i,\qquad L_i\subseteq Z_{[0,\beta_i)},\qquad R_i\subseteq Z_{(\alpha_i,1]} .
$$

The last two inclusions hold because $Z_{[\beta_i,1]}\subseteq R_i$ and $Z_{[0,\alpha_i]}\subseteq L_i$. Let $R_0=L_\ell=Z$, and for $1\le i\le\ell$ let $K_i=R_{i-1}\cap L_i$. These sets are closed, and $K_i\subseteq Z_{[\alpha_{i-1},\beta_i]}\subseteq Z_{J_i}$.

The sets $K_1,\dots,K_\ell$ are pairwise disjoint. Indeed $K_i\cap K_{i+1}\subseteq L_i\cap R_i=\emptyset$, and for $j\ge i+2$ we have $K_i\subseteq Z_{[0,\beta_i)}$ and $K_j\subseteq Z_{(\alpha_{j-1},1]}$ with $\beta_i<\alpha_{j-1}$. Together with $V_1,\dots,V_{\ell-1}$ they cover $Z$. To see this, let $z\in Z$ be a point outside all $V_i$, and let $i$ be the least index with $z\in L_i$. If $i>1$, then $z\notin L_{i-1}\cup V_{i-1}$ and so $z\in R_{i-1}$. In each case $z\in K_i$.

*Step 4: the chain.* Choose open sets $O_i\supseteq K_i$ with pairwise disjoint closures such that $\overline{O_i}\subseteq Z_{J_i}$ ({prf:ref}`thm-compact-normal`). Let

$$
E_1=U_A\cup\bigcup_{i=1}^\ell(O_i\cap C^i_1),\qquad E_k=\bigcup_{i=1}^\ell(O_i\cap C^i_k)\quad(2\le k\le m).
$$

These sets are open, and $E_k\subseteq D_{h(k)}$, since $U_A\subseteq D_1$. They cover $Z$, because $V_i\subseteq U_A$ for $0<i<\ell$ and $K_i\subseteq O_i\cap Z_{J_i}\subseteq E_1\cup\dots\cup E_m$ by (a).

Let $k<l$ and $l-k\ge2$. Then $\overline{O_i\cap C^i_k}$ and $\overline{O_{i'}\cap C^{i'}_l}$ are disjoint. For $i\ne i'$ this follows from the choice of the sets $O_i$, and for $i=i'$ from Step 2. The sets $\overline{U_A}$ and $\overline{O_i\cap C^i_l}$ are disjoint by (b), because the second one is contained in $Z_{J_i}\cap\overline{C^i_l}$ and $l\ge2$. So $\overline{E_k}\cap\overline{E_l}=\emptyset$.

Finally let $t\in I$. The fibre $Z_t$ meets $U_A$ and hence $E_1$. It contains a point $z\in U_B$. This point is not in $U_A$ and so it is in no $V_i$. Hence $z\in K_i$ for some $i$, and $z\in O_i\cap Z_{J_i}\cap U_B\subseteq E_m$ by (c). So $Z_t$ meets $E_1$ and $E_m$. By {prf:ref}`lem-chain-from-cover`, applied to the sets $E_k\cap Z_t$, the indices of the links that meet $Z_t$ are consecutive. Hence $Z_t$ meets all links, and it meets $E_k\cap E_{k+1}$ for $k<m$. So $(E_1,\dots,E_m)$ is a separated chain with the required properties.
:::

If the links of a chain are small enough, it can be mapped to a given pattern in such a way that on every fibre each value is taken several times in a row.

:::{prf:corollary} Three consecutive links
:label: cor-three-consecutive-links

Let $(Z,\pi)$ be an arc of continua such that $Z$ is chainable and all fibres of $\pi$ are pseudo-arcs. Let $(D_1,\dots,D_n)$ be a separated chain with union $Z$ each of whose links meets every fibre. Suppose that $\pi$ is open, or more generally that every nonempty compact set $K\subseteq Z$ that is the limit of a sequence of fibres in the Hausdorff metric has more than one point and meets $D_1$ and $D_n$. Let $g\colon\{1,\dots,q\}\to\{1,\dots,n\}$ be a surjective pattern.

There is $\varepsilon>0$ such that for every separated chain $(F_1,\dots,F_u)$ with union $Z$ whose links have diameters less than $\varepsilon$ there is a surjective pattern $R\colon\{1,\dots,u\}\to\{1,\dots,q\}$ with the following properties. We have $F_i\subseteq D_{g(R(i))}$ for all $i\le u$. If $a\le b$ and $F_a\cup\dots\cup F_b$ contains a fibre of $\pi$, then for every $j\le q$ there is an $i$ with $a\le i\le b-2$ and $R(i)=R(i+1)=R(i+2)=j$.
:::

:::{prf:proof}
Let $h\colon\{1,\dots,5q\}\to\{1,\dots,n\}$ be the surjective pattern with $h(5j-c)=g(j)$ for $1\le j\le q$ and $0\le c\le4$. {prf:ref}`thm-patterns-in-arcs` gives a separated chain $(E_1,\dots,E_{5q})$ with union $Z$ that follows $h$ in $(D_1,\dots,D_n)$ and each of whose links meets every fibre. By {prf:ref}`thm-lebesgue-number` there is $\varepsilon>0$ such that every nonempty subset of $Z$ of diameter less than $\varepsilon$ is contained in one of the sets $E_k$.

Let $(F_1,\dots,F_u)$ be as in the statement. For every $i$ choose $\lambda(i)$ with $F_i\subseteq E_{\lambda(i)}$, and let $R(i)=j$ if $5j-4\le\lambda(i)\le5j$. Then $F_i\subseteq D_{h(\lambda(i))}=D_{g(R(i))}$. As $F_i$ meets $F_{i+1}$, we have $|\lambda(i+1)-\lambda(i)|\le1$ and hence $|R(i+1)-R(i)|\le1$.

Let $Z_t\subseteq F_a\cup\dots\cup F_b$. A point of $Z_t\cap E_1$ lies in some $F_i$ with $a\le i\le b$. Then $E_1\cap E_{\lambda(i)}\ne\emptyset$ and so $\lambda(i)\le2$. In the same way there is $i'$ with $a\le i'\le b$ and $\lambda(i')\ge5q-1$. Let $i<i'$; the other case is symmetric. Let $1\le j\le q$. Since $\lambda(i)\le2\le5j-3$ and $\lambda(i')\ge5q-1\ge5j-1$, there is a greatest index $e<i'$ with $e\ge i$ and $\lambda(e)\le5j-3$, and a least index $e'>e$ with $\lambda(e')\ge5j-1$. As $\lambda$ changes by at most $1$ in each step, $\lambda(e)=5j-3$, $\lambda(e')=5j-1$, and $\lambda=5j-2$ strictly between $e$ and $e'$. So $e'\ge e+2$, and $R$ has the value $j$ on $\{e,e+1,\dots,e'\}$. Since $Z$ contains a fibre, $R$ is surjective.
:::

For the arc of {prf:ref}`prop-arc-with-shrinking-fibres` there is no such $\varepsilon$, even if $n=q=2$ and $g$ is the identity, because a single link can contain a fibre.

(sec-homeomorphisms-following-chain-maps)=
## Homeomorphisms that follow a map of chains

Let two arcs of pseudo-arcs be covered by chains, and let a map between the chains be given. We look for a homeomorphism over $I$ that maps each link into the corresponding link, and that has prescribed values on some of the fibres. In general there is none, but there is one if the links of the target are enlarged by a few neighbouring links.

:::{prf:proposition} Homeomorphisms that follow a map of chains
:label: prop-homeomorphisms-following-chain-maps

Let $(X,p)$ and $(Y,q)$ be arcs of pseudo-arcs, let $(C_1,\dots,C_m)$ and $(D_1,\dots,D_n)$ be separated chains with unions $X$ and $Y$, and let $H\colon\{1,\dots,m\}\to\{1,\dots,n\}$ be a pattern, that is, $|H(i+1)-H(i)|\le1$ for $1\le i<m$. Let $S\subseteq I$ be a closed set and $k\colon X_S\to Y_S$ a homeomorphism with $q\circ k=p$ on $X_S$. Suppose that the following conditions hold.

1. We have $k(C_i\cap X_S)\subseteq D_{H(i)}$ for all $i\le m$.
2. If $t\in I$ and $1\le a\le b\le m$ are such that $(C_a,\dots,C_b)$ properly covers $X_t$, then the links $D_j$ with $j\in H(\{a,\dots,b\})$ cover $Y_t$, and each of them meets $Y_t$.

Then there is a homeomorphism $F\colon X\to Y$ that extends $k$ and satisfies $q\circ F=p$ and

$$
F(C_i)\subseteq\bigcup_{|j-H(i)|\le3}D_j\qquad\text{for all }i\le m,
$$

where the union is over the indices $j\in\{1,\dots,n\}$.
:::

:::{prf:proof}
Let $(\varphi_i)$ and $(\psi_j)$ be partitions of unity on $X$ and $Y$ with $\operatorname{supp}\varphi_i\subseteq C_i$ and $\operatorname{supp}\psi_j\subseteq D_j$ ({prf:ref}`thm-partition-of-unity-normal`), and let

$$
u=\sum_{i=1}^mH(i)\varphi_i\colon X\to\mathbb{R},\qquad v=\sum_{j=1}^nj\psi_j\colon Y\to\mathbb{R}.
$$

If $x\in C_i$, then $\varphi_l(x)>0$ only for $|l-i|\le1$. So $|u(x)-H(i)|\le1$ for $x\in C_i$, and in the same way $|v(y)-j|\le1$ for $y\in D_j$. Consider the relatively open subset

$$
R=\{(x,y)\in X\times Y:p(x)=q(y),\ |u(x)-v(y)|<\tfrac94\}
$$

of $X\times_IY=\{(x,y)\in X\times Y:p(x)=q(y)\}$.

*For every $t\in I$ the set $R$ contains the graph of a homeomorphism $X_t\to Y_t$.* By {prf:ref}`lem-chain-from-cover` the indices of the links $C_i$ that meet $X_t$ form an interval $\{a,\dots,b\}$, and $(C_a,\dots,C_b)$ properly covers $X_t$. The set $H(\{a,\dots,b\})$ is an interval $\{c,\dots,e\}$ of integers. Every $x\in X_t$ belongs to some $C_i$ with $a\le i\le b$, so $c-1\le u(x)\le e+1$. There is $i\in\{a,\dots,b\}$ with $H(i)=c$, and $u\le c+1$ on the nonempty set $C_i\cap X_t$. In the same way $u\ge e-1$ at some point of $X_t$. By (2) the same four estimates hold for $v$ on $Y_t$. So if $u(X_t)=[u_0,u_1]$ and $v(Y_t)=[v_0,v_1]$, then $u_0,v_0\in[c-1,c+1]$ and $u_1,v_1\in[e-1,e+1]$, and hence $|u_0-v_0|\le2$ and $|u_1-v_1|\le2$.

If $u_0<u_1$ and $v_0<v_1$, let $\ell$ be the increasing affine map from $[v_0,v_1]$ onto $[u_0,u_1]$. Then $|\ell(s)-s|\le2$ for all $s$. By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-chainable-images`(2), applied to the surjective maps $u\colon X_t\to[u_0,u_1]$ and $\ell\circ v\colon Y_t\to[u_0,u_1]$, there is a homeomorphism $k_t\colon X_t\to Y_t$ with $|\ell(v(k_t(x)))-u(x)|<\frac14$ and so $|v(k_t(x))-u(x)|<\frac94$ for all $x\in X_t$. If $u_0=u_1$ or $v_0=v_1$, then $|u(x)-v(y)|\le2$ for all $x\in X_t$ and $y\in Y_t$, and every homeomorphism $X_t\to Y_t$ will do.

*The graph of $k$ is contained in $R$.* Let $x\in X_S$. If $\varphi_i(x)>0$, then $x\in C_i$ and $k(x)\in D_{H(i)}$ by (1), and so $|v(k(x))-H(i)|\le1$. As $u(x)$ is a convex combination of these numbers $H(i)$, we get $|v(k(x))-u(x)|\le1$.

The fibres of $p$ and $q$ are terminal ({prf:ref}`prop-arcs-of-pseudo-arcs-exist`). By {prf:ref}`thm-fibre-interpolation` there is a homeomorphism $F\colon X\to Y$ with $q\circ F=p$ that extends $k$ and has its graph in $R$. Let $x\in C_i$ and $y=F(x)$. Then $|v(y)-H(i)|<\frac94+1$. The indices $j$ with $\psi_j(y)>0$ are one index or two consecutive ones, and $v(y)$ is a convex combination of them. So there is $j$ with $\psi_j(y)>0$ and $|j-v(y)|\le\frac12$. Then $y\in D_j$ and $|j-H(i)|<\frac12+\frac94+1<4$.
:::

Condition (1) says nothing about the links that do not meet $X_S$. This is why we cannot expect that $F(C_i)\subseteq D_{H(i)}$.

:::{prf:example} A chain map that no homeomorphism follows
:label: ex-chain-maps-not-followed

Let $(Z,\pi)$ be an arc of pseudo-arcs, let $S\subseteq I$ be a finite set, and let $t\in S$ with $t<1$. For $s\in S$ let $k_s\colon Z_s\to Z_s$ be a homeomorphism, and suppose that $k_t$ is not the identity. There is a nonempty open set $V\subseteq Z$ with the following properties.

1. The set $V$ does not meet $Z_s$ for $s\in S$ and contains no fibre of $\pi$.
2. The separated chains $(C_1,C_2)=(D_1,D_2)=(Z,V)$, the identity map $H$ of $\{1,2\}$, and the map $k$ that is equal to $k_s$ on $Z_s$ for $s\in S$ satisfy the conditions (1) and (2) of {prf:ref}`prop-homeomorphisms-following-chain-maps`.
3. No continuous map $F\colon Z\to Z$ that extends $k$ satisfies $F(V)\subseteq V$.
:::

:::{prf:proof}
Let $x\in Z_t$ be a point with $k_t(x)\ne x$. Let $W$ be an open neighbourhood of $x$ whose closure does not contain $k_t(x)$ and whose diameter is less than the diameter of every fibre. Choose $\eta>0$ such that $(t,t+\eta)\subseteq I$ contains no point of $S$, and let

$$
V=W\cap Z_{(t,t+\eta)} .
$$

Then (1) holds. If $W'\subseteq W$ is a neighbourhood of $x$, then $\pi(W')$ is a neighbourhood of $t$, because $\pi$ is open. So $W'$ meets $Z_{(t,t+\eta)}$. Hence $V\ne\emptyset$ and $x\in\overline V$.

(2) The pair $(Z,V)$ is a separated chain. Condition (1) of the proposition holds for $C_1=Z$ trivially, and for $C_2=V$ because $V\cap Z_S=\emptyset$. Condition (2) holds because the two chains are equal and $H$ is the identity.

(3) If $F$ is continuous and $F(V)\subseteq V$, then $F(x)\in\overline V\subseteq\overline W$. So $F(x)\ne k_t(x)$.
:::

It is enough that $S$ contains one point $t<1$ and that $k_t$ moves one point. Since $V$ contains no fibre, $(Z)$ is the only chain of consecutive links in $(Z,V)$ that covers a fibre and has no superfluous link. So conditions on the smallest subchains that cover the sets $Z_{[a,b]}$ do not exclude the example.

If a subchain covers a fibre, it also covers the fibres that are close enough to it. But if the chain is fine and no link of the subchain is superfluous, no distance is sufficient for all fibres at once.

:::{prf:proposition} Smallest subchains that cover a fibre
:label: prop-smallest-subchains-covering-a-fibre

Let $(Z,\pi)$ be an arc of continua, for example an arc of pseudo-arcs, and let $(C_1,\dots,C_n)$ be a chain with union $Z$ whose links have diameters less than the distance of $Z_0$ from $Z_1$. There is $b\in I$ with the following property. For every $\delta>0$ there are $s\in I$ with $|s-b|<\delta$ and a sequence of consecutive links $(C_i,\dots,C_j)$ that covers $Z_s$ and no longer covers it if one of its links is omitted, but that does not cover $Z_b$.
:::

:::{prf:proof}
Let $O$ be the union of the links that meet $Z_0$. By {prf:ref}`lem-chain-from-cover`, applied to the connected space $Z_0$ and the sets $C_i\cap Z_0$, the indices of these links are consecutive. By the condition on the diameters none of these links meets $Z_1$. So the set $T$ of all $s\in I$ with $Z_s\subseteq O$ contains $0$ and not $1$. It is open in $I$, because its complement is the image of the compact set $Z\setminus O$ under $\pi$. Let $b$ be the least element of the compact set $I\setminus T$. Then $b>0$, and $[0,b)\subseteq T$.

Let $\delta>0$, and choose $s\in[0,b)$ with $b-s<\delta$. Among the sequences of consecutive links that meet $Z_0$ and that together cover $Z_s$, choose one with the least number of links. Then its first and its last link cannot be omitted. Suppose that a link between them can be omitted. Then $Z_s$ is covered by the union of the links before it and the union of the links after it. These two open sets are disjoint. Each of them meets $Z_s$, because otherwise the first or the last link could be omitted. This contradicts the connectedness of $Z_s$. The links that we have chosen are contained in $O$, and $Z_b$ is not, because $b\notin T$.
:::

In a chainable arc of continua such chains exist with arbitrarily small links.

(sec-one-dimensional-spaces-and-graphs)=
## Light maps of one-dimensional spaces

The rest of this page treats decompositions into pseudo-arcs whose quotient space is not an arc, but any compact metrizable space of dimension at most one. We use the small inductive dimension of {prf:ref}`def-small-inductive-dimension`. So $\operatorname{ind}D\le1$ means that every point of $D$ has arbitrarily small open neighbourhoods with zero-dimensional frontiers. Recall that a compact Hausdorff space is zero-dimensional if and only if it is totally disconnected ({prf:ref}`thm-locally-compact-totally-disconnected`). So a continuous map on a compact metrizable space to a Hausdorff space is light ({prf:ref}`def-light-map`) if and only if its fibres are zero-dimensional. We show that the spaces of dimension at most one are those that have light maps with small fibres to graphs.

:::{prf:definition} Finite graph
:label: def-finite-graph

A *finite graph* is a topological space that is homeomorphic to the union $G\subseteq\mathbb{R}^n$ of a finite nonempty set of segments with different end points such that any two different segments of the set are disjoint or have exactly one point in common, which is an end point of both. The segments are the *edges* of $G$, and their end points are its *vertices*.
:::

The interval $I$ and the circle are finite graphs. An edge can be divided into several edges by new vertices, and this does not change the space.

:::{prf:proposition} One-dimensional spaces and maps to graphs
:label: prop-one-dimensional-spaces-and-graphs

For a nonempty compact metric space $D$ the following conditions are equivalent.

- (a) We have $\operatorname{ind}D\le1$.
- (b) There is a light map $D\to I$.
- (c) For every $\varepsilon>0$ there is a light map from $D$ to a finite graph whose fibres have diameters less than $\varepsilon$.

If they hold, the light maps $D\to I$ form a dense subset of the space of all continuous maps $D\to I$ with the metric $(f,g)\mapsto\|f-g\|=\sup_{x\in D}|f(x)-g(x)|$.
:::

:::{prf:proof}
*A remark on unions.* Let $B$ be a compact metric space that is the union of finitely many closed zero-dimensional subspaces $B_1,\dots,B_k$. Then $B$ is zero-dimensional. Otherwise $B$ has a component $C$ with more than one point. By {prf:ref}`thm-baire-category` one of the sets $C\cap B_i$ contains a nonempty open subset $O$ of the continuum $C$. Let $x\in O$, and let $F\subseteq O$ be a closed neighbourhood of $x$ in $C$ with $F\ne C$. The component of $x$ in $F$ meets the frontier of $F$ in $C$ ({prf:ref}`thm-boundary-bumping`), which does not contain $x$. So $B_i$ contains a connected set with more than one point, which is impossible.

*(a) implies (b), and the last claim.* Let $\mathcal{M}$ be the space of continuous maps $D\to I$. It is a complete metric space ({prf:ref}`thm-function-space-complete`). For $n\ge1$ let $\mathcal{M}_n$ be the set of all $g\in\mathcal{M}$ such that every fibre of $g$ is the union of finitely many pairwise disjoint closed sets of diameter less than $\frac1n$. Let $g$ belong to all $\mathcal{M}_n$. A connected subset of a fibre of $g$ is contained in one of finitely many disjoint closed sets of diameter less than $\frac1n$, for every $n$. So it has at most one point, and $g$ is light. By {prf:ref}`thm-baire-category` it is enough to prove that each $\mathcal{M}_n$ is open and dense.

Let $g\in\mathcal{M}_n$. For $s\in I$ the fibre $g^{-1}(\{s\})$ is contained in the union of finitely many open sets with pairwise disjoint closures of diameter less than $\frac1n$. As $g$ is a closed map, this union contains $g^{-1}([s-2\delta_s,s+2\delta_s])$ for some $\delta_s>0$. Finitely many intervals $(s-\delta_s,s+\delta_s)$ cover $I$. Let $\delta$ be the least of the corresponding numbers $\delta_s$. If $g'\in\mathcal{M}$ and $\|g'-g\|<\delta$, each fibre of $g'$ is contained in one of the sets $g^{-1}([s-2\delta_s,s+2\delta_s])$. So $g'\in\mathcal{M}_n$, and $\mathcal{M}_n$ is open.

To prove that $\mathcal{M}_n$ is dense, let $g\in\mathcal{M}$ and $\varepsilon>0$. Choose $\mu\in(0,\frac1n)$ such that $d(x,y)<\mu$ implies $|g(x)-g(y)|<\varepsilon$. By (a) there are open sets $U_1,\dots,U_l$ of diameter less than $\mu$ that cover $D$ and have zero-dimensional frontiers. Let $B$ be the union of the frontiers, and let

$$
Q_i=U_i\setminus(\overline{U_1}\cup\dots\cup\overline{U_{i-1}})\qquad(1\le i\le l).
$$

The sets $Q_i$ are open and pairwise disjoint. They cover $D\setminus B$, since $x\in D\setminus B$ belongs to $Q_i$ for the least $i$ with $x\in U_i$. By the remark $B$ is zero-dimensional, so it has a partition into nonempty clopen subsets $B_1,\dots,B_k$ of diameter less than $\mu$ ({prf:ref}`thm-clopen-partitions`(3)). Choose different numbers $r_1,\dots,r_k\in[0,1)$ with $|r_c-g(x)|<2\varepsilon$ for $x\in B_c$. This is possible, since the values of $g$ on $B_c$ differ by less than $\varepsilon$ from each other. We construct $g'\in\mathcal{M}$ with $\|g'-g\|\le4\varepsilon$ and open sets $N_c\supseteq B_c$ such that

$$
g'=r_c\text{ on }B_c\qquad\text{and}\qquad g'\ne r_c\text{ on }N_c\setminus B_c\qquad(1\le c\le k).
$$

The function on $B$ that is equal to $r_c-g$ on $B_c$ has a continuous extension $e\colon D\to[-2\varepsilon,2\varepsilon]$. Let $g_1=\max\{0,\min\{1,g+e\}\}$. Then $g_1=r_c$ on $B_c$ and $\|g_1-g\|\le2\varepsilon$. Let $\varepsilon'>0$ be smaller than $\varepsilon$ and all $1-r_c$. Choose open sets $N'_c\supseteq B_c$ with pairwise disjoint closures such that $|g_1-r_c|<\varepsilon'$ on $N'_c$, and open sets $N_c$ with $B_c\subseteq N_c\subseteq\overline{N_c}\subseteq N'_c$. Let $\chi\colon D\to I$ be a continuous function that is $1$ on all $\overline{N_c}$ and $0$ outside $\bigcup_cN'_c$. Let $g'=g_1$ outside $\bigcup_cN'_c$, and

$$
g'(x)=(1-\chi(x))g_1(x)+\chi(x)\bigl(r_c+\min\{\varepsilon',d(x,B_c)\}\bigr)\qquad\text{for }x\in N'_c .
$$

This is a continuous map to $I$ with $|g'-g_1|\le2\varepsilon'$, and it has the required properties.

We show that $g'\in\mathcal{M}_n$. Let $F$ be a fibre of $g'$ over $s\in I$. If $s$ is none of the numbers $r_c$, then $F\cap B=\emptyset$. So the compact set $F$ is the union of the sets $F\cap Q_i$, which are relatively open in $F$ and pairwise disjoint, hence closed, and have diameters less than $\mu$. If $s=r_c$, then $F\cap B=B_c$ and $F\cap N_c=B_c$. So $F$ is the union of $B_c$ and of the compact set $F\setminus N_c$, which is disjoint from $B$ and hence the union of the pairwise disjoint closed sets $(F\setminus N_c)\cap Q_i$. All these sets have diameters less than $\mu<\frac1n$.

*(b) implies (c).* Let $g\colon D\to I$ be light and $\varepsilon>0$. For $s\in I$ the compact zero-dimensional space $g^{-1}(\{s\})$ has a finite partition into clopen sets of diameter less than $\varepsilon$. They have pairwise disjoint open neighbourhoods in $D$ of diameter less than $\varepsilon$, and the union of these neighbourhoods contains $g^{-1}(J)$ for some open neighbourhood $J$ of $s$ in $I$. By {prf:ref}`thm-lebesgue-number` there are numbers $0=t_0<t_1<\dots<t_m=1$ such that every set $g^{-1}([t_{i-1},t_i])$ is the union of a finite family of pairwise disjoint closed sets $C_{i,a}$, $a\in A_i$, of diameter less than $\varepsilon$. For $1\le i<m$ let $E_i$ be the set of all pairs $(a,a')\in A_i\times A_{i+1}$ such that the set

$$
N_{i,a,a'}=C_{i,a}\cap C_{i+1,a'}
$$

is not empty. These sets with $(a,a')\in E_i$ form a partition of $g^{-1}(\{t_i\})$ into closed sets. Choose pairwise disjoint open sets $O_{i,a,a'}\supseteq N_{i,a,a'}$ of diameter less than $\varepsilon$ such that $O_{i,a,a'}$ does not meet $C_{i,c}$ for $c\ne a$ and does not meet $C_{i+1,c}$ for $c\ne a'$. There is $\delta>0$, smaller than all numbers $\frac12(t_i-t_{i-1})$, such that for $1\le i<m$ the set $g^{-1}([t_i-\delta,t_i+\delta])$ is contained in the union of the sets $O_{i,a,a'}$ with $(a,a')\in E_i$. Let

$$
N'_{i,a,a'}=O_{i,a,a'}\cap g^{-1}([t_i-\delta,t_i+\delta]).
$$

These sets are closed, because for fixed $i$ they form a finite partition of a closed set into relatively open subsets.

We define the graph. Let $t_i^-=t_{i-1}+\delta$ for $i>1$ and $t_1^-=0$, and let $t_i^+=t_i-\delta$ for $i<m$ and $t_m^+=1$. For every $i\le m$ and $a\in A_i$ there are two vertices $l_{i,a}$ and $r_{i,a}$, which are different unit vectors of the standard basis of $\mathbb{R}^{2k}$, where $k$ is the number of all pairs $(i,a)$. The edges are the segments from $l_{i,a}$ to $r_{i,a}$ for all $(i,a)$ and the segments from $r_{i,a}$ to $l_{i+1,a'}$ for $1\le i<m$ and $(a,a')\in E_i$. Two of these segments have at most one point in common, and then it is an end point of both, because the unit vectors are linearly independent. Let $G$ be the union of the segments. We define $\gamma\colon D\to G$ on $C_{i,a}\cap g^{-1}([t_i^-,t_i^+])$ as the composite of $g$ and the affine map from $[t_i^-,t_i^+]$ onto the segment from $l_{i,a}$ to $r_{i,a}$, and on $N'_{i,a,a'}$ as the composite of $g$ and the affine map from $[t_i-\delta,t_i+\delta]$ onto the segment from $r_{i,a}$ to $l_{i+1,a'}$. Finitely many closed sets of these two kinds cover $D$. Two sets of the same kind with different indices are disjoint. If $x\in N'_{i,a,a'}$ belongs to a set of the first kind, then $g(x)=t_i-\delta$ and the set belongs to an index $(i,c)$, or $g(x)=t_i+\delta$ and it belongs to an index $(i+1,c)$. In the first case $c=a$ by the choice of $O_{i,a,a'}$, and both definitions give $\gamma(x)=r_{i,a}$. In the second case $c=a'$, and both give $\gamma(x)=l_{i+1,a'}$. So $\gamma$ is well defined and continuous. Every fibre of $\gamma$ is contained in a fibre of $g$ and in one of the sets $C_{i,a}$ or $N'_{i,a,a'}$. Indeed, a fibre over a vertex $r_{i,a}$ is contained in $C_{i,a}$, since $N'_{i,a,a'}\cap g^{-1}(\{t_i-\delta\})\subseteq C_{i,a}$, and the same holds for $l_{i,a}$. So $\gamma$ is light, and its fibres have diameters less than $\varepsilon$.

*(c) implies (a).* Let $x\in D$, and let $V$ be a neighbourhood of $x$. Choose $\varepsilon>0$ with $B(x,\varepsilon)\subseteq V$ and a map $\gamma\colon D\to G$ as in (c). As $\gamma$ is a closed map and $\gamma^{-1}(\{\gamma(x)\})\subseteq V$, there is an open neighbourhood $O$ of $\gamma(x)$ in $G$ with $\gamma^{-1}(O)\subseteq V$. We can choose for $O$ the intersection of $G$ with a small ball, whose frontier is finite, because a sphere meets every edge of $G\subseteq\mathbb{R}^n$ in at most two points. The frontier of $\gamma^{-1}(O)$ is contained in the preimage of this finite set. This preimage is a disjoint union of finitely many compact zero-dimensional sets, and so it is zero-dimensional. By {prf:ref}`prop-zero-dimensional-spaces`(3) the frontier of $\gamma^{-1}(O)$ is zero-dimensional. So $\operatorname{ind}D\le1$.
:::

(sec-coordinates-on-terminal-fibres)=
## Coordinates on terminal fibres

Chainable continua have maps to $I$ with arbitrarily small fibres. Spaces with continuous decompositions into pseudo-arcs need not have such maps, but a weaker property will be enough.

:::{prf:definition} Fine coordinates on the fibres
:label: def-fine-fibre-coordinates

Let $X$ be a compact metrizable space and $p\colon X\to D$ a continuous map to a Hausdorff space $D$. We say that $X$ has *fine coordinates on the fibres* of $p$ if for a metric $d$ that defines the topology of $X$ and every $\varepsilon>0$ there is a continuous function $v\colon X\to I$ whose restriction to $p^{-1}(\{b\})$ is an $\varepsilon$-map for every $b\in p(X)$.
:::

If this holds for one metric $d$, it holds for every metric $d'$ that defines the topology, because for every $\varepsilon'>0$ there is $\varepsilon>0$ such that $d(x,x')<\varepsilon$ implies $d'(x,x')<\varepsilon'$ ({prf:ref}`thm-heine-cantor`). Every chainable continuum $X$ has fine coordinates on the fibres of every $p$, because it has $\varepsilon$-maps $X\to I$ for all $\varepsilon>0$ ({prf:ref}`prop-chainable-epsilon-maps`). We show that terminal pseudo-arc fibres over a space of dimension at most one are sufficient as well. The functions are first constructed on small parts of the space and then joined. Two functions can be joined if they have their maxima on all fibres near common points.

:::{prf:lemma} Joining two functions
:label: lem-joining-coordinates

Let $T$ be a compact metric space and $p\colon T\to B$ a continuous surjective map to a Hausdorff space $B$ whose fibres $T_b=p^{-1}(\{b\})$ are terminal subcontinua of $T$. Let $\tau\colon B\to I$ be a continuous map, let $a,a'\colon T\to(-\infty,1]$ be continuous functions, and let $\delta>0$ and $\kappa>0$ be numbers such that the following holds for every $b\in B$.

- (a) If $x,y\in T_b$ and $d(x,y)\ge\delta$, then $|a(x)-a(y)|>\kappa$ and $|a'(x)-a'(y)|>\kappa$.
- (b) There is $x\in T_b$ with $a(x)>1-\kappa$ and $a'(x)>1-\kappa$.

There is a continuous function $f\colon T\to\mathbb{R}$ with $a\le f\le2-a'$ such that $f(x)=a(x)$ if $\tau(p(x))=0$, $f(x)=2-a'(x)$ if $\tau(p(x))=1$, and the restriction of $f$ to $T_b$ is a $2\delta$-map for every $b\in B$.
:::

:::{prf:proof}
For $s\in I$ let $T^s$ be the closed set of all $x\in T$ with $\tau(p(x))=s$. Let $W$ be the set of all $x\in T$ with $0<\tau(p(x))<1$, $a(x)>1-\kappa$, and $a'(x)>1-\kappa$. This is an open set. No component $C$ of the compact space $T\setminus W$ meets both $T^0$ and $T^1$. Otherwise the connected set $\tau(p(C))$ contains $\frac12$, and $C$ meets a fibre $T_b$ with $\tau(b)=\frac12$ and is not contained in it. Since $T_b$ is terminal, $T_b\subseteq C$. But $T_b$ meets $W$ by (b), which is a contradiction. By {prf:ref}`lem-separating-closed-sets-by-clopen-sets` the space $T\setminus W$ is the union of two disjoint closed sets $A\supseteq T^0$ and $A'\supseteq T^1$. Let $\theta\colon T\to I$ be a continuous function that is $0$ on $A$ and $1$ on $A'$ ({prf:ref}`thm-urysohn-lemma`), and let

$$
f=(1-\theta)a+\theta(2-a').
$$

Then $a\le f\le2-a'$, because $a\le1\le2-a'$. We have $f=a\le1$ on $A$ and $f=2-a'\ge1$ on $A'$, and $1-\kappa<f<1+\kappa$ on $W$.

Let $x,y\in T_b$ with $f(x)=f(y)=s$. If $s\le1-\kappa$, then $x$ and $y$ belong to $A$. So $a(x)=a(y)$, and $d(x,y)<\delta$ by (a). If $s\ge1+\kappa$, then $x$ and $y$ belong to $A'$. So $a'(x)=a'(y)$, and $d(x,y)<\delta$. Let $1-\kappa<s<1+\kappa$, and let $z\in T_b$ be a point as in (b). If $x\in A\cup W$, then $a(x)>1-\kappa$, and since $a\le1$, we have $|a(x)-a(z)|<\kappa$ and $d(x,z)<\delta$. If $x\in A'$, then $a'(x)=2-s>1-\kappa$, and in the same way $d(x,z)<\delta$. This also holds for $y$, and so $d(x,y)<2\delta$. As the fibres of the restriction of $f$ to $T_b$ are compact, they have diameters less than $2\delta$.
:::

:::{prf:theorem} Fine coordinates on terminal fibres
:label: thm-terminal-fibres-have-fine-coordinates

Let $X$ and $D$ be nonempty compact metrizable spaces with $\operatorname{ind}D\le1$, and let $p\colon X\to D$ be a continuous open surjective map whose fibres are pseudo-arcs and terminal in $X$. Then $X$ has fine coordinates on the fibres of $p$.
:::

:::{prf:proof}
Choose metrics on $X$ and $D$, and let $\varepsilon>0$. Let $0<\delta<\frac\varepsilon2$. We use the following remark. Let $v\colon X\to\mathbb{R}$ be continuous, $b\in D$, and $\kappa\ge0$ such that $|v(x)-v(y)|>\kappa$ for all $x,y\in X_b$ with $d(x,y)\ge\delta$. Then this also holds for all fibres $X_c$ with $c$ in some neighbourhood of $b$. For the set of all $(x,y)\in X\times X$ with $p(x)=p(y)$, $d(x,y)\ge\delta$, and $|v(x)-v(y)|\le\kappa$ is compact, and its image in $D$ is a closed set that does not contain $b$. If the restriction of $v$ to $X_b$ is a $\delta$-map, the condition is satisfied for $\kappa=0$ and also for some $\kappa>0$.

*Step 1: functions near one fibre.* For every $b\in D$ there are an open neighbourhood $O_b$ and a continuous function $a_b\colon X\to I$ such that for every $c\in O_b$ the restriction of $a_b$ to $X_c$ is a $\delta$-map and the sets $\{x\in X_c:a_b(x)=0\}$ and $\{x\in X_c:a_b(x)=1\}$ have nonempty interior in $X_c$. To see this, let $w\colon X_b\to I$ be a surjective $\delta$-map ({prf:ref}`prop-chainable-epsilon-maps`). By {prf:ref}`prop-epsilon-maps`(1) there is $\eta\in(0,\frac12)$ such that $|w(x)-w(y)|\le\eta$ implies $d(x,y)<\delta$. Let $\tilde w\colon X\to I$ be a continuous extension of $w$ ({prf:ref}`thm-tietze-extension`), and let

$$
a_b(x)=\max\Bigl\{0,\min\Bigl\{1,\frac{\tilde w(x)-\eta}{1-2\eta}\Bigr\}\Bigr\}\qquad(x\in X).
$$

Two points of $X_b$ with the same value of $a_b$ have the same value of $w$, or the values of $w$ at both points belong to $[0,\eta]$, or they belong to $[1-\eta,1]$. So the restriction of $a_b$ to $X_b$ is a $\delta$-map, and by the remark the same holds for $X_c$ if $c$ is close to $b$. The open sets $\{\tilde w<\eta\}$ and $\{\tilde w>1-\eta\}$ meet $X_b$. As $p$ is open, they meet $X_c$ for all $c$ in a neighbourhood of $b$, and $a_b$ is $0$ on the first set and $1$ on the second one.

*Step 2: a map to a graph.* By {prf:ref}`thm-lebesgue-number` there is $\zeta>0$ such that every nonempty subset of $D$ of diameter less than $\zeta$ is contained in one of the sets $O_b$. By {prf:ref}`prop-one-dimensional-spaces-and-graphs` there is a light map $\gamma\colon D\to G$ to a finite graph $G\subseteq\mathbb{R}^n$ whose fibres have diameters less than $\zeta$. The sets $G\setminus\gamma(D\setminus O_b)=\{g\in G:\gamma^{-1}(\{g\})\subseteq O_b\}$ with $b\in D$ are open in $G$ and cover $G$. By {prf:ref}`thm-lebesgue-number` we can divide the edges of $G$ by new vertices into edges so short that for every vertex $z$ the union $G_z$ of $\{z\}$ and all edges that contain $z$ is contained in one of these sets. So for every vertex $z$ one of the functions $a_b$, which we call $f_z$, has the properties of Step 1 for all $c\in\gamma^{-1}(G_z)$.

*Step 3: functions over an edge.* Let $e$ be an edge of $G$ with the end points $z$ and $z'$. We identify $e$ with $I$ by an affine map that takes $z$ to $0$ and $z'$ to $1$, and for $J\subseteq e$ let $D^J=\gamma^{-1}(J)$ and $X^J=p^{-1}(D^J)$. Let $a=f_z$ and $a'=f_{z'}$. We construct a continuous function $f\colon X^e\to\mathbb{R}$ with values in $[0,3]$ that is equal to $a$ on $X^{\{0\}}$ and to $a'$ on $X^{\{1\}}$ and whose restriction to $X_c$ is an $\varepsilon$-map for every $c\in D^e$.

Let $c\in D^{\{1/2\}}$. The set $\{x\in X_c:a(x)=1\}$ contains a point $x_c$. The set $\{x\in X_c:a'(x)=0\}$ has nonempty interior in $X_c$, and $X_c$ has at least two composants, all of which are dense ({prf:ref}`thm-composants`). So it contains a point $y_c$ that does not belong to the composant of $x_c$. By {prf:ref}`thm-hereditarily-indecomposable-end-points`(2) the points $x_c$ and $y_c$ are opposite end points of the pseudo-arc $X_c$. So there is a surjective $\delta$-map $X_c\to I$ with the value $1$ at $x_c$ and the value $0$ at $y_c$. Let $\beta_c\colon X\to I$ be a continuous extension of it. By the remark there are $\kappa_c>0$ and a neighbourhood of $c$ such that for all $s$ in this neighbourhood and all $x,y\in X_s$ with $d(x,y)\ge\delta$ the numbers $|a(x)-a(y)|$, $|a'(x)-a'(y)|$, and $|\beta_c(x)-\beta_c(y)|$ are greater than $\kappa_c$. Since $p$ is open, $c$ has an open neighbourhood $N_c$ in $D$ with this property such that for every $s\in N_c$ there are points $x,y\in X_s$ with

$$
a(x)>1-\kappa_c,\quad\beta_c(x)>1-\kappa_c,\quad a'(y)<\kappa_c,\quad\beta_c(y)<\kappa_c .
$$ (eq-arcs-common-ends)

By {prf:ref}`thm-clopen-partitions`(3) the compact zero-dimensional space $D^{\{1/2\}}$ has a partition into clopen sets $K_1,\dots,K_l$ such that for every $i$ there is a point $c_i$ with $K_i\subseteq N_{c_i}$. Choose pairwise disjoint open sets $V_i\subseteq D$ with $K_i\subseteq V_i\subseteq N_{c_i}$. As $\gamma$ is a closed map, there is $r\in(0,\frac12)$ such that $D^{[1/2-r,1/2+r]}$ is contained in the union of the sets $V_i$. (If $D^{\{1/2\}}$ is empty, then $l=0$, and $D^{[1/2-r,1/2+r]}$ is empty as well.) The sets $D_i=D^{[1/2-r,1/2+r]}\cap V_i$ are closed, because they form a partition of a closed set into relatively open subsets. Let

$$
D_i^-=D_i\cap D^{[1/2-r,1/2]}\qquad\text{and}\qquad D_i^+=D_i\cap D^{[1/2,1/2+r]} .
$$

The fibres of $p$ are also terminal in the closed subspaces $p^{-1}(D_i^-)$ and $p^{-1}(D_i^+)$ of $X$ that contain them. We apply {prf:ref}`lem-joining-coordinates` with $\kappa=\kappa_{c_i}$ twice. First let $T=p^{-1}(D_i^-)$, let $\tau$ be the affine function of $\gamma$ that grows from $0$ to $1$ on $[\frac12-r,\frac12]$, and take the functions $a$ and $\beta_{c_i}$. We get a continuous function $f_i^-$ on $p^{-1}(D_i^-)$ that is equal to $a$ over $\frac12-r$ and to $2-\beta_{c_i}$ over $\frac12$. Secondly let $T=p^{-1}(D_i^+)$, let $\tau$ decrease from $1$ to $0$ on $[\frac12,\frac12+r]$, and take the functions $1-a'$ and $1-\beta_{c_i}$. We get a continuous function $f_i^+$ on $p^{-1}(D_i^+)$ that is equal to $1-a'$ over $\frac12+r$ and to $2-(1-\beta_{c_i})=1+\beta_{c_i}$ over $\frac12$. By {eq}`eq-arcs-common-ends` condition (b) of the lemma is satisfied in both cases. On every fibre of $p$ the functions $f_i^-$ and $f_i^+$ are $2\delta$-maps, and $2\delta<\varepsilon$. Their values belong to $[0,2]$, because $a\le f_i^-\le2-\beta_{c_i}$ and $1-a'\le f_i^+\le1+\beta_{c_i}$.

Now we define $f$ for $x\in X^e$ and $s=\gamma(p(x))$ by

$$
f(x)=\begin{cases}
a(x)&\text{if }0\le s\le\frac12-r,\\
f_i^-(x)&\text{if }p(x)\in D_i^-,\\
3-f_i^+(x)&\text{if }p(x)\in D_i^+,\\
a'(x)+2\,\dfrac{1-s}{\frac12-r}&\text{if }\frac12+r\le s\le1 .
\end{cases}
$$

At $s=\frac12-r$ both definitions give $a(x)$. At $s=\frac12$ they give $2-\beta_{c_i}(x)=3-(1+\beta_{c_i}(x))$, and at $s=\frac12+r$ they give $3-(1-a'(x))=a'(x)+2$. So $f$ is continuous on finitely many closed sets that cover $X^e$, and it is well defined on their intersections. Hence it is continuous ({prf:ref}`prop-pasting`(2)). On every fibre of $p$ it differs from one of the $\varepsilon$-maps $a$, $f_i^-$, $-f_i^+$, and $a'$ by a constant. Its values belong to $[0,3]$.

*Step 4: the function on $X$.* If $z$ is a vertex of $G$, the functions that we constructed for the edges that contain $z$ are all equal to $f_z$ on $p^{-1}(\gamma^{-1}(\{z\}))$. So together they give a continuous function $f\colon X\to[0,3]$. The function $v=\frac13f$ has values in $I$, and its restriction to every fibre of $p$ is an $\varepsilon$-map.
:::

(sec-extension-over-one-dimensional-spaces)=
## An extension theorem over one-dimensional spaces

If two chainable continua have continuous decompositions into pseudo-arcs over the same space, {prf:ref}`thm-fibre-interpolation` gives homeomorphisms between them that respect the decompositions and have their graphs in a given open set. We prove a similar theorem for spaces that need not be chainable. The quotient space is now approximated by graphs, and the chainability of the whole space is replaced by fine coordinates on the fibres.

:::{prf:theorem} Extension over one-dimensional spaces
:label: thm-extension-over-one-dimensional-spaces

Let $X$, $Y$, and $D$ be nonempty compact metrizable spaces with $\operatorname{ind}D\le1$, and let $p\colon X\to D$ and $q\colon Y\to D$ be continuous open surjective maps whose fibres $X_b=p^{-1}(\{b\})$ and $Y_b=q^{-1}(\{b\})$ are pseudo-arcs. Suppose that the fibres of $p$ are terminal in $X$ and that $Y$ has fine coordinates on the fibres of $q$, for instance because these fibres are terminal in $Y$. Let $R$ be a relatively open subset of

$$
X\times_DY=\{(x,y)\in X\times Y:p(x)=q(y)\}
$$

that contains for every $b\in D$ the graph of a homeomorphism $X_b\to Y_b$. Let $S\subseteq D$ be a closed set, $X_S=p^{-1}(S)$, and $Y_S=q^{-1}(S)$, and let $k\colon X_S\to Y_S$ be a homeomorphism with $q\circ k=p$ on $X_S$ whose graph is contained in $R$.

1. There is a continuous map $H\colon X\to Y$ with $q\circ H=p$ and $H=k$ on $X_S$ whose graph is contained in $R$, such that $H(X_b)=Y_b$ for all $b\in D$.
2. If moreover the fibres of $q$ are terminal in $Y$, then $H$ can be chosen to be a homeomorphism.
:::

:::{prf:proof}
Choose metrics on $X$, $Y$, and $D$. Write $M=X\times_DY$, which is a compact space, and let $\Gamma(f)\subseteq M$ be the graph of a map $f$ from a subset of $X$ to $Y$ with $q\circ f=p$. For $R'\subseteq M$ and $x\in X$ let $R'(x)=\{y\in Y:(x,y)\in R'\}$. We say that a relatively open set $R'\subseteq M$ is *admissible* if it contains for every $b\in D$ the graph of a homeomorphism $X_b\to Y_b$. The main part of the proof is the following claim.

*Claim.* Let $R$ be admissible and $\varepsilon>0$. There is an admissible set $R'$ with $\overline{R'}\subseteq R$ such that $\operatorname{diam}\overline{R'}(x)<\varepsilon$ for all $x\in X$.

*Step 1: graphs over neighbouring fibres.* Let $N=M\setminus R$. For a nonempty set $\Gamma\subseteq M$ let $\operatorname{dist}(\Gamma,N)$ be the infimum of the distances of points of $\Gamma$ and $N$, and $1$ if $N=\emptyset$. Let $b\in D$, let $g\colon X_b\to Y_b$ be a homeomorphism and $r\ge0$ with $\operatorname{dist}(\Gamma(g),N)>r$, let $a\colon X\to I$ and $v\colon Y\to I$ be continuous functions with $a=v\circ g$ on $X_b$, and let $\alpha>0$. We show that $b$ has an open neighbourhood $O$ in $D$ such that for every $c\in O$ there is a homeomorphism $g'\colon X_c\to Y_c$ with

$$
\operatorname{dist}(\Gamma(g'),N)>r\qquad\text{and}\qquad|a(x)-v(g'(x))|<\alpha\quad\text{for all }x\in X_c .
$$ (eq-arcs-valid-functions)

Otherwise there is a sequence $(b_n)$ that converges to $b$ such that there is no such $g'$ for $c=b_n$. The pseudo-arcs $X_{b_n}$ and $Y_{b_n}$ converge to $X_b$ and $Y_b$ in the Hausdorff metric. By {prf:ref}`prop-homeomorphic-nearness` there are homeomorphisms $i_n\colon X_b\to X_{b_n}$ and $j_n\colon Y_b\to Y_{b_n}$ such that the numbers $\theta_n=\max\{\sup_xd(i_n(x),x),\sup_yd(j_n(y),y)\}$ tend to $0$. Let $g_n=j_n\circ g\circ i_n^{-1}\colon X_{b_n}\to Y_{b_n}$. For $x\in X_{b_n}$ and $x'=i_n^{-1}(x)$ the points $(x,g_n(x))$ and $(x',g(x'))$ have distance at most $\theta_n$. So $\operatorname{dist}(\Gamma(g_n),N)>r$ for large $n$. Moreover

$$
|a(x)-v(g_n(x))|\le|a(x)-a(x')|+|v(g(x'))-v(j_n(g(x')))|,
$$

and since $a$ and $v$ are uniformly continuous, this is less than $\alpha$ for all $x\in X_{b_n}$ if $n$ is large. This is a contradiction.

*Step 2: choice of constants.* For every $b\in D$ there is a homeomorphism $g\colon X_b\to Y_b$ with $\Gamma(g)\subseteq R$, and $\operatorname{dist}(\Gamma(g),N)>0$. By Step 1, applied with constant functions, and by the compactness of $D$ there is $r>0$ such that for every $b\in D$ there is a homeomorphism $g\colon X_b\to Y_b$ with $\operatorname{dist}(\Gamma(g),N)>r$. Let $\rho>0$ be smaller than $r$, than $\varepsilon$, and than the diameters of all sets $Y_b$. Let $v\colon Y\to I$ be a continuous function whose restrictions to the fibres of $q$ are $\rho$-maps. The set of all $(y,y')\in Y\times Y$ with $q(y)=q(y')$ and $d(y,y')\ge\rho$ is compact, and $v(y)\ne v(y')$ on it. So there is $\eta>0$ such that for all $y,y'\in Y$

$$
q(y)=q(y')\ \text{and}\ |v(y)-v(y')|\le\eta\quad\text{imply}\quad d(y,y')<\rho .
$$ (eq-arcs-coordinate-modulus)

Since $Y_b$ contains two points of distance at least $\rho$, the interval $v(Y_b)$ has a length greater than $\eta$ for every $b\in D$. Let $\alpha=\eta/20$.

We call a continuous function $a\colon X\to I$ *valid* at $c\in D$ if there is a homeomorphism $g'\colon X_c\to Y_c$ with {eq}`eq-arcs-valid-functions`. Let $b\in D$, and let $g\colon X_b\to Y_b$ be a homeomorphism with $\operatorname{dist}(\Gamma(g),N)>r$. By {prf:ref}`thm-tietze-extension` there is a continuous function $a_b\colon X\to I$ with $a_b=v\circ g$ on $X_b$. By Step 1 it is valid at all points of an open neighbourhood $O_b$ of $b$.

*Step 3: a map to a graph.* By {prf:ref}`thm-lebesgue-number` there is $\delta>0$ such that every nonempty subset of $D$ of diameter less than $\delta$ is contained in one of the sets $O_b$. By {prf:ref}`prop-one-dimensional-spaces-and-graphs` there is a light map $\gamma\colon D\to G$ to a finite graph $G\subseteq\mathbb{R}^n$ whose fibres have diameters less than $\delta$. The sets $G\setminus\gamma(D\setminus O_b)=\{g\in G:\gamma^{-1}(\{g\})\subseteq O_b\}$ with $b\in D$ are open in $G$ and cover $G$. By {prf:ref}`thm-lebesgue-number` we can divide the edges of $G$ by new vertices into edges so short that for every vertex $z$ the union $G_z$ of $\{z\}$ and all edges that contain $z$ is contained in one of these sets. Then one of the functions $a_b$ is valid at all points of $\gamma^{-1}(G_z)$. We choose such a function and call it $f_z$.

Choose $\lambda>0$ such that $d(x,x')<\lambda$ implies $|f_z(x)-f_z(x')|<\alpha$ for all vertices $z$, and let $\sigma>0$ be the number that {prf:ref}`lem-small-cuts-of-indecomposable-fibres` gives for $p$ and $\lambda$.

*Step 4: interpolation along an edge.* Let $e$ be an edge of $G$ with the end points $z$ and $z'$. We identify $e$ with $I$ by an affine map that takes $z$ to $0$ and $z'$ to $1$, and for $J\subseteq e$ let $X^J=(\gamma\circ p)^{-1}(J)$. Let $a=f_z$ and $a'=f_{z'}$. Both functions are valid at all points of $\gamma^{-1}(e)$. We construct a continuous function $\theta\colon X^{[1/4,3/4]}\to I$ that is $0$ on $X^{\{1/4\}}$ and $1$ on $X^{\{3/4\}}$ such that

- (i) $|a(x)-a'(x)|<3\alpha$ for all $x\in X^{[1/4,3/4]}$ with $0<\theta(x)<1$;
- (ii) for every $c\in\gamma^{-1}([\frac14,\frac34])$ one of the sets $\{x\in X_c:\theta(x)=0\}$ and $\{x\in X_c:\theta(x)=1\}$ has the property that every point of $X_c$ has a distance less than $\lambda$ from some point of the set.

Let $c\in\gamma^{-1}(\{\frac12\})$. As $a$ and $a'$ are valid at $c$, the minima of $a$ and $a'$ on $X_c$ differ from the minimum of $v$ on $Y_c$ by less than $\alpha$, and the same holds for the maxima. So $a-a'<2\alpha$ at a point of $X_c$ where $a$ is minimal, and $a-a'>-2\alpha$ at a point where $a$ is maximal. Since $X_c$ is connected, it contains a point $x_c$ with $|a(x_c)-a'(x_c)|<2\alpha$. Let $U_c$ be an open neighbourhood of $x_c$ in $X$ of diameter less than $\sigma$ that is contained in $X^{(1/4,3/4)}$ and on which $|a-a'|<3\alpha$. The set $p(U_c)$ is open and contains $c$. By {prf:ref}`thm-clopen-partitions`(3) the compact zero-dimensional space $\gamma^{-1}(\{\frac12\})$ has a partition into clopen sets $K_1,\dots,K_l$ such that for every $i$ there is $c_i\in\gamma^{-1}(\{\frac12\})$ with $K_i\subseteq p(U_{c_i})$. Choose pairwise disjoint open sets $V_i\subseteq D$ with $K_i\subseteq V_i$, and let

$$
W=\bigcup_{i=1}^l\bigl(U_{c_i}\cap p^{-1}(V_i)\bigr).
$$

This is an open subset of $X$ that is contained in $X^{(1/4,3/4)}$, and $|a-a'|<3\alpha$ on $W$. It meets $X_c$ for every $c\in\gamma^{-1}(\{\frac12\})$. For every $c\in D$ the set $W\cap X_c$ is contained in one of the sets $U_{c_i}$, so its diameter is less than $\sigma$.

No component $C$ of the compact space $X^{[1/4,3/4]}\setminus W$ meets both $X^{\{1/4\}}$ and $X^{\{3/4\}}$. Otherwise $\gamma(p(C))$ contains $\frac12$, so $C$ meets $X_c$ for some $c\in\gamma^{-1}(\{\frac12\})$, and $C$ is not contained in $X_c$. As $X_c$ is terminal, $X_c\subseteq C$. This contradicts $X_c\cap W\ne\emptyset$. By {prf:ref}`lem-separating-closed-sets-by-clopen-sets` the space $X^{[1/4,3/4]}\setminus W$ is the union of two disjoint closed sets $A\supseteq X^{\{1/4\}}$ and $B\supseteq X^{\{3/4\}}$. By {prf:ref}`thm-urysohn-lemma` there is a continuous function $\theta\colon X^{[1/4,3/4]}\to I$ that is $0$ on $A$ and $1$ on $B$. Then (i) holds, because $0<\theta(x)<1$ implies $x\in W$. For (ii) we apply {prf:ref}`lem-small-cuts-of-indecomposable-fibres` to the sets $A\cap X_c$ and $B\cap X_c$.

*Step 5: the function $f$.* We define $f\colon X\to I$ on $X^e$, for every edge $e$ and with the notation of Step 4, by

$$
f=a\ \text{ on }X^{[0,1/4]},\qquad f=(1-\theta)a+\theta a'\ \text{ on }X^{[1/4,3/4]},\qquad f=a'\ \text{ on }X^{[3/4,1]} .
$$

On $X^{\{z\}}$ this gives $f=f_z$ for all edges that contain the vertex $z$. So $f$ is well defined and continuous ({prf:ref}`prop-pasting`(2)). Let $c\in D$. We show the following.

- (iii) For every $x\in X_c$ there is $y\in Y_c$ with $|f(x)-v(y)|<4\alpha$ and $\operatorname{dist}(\{(x,y)\},N)>r$.
- (iv) For every $y\in Y_c$ there is $x\in X_c$ with $|f(x)-v(y)|<2\alpha$.

Let $e$ be an edge with $\gamma(c)\in e$, and let $g$ and $g'$ be homeomorphisms $X_c\to Y_c$ that show that $a$ and $a'$ are valid at $c$. Let $x\in X_c$. If $f(x)=a(x)$, take $y=g(x)$. If $f(x)=a'(x)$, take $y=g'(x)$. Otherwise $0<\theta(x)<1$ and $|f(x)-a(x)|<3\alpha$ by (i), and we take $y=g(x)$. This proves (iii). To prove (iv), let $y\in Y_c$. If $\gamma(c)$ is not in $[\frac14,\frac34]$, then $f$ is equal to $a$ or to $a'$ on $X_c$, and we take $x=g^{-1}(y)$ or $x=g'^{-1}(y)$. If $\gamma(c)\in[\frac14,\frac34]$, we use (ii). Suppose that the set $\{x\in X_c:\theta(x)=0\}$ has the property in (ii); the other case is similar. Let $x'=g^{-1}(y)$, and choose $x\in X_c$ with $\theta(x)=0$ and $d(x,x')<\lambda$. Then $f(x)=a(x)$ and

$$
|f(x)-v(y)|\le|a(x)-a(x')|+|a(x')-v(g(x'))|<2\alpha .
$$

By (iii) and (iv) the left end points of the intervals $f(X_c)$ and $v(Y_c)$ differ by less than $4\alpha$, and so do the right end points. As the length of $v(Y_c)$ is greater than $\eta=20\alpha$, the interval $f(X_c)$ has more than one point.

*Step 6: the set $R'$.* Let $R'=\{(x,y)\in M:|f(x)-v(y)|<8\alpha\}$. This set is relatively open, and $|f(x)-v(y)|\le8\alpha$ for $(x,y)\in\overline{R'}$. Let $(x,y)\in\overline{R'}$, and let $y'$ be the point that (iii) gives for $x$. Then $|v(y)-v(y')|<12\alpha<\eta$, so $d(y,y')<\rho<r$ by {eq}`eq-arcs-coordinate-modulus`. Since $(x,y')$ has distance greater than $r$ from every point of $N$, we have $(x,y)\in R$. So $\overline{R'}\subseteq R$. If $(x,y)$ and $(x,y'')$ belong to $\overline{R'}$, then $|v(y)-v(y'')|\le16\alpha<\eta$ and $d(y,y'')<\rho<\varepsilon$. As $\overline{R'}(x)$ is compact, its diameter is less than $\varepsilon$.

Let $c\in D$, and let $\ell$ be the increasing affine map from $f(X_c)$ onto $v(Y_c)$. Then $|\ell(s)-s|<4\alpha$ for all $s$, because this is true for the end points. By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-chainable-images`(2), applied to the surjective maps $\ell\circ f\colon X_c\to v(Y_c)$ and $v\colon Y_c\to v(Y_c)$, there is a homeomorphism $g\colon X_c\to Y_c$ with $|\ell(f(x))-v(g(x))|<\alpha$ for all $x\in X_c$. Then $|f(x)-v(g(x))|<5\alpha$, and so $\Gamma(g)\subseteq R'$. Hence $R'$ is admissible. This proves the claim.

*Step 7: the theorem for $S=\emptyset$.* By the claim there are admissible sets $R=R_0\supseteq R_1\supseteq R_2\supseteq\cdots$ with $\overline{R_{j+1}}\subseteq R_j$ and $\operatorname{diam}\overline{R_{j}}(x)<2^{-j}$ for all $x\in X$ and $j\ge1$. Let $K$ be the intersection of the sets $\overline{R_j}$. It is compact and contained in $R$. Let $b\in D$ and $x\in X_b$. The sets $\overline{R_j}(x)$ with $j\ge1$ are nonempty, compact, and contained in $Y_b$, they decrease, and their diameters tend to $0$. So $K(x)$ consists of one point $H(x)\in Y_b$ ({prf:ref}`prop-compact-intersections`). For $y\in Y_b$ the sets $\{x\in X_b:(x,y)\in\overline{R_j}\}$ are nonempty and compact and decrease, and so there is $x\in X_b$ with $H(x)=y$. Hence $H(X_b)=Y_b$. The projection $K\to X$ is a continuous bijection of compact Hausdorff spaces, hence a homeomorphism. So $H$ is continuous.

Under the hypothesis of (2) the space $X$ has fine coordinates on the fibres of $p$ by {prf:ref}`thm-terminal-fibres-have-fine-coordinates`. So the roles of $X$ and $Y$ can be interchanged in the claim. We apply the claim alternately to sets $R_j$ and to the sets $\{(y,x):(x,y)\in R_j\}$. In this way we achieve that the diameters of the sets $\{x\in X:(x,y)\in\overline{R_j}\}$ also tend to $0$ for $j\to\infty$, for every $y\in Y$. Then $H$ is injective and hence a homeomorphism.

*Step 8: the general case.* Let $S\ne\emptyset$. In case (1) we say that a *good* map is a continuous map $h\colon X\to Y$ with $q\circ h=p$ and $h(X_b)=Y_b$ for all $b\in D$, and in case (2) we demand moreover that $h$ is a homeomorphism. If $Q\subseteq M$ is relatively open and contains the graph of a good map $h$, or only the graph of its restriction to $X_b$ for some $b\in D$, then $Q$ contains the graph of a homeomorphism $X_b\to Y_b$. To see this, let $i\colon X_b\to Y_b$ be any homeomorphism. By {prf:ref}`thm-pseudo-arc-chainable-images`(2) the surjective map $h\colon X_b\to Y_b$ is a uniform limit of maps $i\circ g$ with homeomorphisms $g\colon X_b\to X_b$.

By Step 7 there is a good map $h_0$ with $\Gamma(h_0)\subseteq R$. Since $\Gamma(h_0)$ and $\Gamma(k)$ are compact, there is a relatively open set $R^*\subseteq M$ that contains them with $\overline{R^*}\subseteq R$. For $n\ge1$ let $U_n$ be the set of all $(x,y)\in M$ such that $x\notin X_S$ or $d(y,k(x))<2^{-n}$; in case (2) we demand in the second alternative moreover that $d(x,k^{-1}(y))<2^{-n}$. This set is relatively open, because $X_S$ is closed. We construct good maps $h_1,h_2,\dots$ with graphs in $R^*\cap U_n$ such that for all $n\ge1$ and $x\in X$

$$
d(h_{n+1}(x),h_n(x))<2^{-n},\quad\text{and in case (2) also}\quad d(h_{n+1}^{-1}(y),h_n^{-1}(y))<2^{-n}\quad\text{for all }y\in Y .
$$ (eq-arcs-extension-steps)

The set $R^*\cap U_1$ contains the graph of the restriction of $k$ to $X_b$ if $b\in S$, and that of the restriction of $h_0$ to $X_b$ if $b\notin S$. So it is admissible, and Step 7 gives $h_1$. Suppose that $h_n$ is constructed. Let $Q$ be the set of all $(x,y)\in R^*\cap U_{n+1}$ with $d(y,h_n(x))<2^{-n}$, and in case (2) also $d(x,h_n^{-1}(y))<2^{-n}$. If $b\notin S$, then $Q$ contains the graph of the restriction of $h_n$ to $X_b$. Let $b\in S$, $x\in X_b$, and $y=k(x)$. Since $(x,h_n(x))\in U_n$, we have $d(h_n(x),y)<2^{-n}$. In case (2) let $x'=h_n^{-1}(y)$. Since $(x',y)\in U_n$, we have $d(x',x)=d(x',k^{-1}(y))<2^{-n}$. So $(x,y)\in Q$, and $Q$ contains the graph of the restriction of $k$ to $X_b$. Hence $Q$ is admissible, and Step 7 gives $h_{n+1}$.

By {eq}`eq-arcs-extension-steps` the maps $h_n$ converge uniformly to a continuous map $H\colon X\to Y$ ({prf:ref}`thm-uniform-limits`). We have $q\circ H=p$ and $\Gamma(H)\subseteq\overline{R^*}\subseteq R$. If $x\in X_S$, then $d(h_n(x),k(x))<2^{-n}$ for all $n$, and $H(x)=k(x)$. For $y\in Y_b$ there are $x_n\in X_b$ with $h_n(x_n)=y$, and a limit $x$ of a convergent subsequence satisfies $H(x)=y$. So $H(X_b)=Y_b$. In case (2) the maps $h_n^{-1}$ also converge uniformly to a continuous map $H'\colon Y\to X$. Passing to the limit in $h_n(h_n^{-1}(y))=y$ and $h_n^{-1}(h_n(x))=x$ we see that $H'$ is inverse to $H$. So $H$ is a homeomorphism.
:::

The set $R$ can be used to control the images of closed sets. Let $K_1,\dots,K_s\subseteq X$ be closed and $U_1,\dots,U_s\subseteq Y$ open, and let $R$ be the set of all $(x,y)\in X\times_DY$ such that $x\notin K_i$ or $y\in U_i$ for every $i\le s$. This set is relatively open, and a map $H$ with graph in $R$ satisfies $H(K_i)\subseteq U_i$ for all $i$. By the theorem such a map exists if for every $b\in D$ there is a homeomorphism $g\colon X_b\to Y_b$ with $g(K_i\cap X_b)\subseteq U_i$ for all $i$.

(sec-curves-of-pseudo-arcs)=
## Curves of pseudo-arcs

:::{prf:definition} Curve and curve of pseudo-arcs
:label: def-curve-of-pseudo-arcs

A *curve* is a continuum $X$ with $\operatorname{ind}X=1$. A *curve of pseudo-arcs* over a curve $D$ is a curve $X$ with a continuous open surjective map $p\colon X\to D$ whose fibres are pseudo-arcs.
:::

A continuum $X$ with more than one point is connected and hence not zero-dimensional. So it is a curve if and only if $\operatorname{ind}X\le1$, and by {prf:ref}`prop-one-dimensional-spaces-and-graphs` if and only if it has a light map to the interval $I$. In particular all nondegenerate chainable continua are curves ({prf:ref}`lem-light-maps-with-small-fibres`), and arcs of pseudo-arcs are curves of pseudo-arcs over $I$. We obtain curves of pseudo-arcs over other curves from a light map to $I$ and an arc of pseudo-arcs.

:::{prf:theorem} Existence over one-dimensional spaces
:label: thm-pseudo-arcs-over-one-dimensional-spaces

Let $D$ be a nonempty compact metrizable space with $\operatorname{ind}D\le1$, let $g\colon D\to I$ be a light map, and let $(Z,\pi)$ be an arc of pseudo-arcs. Let

$$
E=\{(b,z)\in D\times Z:g(b)=\pi(z)\},\qquad p\colon E\to D,\quad p(b,z)=b .
$$

Then $E$ is a compact metrizable space with $\operatorname{ind}E\le1$, the map $p$ is continuous, open, and surjective, and its fibres are pseudo-arcs and terminal in $E$. If $D$ is a curve, $(E,p)$ is a curve of pseudo-arcs over $D$.
:::

:::{prf:proof}
The fibres of $\pi$ are terminal in $Z$ ({prf:ref}`prop-arcs-of-pseudo-arcs-exist`). By {prf:ref}`lem-pullback-along-light-maps` the space $E$ is compact and metrizable, $p$ is continuous, open, and surjective, and for every $b\in D$ the fibre $E_b=\{b\}\times Z_{g(b)}$ is terminal in $E$ and homeomorphic to the pseudo-arc $Z_{g(b)}$.

Let $w\colon Z\to I$ be a light map ({prf:ref}`lem-light-maps-with-small-fibres`(1)). Then the map $E\to I$, $(b,z)\mapsto w(z)$, is light. To see this, let $C$ be a connected subset of one of its fibres. The projection of $C$ to $Z$ is a connected subset of a fibre of $w$, hence contained in a set $\{z\}$. Therefore the projection of $C$ to $D$ is a connected subset of the fibre of $g$ over $\pi(z)$, and has at most one point. So $C$ has at most one point. By {prf:ref}`prop-one-dimensional-spaces-and-graphs` we have $\operatorname{ind}E\le1$.

If $D$ is connected, so is $E$, because $p$ is a quotient map with connected fibres ({prf:ref}`prop-connected-fibres`). So if $D$ is a curve, then $E$ is a continuum with more than one point and with $\operatorname{ind}E\le1$, hence a curve.
:::

A light map $g$ exists by {prf:ref}`prop-one-dimensional-spaces-and-graphs`. The space $E$ does not depend on the choice of $g$ and of $(Z,\pi)$. This is a consequence of the next theorem.

:::{prf:theorem} Lifting maps to spaces of pseudo-arcs
:label: thm-lifting-to-spaces-of-pseudo-arcs

Let $X$, $Y$, $D$, and $D'$ be nonempty compact metrizable spaces with $\operatorname{ind}D\le1$ and $\operatorname{ind}D'\le1$, and let $p\colon X\to D$ and $q\colon Y\to D'$ be continuous open surjective maps whose fibres $X_b=p^{-1}(\{b\})$ and $Y_c=q^{-1}(\{c\})$ are pseudo-arcs and terminal in $X$ and in $Y$. Let $S\subseteq D$ be a closed set, for example the empty set, and $X_S=p^{-1}(S)$.

1. Let $u\colon D\to D'$ be a continuous map, and let $k\colon X_S\to Y$ be a continuous map that maps $X_b$ homeomorphically onto $Y_{u(b)}$ for every $b\in S$. There is a continuous map $h\colon X\to Y$ with $q\circ h=u\circ p$ and $h=k$ on $X_S$ such that $h(X_b)=Y_{u(b)}$ for all $b\in D$.
2. Let $u\colon D\to D'$ be a homeomorphism, and let $k\colon X_S\to q^{-1}(u(S))$ be a homeomorphism with $q\circ k=u\circ p$ on $X_S$. There is a homeomorphism $h\colon X\to Y$ with $q\circ h=u\circ p$ and $h=k$ on $X_S$. In particular $X$ and $Y$ are homeomorphic.
:::

:::{prf:proof}
(1) Let $Y'=\{(b,y)\in D\times Y:u(b)=q(y)\}$ and $q'(b,y)=b$. This is a compact metrizable space, and $q'\colon Y'\to D$ is continuous and surjective. For open sets $O\subseteq D$ and $V\subseteq Y$ we have $q'(Y'\cap(O\times V))=O\cap u^{-1}(q(V))$, and so $q'$ is open. Its fibres $\{b\}\times Y_{u(b)}$ are pseudo-arcs. They need not be terminal in $Y'$. But $Y$ has fine coordinates on the fibres of $q$ by {prf:ref}`thm-terminal-fibres-have-fine-coordinates`. If $v\colon Y\to I$ is a continuous function whose restrictions to the fibres of $q$ are $\varepsilon$-maps, then $(b,y)\mapsto v(y)$ has this property for the fibres of $q'$ and the maximum metric on $D\times Y$. So $Y'$ has fine coordinates on the fibres of $q'$. The map $k'\colon X_S\to Y'_S$ with $k'(x)=(p(x),k(x))$ is a continuous bijection of compact Hausdorff spaces, hence a homeomorphism. Since any two pseudo-arcs are homeomorphic ({prf:ref}`thm-pseudo-arc-unique`), we can apply {prf:ref}`thm-extension-over-one-dimensional-spaces`(1) to $p$, $q'$, $k'$, and $R=X\times_DY'$. The composite of the map $H\colon X\to Y'$ that it gives and the projection $Y'\to Y$ is the required map $h$.

(2) Apply {prf:ref}`thm-extension-over-one-dimensional-spaces`(2) to the maps $u\circ p\colon X\to D'$ and $q\colon Y\to D'$, the closed set $u(S)$, the homeomorphism $k$, and the whole fibre product in the place of $R$. Its hypotheses are satisfied by {prf:ref}`thm-terminal-fibres-have-fine-coordinates`.
:::

:::{prf:corollary} Curves of pseudo-arcs over a given curve
:label: cor-curves-of-pseudo-arcs

Let $D$ be a curve.

1. There is a curve of pseudo-arcs $(X,p)$ over $D$ such that the fibres of $p$ are terminal in $X$.
2. If $(X,p)$ and $(X',p')$ are two curves of pseudo-arcs over $D$ with terminal fibres, every homeomorphism between the fibres $X_b=p^{-1}(\{b\})$ and $X'_b=p'^{-1}(\{b\})$ over a point $b\in D$ extends to a homeomorphism $h\colon X\to X'$ with $p'\circ h=p$. So there is only one curve of pseudo-arcs over $D$ with terminal fibres up to homeomorphisms over $D$.
3. Let $(X,p)$ be as in (1). For every homeomorphism $u\colon D\to D$ and all $x,y\in X$ with $u(p(x))=p(y)$ there is a homeomorphism $h\colon X\to X$ with $p\circ h=u\circ p$ and $h(x)=y$.
4. Let $(X,p)$ be as in (1). For every continuous map $u\colon D\to D$ there is a continuous map $h\colon X\to X$ with $p\circ h=u\circ p$ that maps the fibre of $p$ over $b$ onto the fibre over $u(b)$ for every $b\in D$.
5. Let $(X,p)$ be as in (1). If $D$ is homogeneous, then $X$ is homogeneous.
:::

:::{prf:proof}
Item (1) is {prf:ref}`thm-pseudo-arcs-over-one-dimensional-spaces`. Item (2) is {prf:ref}`thm-lifting-to-spaces-of-pseudo-arcs`(2) for the identity of $D$ and the set $S=\{b\}$; since $X_b$ and $X'_b$ are homeomorphic, there is always a homeomorphism to start with. For (3) let $b=p(x)$. As pseudo-arcs are unique up to homeomorphism and homogeneous ({prf:ref}`thm-pseudo-arc-homogeneous`(1)), there is a homeomorphism $k\colon X_b\to X_{u(b)}$ with $k(x)=y$. Apply {prf:ref}`thm-lifting-to-spaces-of-pseudo-arcs`(2) to $S=\{b\}$. Item (4) is {prf:ref}`thm-lifting-to-spaces-of-pseudo-arcs`(1) for $S=\emptyset$. Item (5) follows from (3), because for $x,y\in X$ there is a homeomorphism $u$ of $D$ with $u(p(x))=p(y)$.
:::

The condition that the fibres are terminal cannot be omitted in (2). There are curves of pseudo-arcs that are locally connected continua, as is described in the history below, and the next proposition shows that they are not homeomorphic to a continuum as in (1).

:::{prf:proposition} Terminal subcontinua of locally connected continua
:label: prop-terminal-in-locally-connected-continua

In a locally connected continuum $X$ no nondegenerate proper subcontinuum is terminal. So if $(X,p)$ is a curve of pseudo-arcs with terminal fibres, $X$ is not locally connected.
:::

:::{prf:proof}
Let $K$ be a nondegenerate proper subcontinuum of $X$. Since $X$ is connected, the frontier of $K$ contains a point $x$ ({prf:ref}`prop-connected-frontier`), and $x\in K$ because $K$ is closed. Let $y\in K$ be a point different from $x$, and let $F$ be a closed neighbourhood of $x$ that does not contain $y$. There is a connected neighbourhood $N\subseteq F$ of $x$. The closure $L$ of $N$ is a subcontinuum of $X$ ({prf:ref}`prop-connected-closure`) that is contained in $F$. It contains $x\in K$ and also a point of $X\setminus K$, because $x$ belongs to the frontier of $K$. But $y\notin L$. So $K$ is not terminal. The fibres of $p$ in the second claim are nondegenerate proper subcontinua of $X$.
:::

(sec-circle-of-pseudo-arcs)=
## The circle of pseudo-arcs

Let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ be the circle ({prf:ref}`def-circle-group`).

:::{prf:definition} Circle of pseudo-arcs
:label: def-circle-of-pseudo-arcs

A *circle of pseudo-arcs* is a continuum $C$ with a continuous open surjective map $\pi\colon C\to\mathbb{T}$ whose fibres are pseudo-arcs and terminal in $C$.
:::

If a continuum has a continuous decomposition into pseudo-arcs over the circle and is covered by circular chains of arbitrarily small open sets, the fibres are automatically terminal. This is item (3) of the following theorem.

:::{prf:theorem} Circle of pseudo-arcs
:label: thm-circle-of-pseudo-arcs

1. There is a circle of pseudo-arcs.
2. Let $(C,\pi)$ and $(C',\pi')$ be circles of pseudo-arcs, $u\colon\mathbb{T}\to\mathbb{T}$ a homeomorphism, $S\subseteq\mathbb{T}$ a closed set, and $k\colon\pi^{-1}(S)\to\pi'^{-1}(u(S))$ a homeomorphism with $\pi'\circ k=u\circ\pi$ on $\pi^{-1}(S)$. Then $k$ extends to a homeomorphism $h\colon C\to C'$ with $\pi'\circ h=u\circ\pi$. So any two circles of pseudo-arcs are homeomorphic, and the circle of pseudo-arcs is a homogeneous curve.
3. Let $C$ be a metric continuum that has for every $\varepsilon>0$ a cover by nonempty open sets $W_1,\dots,W_n$ of diameter less than $\varepsilon$ such that $n\ge3$ and $W_i\cap W_j=\emptyset$ for $1<|i-j|<n-1$. If $\pi\colon C\to\mathbb{T}$ is a continuous open surjective map whose fibres are pseudo-arcs, then $(C,\pi)$ is a circle of pseudo-arcs.
:::

:::{prf:proof}
*Item (1).* Let $g\colon\mathbb{T}\to I$ send the class of $t\in[0,1]$ to $|2t-1|$. By {prf:ref}`thm-circle-topology`(4) this is a well-defined continuous map, and its fibres have at most two points. So it is light, and $\operatorname{ind}\mathbb{T}\le1$ by {prf:ref}`prop-one-dimensional-spaces-and-graphs`. {prf:ref}`thm-pseudo-arcs-over-one-dimensional-spaces` gives a space $E$ and a map $E\to\mathbb{T}$ with the required properties. The space $\mathbb{T}$ is a curve, and so $E$ is a continuum and a curve.

*Item (2).* The first claim is {prf:ref}`thm-lifting-to-spaces-of-pseudo-arcs`(2). For the identity $u$ and $S=\emptyset$ it shows that any two circles of pseudo-arcs are homeomorphic. So every circle of pseudo-arcs is a curve, like the one in the proof of (1). The group $\mathbb{T}$ acts on itself by translations, so $\mathbb{T}$ is homogeneous, and {prf:ref}`cor-curves-of-pseudo-arcs`(5) shows that the circle of pseudo-arcs is homogeneous.

*Item (3).* Let $J\subseteq\mathbb{T}$ be a closed arc homeomorphic to $I$ with $J\ne\mathbb{T}$. We show that $C_J$ is a chainable continuum. It is a continuum by {prf:ref}`prop-connected-fibres`. Let $\mathcal{U}$ be an open cover of $C_J$. Choose $s\in\mathbb{T}\setminus J$, and choose $\varepsilon>0$ smaller than the distance of the compact sets $C_s$ and $C_J$ and such that every nonempty subset of $C_J$ of diameter less than $\varepsilon$ is contained in an element of $\mathcal{U}$ ({prf:ref}`thm-lebesgue-number`). Let $W_1,\dots,W_n$ be as in the statement. Some $W_i$ meets $C_s$, and it does not meet $C_J$. Let $V_1,\dots,V_{n-1}$ be the sets $W_{i+1}\cap C_J,\dots,W_n\cap C_J,W_1\cap C_J,\dots,W_{i-1}\cap C_J$ in this order. They cover $C_J$. If $|l-m|\ge2$, then $V_l\cap V_m=\emptyset$, because the corresponding indices in $\{1,\dots,n\}$ differ by more than $1$ and by less than $n-1$. By {prf:ref}`lem-chain-from-cover` the nonempty sets among the $V_l$ form a chain in $C_J$. Its links are contained in elements of $\mathcal{U}$.

Let $t\in\mathbb{T}$, and let $L$ be a subcontinuum of $C$ that meets $C_t$ and $C\setminus C_t$. We have to show that $C_t\subseteq L$. Choose an arc $J$ as above that contains $t$ in its interior. The restriction $C_J\to J$ of $\pi$ is open by {prf:ref}`prop-open-closed-maps`(3). So by {prf:ref}`prop-fibres-terminal-in-chainable-continua` the fibre $C_t$ is terminal in $C_J$. If $L\subseteq C_J$, then $C_t\subseteq L$. Otherwise let $K$ be the component of $L\cap C_J$ that contains a given point of $L\cap C_t$. By {prf:ref}`thm-boundary-bumping` it meets the frontier of $L\cap C_J$ in $L$. The image of this frontier under $\pi$ is contained in the frontier of $J$, which does not contain $t$. So $K$ is a subcontinuum of $C_J$ that meets $C_t$ and $C_J\setminus C_t$, and $C_t\subseteq K\subseteq L$.
:::

(sec-homeomorphisms-between-inverse-limits)=
## Homeomorphisms between inverse limits

Curves of pseudo-arcs can also be described as limits of inverse sequences. A homeomorphism between two limits can be constructed from maps between the terms of the sequences that commute approximately with the bonding maps. We use the notation of {prf:ref}`def-inverse-limit-sequence`: if $(X_n,\varphi_n)_{n\in\mathbb{N}}$ is an inverse sequence, $\varphi_{n,m}\colon X_m\to X_n$ is the composite of its bonding maps for $n\le m$.

:::{prf:definition} Approximate diagram
:label: def-approximate-diagram

Let $(X_n,\varphi_n)_{n\in\mathbb{N}}$ and $(Y_n,\psi_n)_{n\in\mathbb{N}}$ be inverse sequences of nonempty compact metric spaces with surjective bonding maps, and let $(\varepsilon_j)_{j\ge1}$ be a sequence of positive numbers. An *approximate diagram* between the two sequences with the errors $\varepsilon_j$ consists of natural numbers

$$
m(1)<m(2)<m(3)<\cdots\qquad\text{and}\qquad n(1)<n(2)<n(3)<\cdots,
$$

of continuous maps $f_j\colon X_{m(j)}\to Y_{n(j)}$ for odd $j\ge1$, and of continuous maps $g_j\colon Y_{n(j)}\to X_{m(j)}$ for even $j\ge2$, such that the following inequalities hold for all $1\le i\le j\le l$. Here $\|f-g\|$ is the supremum of the distances of $f(x)$ and $g(x)$, where $f$ and $g$ are maps to the same metric space and $x$ is a point of their common domain.

- (a) $\|\psi_{n(i),n(j)}\circ f_j\circ\varphi_{m(j),m(l)}-\psi_{n(i),n(l)}\circ f_l\|\le\varepsilon_j$ if $j$ and $l$ are odd.
- (b) $\|\varphi_{m(i),m(j)}\circ g_j\circ\psi_{n(j),n(l)}-\varphi_{m(i),m(l)}\circ g_l\|\le\varepsilon_j$ if $j$ and $l$ are even.
- (c) $\|\psi_{n(i),n(j)}\circ f_j\circ\varphi_{m(j),m(l)}\circ g_l-\psi_{n(i),n(l)}\|\le\varepsilon_j$ if $j$ is odd and $l$ is even.
- (d) $\|\varphi_{m(i),m(j)}\circ g_j\circ\psi_{n(j),n(l)}\circ f_l-\varphi_{m(i),m(l)}\|\le\varepsilon_j$ if $j$ is even and $l$ is odd.
:::

:::{prf:theorem} Homeomorphisms from approximate diagrams
:label: thm-homeomorphism-from-approximate-diagram

Let $(X_n,\varphi_n)$ and $(Y_n,\psi_n)$ be inverse sequences of nonempty compact metric spaces with surjective bonding maps, let $X$ and $Y$ be their limits, and let $\pi_n\colon X\to X_n$ and $\rho_n\colon Y\to Y_n$ be the projections. Suppose that there is an approximate diagram as in {prf:ref}`def-approximate-diagram` whose errors $\varepsilon_j$ tend to $0$. There is exactly one homeomorphism $f\colon X\to Y$ such that for all $1\le i\le j$

$$
\begin{aligned}
\|\rho_{n(i)}\circ f-\psi_{n(i),n(j)}\circ f_j\circ\pi_{m(j)}\|&\le\varepsilon_j\qquad\text{if $j$ is odd},\\
\|\pi_{m(i)}\circ f^{-1}-\varphi_{m(i),m(j)}\circ g_j\circ\rho_{n(j)}\|&\le\varepsilon_j\qquad\text{if $j$ is even}.
\end{aligned}
$$
:::

:::{prf:proof}
For $1\le i\le j$ let

$$
F_{i,j}=\psi_{n(i),n(j)}\circ f_j\circ\pi_{m(j)}\ \text{ for odd }j,\qquad G_{i,j}=\varphi_{m(i),m(j)}\circ g_j\circ\rho_{n(j)}\ \text{ for even }j .
$$

These are continuous maps $X\to Y_{n(i)}$ and $Y\to X_{m(i)}$. If $i\le j\le l$ and $j$ and $l$ are odd, we compose the maps in (a) with $\pi_{m(l)}$ and get $\|F_{i,j}-F_{i,l}\|\le\varepsilon_j$. So for every $i$ the maps $F_{i,j}$ with odd $j\ge i$ converge uniformly to a continuous map $F_i\colon X\to Y_{n(i)}$, and $\|F_i-F_{i,j}\|\le\varepsilon_j$. If $i\le i'\le j$, then $\psi_{n(i),n(i')}\circ F_{i',j}=F_{i,j}$, and hence $\psi_{n(i),n(i')}\circ F_{i'}=F_i$. As $n(i)\to\infty$, there is exactly one map $f\colon X\to Y$ with $\rho_{n(i)}\circ f=F_i$ for all $i$, and it is continuous. In the same way (b) gives uniform limits $G_i$ of the maps $G_{i,j}$ with even $j$, and a continuous map $g\colon Y\to X$ with $\pi_{m(i)}\circ g=G_i$ and $\|G_i-G_{i,j}\|\le\varepsilon_j$.

We show that $f\circ g$ is the identity. Let $i\le j\le l$, where $j$ is odd and $l$ is even. We compose the maps in (c) with $\rho_{n(l)}$ and get

$$
\|\psi_{n(i),n(j)}\circ f_j\circ G_{j,l}-\rho_{n(i)}\|\le\varepsilon_j .
$$

For $l\to\infty$ the maps $G_{j,l}$ converge uniformly to $G_j=\pi_{m(j)}\circ g$. Since $\psi_{n(i),n(j)}\circ f_j$ is uniformly continuous, we obtain $\|F_{i,j}\circ g-\rho_{n(i)}\|\le\varepsilon_j$, and for $j\to\infty$

$$
\rho_{n(i)}\circ f\circ g=F_i\circ g=\rho_{n(i)} .
$$

This holds for all $i$, so $f\circ g$ is the identity of $Y$. In the same way (d) shows that $g\circ f$ is the identity of $X$. So $f$ is a homeomorphism with $f^{-1}=g$, and the inequalities of the theorem are $\|F_i-F_{i,j}\|\le\varepsilon_j$ and $\|G_i-G_{i,j}\|\le\varepsilon_j$. The first one shows that $F_i=\rho_{n(i)}\circ f$ is the limit of the maps $F_{i,j}$. So $f$ is unique.
:::

Let $s<n(j)$ be an index that is not one of the numbers $n(i)$, and let $s\le n(i)$ with $i\le j$, where $j$ is odd. The theorem gives a bound for the distance of $\rho_s\circ f$ and $\psi_{s,n(j)}\circ f_j\circ\pi_{m(j)}$, namely the supremum of the numbers $d(\psi_{s,n(i)}(y),\psi_{s,n(i)}(y'))$ for $y,y'\in Y_{n(i)}$ with $d(y,y')\le\varepsilon_j$. It tends to $0$ for $j\to\infty$ by uniform continuity, but it can be greater than $\varepsilon_j$.

:::{prf:example} Terms that do not occur in the diagram
:label: ex-omitted-terms

Let $b\colon I\to I$ be the piecewise linear homeomorphism with $b(0)=0$, $b(\frac12)=\frac14$, $b(\frac{11}{20})=\frac34$, and $b(1)=1$. Let $X_n=Y_n=I$ for all $n\in\mathbb{N}$, with the usual metric for $n\ne2$ and with the metric $d_2(s,t)=|b(s)-b(t)|$ for $n=2$, and let all bonding maps be the identity. Let $m(1)=n(1)=1$, $m(j)=n(j)=j+1$ for $j\ge2$, and $\varepsilon_j=\frac1{5j}$. Let $f_3\colon I\to I$ be the piecewise linear homeomorphism with $f_3(0)=0$, $f_3(\frac12)=\frac{11}{20}$, and $f_3(1)=1$, and let all other maps $f_j$ and $g_j$ be the identity.

This is an approximate diagram with the errors $\varepsilon_j$, and the homeomorphism $f$ of {prf:ref}`thm-homeomorphism-from-approximate-diagram` is the identity of $X=Y$. For the index $2<n(3)=4$ we have

$$
\|\rho_2\circ f-\psi_{2,4}\circ f_3\circ\pi_4\|\ge\tfrac12>\varepsilon_3 .
$$
:::

:::{prf:proof}
In the conditions (a) to (d) the distances are measured in the spaces with the indices $n(i)$ and $m(i)$, which have the usual metric. The left side is $0$ if $f_3$ does not occur. If it occurs, then $j=3$ or $l=3$. So $j\le3$ and $\varepsilon_j\ge\frac1{15}$, and the left side is at most $\sup_t|f_3(t)-t|=\frac1{20}$ or equal to $0$. This proves the first claim. Since $f_j$ is the identity for all odd $j\ge5$, the limit $f$ is the identity. For the point of $X$ with all coordinates equal to $\frac12$ the distance in $Y_2$ is $d_2(\frac12,\frac{11}{20})=\frac12$.
:::

Conversely every homeomorphism between the limits comes from an approximate diagram, if continuous maps into the terms of the sequences can be approximated by maps that factor through a term of the other sequence. This is so if the terms are spaces of the following kind.

:::{prf:definition} Euclidean neighbourhood retract
:label: def-euclidean-neighbourhood-retract

A compact metrizable space is a *Euclidean neighbourhood retract* if it is homeomorphic to a compact set $K\subseteq\mathbb{R}^N$ for some $N$ with the following property. There are an open set $U\subseteq\mathbb{R}^N$ with $K\subseteq U$ and a continuous map $r\colon U\to K$ with $r(x)=x$ for all $x\in K$.
:::

:::{prf:lemma} Finite graphs and maps from limits
:label: lem-maps-from-inverse-limits

1. The cubes $I^N$ and all finite graphs are Euclidean neighbourhood retracts.
2. Let $X$ be the limit of an inverse sequence $(X_n,\varphi_n)$ of nonempty compact metric spaces with surjective bonding maps and with the projections $\pi_n\colon X\to X_n$. Let $K$ be a compact metric space that is a Euclidean neighbourhood retract, let $h\colon X\to K$ be a continuous map, $\delta>0$, and $m_0\in\mathbb{N}$. There are $m\ge m_0$ and a continuous map $h'\colon X_m\to K$ with $\|h'\circ\pi_m-h\|=\sup_{x\in X}d(h'(\pi_m(x)),h(x))<\delta$.
:::

:::{prf:proof}
(1) For $I^N\subseteq\mathbb{R}^N$ let $r(x)_i=\max\{0,\min\{1,x_i\}\}$. Let $G$ be a finite graph with $k$ vertices. Its edges are determined by pairs of different vertices, and we map every vertex to a vector of the standard basis $e_1,\dots,e_k$ of $\mathbb{R}^k$ and every edge affinely to the segment between the images of its end points. As these vectors are linearly independent, this map is injective and hence a homeomorphism onto its image. So we may suppose that $G\subseteq\mathbb{R}^k$ is a union of points $e_a$ and segments $[e_a,e_b]$. Let $\mathcal{A}$ be the set of all nonempty $A\subseteq\{1,\dots,k\}$ that are neither of the form $\{a\}$ nor of the form $\{a,b\}$ with $[e_a,e_b]\subseteq G$. For $x\in\mathbb{R}^k$ let

$$
c(x)=\max\bigl(\{0\}\cup\{\min_{a\in A}x_a:A\in\mathcal{A}\}\bigr),\qquad y_a(x)=\max\{x_a-c(x),0\}.
$$

These functions are continuous. For $x\in G$ we have $c(x)=0$ and $y_a(x)=x_a$, and so $\sum_ay_a(x)=1$. If $x$ is any point, the set of all $a$ with $y_a(x)>0$ does not belong to $\mathcal{A}$, because $\min_{a\in A}x_a\le c(x)$ for $A\in\mathcal{A}$. So on the open set $U$ of all $x$ with $\sum_ay_a(x)>0$ the map $r(x)=\sum_ay_a(x)e_a/\sum_ay_a(x)$ is a retraction onto $G$.

(2) We may suppose that $K\subseteq\mathbb{R}^N$, with $U$ and $r$ as in the definition. The metric of $K$ need not be the Euclidean one. By the continuity of $r$ and the compactness of $K$ there is $\beta>0$ such that for all $x\in K$ and $y\in\mathbb{R}^N$ with $|x-y|<\beta$ we have $y\in U$ and $d(r(y),x)<\delta$. Let $\mathcal{A}$ be the set of all functions $w\circ\pi_m$ with $m\in\mathbb{N}$ and $w\in C(X_m,\mathbb{R})$. Since $w\circ\pi_m=w\circ\varphi_{m,l}\circ\pi_l$ for $m\le l$, this is a subalgebra of $C(X,\mathbb{R})$, and its elements can be written with arbitrarily large $m$. It contains the constant functions and separates the points of $X$. By {prf:ref}`thm-stone-weierstrass`(1) we can approximate the $N$ coordinates of $h$ by elements of $\mathcal{A}$. So there are $m\ge m_0$ and a continuous map $w\colon X_m\to\mathbb{R}^N$ with $|w(\pi_m(x))-h(x)|<\beta$ for all $x\in X$. As $\pi_m$ is surjective ({prf:ref}`prop-inverse-limit-sequence`(1)), $w(X_m)\subseteq U$, and $h'=r\circ w$ has the required property.
:::

:::{prf:theorem} Approximate diagrams of a homeomorphism
:label: thm-approximate-diagram-of-homeomorphism

Let $(X_n,\varphi_n)$ and $(Y_n,\psi_n)$ be inverse sequences of nonempty compact metric spaces with surjective bonding maps such that all spaces $X_n$ and $Y_n$ are Euclidean neighbourhood retracts, for instance cubes or finite graphs. Let $X$ and $Y$ be their limits, with the projections $\pi_n\colon X\to X_n$ and $\rho_n\colon Y\to Y_n$, let $f\colon X\to Y$ be a homeomorphism, and let $(\varepsilon_j)_{j\ge1}$ be a sequence of positive numbers. There is an approximate diagram between the two sequences with the errors $\varepsilon_j$ such that for all $j\ge1$

$$
\begin{aligned}
\|\rho_s\circ f-\psi_{s,n(j)}\circ f_j\circ\pi_{m(j)}\|&\le\varepsilon_j\qquad\text{for all $s\le n(j)$, if $j$ is odd},\\
\|\pi_s\circ f^{-1}-\varphi_{s,m(j)}\circ g_j\circ\rho_{n(j)}\|&\le\varepsilon_j\qquad\text{for all $s\le m(j)$, if $j$ is even}.
\end{aligned}
$$
:::

:::{prf:proof}
Let $g=f^{-1}$. We may replace $\varepsilon_j$ by $\min\{\varepsilon_1,\dots,\varepsilon_j\}$, and so we may suppose that $\varepsilon_1\ge\varepsilon_2\ge\cdots$. We construct $n(j)$, $m(j)$, a number $\delta_j>0$, and the map $f_j$ or $g_j$ by recursion on $j$, where $m(0)=n(0)=0$.

Let $j$ be odd, and choose an arbitrary $n(j)>n(j-1)$. By uniform continuity there is $\delta_j>0$ such that for all $y,y'\in Y_{n(j)}$ with $d(y,y')<\delta_j$

- (i) the images of $y$ and $y'$ under $\psi_{s,n(j)}$ have a distance less than $\frac12\varepsilon_j$ for all $s\le n(j)$;
- (ii) the images of $y$ and $y'$ under $\varphi_{s,m(i)}\circ g_i\circ\psi_{n(i),n(j)}$ have a distance less than $\frac12\varepsilon_i$ for all even $i<j$ and all $s\le m(i)$.

By {prf:ref}`lem-maps-from-inverse-limits`(2) there are $m(j)>m(j-1)$ and a continuous map $f_j\colon X_{m(j)}\to Y_{n(j)}$ with $\|f_j\circ\pi_{m(j)}-\rho_{n(j)}\circ f\|<\delta_j$.

Let $j$ be even. We interchange the roles of the two sequences. So we choose an arbitrary $m(j)>m(j-1)$, then $\delta_j>0$ such that for all $x,x'\in X_{m(j)}$ with $d(x,x')<\delta_j$ the images under $\varphi_{s,m(j)}$ have a distance less than $\frac12\varepsilon_j$ for $s\le m(j)$ and the images under $\psi_{s,n(i)}\circ f_i\circ\varphi_{m(i),m(j)}$ have a distance less than $\frac12\varepsilon_i$ for all odd $i<j$ and $s\le n(i)$. Then we choose $n(j)>n(j-1)$ and $g_j\colon Y_{n(j)}\to X_{m(j)}$ with $\|g_j\circ\rho_{n(j)}-\pi_{m(j)}\circ g\|<\delta_j$.

By (i) and its counterpart for even $j$ we have

$$
\|\psi_{s,n(j)}\circ f_j\circ\pi_{m(j)}-\rho_s\circ f\|\le\tfrac12\varepsilon_j,\qquad\|\varphi_{s,m(j)}\circ g_j\circ\rho_{n(j)}-\pi_s\circ g\|\le\tfrac12\varepsilon_j
$$ (eq-arcs-stage-approximation)

for odd $j$ and $s\le n(j)$, and for even $j$ and $s\le m(j)$. This proves the last claim. It remains to prove (a) to (d) of {prf:ref}`def-approximate-diagram`. By symmetry we may suppose that $j$ is odd, and prove (a) and (c). Let $s\le n(j)$.

To prove (a), let $l\ge j$ be odd and $x\in X_{m(l)}$. Choose $\tilde x\in X$ with $\pi_{m(l)}(\tilde x)=x$. By {eq}`eq-arcs-stage-approximation` the points $\psi_{s,n(j)}(f_j(\varphi_{m(j),m(l)}(x)))=\psi_{s,n(j)}(f_j(\pi_{m(j)}(\tilde x)))$ and $\psi_{s,n(l)}(f_l(x))$ have distances at most $\frac12\varepsilon_j$ and $\frac12\varepsilon_l\le\frac12\varepsilon_j$ from $\rho_s(f(\tilde x))$.

To prove (c), let $l>j$ be even and $y\in Y_{n(l)}$. Choose $\tilde y\in Y$ with $\rho_{n(l)}(\tilde y)=y$. The points $g_l(y)$ and $\pi_{m(l)}(g(\tilde y))$ have a distance less than $\delta_l$. So by the choice of $\delta_l$ their images under $\psi_{s,n(j)}\circ f_j\circ\varphi_{m(j),m(l)}$ have a distance less than $\frac12\varepsilon_j$. The image of the second point is $\psi_{s,n(j)}(f_j(\pi_{m(j)}(g(\tilde y))))$, and by {eq}`eq-arcs-stage-approximation` it has a distance at most $\frac12\varepsilon_j$ from $\rho_s(f(g(\tilde y)))=\rho_s(\tilde y)=\psi_{s,n(l)}(y)$.
:::

Without a condition on the terms of the sequences the theorem is false.

:::{prf:example} A homeomorphism without approximate diagrams
:label: ex-homeomorphism-without-approximate-diagram

Let $P$ be a pseudo-arc with a metric $d$. Every continuous map $I\to P$ is constant. Let $(I,\varphi_n)$ be an inverse sequence with surjective bonding maps whose limit is homeomorphic to $P$, and let $(P,\psi_n)$ be the sequence whose terms are equal to $P$ and whose bonding maps are the identity. Then the limits of the two sequences are homeomorphic, but there is no approximate diagram between $(I,\varphi_n)$ and $(P,\psi_n)$ with $\varepsilon_1<\frac12\operatorname{diam}P$.
:::

:::{prf:proof}
Let $f\colon I\to P$ be continuous. The set $K=f(I)$ is a subcontinuum of $P$, hence indecomposable. There is a decreasing sequence of closed intervals $I=J_0\supseteq J_1\supseteq\cdots$ with $f(J_n)=K$ such that $J_n$ has the length $2^{-n}$. Indeed, if $f(J_n)=K$ and $J$ and $J'$ are the two halves of $J_n$, then $K$ is the union of the continua $f(J)$ and $f(J')$, and so one of them is equal to $K$. As $f$ is uniformly continuous, the diameter of $f(J_n)=K$ tends to $0$. So $K$ is a point.

A sequence $(I,\varphi_n)$ as in the statement exists by {prf:ref}`thm-chainable-inverse-limit`(1). In an approximate diagram the map $f_1\colon I\to P$ is constant. Condition (c) for $i=j=1$ and $l=2$ says that the constant map $f_1\circ\varphi_{m(1),m(2)}\circ g_2$ has distance at most $\varepsilon_1$ from the identity of $P$. So every point of $P$ has distance at most $\varepsilon_1$ from one and the same point, and $\operatorname{diam}P\le2\varepsilon_1$.
:::

% history

Bing and Jones discovered in 1954, independently of each other, a homogeneous plane continuum that is neither a simple closed curve nor a pseudo-arc. In 1959 they described it in a joint paper as a circle of pseudo-arcs (pp. 171–173 of {cite}`BingJones1959`). To show that it is unique and homogeneous they cut it into arcs of pseudo-arcs and proved {prf:ref}`thm-extension-from-end-fibres`. They also constructed a circle of pseudo-arcs in the plane (Theorem 10, pp. 181–189, and pp. 189–191 of {cite}`BingJones1959`). Their definition requires a circle-like continuum with a continuous decomposition into pseudo-arcs over a circle. By {prf:ref}`thm-circle-of-pseudo-arcs`(3) such a continuum satisfies the definition used here. Domokos and Prajs proved in 2023 that a continuum satisfies the definition used here if and only if it is homeomorphic to the continuum of Bing and Jones, and so the two definitions are equivalent. Their proof uses {prf:ref}`thm-extension-from-end-fibres` (Theorem 6.1, p. 460 of {cite}`DomokosPrajs2023`). Hoehn and Oversteegen proved in 2016 that the circle, the pseudo-arc, and the circle of pseudo-arcs are the only nondegenerate homogeneous continua in the plane (Theorem 2, p. 180 of {cite}`HoehnOversteegen2016`).

Rogers constructed solenoids of pseudo-arcs in a similar way (p. 220 of {cite}`Rogers1983`), and Lewis proved that over every solenoid there is only one such circle-like continuum (Theorem 3, pp. 167–168 of {cite}`Lewis1983CircleLike`). Burgess and Lewis asked whether the same can be done for every homogeneous one-dimensional continuum (p. 92 of {cite}`Lewis1985`; Problem 24, p. 368 of {cite}`Lewis1983Problems`). Burgess asked whether $\mathbb{R}^3$ has a continuous decomposition into pseudo-arcs, with a quotient space homeomorphic to $\mathbb{R}^3$, for which the preimage of every one-dimensional continuum is one-dimensional, and whether the preimages of homogeneous one-dimensional continua are then homogeneous (p. 173 of {cite}`Burgess1981`). Lewis announced in 1983 a positive answer to the question on homogeneous one-dimensional continua (Theorem 4, p. 79 of {cite}`Lewis1983Decompositions`) and published the proof in 1985. Lewis wrote a one-dimensional continuum $D$ as the limit of an inverse sequence of finite graphs, replaced the edges of the graphs by arcs of pseudo-arcs, and lifted the bonding maps (pp. 93–94 of {cite}`Lewis1985`). In {prf:ref}`thm-pseudo-arcs-over-one-dimensional-spaces` a light map $D\to I$ takes the place of the inverse sequence. Since the fibres of Lewis's continuum are terminal (p. 98 of {cite}`Lewis1985`; Section 6 of {cite}`LupiniControlled2026`), both constructions give the same space by {prf:ref}`cor-curves-of-pseudo-arcs`(2). Applied to the Menger curve, whose homogeneity Anderson proved in 1958 (Theorems II and III, pp. 320 and 322 of {cite}`Anderson1958Curve`), and to the homogeneous continua of Case, they give further homogeneous curves (p. 98 of {cite}`Lewis1985`).

Lewis asked three questions about curves of pseudo-arcs in general. Are two curves of pseudo-arcs over homeomorphic curves homeomorphic (Question 2, p. 231 of {cite}`Lewis1984Unique`; Question 2, p. 99 of {cite}`Lewis1985`)? Does every homeomorphism between the two base curves lift to a homeomorphism (Question 3, p. 231 of {cite}`Lewis1984Unique`)? Are the fibres always terminal (Question 1, p. 98 of {cite}`Lewis1985`)? Lewis had remarked in 1983 that the answer to the first question is positive if all fibres are terminal, but had not given a proof (p. 80 of {cite}`Lewis1983Decompositions`; Problem 23, p. 368 of {cite}`Lewis1983Problems`). {prf:ref}`cor-curves-of-pseudo-arcs`(2) contains this result, and {prf:ref}`thm-lifting-to-spaces-of-pseudo-arcs`(2) gives the lifts if all fibres are terminal. By a theorem of Maćkowiak and Tymchatyn, which Kawamura and Prajs quote, all fibres are terminal if the curve of pseudo-arcs is atriodic, that is, if it has no subcontinua $K\subseteq L$ such that $L\setminus K$ has at least three components ((13.7), pp. 32–33 of {cite}`MackowiakTymchatyn1984`; Lemma 10, p. 154 of {cite}`KawamuraPrajs1991`). In general the answers to all three questions are negative. Prajs answered the first and the third in an article of 2000. It contains a continuous decomposition of an annulus into pseudo-arcs whose quotient space is a circle (Theorem 7, p. 1751 of {cite}`Prajs2000`). From this decomposition Prajs obtained two plane curves of pseudo-arcs, one over $I$ and one over the circle. Their fibres are not terminal. The curves are not atriodic, whereas those of Bing and Jones are, and so they are not homeomorphic to them (Theorem 8 and the text before and after it, pp. 1752–1753 of {cite}`Prajs2000`). Another example is the Sierpiński universal plane curve, which is locally connected. Prajs had proved in 1998 that it has a continuous decomposition into pseudo-arcs whose quotient space is homeomorphic to the curve itself (Corollary 18, p. 36 of {cite}`Prajs1998`). Its members are not terminal, as Lewis noted (p. 65 of {cite}`Lewis1999`) and as {prf:ref}`prop-terminal-in-locally-connected-continua` shows. So the Sierpiński curve is not homeomorphic to the curve of pseudo-arcs over it that has terminal fibres, and no homeomorphism of the base lifts to a homeomorphism between the two. That this curve, too, answers the first and the third question is pointed out in a preprint of Lupini posted on Zenodo, which has not been refereed (Section 1.4 of {cite}`LupiniControlled2026`).

The proofs of Bing, Jones, and Lewis compare chains of open sets, and several of the lemmas on chains are false as they are printed. The faults are reported in two preprints of Lupini posted on Zenodo, which have not been refereed. One of them treats the work of Bing and Jones {cite:p}`LupiniSeparation2026`. It contains the arc with shrinking fibres of {prf:ref}`prop-arc-with-shrinking-fibres`, shows that the theorems on patterns need a condition on the marked sets and on the limits of the fibres, and proves the corrected statements. Bing and Jones use the printed statements only for arcs whose fibres depend continuously on the parameter, and there the corrected statements give what their proof of {prf:ref}`thm-extension-from-end-fibres` needs. Here this theorem is derived from an interpolation theorem for decompositions of chainable continua ({prf:ref}`thm-fibre-interpolation`), which for finitely many prescribed fibres is also in a preprint of Codenotti and Lupini (Theorem B.2 of {cite}`CodenottiLupiniGenerators2026`).

The other preprint treats the work of Lewis {cite:p}`LupiniControlled2026`. It contains {prf:ref}`ex-chain-maps-not-followed` and proves {prf:ref}`prop-homeomorphisms-following-chain-maps` for finite sets $S$. Lewis had also stated that for every chain that covers an arc of pseudo-arcs there is a number $\delta>0$ such that each subchain that covers a fibre and has no superfluous link also covers the fibres at a distance less than $\delta$ (p. 95 of {cite}`Lewis1985`). The preprint disproves this for a chain of two links (Section 4 of {cite}`LupiniControlled2026`), and by {prf:ref}`prop-smallest-subchains-covering-a-fibre` it is false for all chains of sufficiently small links. The preprint proves {prf:ref}`thm-extension-over-one-dimensional-spaces` for spaces that have fine coordinates on the fibres and for finitely many prescribed fibres, and deduces the results of Lewis from it without chains and without approximate diagrams. It does not decide whether spaces with terminal fibres always have fine coordinates (Section 1.4 of {cite}`LupiniControlled2026`). For the base $I$ this follows from a theorem of Hagopian, Marsh, and Prajs of 2021, by which a continuum with a monotone map onto $I$ is chainable if the fibres are chainable and terminal (Propositions 3 and 4(3), p. 214 of {cite}`HagopianMarshPrajs2021`). For a pseudo-arc as the base it follows from a theorem of Lewis, which Prajs extended and by which a curve of pseudo-arcs with terminal fibres is then a pseudo-arc (Theorem 4, p. 27 of {cite}`Prajs1998`). {prf:ref}`thm-terminal-fibres-have-fine-coordinates` shows it for continuous decompositions into pseudo-arcs over all compact metrizable spaces of dimension at most one.

That a continuous map with zero-dimensional fibres does not lower the dimension of a compact metrizable space was proved by Hurewicz in 1927, and Hurewicz and Wallman extended it to closed maps of separable metrizable spaces (Theorem 1.12.4 and p. 140 of {cite}`Engelking1978`; Theorem VI 7, pp. 91–92 of {cite}`HurewiczWallman1948`). The implication from (b) to (a) in {prf:ref}`prop-one-dimensional-spaces-and-graphs` is a special case. The proof given here goes through maps to graphs.

Mioduszewski described in 1963 the maps between limits of inverse sequences of polyhedra by diagrams that commute up to small errors (Theorems 2 to 4, pp. 40–43 of {cite}`Mioduszewski1963`). Lewis used such diagrams in 1985 for sequences of arbitrary compact metric spaces (Theorems 2 and 3, pp. 94–95 of {cite}`Lewis1985`). The condition on the terms of the sequences in {prf:ref}`thm-approximate-diagram-of-homeomorphism`, {prf:ref}`ex-omitted-terms` and {prf:ref}`ex-homeomorphism-without-approximate-diagram`, and the bounds at the terms that occur in the diagram are in the second preprint (Section 5 of {cite}`LupiniControlled2026`).
