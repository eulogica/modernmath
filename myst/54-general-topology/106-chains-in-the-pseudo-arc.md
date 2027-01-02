(sec-chains-in-the-pseudo-arc)=
# Chains in the pseudo-arc

The pseudo-arc can be covered by arbitrarily fine chains of open sets, and its homeomorphisms can be chosen such that they respect given chains, given maps onto an interval, and prescribed values at one or two points. A chain is a finite sequence of nonempty open sets in which two sets meet if and only if they are equal or consecutive ({prf:ref}`def-chainable-continuum`). Chains with union $X$ and continuous maps from $X$ onto an interval carry almost the same information ({prf:ref}`lem-chains-and-interval-maps`). So statements about chains in the pseudo-arc follow from the theorems on maps between pseudo-arcs ({prf:ref}`thm-pseudo-arc-surjections`) and on approximate lifting ({prf:ref}`thm-hereditarily-indecomposable-lifting`), and no combinatorial induction is necessary.

This page contains

1. fine chains whose end links contain given points ({prf:ref}`lem-fine-marked-chains`), and maps with small fibres for which the fibres over the ends of the interval are given points ({prf:ref}`lem-fine-pointed-interval-maps`);
2. homeomorphisms between pseudo-arcs that approximately transform a given map onto an interval into another one ({prf:ref}`prop-marked-interval-approximation`), or that map the links of a chain into the links of another one ({prf:ref}`lem-matching-marked-chains`);
3. the theorem that two pseudo-arcs in a metric space that are close to each other in the Hausdorff metric are related by a homeomorphism that moves all points only a little ({prf:ref}`prop-homeomorphic-nearness`), and its consequence that the homeomorphism group acts on the pseudo-arc with open evaluation maps ({prf:ref}`prop-open-evaluation-pseudo-arc`);
4. the approximation of maps on closed sets by homeomorphisms ({prf:ref}`prop-approximation-on-closed-sets`), and the realisation of patterns by chains ({prf:ref}`lem-pattern-realisation`);
5. sequences of chains each of which is crooked in the one before it, two versions of crookedness, and what they have in common ({prf:ref}`prop-crookedness-under-consolidation`, {prf:ref}`prop-crookedness-under-refinement`, {prf:ref}`prop-crooked-chains-intersection`, and {prf:ref}`prop-endpoint-patterns`);
6. continuous functions on the union of a chain, where a compactness condition cannot be left out ({prf:ref}`prop-compact-pattern-lemma` and {prf:ref}`ex-oscillation-on-nested-chains`);
7. chains with disjoint links, and homeomorphisms that move a given point to one of two ends ({prf:ref}`prop-coarsenings-and-quasi-refinements` and {prf:ref}`thm-moving-a-point-to-an-end`).

We write $I=[0,1]$. The links of a chain are numbered from $1$. For a continuum $X$ the letter $d$ stands for any metric that defines its topology, and $\|f-g\|$ is the supremum of the distances $d(f(x),g(x))$ for maps $f$ and $g$ to a metric space. Marked continua and marked maps are those of {prf:ref}`def-end-point-chainable`. By {prf:ref}`thm-hereditarily-indecomposable-end-points` a pseudo-arc becomes $\{0\}$-marked by any of its points, and $\{0,1\}$-marked by any two points of different composants.

(sec-taut-chains)=
## Taut chains and maps onto intervals

:::{prf:definition} Taut chain
:label: def-taut-chain

Let $X$ be a continuum. A chain $(C_1,\dots,C_n)$ in $X$ with $n\ge2$ is *taut* if

1. its union $C_1\cup\dots\cup C_n$ is $X$,
2. $\overline{C_i}\cap\overline{C_j}=\emptyset$ whenever $|i-j|\ge2$, and
3. $C_1\not\subseteq\overline{C_2}$ and $C_n\not\subseteq\overline{C_{n-1}}$.

A set $A\subseteq X$ is *private to* the link $C_i$ if $A\subseteq C_i$ and $A\cap\overline{C_j}=\emptyset$ for all $j\ne i$. The *mesh* of a chain in a metric space is the largest diameter of its links.
:::

Every link $C_i$ of a taut chain contains a point $x$ such that $\{x\}$ is private to $C_i$. For $i=1$ and $i=n$ this is contained in the definition. If it were false for some $i$ with $1<i<n$, then $X$ would be the union of the two nonempty closed sets $\overline{C_1}\cup\dots\cup\overline{C_{i-1}}$ and $\overline{C_{i+1}}\cup\dots\cup\overline{C_n}$, which are disjoint by (2), although $X$ is connected.

:::{prf:lemma} Chains and maps onto an interval
:label: lem-chains-and-interval-maps

Let $X$ be a continuum.

1. Let $m\ge2$ and let $h\colon X\to[1,m]$ be a continuous surjective map. The sets $D_j=h^{-1}((j-\frac23,j+\frac23))$ with $1\le j\le m$ form a taut chain $(D_1,\dots,D_m)$ with $\overline{D_j}\subseteq h^{-1}([j-\frac23,j+\frac23])$ for all $j$. The set $h^{-1}(\{1\})$ is private to $D_1$, and $h^{-1}(\{m\})$ is private to $D_m$.
2. Let $(C_1,\dots,C_n)$ be a chain in $X$ with union $X$ such that $n\ge2$, $C_1\not\subseteq C_2$, and $C_n\not\subseteq C_{n-1}$, for example a taut chain. There is a continuous surjective map $g\colon X\to[1,n]$ with $C_i=g^{-1}((i-1,i+1))$ for $1\le i\le n$, $g^{-1}(\{1\})=C_1\setminus C_2$, and $g^{-1}(\{n\})=C_n\setminus C_{n-1}$.
3. Let $(C_1,\dots,C_n)$ be as in (2). There is a taut chain $(D_1,\dots,D_n)$ in $X$ with $\overline{D_i}\subseteq C_i$ for all $i$ such that $C_1\setminus C_2$ is private to $D_1$ and $C_n\setminus C_{n-1}$ is private to $D_n$.
4. Let $(C_1,\dots,C_n)$ be a taut chain in $X$, and let $A$ and $B$ be nonempty closed sets that are private to $C_1$ and to $C_n$. There is a continuous surjective map $g\colon X\to[1,n]$ with $g(C_i)\subseteq[i-\frac12,i+\frac12]$ for $1\le i\le n$, $g(A)=\{1\}$, and $g(B)=\{n\}$.
:::

:::{prf:proof}
(1) Every $t\in[1,m]$ has distance at most $\frac12$ from some $j\in\{1,\dots,m\}$, so the union of the open sets $D_j$ is $X$. The set $h^{-1}([j-\frac23,j+\frac23])$ is closed and contains $D_j$, so it contains $\overline{D_j}$. These sets are disjoint for two indices whose difference is at least $2$, because $\frac43<2$. As $h$ is surjective, $D_j$ is not empty, and $D_j\cap D_{j+1}$ contains the nonempty set $h^{-1}(\{j+\frac12\})$ for $j<m$. Finally $h^{-1}(\{1\})$ is contained in $D_1$, and it is disjoint from $\overline{D_j}$ for $j\ge2$ because $1<j-\frac23$. In the same way $h^{-1}(\{m\})$ is private to $D_m$. As these two sets are not empty, condition (3) of {prf:ref}`def-taut-chain` holds.

(2) No link is equal to $X$. Indeed, let $C_i=X$. If $i\ge2$, then $C_1\cap C_i\ne\emptyset$, so $i=2$ and $C_1\subseteq C_2$, which is excluded. If $i=1$, then $C_n\cap C_1\ne\emptyset$, so $n=2$ and $C_2\subseteq C_1$, which is excluded too. Hence $f_i(x)=d(x,X\setminus C_i)$ defines a continuous function on $X$ that is positive on $C_i$ and $0$ elsewhere ({prf:ref}`prop-distance-to-set`). Every point $x\in X$ belongs to exactly one link, or to exactly two links, and these are consecutive. So the function

$$
g(x)=\frac{\sum_{i=1}^n i\,f_i(x)}{\sum_{i=1}^n f_i(x)}
$$

is well defined and continuous. If $x$ belongs only to $C_j$, then $g(x)=j$. If $x\in C_j\cap C_{j+1}$, then $j<g(x)<j+1$. In both cases we see that $x\in C_i$ if and only if $i-1<g(x)<i+1$. Moreover $g(x)=1$ if and only if $x$ belongs to $C_1$ and to no other link, that is, $x\in C_1\setminus C_2$, and $g(x)=n$ if and only if $x\in C_n\setminus C_{n-1}$. These two sets are not empty, so the interval $g(X)$ contains $1$ and $n$ ({prf:ref}`thm-connected-image` and {prf:ref}`thm-connected-subsets-line`), and $g$ is surjective.

(3) Apply (1) to the map $g$ of (2). As $[i-\frac23,i+\frac23]\subseteq(i-1,i+1)$, we have $\overline{D_i}\subseteq C_i$.

(4) For $1\le i\le n$ let $A_i$ be the set of all points that belong to $C_i$ and to no other link, and for $1\le i<n$ let $B_i=\overline{C_i\cap C_{i+1}}$. The set $A_i$ is the complement of the union of the other links. So these sets are closed, and their union is $X$. The sets $A_i$ are pairwise disjoint. If $i<j$, then $B_i\subseteq\overline{C_i}$ and $B_j\subseteq\overline{C_{j+1}}$, so $B_i\cap B_j=\emptyset$. If $A_i\cap B_j\ne\emptyset$, the open set $C_i$ meets the closures of $C_j$ and of $C_{j+1}$, so it meets these two sets, and $i\in\{j,j+1\}$. Moreover $A\subseteq A_1$ is disjoint from $B_1\subseteq\overline{C_2}$, and $B\subseteq A_n$ is disjoint from $B_{n-1}\subseteq\overline{C_{n-1}}$.

Let $g(x)=i+\frac12$ for $x\in B_i$. The compact space $A_i$ is normal ({prf:ref}`thm-compact-normal`). By Urysohn's lemma ({prf:ref}`thm-urysohn-lemma`) there is a continuous function on $A_i$ with values in $[i-\frac12,i+\frac12]\cap[1,n]$ that has the value $i-\frac12$ on $A_i\cap B_{i-1}$ if $i>1$, the value $i+\frac12$ on $A_i\cap B_i$ if $i<n$, the value $1$ on $A$ if $i=1$, and the value $n$ on $B$ if $i=n$. Let $g$ be equal to this function on $A_i$. All these definitions agree where two of the closed sets meet, so $g$ is continuous by {prf:ref}`prop-pasting`(2). Since $C_i\subseteq B_{i-1}\cup A_i\cup B_i$, where $B_0=B_n=\emptyset$, we have $g(C_i)\subseteq[i-\frac12,i+\frac12]$. As $X$ is connected and $g$ has the values $1$ and $n$, it is surjective.
:::

:::{prf:lemma} Fine chains with marked ends
:label: lem-fine-marked-chains

Let $X$ be a nondegenerate hereditarily indecomposable chainable continuum, $d$ a metric that defines its topology, and $\varepsilon>0$.

1. For every $a\in X$ there is a taut chain in $X$ of mesh less than $\varepsilon$ such that $\{a\}$ is private to its first link.
2. If $a,b\in X$ belong to different composants of $X$, there is a taut chain in $X$ of mesh less than $\varepsilon$ such that $\{a\}$ is private to its first link and $\{b\}$ is private to its last link.
:::

:::{prf:proof}
By {prf:ref}`thm-hereditarily-indecomposable-end-points` there is a surjective $\frac\varepsilon2$-map $f\colon X\to I$ with $f(a)=0$, and in (2) also $f(b)=1$. By {prf:ref}`prop-epsilon-maps`(1) there is $\delta>0$ such that $|f(x)-f(y)|<\delta$ implies $d(x,y)<\frac\varepsilon2$. Choose an integer $m\ge2$ with $\frac4{3(m-1)}<\delta$ and let $h=1+(m-1)f\colon X\to[1,m]$. The sets $D_j=h^{-1}((j-\frac23,j+\frac23))$ form a taut chain by {prf:ref}`lem-chains-and-interval-maps`(1). For $x,y\in D_j$ we have $|f(x)-f(y)|<\frac4{3(m-1)}<\delta$, so the diameter of $D_j$ is at most $\frac\varepsilon2$. Since $h(a)=1$, and $h(b)=m$ in (2), the claims on $\{a\}$ and $\{b\}$ follow from the same lemma.
:::

Conversely, two points that are the ends of arbitrarily fine chains belong to different composants. The next lemma is stated for chains of open sets and of closed sets at the same time.

:::{prf:lemma} Ends of fine chains
:label: lem-ends-of-fine-chains

Let $X$ be a nondegenerate continuum with a metric $d$, and let $p,q\in X$. Suppose that for every $\varepsilon>0$ there are sets $A_1,\dots,A_n\subseteq X$ of diameter less than $\varepsilon$ that are all open or all closed, such that $A_1\cup\dots\cup A_n=X$, $A_i\cap A_j=\emptyset$ for $|i-j|\ge2$, $p\in A_1$, and $q\in A_n$. Then $X$ is the only subcontinuum of $X$ that contains $p$ and $q$. So $q$ does not belong to the composant of $p$.
:::

:::{prf:proof}
Let $K$ be a subcontinuum that contains $p$ and $q$, and let $A_1,\dots,A_n$ be as above for some $\varepsilon>0$. Suppose that $K\cap A_i=\emptyset$ for some $i$. Then $1<i<n$, and $K$ is contained in the union of $A_1\cup\dots\cup A_{i-1}$ and $A_{i+1}\cup\dots\cup A_n$. These two sets are disjoint, both are open or both are closed, and $K$ meets the first in $p$ and the second in $q$. This contradicts the connectedness of $K$ ({prf:ref}`prop-connected-subsets`(1)). So $K$ meets all sets $A_i$, and every point of $X$ has distance less than $\varepsilon$ from $K$. As $\varepsilon$ is arbitrary and $K$ is closed, $K=X$.
:::

:::{prf:lemma} Maps with small fibres and given end fibres
:label: lem-fine-pointed-interval-maps

Let $P$ be a pseudo-arc with a metric $d$ that defines its topology, let $a\in P$, and let $\varepsilon>0$. There is a continuous surjective $\varepsilon$-map $\pi\colon P\to I$ with $\pi^{-1}(\{0\})=\{a\}$. If $b\in P$ does not belong to the composant of $a$, there is such a map with $\pi^{-1}(\{0\})=\{a\}$ and $\pi^{-1}(\{1\})=\{b\}$.
:::

:::{prf:proof}
Since $P$ has more than one composant ({prf:ref}`thm-composants`(2)), it suffices to prove the second claim. By {prf:ref}`thm-hereditarily-indecomposable-end-points`(2) there is a surjective $\varepsilon$-map $f\colon P\to I$ with $f(a)=0$ and $f(b)=1$. The function

$$
e(x)=\frac{d(x,a)}{d(x,a)+d(x,b)}
$$

is continuous with values in $I$, it is $0$ only at $a$, and it is $1$ only at $b$. For $0<t<1$ let $\pi_t=(1-t)f+te$. Then $\pi_t(a)=0$ and $\pi_t(b)=1$, so $\pi_t$ is a surjective map to $I$. If $\pi_t(x)=0$, then $e(x)=0$ and $x=a$. If $\pi_t(x)=1$, then $e(x)=1$ and $x=b$. Since $\|\pi_t-f\|\le t$ and the $\varepsilon$-maps form an open set ({prf:ref}`prop-epsilon-maps`), $\pi_t$ is an $\varepsilon$-map if $t$ is small enough.
:::

(sec-homeomorphisms-respecting-chains)=
## Homeomorphisms that respect maps and chains

:::{prf:proposition} Approximate conjugacy of maps
:label: prop-marked-interval-approximation

Let $F\subseteq\{0,1\}$, let $P$ and $Q$ be $F$-marked pseudo-arcs and $Z$ an $F$-marked chainable continuum, and let $g\colon P\to Z$ and $f\colon Q\to Z$ be marked continuous surjective maps. For every $\varepsilon>0$ there is a marked homeomorphism $h\colon P\to Q$ with $\|f\circ h-g\|<\varepsilon$.

In particular let $P$ and $Q$ be pseudo-arcs, let $g\colon P\to I$ and $f\colon Q\to I$ be continuous surjective maps, and let $\varepsilon>0$.

1. There is a homeomorphism $h\colon P\to Q$ with $\|f\circ h-g\|<\varepsilon$.
2. If $a\in P$ and $b\in Q$ satisfy $g(a)=0=f(b)$, then $h$ can be chosen with $h(a)=b$.
3. If moreover $a'\in P$ and $b'\in Q$ satisfy $g(a')=1=f(b')$, $a'$ does not belong to the composant of $a$, and $b'$ does not belong to the composant of $b$, then $h$ can be chosen with $h(a)=b$ and $h(a')=b'$.
:::

:::{prf:proof}
By {prf:ref}`lem-pseudo-arc-factorisation` there is a marked continuous surjective map $v\colon P\to Q$ with $\|f\circ v-g\|<\frac\varepsilon2$. As $f$ is uniformly continuous, there is $\delta>0$ such that $d(y,y')<\delta$ implies $d(f(y),f(y'))<\frac\varepsilon2$ for $y,y'\in Q$. By {prf:ref}`thm-pseudo-arc-surjections` there is a marked homeomorphism $h\colon P\to Q$ with $\|h-v\|<\delta$. Then $\|f\circ h-g\|\le\|f\circ h-f\circ v\|+\|f\circ v-g\|<\varepsilon$.

For the second part let $Z=I$, which is marked by the points $i\in F$. In (1) let $F=\emptyset$. In (2) let $F=\{0\}$, and mark $P$ by $a$ and $Q$ by $b$. In (3) let $F=\{0,1\}$, and mark $P$ by $a,a'$ and $Q$ by $b,b'$. These are $F$-marked pseudo-arcs by {prf:ref}`thm-hereditarily-indecomposable-end-points`, and the maps $f$ and $g$ are marked.
:::

The fibres of $f$ and $g$ over $0$ and $1$ may have more than one point. The homeomorphism $h$ need not map the first to the second, but $a$ and $b$ can be arbitrary points of these fibres.

:::{prf:lemma} Matching chains
:label: lem-matching-marked-chains

Let $P$ and $Q$ be pseudo-arcs, and let $(C_1,\dots,C_n)$ and $(D_1,\dots,D_n)$ be taut chains in $P$ and in $Q$ with the same number of links.

1. There is a homeomorphism $h\colon P\to Q$ with $h(C_i)\subseteq D_i$ for $1\le i\le n$.
2. If $a\in P$ and $b\in Q$ are points such that $\{a\}$ is private to $C_1$ and $\{b\}$ is private to $D_1$, then $h$ can be chosen with $h(a)=b$.
3. If moreover $a'\in P$ and $b'\in Q$ are points such that $\{a'\}$ is private to $C_n$, $\{b'\}$ is private to $D_n$, $a'$ does not belong to the composant of $a$, and $b'$ does not belong to the composant of $b$, then $h$ can be chosen with $h(a)=b$ and $h(a')=b'$.
:::

:::{prf:proof}
If $a$ or $a'$ is not given, let it be any point such that $\{a\}$ is private to $C_1$, or $\{a'\}$ is private to $C_n$. By {prf:ref}`lem-chains-and-interval-maps`(4) there is a continuous surjective map $g\colon P\to[1,n]$ with $g(C_i)\subseteq[i-\frac12,i+\frac12]$ for all $i$, $g(a)=1$, and $g(a')=n$. By part (2) of the same lemma there is a continuous surjective map $f\colon Q\to[1,n]$ with $D_i=f^{-1}((i-1,i+1))$ for all $i$ that is equal to $1$ on $D_1\setminus D_2$ and equal to $n$ on $D_n\setminus D_{n-1}$. So $f(b)=1$ in (2) and (3), and $f(b')=n$ in (3).

We apply {prf:ref}`prop-marked-interval-approximation` to the maps $\frac{g-1}{n-1}$ and $\frac{f-1}{n-1}$. It gives a homeomorphism $h\colon P\to Q$ with $|f(h(x))-g(x)|<\frac12$ for all $x\in P$, with $h(a)=b$ in (2), and with $h(a)=b$ and $h(a')=b'$ in (3). If $x\in C_i$, then $|f(h(x))-i|<\frac12+\frac12$, so $h(x)\in D_i$.
:::

(sec-nearby-pseudo-arcs)=
## Nearby pseudo-arcs and small homeomorphisms

:::{prf:proposition} Nearby pseudo-arcs
:label: prop-homeomorphic-nearness

Let $Y$ be a metric space, let $D\subseteq Y$ be a pseudo-arc, and let $a_0,a_1\in D$ be points of different composants of $D$. For every $\varepsilon>0$ there is $\delta>0$ with the following properties. Let $E\subseteq Y$ be a pseudo-arc whose Hausdorff distance from $D$ is less than $\delta$.

1. There is a homeomorphism $j\colon D\to E$ with $d(j(x),x)<\varepsilon$ for all $x\in D$.
2. If $e_0\in E$ and $d(a_0,e_0)<\delta$, then $j$ can be chosen with $j(a_0)=e_0$.
3. If $e_0,e_1\in E$ belong to different composants of $E$, $d(a_0,e_0)<\delta$, and $d(a_1,e_1)<\delta$, then $j$ can be chosen with $j(a_0)=e_0$ and $j(a_1)=e_1$.

In particular, if $D_1,D_2,\dots$ are pseudo-arcs in $Y$ that converge to $D$ in the Hausdorff metric, there are homeomorphisms $j_n\colon D\to D_n$ such that $\sup_{x\in D}d(j_n(x),x)$ tends to $0$. If moreover $a_n'\in D_n$ are points that converge to a point $a\in D$, then these homeomorphisms can be chosen with $j_n(a)=a_n'$ for all $n$.
:::

:::{prf:proof}
By {prf:ref}`thm-hereditarily-indecomposable-end-points`(2) there is a surjective $\varepsilon$-map $f\colon D\to I$ with $f(a_0)=0$ and $f(a_1)=1$. As $D$ is closed in $Y$, it has a continuous extension $\theta\colon Y\to I$ by Tietze's theorem ({prf:ref}`thm-tietze-extension`).

There are $r>0$ and $\eta\in(0,\frac12)$ such that $d(x,y)<\varepsilon$ for all $x,y\in Y$ with $d(x,D)<r$, $d(y,D)<r$, and $|\theta(x)-\theta(y)|<2\eta$. Otherwise there are sequences $(x_k)$ and $(y_k)$ in $Y$ such that $d(x_k,D)$, $d(y_k,D)$, and $|\theta(x_k)-\theta(y_k)|$ tend to $0$ and $d(x_k,y_k)\ge\varepsilon$ for all $k$. As $D$ is compact, we may pass to subsequences and assume that $x_k\to x$ and $y_k\to y$ with $x,y\in D$. Then $f(x)=f(y)$ and $d(x,y)\ge\varepsilon$, which is impossible for an $\varepsilon$-map.

Choose $\delta\in(0,r]$ such that $\theta(y)<\eta$ for all $y\in Y$ with $d(a_0,y)<\delta$, and $\theta(y)>1-\eta$ for all $y\in Y$ with $d(a_1,y)<\delta$. Let $E$ be as in the statement. If $e_0$ or $e_1$ is not given, choose $e_i\in E$ with $d(a_i,e_i)<\delta$. Then $s_0=\theta(e_0)<\eta<1-\eta<\theta(e_1)=s_1$. Let

$$
\theta_E\colon E\to I,\qquad\theta_E(y)=\min\Bigl\{1,\max\Bigl\{0,\frac{\theta(y)-s_0}{s_1-s_0}\Bigr\}\Bigr\}.
$$

This is a continuous map with $\theta_E(e_0)=0$ and $\theta_E(e_1)=1$, so it is surjective. We have $|\theta_E(y)-\theta(y)|<\eta$ for all $y\in E$. This is clear if $\theta(y)\le s_0$ or $\theta(y)\ge s_1$. On $[s_0,s_1]$ the function $s\mapsto\frac{s-s_0}{s_1-s_0}-s$ is affine, and its values at the ends are $-s_0$ and $1-s_1$, whose absolute values are less than $\eta$.

By {prf:ref}`prop-marked-interval-approximation`, applied to $f\colon D\to I$ and $\theta_E\colon E\to I$, there is a homeomorphism $j\colon D\to E$ with $|\theta_E(j(x))-f(x)|<\eta$ for all $x\in D$, with $j(a_0)=e_0$ in (2), and with $j(a_0)=e_0$ and $j(a_1)=e_1$ in (3). For $x\in D$ we have $|\theta(j(x))-\theta(x)|<2\eta$, and the distances of $x$ and of $j(x)\in E$ from $D$ are less than $\delta\le r$. So $d(j(x),x)<\varepsilon$.

For the last claims choose a point $a_1$ of $D$ outside the composant of $a_0=a$; if no points are given, let $a_0$ be any point of $D$. For $k\ge1$ let $\delta_k$ be a number $\delta$ as above for $\varepsilon=\frac1k$. There are $n_1<n_2<\cdots$ such that for all $n\ge n_k$ the Hausdorff distance of $D$ and $D_n$ and the distance $d(a,a_n')$ are less than $\delta_k$. For $n_k\le n<n_{k+1}$ let $j_n$ be a homeomorphism as in (2) for $\varepsilon=\frac1k$ and $e_0=a_n'$, or as in (1) if no points are given. For $n<n_1$ let $j_n\colon D\to D_n$ be any homeomorphism, with $j_n(a)=a_n'$ if these points are given ({prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`(1)).
:::

For a pseudo-arc $P$ let $\mathrm{Homeo}(P)$ be its homeomorphism group. This is the Polish group $\mathrm{Hom}(P)$ of {prf:ref}`def-homeomorphism-group`.

:::{prf:proposition} Open evaluation maps
:label: prop-open-evaluation-pseudo-arc

Let $P$ be a pseudo-arc with a metric $d$ that defines its topology.

1. For every $p\in P$ the map $\mathrm{Homeo}(P)\to P$, $g\mapsto g(p)$, is continuous, open, and surjective.
2. Let $p,q\in P$ belong to different composants, and let $W\subseteq P\times P$ be the set of all pairs of points that belong to different composants. The map $\mathrm{Homeo}(P)\to W$, $g\mapsto(g(p),g(q))$, is continuous, open, and surjective.
3. For every $\varepsilon>0$ there is $\delta>0$ such that for all $x,y\in P$ with $d(x,y)<\delta$ there is $h\in\mathrm{Homeo}(P)$ with $h(x)=y$ and $d(h(z),z)<\varepsilon$ for all $z\in P$.
:::

:::{prf:proof}
Homeomorphisms of $P$ map composants to composants. So the map in (2) has its values in $W$. Both evaluation maps are clearly continuous, and they are surjective by {prf:ref}`thm-pseudo-arc-homogeneous`.

Let $g_0\in\mathrm{Homeo}(P)$, let $\mathcal{O}$ be a neighbourhood of $g_0$, and let $p$ and $q$ be as in (2); in (1) choose for $q$ any point outside the composant of $p$. For $j\in\mathrm{Homeo}(P)$ the supremum of $d(j^{-1}(x),x)$ over $x\in P$ is equal to the supremum of $d(x,j(x))$. As $\mathrm{Homeo}(P)$ is a topological group, there is therefore $\varepsilon>0$ such that $j\circ g_0\in\mathcal{O}$ for all $j\in\mathrm{Homeo}(P)$ with $d(j(x),x)<\varepsilon$ for all $x\in P$. We apply {prf:ref}`prop-homeomorphic-nearness` to $Y=D=E=P$ and the points $a_0=g_0(p)$ and $a_1=g_0(q)$, which belong to different composants. It gives $\delta>0$ with the following properties. If $d(g_0(p),y)<\delta$, there is $j$ as above with $j(g_0(p))=y$, so $y$ is the value of $j\circ g_0\in\mathcal{O}$ at $p$. Hence the image of $\mathcal{O}$ in (1) contains a neighbourhood of $g_0(p)$. If $(y,y')\in W$ with $d(g_0(p),y)<\delta$ and $d(g_0(q),y')<\delta$, there is $j$ as above with $j(g_0(p))=y$ and $j(g_0(q))=y'$. Hence the image of $\mathcal{O}$ in (2) contains a neighbourhood of $(g_0(p),g_0(q))$ in $W$. This proves (1) and (2).

(3) For every $a\in P$ there is by {prf:ref}`prop-homeomorphic-nearness` a number $\delta_a>0$ such that for every $x\in P$ with $d(a,x)<\delta_a$ there is $j\in\mathrm{Homeo}(P)$ with $j(a)=x$ and $d(j(z),z)<\frac\varepsilon2$ for all $z\in P$. Let $\delta$ be a Lebesgue number of the cover of $P$ by the balls with centre $a$ and radius $\delta_a$ ({prf:ref}`thm-lebesgue-number`). If $d(x,y)<\delta$, there is $a$ such that $x$ and $y$ belong to the same ball, and there are such homeomorphisms $j$ and $j'$ with $j(a)=x$ and $j'(a)=y$. Then $h=j'\circ j^{-1}$ maps $x$ to $y$, and for $z\in P$ and $w=j^{-1}(z)$ we have $d(h(z),z)\le d(j'(w),w)+d(w,j(w))<\varepsilon$.
:::

:::{prf:proposition} Approximation on closed sets
:label: prop-approximation-on-closed-sets

Let $P$ be a pseudo-arc with a metric $d$ that defines its topology, let $A\subseteq P$ be a closed set with $A\ne P$, let $w\colon A\to P$ be a continuous map, and let $\varepsilon>0$.

1. There is a homeomorphism $h\colon P\to P$ with $d(h(x),w(x))<\varepsilon$ for all $x\in A$.
2. If $a\in A$, then $h$ can be chosen with $h(a)=w(a)$.
3. If $a,a'\in A$ belong to different composants of $P$, and so do $w(a)$ and $w(a')$, then $h$ can be chosen with $h(a)=w(a)$ and $h(a')=w(a')$.
:::

:::{prf:proof}
Let $F$ be $\emptyset$ in (1), $\{0\}$ in (2), and $\{0,1\}$ in (3). We mark the pseudo-arc $P$ in two ways: $P_1$ is $P$ with the mark $a$ in (2) and the marks $a,a'$ in (3), and $P_2$ is $P$ with the mark $w(a)$ in (2) and the marks $w(a),w(a')$ in (3). Both are $F$-marked pseudo-arcs by {prf:ref}`thm-hereditarily-indecomposable-end-points`. Let $z\colon P_2\to I$ be a marked continuous surjective $\frac\varepsilon2$-map, and let $\theta>0$ be such that $|z(s)-z(t)|<\theta$ implies $d(s,t)<\frac\varepsilon2$ ({prf:ref}`prop-epsilon-maps`(1)).

The nonempty open set $P\setminus A$ contains a nondegenerate subcontinuum by {prf:ref}`cor-growing-subcontinua`, so it contains two different points $u_0$ and $u_1$. By Tietze's theorem ({prf:ref}`thm-tietze-extension`) there is a continuous map $f\colon P\to I$ with $f(x)=z(w(x))$ for $x\in A$, $f(u_0)=0$, and $f(u_1)=1$. It is surjective because $P$ is connected. By {prf:ref}`thm-hereditarily-indecomposable-surjections` there is a continuous surjective map $v\colon P\to P_2$ with $\|z\circ v-f\|<\theta$ that maps every point $x$ with $f(x)=i\in F$ to the mark of $P_2$ with the index $i$. In (2) we have $f(a)=z(w(a))=0$, so $v(a)=w(a)$. In (3) we have $v(a)=w(a)$ and $v(a')=w(a')$ for the same reason. So $v\colon P_1\to P_2$ is marked. For $x\in A$ we have $|z(v(x))-z(w(x))|<\theta$, so $d(v(x),w(x))<\frac\varepsilon2$.

By {prf:ref}`thm-pseudo-arc-surjections` there is a marked homeomorphism $h\colon P_1\to P_2$ with $\|h-v\|<\frac\varepsilon2$. It has the required properties.
:::

:::{prf:corollary} Approximate motion of two points
:label: cor-approximate-motion-of-two-points

Let $P$ be a pseudo-arc with a metric $d$ that defines its topology, let $a_1,b_1,a_2,b_2\in P$, and let $\varepsilon>0$. There is a homeomorphism $h\colon P\to P$ with $h(a_1)=a_2$ and $d(h(b_1),b_2)<\varepsilon$ if and only if $a_1\ne b_1$ or $d(a_2,b_2)<\varepsilon$.
:::

:::{prf:proof}
If $a_1=b_1$ and $h$ is as required, then $h(b_1)=a_2$, so $d(a_2,b_2)<\varepsilon$. Conversely, if $a_1=b_1$ and $d(a_2,b_2)<\varepsilon$, any homeomorphism $h$ with $h(a_1)=a_2$ will do ({prf:ref}`thm-pseudo-arc-homogeneous`(1)). If $a_1\ne b_1$, apply {prf:ref}`prop-approximation-on-closed-sets`(2) to $A=\{a_1,b_1\}$, $a=a_1$, and the map $w$ with $w(a_1)=a_2$ and $w(b_1)=b_2$.
:::

One cannot require $h(b_1)=b_2$ here, even if $a_1\ne b_1$ and $a_2\ne b_2$. A homeomorphism with $h(a_1)=a_2$ maps the composant of $a_1$ onto that of $a_2$. So if exactly one of the two pairs $a_1,b_1$ and $a_2,b_2$ lies in one composant, no homeomorphism maps the first pair to the second.

(sec-patterns-in-chains)=
## Patterns

:::{prf:definition} Pattern
:label: def-pattern-in-a-chain

A *pattern* is a map $\lambda\colon\{1,\dots,m\}\to\{1,\dots,n\}$, where $m,n\ge1$, with $|\lambda(j+1)-\lambda(j)|\le1$ for $1\le j<m$. Let $C=(C_1,\dots,C_n)$ and $D=(D_1,\dots,D_m)$ be chains in a topological space. The chain $D$ *follows* the pattern $\lambda$ in $C$ if $D_j\subseteq C_{\lambda(j)}$ for $1\le j\le m$.
:::

If every link of a chain $D$ is contained in a link of a chain $C$, then $D$ follows a pattern in $C$. For let $\lambda(j)$ be the index of a link of $C$ that contains $D_j$. Consecutive links of $D$ have a common point, so the links of $C$ with the indices $\lambda(j)$ and $\lambda(j+1)$ have one too. If $C$ is taut and the union of $D$ is the whole continuum, $\lambda$ is surjective, because every link of $C$ contains a point that belongs to no other link. The next lemma says that in hereditarily indecomposable continua all surjective patterns occur.

:::{prf:lemma} Realisation of patterns
:label: lem-pattern-realisation

Let $X$ be a nondegenerate hereditarily indecomposable continuum, and let $C=(C_1,\dots,C_n)$ be a chain in $X$ with union $X$ such that $n\ge2$, $C_1\not\subseteq C_2$, and $C_n\not\subseteq C_{n-1}$, for example a taut chain. Let $\lambda\colon\{1,\dots,m\}\to\{1,\dots,n\}$ be a surjective pattern. There is a taut chain $D=(D_1,\dots,D_m)$ in $X$ with $\overline{D_j}\subseteq C_{\lambda(j)}$ for all $j$ that has the following two properties.

1. If $\lambda(1)=1$, every subset of $C_1\setminus C_2$ is private to $D_1$. In particular, if $C$ is taut, every set that is private to $C_1$ is private to $D_1$.
2. If $\lambda(m)=n$, every subset of $C_n\setminus C_{n-1}$ is private to $D_m$. In particular, if $C$ is taut, every set that is private to $C_n$ is private to $D_m$.
:::

:::{prf:proof}
Since $\lambda$ is surjective and $n\ge2$, we have $m\ge2$. Let $g\colon X\to[1,n]$ be a map as in {prf:ref}`lem-chains-and-interval-maps`(2). Let $\widetilde\lambda\colon[1,m]\to[1,n]$ be the continuous map that is equal to $\lambda$ on $\{1,\dots,m\}$ and affine on $[j,j+1]$ for $1\le j<m$. It is surjective, and $|\widetilde\lambda(s)-\widetilde\lambda(t)|\le|s-t|$ for all $s,t\in[1,m]$.

We identify $[1,m]$ and $[1,n]$ with $I$ by increasing affine maps and apply {prf:ref}`thm-hereditarily-indecomposable-lifting`(1) to $g$ and $\widetilde\lambda$. Let $F$ contain $0$ if $\lambda(1)=1$, and $1$ if $\lambda(m)=n$, and no other elements. We obtain a continuous surjective map $h\colon X\to[1,m]$ with

$$
|\widetilde\lambda(h(x))-g(x)|<\tfrac13\qquad\text{for all }x\in X.
$$

If $\lambda(1)=1$, then $h(x)=1$ for all $x$ with $g(x)=1$, that is, for all $x\in C_1\setminus C_2$. If $\lambda(m)=n$, then $h(x)=m$ for all $x\in C_n\setminus C_{n-1}$. Let $D_j=h^{-1}((j-\frac23,j+\frac23))$. By {prf:ref}`lem-chains-and-interval-maps`(1) these sets form a taut chain, $h^{-1}(\{1\})$ is private to $D_1$, and $h^{-1}(\{m\})$ is private to $D_m$. This gives (1) and (2), because a set that is private to $C_1$ is contained in $C_1\setminus C_2$ if $C$ is taut, and similarly for $C_n$.

Let $x\in\overline{D_j}$. Then $|h(x)-j|\le\frac23$, so $|\widetilde\lambda(h(x))-\lambda(j)|\le\frac23$ and $|g(x)-\lambda(j)|<1$. Hence $x\in C_{\lambda(j)}$.
:::

(sec-crooked-sequences-of-chains)=
## Crooked sequences of chains

The pseudo-arc can be described as the intersection of the unions of a sequence of chains, each of which runs through the chain before it in a crooked way. There are two versions of this condition. The first one considers the links of the finer chain that are contained in given links of the coarser chain, and the second one those that meet them. The second condition is stronger.

:::{prf:definition} Crooked chains
:label: def-crooked-chain

Let $D=(D_1,\dots,D_r)$ and $E=(E_1,\dots,E_s)$ be chains in a topological space.

1. $D$ *refines* $E$ if every link of $D$ is contained in a link of $E$.
2. $E$ is a *consolidation* of $D$ if $D$ refines $E$ and every link of $E$ is a union of links of $D$.
3. $D$ is *crooked* in $E$ if $D$ refines $E$ and the following holds for all $i,j\in\{1,\dots,r\}$ with $i<j$ and all $h,k\in\{1,\dots,s\}$ with $|h-k|>2$. If $D_i\subseteq E_h$ and $D_j\subseteq E_k$, there are $p$ and $q$ with $i<p<q<j$ such that $D_p$ is contained in $E_{k-1}$ or $E_{k+1}$ and $D_q$ is contained in $E_{h-1}$ or $E_{h+1}$. Here only links that exist are considered.
4. $D$ is *strongly crooked* in $E$ if $D$ refines $E$ and the following holds for all $i<j$ and all $h,k$ with $|h-k|>2$. If $D_i\cap E_h\ne\emptyset$ and $D_j\cap E_k\ne\emptyset$, there are $p$ and $q$ with $i<p<q<j$ such that $D_p\subseteq E_{k'}$ and $D_q\subseteq E_{h'}$, where $h'=h+1$ and $k'=k-1$ if $h<k$, and $h'=h-1$ and $k'=k+1$ if $h>k$.
:::

So on its way from $E_h$ to $E_k$ the chain $D$ first comes to a neighbour of $E_k$, then goes back to a neighbour of $E_h$, and then goes to $E_k$. Strongly crooked chains are crooked. Both conditions remain true if the order of the links of $D$ or of $E$ is reversed.

:::{prf:proposition} Crookedness in consolidations
:label: prop-crookedness-under-consolidation

Let $D$, $E$, and $F$ be chains in a topological space such that $D$ is crooked in $E$ and $F$ is a consolidation of $E$. Then $D$ is crooked in $F$. More precisely let $i<j$ and $|h-k|>2$ with $D_i\subseteq F_h$ and $D_j\subseteq F_k$. There are $p$ and $q$ with $i<p<q<j$ such that $D_p\subseteq F_{k'}$ and $D_q\subseteq F_{h'}$, where $h'=h+1$ and $k'=k-1$ if $h<k$, and $h'=h-1$ and $k'=k+1$ if $h>k$.
:::

With $F=E$ the second claim says that the links $E_{k\pm1}$ and $E_{h\pm1}$ in the definition of crookedness can always be chosen between $E_h$ and $E_k$.

:::{prf:proof}
Clearly $D$ refines $F$. We prove the second claim. We may reverse the order of the links of $F$, so let $h<k$, and hence $k\ge h+3$.

*Links of $E$ that are contained in $F_h$ and in $F_k$.* No link of $E$ meets both $F_h$ and $F_k$. For it is contained in a link of $F$, whose index would differ from $h$ and from $k$ by at most $1$. If $|x-y|\le2$, there is a link of $E$ that meets $E_x$ and $E_y$. So

$$
|x-y|\ge3\qquad\text{if }E_x\subseteq F_h\text{ and }E_y\subseteq F_k.
$$ (eq-crooked-distance)

*The choice of $\sigma$ and $\tau$.* For $i\le l\le j$ choose an index $x_l$ with $D_l\subseteq E_{x_l}$. Since $D_l\cap D_{l+1}\ne\emptyset$, we have $|x_l-x_{l+1}|\le1$ for all such choices. The link with the index $x_i$ meets $F_h$, and the one with the index $x_j$ meets $F_k$, so $x_i\ne x_j$. We may reverse the order of the links of $E$, so let $x_i<x_j$.

Since $F_h$ is a union of links of $E$, every point of $D_i$ belongs to a link of $E$ that is contained in $F_h$. This link meets $E_{x_i}$, so its index is $x_i-1$, $x_i$, or $x_i+1$. If $E_{x_i}\subseteq F_h$, let $\sigma=x_i$. Otherwise, if $E_{x_i+1}$ exists and is contained in $F_h$, let $\sigma=x_i+1$. In the remaining case all points of $D_i$ belong to $E_{x_i-1}\subseteq F_h$. Then we replace $x_i$ by $x_i-1$, and let $\sigma$ be the new number $x_i$. In the same way we find $\tau\in\{x_j-1,x_j\}$ with $E_\tau\subseteq F_k$, where $x_j$ may have been replaced by $x_j+1$. Now

$$
x_i\le\sigma\le x_i+1,\quad x_j-1\le\tau\le x_j,\quad x_i<x_j,\quad E_\sigma\subseteq F_h,\quad E_\tau\subseteq F_k.
$$

By {eq}`eq-crooked-distance` we have $|\sigma-\tau|\ge3$. If $\tau<\sigma$, then $x_j-1\le\tau\le\sigma-3\le x_i-2$, which is impossible. So $\sigma<\tau$.

*The choice of $u$ and $v$.* For $\sigma\le e\le\tau$ choose an index $w_e$ with $E_e\subseteq F_{w_e}$ such that $w_\sigma=h$ and $w_\tau=k$. Then $|w_e-w_{e+1}|\le1$. Let $v$ be the least $e$ with $w_e=k$, and let $u$ be the greatest $e<v$ with $w_e=h$. For $u<e<v$ the number $w_e$ is neither $h$ nor $k$, and since consecutive numbers differ by at most $1$ and $w_v=k$, we have $h<w_e<k$. So

$$
w_{u+1}=h+1,\qquad w_{v-1}=k-1,\qquad v-u\ge k-h\ge3,
$$

and $x_i\le\sigma\le u<v\le\tau\le x_j$.

*The choice of $p$ and $q$.* The numbers $x_i,\dots,x_j$ begin with a number that is at most $u$ and end with a number that is at least $v$, and consecutive ones differ by at most $1$. Let $j'$ be the least index with $x_{j'}=v$. There is $i'<j'$ with $x_{i'}=u$. So $D_{i'}\subseteq E_u$ and $D_{j'}\subseteq E_v$ with $v-u>2$. Since $D$ is crooked in $E$, there are $p'$ and $q'$ with $i'<p'<q'<j'$ such that $D_{p'}$ is contained in $E_{v-1}$ or $E_{v+1}$ and $D_{q'}$ is contained in $E_{u-1}$ or $E_{u+1}$. We replace $x_{p'}$ and $x_{q'}$ by the indices of these links. Consecutive numbers $x_l$ still differ by at most $1$. We have $x_{i'}=u<v-1\le x_{p'}$, so there is $p$ with $i'<p\le p'$ and $x_p=v-1$. Since $x_{q'}\le u+1<v-1\le x_{p'}$, there is $q$ with $p'\le q\le q'$ and $x_q=u+1$. As $u+1\ne v-1$, we have $p<q$. Finally

$$
D_p\subseteq E_{v-1}\subseteq F_{k-1}\qquad\text{and}\qquad D_q\subseteq E_{u+1}\subseteq F_{h+1},
$$

and $i\le i'<p<q<j'\le j$.
:::

:::{prf:proposition} Crookedness of refinements
:label: prop-crookedness-under-refinement

Let $D$, $E$, and $F$ be chains in a topological space such that $D$ refines $E$ and $E$ is strongly crooked in $F$. Then $D$ is strongly crooked in $F$.
:::

:::{prf:proof}
Clearly $D$ refines $F$. Let $i<j$ and $|h-k|>2$ with $D_i\cap F_h\ne\emptyset$ and $D_j\cap F_k\ne\emptyset$. For $i\le l\le j$ choose $x_l$ with $D_l\subseteq E_{x_l}$. Consecutive numbers $x_l$ differ by at most $1$. The link with the index $x_i$ meets $F_h$, and the one with the index $x_j$ meets $F_k$. If $x_i=x_j$, then the link of $F$ that contains $E_{x_i}$ would meet $F_h$ and $F_k$, which is impossible as $|h-k|>2$. We may reverse the order of the links of $E$, so let $x_i<x_j$. As $E$ is strongly crooked in $F$, there are $y$ and $y'$ with $x_i<y<y'<x_j$ such that $E_y\subseteq F_{k'}$ and $E_{y'}\subseteq F_{h'}$, where $h'$ and $k'$ are as in {prf:ref}`def-crooked-chain`. Let $q$ be the least index with $x_q=y'$. There is $p$ with $i<p<q$ and $x_p=y$. Then $q<j$, and $D_p\subseteq F_{k'}$ and $D_q\subseteq F_{h'}$.
:::

:::{prf:example} Crookedness is not inherited by refinements
:label: ex-crookedness-lost-under-refinement

In {prf:ref}`prop-crookedness-under-refinement` one cannot replace “strongly crooked” by “crooked”. Let $F_k=(k-\frac35,k+\frac35)\subseteq\mathbb{R}$ for $1\le k\le4$. Then $F=(F_1,F_2,F_3,F_4)$ is a chain in $\mathbb{R}$, and so are

$$
E=(F_2,F_3)\qquad\text{and}\qquad D=(F_1\cap F_2,\,F_2,\,F_3,\,F_3\cap F_4).
$$

The chain $D$ refines $E$, and $E$ refines $F$. The chain $E$ is crooked in $F$ for a trivial reason: its links are contained only in $F_2$ and in $F_3$, so there are no indices $h$ and $k$ with $|h-k|>2$ to consider. But $D$ is not crooked in $F$. Its first link is contained in $F_1$ and its last link in $F_4$. So crookedness would require $p<q$ in $\{2,3\}$ such that the link with the index $p$ is contained in $F_3$, the only neighbour of $F_4$. But $p=2$, and $F_2\not\subseteq F_3$. If we replace every set $U$ by $U\times(0,1)$, we obtain such chains in the plane.

The chain $E$ is not strongly crooked in $F$, since its first link meets $F_1$ and its second link meets $F_4$.
:::

:::{prf:definition} Crooked sequence of chains
:label: def-crooked-sequence-of-chains

Let $S$ be a metric space and let $a,b\in S$ be different points. A *crooked sequence of chains from $a$ to $b$* is a sequence $(D^{(n)})_{n\ge1}$ of chains in $S$ with the following properties for all $n\ge1$: the point $a$ belongs to the first link and $b$ to the last link of $D^{(n)}$, the closure of every link of $D^{(n+1)}$ is compact and contained in a link of $D^{(n)}$, and $D^{(n+1)}$ is crooked in $D^{(n)}$. Moreover the mesh of $D^{(n)}$ tends to $0$ for $n\to\infty$.
:::

:::{prf:proposition} Intersections of crooked sequences of chains
:label: prop-crooked-chains-intersection

Let $(D^{(n)})_{n\ge1}$ be a crooked sequence of chains from $a$ to $b$ in a metric space $S$, let $U_n$ be the union of the links of $D^{(n)}$, and let $P=\bigcap_{n\ge1}U_n$.

1. The set $P$ is a pseudo-arc, and $a$ and $b$ belong to different composants of $P$.
2. For every $n$ the intersections of $P$ with the links of $D^{(n)}$ are not empty, and in the order of these links they form a chain with union $P$.
:::

:::{prf:proof}
For $n\ge2$ the closure $K_n$ of $U_n$ is compact, and $K_{n+1}\subseteq U_n\subseteq K_n$. So $P=\bigcap_{n\ge2}K_n$ is a compact set. It contains $a$ and $b$, and every neighbourhood of $P$ contains $K_n$ for all large $n$ ({prf:ref}`prop-compact-intersections`(1)).

*$P$ is connected.* Otherwise $P$ is the union of two disjoint nonempty compact sets $M$ and $N$. By {prf:ref}`thm-compact-thickenings`(1) there is $\delta>0$ such that no point has a distance less than $\delta$ from both $M$ and $N$. Let $n$ be so large that the mesh of $D^{(n)}$ is less than $\frac\delta2$ and every point of $K_n$ has distance less than $\frac\delta2$ from $M$ or from $N$. Then all points of a link of $D^{(n)}$ have distance less than $\delta$ from $M$, or all have distance less than $\delta$ from $N$, and only one of the two cases occurs. Consecutive links have a common point, so the same case occurs for all links. This is a contradiction, because $M$ and $N$ are contained in the union of the links.

*$P$ is chainable, and (2) holds.* The intersections of $P$ with the links of $D^{(n)}$ are open in $P$, they cover $P$, and they are disjoint for links that are not consecutive. By {prf:ref}`lem-chain-from-cover` the nonempty ones have consecutive indices and form a chain. The first and the last one are not empty, because they contain $a$ and $b$. This proves (2). Since the mesh of these chains tends to $0$, every open cover of $P$ has such a chain each of whose links is contained in an element of the cover ({prf:ref}`thm-lebesgue-number`). So $P$ is a nondegenerate chainable continuum.

*$P$ is hereditarily indecomposable.* Suppose that $K$ and $L$ are subcontinua of $P$ with a common point, and that there are $x\in K\setminus L$ and $y\in L\setminus K$. Let $\varepsilon>0$ be less than $d(x,L)$ and $d(y,K)$, and choose $n$ such that the mesh $\mu$ of $E=D^{(n)}$ is less than $\frac\varepsilon3$. Let $D=D^{(n+1)}$, and choose links with $x\in D_i\subseteq E_h$ and $y\in D_j\subseteq E_k$. If $|h-k|\le2$, there is a link of $E$ that meets $E_h$ and $E_k$, and $d(x,y)\le3\mu<\varepsilon$, which is false. So $|h-k|>2$, and in particular $i\ne j$. We may exchange $K$ and $L$, so let $i<j$. As $D$ is crooked in $E$, there are $p$ and $q$ with $i<p<q<j$ such that $D_p$ is contained in a link of $E$ that meets $E_k$, and $D_q$ in one that meets $E_h$. So all points of $D_p$ have distance at most $2\mu<\varepsilon$ from $y$, and $D_p\cap K=\emptyset$. Similarly $D_q\cap L=\emptyset$.

The set $K$ is therefore contained in the union of the two disjoint open sets $\bigcup_{l<p}D_l$ and $\bigcup_{l>p}D_l$. It is connected and contains the point $x\in D_i$ with $i<p$, so $K\subseteq\bigcup_{l<p}D_l$ ({prf:ref}`prop-connected-subsets`(2)). In the same way $L\subseteq\bigcup_{l>q}D_l$. Since $p<q$, these two unions are disjoint, which contradicts $K\cap L\ne\emptyset$. So $P$ is hereditarily indecomposable by {prf:ref}`prop-hereditarily-indecomposable`(1), and it is a pseudo-arc. By {prf:ref}`lem-ends-of-fine-chains`, applied to the chains in (2), the points $a$ and $b$ belong to different composants.
:::

If $a=b$ were allowed in {prf:ref}`def-crooked-sequence-of-chains`, chains with a single link would be possible for all $n$, and $P$ would be a point.

:::{prf:proposition} Patterns between the ends
:label: prop-endpoint-patterns

Let $(D^{(n)})_{n\ge1}$ be a crooked sequence of chains from $a$ to $b$ in a metric space $S$, let $s$ be the number of links of $D^{(1)}$, and let $\lambda\colon\{1,\dots,r\}\to\{1,\dots,s\}$ be a pattern with $\lambda(1)=1$ and $\lambda(r)=s$. There is $J\ge1$ such that for every $j\ge J$ the chain $D^{(j)}$ has a consolidation $E=(E_1,\dots,E_r)$ that follows the pattern $\lambda$ in $D^{(1)}$, such that $a$ belongs to $E_1$ and to no other link of $E$, and $b$ belongs to $E_r$ and to no other link of $E$.
:::

:::{prf:proof}
Let $U_n$ be the union of the links of $D^{(n)}$ and $P=\bigcap_{n\ge1}U_n$. By {prf:ref}`prop-crooked-chains-intersection` the set $P$ is a pseudo-arc, and $a$ and $b$ belong to different composants of $P$. If $r=1$, then $s=1$, and for every $j$ the chain with the single link $U_j\subseteq U_1=D^{(1)}_1$ has the required properties. So let $r\ge2$.

*A chain in $P$.* We show that there is a taut chain $(V_1,\dots,V_r)$ in $P$ with $\overline{V_l}\subseteq D^{(1)}_{\lambda(l)}$ for all $l$ such that $\{a\}$ is private to $V_1$ and $\{b\}$ is private to $V_r$. First let $s\ge2$. For $1\le i\le s$ let $C_i$ be the set $P\cap D^{(1)}_i$ without the point $a$ if $i\ge2$, and without the point $b$ if $i\le s-1$. Nonempty open subsets of $P$ are infinite by {prf:ref}`cor-growing-subcontinua`. So it follows from {prf:ref}`prop-crooked-chains-intersection`(2) that $(C_1,\dots,C_s)$ is a chain in $P$. Its union is $P$, because $a\in C_1$ and $b\in C_s$. Moreover $a\in C_1\setminus C_2$ and $b\in C_s\setminus C_{s-1}$. The pattern $\lambda$ is surjective because it begins with $1$ and ends with $s$. So {prf:ref}`lem-pattern-realisation` gives the chain $(V_1,\dots,V_r)$. Now let $s=1$. By {prf:ref}`thm-hereditarily-indecomposable-end-points`(2) there is a continuous surjective map $h\colon P\to[1,r]$ with $h(a)=1$ and $h(b)=r$, and {prf:ref}`lem-chains-and-interval-maps`(1) gives a taut chain as required, because $P\subseteq U_1=D^{(1)}_1$.

*Open sets in $S$.* The closures $\overline{V_l}$ are compact, and they are disjoint for two indices whose difference is at least $2$. By {prf:ref}`thm-compact-thickenings` there is $\delta>0$ such that the sets

$$
W_l=\{x\in S:d(x,V_l)<\delta\}\qquad(1\le l\le r)
$$

satisfy $W_l\subseteq D^{(1)}_{\lambda(l)}$ for all $l$, $W_l\cap W_m=\emptyset$ for $|l-m|\ge2$, $a\notin W_l$ for $l\ge2$, and $b\notin W_l$ for $l\le r-1$. The union of these open sets contains $P$. So by {prf:ref}`prop-compact-intersections`(1) there is $n_0\ge2$ such that the compact closure $K$ of $U_{n_0}$ is contained in $W_1\cup\dots\cup W_r$. Let $\eta$ be a Lebesgue number of this cover of $K$ ({prf:ref}`thm-lebesgue-number`), and choose $J\ge n_0$ such that the mesh of $D^{(j)}$ is less than $\eta$ for all $j\ge J$.

*The consolidation.* Let $j\ge J$, and let $D^{(j)}$ have $t$ links. They are contained in $K$, so for $1\le i\le t$ there is $\kappa(i)\in\{1,\dots,r\}$ with $D^{(j)}_i\subseteq W_{\kappa(i)}$. As $a$ belongs to the first link and only to $W_1$, we have $\kappa(1)=1$, and similarly $\kappa(t)=r$. Consecutive links have a common point, so $|\kappa(i)-\kappa(i+1)|\le1$. Let $E_l$ be the union of the links $D^{(j)}_i$ with $\kappa(i)=l$. Then $E_l\subseteq W_l\subseteq D^{(1)}_{\lambda(l)}$. So $E_l\cap E_m=\emptyset$ for $|l-m|\ge2$, $a$ belongs only to $E_1$, and $b$ only to $E_r$. Since $\kappa$ begins with $1$, ends with $r$, and has steps of length at most $1$, no $E_l$ is empty, and for $l<r$ there is $i$ with $\kappa(i)=l$ and $\kappa(i+1)=l+1$, so that $E_l\cap E_{l+1}\ne\emptyset$. So $E=(E_1,\dots,E_r)$ is a chain. It is a consolidation of $D^{(j)}$ and follows the pattern $\lambda$ in $D^{(1)}$.
:::

If $(D^{(n)})_{n\ge1}$ is a crooked sequence of chains from $a$ to $b$, so is $(D^{(n+i)})_{n\ge1}$ for every $i$. So the proposition gives patterns in every chain $D^{(i)}$ of the sequence.

(sec-functions-on-nested-chains)=
## Functions on nested chains

To compare a continuous function on the union of a chain with a pattern, one needs links on which the function changes only a little. Small links have this property if they lie in a fixed compact subset of the domain.

:::{prf:proposition} Patterns of continuous functions
:label: prop-compact-pattern-lemma

Let $S$ be a metric space, let $a,b\in S$, and let $(D^{(n)})_{n\ge1}$ be a sequence of chains in $S$ whose mesh tends to $0$ such that $D^{(n+1)}$ refines $D^{(n)}$, $a$ belongs to the first link of $D^{(n)}$, and $b$ belongs to its last link, for all $n$. Let $U_n$ be the union of the links of $D^{(n)}$, and suppose that for some $p$ the closure of $U_p$ is compact and contained in $U_1$. Let $g\colon U_1\to I$ be a continuous function and $m\ge1$ an integer with

$$
g(a)=0\qquad\text{and}\qquad g(b)>1-\frac1m.
$$

For every sufficiently large $q$ there is a pattern $\lambda\colon\{1,\dots,t\}\to\{1,\dots,m\}$, where $t$ is the number of links of $D^{(q)}$, with $\lambda(1)=1$, $\lambda(t)=m$, and

$$
g\bigl(D^{(q)}_i\bigr)\subseteq\Bigl(\frac{\lambda(i)-2}m,\frac{\lambda(i)}m\Bigr]\qquad\text{for }1\le i\le t.
$$
:::

:::{prf:proof}
For $1\le k<m$ let $J_k=\{u\in I:\frac{k-2}m<u<\frac km\}$, and let $J_m=\{u\in I:u>\frac{m-2}m\}$. These sets are open in $I$, and they cover $I$. So the sets $g^{-1}(J_k)$ are open in $U_1$, hence in $S$, and they cover the compact closure $K$ of $U_p$. Let $\eta$ be a Lebesgue number of this cover of $K$ ({prf:ref}`thm-lebesgue-number`), and let $q\ge p$ be so large that the mesh of $D^{(q)}$ is less than $\eta$. The links of $D^{(q)}$ are contained in $U_p\subseteq K$. So for every $i$ there is $\lambda(i)\in\{1,\dots,m\}$ with $g(D^{(q)}_i)\subseteq J_{\lambda(i)}$, and this gives the last claim.

The first link contains $a$, and $g(a)=0$ belongs to $J_k$ only for $k=1$. The last link contains $b$, and $g(b)>\frac{m-1}m$ belongs to $J_k$ only for $k=m$. So $\lambda(1)=1$ and $\lambda(t)=m$. If $k+2\le l$, then $J_k$ and $J_l$ are disjoint, because $\frac km\le\frac{l-2}m$. Consecutive links of $D^{(q)}$ have a common point, so consecutive values of $\lambda$ differ by at most $1$.
:::

In a crooked sequence of chains the closure of $U_2$ is compact and contained in $U_1$, so the condition on $U_p$ holds. The next example shows that it cannot be left out.

:::{prf:example} Oscillation on nested chains
:label: ex-oscillation-on-nested-chains

There are points $a,b\in\mathbb{R}^2$, chains $D^{(n)}$ in $\mathbb{R}^2$ for $n\ge1$ that satisfy all hypotheses of {prf:ref}`prop-compact-pattern-lemma` except the one on $U_p$, and a continuous function $g\colon U_1\to I$ with $g(a)=0$ and $g(b)=1$ such that every chain $D^{(n)}$ has a link $L$ with $g(L)=I$. So the conclusion of the proposition is false for every $m\ge3$ and every $q$.

Let $a=(-1,1)$ and $b=(1,1)$. For $n\ge1$ let $h_n=4^{1-n}$, and for the integers $k$ with $|k|\le4^{n-1}$ let

$$
U_{n,k}=\Bigl\{(x,y)\in\mathbb{R}^2:|x-kh_n|<\frac{3h_n}4,\ y>0,\ \bigl|y-|x|\bigr|<\frac{h_n}8\Bigr\}.
$$

These sets are open. For every $x$ there is $y>0$ with $|y-|x||<\frac{h_n}8$. So two of these sets with the same $n$ meet if and only if the intervals of the coordinates $x$ meet, and this is the case if and only if the numbers $k$ differ by at most $1$. Hence the sets $U_{n,k}$, in the order of $k$, form a chain $D^{(n)}$. Its first link contains $a$, and its last link contains $b$. In $U_{n,k}$ the coordinate $x$ varies by at most $\frac32h_n$, and $y$ by at most $\frac32h_n+\frac14h_n$. So the mesh of $D^{(n)}$ is at most $3h_n$. The chain $D^{(n+1)}$ refines $D^{(n)}$: for $|k|\le4^n$ there is $l$ with $|l|\le4^{n-1}$ and $|kh_{n+1}-lh_n|\le\frac{h_n}2$, and $\frac{h_n}2+\frac{3h_{n+1}}4=\frac{11h_n}{16}<\frac{3h_n}4$, so $U_{n+1,k}\subseteq U_{n,l}$.

On $U_1$, where $y>0$, let

$$
g(x,y)=(1-\alpha(x))\,t(x)+\alpha(x)\,\frac{1+\sin(1/y)}2,
$$

where $\alpha(x)=\max\{0,1-2|x|\}$ and $t(x)=\min\{1,\max\{0,\frac{x+1}2\}\}$. This is a continuous function with values in $I$. As $\alpha(-1)=\alpha(1)=0$, we have $g(a)=t(-1)=0$ and $g(b)=t(1)=1$. The link $U_{n,0}$ contains all points $(0,y)$ with $0<y<\frac{h_n}8$, and $g(0,y)=\frac12(1+\sin(1/y))$ takes all values in $I$ on this set. For $m\ge3$ no interval of length $\frac2m$ contains $I$.

The closure of every $U_n$ contains the point $(0,0)$, which does not belong to $U_1$.
:::

(sec-chains-with-disjoint-links)=
## Chains with disjoint links

Chains can also be formed from open sets that are disjoint, such that the closures of consecutive sets meet. We give these chains their own name, and we also use another word for their consolidations.

:::{prf:definition} Chain with disjoint links
:label: def-chain-with-disjoint-links

A *chain with disjoint links* in a topological space is a finite sequence $C=(c_1,\dots,c_n)$ of nonempty pairwise disjoint open sets, its *links*, such that $\overline{c_i}\cap\overline{c_j}\ne\emptyset$ if and only if $|i-j|\le1$. Let $C=(c_1,\dots,c_n)$ and $D$ be chains with disjoint links in the same space.

1. $D$ is a *coarsening* of $C$ if every link of $D$ is the interior of the union of the closures of some links of $C$, and the union of the links of $C$ is contained in the union of the links of $D$.
2. $D$ is a *quasi-refinement* of $C$ if $n\ge2$ and every link of $D$ is contained in the interior of the closure of $c_i\cup c_{i+1}$ for some $i$ with $1\le i<n$.
:::

:::{prf:proposition} Coarsenings and quasi-refinements
:label: prop-coarsenings-and-quasi-refinements

The following two assertions hold for chains with disjoint links.

1. Let $C$ and $C'$ be chains with disjoint links in a topological space such that some link of $C$ contains at least three links of $C'$. No coarsening of $C$ is a quasi-refinement of $C'$.
2. Let $C_1,C_2,\dots$ be chains with disjoint links in a topological space such that for every $j\ge1$ the first link of $C_j$ contains the first link of $C_{j+1}$ and at least three links of $C_{j+1}$. If $k>j$, no coarsening of $C_j$ is a quasi-refinement of $C_k$.
:::

:::{prf:proof}
(1) Let $c$ be a link of $C$ that contains three different links $e_1,e_2,e_3$ of $C'$, and let $D$ be a coarsening of $C$. As $c$ is not empty and contained in the union of the links of $D$, it meets a link $d$ of $D$. This link is the interior of the union of the closures of some links of $C$. So the open set $c$ meets one of these closures, hence one of these links, and as the links of $C$ are disjoint, $c$ itself is one of them. So $c$ is an open set that is contained in the union of these closures, and $c\subseteq d$.

Suppose that $D$ is a quasi-refinement of $C'$. Then $d$ is contained in the closure of $f\cup f'$ for two links $f$ and $f'$ of $C'$. One of the sets $e_1,e_2,e_3$ is different from $f$ and $f'$. It is a nonempty open set that is disjoint from $f\cup f'$, so it is disjoint from the closure of $f\cup f'$. But it is contained in $c\subseteq d$, which is a contradiction.

(2) The first link of $C_j$ contains the first link of $C_{k-1}$, which contains at least three links of $C_k$. So the claim follows from (1).
:::

So a coarsening of a chain can be a quasi-refinement only of chains that are not much finer. The next theorem does not use such chains.

:::{prf:theorem} Moving a point to an end
:label: thm-moving-a-point-to-an-end

Let $P$ be a pseudo-arc, let $p,q\in P$ belong to different composants, and let $r\in P$. At least one of the points $p$ and $q$ does not belong to the composant of $r$. Let $s\in\{p,q\}$ be such a point, and let $t$ be the other one. There is a homeomorphism $h\colon P\to P$ with $h(s)=s$ and $h(r)=t$.
:::

:::{prf:proof}
Different composants of $P$ are disjoint ({prf:ref}`thm-composants`(2)). So the composant of $r$ contains at most one of the points $p$ and $q$. The points $r$ and $s$ belong to different composants, and so do $t$ and $s$. By {prf:ref}`thm-pseudo-arc-homogeneous`(2) there is a homeomorphism $h$ with $h(r)=t$ and $h(s)=s$.
:::

The condition on $p$ and $q$ holds for the ends of fine chains with disjoint links. Let $C_1,C_2,\dots$ be chains with disjoint links in a pseudo-arc $P$ with a metric, such that the union of the links of every $C_j$ is dense in $P$ and the largest diameter of a link of $C_j$ tends to $0$ for $j\to\infty$. If $p$ belongs to the closures of all first links and $q$ to the closures of all last links, then $p$ and $q$ belong to different composants. This follows from {prf:ref}`lem-ends-of-fine-chains`, applied to the closures of the links.

% history

Moise and Bing described the pseudo-arc by sequences of chains. In 1948 Moise defined it as the intersection of the closures of the unions of a sequence of chains with disjoint links, where every chain is very crooked with respect to the one before it, and every maximal part of a chain that lies in one link of the chain before it has five links (Definitions 1, 6, and 7, pp. 581–583 of {cite}`Moise1948`). In the same year Bing used chains whose consecutive links overlap, and proved with them that the pseudo-arc is homogeneous. This work contains strongly crooked chains, consolidations, and patterns, the inheritance of crookedness by refinements and consolidations (pp. 729–731 and Theorems 1 and 2 of {cite}`Bing1948`), the realisation of patterns between the ends (Theorem 6, p. 736 of {cite}`Bing1948`), and the construction of homeomorphisms from two sequences of chains that follow the same patterns (Theorems 11 and 12, pp. 738–740 of {cite}`Bing1948`). The proof of the theorem on patterns gave some readers difficulties, and Lehner published a more detailed version in 1961 at Bing's request (p. 370 of {cite}`Lehner1961`). In 1951 Bing proved that homeomorphisms between pseudo-arcs can have prescribed values at two points of different composants (Theorem 1, pp. 44–45 of {cite}`Bing1951Hereditarily`). In this work crookedness is defined with links that are contained in given links, and not with links that meet them (p. 43 of {cite}`Bing1951Hereditarily`). In the same year Bing proved that a nondegenerate compact continuum is a pseudo-arc if and only if each of its points lies in the first link, and in no other link, of arbitrarily fine chains that cover it, and that two such points between which a chainable continuum is irreducible can be put into the first and the last link at the same time (Theorems 14 and 16, pp. 661–662 of {cite}`Bing1951Snake`).

Moise published a second proof of the homogeneity in 1949, with chains whose links overlap, an idea that Bing had mentioned in a conversation (p. 57 of {cite}`Moise1949`). Bing and Jones wrote that it uses essentially the same methods as Bing's proof (p. 171 of {cite}`BingJones1959`). The lemma of this note gives consolidations of a later chain that are quasi-refinements of an earlier one: if $C$ and $D$ are chains between the same two points, $D$ is very crooked with respect to $C$, and $d$ is a link of $D$, then some consolidation of $D$ is a quasi-refinement of $C$, one of its end links contains $d$, and the other one is an end link of $D$ (p. 57 of {cite}`Moise1949`). The proof then uses a sequence of chains, and one condition on them cannot be satisfied as it is printed. It requires a consolidation of a defining chain that is a quasi-refinement of a later defining chain (p. 58 of {cite}`Moise1949`), and {prf:ref}`prop-coarsenings-and-quasi-refinements` excludes this. This was shown in a preprint of Lupini posted on Zenodo {cite:p}`LupiniQuasi2026`, which has not been refereed. The preprint does not examine the proof with another choice of the indices. It proves the final statement of the note, {prf:ref}`thm-moving-a-point-to-an-end`, from theorems of Bing. The note also says that there is obviously a homeomorphism of order two that interchanges the two ends (p. 58 of {cite}`Moise1949`); involutions of the pseudo-arc are treated on Page [](#sec-periodic-homeomorphisms-of-chainable-continua).

Bing and Jones proved in 1959 that, under a condition on the points that lie in the closure of only one link, a map between chains that cover two pseudo-arcs comes from a homeomorphism that maps the part of the first pseudo-arc in each link into the image of this link (Theorem 9, p. 179 of {cite}`BingJones1959`). Lewis proved in 1984 that pseudo-arcs in a metric space that are close to each other in the Hausdorff metric are also close by a homeomorphism (Theorem 1, pp. 330–331 of {cite}`Lewis1984Observations`). In 1979 Lewis had characterised the cases in which there is a chain that follows a given pattern and has a given point in a given link (Theorem 5, p. 368 of {cite}`Lewis1979`). Oversteegen and Tymchatyn proved in 1986 that in a hereditarily indecomposable continuum every surjective pattern in a taut chain is followed by another chain that covers the continuum (Theorem 3, pp. 409–411 of {cite}`OversteegenTymchatyn1986`). Illanes gives proofs of the results on end points and patterns in a textbook of 2025 (Theorems 17.7 and 17.11 of {cite}`Illanes2025`). That transitive actions of Polish groups on compact metrizable spaces have open evaluation maps follows from a theorem of Effros of 1965 (Lemma 2.5, p. 40 of {cite}`Effros1965`). {prf:ref}`lem-fine-pointed-interval-maps` was used by Bellamy and Kennedy in 1986 in their work on products of pseudo-arcs (Lemma 6, p. 199 of {cite}`BellamyKennedy1986`). The proofs on this page replace the constructions with chains by approximation theorems for maps, as in the work of Irwin and Solecki {cite:p}`IrwinSolecki2006`.

Around 2005 Kawamura and Rambla showed independently that the space of complex-valued continuous functions that vanish at infinity on the pseudo-arc without a point is a counterexample to a conjecture of Wood in the theory of Banach spaces (pp. 1733–1734 of {cite}`BoronskiSmith2018`). Both proved a form of {prf:ref}`prop-marked-interval-approximation`(2) (p. 4 of {cite}`Kawamura2005`; Theorem 3.4 of {cite}`Rambla2006`). Rambla quotes the results of Bing on crooked chains for the weaker definition (pp. 662–663 of {cite}`Rambla2006`). A second preprint of Lupini posted on Zenodo {cite:p}`LupiniCrooked2026`, which has not been refereed either, examines what remains true. Crookedness is then still inherited by consolidations, and patterns between the ends can still be realised ({prf:ref}`prop-crookedness-under-consolidation` and {prf:ref}`prop-endpoint-patterns`), but refinements of crooked chains need not be crooked ({prf:ref}`ex-crookedness-lost-under-refinement`). The preprint also shows that Rambla's statement on the motion of two points can fail if the first two points are equal ({prf:ref}`cor-approximate-motion-of-two-points`). Rambla applies it only to different points. The preprint gives a proof of Rambla's theorem along these lines (Theorem 7.1 of {cite}`LupiniCrooked2026`). Rambla compares functions with patterns by a lemma on continuous functions on the closure of the union of the first chain (Lemma 3.3, p. 664 of {cite}`Rambla2006`). {prf:ref}`prop-compact-pattern-lemma` is a variant of this lemma from the preprint (Proposition 6.1 of {cite}`LupiniCrooked2026`): the function has to be continuous only on the union itself, but the closure of the union of one of the chains has to be compact and contained in it.

Taut chains are defined in the book of Illanes (Definition 14.9, p. 180 of {cite}`Illanes2025`), where closed sets are also kept in their end links (Theorem 17.11, p. 218 of {cite}`Illanes2025`). Two preprints of Codenotti and Lupini posted on Zenodo, which have not been refereed, contain related results. One of them has a weaker form of {prf:ref}`lem-matching-marked-chains`, in which the image of each link is contained in the union of the closures of at most three consecutive links (Lemma A.3 of {cite}`CodenottiLupiniGenerators2026`). The other one has {prf:ref}`prop-approximation-on-closed-sets`(1) (Lemma 10 of {cite}`CodenottiLupiniReconstruction2026`), and it states {prf:ref}`prop-marked-interval-approximation` for two pseudo-arcs without marks and, for maps onto the interval, with one mark (Proposition 34 of {cite}`CodenottiLupiniReconstruction2026`).
