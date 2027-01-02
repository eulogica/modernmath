(sec-extending-homeomorphisms-of-the-pseudo-arc)=
# Extending homeomorphisms of the pseudo-arc

Every homeomorphism of a proper subcontinuum of the pseudo-arc onto itself extends to a homeomorphism of the whole pseudo-arc that is the identity outside a given open set around the subcontinuum. The extension can be chosen so that it moves points by hardly more than the given homeomorphism does. This contrasts with a rigidity of the pseudo-arc: a homeomorphism that is the identity on a nonempty open set must map every subcontinuum that meets this set onto itself. So the extension maps every subcontinuum that is not contained in the closure of the given open set onto itself, and it can be chosen so that it preserves all subcontinua that are larger than the given one.

This page contains

1. the rigidity of homeomorphisms that are the identity on an open set ({prf:ref}`lem-fixing-an-open-set`);
2. the extension theorem with control of the support, of the displacement, and of the larger subcontinua, for the pseudo-arc and for all continua whose nondegenerate proper subcontinua are pseudo-arcs ({prf:ref}`thm-supported-extension-ambient` and {prf:ref}`thm-supported-extension` and {prf:ref}`cor-supported-extension-preserves-larger-continua`), and the motion of a point inside a subcontinuum ({prf:ref}`prop-motion-away-from-a-closed-set` and {prf:ref}`cor-motion-in-continua-with-pseudo-arc-subcontinua`);
3. the extension of bijections between finite sets of points in different composants ({prf:ref}`thm-points-in-different-composants`);
4. the extension of infinitely many homeomorphisms at once ({prf:ref}`lem-countable-pasting` and {prf:ref}`cor-countably-many-supported-extensions`), homeomorphisms with points of prescribed periods ({prf:ref}`cor-prescribed-periods`), and an example in which the extensions do not fit together ({prf:ref}`ex-discontinuous-pasting`).

Continua are compact connected metrizable spaces ({prf:ref}`def-continuum`), and subcontinua are subspaces that are continua. The letter $P$ stands for a pseudo-arc ({prf:ref}`def-pseudo-arc`), and $d$ for a metric that defines the topology of the space in question. For a compact metrizable space $X$ we write $\mathrm{Homeo}(X)$ for the Polish group of homeomorphisms of $X$ of {prf:ref}`def-homeomorphism-group`, where it is denoted by $\mathrm{Hom}(X)$. For a continuum $X$ the space of subcontinua of $X$ is $\mathcal{C}(X)$ ({prf:ref}`thm-space-of-subcontinua`), and Whitney maps are defined in {prf:ref}`def-whitney-map`.

(sec-homeomorphisms-fixing-an-open-set)=
## Homeomorphisms that fix an open set

:::{prf:definition} Support and displacement
:label: def-support-of-a-homeomorphism

Let $X$ be a topological space. The *support* of a homeomorphism $h\colon X\to X$ is the closure of the set $\{x\in X:h(x)\ne x\}$. The homeomorphism $h$ is *supported in* a set $A\subseteq X$ if its support is contained in $A$.

Let $(X,d)$ be a metric space, $D\subseteq X$ a nonempty compact set, and $f\colon D\to X$ a continuous map. The *displacement* of $f$ with respect to $d$ is the number $\max_{x\in D}d(x,f(x))$.
:::

A homeomorphism that is supported in $A$ is the identity on $X\setminus A$. If $A$ is open, the converse is false in general, because the support has to be a closed subset of $A$. Let $X$ be compact. A homeomorphism $h$ and its inverse have the same support and the same displacement, because $d(x,h^{-1}(x))=d(h(y),y)$ for $y=h^{-1}(x)$. So the displacement of $h$ is the distance of $h$ from the identity in the metric of {prf:ref}`def-homeomorphism-group`. The displacement of a product $gh$ is at most the sum of the displacements of $g$ and $h$.

:::{prf:lemma} Homeomorphisms that are the identity on an open set
:label: lem-fixing-an-open-set

Let $X$ be a hereditarily indecomposable continuum, $U\subseteq X$ a nonempty open set, and $h\colon X\to X$ a homeomorphism with $h(x)=x$ for all $x\in U$. Then $h(K)=K$ for every subcontinuum $K$ of $X$ that meets the closure of $U$.
:::

:::{prf:proof}
We may assume that $X$ has more than one point. First let $K$ meet $U$, and let $x\in K\cap U$. Then $x=h(x)\in K\cap h(K)$, so one of the continua $K$ and $h(K)$ contains the other by {prf:ref}`prop-hereditarily-indecomposable`(1). If $h(K)\subseteq K$, then $K\subseteq h^{-1}(K)$, and $h^{-1}$ is the identity on $U$ too. So we may assume that $K\subseteq h(K)$. Suppose that $K\ne h(K)$. The continuum $h(K)$ is indecomposable, so $K$ is nowhere dense in it by {prf:ref}`prop-indecomposable-interior`. Hence the nonempty open subset $U\cap h(K)$ of $h(K)$ contains a point $y\notin K$. As $h(y)=y\in h(K)$ and $h$ is injective, $y\in K$. This is a contradiction.

Now let $K$ contain a point $x$ of the closure of $U$, and let $(x_n)_{n\in\mathbb{N}}$ be a sequence in $U$ with limit $x$. Let $w$ be a normalised Whitney map on $\mathcal{C}(X)$ ({prf:ref}`lem-whitney-map-exists`) and $t=w(K)$. In the notation of {prf:ref}`prop-whitney-levels` we have $K=D_t(x)$, and the continua $D_t(x_n)$ converge to $K$. By the first part $h(D_t(x_n))=D_t(x_n)$. The map $C\mapsto h(C)$ is continuous by {prf:ref}`prop-hausdorff-metric-maps`(5), so $h(K)=K$.
:::

(sec-supported-extensions)=
## Supported extensions

The extension theorem holds not only in the pseudo-arc, but in all continua whose nondegenerate proper subcontinua are pseudo-arcs. We first show that these continua are hereditarily indecomposable.

:::{prf:lemma} Continua whose proper subcontinua are pseudo-arcs
:label: lem-continua-with-pseudo-arc-subcontinua

Let $X$ be a continuum such that every nondegenerate proper subcontinuum of $X$ is a pseudo-arc. Then $X$ is hereditarily indecomposable.
:::

:::{prf:proof}
The proper subcontinua of $X$ are points or pseudo-arcs, so they are indecomposable. It remains to show that $X$ is indecomposable. Suppose that $X=A\cup B$ with proper subcontinua $A$ and $B$. Neither of them contains the other. As $X$ is connected, there is a point $b\in A\cap B$, and $B$ has more than one point. So $B$ is a pseudo-arc. The set $B\setminus A$ is open in $B$ and not empty. Let $J\subseteq B$ be a nonempty set that is open in $B$ and whose closure is contained in $B\setminus A$, and let $K$ be the component of $b$ in the closed set $B\setminus J$.

By {prf:ref}`thm-boundary-bumping` the continuum $K$ meets the frontier of $B\setminus J$ in $B$, which is contained in the closure of $J$ and so in $B\setminus A$. Hence $K\not\subseteq A$. On the other hand $K$ is a proper subcontinuum of the indecomposable continuum $B$, so it is nowhere dense in $B$ by {prf:ref}`prop-indecomposable-interior`, and the nonempty open set $B\setminus A$ is not contained in $K$. So $A\cup K$ is a proper subcontinuum of $X$. It is a pseudo-arc, and $b\in A\cap K$. By {prf:ref}`prop-hereditarily-indecomposable`(1) we have $A\subseteq K$, since $K\not\subseteq A$. But then $A\subseteq B$, a contradiction.
:::

By {prf:ref}`thm-pseudo-arc-subcontinua`(1) the pseudo-arc is such a continuum. The idea of the extension is as follows. The subcontinua of the same size as $D$, measured by a Whitney map, form a partition of $X$ into pseudo-arcs, and $D$ is one of them. We look for a homeomorphism that maps every one of these pseudo-arcs onto itself, that is $f$ on $D$, and that is the identity on those of them that are not close to $D$. {prf:ref}`thm-fibre-interpolation` provides it.

:::{prf:theorem} Supported extensions in continua with pseudo-arcs as subcontinua
:label: thm-supported-extension-ambient

Let $X$ be a continuum such that every nondegenerate proper subcontinuum of $X$ is a pseudo-arc. Let $D$ be a proper subcontinuum of $X$, $O\subseteq X$ an open set with $D\subseteq O$, and $f\colon D\to D$ a homeomorphism. Let $d$ be a metric that defines the topology of $X$, $M$ the displacement of $f$, and $\eta>0$.

1. There is a homeomorphism $h\colon X\to X$ that extends $f$, is supported in $O$, and has displacement less than $M+\eta$.
2. If $D$ is nondegenerate and $\mu$ is a Whitney map on $\mathcal{C}(X)$, then $h$ can be chosen in such a way that moreover $h(C)=C$ for every subcontinuum $C$ of $X$ with $\mu(C)=\mu(D)$.
:::

:::{prf:proof}
If $D$ has only one point, the identity is an extension as in (1). Let $D$ be nondegenerate. By {prf:ref}`lem-whitney-map-exists` there are Whitney maps on $\mathcal{C}(X)$, so it suffices to prove (2). By {prf:ref}`lem-continua-with-pseudo-arc-subcontinua` the continuum $X$ is hereditarily indecomposable. Let $w=\mu/\mu(X)$, which is a normalised Whitney map, and $s=w(D)$. As $D$ is a nondegenerate proper subcontinuum, $0<s<1$.

*The partition of level $s$.* By {prf:ref}`prop-whitney-levels` the subcontinua $C$ of $X$ with $w(C)=s$, that is, with $\mu(C)=\mu(D)$, form a continuous decomposition of $X$ ({prf:ref}`def-continuous-decomposition`). Let $B$ be the quotient space and $q\colon X\to B$ the quotient map. By {prf:ref}`lem-open-maps-and-continuous-decompositions`(2) the space $B$ is compact and metrizable, and $q$ is open. The fibres of $q$ are nondegenerate proper subcontinua of $X$, so they are pseudo-arcs, and they are terminal in $X$ by {prf:ref}`lem-terminal-in-hereditarily-indecomposable`.

*The part that we change.* Let $b_0\in B$ be the point with $q^{-1}(\{b_0\})=D$. Since $D\ne X$, there is a point $b_1\in B$ with $b_1\ne b_0$. The compact set $q(X\setminus O)$ does not contain $b_0$. By {prf:ref}`thm-compact-normal` there is an open neighbourhood $U$ of $b_0$ in $B$ whose closure $T$ does not meet $q(X\setminus O)\cup\{b_1\}$. Let $L=q^{-1}(T)$. Then $D\subseteq L\subseteq O$ and $L\ne X$. The restriction $q\colon L\to T$ is an open continuous surjective map, because $q(V\cap L)=q(V)\cap T$ for every open set $V\subseteq X$. Its fibres are terminal in $L$, since the subcontinua of $L$ are subcontinua of $X$.

Let $E$ be a component of $T$. It is closed in $T$, and $q\colon L\to T$ is a closed map with connected fibres, so $q^{-1}(E)$ is connected by {prf:ref}`prop-connected-fibres`. It is a proper subcontinuum of $X$, hence a pseudo-arc, and its image $E$ is chainable by {prf:ref}`thm-chainable-permanence`(2).

*The homeomorphism over $T$.* Let

$$
R=\{(x,y)\in L\times L:q(x)=q(y),\ d(x,y)<M+\eta\},\qquad F=\{b_0\}\cup(T\setminus U).
$$

The set $F$ is closed in $T$, and $R$ is relatively open in the set of all pairs $(x,y)\in L\times L$ with $q(x)=q(y)$. For every $b\in T$ the graph of the identity of $q^{-1}(\{b\})$ is contained in $R$. Let $k\colon q^{-1}(F)\to q^{-1}(F)$ be equal to $f$ on $D$ and to the identity on $q^{-1}(T\setminus U)$. These two sets are closed and disjoint, so $k$ is a homeomorphism. It satisfies $q\circ k=q$, and its graph is contained in $R$. By {prf:ref}`thm-fibre-interpolation` there is a homeomorphism $g\colon L\to L$ that extends $k$, with $q\circ g=q$ and graph contained in $R$.

*The extension.* Let $h$ be equal to $g$ on $L$ and to the identity on $X\setminus q^{-1}(U)$. These two closed sets cover $X$, and on their intersection $q^{-1}(T\setminus U)$ both definitions give the identity. So $h$ is continuous. As $q\circ g=q$, the map $g$ maps $q^{-1}(U)$ onto itself, and $h$ is bijective. It is a homeomorphism by {prf:ref}`thm-compact-to-hausdorff`. It extends $f$. Its support is contained in the closure of $q^{-1}(U)$, and therefore in $L\subseteq O$. Since $q\circ h=q$, the homeomorphism $h$ maps every fibre of $q$ onto itself, that is, $h(C)=C$ for every subcontinuum $C$ with $\mu(C)=\mu(D)$. Finally $d(x,h(x))<M+\eta$ for all $x\in X$, and by compactness the displacement of $h$ is less than $M+\eta$.
:::

For the pseudo-arc we can express the result as follows.

:::{prf:theorem} Supported extensions in the pseudo-arc
:label: thm-supported-extension

Let $D$ be a proper subcontinuum of a pseudo-arc $P$, $O\subseteq P$ an open set with $D\subseteq O$, and $f\colon D\to D$ a homeomorphism. Let $\mathcal{S}$ be the set of all homeomorphisms $h\colon P\to P$ that extend $f$ and are supported in $O$.

1. The set $\mathcal{S}$ is not empty.
2. If $D$ is nondegenerate and $\mu$ is a Whitney map on $\mathcal{C}(P)$, there is $h\in\mathcal{S}$ with $h(C)=C$ for every subcontinuum $C$ of $P$ with $\mu(C)=\mu(D)$.
3. For every metric $d$ that defines the topology of $P$

   $$
   \inf_{h\in\mathcal{S}}\max_{x\in P}d(x,h(x))=\max_{x\in D}d(x,f(x)),
   $$

   and if $D$ is nondegenerate, this remains true if $\mathcal{S}$ is replaced by the set of all $h$ as in (2).
:::

:::{prf:proof}
By {prf:ref}`thm-pseudo-arc-subcontinua`(1) every nondegenerate proper subcontinuum of $P$ is a pseudo-arc. So {prf:ref}`thm-supported-extension-ambient` gives (1), (2), and the inequality $\le$ in (3). The displacement of an extension of $f$ is at least the displacement of $f$, which is the other inequality.
:::

If $D$ has only one point, the identity belongs to $\mathcal{S}$, and the theorem says nothing. So it concerns the nondegenerate subcontinua, which are pseudo-arcs and have many homeomorphisms.

:::{prf:corollary} Extensions that preserve the larger subcontinua
:label: cor-supported-extension-preserves-larger-continua

Let $F$ be a nondegenerate proper subcontinuum of a pseudo-arc $P$.

1. Let $O\subseteq P$ be an open set with $F\subseteq O$. Every homeomorphism $f\colon F\to F$ extends to a homeomorphism $h\colon P\to P$ that is supported in $O$ and maps every subcontinuum $K$ of $P$ with $F\subseteq K$ and $F\ne K$ onto itself, and every composant of such a $K$ onto itself.
2. Let $d$ be a metric that defines the topology of $P$, and let $\mathcal{W}$ be a neighbourhood of the identity in $\mathrm{Homeo}(P)$. There is $\delta>0$ such that for every homeomorphism $f\colon F\to F$ of displacement less than $\delta$ and every open set $O$ with $F\subseteq O$ there is an extension $h$ as in (1) with $h\in\mathcal{W}$.
:::

:::{prf:proof}
Let $w$ be a normalised Whitney map on $\mathcal{C}(P)$ ({prf:ref}`lem-whitney-map-exists`), $s=w(F)$, and let $D_t(x)$ be the subcontinuum with $x\in D_t(x)$ and $w(D_t(x))=t$ of {prf:ref}`prop-whitney-levels`. Let $h\colon P\to P$ be an extension of $f$ that is supported in $O$ and satisfies $h(C)=C$ for every subcontinuum $C$ with $w(C)=s$. By {prf:ref}`thm-supported-extension-ambient` there is such an $h$ whose displacement exceeds that of $f$ by less than any given positive number.

Let $K$ be a subcontinuum with $F\subseteq K$ and $F\ne K$. Then $w(K)>s$. Let $x\in K$. We have $K=D_{w(K)}(x)$, so $D_s(x)\subseteq K$, and $D_s(x)\ne K$. Since $h(D_s(x))=D_s(x)$, the point $h(x)$ belongs to $D_s(x)$. Hence $h(K)\subseteq K$, and $h(x)$ belongs to the composant of $x$ in $K$. The same holds for $h^{-1}$. So $h(K)=K$, and as the composants of the indecomposable continuum $K$ form a partition of $K$ ({prf:ref}`thm-composants`(2)), $h$ maps each of them onto itself. This proves (1).

The displacement of $h$ is its distance from the identity in the metric of {prf:ref}`def-homeomorphism-group`. Let $\delta>0$ be such that $\mathcal{W}$ contains all homeomorphisms of $P$ of displacement less than $2\delta$. If $f$ has displacement less than $\delta$, we choose $h$ with displacement less than $2\delta$.
:::

The proof shows that $h$ also preserves all other subcontinua $K$ with $w(K)\ge w(F)$.

:::{prf:proposition} Motion away from a closed set
:label: prop-motion-away-from-a-closed-set

Let $P$ be a pseudo-arc.

1. Let $D$ be a proper subcontinuum of $P$, $x,y\in D$, and let $F\subseteq P$ be a closed set with $D\cap F=\emptyset$. There is a homeomorphism $h\colon P\to P$ that is supported in $P\setminus F$ and satisfies $h(x)=y$.
2. For $x,y\in P$ there is a least subcontinuum of $P$ that contains $x$ and $y$. If it is contained in an open set $U\ne P$, there is a homeomorphism $h\colon P\to P$ that is supported in $U$ and satisfies $h(x)=y$.
:::

:::{prf:proof}
(1) If $D$ has only one point, $h$ can be the identity. Otherwise $D$ is a pseudo-arc by {prf:ref}`thm-pseudo-arc-subcontinua`(1), so there is a homeomorphism $f\colon D\to D$ with $f(x)=y$ by {prf:ref}`thm-pseudo-arc-homogeneous`(1). We extend it by {prf:ref}`thm-supported-extension`(1) with $O=P\setminus F$.

(2) Since $P$ is hereditarily indecomposable, of any two subcontinua that contain $x$ and $y$ one contains the other ({prf:ref}`prop-hereditarily-indecomposable`(1)). Hence the intersection of all of them is a subcontinuum by {prf:ref}`prop-nested-continua`. If it is contained in $U$, we apply (1) with $F=P\setminus U$.
:::

By {prf:ref}`lem-fixing-an-open-set` the condition in (2) cannot be weakened much. If $h$ is supported in an open set $U$ whose closure is not $P$, then $h$ maps every subcontinuum that is not contained in the closure of $U$ onto itself.

:::{prf:corollary} Motion in continua with pseudo-arcs as subcontinua
:label: cor-motion-in-continua-with-pseudo-arc-subcontinua

Let $X$ be a continuum such that every nondegenerate proper subcontinuum of $X$ is a pseudo-arc. Let $D$ be a proper subcontinuum of $X$, $x,y\in D$, and let $U\subseteq X$ be an open set with $D\subseteq U$. There is a homeomorphism $h\colon X\to X$ that is supported in $U$ and satisfies $h(x)=y$.
:::

:::{prf:proof}
If $D$ has only one point, $h$ can be the identity. Otherwise $D$ is a pseudo-arc, and there is a homeomorphism $f\colon D\to D$ with $f(x)=y$ by {prf:ref}`thm-pseudo-arc-homogeneous`(1). We extend it by {prf:ref}`thm-supported-extension-ambient`(1) with $O=U$.
:::

(sec-finite-sets-in-different-composants)=
## Finite sets of points

If the homeomorphism need not be the identity anywhere, it can be prescribed between two different subcontinua: by {prf:ref}`prop-extending-homeomorphisms-between-subcontinua` every homeomorphism between two proper subcontinua of $P$ extends to a homeomorphism of $P$. We now consider finite sets.

A homeomorphism of $P$ maps composants onto composants. So it cannot map two points of different composants to two points of the same composant. For finite sets in which no two points belong to the same composant there is no other obstruction. The proof uses the extension theorem for subcontinua that are close to $P$.

:::{prf:theorem} Finite sets of points in different composants
:label: thm-points-in-different-composants

Let $P$ be a pseudo-arc and $n\ge1$, let $a_1,\dots,a_n\in P$ be points no two of which belong to the same composant of $P$, and let $b_1,\dots,b_n\in P$ be points with the same property. There is a homeomorphism $h\colon P\to P$ with $h(a_i)=b_i$ for $1\le i\le n$.
:::

:::{prf:proof}
Let $d$ be a metric that defines the topology of $P$, and for $h\in\mathrm{Homeo}(P)$ let $|h|$ be the displacement of $h$. We call a tuple of $n$ points of $P$ *spread* if no two of its points belong to the same composant. Homeomorphisms map spread tuples to spread tuples, and we write $h(a)=(h(a_1),\dots,h(a_n))$ for $a=(a_1,\dots,a_n)$.

*Step 1.* For every $\delta>0$ there is $\rho(\delta)\in(0,\delta]$ such that for all $x,y\in P$ with $d(x,y)<\rho(\delta)$ there is $g\in\mathrm{Homeo}(P)$ with $g(x)=y$ and $|g|<\delta$. This is {prf:ref}`prop-open-evaluation-pseudo-arc`(3).

*Step 2. Let $\delta>0$ and $r(\delta)=\frac12\rho(\frac\delta3)$. If $a$ is a spread tuple, $b_1,\dots,b_n\in P$ satisfy $d(a_i,b_i)<r(\delta)$ for all $i$, and $\eta>0$, there is $h\in\mathrm{Homeo}(P)$ with $|h|<\delta$ and $d(h(a_i),b_i)<\eta$ for all $i$.* Let $\varepsilon=\min\{\eta,\frac\delta6,r(\delta)\}$. Let $w$ be a normalised Whitney map on $\mathcal{C}(P)$, and for $t\in[0,1)$ let $D_t(a_i)$ be the subcontinuum with $a_i\in D_t(a_i)$ and $w(D_t(a_i))=t$ of {prf:ref}`prop-whitney-levels`. It is a proper subcontinuum, so it contains no $a_j$ with $j\ne i$. Two subcontinua with the same value of $w$ are equal or disjoint, so $D_t(a_1),\dots,D_t(a_n)$ are pairwise disjoint. If $t$ tends to $1$, each $D_t(a_i)$ converges to $P$. By {prf:ref}`prop-homeomorphic-nearness`(1) we can fix $t\in(0,1)$ such that for $D_i=D_t(a_i)$ there are homeomorphisms $j_i\colon P\to D_i$ with $d(j_i(x),x)<\varepsilon$ for all $x\in P$ and all $i$.

Let $c_i=j_i^{-1}(a_i)$. Then $d(c_i,b_i)\le d(c_i,a_i)+d(a_i,b_i)<\varepsilon+r(\delta)\le\rho(\frac\delta3)$. So by Step 1 there is $g_i\in\mathrm{Homeo}(P)$ with $g_i(c_i)=b_i$ and $|g_i|<\frac\delta3$. Let $f_i=j_i\circ g_i\circ j_i^{-1}\colon D_i\to D_i$. This is a homeomorphism, its displacement is less than $2\varepsilon+\frac\delta3\le\frac23\delta$, and $f_i(a_i)=j_i(b_i)$ has distance less than $\varepsilon\le\eta$ from $b_i$. By {prf:ref}`thm-compact-normal` there are pairwise disjoint open sets $O_i$ with $D_i\subseteq O_i$. By {prf:ref}`thm-supported-extension-ambient`, which applies to $P$ by {prf:ref}`thm-pseudo-arc-subcontinua`(1), there are $h_i\in\mathrm{Homeo}(P)$ that extend $f_i$, are supported in $O_i$, and satisfy $|h_i|<\delta$. The product $h=h_1\circ\dots\circ h_n$ is equal to $h_i$ on $O_i$ and the identity outside $O_1\cup\dots\cup O_n$. So $|h|<\delta$ and $h(a_i)=f_i(a_i)$.

*Step 3. There is $r_0>0$ such that for all spread tuples $a$ and $b$ with $d(a_i,b_i)<r_0$ for all $i$ there is $h\in\mathrm{Homeo}(P)$ with $h(a)=b$.* For $V\in\mathrm{Homeo}(P)$ and $k\ge1$ let $\delta(V,k)\in(0,2^{-k}]$ be such that $d(x,y)<\delta(V,k)$ implies $d(V^{-1}(x),V^{-1}(y))<2^{-k}$ for all $x,y\in P$. Let $r_0=r(\delta(\mathrm{id},1))$, and let $a$ and $b$ be as in the claim. We construct homeomorphisms $U_k$ and $V_k$ of $P$ with $U_0=V_0=\mathrm{id}$ such that for all $k\ge1$ and $1\le i\le n$

$$
d(U_{k-1}(a_i),V_{k-1}(b_i))<r(\delta(Q_{k-1},k)),\qquad\text{where }Q_{k-1}=\begin{cases}U_{k-1}&\text{if }k\text{ is odd},\\V_{k-1}&\text{if }k\text{ is even}.\end{cases}
$$

For $k=1$ this is the assumption. Suppose that it holds for some odd $k$. By Step 2 there is $u\in\mathrm{Homeo}(P)$ with $|u|<\delta(U_{k-1},k)$ such that for all $i$ the distance of $u(U_{k-1}(a_i))$ and $V_{k-1}(b_i)$ is less than $r(\delta(V_{k-1},k+1))$. Let $U_k=u\circ U_{k-1}$ and $V_k=V_{k-1}$. Then the condition holds for $k+1$, because $Q_k=V_k=V_{k-1}$. If $k$ is even, we exchange the roles of $U$ and $V$ and of $a$ and $b$.

In each step we have $d(U_k(x),U_{k-1}(x))<2^{-k}$ and, by the choice of $\delta(U_{k-1},k)$, also $d(U_k^{-1}(x),U_{k-1}^{-1}(x))<2^{-k}$ for all $x\in P$, and the same holds for $V$. So the sequences $(U_k)$, $(U_k^{-1})$, $(V_k)$, and $(V_k^{-1})$ converge uniformly to continuous maps ({prf:ref}`thm-uniform-limits`). As $U_k\circ U_k^{-1}=U_k^{-1}\circ U_k=\mathrm{id}_P$, the limits of $(U_k)$ and $(U_k^{-1})$ are inverse to each other. So the limit $U$ of $(U_k)$ belongs to $\mathrm{Homeo}(P)$, and in the same way $(V_k)$ has a limit $V$ in $\mathrm{Homeo}(P)$. Since $r(\delta)\le\delta$, the distance of $U_k(a_i)$ and $V_k(b_i)$ tends to $0$. Hence $U(a_i)=V(b_i)$ for all $i$, and $h=V^{-1}\circ U$ has the required property.

*Step 4. Conclusion.* We call two spread tuples equivalent if some homeomorphism of $P$ maps one to the other. First let $a$ and $b$ be spread tuples with $a_i=b_i$ for all $i\ne j$. Let $C$ be the composant of $a_j$. It is connected and dense in $P$ ({prf:ref}`thm-composants`(1)). For $c\in C$ let $a^c$ be the tuple $a$ with $a_j$ replaced by $c$. It is spread. Let $C'$ be the set of all $c\in C$ for which $a^c$ is equivalent to $a$. By Step 3 two tuples $a^c$ and $a^{c'}$ with $d(c,c')<r_0$ are equivalent. So $C'$ and $C\setminus C'$ are open in $C$, and since $a_j\in C'$ and $C$ is connected, $C'=C$. As $C$ is dense, there is $c\in C$ with $d(c,b_j)<r_0$. By Step 3 the tuples $a^c$ and $b$ are equivalent, and so are $a$ and $b$.

Now let $a$ and $b$ be arbitrary spread tuples. By {prf:ref}`thm-composants`(2) the pseudo-arc $P$ has uncountably many composants. So there is a spread tuple $c$ such that no $c_i$ belongs to the composant of a point $a_j$ or $b_j$. If we replace $a_1,\dots,a_n$ one after the other by $c_1,\dots,c_n$, all tuples that occur are spread, and each is equivalent to the next. So $a$ is equivalent to $c$, and in the same way $b$ is equivalent to $c$.
:::

In particular every permutation of a finite set of points of $P$ in pairwise different composants extends to a homeomorphism of $P$.

(sec-extending-countably-many-homeomorphisms)=
## Infinitely many homeomorphisms

Let $O_0,O_1,\dots$ be pairwise disjoint open sets, and let $H_i$ be a homeomorphism that is the identity outside $O_i$. The homeomorphisms $H_i$ define a bijection of the whole space. We describe when it is continuous.

:::{prf:lemma} Pasting countably many homeomorphisms
:label: lem-countable-pasting

Let $(X,d)$ be a compact metric space, $(O_i)_{i\in\mathbb{N}}$ a sequence of pairwise disjoint open subsets of $X$, and for every $i\in\mathbb{N}$ let $H_i\colon X\to X$ be a homeomorphism with $H_i(x)=x$ for all $x\in X\setminus O_i$. Let $H\colon X\to X$ be the map with $H(x)=H_i(x)$ for $x\in O_i$ and $H(x)=x$ for $x\in X\setminus\bigcup_{i\in\mathbb{N}}O_i$. The following are equivalent.

1. $H$ is continuous.
2. $H$ is a homeomorphism.
3. The displacement of $H_i$ tends to $0$ for $i\to\infty$.

In this case $H$ is the limit of the homeomorphisms $H_0\circ H_1\circ\dots\circ H_m$ in $\mathrm{Homeo}(X)$ for $m\to\infty$. The conditions are satisfied if the diameters of the sets $O_i$ tend to $0$, and if $O_i=\emptyset$ for all but finitely many $i$.
:::

:::{prf:proof}
We may assume that $X$ is not empty. Let $\Delta_i$ be the displacement of $H_i$. Each $H_i$ maps $O_i$ onto itself, so $H$ is bijective. Its inverse is obtained in the same way from the homeomorphisms $H_i^{-1}$, which also have displacements $\Delta_i$.

Let (3) hold, and let $G_m=H_0\circ\dots\circ H_m$. Then $G_m$ is equal to $H$ on $O_0\cup\dots\cup O_m$ and the identity elsewhere, so $d(G_m(x),H(x))\le\sup_{i>m}\Delta_i$ for all $x\in X$, and the same is true for $G_m^{-1}$ and $H^{-1}$. By {prf:ref}`thm-uniform-limits` the maps $H$ and $H^{-1}$ are continuous. So (2) holds, and $G_m$ converges to $H$ in $\mathrm{Homeo}(X)$. Clearly (2) implies (1).

Let (1) hold, and suppose that (3) is false. Then there are $\varepsilon>0$ and indices $i_0<i_1<\dots$ and points $x_k\in O_{i_k}$ with $d(x_k,H(x_k))\ge\varepsilon$. By {prf:ref}`thm-compact-metric-spaces` we may assume that $(x_k)$ converges to a point $x\in X$. Each open set $O_i$ contains at most one of the points $x_k$, so $x\notin O_i$ for all $i$. Hence $H(x)=x$, and by continuity $d(x_k,H(x_k))$ tends to $0$, a contradiction.

If $x\in O_i$, then $H_i(x)\in O_i$, so $\Delta_i$ is at most the diameter of $O_i$, and $\Delta_i=0$ if $O_i=\emptyset$. This is the last claim.
:::

:::{prf:corollary} Simultaneous supported extensions
:label: cor-countably-many-supported-extensions

Let $X$ be a pseudo-arc, or more generally a continuum such that every nondegenerate proper subcontinuum of $X$ is a pseudo-arc, and let $d$ be a metric that defines the topology of $X$. Let $(O_i)_{i\in\mathbb{N}}$ be a sequence of pairwise disjoint open subsets of $X$, and for every $i\in\mathbb{N}$ let $D_i\subseteq O_i$ be a subcontinuum and $f_i\colon D_i\to D_i$ a homeomorphism. There is a homeomorphism $h\colon X\to X$ that extends all $f_i$ and is the identity on $X\setminus\bigcup_{i\in\mathbb{N}}O_i$ if and only if the displacement of $f_i$ with respect to $d$ tends to $0$ for $i\to\infty$.
:::

:::{prf:proof}
The sets $D_i$ are not empty and pairwise disjoint, so they are proper subcontinua of $X$. Let the displacement $M_i$ of $f_i$ tend to $0$. By {prf:ref}`thm-supported-extension-ambient` there are homeomorphisms $H_i$ of $X$ that extend $f_i$, are supported in $O_i$, and have displacement less than $M_i+2^{-i}$. By {prf:ref}`lem-countable-pasting` they define a homeomorphism $h$ as required.

Conversely let $h$ be a homeomorphism as in the statement, and suppose that there are $\varepsilon>0$, indices $i_0<i_1<\dots$, and points $x_k\in D_{i_k}$ with $d(x_k,h(x_k))\ge\varepsilon$ that converge to a point $x\in X$. As in the proof of {prf:ref}`lem-countable-pasting`, $x$ belongs to no $O_i$. So $h(x)=x$, and the continuity of $h$ gives a contradiction. By {prf:ref}`thm-compact-metric-spaces` the displacements tend to $0$.
:::

The next result prescribes the periods of countably many points.

:::{prf:corollary} Points with prescribed periods
:label: cor-prescribed-periods

Let $X$ be a pseudo-arc, or more generally a continuum such that every nondegenerate proper subcontinuum of $X$ is a pseudo-arc. Let $J\subseteq\mathbb{N}$, let $(O_i)_{i\in J}$ be a family of pairwise disjoint open subsets of $X$, and for every $i\in J$ let $P_i\subseteq O_i$ be a nondegenerate subcontinuum, $x_i\in P_i$, and $n_i\ge1$ an integer. There is a homeomorphism $H\colon X\to X$ such that $H(P_i)=P_i$ for every $i\in J$, the point $x_i$ has *least period* $n_i$ for every $i\in J$, that is, $H^{n_i}(x_i)=x_i$ and $H^j(x_i)\ne x_i$ for $1\le j<n_i$, and $H(x)=x$ for all $x\in X\setminus\bigcup_{i\in J}O_i$.
:::

:::{prf:proof}
By {prf:ref}`thm-pseudo-arc-subcontinua`(1) the second assumption on $X$ contains the first. Let $i\in J$. Since $P_i$ has more than one point, there is an open set $V_i$ with $x_i\in V_i$ and diameter less than $2^{-i}$ whose closure is contained in $O_i$ and does not contain $P_i$. By {prf:ref}`cor-growing-subcontinua` there is a nondegenerate subcontinuum $Q_i$ of $P_i$ with $x_i\in Q_i\subseteq V_i$. It is a proper subcontinuum of $X$, so it is a pseudo-arc. By {prf:ref}`thm-composants`(2) there are points $y_1=x_i,y_2,\dots,y_{n_i}$ of $Q_i$ no two of which belong to the same composant of $Q_i$. {prf:ref}`thm-points-in-different-composants` gives a homeomorphism $f_i\colon Q_i\to Q_i$ that maps $y_j$ to $y_{j+1}$ for $1\le j<n_i$ and $y_{n_i}$ to $y_1$. By {prf:ref}`thm-supported-extension-ambient` it extends to a homeomorphism $H_i$ of $X$ that is supported in $V_i$. The point $x_i$ has least period $n_i$ for $H_i$.

The set $X\setminus\overline{V_i}$ is open, it meets $P_i$, and $H_i$ is the identity on it. By {prf:ref}`lem-continua-with-pseudo-arc-subcontinua` the continuum $X$ is hereditarily indecomposable. So $H_i(P_i)=P_i$ by {prf:ref}`lem-fixing-an-open-set`.

The sets $V_i$ are pairwise disjoint, and their diameters tend to $0$ if $J$ is infinite. By {prf:ref}`lem-countable-pasting`, where we add the empty set and the identity for $i\notin J$, there is a homeomorphism $H$ of $X$ that is equal to $H_i$ on $V_i$ for all $i\in J$ and the identity outside $\bigcup_{i\in J}V_i$. On $O_i$ it is equal to $H_i$, so it has the required properties.
:::

In this proof the sets $V_i$ are small, although the sets $O_i$ need not be. The next example shows that we cannot choose arbitrary homeomorphisms of the continua $P_i$ for which $x_i$ has the given period, even if all periods are $2$.

:::{prf:example} Extensions that do not fit together
:label: ex-discontinuous-pasting

Let $P$ be a pseudo-arc. There are pairwise disjoint open sets $O_i\subseteq P$, pseudo-arcs $P_i\subseteq O_i$, points $p_i,q_i\in P_i$ with $p_i\ne q_i$, and homeomorphisms $H_i\colon P\to P$ that are supported in $O_i$, for $i\in\mathbb{N}$, such that $H_i(P_i)=P_i$, $H_i(p_i)=q_i$, and $H_i(q_i)=p_i$ for all $i$, but no continuous map $H\colon P\to P$ that is the identity on $P\setminus\bigcup_{i\in\mathbb{N}}O_i$ satisfies $H(p_i)=q_i$ for all $i$.
:::

:::{prf:proof}
Let $q\colon P\to B$ be the quotient map for the partition of $P$ into the subcontinua on which a normalised Whitney map has the value $\frac12$. By {prf:ref}`thm-whitney-level-decomposition`, $B$ is a pseudo-arc, $q$ is open, and the fibres of $q$ are pseudo-arcs. Let $d$ also denote a metric for $B$, and let $b\in B$. No point of the nondegenerate continuum $B$ is isolated. So there are points $b_i\in B$ with $0<d(b_{i+1},b)<\frac14d(b_i,b)$ for all $i\in\mathbb{N}$. Let $V_i$ be the open ball with centre $b_i$ and radius $\frac14d(b_i,b)$. It does not contain $b$. If $i<j$, then $d(b_i,b_j)\ge d(b_i,b)-d(b_j,b)>\frac34d(b_i,b)$, which is more than the sum of the two radii. So the sets $V_i$ are pairwise disjoint, and so are the sets $O_i=q^{-1}(V_i)$. Let $P_i=q^{-1}(\{b_i\})$.

Let $p$ and $p'$ be two different points of $q^{-1}(\{b\})$. As $q$ is open, and $b_i$ tends to $b$, there are $p_i,z_i\in P_i$ with $p_i\to p$ and $z_i\to p'$. The pseudo-arc $P_i$ has a composant that does not contain $p_i$, and it is dense in $P_i$ ({prf:ref}`thm-composants`). So there is a point $q_i$ in it with $d(q_i,z_i)<2^{-i}$. Hence $q_i\to p'$. By {prf:ref}`thm-pseudo-arc-homogeneous`(2) there is a homeomorphism $f_i$ of $P_i$ that interchanges $p_i$ and $q_i$. By {prf:ref}`thm-supported-extension`(1) it extends to a homeomorphism $H_i$ of $P$ that is supported in $O_i$.

Suppose that $H$ is a map as in the statement. Since $q(p)=b$ belongs to no $V_i$, we have $H(p)=p$. But $H(p_i)=q_i$ converges to $p'\ne p$. So $H$ is not continuous.
:::

% history

In a report on the pseudo-arc for the Summer Institute on Set Theoretic Topology of 1955, Bing asked two questions about its homeomorphisms (pp. 72–73 of {cite}`Bing1955`). Is the identity the only homeomorphism of the pseudo-arc that maps every composant to itself, or that fixes an open set? Under which conditions does a homeomorphism between two subsets extend to the whole pseudo-arc? Lehner treated the second question in 1961 and proved that a homeomorphism between two unions of $n\ge2$ disjoint subcontinua extends, if the pseudo-arc is irreducible between any two of the subcontinua on each side, and stated a criterion for closed sets with finitely many components (Theorems 6 and 7, p. 369 of {cite}`Lehner1961`). The criterion fails for sets with three components ({prf:ref}`ex-two-points-do-not-suffice`). {prf:ref}`thm-points-in-different-composants` is the case of points. Bing had proved it for two points in 1951 (Theorem 1 of {cite}`Bing1951Hereditarily`). Lehner's proof matches chains of the two sides. The proof given here uses the extension theorem and an approximation argument instead. The case of one subcontinuum is {prf:ref}`prop-extending-homeomorphisms-between-subcontinua`.

Lewis answered Bing's first question in 1979, in a part of a dissertation written under Bing. The identity is not the only homeomorphism that fixes an open set: a point can be moved to any other point if the least subcontinuum that contains both does not meet the closure of the open set (Theorem 8, p. 372 of {cite}`Lewis1979`). This is {prf:ref}`prop-motion-away-from-a-closed-set`. Lewis also noted, without a proof, that a homeomorphism that fixes an open set maps every subcontinuum that meets the closure of this set onto itself (p. 364 of {cite}`Lewis1979`), and asked whether the two points can be replaced by a proper subcontinuum with a prescribed homeomorphism (Question 5, p. 373 of {cite}`Lewis1979`).

Kennedy answered the question in 1988 (p. 167 of {cite}`Kennedy1988`), after a conversation with Barge about homeomorphisms of the pseudo-arc with periodic points. The proof constructs the extension as a limit of homeomorphisms that are given by pairs of sequences of chains. Two corollaries extend the theorem to continua whose nondegenerate proper subcontinua are pseudo-arcs, and prescribe the periods of countably many points (p. 177 of {cite}`Kennedy1988`). Besides the pseudo-arc such continua include the pseudo-circle and the pseudo-solenoids (p. 111 of {cite}`Kennedy1985`). In 1983 Lewis and Phelps noted, without a proof, that the result of 1979 also gives the motion of points inside subcontinua of these continua (pp. 30 and 32 of {cite}`LewisPhelps1983`). In 1985 Kennedy stated for these continua that a point can be moved inside a proper subcontinuum by a homeomorphism that is the identity outside a given neighbourhood of it (Corollary 9, p. 124 of {cite}`Kennedy1985`). This is {prf:ref}`cor-motion-in-continua-with-pseudo-arc-subcontinua`. It is deduced there from the case of the pseudo-arc and from a theorem whose proof is left out because of its length. In a survey of 1991 Lewis described the extension theorem as a combination of the techniques of 1979 with a version of Lehner's theorem (p. 114 of {cite}`Lewis1991`).

A preprint of Lupini posted on Zenodo {cite:p}`LupiniInterpolation2026` shows that some steps of the printed proof of 1988 fail as stated, and gives a new proof, which is the one given here. It uses the decomposition of the pseudo-arc into the subcontinua of a fixed size in place of chains, and it also yields the control of the displacement and of the larger subcontinua. The same preprint contains the criterion for pasting countably many homeomorphisms, the corrected proof of the second corollary, {prf:ref}`ex-discontinuous-pasting`, and a second proof of the extension theorem by chains. {prf:ref}`cor-supported-extension-preserves-larger-continua` is from a preprint of Codenotti and Lupini posted on Zenodo {cite:p}`CodenottiLupiniNormal2026`, which also proves {prf:ref}`lem-fixing-an-open-set` for the pseudo-arc and the subcontinua that meet the open set. Another preprint of the same authors posted on Zenodo states the theorem of Lewis in the form of {prf:ref}`prop-motion-away-from-a-closed-set`(1), and pastes homeomorphisms on open sets whose diameters tend to $0$ in order to find two generators of a dense subgroup of the homeomorphism group {cite:p}`CodenottiLupiniGenerators2026`. These preprints have not been refereed.
