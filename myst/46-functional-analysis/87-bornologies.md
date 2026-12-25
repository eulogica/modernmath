(sec-bornologies)=
# Bornologies

A bornology on a set says which subsets of it are bounded. The bounded subsets of a metric space, the bounded subsets of a topological vector space, and the subsets of the compact sets of a topological space form bornologies. A topology is what one needs in order to speak of continuous maps, and a bornology is what one needs in order to speak of maps that send bounded sets to bounded sets.

The complements of the bounded sets form a filter, which describes what it means to tend to infinity, and a bornology can also be given by this filter ({prf:ref}`prop-cobounded-filter`). This page treats bases of bornologies, bornologous maps, initial bornologies, and in particular subspaces and products ({prf:ref}`thm-initial-bornology` and {prf:ref}`prop-bornological-products`). It characterises the bornologies that consist of the bounded sets of a compatible pseudometric
({prf:ref}`thm-metrizable-bornologies`): on a set without a topology they are the bornologies with a countable base ({prf:ref}`cor-countable-base-metric`). The last part is on the order bornology and on groups with a bornology.

Topological vector spaces are over a field $\mathbb{F}$ that is $\mathbb{R}$ or $\mathbb{C}$, as on [](#sec-bounded-sets). For a family $(X_i)_{i\in I}$ of sets, $\mathrm{pr}_i$ is the projection of $\prod_{i\in I}X_i$ to $X_i$.

(sec-bornology-bases)=
## Bases and the cobounded filter

:::{prf:definition} Bornology
:label: def-bornology

Let $X$ be a set. A *bornology* on $X$ is a set $\mathcal{B}$ of subsets of $X$ with the following properties.

1. The empty set and the sets $\{x\}$, for $x\in X$, belong to $\mathcal{B}$.
1. If $B\in\mathcal{B}$ and $A\subseteq B$, then $A\in\mathcal{B}$.
1. If $A,B\in\mathcal{B}$, then $A\cup B\in\mathcal{B}$.

A *bornological set* is a set $X$ with a bornology $\mathcal{B}$. The elements of $\mathcal{B}$ are then the *bounded* subsets of $X$, and their complements are the *cobounded* subsets of $X$. The bornological set $X$ is *bounded* if $X$ is a bounded subset of itself.

A *base* of a bornology $\mathcal{B}$ is a set $\mathcal{B}_0\subseteq\mathcal{B}$ such that every element of $\mathcal{B}$ is contained in an element of $\mathcal{B}_0$. If $\mathcal{B}$ and $\mathcal{B}'$ are bornologies on $X$ with $\mathcal{B}\subseteq\mathcal{B}'$, then $\mathcal{B}$ is *finer* than $\mathcal{B}'$, and $\mathcal{B}'$ is *coarser* than $\mathcal{B}$.
:::

:::{prf:proposition} The cobounded filter
:label: prop-cobounded-filter

Let $X$ be a set.

1. Let $X$ carry a bornology. The finite subsets of $X$ are bounded. The union of a finite family of subsets of $X$ is bounded if and only if every set of the family is bounded.
1. The cobounded sets of a bornology on $X$ form a filter on $X$, the *cobounded filter*, which contains the cofinite filter. It is proper if and only if $X$ is not bounded.
1. If every bornology on $X$ is mapped to its cobounded filter, one obtains a bijection from the set of the bornologies on $X$ onto the set of the filters on $X$ that contain the cofinite filter. A bornology $\mathcal{B}$ is finer than a bornology $\mathcal{B}'$ if and only if the cobounded filter of $\mathcal{B}'$ is finer than that of $\mathcal{B}$.

:::

:::{prf:proof}
(1) The union of finitely many bounded sets is bounded by induction, since $\emptyset$ is bounded and the union of two bounded sets is bounded. As the sets $\{x\}$ are bounded, finite sets are bounded. If a union is bounded, then so are its subsets.

(2) The set $X$ is cobounded, because $\emptyset$ is bounded. If $A$ is cobounded and $A\subseteq B$, then $X\setminus B\subseteq X\setminus A$ is bounded. If $A$ and $B$ are cobounded, then $X\setminus(A\cap B)=(X\setminus A)\cup(X\setminus B)$ is bounded. By (1) the cofinite sets are cobounded. The empty set is cobounded if and only if $X$ is bounded.

(3) For a filter $\mathcal{F}$ on $X$ that contains the cofinite filter let $\mathcal{B}$ be the set of the complements of the elements of $\mathcal{F}$. It contains $\emptyset$ and the sets $\{x\}$, because $X$ and $X\setminus\{x\}$ are cofinite. It contains the subsets of its elements, because supersets of elements of $\mathcal{F}$ belong to $\mathcal{F}$, and the union of two elements, because $\mathcal{F}$ is closed under intersections of two elements. So $\mathcal{B}$ is a bornology. This construction is the inverse of the one in (2). Both preserve inclusions.
:::

:::{prf:proposition} Bases and generated bornologies
:label: prop-bornology-bases

Let $X$ be a set.

1. A set $\mathcal{B}_0$ of subsets of $X$ is a base of a bornology on $X$ if and only if it is nonempty, its union is $X$, and for all $A,B\in\mathcal{B}_0$ there is $C\in\mathcal{B}_0$ with $A\cup B\subseteq C$. This bornology is then unique, and it consists of the subsets of the elements of $\mathcal{B}_0$.
1. The intersection of a nonempty set of bornologies on $X$ is a bornology on $X$.
1. For every set $\mathcal{A}$ of subsets of $X$ there is a finest bornology on $X$ that contains $\mathcal{A}$, the bornology *generated* by $\mathcal{A}$. It consists of the subsets of the sets $A_1\cup\dots\cup A_n\cup F$ with $n\in\mathbb{N}$, $A_1,\dots,A_n\in\mathcal{A}$, and $F\subseteq X$ finite.

:::

:::{prf:proof}
(1) Let $\mathcal{B}_0$ be a base of a bornology $\mathcal{B}$. The bounded set $\emptyset$ is contained in an element of $\mathcal{B}_0$, so $\mathcal{B}_0$ is not empty. Each set $\{x\}$ is contained in an element of $\mathcal{B}_0$, so the union of $\mathcal{B}_0$ is $X$. For $A,B\in\mathcal{B}_0$ the set $A\cup B$ is bounded, and so it is contained in an element of $\mathcal{B}_0$. Since subsets of bounded sets are bounded, $\mathcal{B}$ consists of the subsets of the elements of $\mathcal{B}_0$, which proves
uniqueness. Conversely, if $\mathcal{B}_0$ has the three properties, then the set of the subsets of its elements has the properties of a bornology, and $\mathcal{B}_0$ is a base of it.

(2) Each of the three properties of a bornology passes to intersections.

(3) The set described in the statement contains $\mathcal{A}$ and is a bornology. By {prf:ref}`prop-cobounded-filter`(1) it is contained in every bornology that contains $\mathcal{A}$.
:::

:::{prf:example} Standard bornologies
:label: ex-bornologies

1. On every set $X$ the finite subsets form the finest bornology, and all subsets form the coarsest one. The cobounded filter of the first is the cofinite filter.
1. The bounded subsets of a pseudometric space $X$ form a bornology by {prf:ref}`prop-bounded-sets`(3), the *metric bornology* of $X$. If $x\in X$, then the balls $B(x,n)$ with $n\in\mathbb{N}$ form a base of it by {prf:ref}`prop-bounded-sets`(2). So a set is cobounded if and only if it contains the complement of a ball with centre $x$. Every pseudometric space carries its metric bornology, unless another bornology is specified.
1. Let $X$ be a topological space. The compact subsets of $X$ form a base of a bornology by {prf:ref}`prop-compact-sets`(1), the *compact bornology* of $X$. If $X$ is an $R_1$ space, for example a Hausdorff space, then its bounded sets are the sets whose closure is compact ({prf:ref}`prop-compact-sets-r1`(3)).
1. The bounded subsets of a topological vector space $E$ over $\mathbb{F}$ in the sense of {prf:ref}`def-von-neumann-bounded` form a bornology by {prf:ref}`prop-tvs-bounded-sets`(1), the *von Neumann bornology* of $E$. If $E$ is a normed space, it is the metric bornology ({prf:ref}`prop-bounded-seminorms`).

:::

(sec-bornologous-maps)=
## Bornologous maps, subspaces, and products

:::{prf:definition} Bornologous map
:label: def-bornologous-map

Let $X$ and $Y$ be bornological sets. A map $u\colon X\to Y$ is *bornologous*, or *locally bounded*, if $u(B)$ is a bounded subset of $Y$ for every bounded set $B\subseteq X$. A *bornological isomorphism* is a bijective map $u\colon X\to Y$ such that $u$ and $u^{-1}$ are bornologous.
:::

Such maps are also called bounded. This word is not used here for maps between bornological sets, because a map to a pseudometric space is called bounded if its whole image is bounded ({prf:ref}`def-bounded-set`). A linear map between topological vector spaces is bounded in the sense of {prf:ref}`def-von-neumann-bounded` if and only if it is bornologous for the von Neumann bornologies.

:::{prf:proposition} Bornologous maps
:label: prop-bornologous-maps

Let $X$, $Y$, and $Z$ be bornological sets and $u\colon X\to Y$ a map.

1. Constant maps and the identity map of $X$ are bornologous. If $u$ and $v\colon Y\to Z$ are bornologous, then so is $v\circ u$.
1. If $u(B)$ is bounded for every element $B$ of a base of the bornology of $X$, then $u$ is bornologous.
1. The map $u$ is bornologous if and only if for every cobounded set $A\subseteq X$ there is a cobounded set $C\subseteq Y$ with $u^{-1}(C)\subseteq A$.
1. The set $u^{-1}(B)$ is bounded for every bounded set $B\subseteq Y$ if and only if the image of the cobounded filter of $X$ under $u$ is finer than the cobounded filter of $Y$.
1. Lipschitz maps between pseudometric spaces are bornologous. Continuous maps between topological spaces are bornologous for the compact bornologies, and continuous linear maps between topological vector spaces over $\mathbb{F}$ are bornologous for the von Neumann bornologies.

:::

:::{prf:proof}
(1) and (2) follow from the definitions, because subsets of bounded sets are bounded.

(3) Let $u$ be bornologous and let $A\subseteq X$ be cobounded. The set $C=Y\setminus u(X\setminus A)$ is cobounded, and if $u(x)\in C$, then $x\in A$. Conversely, let the condition hold and let $B\subseteq X$ be bounded. There is a cobounded set $C\subseteq Y$ with $u^{-1}(C)\subseteq X\setminus B$. Then $u(B)$ does not meet $C$, so it is contained in the bounded set $Y\setminus C$.

(4) For $B\subseteq Y$ we have $u^{-1}(Y\setminus B)=X\setminus u^{-1}(B)$. So the first condition says that $u^{-1}(C)$ is cobounded for every cobounded set $C\subseteq Y$, that is, that every such $C$ belongs to the image of the cobounded filter of $X$.

(5) The first claim is {prf:ref}`prop-lipschitz-maps`(3). The second one follows from (2), because continuous images of compact sets are compact ({prf:ref}`prop-compact-sets`(3)). The third one is {prf:ref}`prop-bounded-continuity`(1).
:::

:::{prf:theorem} Initial bornology
:label: thm-initial-bornology

Let $X$ be a set, $(X_i)_{i\in I}$ a family of bornological sets, and $u_i\colon X\to X_i$ a map for every $i\in I$.

1. The sets $A\subseteq X$ such that $u_i(A)$ is bounded for every $i\in I$ form a bornology on $X$. It is the coarsest bornology on $X$ for which all maps $u_i$ are bornologous, and it is called the *initial bornology* for the family $(u_i)_{i\in I}$.
1. Let $X$ carry the initial bornology. A map $v\colon Y\to X$ from a bornological set $Y$ is bornologous if and only if $u_i\circ v$ is bornologous for every $i\in I$. The initial bornology is the only bornology on $X$ with this property for all $Y$ and $v$.
1. Let $\mathcal{B}_i$ be a base of the bornology of $X_i$ for every $i\in I$. The sets $\bigcap_{i\in I}u_i^{-1}(B_i)$, where $B_i\in\mathcal{B}_i$ for every $i\in I$, form a base of the initial bornology.
1. If the family consists of one map $u\colon X\to X'$, then a subset of $X$ is cobounded for the initial bornology if and only if it contains $u^{-1}(C)$ for some cobounded set $C\subseteq X'$.

:::

:::{prf:proof}
(1) We have $u_i(\emptyset)=\emptyset$, $u_i(\{x\})=\{u_i(x)\}$, and $u_i(A\cup B)=u_i(A)\cup u_i(B)$, and $A\subseteq B$ implies $u_i(A)\subseteq u_i(B)$. So these sets form a bornology. All maps $u_i$ are bornologous for it, and it contains every bornology with this property.

(2) If $B\subseteq Y$ is bounded, then $v(B)$ is bounded if and only if $u_i(v(B))$ is bounded for every $i$. This proves the first claim. Let $X_1$ and $X_2$ be the set $X$ with two bornologies that have the property. As the identity map of $X_1$ is bornologous, the maps $u_i$ are bornologous on $X_1$. By the property of the bornology of $X_2$ the identity map $X_1\to X_2$ is bornologous. In the same way the identity map $X_2\to X_1$ is bornologous, and hence the two
bornologies are equal.

(3) Let $B=\bigcap_{i\in I}u_i^{-1}(B_i)$ be a set of this form. Since $u_i(B)\subseteq B_i$ for every $i$, it is bounded. If $A\subseteq X$ is bounded, choose for every $i$ a set $B_i\in\mathcal{B}_i$ with $u_i(A)\subseteq B_i$. Then $A\subseteq\bigcap_{i\in I}u_i^{-1}(B_i)$.

(4) The map $u$ is bornologous, so the condition is necessary by {prf:ref}`prop-bornologous-maps`(3). If $C\subseteq X'$ is cobounded, then $u$ maps $X\setminus u^{-1}(C)=u^{-1}(X'\setminus C)$ into the bounded set $X'\setminus C$, and so $u^{-1}(C)$ is cobounded.
:::

:::{prf:definition} Induced bornology, product bornology
:label: def-product-bornology

Let $X$ be a bornological set and $Y\subseteq X$. The *induced bornology* on $Y$ is the initial bornology for the inclusion map $Y\to X$. Let $(X_i)_{i\in I}$ be a family of bornological sets. The *product bornology* on $\prod_{i\in I}X_i$ is the initial bornology for the projections $\mathrm{pr}_i$. Subsets and products of bornological sets carry these bornologies, unless others are specified.
:::

:::{prf:proposition} Bounded sets in subspaces and products
:label: prop-bornological-products

1. Let $Y$ be a subset of a bornological set $X$, with the induced bornology. A subset of $Y$ is bounded in $Y$ if and only if it is bounded in $X$. In particular the bornological set $Y$ is bounded if and only if $Y$ is a bounded subset of $X$. If $\mathcal{B}_0$ is a base of the bornology of $X$, then the sets $B\cap Y$ with $B\in\mathcal{B}_0$ form a base of the induced bornology.
1. Let $X=\prod_{i\in I}X_i$ be a product of bornological sets and $A\subseteq X$. The following are equivalent: $A$ is bounded; $\mathrm{pr}_i(A)$ is bounded for every $i\in I$; there are bounded sets $B_i\subseteq X_i$ with $A\subseteq\prod_{i\in I}B_i$.
1. Let $A_i\subseteq X_i$ for every $i\in I$. The set $\prod_{i\in I}A_i$ is bounded if and only if some $A_i$ is empty or all $A_i$ are bounded. In particular the product of a family of bounded bornological sets is bounded.
1. If $I$ is finite and not empty and every $X_i$ is a pseudometric space, then the product bornology is the metric bornology of the maximum of the pseudometrics of the $X_i$.

:::

:::{prf:proof}
(1) and (2) follow from {prf:ref}`thm-initial-bornology`(1) and (3), since the sets $B_i=\mathrm{pr}_i(A)$ have the last property in (2) if they are bounded.

(3) If no $A_i$ is empty, then $\mathrm{pr}_i\bigl(\prod_{j\in I}A_j\bigr)=A_i$ for every $i$, and (2) applies. If some $A_i$ is empty, the product is empty.

(4) Let $d_i$ be the pseudometric of $X_i$ and $d(x,y)=\max_{i\in I}d_i(x_i,y_i)$. For a set $A\subseteq X$ and $C\in\mathbb{R}$ we have $d(x,y)\le C$ for all $x,y\in A$ if and only if $d_i(s,t)\le C$ for all $i\in I$ and $s,t\in\mathrm{pr}_i(A)$. As $I$ is finite, $A$ is bounded for $d$ if and only if every $\mathrm{pr}_i(A)$ is bounded.
:::

(sec-metrizable-bornologies)=
## Metrizable bornologies

:::{prf:proposition} Characteristic functions of a bornology
:label: prop-bornology-characteristic-function

Let $X$ be a topological space with a bornology. We consider the following conditions.

1. There is a continuous function $f\colon X\to[0,\infty)$ such that a set $A\subseteq X$ is bounded if and only if there is $c\in\mathbb{R}$ with $f(x)\le c$ for all $x\in A$.
1. The bornology has a countable base, and for every bounded set $B\subseteq X$ there is a bounded set $C\subseteq X$ with $\overline{B}\subseteq\operatorname{int}(C)$.

Then (1) implies (2), and if $X$ is normal, (2) implies (1).
:::

:::{prf:proof}
Let $f$ be a function as in (1), and for $n\in\mathbb{N}$ let $D_n=\{x\in X:f(x)\le n\}$. These sets are bounded, and every bounded set is contained in one of them. So they form a countable base. If $B\subseteq D_n$, then
$$
\overline{B}\subseteq D_n\subseteq\{x\in X:f(x)<n+1\}\subseteq D_{n+1},
$$
because $D_n$ is closed. The third set is open, and hence $\overline{B}\subseteq\operatorname{int}(D_{n+1})$.

Let (2) hold and let $X$ be normal. Let $(C_n)_{n\in\mathbb{N}}$ be a sequence whose terms form a base of the bornology. Put $D_0=\emptyset$ and choose recursively bounded sets $D_{n+1}$ with $\overline{D_n\cup C_n}\subseteq\operatorname{int}(D_{n+1})$. The sequence $(D_n)$ is increasing, and every bounded set is contained in some $C_n$, and hence in $D_{n+1}$. Since the sets $\{x\}$ are bounded, $X$ is the union of the open sets $\operatorname{int}(D_n)$.

For every $n$ the closed sets $\overline{D_n}$ and $X\setminus\operatorname{int}(D_{n+1})$ are disjoint. By {prf:ref}`thm-urysohn-lemma` there is a continuous function $f_n\colon X\to[0,1]$ that is $0$ on the first and $1$ on the second set. Let $m\in\mathbb{N}$. If $n\ge m$, then $f_n$ is $0$ on $D_m$. So on $D_m$ the sum $f=\sum_{n\in\mathbb{N}}f_n$ is equal to $f_0+\dots+f_{m-1}$, and in particular $f\le m$ there. Therefore $f$ is a function $X\to[0,\infty)$, it is
continuous on each of the open sets $\operatorname{int}(D_m)$, and hence it is continuous. It is bounded above on every bounded set.

If $x\in X\setminus D_m$, then $x\notin\operatorname{int}(D_{n+1})$ for all $n<m$, and hence $f(x)\ge f_0(x)+\dots+f_{m-1}(x)=m$. So if $c\in\mathbb{R}$ and $f(x)\le c$ for all $x\in A$, then $A\subseteq D_m$ for every natural number $m>c$, and $A$ is bounded.
:::

:::{prf:theorem} Metrizable bornologies
:label: thm-metrizable-bornologies

Let $X$ be a pseudometrizable topological space with a bornology. The following are equivalent.

1. There is a pseudometric on $X$ that is compatible with the topology and whose metric bornology is the bornology of $X$.
1. The bornology of $X$ has a countable base, and for every bounded set $B\subseteq X$ there is a bounded set $C\subseteq X$ with $\overline{B}\subseteq\operatorname{int}(C)$.

If they hold and $X$ is metrizable, there is a metric with the properties in (1).
:::

:::{prf:proof}
We may assume that $X$ is not empty. Let $d$ be a pseudometric as in (1) and $a\in X$. The function $f(x)=d(a,x)$ is continuous ({prf:ref}`prop-lipschitz-maps`), and a set $A\subseteq X$ is bounded if and only if $f$ is bounded above on $A$. So (2) holds by {prf:ref}`prop-bornology-characteristic-function`.

Let (2) hold and let $d_0$ be a compatible pseudometric on $X$, and a metric if $X$ is metrizable. The space $X$ is normal by {prf:ref}`thm-metric-perfectly-normal`. Let $f$ be a function as in {prf:ref}`prop-bornology-characteristic-function`, and put
$$
d(x,y)=\min(d_0(x,y),1)+|f(x)-f(y)|\qquad(x,y\in X).
$$
Both summands are pseudometrics, so $d$ is a pseudometric, and it is a metric if $d_0$ is one. For $x\in X$ and $0<r\le1$ the ball $B(x,r)$ of $d$ is contained in the ball of $d_0$ with the same centre and radius. Conversely, let $x\in X$ and $r>0$. As $f$ is continuous, there is $s\in(0,\frac r2]$ such that $|f(x)-f(y)|<\frac r2$ for all $y\in X$ with $d_0(x,y)<s$, and then $d(x,y)<r$ for these $y$. So $d$ and $d_0$ define the same topology.

If $d(x,y)\le c$ for all $x,y\in A$, then $f$ is bounded above on $A$, and hence $A$ belongs to the bornology of $X$. Conversely, if $A$ belongs to the bornology of $X$, there is $c$ with $0\le f\le c$ on $A$, and hence $d(x,y)\le1+c$ for all $x,y\in A$.
:::

:::{prf:corollary} Bornologies with a countable base
:label: cor-countable-base-metric

A bornology on a set $X$ is the metric bornology of a metric on $X$ if and only if it has a countable base.
:::

:::{prf:proof}
The metric bornology of a metric space has a countable base by {prf:ref}`ex-bornologies`(2); if $X$ is empty, this is clear. Conversely, let the bornology have a countable base. We give $X$ the discrete topology, which is metrizable. Then $\overline{B}=B=\operatorname{int}(B)$ for every $B\subseteq X$, and {prf:ref}`thm-metrizable-bornologies` applies.
:::

:::{prf:corollary} Compatible proper metrics
:label: cor-compatible-proper-metric

Let $X$ be a metrizable topological space. The following are equivalent.

1. There is a compatible metric on $X$ for which $X$ is a proper metric space.
1. The compact bornology of $X$ is the metric bornology of a compatible metric on $X$.
1. The space $X$ is locally compact and $\sigma$-compact.

:::

:::{prf:proof}
Let $d$ be a metric as in (1). Compact sets are bounded for $d$ by {prf:ref}`prop-bounded-sets`(4). Every bounded set is contained in a closed ball, which is compact. So (2) holds. Let $d$ be a metric as in (2). A closed ball of $d$ is bounded, so it is a closed subset of a compact set, and hence it is compact. This gives (1). Moreover (1) implies (3) by {prf:ref}`prop-proper-metric-spaces`(3).

Let (3) hold. By {prf:ref}`thm-locally-compact-sigma-compact` there are compact sets $K_n\subseteq X$, for $n\in\mathbb{N}$, with $K_n\subseteq\operatorname{int}(K_{n+1})$ for all $n$ and $X=\bigcup_{n\in\mathbb{N}}K_n$. By {prf:ref}`prop-compact-exhaustions`(3) every compact subset of $X$ is contained in some $K_n$. Hence the sets $K_n$ form a countable base of the compact bornology. The sets $K_n$ are closed, as $X$ is a Hausdorff space. So if $B\subseteq K_n$, then
$\overline{B}\subseteq K_n\subseteq\operatorname{int}(K_{n+1})$. Now (2) follows from {prf:ref}`thm-metrizable-bornologies`.
:::

:::{prf:example} Bornologies without a metric
:label: ex-bornologies-not-metrizable

1. The bornology of the finite subsets of a set $X$ has a countable base if and only if $X$ is countable. For if there is a countable base, then $X$ is the union of countably many finite sets, and if $X=\{x_n:n\in\mathbb{N}\}$, then the sets $\{x_0,\dots,x_n\}$ form a base. So on an uncountable set it is not the metric bornology of a metric.
1. The product bornology on $\mathbb{R}^{\mathbb{N}}$ has no countable base, although the metric bornology of $\mathbb{R}$ has one. Its bounded sets are the subsets of the sets $\prod_{n\in\mathbb{N}}[-a_n,a_n]$ with $a_n\ge0$. If $B_k\subseteq\prod_{n\in\mathbb{N}}[-a_{k,n},a_{k,n}]$ is bounded for every $k\in\mathbb{N}$, the point $x$ with $x_n=1+\max_{k\le n}a_{k,n}$ belongs to no set $B_k$, because $x_k>a_{k,k}$. So the bounded set $\{x\}$ is contained in no $B_k$.
   By {prf:ref}`prop-bounded-seminorms` the product bornology is the von Neumann bornology of $\mathbb{R}^{\mathbb{N}}$ with the product topology. This topology is metrizable, but no metric on $\mathbb{R}^{\mathbb{N}}$ has these bounded sets.
1. The compact bornology of the metrizable space $\mathbb{Q}$ is not the metric bornology of a compatible metric. This follows from {prf:ref}`cor-compatible-proper-metric`: the space $\mathbb{Q}$ is countable, and hence $\sigma$-compact, but it is not locally compact, because every nonempty open subset of $\mathbb{Q}$ contains a sequence that converges in $\mathbb{R}$ to an irrational number.

:::

(sec-bornological-groups)=
## Order bornologies and bornological groups

:::{prf:definition} Order bornology
:label: def-order-bornology

Let $X$ be a nonempty partially ordered set in which every two elements have an upper bound and a lower bound, for example a nonempty lattice. The subsets of $X$ that have an upper bound and a lower bound form a bornology on $X$, the *order bornology*. The intervals $[a,b]=\{x\in X:a\le x\le b\}$ with $a,b\in X$ and $a\le b$ form a base of it.
:::

:::{prf:proposition} Order bornologies
:label: prop-order-bornology

1. Let $X$ be a nonempty totally ordered set with the order bornology. A set $A\subseteq X$ is cobounded if and only if there are $a,b\in X$ such that $A$ contains all $x\in X$ with $x<a$ and all $x\in X$ with $x>b$.
1. If the totally ordered set $X$ has neither a greatest nor a least element, its cobounded filter is the intersection of the filters of sections of $X$ and of $X$ with the reverse order. If $X$ has a least element but no greatest element, its cobounded filter is the filter of sections of $X$.
1. Let $(X_i)_{i\in I}$ be a family of partially ordered sets as in {prf:ref}`def-order-bornology`. The order bornology of $\prod_{i\in I}X_i$ with the coordinatewise order is the product of the order bornologies.
1. The order bornologies of $\mathbb{R}$, $[0,\infty)$, $\mathbb{Z}$, $\mathbb{N}$, and $\mathbb{R}^n$ for $n\ge1$, where $\mathbb{R}^n$ has the coordinatewise order, are the metric bornologies.

:::

:::{prf:proof}
(1) The set $X\setminus A$ is bounded if and only if it is contained in an interval $[a,b]$ with $a\le b$, that is, if and only if $A$ contains all $x$ with $x<a$ or $x>b$. If $A$ has the property for $a$ and $b$ with $a>b$, it also has it for $b$ and $a$ in place of $a$ and $b$.

(2) Suppose that $X$ has no greatest element. Then a set contains $\{x\in X:x>b\}$ for some $b$ if and only if it contains $\{x\in X:x\ge c\}$ for some $c$: given $b$, take $c>b$, and given $c$, take $b=c$. The same holds for the reverse order if $X$ has no least element. So the first claim follows from (1). If $a$ is the least element, no $x$ satisfies $x<a$, and the second claim follows from (1) as well.

(3) A set $A\subseteq\prod_{i\in I}X_i$ has an upper bound if and only if $\mathrm{pr}_i(A)$ has an upper bound for every $i$, and the same holds for lower bounds. So the claim follows from {prf:ref}`prop-bornological-products`(2).

(4) A subset of an interval $[a,b]$ of $\mathbb{R}$ has diameter at most $b-a$. If $x\in A\subseteq\mathbb{R}$ and $A$ has diameter at most $c$, then $A\subseteq[x-c,x+c]$. This proves the claim for $\mathbb{R}$. For $X\in\{[0,\infty),\mathbb{Z},\mathbb{N}\}$, a nonempty subset of $X$ has an upper bound and a lower bound in $X$ if and only if it has such bounds in $\mathbb{R}$. For $\mathbb{R}^n$ the claim follows from (3), from {prf:ref}`prop-bornological-products`(4), and because the
euclidean metric and the maximum metric on $\mathbb{R}^n$ have the same bounded sets.
:::

:::{prf:definition} Bornological group
:label: def-bornological-group

Let $G$ be a group. A *group bornology* on $G$ is a bornology on $G$ for which the multiplication $G\times G\to G$, $(x,y)\mapsto xy$, and the inversion $G\to G$, $x\mapsto x^{-1}$, are bornologous. A *bornological group* is a group with a group bornology.
:::

For subsets $A$ and $B$ of a monoid we write $AB=\{ab:a\in A,\ b\in B\}$, and in a group we write $A^{-1}=\{a^{-1}:a\in A\}$.

:::{prf:proposition} Bornological groups
:label: prop-bornological-groups

Let $G$ be a group.

1. For a bornology on $G$ the following are equivalent: it is a group bornology; for all bounded sets $A,B\subseteq G$ the sets $AB$ and $A^{-1}$ are bounded; for all bounded sets $A,B\subseteq G$ the set $AB^{-1}$ is bounded.
1. Let $G$ be a bornological group and $g\in G$. The maps $x\mapsto gx$, $x\mapsto xg$, and $x\mapsto x^{-1}$ are bornological isomorphisms from $G$ onto $G$. So if $A\subseteq G$ is cobounded, then so are $gA$, $Ag$, and $A^{-1}$.
1. Let $d$ be a pseudometric on $G$ with $d(gx,gy)=d(x,y)$ for all $g,x,y\in G$. The metric bornology of $d$ is a group bornology. In particular the additive group of a normed space is a bornological group.
1. The finite subsets of $G$ form a group bornology. If $G$ is a topological group, the compact bornology is a group bornology. The von Neumann bornology of a topological vector space is a group bornology on its additive group.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-bornological-products`(2) every bounded subset of $G\times G$ is contained in a set $A\times B$ with bounded $A,B\subseteq G$, and these sets are bounded. So the first two conditions are equivalent, and they imply the third one. Let the third condition hold and let $A$ and $B$ be bounded. For $A=\{e\}$ it says that $B^{-1}$ is bounded, and then $AB=A(B^{-1})^{-1}$ is bounded.

(2) If $A$ is bounded, then so are $gA=\{g\}A$, $Ag=A\{g\}$, and $A^{-1}$. The inverses of the three maps are the translations by $g^{-1}$ and the inversion. The last claim holds because the maps are bijective.

(3) Put $\ell(x)=d(e,x)$ for $x\in G$. By {prf:ref}`prop-bounded-sets`(2) a set $A\subseteq G$ is bounded if and only if $\ell$ is bounded above on $A$. For $x,y\in G$ we have
$$
\ell(xy)\le d(e,x)+d(x,xy)=\ell(x)+\ell(y),\qquad \ell(x^{-1})=d(e,x^{-1})=d(x,e)=\ell(x).
$$
So the claim follows from (1). The metric of a normed space is invariant under translations.

(4) For finite sets the claim follows from (1). Let $G$ be a topological group, $K$ and $L$ compact subsets, $A\subseteq K$, and $B\subseteq L$. The set $AB^{-1}$ is contained in the image of the compact set $K\times L$ under the continuous map $(x,y)\mapsto xy^{-1}$, and this image is compact. For topological vector spaces the claim is {prf:ref}`prop-tvs-bounded-sets`(2).
:::

:::{prf:example} Bounded multiplications
:label: ex-bounded-multiplications

The multiplication of a monoid can be bornologous also when there are no inverses. Let $M$ be a monoid with a bornology for which the multiplication $M\times M\to M$ is bornologous. If $B\subseteq M$ is bounded and $n\in\mathbb{N}$, then $\{x^n:x\in B\}$ is bounded. This follows by induction on $n$, because the case $n=0$ is clear and $\{x^{n+1}:x\in B\}$ is contained in the product of the sets $\{x^n:x\in B\}$ and $B$. For example, let $R$ be a normed space over $\mathbb{F}$ with a bilinear and associative multiplication, a unit, and
$\|xy\|\le\|x\|\,\|y\|$ for all $x,y\in R$. If $\|x\|\le r$ for all $x\in A$ and $\|y\|\le s$ for all $y\in B$, then $\|z\|\le rs$ for all $z\in AB$. So the multiplication of $R$ is bornologous. This holds in particular for the multiplications of $\mathbb{R}$ and $\mathbb{C}$, and hence also for that of $[0,\infty)$.
:::

% history

Hu wrote in 1949 that Alexander had introduced the notion of boundedness into general topology in
1939, as a part of the definition of a topological space, and that nobody had taken it up since.
Hu separated the two notions: a *universe* is a topological space together with a family of
bounded sets that is closed under subsets and finite unions (Introduction and Section 1 of
{cite}`Hu1949`). It is not required there that the sets $\{x\}$ are bounded, so some statements of
Hu's paper have the additional hypothesis that every point has a bounded neighbourhood. The paper
shows that the bornology of a metrizable universe has the two properties in
{prf:ref}`thm-metrizable-bornologies`, constructs characteristic functions, and proves that a
normal universe with these properties, with bounded neighbourhoods, and with a countable base of
the topology is isomorphic to a subset of a Hilbert space with its bounded sets (Theorems 10.2,
13.2, and 13.3 of {cite}`Hu1949`). Vroegrijk states the characterisation for metrizable spaces in
the form of {prf:ref}`thm-metrizable-bornologies`, and attributes it to Hu (Section 1 of
{cite}`Vroegrijk2009`).

Vaughan proved in 1937 that a Hausdorff space is homeomorphic to a metric space in which every
closed bounded set is compact if and only if it is locally compact and has a countable base, and
called such metric spaces totally complete (Theorem 2, p. 532 of {cite}`Vaughan1937`). For
metrizable spaces this is the equivalence of (1) and (3) in
{prf:ref}`cor-compatible-proper-metric`, because a locally compact metrizable space has a countable
base if and only if it is $\sigma$-compact. Williamson and Janos, who attribute the theorem to
Vaughan, call a metric for which every closed bounded set is compact a Heine–Borel metric. They
proved in 1987 that every $\sigma$-compact, locally compact, metrizable space has a compatible
metric of this kind, and remarked that the converse is obvious (p. 567 and Theorem 1, p. 568 of
{cite}`WilliamsonJanos1987`). If the given metric is complete, the new one can be chosen to
coincide with it near every point (Theorem 2, p. 568 of {cite}`WilliamsonJanos1987`). Condition (2)
of {prf:ref}`cor-compatible-proper-metric`, on the compact bornology, is in neither of the two
papers; the corollary is derived here from {prf:ref}`thm-metrizable-bornologies`.

In functional analysis the bounded sets of a topological vector space were defined by von Neumann
in 1935, and convergence with respect to bounded sets has been studied systematically by Mackey
since 1942 (Sections 1:3 and 1:4 of {cite}`HogbeNlend1977`). The book of Hogbe-Nlend treats
bornological vector spaces, in which the addition and the multiplication by scalars are
bornologous, and duality theories based on them. Group bornologies, and their relation to coarse
structures and uniformities, are surveyed by Protasov {cite:p}`Protasov2018`.

% formalisation-note

Bornologies are formalised in Mathlib, in the folder `Topology/Bornology` by Jireh Loreaux, Yury Kudryashov, Yaël Dillies, Kalle Kytölä, Johannes Hölzl, Mario Carneiro, and Jean Lo. A bornology is defined there by its cobounded filter, which must contain the cofinite filter, and {prf:ref}`prop-cobounded-filter` gives the translation. The order bornology is in the file `Topology/Order/Bornology.lean` by Yaël Dillies, and the compact and the von Neumann bornology are in files on compact sets and on locally convex spaces. The results on metrizable bornologies are
not in Mathlib.
