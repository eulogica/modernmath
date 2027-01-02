(sec-closed-groups-of-homeomorphisms-of-the-interval)=
# Complexity of closed groups of homeomorphisms of the interval

This page determines the Borel complexity of the following equivalence relation for several classes of groups: two closed groups of increasing homeomorphisms of the interval are equivalent if an increasing homeomorphism conjugates one onto the other. It also determines the complexity of some properties of the normaliser and of the closed derived series of such a group. The results are then transferred to the closed groups of homeomorphisms of the pseudo-arc that lie between the stabiliser of a point and its rooted-chain kernel, where the relation is isomorphism of abstract groups.

This page contains

1. the standard Borel space of the closed subgroups of a Polish group ({prf:ref}`prop-borel-dense-sequences` and {prf:ref}`prop-space-of-closed-subgroups`), the orbitals and the moving intervals of a group of homeomorphisms ({prf:ref}`def-orbitals-and-moving-intervals`), and lemmas on families of intervals in a prescribed order;
2. the classification of the infinite cyclic subgroups, for which conjugacy is as complicated as isomorphism of countable graphs ({prf:ref}`thm-cyclic-groups-of-interval-homeomorphisms`);
3. the theorem that the closed groups isomorphic to a power of the group of all increasing homeomorphisms act diagonally on blocks of intervals, and their classification ({prf:ref}`thm-powers-of-the-interval-group`);
4. the classification of the closed groups that have a base of neighbourhoods of the identity consisting of open Roelcke precompact subgroups, in particular of the discrete groups, and of the closed groups isomorphic to a given countable group ({prf:ref}`thm-locally-roelcke-precompact-interval-groups` and {prf:ref}`thm-countable-interval-groups`);
5. the classification of the closed groups with countably many orbitals, in particular of the closed abelian groups and of the closed groups without crossed elements ({prf:ref}`thm-interval-groups-with-countably-many-orbitals`);
6. complete coanalytic sets: the groups that are equal to their normaliser, the groups $\Gamma$ with normaliser $N$ such that $N/\Gamma$ is solvable, and the groups whose closed derived series reaches the trivial group ({prf:ref}`thm-self-normalising-interval-groups`, {prf:ref}`thm-solvable-normaliser-quotients`, and {prf:ref}`thm-closed-derived-series-interval-groups`);
7. the consequences for the groups of homeomorphisms of the pseudo-arc ({prf:ref}`thm-complexity-above-the-rooted-chain-kernel`).

In this page $I$ is the interval $[0,1]$, and $Q=\mathrm{Homeo}_+(I)$ is the group of increasing homeomorphisms of $I$ with the topology of uniform convergence, a Polish group ({prf:ref}`def-homeomorphism-group`). More generally, $\mathrm{Homeo}_+(J)$ is the group of increasing homeomorphisms of an interval $J$ onto itself. For an open interval $J=(a,b)$ with $0\le a<b\le1$ an element of $\mathrm{Homeo}_+(J)$ extends to $[a,b]$, and $\mathrm{Homeo}_+(J)$ has the topology of uniform convergence. The identity map and the neutral element of a group are denoted by $1$, and $[g,h]=ghg^{-1}h^{-1}$.

The space $\mathrm{LO}$ of linear orders of $\mathbb{N}$ and its subset $\mathrm{WO}$ of well-orders are those of {prf:ref}`def-lo-wo`. Isomorphism of countable graphs means isomorphism on the class of graphs with the set of vertices $\mathbb{N}$.

We often describe a countable structure for a countable relational language by means of a countable set that is enumerated by Borel maps, possibly with repetitions or with finitely many elements. By choosing the first index of each element one obtains a structure whose domain is a subset $D$ of $\mathbb{N}$ that depends in a Borel way on the parameters. One can replace it by a structure with domain $\mathbb{N}$: the number $2n$ plays the role of $n\in D$, a new unary relation holds exactly at the numbers $2n$ with $n\in D$, and no other relation holds at tuples with other entries. Two structures are isomorphic if and only if the new ones are. So such a construction shows that an equivalence relation admits classification by countable structures ({prf:ref}`def-classifiable`), once it is known that equivalence corresponds to isomorphism. Since the class of countable graphs is Borel complete ({prf:ref}`thm-graphs-complete`), an equivalence relation admits classification by countable structures if and only if it is Borel reducible to isomorphism of countable graphs.

(sec-space-of-closed-subgroups)=
## The space of closed subgroups

For a Polish space $X$ let $F(X)$ be the Effros Borel space of closed subsets of $X$ ({prf:ref}`def-effros-borel`).

:::{prf:proposition} Borel dense sequences
:label: prop-borel-dense-sequences

Let $X$ be a Polish space. There are Borel maps $s_n\colon F(X)\setminus\{\emptyset\}\to X$, $n\in\mathbb{N}$, such that $\{s_n(F):n\in\mathbb{N}\}$ is a dense subset of $F$ for every nonempty closed set $F\subseteq X$.
:::

:::{prf:proof}
Let $d$ be a complete metric for $X$ and $(x_i)$ a dense sequence in $X$. For $k\in\mathbb{N}$ let $B_k(i)$ be the open ball with centre $x_i$ and radius $2^{-k}$. Let $i,k\in\mathbb{N}$, and let $F$ be a closed set with $F\cap B_k(i)\ne\emptyset$. Define $i_0=i$, and let $i_{m+1}$ be the least index with $F\cap B_{k+m}(i_m)\cap B_{k+m+1}(i_{m+1})\ne\emptyset$. Then $d(x_{i_m},x_{i_{m+1}})<2^{-k-m+1}$. So the points $x_{i_m}$ converge to a point $s_{i,k}(F)$ whose distance from $x_i$ is at most $2^{-k+2}$. Since the distance of $x_{i_m}$ from $F$ is less than $2^{-k-m}$, we have $s_{i,k}(F)\in F$. If $F$ is not empty and $F\cap B_k(i)=\emptyset$, let $s_{i,k}(F)=s_{j,0}(F)$, where $j$ is the least index with $F\cap B_0(j)\ne\emptyset$. Each index $i_m$ is a Borel function of $F$, because it is determined by the open sets that $F$ meets. So $s_{i,k}$ is a limit of Borel maps, hence Borel. If $x\in F$ and $k\in\mathbb{N}$, there is $i$ with $x\in B_k(i)$, and then $d(s_{i,k}(F),x)<2^{-k}+2^{-k+2}$. So the points $s_{i,k}(F)$ are dense in $F$.
:::

:::{prf:proposition} The space of closed subgroups
:label: prop-space-of-closed-subgroups

Let $G$ be a Polish group, $\mathrm{Sub}(G)\subseteq F(G)$ the set of closed subgroups of $G$, and $(s_n)$ a sequence of maps as in {prf:ref}`prop-borel-dense-sequences` for $X=G$.

1. The set $\{(F,x)\in F(G)\times G:x\in F\}$ is Borel, and $\mathrm{Sub}(G)$ is a Borel subset of $F(G)$, hence a standard Borel space. The set of pairs $(\Gamma,\Delta)$ of closed subgroups with $\Gamma\subseteq\Delta$ is Borel.
2. Let $Z$ be a standard Borel space, let $f_n\colon Z\to G$ be Borel maps, and let $\Gamma_z$ be the closure of $\{f_n(z):n\in\mathbb{N}\}$. Then $z\mapsto\Gamma_z$ is a Borel map from $Z$ to $F(G)$. If $\langle f_n(z):n\in\mathbb{N}\rangle$ is the subgroup that is generated by the elements $f_n(z)$, then $z\mapsto\overline{\langle f_n(z):n\in\mathbb{N}\rangle}$ is a Borel map from $Z$ to $\mathrm{Sub}(G)$.
3. With the action $(g,\Gamma)\mapsto g\Gamma g^{-1}$ the space $\mathrm{Sub}(G)$ is a Borel $G$-space. So the relation of conjugacy on $\mathrm{Sub}(G)$ is analytic and its classes are Borel. The set of pairs $(\Gamma,g)$ with $g\Gamma g^{-1}=\Gamma$ is Borel.
4. The set of the discrete closed subgroups and the set of the abelian closed subgroups of $G$ are Borel. If $\Gamma$ is discrete, then $\Gamma=\{s_n(\Gamma):n\in\mathbb{N}\}$.
:::

:::{prf:proof}
Let $\mathcal{U}$ be a countable base of the topology of $G$.

(1) We have $x\notin F$ if and only if there is $U\in\mathcal{U}$ with $x\in U$ and $F\cap U=\emptyset$. This gives the first claim. By continuity a nonempty closed set $F$ is a subgroup if and only if $s_m(F)^{-1}s_n(F)\in F$ for all $m,n\in\mathbb{N}$, and $\Gamma\subseteq\Delta$ if and only if $s_n(\Gamma)\in\Delta$ for all $n$. Borel subsets of standard Borel spaces are standard Borel spaces ({prf:ref}`cor-borel-subspace-standard`).

(2) For an open set $U$ we have $\Gamma_z\cap U\ne\emptyset$ if and only if $f_n(z)\in U$ for some $n$. For the second claim replace the sequence $(f_n)$ by the sequence of all products of the maps $f_n$ and $f_n^{-1}$.

(3) The set $g\Gamma g^{-1}$ is the closure of $\{gs_n(\Gamma)g^{-1}:n\in\mathbb{N}\}$, so the action is a Borel map by (2). Hence conjugacy is the image of a Borel set under a projection, so it is analytic ({prf:ref}`prop-analytic-closure`), and its classes are Borel by {prf:ref}`thm-miller`. The last claim follows, since equality is a Borel relation on $\mathrm{Sub}(G)$.

(4) The group $\Gamma$ is discrete if and only if there is $U\in\mathcal{U}$ with $1\in U$ and $\Gamma\cap(U\setminus\{1\})=\emptyset$. A dense subset of a discrete space is the whole space. The group $\Gamma$ is abelian if and only if $s_m(\Gamma)$ and $s_n(\Gamma)$ commute for all $m$ and $n$.
:::

(sec-families-of-intervals)=
## Families of intervals

:::{prf:definition} Orbitals and moving intervals
:label: def-orbitals-and-moving-intervals

Let $Q=\mathrm{Homeo}_+(I)$, and let $\Gamma$ be a subgroup of $Q$.

1. For a nonempty open interval $J\subseteq(0,1)$ let $\lambda_J$ be the increasing affine bijection from $(0,1)$ onto $J$.
2. The *orbitals* of an element $g$ of $Q$ are the components of the open set $\{x\in I:g(x)\ne x\}$. The *orbitals* of $\Gamma$ are the orbitals of its elements.
3. Let $\mathrm{Fix}(\Gamma)$ be the set of the points of $I$ that are fixed by all elements of $\Gamma$. The *moving intervals* of $\Gamma$ are the components of $I\setminus\mathrm{Fix}(\Gamma)$.
4. The group $\Gamma$ has *crossed elements* if there are $f,g\in\Gamma$ and an orbital $(a,b)$ of $f$ such that $g(a)\in(a,b)$ or $g(b)\in(a,b)$.
:::

If $J$ is an orbital of $g\in Q$, then $g(J)=J$, and either $g(x)>x$ for all $x\in J$ or $g(x)<x$ for all $x\in J$. The set $\mathrm{Fix}(\Gamma)$ is closed, and it contains $0$ and $1$. Every element of $\Gamma$ maps every moving interval of $\Gamma$ onto itself. If $\Gamma$ is cyclic with generator $g$, the moving intervals of $\Gamma$ are the orbitals of $g$. In general a moving interval need not be an orbital: the group of all elements of $Q$ that are the identity near $0$ and near $1$ has the moving interval $(0,1)$, which is not an orbital of this group. For $q\in Q$ the moving intervals of $q\Gamma q^{-1}$ are the images of those of $\Gamma$ under $q$.

:::{prf:lemma} Maps on dense sets
:label: lem-increasing-maps-on-dense-sets

Let $Q=\mathrm{Homeo}_+(I)$.

1. Let $D$ and $E$ be dense subsets of $I$. Every increasing bijection from $D$ onto $E$ has exactly one extension to an element of $Q$.
2. Let $D$ be a dense subset of $I$, $q\in Q$, and $V$ a neighbourhood of $q$ in $Q$. There are a finite set $E\subseteq D$ and $\varepsilon>0$ such that every $r\in Q$ with $|r(x)-q(x)|<\varepsilon$ for all $x\in E$ belongs to $V$.
3. A map $f$ from a measurable space $Z$ to $Q$ is measurable, with respect to the Borel sets of $Q$, if and only if the function $z\mapsto f(z)(x)$ is measurable for every $x\in I\cap\mathbb{Q}$.
:::

:::{prf:proof}
(1) Let $f\colon D\to E$ be an increasing bijection, and let $\hat f(x)=\sup(\{0\}\cup f(D\cap[0,x]))$ for $x\in I$. Then $\hat f$ extends $f$ and is nondecreasing, and it is strictly increasing because $D$ is dense and $f$ is strictly increasing. The image of $\hat f$ contains the dense set $E$, so $\hat f$ has no jumps and is continuous, and it maps $I$ onto $I$. Uniqueness is clear.

(2) Let $\varepsilon>0$ be such that $V$ contains all $r\in Q$ with $|r(x)-q(x)|<2\varepsilon$ for all $x\in I$. Choose a finite set $E\subseteq D$ such that $q$ varies by less than $\varepsilon$ on the closed interval between any two consecutive points of $E\cup\{0,1\}$. If $|r(x)-q(x)|<\varepsilon$ for $x\in E$, and $x$ lies between the consecutive points $e$ and $e'$ of $E\cup\{0,1\}$, then $r(x)\le r(e')<q(e')+\varepsilon<q(x)+2\varepsilon$, and similarly $r(x)>q(x)-2\varepsilon$.

(3) By (2), with $D=I\cap\mathbb{Q}$, the sets $\{r\in Q:a_x<r(x)<b_x\text{ for all }x\in E\}$, where $E\subseteq I\cap\mathbb{Q}$ is finite and $a_x$ and $b_x$ are rational, form a countable base of the topology of $Q$.
:::

:::{prf:lemma} Pasting on disjoint intervals
:label: lem-pasting-on-disjoint-intervals

Let $(J_i)_{i\in M}$ be a countable family of pairwise disjoint nonempty open subintervals of $(0,1)$. For $g_i\in\mathrm{Homeo}_+(J_i)$, $i\in M$, let $g\colon I\to I$ be the map that agrees with $g_i$ on $J_i$ for every $i\in M$ and with the identity elsewhere. Then $g\in Q$, and $(g_i)_{i\in M}\mapsto g$ is an isomorphism of topological groups from $\prod_{i\in M}\mathrm{Homeo}_+(J_i)$ onto the closed subgroup of all elements of $Q$ that are the identity outside $\bigcup_{i\in M}J_i$. We say that $g$ is obtained by *pasting* the maps $g_i$.
:::

:::{prf:proof}
The map $g$ is an increasing bijection of $I$, hence a homeomorphism. An element of $Q$ that is the identity outside the union of the intervals $J_i$ fixes their end points, so it maps each $J_i$ onto itself. This gives the bijection, which is an isomorphism of groups. Its inverse is continuous, because the restriction to $J_i$ is continuous. For $\varepsilon>0$ only finitely many intervals $J_i$ have length at least $\varepsilon$. On the other ones two elements of the image differ by less than $\varepsilon$. So the isomorphism is continuous.
:::

Linear orders of $\mathbb{N}$ give families of intervals as follows.

:::{prf:lemma} Intervals in a prescribed order
:label: lem-intervals-in-a-prescribed-order

For $A\in\mathrm{LO}$ and $i\in\mathbb{N}$ let $a_i$ be the sum of the numbers $2^{-j-1}$ with $j<_Ai$, and let $J_i(A)=(a_i,a_i+2^{-i-1})$.

1. The intervals $J_i(A)$ are pairwise disjoint, $J_i(A)$ lies to the left of $J_j(A)$ if and only if $i<_Aj$, and their union is dense in $I$.
2. Let $A,A'\in\mathrm{LO}$. For every isomorphism $f$ from $A$ onto $A'$ there is exactly one $q_f\in Q$ that maps $J_i(A)$ onto $J_{f(i)}(A')$ by an affine map for every $i\in\mathbb{N}$. Conversely, if $q\in Q$ maps the set of the intervals $J_i(A)$ onto the set of the intervals $J_i(A')$, then there is an isomorphism $f$ from $A$ onto $A'$ with $q(J_i(A))=J_{f(i)}(A')$ for all $i$.
3. For $(g_i)\in Q^{\mathbb{N}}$ let $\pi(A,(g_i))\in Q$ be obtained by pasting the maps $\lambda_{J}g_i\lambda_{J}^{-1}$ on the intervals $J=J_i(A)$. Then $\pi\colon\mathrm{LO}\times Q^{\mathbb{N}}\to Q$ is a Borel map. If $f$ is an isomorphism from $A$ onto $A'$, then $q_f\,\pi(A,(g_i))\,q_f^{-1}=\pi(A',(g_{f^{-1}(i)}))$.
:::

:::{prf:proof}
(1) If $i<_Aj$, then $a_i+2^{-i-1}\le a_j$. The sum of the lengths of the intervals is $1$, so the complement of their union has measure $0$, and the union is dense.

(2) The affine maps $J_i(A)\to J_{f(i)}(A')$ form an increasing bijection between dense subsets of $I$, and {prf:ref}`lem-increasing-maps-on-dense-sets`(1) gives $q_f$. The second claim follows from (1).

(3) The numbers $a_i$ are Borel functions of $A$. For a rational number $x$ the value of $\pi(A,(g_i))$ at $x$ is $x$ if $x$ does not belong to any $J_i(A)$, and it is $\lambda_Jg_i\lambda_J^{-1}(x)$ if $x\in J=J_i(A)$. So $\pi$ is Borel by {prf:ref}`lem-increasing-maps-on-dense-sets`(3). The last formula holds because $q_f\lambda_{J_i(A)}=\lambda_{J_{f(i)}(A')}$.
:::

:::{prf:lemma} Moving and fixed intervals
:label: lem-moving-and-fixed-intervals

For $\Gamma\in\mathrm{Sub}(Q)$ let the fixed intervals of $\Gamma$ be the components of the interior of $\mathrm{Fix}(\Gamma)$ in $(0,1)$.

1. The set of all $(\Gamma,a,b)\in\mathrm{Sub}(Q)\times I^2$ such that $a<b$ and $(a,b)$ is a moving interval of $\Gamma$ is Borel. So is the set of all $(\Gamma,a,b)$ such that $a<b$ and $(a,b)$ is a fixed interval of $\Gamma$.
2. For every rational number $p\in(0,1)$ the set of all $\Gamma\in\mathrm{Sub}(Q)$ such that $p$ belongs to a moving interval of $\Gamma$ is Borel, and on this set the end points of this interval are Borel functions of $\Gamma$. The same holds for fixed intervals.
3. The union of all moving intervals and fixed intervals of $\Gamma$ is dense in $I$.
:::

:::{prf:proof}
(1) Let $(s_n)$ be as in {prf:ref}`prop-borel-dense-sequences` for $X=Q$. Then $\mathrm{Fix}(\Gamma)$ is the set of the common fixed points of the maps $s_n(\Gamma)$. Let $c<d$ in $I$. By compactness $[c,d]$ contains a point of $\mathrm{Fix}(\Gamma)$ if and only if, for every $m\in\mathbb{N}$, the minimum of the function $\max_{n\le m}|s_n(\Gamma)(x)-x|$ on $[c,d]$ is $0$, that is, its infimum over the rational points of $(c,d)$ is $0$. This is a Borel condition on $(\Gamma,c,d)$. Now $(a,b)$ is a moving interval if and only if $a$ and $b$ are fixed by all $s_n(\Gamma)$ and $[a+1/k,b-1/k]$ contains no point of $\mathrm{Fix}(\Gamma)$ for all $k>2/(b-a)$. Further, $(a,b)$ is a fixed interval if and only if all maps $s_n(\Gamma)$ fix all rational points of $(a,b)$ and this is false for all intervals $(a-1/k,b)$ and $(a,b+1/k)$, with $k\ge1$, that are contained in $(0,1)$. These are Borel conditions.

(2) The set of all $(\Gamma,a,b)$ as in (1) with $a<p<b$ is Borel, and it contains at most one triple for each $\Gamma$. So the claim follows from {prf:ref}`thm-lusin-souslin`, applied to the projection to $\mathrm{Sub}(Q)$.

(3) The complement of the union of the two families in $(0,1)$ is contained in the boundary of the closed set $\mathrm{Fix}(\Gamma)$, which has empty interior.
:::

By (2), a condition that refers to all moving intervals of $\Gamma$, or to the existence of a moving interval, is a condition on countably many Borel functions of $\Gamma$. We use this without further mention.

(sec-cyclic-interval-groups)=
## Infinite cyclic groups

:::{prf:definition} Complete analytic and complete coanalytic sets
:label: def-complete-analytic-standard-borel

A subset $C$ of a standard Borel space $Y$ is *complete analytic* if it is analytic and for every analytic subset $B$ of a standard Borel space $X$ there is a Borel map $f\colon X\to Y$ with $f^{-1}(C)=B$. It is *complete coanalytic* if $Y\setminus C$ is complete analytic.
:::

By {prf:ref}`cor-sets-to-which-ill-founded-trees-reduce` and {prf:ref}`thm-trees-with-a-branch-are-complete-analytic` this agrees with {prf:ref}`def-complete-set` for every Polish topology that generates the Borel sets of $Y$. In particular a complete coanalytic set is not analytic.

We use two constructions with linear orders. The first one expresses the completeness of the set of ill-founded trees in terms of orders.

:::{prf:lemma} Well-orders and completeness
:label: lem-well-orders-and-completeness

1. There is a Borel map $T\mapsto L_T$ from the space $\mathrm{Tr}$ of trees on $\mathbb{N}$ to $\mathrm{LO}$ such that $T$ is ill-founded if and only if $L_T\notin\mathrm{WO}$.
2. Let $C$ be a coanalytic subset of a standard Borel space $Y$, and suppose that there is a Borel map $f\colon\mathrm{LO}\to Y$ with $f^{-1}(C)=\mathrm{WO}$. Then $C$ is complete coanalytic.
:::

:::{prf:proof}
(1) For different finite sequences $s$ and $t$ in $\mathbb{N}$ let $s<t$ if $s$ properly extends $t$, or if $s(k)<t(k)$ for the least $k$ with $s(k)\ne t(k)$. This is a linear order, in which the empty sequence is the greatest element. For a tree $T$ order the countable set $\mathbb{N}^{<\mathbb{N}}$ of finite sequences as follows: first come the elements of $T$ with the order $<$, and then the other sequences, in the order of a fixed enumeration of $\mathbb{N}^{<\mathbb{N}}$. A fixed bijection between $\mathbb{N}$ and $\mathbb{N}^{<\mathbb{N}}$ turns this into an element $L_T$ of $\mathrm{LO}$ that depends in a Borel way on $T$. It is a well-order if and only if $(T,<)$ is one.

If $T$ has an infinite branch $b$, then the initial segments of $b$ form an infinite strictly decreasing sequence in $(T,<)$. Conversely, let $t_0>t_1>\dots$ be a sequence in $T$. We show by induction on $k$ that for all large $n$ the sequence $t_n$ has length at least $k$ and $t_n|_k$ is constant. For $k=0$ there is nothing to prove. Let $t_n|_k=u$ for all $n\ge n_0$. Since $u$ is the greatest of the sequences that extend $u$, the sequences $t_n$ with $n>n_0$ have length at least $k+1$, and the numbers $t_n(k)$ do not increase for $n>n_0$. So they are constant for large $n$. The constant values form an infinite branch of $T$.

(2) Let $B$ be an analytic subset of a standard Borel space $X$. By {prf:ref}`thm-trees-with-a-branch-are-complete-analytic`(2) there is a Borel map $g\colon X\to\mathrm{Tr}$ such that $x\in B$ if and only if $g(x)$ is ill-founded. Then $x\in B$ if and only if $f(L_{g(x)})\notin C$.
:::

:::{prf:lemma} The orders $\omega^L$
:label: lem-powers-of-omega-over-linear-orders

For a linear order $L$ let $\omega^L$ be the set of all functions $f\colon L\to\mathbb{N}$ with $f(l)=0$ for all but finitely many $l\in L$, ordered by $f<g$ if $f(l)<g(l)$ for the greatest $l$ with $f(l)\ne g(l)$. For linear orders $B$ and $C$ let $B+C$ be the order in which a copy of $B$ is followed by a copy of $C$.

1. There is a Borel map $L\mapsto A(L)$ from $\mathrm{LO}$ to $\mathrm{LO}$ such that $A(L)$ is isomorphic to $\omega^L$ for every $L\in\mathrm{LO}$.
2. If $L\in\mathrm{WO}$, then $\omega^L$ is a well-order. So its only automorphism is the identity, and it is not isomorphic to $\omega^L+\omega^L$.
3. If $L\in\mathrm{LO}\setminus\mathrm{WO}$, there is a nonempty well-order $B$ such that $\omega^L$ is isomorphic to the product $(1+\mathbb{Q})\times B$ with the lexicographic order, in which the first coordinate is compared first. So $\omega^L$ is isomorphic to $\omega^L+\omega^L$, it contains a subset that is isomorphic to $\mathbb{Q}$, and its group of automorphisms has a subgroup isomorphic to the group $\mathrm{Aut}(\mathbb{Q},<)$.
:::

:::{prf:proof}
(1) Fix a bijection between $\mathbb{N}$ and the countable set of functions $\mathbb{N}\to\mathbb{N}$ with finite support. The comparison of two functions depends on the order of finitely many elements.

(2) More generally, let $L$ be any well-order, and suppose that $\omega^L$ has an infinite strictly decreasing sequence $(f_n)$. All $f_n$ are different from $0$. Let $l_n$ be the greatest element with $f_n(l_n)\ne0$. The sequence $(l_n)$ does not increase, so it is eventually constant. Choose the sequence $(f_n)$ such that its eventual value $l$ is the least possible. The values $f_n(l)$ do not increase for large $n$, so they are constant for $n\ge n_0$. Replace the value of $f_n$ at $l$ by $0$ for $n\ge n_0$. The new functions form an infinite strictly decreasing sequence, and they vanish at all elements that are not less than $l$, which contradicts the choice of $l$. So $\omega^L$ is a well-order. The identity is the only automorphism of a well-order, and a nonempty well-order is not isomorphic to a proper initial segment of itself. Since $\omega^L$ is isomorphic to a proper initial segment of $\omega^L+\omega^L$, these two orders are not isomorphic.

(3) Let $W$ be the union of all initial segments of $L$ that are well-ordered. It is the largest one, and $L_1=L\setminus W$ is not empty. It has no least element $l$, since otherwise $W\cup\{l\}$ would be a well-ordered initial segment. Restricting functions to $L_1$ and to $W$ gives an isomorphism of $\omega^L$ with the lexicographic product $\omega^{L_1}\times\omega^{W}$, because a difference in $L_1$ is decisive. The order $B=\omega^W$ is a nonempty well-order by the proof of (2).

The constant function $0$ is the least element of the countable order $\omega^{L_1}$. There is no greatest element, because one can increase the value of a function at a point. Let $f<g$ in $\omega^{L_1}$, and let $l$ be the greatest element with $f(l)\ne g(l)$. Choose $l'<l$ in $L_1$, and let $h$ agree with $f$ except that $h(l')=f(l')+1$. Then $f<h<g$. So $\omega^{L_1}\setminus\{0\}$ is a nonempty countable order without end points in which there is an element between any two elements. By {prf:ref}`thm-cantor` it is isomorphic to $\mathbb{Q}$, and $\omega^{L_1}$ is isomorphic to $1+\mathbb{Q}$. By the same theorem $\mathbb{Q}+1+\mathbb{Q}$ is isomorphic to $\mathbb{Q}$, so $(1+\mathbb{Q})+(1+\mathbb{Q})$ is isomorphic to $1+\mathbb{Q}$, and the lexicographic product has the same property. An automorphism of $\mathbb{Q}$ extends to $1+\mathbb{Q}$ and acts on the first coordinate of $(1+\mathbb{Q})\times B$. The pairs $(x,b)$, where $x\in\mathbb{Q}$ and $b$ is the least element of $B$, form a copy of $\mathbb{Q}$.
:::

:::{prf:theorem} Infinite cyclic groups
:label: thm-cyclic-groups-of-interval-homeomorphisms

Let $Q=\mathrm{Homeo}_+(I)$.

1. For every $f\in Q$ with $f\ne1$ the group $\langle f\rangle$ is infinite cyclic, discrete, and closed in $Q$. The set $\mathcal{Z}$ of all infinite cyclic closed subgroups of $Q$ is a Borel subset of $\mathrm{Sub}(Q)$.
2. Conjugacy by elements of $Q$ on $\mathcal{Z}$ is Borel bireducible with isomorphism of countable graphs.
3. The set of all pairs $(\Gamma,\Delta)\in\mathcal{Z}\times\mathcal{Z}$ such that $\Gamma$ and $\Delta$ are conjugate is complete analytic.
:::

:::{prf:proof}
(1) Let $x$ be a point with $f(x)\ne x$, and let $J$ be the orbital of $f$ that contains $x$. The sequence $(f^n(x))_{n\in\mathbb{Z}}$ is strictly monotone and accumulates only at the end points of $J$, which are fixed by $f$. So $\langle f\rangle$ is infinite, and $f^n=1$ if and only if $f^n(x)=x$, which shows that $\langle f\rangle$ is discrete. Let $f^{n_k}\to g\in Q$. Then $g$ fixes the end points of $J$, so $f^{n_k}(x)$ converges to $g(x)\in J$. So $n_k$ is constant for large $k$, and $g\in\langle f\rangle$. Let $(s_n)$ be as in {prf:ref}`prop-borel-dense-sequences` for $X=Q$. A closed group $\Gamma$ belongs to $\mathcal{Z}$ if and only if there is $n$ with $s_n(\Gamma)\ne1$ such that every $s_m(\Gamma)$ is a power of $s_n(\Gamma)$: if this holds, then $\Gamma\subseteq\langle s_n(\Gamma)\rangle$, because the latter group is closed, and conversely a discrete group $\Gamma$ is equal to $\{s_n(\Gamma):n\in\mathbb{N}\}$. So $\mathcal{Z}$ is Borel, and the least such $n$ gives a Borel map $c\colon\mathcal{Z}\to Q$ such that $c(\Gamma)$ generates $\Gamma$.

(2) By {prf:ref}`thm-interval-homeomorphisms`(1) there are a countable language $L$ and a Borel map $\varphi\colon Q\to\mathrm{Mod}(L)$ such that $f$ and $f'$ are conjugate in $Q$ if and only if $\varphi(f)$ and $\varphi(f')$ are isomorphic. Let $L'$ be $L$ with an additional binary relation symbol $E$. For $\Gamma\in\mathcal{Z}$ with $f=c(\Gamma)$ let $\psi(\Gamma)$ be the disjoint union of $\varphi(f)$ and $\varphi(f^{-1})$, where $E$ is the equivalence relation whose two classes are these two structures. An isomorphism from $\psi(\langle f\rangle)$ onto $\psi(\langle f'\rangle)$ maps $\varphi(f)$ isomorphically onto $\varphi(f')$ or onto $\varphi(f'^{-1})$. So $f$ is conjugate to $f'$ or to $f'^{-1}$, and $\langle f\rangle$ and $\langle f'\rangle$ are conjugate. Conversely, if $q\langle f\rangle q^{-1}=\langle f'\rangle$, then $qfq^{-1}$ is $f'$ or $f'^{-1}$, and the two structures are isomorphic. So conjugacy on $\mathcal{Z}$ admits classification by countable structures.

For the other direction fix $\tau\in Q$ with $\tau(x)>x$ for $0<x<1$. For $A\in\mathrm{LO}$ let $g_A$ be the map $\pi(A,(\tau)_{i\in\mathbb{N}})$ of {prf:ref}`lem-intervals-in-a-prescribed-order`(3), and $\Gamma_A=\langle g_A\rangle\in\mathcal{Z}$. The map $A\mapsto\Gamma_A$ is Borel by {prf:ref}`prop-space-of-closed-subgroups`(2), and the moving intervals of $\Gamma_A$ are the intervals $J_i(A)$. If $f$ is an isomorphism from $A$ onto $A'$, then $q_fg_Aq_f^{-1}=g_{A'}$. If $q\Gamma_Aq^{-1}=\Gamma_{A'}$ with $q\in Q$, then $q$ maps the moving intervals of $\Gamma_A$ onto those of $\Gamma_{A'}$, and $A$ and $A'$ are isomorphic by {prf:ref}`lem-intervals-in-a-prescribed-order`(2). So isomorphism on $\mathrm{LO}$ is Borel reducible to conjugacy on $\mathcal{Z}$. The class of countable linear orders is Borel complete ({prf:ref}`thm-friedman-stanley-complete`), and so is the class of countable graphs ({prf:ref}`thm-graphs-complete`).

(3) The set of pairs is analytic by {prf:ref}`prop-space-of-closed-subgroups`(3). For $L\in\mathrm{LO}$ let $A(L)$ be as in {prf:ref}`lem-powers-of-omega-over-linear-orders`(1), and let $A_2(L)\in\mathrm{LO}$ be isomorphic to $A(L)+A(L)$, where the even and the odd numbers carry the two copies. By {prf:ref}`lem-powers-of-omega-over-linear-orders` the groups $\Gamma_{A(L)}$ and $\Gamma_{A_2(L)}$ are conjugate if and only if $L\notin\mathrm{WO}$. So the set of pairs in $\mathcal{Z}\times\mathcal{Z}$ that are not conjugate is complete coanalytic by {prf:ref}`lem-well-orders-and-completeness`(2).
:::

(sec-powers-of-the-interval-group)=
## Powers of the group of increasing homeomorphisms

:::{prf:theorem} Actions of the interval group on the interval
:label: thm-homomorphisms-of-the-interval-group

Let $Q=\mathrm{Homeo}_+(I)$, and let $\rho\colon Q\to Q$ be a homomorphism of abstract groups. For every moving interval $J$ of $\rho(Q)$ there is exactly one homeomorphism $u_J\colon(0,1)\to J$ such that $\rho(g)(u_J(t))=u_J(g(t))$ for all $g\in Q$ and $t\in(0,1)$. In particular, a homeomorphism of $(0,1)$ that commutes with the restrictions of all elements of $Q$ is the identity.
:::

:::{prf:proof}
The homomorphism $\rho$ is continuous by {prf:ref}`thm-automatic-continuity-interval-homeomorphisms`, because $Q$ is a separable topological group. The group $Q$ is path connected, since $t\mapsto(1-t)g+t\,1$ is a path in $Q$ from $g$ to $1$. By {prf:ref}`lem-normal-subgroups-increasing-homeomorphisms` the only closed normal subgroups of $Q$ are $\{1\}$ and $Q$.

*Step 1: transitivity.* Let $J$ be a moving interval of $\rho(Q)$. The orbit of a point of $J$ under $\rho(Q)$ is a path connected subset of $J$, hence an interval. If it had a least or a greatest element, this element would be fixed by $\rho(Q)$. So the orbits in $J$ are open intervals, and since $J$ is connected, there is only one orbit in $J$. The kernel of the homomorphism $\rho_J\colon Q\to\mathrm{Homeo}_+(J)$ that is given by restriction to $J$ is closed and different from $Q$. So $\rho_J$ is injective.

*Step 2: a common fixed point.* Let $0<y<1$. Let $A$ be the group of the elements of $Q$ that are the identity on $[y,1]$, and $B$ the group of those that are the identity on $[0,y]$. Then $A$ and $B$ commute, both are isomorphic to $Q$ as topological groups, and $AB$ is the group $Q_y$ of all elements of $Q$ that fix $y$. Let $M_A$ and $M_B$ be the open sets of the points of $J$ that are moved by some element of $\rho(A)$ and $\rho(B)$, respectively. They are not empty, since $\rho_J$ is injective. We claim that they are disjoint. Let $C$ be a component of $M_A$. By Step 1, applied to $A\cong Q$, the group $\rho(A)$ acts transitively on $C$. Since $B$ commutes with $A$, the group $\rho(B)$ maps $M_A$ onto itself. For $x\in C$ and a path $(b_t)$ in $B$ from $1$ to $b$ the points $\rho(b_t)(x)$ form a path in $M_A$, so $\rho(b)(x)\in C$. Hence $\rho(B)$ acts on $C$. Let $D$ be the group of the restrictions to $C$ of the elements of $\rho(B)$. If an element of $D$ fixes a point of $C$, it is the identity on $C$, because it commutes with a transitive group. So for $g,h\in D$ with $g\ne h$ the continuous function $g(x)-h(x)$ has no zero on $C$, and we obtain a total order on $D$ if $g<h$ means that $g(x)<h(x)$ for one, equivalently for all, $x\in C$. This order is invariant under multiplication on both sides. It is Archimedean: let $g$ and $h$ be positive and suppose that $g^n\le h$ for all $n>0$. Then for $x\in C$ the increasing sequence $g^n(x)$ is bounded by $h(x)\in C$, and its limit is a fixed point of $g$ in $C$, a contradiction. By {prf:ref}`thm-holder` the group $D$ is abelian. The kernel of the homomorphism from $B$ onto $D$ is a closed normal subgroup of $B\cong Q$. It is not trivial, because $B$ is not abelian. So it is equal to $B$, and $\rho(B)$ fixes all points of $C$. This proves the claim. Since $J$ is connected, there is a point $x\in J\setminus(M_A\cup M_B)$. It is fixed by $\rho(Q_y)$.

*Step 3: the homeomorphism.* The stabiliser $S=\{g\in Q:\rho(g)(x)=x\}$ contains $Q_y$ and is different from $Q$. We show that $S=Q_y$. Let $g\in S\setminus Q_y$. Then one of the points $g(y)$ and $g^{-1}(y)$ is less than $y$, and the other one is greater than $y$. Since $Q_y$ is transitive on $(0,y)$ and on $(y,1)$, the orbit of $y$ under $S$ is $(0,1)$. So $S$ is transitive on $(0,1)$ and contains the stabiliser $Q_y$ of $y$, and $S=Q$, a contradiction. Therefore $u_J(g(y))=\rho(g)(x)$, for $g\in Q$, defines a bijection $u_J$ from $(0,1)$ onto $J$. We have $\rho(g)(u_J(t))=u_J(g(t))$. For $t\in(0,1)$ let $g_t\in Q$ be the homeomorphism with $g_t(y)=t$ that is affine on $[0,y]$ and on $[y,1]$. It depends continuously on $t$, so $u_J(t)=\rho(g_t)(x)$ is a continuous function of $t$. A continuous bijection between open intervals is a homeomorphism.

*Step 4: uniqueness.* The point $y$ is the only point of $(0,1)$ that is fixed by $Q_y$. So a homeomorphism $v$ of $(0,1)$ that commutes with $Q$ fixes $y$. Here $y$ is arbitrary, so $v$ is the identity. If $u$ and $u'$ have the property of $u_J$, then $u^{-1}u'$ commutes with $Q$, and $u=u'$.
:::

:::{prf:theorem} Closed groups isomorphic to a power
:label: thm-interval-groups-isomorphic-to-a-power

Let $Q=\mathrm{Homeo}_+(I)$, let $R$ be a nonempty countable set, and let $\Gamma$ be a closed subgroup of $Q$. The following are equivalent.

1. The abstract group $\Gamma$ is isomorphic to $Q^R$.
2. There are a surjective map $k$ from the set $\mathcal{J}$ of all moving intervals of $\Gamma$ onto $R$ and homeomorphisms $u_J\colon(0,1)\to J$, $J\in\mathcal{J}$, such that $\Gamma$ is the set of all maps $\Phi((g_r)_{r\in R})$ with $(g_r)\in Q^R$. Here $\Phi((g_r))$ is obtained by pasting the maps $u_Jg_{k(J)}u_J^{-1}$, $J\in\mathcal{J}$.

In this case $\Phi$ is an isomorphism of topological groups from $Q^R$ onto $\Gamma$.
:::

:::{prf:proof}
Each $u_J$ is increasing or decreasing, and $u_Jgu_J^{-1}$ is increasing for $g\in Q$ in both cases. In the situation of (2) the map $\Phi$ is an injective continuous homomorphism by {prf:ref}`lem-pasting-on-disjoint-intervals`. If $k(J)=r$, then $g_r$ is determined continuously by the restriction of $\Phi((g_r))$ to $J$. So $\Phi$ is an isomorphism of topological groups onto its image, and (1) holds.

Conversely, let $\varphi\colon Q^R\to\Gamma$ be an isomorphism. For $r\in R$ let $\varphi_r\colon Q\to Q$ be the restriction of $\varphi$ to the factor with index $r$. It is not trivial. Let $\mathcal{J}_r$ be the nonempty set of the moving intervals of $\varphi_r(Q)$, and let $u_J$, for $J\in\mathcal{J}_r$, be the homeomorphism that {prf:ref}`thm-homomorphisms-of-the-interval-group` gives for $\varphi_r$. So $\varphi_r(g)$ is obtained by pasting the maps $u_Jgu_J^{-1}$ with $J\in\mathcal{J}_r$. {prf:ref}`lem-pasting-on-disjoint-intervals` shows that $\varphi_r$ is continuous.

Let $r\ne s$ and $J\in\mathcal{J}_r$. Since $\varphi_s(Q)$ commutes with $\varphi_r(Q)$, it maps the union of the intervals in $\mathcal{J}_r$ onto itself, and it maps $J$ onto $J$, because $\varphi_s(Q)$ is path connected. The restrictions to $J$ of the elements of $\varphi_s(Q)$ commute with all maps $u_Jgu_J^{-1}$, so they are trivial by the last claim of {prf:ref}`thm-homomorphisms-of-the-interval-group`. Hence the intervals in $\mathcal{J}_r$ are disjoint from those in $\mathcal{J}_s$.

Let $g=(g_r)\in Q^R$, and let $b\in Q$ be obtained by pasting the maps $u_Jg_ru_J^{-1}$ with $r\in R$ and $J\in\mathcal{J}_r$. For a finite set $E\subseteq R$ let $g^E\in Q^R$ be the element that agrees with $g$ at the indices in $E$ and is trivial at the other ones. Then $\varphi(g^E)$ is the product of the commuting maps $\varphi_r(g_r)$, $r\in E$. These elements of $\Gamma$ converge to $b$ by {prf:ref}`lem-pasting-on-disjoint-intervals`, as $E$ increases to $R$. Since $\Gamma$ is closed, $b\in\Gamma$. For $r\in R$ and $h\in Q$ both $b\varphi_r(h)b^{-1}$ and $\varphi(g)\varphi_r(h)\varphi(g)^{-1}$ are equal to $\varphi_r(g_rhg_r^{-1})$. So $\varphi^{-1}(b^{-1}\varphi(g))$ commutes with all elements of all factors of $Q^R$. The centre of $Q$ is trivial by {prf:ref}`thm-homomorphisms-of-the-interval-group`. Therefore $\varphi(g)=b$. This proves (2), where $\mathcal{J}$ is the union of the sets $\mathcal{J}_r$ and $k(J)=r$ for $J\in\mathcal{J}_r$.
:::

:::{prf:theorem} Classification of the powers
:label: thm-powers-of-the-interval-group

Let $Q=\mathrm{Homeo}_+(I)$, and let $R$ be a nonempty countable set. The set $\mathcal{P}_R$ of all closed subgroups of $Q$ that are isomorphic to $Q^R$ as abstract groups is a Borel subset of $\mathrm{Sub}(Q)$. Conjugacy by elements of $Q$ on $\mathcal{P}_R$ is Borel bireducible with isomorphism of countable graphs.
:::

:::{prf:proof}
*Step 1: pairs of moving intervals.* For $\Gamma\in\mathrm{Sub}(Q)$, a moving interval $J$ of $\Gamma$, and $\gamma\in\Gamma$ let $\gamma_J=\lambda_J^{-1}\gamma\lambda_J$, regarded as an element of $Q$. For moving intervals $J$ and $J'$ let $\Gamma_{J,J'}$ be the closure of $\{(\gamma_J,\gamma_{J'}):\gamma\in\Gamma\}$ in $Q\times Q$. This is a closed subgroup that depends in a Borel way on $\Gamma$, $J$, and $J'$ by {prf:ref}`prop-space-of-closed-subgroups`(2) and {prf:ref}`lem-increasing-maps-on-dense-sets`(3). For a homeomorphism $h$ of $I$ let $G_h=\{(g,hgh^{-1}):g\in Q\}$, a closed subgroup of $Q\times Q$. Here $h$ may be decreasing. The map $h\mapsto G_h$ from the Polish group $\mathrm{Hom}(I)$ of all homeomorphisms of $I$ to $\mathrm{Sub}(Q\times Q)$ is Borel by the same proposition. If $G_h=G_{h'}$, then $h^{-1}h'$ commutes with $Q$, and $h=h'$ by {prf:ref}`thm-homomorphisms-of-the-interval-group`. By {prf:ref}`thm-lusin-souslin` the set $\mathcal{G}$ of the groups $G_h$ is Borel, and $G_h\mapsto h$ is a Borel map from $\mathcal{G}$ to $\mathrm{Hom}(I)$. We write $J\sim J'$ if $\Gamma_{J,J'}\in\mathcal{G}$, and $J\sim_+J'$ if $\Gamma_{J,J'}=G_h$ with $h$ increasing.

*Step 2: a Borel description.* We show that $\Gamma\in\mathcal{P}_R$ if and only if the following conditions hold.

- (a) The relation $\sim$ is an equivalence relation on the set of moving intervals of $\Gamma$, and the number of its classes is the cardinality of $R$.
- (b) If $J_1,\dots,J_m$ are moving intervals of $\Gamma$ no two of which are equivalent, then $\{(\gamma_{J_1},\dots,\gamma_{J_m}):\gamma\in\Gamma\}$ is dense in $Q^m$.

These are Borel conditions, so $\mathcal{P}_R$ is a Borel set. Let $\Gamma\in\mathcal{P}_R$, and let $k$ and $u_J$ be as in {prf:ref}`thm-interval-groups-isomorphic-to-a-power`(2). If $k(J)=k(J')$, then $\Gamma_{J,J'}=G_h$, where $h$ is the extension of $\lambda_{J'}^{-1}u_{J'}u_J^{-1}\lambda_J$ to $I$. If $J_1,\dots,J_m$ have different values under $k$, then the set in (b) is equal to $Q^m$. Hence $J\sim J'$ if and only if $k(J)=k(J')$, and (a) and (b) hold. Conversely, suppose that (a) and (b) hold. Identify $R$ with the set of the equivalence classes, let $k(J)$ be the class of $J$, and choose $J_r\in r$ for every class $r$. For $J\in r$ let $\Gamma_{J_r,J}=G_{h_J}$ and $u_J=\lambda_Jh_J$, and let $\Phi$ be as in {prf:ref}`thm-interval-groups-isomorphic-to-a-power`(2). Here $h_{J_r}=1$. If $\gamma\in\Gamma$ and $g_r=\gamma_{J_r}$ for $r\in R$, then $\gamma_J=h_Jg_rh_J^{-1}$ for $J\in r$, and $\gamma=\Phi((g_r))$. So $\Gamma$ is contained in the group $\Gamma'=\Phi(Q^R)$. This group is closed by {prf:ref}`lem-pasting-on-disjoint-intervals`, because it corresponds to the closed group of all families of maps $f_J\in\mathrm{Homeo}_+(J)$ for which $u_J^{-1}f_Ju_J$ depends only on $k(J)$. By (b) the group $\Phi^{-1}(\Gamma)$ is dense in $Q^R$. Since $\Phi$ is an isomorphism of topological groups onto $\Gamma'$ and $\Gamma$ is closed, $\Gamma=\Gamma'$. So $\Gamma\in\mathcal{P}_R$.

*Step 3: a complete invariant.* For $\Gamma\in\mathcal{P}_R$ let $M(\Gamma)$ be the following countable structure. Its elements are the moving intervals and the fixed intervals of $\Gamma$. It has the relation that one interval lies to the left of another one, a unary relation for the moving intervals, and the relations $\sim$ and $\sim_+$ on the moving intervals. By {prf:ref}`lem-moving-and-fixed-intervals` it depends in a Borel way on $\Gamma$. If $q\in Q$ and $\Gamma'=q\Gamma q^{-1}$, then $J\mapsto q(J)$ is an isomorphism from $M(\Gamma)$ onto $M(\Gamma')$, because $\Gamma'_{q(J),q(J')}$ arises from $\Gamma_{J,J'}$ by conjugation with the increasing maps $\lambda_{q(J)}^{-1}q\lambda_J$ and $\lambda_{q(J')}^{-1}q\lambda_{J'}$. Conversely, let $f\colon M(\Gamma)\to M(\Gamma')$ be an isomorphism. Choose $J_r$ in every class $r$ of $\sim$, and define $u_J$ for $J\in r$ as in Step 2. Define $u'_{f(J)}$ for the group $\Gamma'$ in the same way, with the representatives $f(J_r)$. Since $f$ preserves $\sim_+$, the homeomorphisms $u_J$ and $u'_{f(J)}$ are both increasing or both decreasing. So the maps $u'_{f(J)}u_J^{-1}\colon J\to f(J)$, for the moving intervals $J$, and the increasing affine maps $J\to f(J)$, for the fixed intervals $J$, form an increasing bijection between dense subsets of $I$. Let $q\in Q$ be its extension ({prf:ref}`lem-increasing-maps-on-dense-sets`(1)). If $\gamma\in\Gamma$ is obtained by pasting the maps $u_Jg_ru_J^{-1}$, then $q\gamma q^{-1}$ is obtained by pasting the maps $u'_{f(J)}g_ru'^{-1}_{f(J)}$. So $q\Gamma q^{-1}=\Gamma'$ by Step 2. Hence conjugacy on $\mathcal{P}_R$ admits classification by countable structures.

*Step 4: the lower bound.* For $A\in\mathrm{LO}$ let $B(A)\in\mathrm{LO}$ be isomorphic to $A$ followed by $|R|-1$ further points, if $R$ is finite, and to $A$ followed by a copy of the order $\mathbb{N}$, if $R$ is infinite. We choose $B(A)$ such that the set $B_0\subseteq\mathbb{N}$ of the indices that carry the copy of $A$ does not depend on $A$ and such that $B(A)$ is a Borel function of $A$. Fix a surjective map $k\colon\mathbb{N}\to R$ that is constant on $B_0$ and injective on $\mathbb{N}\setminus B_0$, and such that the value on $B_0$ is not taken elsewhere. Let $\Gamma_A$ be the set of all $\pi(B(A),(g_{k(i)})_{i\in\mathbb{N}})$ with $(g_r)\in Q^R$, where $\pi$ is the map of {prf:ref}`lem-intervals-in-a-prescribed-order`(3). It is closed by {prf:ref}`lem-pasting-on-disjoint-intervals`, because the set of all sequences $(g_i)\in Q^{\mathbb{N}}$ for which $g_i$ depends only on $k(i)$ is closed. So it is a group as in {prf:ref}`thm-interval-groups-isomorphic-to-a-power`(2), and it is the closure of the set of the elements that are obtained from a fixed dense sequence in $Q^R$. So $A\mapsto\Gamma_A$ is a Borel map from $\mathrm{LO}$ to $\mathcal{P}_R$. An isomorphism $f$ from $A$ onto $A'$ extends to an isomorphism from $B(A)$ onto $B(A')$ that is the identity on $\mathbb{N}\setminus B_0$, and {prf:ref}`lem-intervals-in-a-prescribed-order`(3) shows that $\Gamma_A$ and $\Gamma_{A'}$ are conjugate. Conversely, let $q\Gamma_Aq^{-1}=\Gamma_{A'}$ with $q\in Q$. By Step 3 the map $q$ carries the only infinite equivalence class of moving intervals of $\Gamma_A$ onto that of $\Gamma_{A'}$. The order of the intervals in this class is isomorphic to $A$ and $A'$, respectively. So $A$ and $A'$ are isomorphic. Since the class of countable linear orders is Borel complete ({prf:ref}`thm-friedman-stanley-complete`), isomorphism of countable graphs ({prf:ref}`thm-graphs-complete`) is Borel reducible to conjugacy on $\mathcal{P}_R$.
:::

(sec-actions-on-gaps)=
## Actions on gaps

:::{prf:definition} Invariant boundaries and gaps
:label: def-invariant-boundary

Let $G$ be a closed subgroup of $Q=\mathrm{Homeo}_+(I)$. An *invariant boundary* of $G$ is a countable set $B\subseteq I$ with $0,1\in B$ and $g(B)=B$ for all $g\in G$. The *gaps* of $B$ are the components of the open set $I\setminus\overline B$. For a gap $J$ let $G_J=\{g\in G:g(J)=J\}$, and let $A_J\subseteq\mathrm{Homeo}_+(J)$ be the group of the restrictions to $J$ of the elements of $G_J$.

For an open interval $J$ a subgroup $A$ of $\mathrm{Homeo}_+(J)$ *acts freely* on $J$ if no element of $A$ other than the identity has a fixed point in $J$.
:::

The elements of $G$ permute the gaps of an invariant boundary of $G$.

:::{prf:lemma} Stabilisers of boundary points and gaps
:label: lem-stabilisers-of-gaps

Let $G$ be a closed subgroup of $Q$ and $B$ an invariant boundary of $G$. For $x\in B$ the group $\{g\in G:g(x)=x\}$ is open in $G$, and for every gap $J$ of $B$ the group $G_J$ is open in $G$. So for $x,y\in B$ and gaps $J,J'$ of $B$ the sets $\{g\in G:g(x)=y\}$ and $\{g\in G:g(J)=J'\}$ are open in $G$, and if they are not empty, they meet every dense subset of $G$.
:::

:::{prf:proof}
The two groups are closed in $G$; for $G_J$ note that $g(J)=J$ if and only if $g$ fixes the end points of $J$. They have countable index, since $B$ and the set of gaps are countable. So they are open by {prf:ref}`prop-index`. The other sets are empty or cosets of these groups.
:::

:::{prf:lemma} Free actions on an interval
:label: lem-free-actions-on-an-interval

Let $J$ be an open interval and $A$ a nontrivial subgroup of $\mathrm{Homeo}_+(J)$ that acts freely on $J$. Then $A$ is abelian. Either $A$ is infinite cyclic, or there are an injective homomorphism $t\colon A\to\mathbb{R}$ with dense image and a continuous nondecreasing surjection $p\colon J\to\mathbb{R}$ such that $p(a(x))=p(x)+t(a)$ for all $a\in A$ and $x\in J$. In the second case call a nonempty open interval $V\subseteq J$ wandering if $a(V)\cap V=\emptyset$ for all $a\in A\setminus\{1\}$. A nonempty open interval $V\subseteq J$ is wandering if and only if $p$ is constant on $V$. If there is no wandering interval, then $p$ is a homeomorphism. Otherwise the union of all wandering intervals is dense in $J$, and its components are wandering intervals.
:::

:::{prf:proof}
For $a,b\in A$ with $a\ne b$ the function $a(x)-b(x)$ has no zero on $J$. So we obtain a total order on $A$ if $a<b$ means that $a(x)<b(x)$ for one, equivalently for all, $x\in J$. It is invariant under multiplication on both sides. It is Archimedean: if $a$ is positive and $a^n\le b$ for all $n>0$, then the sequence $a^n(x)$ increases to a fixed point of $a$ in $J$. By {prf:ref}`thm-holder` there is an injective homomorphism $t\colon A\to\mathbb{R}$ that preserves the order. A subgroup of $\mathbb{R}$ that is not dense is cyclic. Suppose that $t(A)$ is dense in $\mathbb{R}$, and fix $x_0\in J$. Let $p(x)=\sup\{t(a):a\in A,\ a(x_0)\le x\}$ for $x\in J$. If $a$ is positive, the points $a^n(x_0)$ tend to the right end of $J$ for $n\to\infty$ and to the left end for $n\to-\infty$, because the limits are not fixed points of $a$ in $J$. So $p$ has finite values. It is nondecreasing, $p(a(x_0))=t(a)$, and $p(a(x))=p(x)+t(a)$. The image of $p$ contains the dense set $t(A)$, so $p$ has no jumps and is continuous. Since $p$ is not bounded from above or below, it is surjective.

If $p$ is constant on $V$ and $a(V)\cap V\ne\emptyset$, then $t(a)=0$ and $a=1$. So $V$ is wandering. Suppose that $p$ is not constant on the open interval $V$. Then $p(V)$ is an interval with nonempty interior. Choose $a\ne1$ in $A$ and $c$ such that $c$ and $c+t(a)$ are interior points of $p(V)$. By monotonicity $p^{-1}(c)$ and $p^{-1}(c+t(a))=a(p^{-1}(c))$ are contained in $V$. So $a(V)\cap V\ne\emptyset$, and $V$ is not wandering.

If there is no wandering interval, then $p$ is injective, hence a homeomorphism. Otherwise the components of the union of all wandering intervals are the interiors of the nondegenerate sets $p^{-1}(c)$, so they are wandering. The set $C$ of these numbers $c$ is not empty and invariant under translation by $t(A)$, so it is dense. Let $V\subseteq J$ be a nonempty open interval. If $p$ is constant on $V$, then $V$ is wandering. Otherwise the interior of $p(V)$ contains a point $c\in C$, and $p^{-1}(c)\subseteq V$. So the union of the wandering intervals meets $V$.
:::

:::{prf:lemma} Refined boundaries
:label: lem-refined-boundaries

Let $G$ be a closed subgroup of $Q$ and $B$ an invariant boundary of $G$ such that $A_J$ acts freely for every gap $J$ of $B$. Let $B^+$ be the union of $B$ and the set of the end points of the components of the union of all wandering intervals in $J$, where $J$ runs through the gaps of $B$ for which $A_J$ is neither trivial nor cyclic.

1. The set $B^+$ is an invariant boundary of $G$. Every gap of $B^+$ is contained in a gap of $B$. For every gap $J$ of $B^+$ one of the following holds: $A_J$ is trivial; $A_J$ is infinite cyclic and acts freely; there is an increasing homeomorphism from $J$ onto $\mathbb{R}$ that conjugates $A_J$ to a dense group of translations of $\mathbb{R}$. In these cases we call $J$ trivial, cyclic, and minimal, respectively.
2. If $h\in Q$, then $h(B)$ is an invariant boundary of $hGh^{-1}$ with free actions on its gaps, and $h(B)^+=h(B^+)$.
3. Let $Z$ be a standard Borel space, let $z\mapsto G_z\in\mathrm{Sub}(Q)$ and $b_n\colon Z\to I$, $n\in\mathbb{N}$, be Borel maps, and suppose that $B_z=\{b_n(z):n\in\mathbb{N}\}$ is an invariant boundary of $G_z$ with free actions on its gaps, for every $z$. Then there are Borel maps $b_n^+\colon Z\to I$ with $B_z^+=\{b_n^+(z):n\in\mathbb{N}\}$ for every $z\in Z$.
:::

:::{prf:proof}
(1) and (2) Elements of $G$ carry wandering intervals in a gap $J$ of $B$ to wandering intervals in $g(J)$. So $B^+$ is invariant under $G$. It is countable, and (2) holds for the same reason. Let $O$ be a gap of $B^+$. It is contained in a gap $J$ of $B$. If $g\in G$ and $g(O)=O$, then $g(J)$ meets $J$, and $g(J)=J$. So the elements of $A_O$ are restrictions of elements of $A_J$, and $A_O$ acts freely. If $A_J$ is trivial or cyclic, then $O=J$. Suppose that $A_J$ is neither trivial nor cyclic, and let $p$ be as in {prf:ref}`lem-free-actions-on-an-interval`. If $J$ contains no wandering interval, then $O=J$ and $p$ is the required homeomorphism. Otherwise $O$ meets a component $V$ of the union of the wandering intervals, because this union is dense. The gap $O$ contains no end point of $V$, so $O\subseteq V$. Hence $O$ is wandering and $A_O$ is trivial.

(3) Let $s_n$ be as in {prf:ref}`prop-borel-dense-sequences` for $X=Q$. For a rational number $q$ let $a=\sup\{b_n(z):b_n(z)\le q\}$ and $b=\inf\{b_n(z):b_n(z)\ge q\}$. Then $q$ belongs to a gap of $B_z$ if and only if $a<q<b$, and then this gap $J$ is $(a,b)$. So the gaps are given by countably many Borel functions of $z$. By {prf:ref}`lem-stabilisers-of-gaps` the elements $s_n(G_z)$ that fix $a$ and $b$ are dense in the group $(G_z)_J$, which we denote by $G_J$. Since restriction to $J$ is continuous, $A_J$ is trivial if and only if all these elements are the identity on $J$. We claim that $A_J$ is cyclic if and only if there is $n$ with $s_n(G_z)\in G_J$ such that every $s_m(G_z)\in G_J$ agrees on $J$ with a power of $s_n(G_z)$. Let $x\in J$. If $A_J$ is generated by $c\ne1$, then the points $c^k(x)$ are isolated in the orbit of $x$. So an element $s_n(G_z)\in G_J$ whose value at $x$ is sufficiently close to $c(x)$ has the restriction $c$. Conversely, suppose that $n$ has the property in the claim, and let $c$ be the restriction of $s_n(G_z)$ to $J$. If $c=1$, then $A_J$ is trivial. Otherwise every $g\in G_J$ is a limit of elements $g_k$ whose restrictions to $J$ are powers $c^{m_k}$. The points $c^{m_k}(x)$ converge to $g(x)\in J$, so the sequence $m_k$ is eventually constant, and $g|_J$ is a power of $c$. This proves the claim, and the condition in it is Borel.

Suppose that $A_J$ is neither trivial nor cyclic, and let $V=(c,d)$ be an interval with rational end points $c<d$ in $J$. It is not wandering if and only if there is $g\in G_J$ that moves a point of $J$ and satisfies $g(c)<d$ and $c<g(d)$. These conditions describe an open subset of $G_J$, so it suffices to consider the elements $s_n(G_z)\in G_J$. Hence the condition that $V$ is wandering is Borel. The component that contains a given rational number of the union of the wandering intervals is the union of the wandering intervals with rational end points that contain this number. So its end points are Borel functions. Altogether $B_z^+$ is enumerated by countably many Borel functions that are defined on Borel sets, and we give them the value $0$ elsewhere.
:::

:::{prf:lemma} Adjustment of a conjugacy
:label: lem-adjustment-on-gaps

Let $G$ be a closed subgroup of $Q$ and $B$ an invariant boundary of $G$. Let $h\in Q$, and let $\mathcal{J}$ be a set of gaps of $B$ that contains exactly one element of each orbit of $G$ on the set of gaps. For $J\in\mathcal{J}$ let $l_J\colon J\to h(J)$ be an increasing homeomorphism such that $l_J(g(x))=hgh^{-1}(l_J(x))$ for all $g\in G_J$ and $x\in J$. Then there is $h'\in Q$ such that $h'(x)=h(x)$ for $x\in\overline B$, $h'(x)=l_J(x)$ for $x\in J\in\mathcal{J}$, and $h'gh'^{-1}=hgh^{-1}$ for all $g\in G$.
:::

:::{prf:proof}
On the gap $g(J)$, where $g\in G$ and $J\in\mathcal{J}$, let $h'$ be the map $(hgh^{-1})l_Jg^{-1}$, which maps $g(J)$ onto $hg(J)$. If $g_1(J)=g(J)$, then $g_1=gk$ with $k\in G_J$, and $(hg_1h^{-1})l_Jg_1^{-1}=(hgh^{-1})(hkh^{-1})l_Jk^{-1}g^{-1}=(hgh^{-1})l_Jg^{-1}$. So $h'$ is well defined. Together with $h$ on $\overline B$ we obtain an increasing bijection $h'$ of $I$, hence an element of $Q$. For $k\in G$ and $x\in g(J)$ we have $h'(k(x))=(hkgh^{-1})l_J(kg)^{-1}(k(x))=(hkh^{-1})(h'(x))$. For $x\in\overline B$ the same equation holds because $h'=h$ on $\overline B$. So $h'kh'^{-1}=hkh^{-1}$.
:::

(sec-locally-roelcke-precompact-interval-groups)=
## Discrete groups and groups with Roelcke precompact open subgroups

A topological group $G$ is Roelcke precompact if for every neighbourhood $U$ of the identity there is a finite set $E\subseteq G$ with $UEU=G$ ({prf:ref}`def-roelcke-precompact`).

:::{prf:lemma} Roelcke precompact open subgroups
:label: lem-roelcke-precompact-open-subgroups

Let $H$ be a Polish group, and for $G\in\mathrm{Sub}(H)$ let $\mathcal{R}(G)$ be the set of all Roelcke precompact open subgroups of $G$.

1. The set $\mathcal{R}(G)$ is countable, and the set of all pairs $(G,U)\in\mathrm{Sub}(H)\times\mathrm{Sub}(H)$ with $U\in\mathcal{R}(G)$ is Borel.
2. Let $\mathcal{L}(H)$ be the set of all $G\in\mathrm{Sub}(H)$ such that $\mathcal{R}(G)$ is a base of neighbourhoods of the identity of $G$. Then $\mathcal{L}(H)$ is Borel. A closed subgroup $G$ of $H$ belongs to $\mathcal{L}(H)$ if and only if $G$ is non-Archimedean and has a Roelcke precompact open subgroup. In particular $\mathcal{L}(H)$ contains all discrete subgroups of $H$.
:::

:::{prf:proof}
Let $(W_n)$ be a base of neighbourhoods of the identity of $H$ that consists of open sets with $W_n=W_n^{-1}$ and $W_{n+1}W_{n+1}\subseteq W_n$. Let $s_n$ be as in {prf:ref}`prop-borel-dense-sequences` for $X=H$.

(1) Let $U\in\mathrm{Sub}(H)$. Since $U$ is closed, $U$ contains $G\cap W_n$ if and only if $s_k(G)\in U$ for all $k$ with $s_k(G)\in W_n$. So the condition that $U$ is an open subgroup of $G$ is Borel. Next we show that $G$ is Roelcke precompact if and only if for every $n$ there is $m$ such that every $s_j(G)$ belongs to one of the sets $V_ns_i(G)V_n$ with $i<m$, where $V_n=G\cap W_n$. Suppose that $G$ is Roelcke precompact. There is a finite set $E$ with $G=V_{n+1}EV_{n+1}$. For $e\in E$ the open set $V_{n+1}eV_{n+1}$ contains some $s_i(G)$, and then $e\in V_{n+1}s_i(G)V_{n+1}$ and $V_{n+1}eV_{n+1}\subseteq V_ns_i(G)V_n$. Conversely, suppose that all $s_j(G)$ belong to $V_{n+1}EV_{n+1}$ with $E$ finite. For $g\in G$ there is $j$ with $s_j(G)\in V_{n+1}g$, so $g\in V_{n+1}V_{n+1}EV_{n+1}\subseteq V_nEV_n$. The condition is Borel: $s_j(G)\in V_ns_i(G)V_n$ if and only if there is $v\in V_n$ with $s_i(G)^{-1}v^{-1}s_j(G)\in W_n$, and since this is an open condition on $v$, it suffices to consider the elements $v=s_k(G)\in W_n$. We apply this to $U$ in place of $G$ and obtain the second claim.

We show that $\mathcal{R}(G)$ is countable. First let $G$ be Roelcke precompact. Every open subgroup $W$ of $G$ contains the open subgroup $G_n$ that is generated by $G\cap W_n$, for some $n$. There is a finite set $E$ with $G=G_nEG_n$, and $W$ is a union of some of the finitely many double cosets $G_neG_n$. So $G$ has only countably many open subgroups. In the general case fix $U_0\in\mathcal{R}(G)$. Let $U\in\mathcal{R}(G)$. Then $W=U\cap U_0$ is one of the countably many open subgroups of $U_0$, and there is a finite set $E\subseteq U$ with $U=WEW$. Each coset $eW$ with $e\in E$ contains an element $s_k(G)$. So $U$ is generated by $W$ and finitely many elements $s_k(G)$, and there are only countably many possibilities for $U$.

(2) By (1) and {prf:ref}`thm-lusin-novikov` there are Borel maps $U_m$, defined on Borel subsets of $\mathrm{Sub}(H)$, such that $\mathcal{R}(G)$ is the set of the groups $U_m(G)$ that are defined. We have $G\in\mathcal{L}(H)$ if and only if for every $n$ there is $m$ such that all elements $s_k(U_m(G))$ belong to $\overline{W_n}$. So $\mathcal{L}(H)$ is Borel. Let $U_0\in\mathcal{R}(G)$, and let $V$ be an open subgroup of $U_0$. For a neighbourhood $O\subseteq V$ of the identity let $E$ be finite with $U_0=OEO$. If $v\in V$ and $v\in OeO$, then $e\in V$. So $V=O(E\cap V)O$, and $V$ is Roelcke precompact. Hence if $G$ is also non-Archimedean, then the open subgroups of $U_0$ show that $G\in\mathcal{L}(H)$. The converse is clear. In a discrete group $\{1\}$ is a Roelcke precompact open subgroup.
:::

:::{prf:theorem} Groups with a base of Roelcke precompact subgroups
:label: thm-locally-roelcke-precompact-interval-groups

Let $Q=\mathrm{Homeo}_+(I)$. Conjugacy by elements of $Q$ is Borel bireducible with isomorphism of countable graphs on the set $\mathcal{L}(Q)$ of {prf:ref}`lem-roelcke-precompact-open-subgroups` and on the Borel set of all discrete closed subgroups of $Q$.
:::

:::{prf:proof}
We write $s_n$ for the maps of {prf:ref}`prop-borel-dense-sequences` with $X=Q$. Let $G\in\mathcal{L}(Q)$.

*Step 1: a canonical boundary.* For $U\in\mathcal{R}(G)$ and $g\in G$ let $\langle U,g\rangle$ be the subgroup of $G$ that is generated by $U$ and $g$. It contains $U$, so it is open and closed in $G$, and it depends only on $U$ and the coset $gU$. Let $D_G$ be the set that consists of $0$, $1$, and the end points of all moving intervals of the groups $\langle U,g\rangle$ with $U\in\mathcal{R}(G)$ and $g\in G$. These groups form a countable family that is invariant under conjugation by elements of $G$. So $D_G$ is an invariant boundary of $G$. For $h\in Q$ we have $D_{hGh^{-1}}=h(D_G)$. It suffices to consider $g=s_n(G)$ with $n\in\mathbb{N}$. So $D_G$ is enumerated by Borel functions of $G$, by {prf:ref}`thm-lusin-novikov` and {prf:ref}`lem-moving-and-fixed-intervals`.

Let $J$ be a gap of $D_G$. We show that $J$ acts as follows. There is $U\in\mathcal{R}(G)$ that fixes all points of $J$, and $A_J$ is countable and acts freely. Each set $\mathrm{Fix}(\langle U,g\rangle)$ contains $J$ or is disjoint from $J$, because $J$ contains no end point of a component of its complement. Let $x\in J$ and let $\varepsilon>0$ be such that $[x,x+\varepsilon]\subseteq J$. There is $U\in\mathcal{R}(G)$ with $|u(x)-x|<\varepsilon$ for all $u\in U$. The point $\sup\{u(x):u\in U\}$ belongs to $[x,x+\varepsilon]$ and is fixed by $U$. So $J\subseteq\mathrm{Fix}(U)$. Hence $U\subseteq G_J$, and $A_J$ is a quotient of $G_J$ by a group that contains $U$. Since $U$ has countable index in $G$, the group $A_J$ is countable. If $g\in G_J$ fixes a point of $J$, then this point belongs to $\mathrm{Fix}(\langle U,g\rangle)$, so $J\subseteq\mathrm{Fix}(\langle U,g\rangle)$, and $g$ is the identity on $J$.

Let $B_G=D_G^+$ be the invariant boundary of {prf:ref}`lem-refined-boundaries`. It is enumerated by Borel functions of $G$, and $B_{hGh^{-1}}=h(B_G)$ for $h\in Q$. Every gap of $B_G$ is contained in a gap of $D_G$, so the groups $A_J$ are countable for the gaps $J$ of $B_G$ as well.

*Step 2: a dense set of marked points.* In each orbit of $G$ on the set of gaps of $B_G$ we choose one gap $J$. We take the gap that contains the first possible element of a fixed enumeration of $\mathbb{Q}\cap(0,1)$. Let $x_J$ be the midpoint of $J$. We choose a countable dense subset $M_J$ of $J$ with $g(M_J)=M_J$ for all $g\in G_J$.

- (a) If $J$ is trivial, $M_J=\lambda_J(\mathbb{Q}\cap(0,1))$.
- (b) If $J$ is cyclic, let $c$ be the generator of $A_J$ with $c(x)>x$ for all $x\in J$, and let $M_J$ be the union of the sets $c^n(C)$ with $n\in\mathbb{Z}$, where $C$ consists of $x_J$ and the rational points of the interval $(x_J,c(x_J))$.
- (c) If $J$ is minimal, $M_J=\{a(x_J):a\in A_J\}$. This set is countable, and it is dense because $A_J$ is conjugate to a dense group of translations.

For $g\in G$ let $M_{g(J)}=g(M_J)$. This does not depend on the choice of $g$. Let $D_G^*$ be the union of $B_G$ and the sets $M_J$ for all gaps $J$ of $B_G$. This is a countable dense subset of $I$ that is invariant under $G$. It is enumerated by Borel functions of $G$: by {prf:ref}`lem-stabilisers-of-gaps` two gaps belong to the same orbit if and only if some $s_n(G)$ maps the first one onto the second one, and $A_J$, as a countable group that acts freely, consists of the restrictions of those elements $s_n(G)$ that belong to $G_J$, because every coset of the open group $U$ of Step 1 contains some $s_n(G)$.

*Step 3: the structure.* Let $S(G)$ be the structure with the set $D_G^*$, the order $<$ of $I$, and a relation $T_n$ in $2n$ variables for every $n\ge1$. The relation $T_n$ holds at $(x_1,\dots,x_n,y_1,\dots,y_n)$ if and only if there is $g\in G$ with $g(x_i)=y_i$ for $i=1,\dots,n$. By {prf:ref}`lem-stabilisers-of-gaps`, applied to the invariant boundary $D_G^*$, the set of these elements $g$ is open in $G$. So it suffices to consider the elements $g=s_k(G)$, and $S(G)$ depends in a Borel way on $G$.

*Step 4: isomorphic structures give conjugate groups.* Let $f\colon S(G)\to S(G')$ be an isomorphism, where $G,G'\in\mathcal{L}(Q)$. Then $f$ is an increasing bijection between dense subsets of $I$, and it extends to some $h\in Q$ by {prf:ref}`lem-increasing-maps-on-dense-sets`(1). Let $g\in G$, and let $y_1,\dots,y_n\in D_{G'}^*$. Since $f$ preserves $T_n$, there is $g'\in G'$ with $g'(y_i)=hgh^{-1}(y_i)$ for $i=1,\dots,n$. By {prf:ref}`lem-increasing-maps-on-dense-sets`(2) every neighbourhood of $hgh^{-1}$ contains an element of $G'$. So $hgh^{-1}\in G'$ and $hGh^{-1}\subseteq G'$. The same argument for $f^{-1}$ gives $h^{-1}G'h\subseteq G$. So $hGh^{-1}=G'$.

*Step 5: conjugate groups have isomorphic structures.* Let $G'=hGh^{-1}$ with $h\in Q$. Then $h(B_G)=B_{G'}$. We show that there is $h'\in Q$ with $h'(D_G^*)=D_{G'}^*$ and $h'gh'^{-1}=hgh^{-1}$ for all $g\in G$. Then $h'$ is an isomorphism from $S(G)$ onto $S(G')$. Let $J$ be one of the gaps that were chosen for $G$ in Step 2. The gap $h(J)$ of $B_{G'}$ has the form $k(J')$, where $J'$ was chosen for $G'$ and $k\in G'$. So $M_{h(J)}=k(M_{J'})$. By {prf:ref}`lem-adjustment-on-gaps` it suffices to find an increasing homeomorphism $l_J\colon J\to h(J)$ with $l_J(M_J)=M_{h(J)}$ and $l_J(g(x))=hgh^{-1}(l_J(x))$ for $g\in G_J$ and $x\in J$. Indeed, then the map $h'$ of this lemma satisfies $h'(g(M_J))=(hgh^{-1})(M_{h(J)})=M_{hg(J)}$ for all $g\in G$.

If $J$ is trivial, then so is $h(J)$. By {prf:ref}`thm-cantor` there is an increasing bijection from $M_J$ onto $M_{h(J)}$, and $l_J$ is its extension. If $J$ is cyclic and $c$ is the generator of $A_J$ that moves points to the right, then $c'=hch^{-1}$ is the corresponding generator of $A_{h(J)}$. There is $x'\in h(J)$ such that $M_{h(J)}$ is the union of the sets $c'^n(C')$ with $n\in\mathbb{Z}$, where $C'$ consists of $x'$ and a countable dense subset of $(x',c'(x'))$. By {prf:ref}`thm-cantor` there is an increasing homeomorphism from $[x_J,c(x_J)]$ onto $[x',c'(x')]$ that maps $C$ onto $C'$. It extends to an increasing homeomorphism $l_J\colon J\to h(J)$ with $l_Jc=c'l_J$, and this map has the required properties. If $J$ is minimal, then there is an increasing homeomorphism $\varphi\colon h(J)\to\mathbb{R}$ that conjugates $A_{h(J)}$ to a group of translations. The set $M_{h(J)}$ is the orbit of a point $x'$ under $A_{h(J)}$. Let $\tau\colon h(J)\to h(J)$ be the map that corresponds under $\varphi$ to the translation that maps $\varphi(h(x_J))$ to $\varphi(x')$. It commutes with $A_{h(J)}$. So $l_J=\tau h|_J$ satisfies $l_J(g(x))=hgh^{-1}(l_J(x))$, and it maps the orbit $M_J$ of $x_J$ onto the orbit $M_{h(J)}$ of $x'$.

*Step 6: conclusion.* By Steps 3 to 5 conjugacy on $\mathcal{L}(Q)$ admits classification by countable structures. The set of discrete closed subgroups is a Borel subset of $\mathcal{L}(Q)$ by {prf:ref}`prop-space-of-closed-subgroups`(4), and it contains the set $\mathcal{Z}$ of {prf:ref}`thm-cyclic-groups-of-interval-homeomorphisms`. So isomorphism of countable graphs is Borel reducible to conjugacy on both sets.
:::

(sec-countable-interval-groups)=
## Groups isomorphic to a given countable group

:::{prf:lemma} Left orders and discrete subgroups
:label: lem-left-orders-and-discrete-subgroups

Let $\mathcal{X}$ be the set of all pairs $(m,A)$ such that $m\colon\mathbb{N}\times\mathbb{N}\to\mathbb{N}$ is the multiplication of a group with the set $\mathbb{N}$ and $A\in\mathrm{LO}$ is a left order of this group. Then $\mathcal{X}$ is a Borel subset of $\mathbb{N}^{\mathbb{N}\times\mathbb{N}}\times\mathrm{LO}$. For $(m,A)\in\mathcal{X}$ and $i\in\mathbb{N}$ let $\sigma_i\in Q$ be the homeomorphism that maps $J_j(A)$ onto $J_{m(i,j)}(A)$ by an affine map for every $j\in\mathbb{N}$. Then $i\mapsto\sigma_i$ is an isomorphism from the group $(\mathbb{N},m)$ onto a discrete closed subgroup $\Sigma(m,A)$ of $Q$. The only moving interval of $\Sigma(m,A)$ is $(0,1)$. The elements $\sigma_i\in Q$ and the group $\Sigma(m,A)\in\mathrm{Sub}(Q)$ depend in a Borel way on $(m,A)$.
:::

:::{prf:proof}
The set $\mathcal{X}$ is given by countably many conditions on $m$ and $A$. For $(m,A)\in\mathcal{X}$ the map $j\mapsto m(i,j)$ is an automorphism of $A$. So $\sigma_i$ exists by {prf:ref}`lem-intervals-in-a-prescribed-order`(2), and by the uniqueness in this lemma $i\mapsto\sigma_i$ is a homomorphism. Let $e$ be the neutral element of $(\mathbb{N},m)$ and $x$ the midpoint of $J_e(A)$. If $i\ne e$, then $\sigma_i(x)\in J_i(A)$ does not belong to $J_e(A)$. So the homomorphism is injective, and $\{g\in Q:g(x)\in J_e(A)\}$ is a neighbourhood of $1$ that contains no $\sigma_i$ with $i\ne e$. If $\sigma_{i_k}\to g$ in $Q$, then $\sigma_{i_k}^{-1}\sigma_{i_{k+1}}\to1$, so $\sigma_{i_k}$ is constant for large $k$. So $\Sigma(m,A)$ is discrete and closed.

Let $x\in(0,1)$ be fixed by all $\sigma_i$. Then $x$ does not belong to any interval $J_j(A)$. Since the group permutes these intervals transitively, all of them lie on the same side of $x$. This is impossible, because their union is dense in $I$. So $(0,1)$ is the only moving interval. For $x\in I$ the value $\sigma_i(x)$ is the supremum of the set that consists of $0$ and the numbers $\sigma_i(y)$, where $y\le x$ is a rational number in one of the intervals $J_j(A)$. So $\sigma_i$ depends in a Borel way on $(m,A)$ by {prf:ref}`lem-increasing-maps-on-dense-sets`(3).
:::

:::{prf:theorem} Groups isomorphic to a given countable group
:label: thm-countable-interval-groups

Let $Q=\mathrm{Homeo}_+(I)$, and let $G_0$ be a nontrivial countable group that is left-orderable. The set of all closed subgroups of $Q$ that are isomorphic to $G_0$ is a nonempty Borel subset of $\mathrm{Sub}(Q)$. All its elements are discrete groups. Conjugacy by elements of $Q$ on this set is Borel bireducible with isomorphism of countable graphs.
:::

:::{prf:proof}
A countable closed subgroup $\Gamma$ of $Q$ is a Polish space that is a countable union of points. By {prf:ref}`thm-baire-category` one of its points is isolated, so $\Gamma$ is discrete. The group $G_0$ is infinite by {prf:ref}`prop-left-torsion-free`. For a discrete infinite group $\Gamma\in\mathrm{Sub}(Q)$ the sequence $(s_n(\Gamma))$ enumerates $\Gamma$. By omitting repetitions we obtain a bijection between $\mathbb{N}$ and $\Gamma$, and the graph of the multiplication of $\Gamma$ becomes a ternary relation on $\mathbb{N}$ that depends in a Borel way on $\Gamma$. The structures with the set $\mathbb{N}$ that are isomorphic to $G_0$ form an orbit of the logic action ({prf:ref}`def-logic-action`), which is a Borel set by {prf:ref}`thm-miller`. This proves that the set of all $\Gamma$ that are isomorphic to $G_0$ is Borel. Conjugacy on this set is Borel reducible to isomorphism of countable graphs by {prf:ref}`thm-locally-roelcke-precompact-interval-groups`.

For the other direction we may assume that $G_0$ is a group with the set $\mathbb{N}$. Choose a left order of it. {prf:ref}`lem-left-orders-and-discrete-subgroups` gives an isomorphism $i\mapsto\sigma_i$ from $G_0$ onto a discrete closed subgroup of $Q$ with the only moving interval $(0,1)$. For $A\in\mathrm{LO}$ let $\Gamma_A$ be the set of the elements $\pi(A,(\sigma_i,\sigma_i,\dots))$ with $i\in G_0$, where $\pi$ is the map of {prf:ref}`lem-intervals-in-a-prescribed-order`(3). Since $\pi(A,(\sigma_i,\sigma_i,\dots))$ is determined by its restriction to $J_0(A)$, the group $\Gamma_A$ is isomorphic to $G_0$, discrete, and closed. Its moving intervals are the intervals $J_i(A)$, and $A\mapsto\Gamma_A$ is a Borel map. If $f$ is an isomorphism from $A$ onto $A'$, then $q_f\Gamma_Aq_f^{-1}=\Gamma_{A'}$ by {prf:ref}`lem-intervals-in-a-prescribed-order`(3). If $\Gamma_A$ and $\Gamma_{A'}$ are conjugate, then $A$ and $A'$ are isomorphic by {prf:ref}`lem-intervals-in-a-prescribed-order`(2). Since the class of countable linear orders is Borel complete ({prf:ref}`thm-friedman-stanley-complete`), isomorphism of countable graphs is Borel reducible to conjugacy on the given set.
:::

(sec-interval-groups-with-countably-many-orbitals)=
## Groups with countably many orbitals

The orbitals of a group and crossed elements are those of {prf:ref}`def-orbitals-and-moving-intervals`. The groups of this subsection need not be discrete or have other small open subgroups. For them we find an invariant boundary by means of the Baire category theorem.

:::{prf:lemma} Groups without crossed elements
:label: lem-groups-without-crossed-elements

Let $G$ be a subgroup of $\mathrm{Homeo}_+(I)$. For a nonempty open interval $J\subseteq(0,1)$ let $Z(G,J)$ be the set of all $g\in G$ such that $J$ is an orbital of $g$.

1. If $G$ is abelian, then $G$ has no crossed elements.
2. If $G$ has no crossed elements, then for every orbital $J$ of $G$ the set $Z(G,J)$ contains a nonempty open subset of $G$, and $G$ has only countably many orbitals.
:::

:::{prf:proof}
(1) If $g$ commutes with $f$, then $g$ maps the set of fixed points of $f$ onto itself. An orbital of $f$ contains no fixed point of $f$, but its end points are fixed by $f$.

(2) First we show that two orbitals $J$ and $K$ of $G$ that meet are comparable by inclusion. Otherwise we may assume that $J=(a,b)$, $K=(c,d)$, and $a<c<b<d$. Let $u\in G$ have the orbital $K$ and $u(b)<b$. For large $n$ the point $u^n(b)$ is close to $c$ and greater than $c$, so it belongs to $(a,b)$. This contradicts the hypothesis. Moreover, if $J$ is an orbital and $g\in G$, then $g(J)=J$ or $g(J)\cap J=\emptyset$. Indeed $g(J)$ is an orbital of $G$. If $g(J)$ is properly contained in $J$, then $g$ maps an end point of $J$ into $J$, and if $J$ is properly contained in $g(J)$, then $g^{-1}$ does so.

Let $J$ be an orbital of $f\in G$ and $s\in J$. Replacing $f$ by $f^{-1}$ if necessary, we may assume that $f(s)>s$. The conditions $u(s)\in J$, $u(s)>s$, and $u^2(s)>f(s)$ describe an open set of elements $u\in G$ that contains $f$. Let $u$ satisfy these conditions, and let $K$ be the orbital of $u$ that contains $s$. Suppose that $K$ is properly contained in $J$. Then $f$ moves an end point of $K$, so $f(K)\ne K$, and $f(K)\cap K=\emptyset$. Since $f(s)>s$, we obtain $f(s)\ge\sup K>u^2(s)$, a contradiction. Suppose that $J$ is properly contained in $K$. Then $u$ moves an end point of $J$, so $u(J)\cap J=\emptyset$, which contradicts $u(s)\in J$. Hence $K=J$, and $u\in Z(G,J)$.

For fixed $s$ the sets $Z(G,J)$ with $s\in J$ are pairwise disjoint. Since $G$ is separable and each of these sets contains a nonempty open set, only countably many orbitals contain $s$. Every orbital contains a rational number.
:::

:::{prf:lemma} Category in closed subgroups
:label: lem-category-in-closed-subgroups

Let $H$ be a Polish group, $Y$ a standard Borel space, and $C\subseteq Y\times\mathrm{Sub}(H)\times H$ a Borel set. The set of all $(y,G)\in Y\times\mathrm{Sub}(H)$ such that $\{g\in G:(y,G,g)\in C\}$ is not meagre in $G$ is Borel.
:::

:::{prf:proof}
Let $\mathcal{U}$ be a countable base of the topology of $H$ with $H\in\mathcal{U}$. For a Borel set $C$ let $C_{y,G}=\{g\in G:(y,G,g)\in C\}$. Let $\mathcal{C}$ be the class of all Borel sets $C$ such that the set of all $(y,G)$ for which $C_{y,G}\cap U$ is not meagre in $G$ is Borel for every $U\in\mathcal{U}$. Let $C=D\times V$, where $D\subseteq Y\times\mathrm{Sub}(H)$ is Borel and $V\subseteq H$ is open. By {prf:ref}`thm-baire-category`, applied to the Polish space $G$, the set $C_{y,G}\cap U$ is not meagre in $G$ if and only if $(y,G)\in D$ and $G\cap U\cap V\ne\emptyset$. So $C\in\mathcal{C}$. The class $\mathcal{C}$ is closed under countable unions, because a countable union is not meagre if and only if one of the sets is not meagre. Let $C\in\mathcal{C}$, and let $C'$ be its complement. The set $C_{y,G}$ is Borel, so it has the Baire property in $G$ ({prf:ref}`prop-baire-property`). Hence $C'_{y,G}\cap U$ is not meagre in $G$ if and only if it is comeagre in $G\cap V$ for some open set $V\subseteq U$ with $G\cap V\ne\emptyset$, and we may take $V\in\mathcal{U}$. This means that $C_{y,G}\cap V$ is meagre in $G$. So $C'\in\mathcal{C}$. Therefore $\mathcal{C}$ contains all Borel sets.
:::

:::{prf:proposition} A class with a canonical boundary
:label: prop-canonical-boundaries

Let $Q=\mathrm{Homeo}_+(I)$. There are a Borel set $\mathcal{C}\subseteq\mathrm{Sub}(Q)$ and, for every $G\in\mathcal{C}$, an invariant boundary $D_G$ of $G$ with the following properties.

1. Every closed subgroup of $Q$ with only countably many orbitals belongs to $\mathcal{C}$. In particular all closed abelian subgroups of $Q$ and all closed subgroups without crossed elements belong to $\mathcal{C}$.
2. For every $G\in\mathcal{C}$ and every gap $J$ of $D_G$ the group $A_J$ acts freely on $J$.
3. If $G\in\mathcal{C}$ and $h\in Q$, then $hGh^{-1}\in\mathcal{C}$ and $D_{hGh^{-1}}=h(D_G)$.
4. There are Borel maps $b_n\colon\mathcal{C}\to I$, $n\in\mathbb{N}$, with $D_G=\{b_n(G):n\in\mathbb{N}\}$ for all $G\in\mathcal{C}$.
:::

:::{prf:proof}
*Step 1: essential intervals.* We call an open interval $J\subseteq(0,1)$ essential for $G\in\mathrm{Sub}(Q)$ if $Z(G,J)$ is not meagre in $G$. The set of all $(a,b,G,g)$ with $a<b$, $g\in G$, and $g\in Z(G,(a,b))$ is Borel: the condition says that $g$ fixes $a$ and $b$ and that $g(x)-x$ has a positive lower bound on the rational points of $[a+1/k,b-1/k]$ for all large $k$, or a negative upper bound for all large $k$. By {prf:ref}`lem-category-in-closed-subgroups` the set of all $(a,b,G)$ such that $(a,b)$ is essential for $G$ is Borel. Let $s\in(0,1)$ be rational. The sets $Z(G,J)$ for the essential intervals $J$ that contain $s$ are pairwise disjoint and have the Baire property in $G$. So each of them is comeagre in a nonempty open subset of $G$, and these open sets are pairwise disjoint by {prf:ref}`thm-baire-category`. Hence there are only countably many essential intervals. Let $D_0(G)$ be the set that consists of $0$, $1$, and the end points of the essential intervals. It is an invariant boundary of $G$, and $D_0(hGh^{-1})=h(D_0(G))$ for $h\in Q$. By {prf:ref}`thm-lusin-novikov` it is enumerated by Borel functions of $G$.

*Step 2: the class.* Let $\mathcal{C}$ be the set of all $G\in\mathrm{Sub}(Q)$ such that $A_J$ is abelian for every gap $J$ of $D_0(G)$. By {prf:ref}`lem-stabilisers-of-gaps` the elements $s_n(G)$ that belong to $G_J$ are dense in $G_J$, where $s_n$ is as in {prf:ref}`prop-borel-dense-sequences`. So $A_J$ is abelian if and only if the restrictions to $J$ of these elements commute, and $\mathcal{C}$ is Borel. Since $D_0(hGh^{-1})=h(D_0(G))$, the set $\mathcal{C}$ is invariant under conjugation.

Let $G$ be a closed subgroup of $Q$ with only countably many orbitals. We show that the end points of every orbital $J=(a,b)$ of $G$ belong to $\overline{D_0(G)}$. The group $G_J=\{g\in G:g(J)=J\}$ is closed, and it has countable index, because the intervals $g(J)$ with $g\in G$ are orbitals of $G$. So it is open by {prf:ref}`prop-index`. Let $s\in J$. The set of all $g\in G_J$ with $g(s)>s$ is a nonempty open subset of $G$. It is contained in the union of the countably many sets $Z(G,K)$, where $K$ is an orbital of $G$ with $s\in K\subseteq J$. By {prf:ref}`thm-baire-category` one of these orbitals $K$ is essential. Then $a\le\inf K<s<\sup K\le b$. Since $s$ can be chosen arbitrarily close to $a$ and to $b$, the claim follows. Now let $J$ be a gap of $D_0(G)$ and $g\in G_J$. If $g$ fixed a point of $J$ and moved another point of $J$, then an end point of an orbital of $g$ would belong to $J$, which is impossible. So $A_J$ acts freely, and it is abelian by {prf:ref}`lem-free-actions-on-an-interval`. Hence $G\in\mathcal{C}$. The second claim of (1) follows from {prf:ref}`lem-groups-without-crossed-elements`.

*Step 3: the boundary.* For $G\in\mathcal{C}$ let $D_G$ consist of the points of $D_0(G)$ and of the end points of all orbitals $K\subseteq J$ of elements of $G_J$, for all gaps $J$ of $D_0(G)$. Conjugation by $\lambda_J$ turns $A_J$ into an abelian subgroup of $Q$. By {prf:ref}`lem-groups-without-crossed-elements` it has only countably many orbitals, and for each orbital the corresponding set $Z$ contains a nonempty open set. Since the restriction map from $G_J$ to $\mathrm{Homeo}_+(J)$ is continuous, every orbital $K\subseteq J$ of an element of $G_J$ is an orbital of some $s_n(G)\in G_J$. So $D_G$ is countable and enumerated by Borel functions of $G$. It is an invariant boundary of $G$, and (3) holds. Let $O$ be a gap of $D_G$, and let $g\in G$ with $g(O)=O$. Then $O$ is contained in a gap $J$ of $D_0(G)$, and $g\in G_J$. If $g$ fixed a point of $O$ and moved another point of $O$, then an end point of an orbital $K\subseteq J$ of $g$ would belong to $O$. So $A_O$ acts freely.
:::

In the situation of this proposition the groups $A_J$ need not be countable, so the structures of {prf:ref}`thm-locally-roelcke-precompact-interval-groups` are not available. We use metric structures instead. The next theorem is stated here in the form that we need.

:::{prf:theorem} Uniformly locally compact metric structures
:label: thm-uniformly-locally-compact-metric-structures

For $i\in\mathbb{N}$ let $n_i\ge1$ be an integer and $K_i>0$ a real number. Let $r\in(0,1)$ be rational, and let $N_\varepsilon\ge1$ be an integer for every rational number $\varepsilon\in(0,r)$. Let $\mathcal{M}$ be the set of all sequences $M=(d,P_0,P_1,\dots)$ with the following properties.

- (a) $d\colon\mathbb{N}\times\mathbb{N}\to[0,1]$ is a pseudometric, and $P_i\colon\mathbb{N}^{n_i}\to[0,1]$ satisfies $|P_i(x)-P_i(y)|\le K_i\max_jd(x_j,y_j)$ for all $x,y\in\mathbb{N}^{n_i}$.
- (b) For every rational number $\varepsilon\in(0,r)$, every $x\in\mathbb{N}$, and every $\delta>0$ there are $y_1,\dots,y_{N_\varepsilon}\in\mathbb{N}$ such that for every $z\in\mathbb{N}$ with $d(x,z)\le r-\delta$ there is $i$ with $d(y_i,z)<\varepsilon+\delta$.

Then $\mathcal{M}$ is a Borel subset of a product of countably many copies of $[0,1]$. For $M\in\mathcal{M}$ let $\widehat M$ be the completion of the metric space that is obtained from $(\mathbb{N},d)$ by identifying points at distance $0$. For $M,M'\in\mathcal{M}$ let $M\cong M'$ if there is an isometry from $\widehat M$ onto $\widehat{M'}$ that carries the continuous extension of $P_i$ to $\widehat M$ to that of $P'_i$ for every $i$. The equivalence relation $\cong$ on $\mathcal{M}$ admits classification by countable structures.
:::

The proof of this theorem is left out. The theorem is a special case of the following fact. If all separable complete models of a countable theory in infinitary continuous logic are locally compact, then isomorphism of these models, given by dense sequences every tail of which is dense, admits classification by countable structures. Condition (b) says that certain sentences of continuous logic hold in $\widehat M$. In every model of these sentences the closed balls of radius $r/2$ are totally bounded, hence compact. One obtains a dense sequence every tail of which is dense from the sequence $0,1,2,\dots$ in $\widehat M$ by repeating every term infinitely often.

:::{prf:theorem} Groups with countably many orbitals
:label: thm-interval-groups-with-countably-many-orbitals

Let $Q=\mathrm{Homeo}_+(I)$. There is a Borel set $\mathcal{C}\subseteq\mathrm{Sub}(Q)$ that is invariant under conjugation by elements of $Q$, and that contains all closed subgroups of $Q$ with only countably many orbitals, all closed subgroups without crossed elements, and all closed abelian subgroups, such that conjugacy on $\mathcal{C}$ is Borel bireducible with isomorphism of countable graphs. The same is true for conjugacy on the Borel set of all closed abelian subgroups of $Q$.
:::

:::{prf:proof}
Let $\mathcal{C}$ and $D_G$ be as in {prf:ref}`prop-canonical-boundaries`. For $G\in\mathcal{C}$ let $B_G=D_G^+$ be the invariant boundary of {prf:ref}`lem-refined-boundaries`. It is enumerated by Borel functions of $G$, and $B_{hGh^{-1}}=h(B_G)$ for $h\in Q$. Let $\mathcal{J}_G$ be the set of the gaps of $B_G$. Let $s_n$ be as in {prf:ref}`prop-borel-dense-sequences` for $X=Q$. A translation of $\mathbb{R}$ is a map $x\mapsto x+b$, and an increasing affine map is a map $x\mapsto ax+b$ with $a>0$.

*Step 1: charts.* For every $G\in\mathcal{C}$ and every gap $J\in\mathcal{J}_G$ we choose an increasing homeomorphism $\varphi_J=\varphi_J^G\colon J\to\mathbb{R}$ such that

$$
\tau_{g,J}=\varphi_{g(J)}\circ g\circ\varphi_J^{-1}\quad\text{is a translation of }\mathbb{R}\text{ for all }g\in G\text{ and }J\in\mathcal{J}_G.
$$ (eq-translations-in-charts)

As in Step 2 of the proof of {prf:ref}`thm-locally-roelcke-precompact-interval-groups`, we choose in a Borel way one gap in each orbit of $G$ on $\mathcal{J}_G$. Let $J$ be one of these gaps, and let $x_J$ be its midpoint. If $J$ is trivial, let $\varphi_J=\chi\lambda_J^{-1}$, where $\chi\colon(0,1)\to\mathbb{R}$ is a fixed increasing homeomorphism. If $J$ is cyclic, let $c$ be the generator of $A_J$ that moves points to the right. Let $\varphi_J$ be the increasing homeomorphism that maps $[x_J,c(x_J)]$ onto $[0,1]$ by an affine map and satisfies $\varphi_J(c(x))=\varphi_J(x)+1$ for $x\in J$. If $J$ is minimal, there is an increasing homeomorphism $\varphi_J\colon J\to\mathbb{R}$ that conjugates $A_J$ to a dense group of translations, and by composition with an increasing affine map we obtain $\varphi_J(x_J)=0$ and $\varphi_J(x'_J)=1$ for a second point $x'_J\in J$, say $x'_J=\lambda_J(2/3)$. This determines $\varphi_J$. Indeed, let $a_n$ be a sequence of elements of $A_J$ that move points to the right such that $a_n(x_J)\to x_J$, and for $x>x_J$ in $J$ let $m_n(x)$ be the greatest integer $m$ with $a_n^m(x_J)\le x$. If $a_n$ corresponds to the translation by $t_n>0$, then $t_n\to0$ and $m_n(x)=\lfloor\varphi_J(x)/t_n\rfloor$. So

$$
\varphi_J(x)=\lim_{n\to\infty}\frac{m_n(x)}{m_n(x'_J)}\qquad(x\in J,\ x>x_J).
$$

We can take the maps $a_n$ among the restrictions of the elements $s_k(G)$ of $G_J$. For $x\le x_J$ let $a$ be the first of these restrictions with $a(x)>x_J$. Then $\varphi_J(x)=\varphi_J(a(x))-\varphi_J(a(x_J))$, and the formula applies to $a(x)$ and $a(x_J)$. So $\varphi_J(x)$ is a Borel function of $G$, $J$, and $x$ in all three cases. In each case $\varphi_J$ conjugates $A_J$ to a group of translations. If $J'\ne J$ is another gap in the orbit of $J$, let $k_{J'}$ be the first of the elements $s_n(G)$ with $s_n(G)(J)=J'$, which exists by {prf:ref}`lem-stabilisers-of-gaps`. Let $\varphi_{J'}=\varphi_Jk_{J'}^{-1}$, and let $k_J=1$. If $J_1$ is in the orbit of $J$ and $g\in G$, then $\varphi_{g(J_1)}g\varphi_{J_1}^{-1}=\varphi_Jk_{g(J_1)}^{-1}gk_{J_1}\varphi_J^{-1}$, and $k_{g(J_1)}^{-1}gk_{J_1}\in G_J$. This proves {eq}`eq-translations-in-charts`. For $g,h\in G$ we have $\tau_{gh,J}=\tau_{g,h(J)}\tau_{h,J}$.

*Step 2: adjusted conjugacies.* Let $G\in\mathcal{C}$, $h\in Q$, and $G'=hGh^{-1}$. We write $\varphi'_J$ for the charts of $G'$. We show that there is $h'\in Q$ with $h'(B_G)=B_{G'}$ and $h'gh'^{-1}=hgh^{-1}$ for all $g\in G$ such that $\varphi'_{h'(J)}h'\varphi_J^{-1}$ is an increasing affine map for all $J\in\mathcal{J}_G$. Let $J$ be one of the gaps that were chosen for $G$ in Step 1. If $J$ is trivial or cyclic, let $l_J=\varphi'^{-1}_{h(J)}\varphi_J$. If $J$ is cyclic, then $\varphi_J$ conjugates the generator of $A_J$ that moves points to the right to the translation by $1$. By the construction $\varphi'_{h(J)}$ has the same property for $A_{h(J)}$, and conjugation by $h$ carries the first generator to the second one. So $l_J(g(x))=hgh^{-1}(l_J(x))$ for $g\in G_J$ and $x\in J$. If $J$ is minimal, let $l_J=h|_J$. We show that $\psi=\varphi'_{h(J)}h\varphi_J^{-1}$ is affine in this case. This map conjugates a dense group of translations $x\mapsto x+t$, $t\in T$, to a group of translations. So there is an increasing homomorphism $\kappa\colon T\to\mathbb{R}$ with $\psi(x+t)=\psi(x)+\kappa(t)$ for $x\in\mathbb{R}$ and $t\in T$. An increasing homomorphism on a dense subgroup of $\mathbb{R}$ is the multiplication by a number $\alpha\ge0$: for $t,u\in T$ with $t,u>0$ and integers $m,n>0$ the inequality $mt<nu$ implies $m\kappa(t)\le n\kappa(u)$. So $u\kappa(t)\le t\kappa(u)$, and by symmetry equality holds. Hence $\psi(t)=\psi(0)+\alpha t$ for $t\in T$, and by continuity for all $t\in\mathbb{R}$. Since $\psi$ is injective, $\alpha>0$. Now {prf:ref}`lem-adjustment-on-gaps` gives $h'\in Q$ that agrees with $h$ on $\overline{B_G}$ and with $l_J$ on the chosen gaps $J$, such that $h'gh'^{-1}=hgh^{-1}$ for all $g\in G$. For $g\in G$ and a chosen gap $J$ we have on the gap $g(J)$

$$
\varphi'_{h'g(J)}\,h'\,\varphi_{g(J)}^{-1}=\bigl(\varphi'_{h'g(J)}\,(hgh^{-1})\,\varphi'^{-1}_{h'(J)}\bigr)\bigl(\varphi'_{h'(J)}\,l_J\,\varphi_J^{-1}\bigr)\bigl(\varphi_J\,g^{-1}\,\varphi_{g(J)}^{-1}\bigr).
$$

The first and the third factor are translations by {eq}`eq-translations-in-charts`, and the second one is affine.

*Step 3: metric structures.* Let $A$ be the group of increasing affine maps of $\mathbb{R}$ with its usual locally compact topology. Let $d_A$ be a metric on $A$ with values in $[0,1/2]$ that defines this topology and satisfies $d_A(uv,uw)=d_A(v,w)$. For example, identify the map $x\mapsto ax+b$ with the point $b+\mathrm{i}a$ of the upper half-plane and take the minimum of $1/2$ and the hyperbolic distance, for which $A$ acts by isometries from the left. Let $r\in(0,1/2)$ be rational such that the open ball of radius $r$ with centre $1$ in $A$ has compact closure. Then $(A,d_A)$ is complete, because a Cauchy sequence has a tail in a translate of this ball. Let $A_0$ be a countable dense subgroup of $A$.

For $G\in\mathcal{C}$ let $Y_G$ be the disjoint union of $B_G$ and $\mathcal{J}_G\times A$. We call the one-point subsets of $B_G$ and the sets $\{J\}\times A$ the components of $Y_G$. Points in different components have distance $1$, and $d((J,u),(J,v))=d_A(u,v)$. This is a separable complete metric space. The group $G$ acts on $Y_G$ by $g\cdot x=g(x)$ for $x\in B_G$ and $g\cdot(J,u)=(g(J),\tau_{g,J}u)$. This is an action by isometries. For fixed $y\in Y_G$ the map $g\mapsto g\cdot y$ is continuous on $G$: the stabiliser of the component of $y$ is open by {prf:ref}`lem-stabilisers-of-gaps`, and if $g$ runs through a coset of $G_J$, then $J'=g(J)$ is constant, and $\tau_{g,J}$ is the translation by $\varphi_{J'}(g(x_J))-\varphi_J(x_J)$. For $c\in A$ let $x\cdot c=x$ for $x\in B_G$ and $(J,u)\cdot c=(J,uc)$. We consider the following functions on powers of $Y_G$ with values in $[0,1]$.

- (a) The function $P$ on $Y_G$ that is $0$ on $B_G$ and $1$ elsewhere.
- (b) The function $L$ on $Y_G^2$ that is $1$ at $(y,z)$ if the component of $y$ lies to the left of the component of $z$ in $I$, and $0$ otherwise. Here the component $\{J\}\times A$ has the position of the gap $J$.
- (c) For $c\in A_0$ the function $M_c(y,z)=\inf_{w\in Y_G}\max\{d(y,w),d(w\cdot c,z)\}$ on $Y_G^2$.
- (d) For $n\ge1$ the function $R_n(y_1,\dots,y_n,z_1,\dots,z_n)=\inf_{g\in G}\max_{i\le n}d(g\cdot y_i,z_i)$ on $Y_G^{2n}$.

The functions $P$, $L$, and $M_c$ are $1$-Lipschitz for the maximum metrics on the powers of $Y_G$; for $P$ and $L$ this holds because different components have distance $1$. The functions $R_n$ are $2$-Lipschitz, because $G$ acts by isometries. Since $w\mapsto w\cdot c$ is continuous, $M_c(y,z)=0$ if and only if $z=y\cdot c$.

The points of $B_G$ and the points $(J,u)$ with $J\in\mathcal{J}_G$ and $u\in A_0$ form a countable dense subset of $Y_G$, which we enumerate by a sequence $(y_n)_{n\in\mathbb{N}}$, possibly with repetitions, by means of the Borel enumerations of $B_G$ and $\mathcal{J}_G$. Let $M(G)$ be the sequence of the restrictions of $d$ and of the functions in (a) to (d) to the points $y_n$, regarded as functions on powers of $\mathbb{N}$. These numbers are Borel functions of $G$. For $M_c$ it suffices to consider the points $w=y_k$. For $R_n$ it suffices to consider the elements $g=s_k(G)$, by the continuity of $g\mapsto g\cdot y$, and $\tau_{g,J}$ is given by a Borel function of $G$, $g$, and $J$. For rational $\varepsilon\in(0,r)$ let $N_\varepsilon$ be a number such that the open ball of radius $r$ with centre $1$ in $A$ is covered by $N_\varepsilon$ open balls of radius $\varepsilon$. By left invariance the same number suffices for every open ball of radius $r$ in $Y_G$, since $r<1$. The centres can be approximated by points $y_n$, so condition (b) of {prf:ref}`thm-uniformly-locally-compact-metric-structures` holds. So this theorem applies to the structures $M(G)$, and the completion of $M(G)$ is $Y_G$ with the functions in (a) to (d). It remains to show that $G$ and $G'$ in $\mathcal{C}$ are conjugate if and only if there is an isometry from $Y_G$ onto $Y_{G'}$ that preserves these functions.

*Step 4: conjugate groups have isomorphic structures.* Let $G'=hGh^{-1}$, and let $h'$ be as in Step 2. Define $S\colon Y_G\to Y_{G'}$ by $S(x)=h'(x)$ for $x\in B_G$ and $S(J,u)=(h'(J),\varphi'_{h'(J)}h'\varphi_J^{-1}u)$. This is an isometry onto $Y_{G'}$ that preserves $P$, $L$, and $M_c$. By {eq}`eq-translations-in-charts` and the equation $h'g=(h'gh'^{-1})h'$ we have $S(g\cdot y)=(h'gh'^{-1})\cdot S(y)$ for $g\in G$ and $y\in Y_G$. Since $h'Gh'^{-1}=G'$, the map $S$ preserves the functions $R_n$.

*Step 5: isomorphic structures give conjugate groups.* Let $S\colon Y_G\to Y_{G'}$ be a surjective isometry that preserves the functions in (a) to (d). It maps components onto components, and it maps $B_G$ onto $B_{G'}$. For $J\in\mathcal{J}_G$ let $S(\{J\}\times A)=\{J'\}\times A$ and $S(J,u)=(J',S_J(u))$. Since $S$ preserves $M_c$, we have $S_J(uc)=S_J(u)c$ for $u\in A$ and $c\in A_0$, and by continuity for all $c\in A$. So $S_J(u)=a_Ju$ with $a_J=S_J(1)\in A$. Let $h$ be equal to $S$ on $B_G$ and to $\varphi'^{-1}_{J'}a_J\varphi_J$ on $J$ for $J\in\mathcal{J}_G$. Since $S$ preserves $L$, this is an increasing bijection from the union of $B_G$ and all its gaps onto the corresponding set for $G'$. These sets are dense in $I$, so $h$ extends to an element of $Q$, which we also denote by $h$ ({prf:ref}`lem-increasing-maps-on-dense-sets`(1)).

For $y\in Y_G$ let $e(y)=y$ if $y\in B_G$, and $e(y)=\varphi_J^{-1}(u(0))$ if $y=(J,u)$. This is a continuous map $e\colon Y_G\to I$, its image is the union of $B_G$ and all its gaps, and $e(g\cdot y)=g(e(y))$ for $g\in G$. Let $e'\colon Y_{G'}\to I$ be the corresponding map for $G'$. By the definition of $h$ we have $e'(S(y))=h(e(y))$. Let $g\in G$ and $y_1,\dots,y_n\in Y_G$. Then $R_n(y_1,\dots,y_n,g\cdot y_1,\dots,g\cdot y_n)=0$. Since $S$ preserves $R_n$, there are $g_k\in G'$ such that $g_k\cdot S(y_i)\to S(g\cdot y_i)$ for $k\to\infty$ and $i=1,\dots,n$. We apply $e'$ and obtain $g_k(h(e(y_i)))\to h(g(e(y_i)))$. So for every finite subset $E$ of the dense set $h(e(Y_G))$ there are elements of $G'$ that are arbitrarily close to $hgh^{-1}$ at the points of $E$. By {prf:ref}`lem-increasing-maps-on-dense-sets`(2) the map $hgh^{-1}$ belongs to the closed group $G'$. Hence $hGh^{-1}\subseteq G'$, and the same argument for $S^{-1}$ gives $h^{-1}G'h\subseteq G$. So $hGh^{-1}=G'$.

*Step 6: conclusion.* By Steps 3 to 5 and {prf:ref}`thm-uniformly-locally-compact-metric-structures` conjugacy on $\mathcal{C}$ admits classification by countable structures. The set of closed abelian subgroups is a Borel subset of $\mathcal{C}$ by {prf:ref}`prop-space-of-closed-subgroups`(4), and it contains the set $\mathcal{Z}$ of {prf:ref}`thm-cyclic-groups-of-interval-homeomorphisms`. So isomorphism of countable graphs is Borel reducible to conjugacy on both sets.
:::

(sec-self-normalising-interval-groups)=
## Groups that are equal to their normaliser

We use the orders $A(L)\cong\omega^L$ of {prf:ref}`lem-powers-of-omega-over-linear-orders` to encode well-orders.

:::{prf:theorem} Self-normalising groups
:label: thm-self-normalising-interval-groups

Let $Q=\mathrm{Homeo}_+(I)$, and for $\Gamma\in\mathrm{Sub}(Q)$ let $N_Q(\Gamma)=\{q\in Q:q\Gamma q^{-1}=\Gamma\}$ be the normaliser of $\Gamma$. The set of all $\Gamma\in\mathrm{Sub}(Q)$ with $N_Q(\Gamma)=\Gamma$ is complete coanalytic. So is the set of all such groups that are isomorphic to $Q^{\mathbb{N}}$, as a subset of the Borel set of all closed subgroups of $Q$ that are isomorphic to $Q^{\mathbb{N}}$.
:::

:::{prf:proof}
We have $N_Q(\Gamma)\ne\Gamma$ if and only if there is $q\in Q$ with $q\Gamma q^{-1}=\Gamma$ and $q\notin\Gamma$. By {prf:ref}`prop-space-of-closed-subgroups` this is a projection of a Borel set. So the two sets are coanalytic; the set of the groups that are isomorphic to $Q^{\mathbb{N}}$ is Borel by {prf:ref}`thm-powers-of-the-interval-group`.

For $A\in\mathrm{LO}$ let $\Delta_A$ be the group of all elements of $Q$ that are the identity outside the union of the intervals $J_i(A)$ of {prf:ref}`lem-intervals-in-a-prescribed-order`. By {prf:ref}`lem-pasting-on-disjoint-intervals` it is isomorphic to $Q^{\mathbb{N}}$, and it is the image of $\{A\}\times Q^{\mathbb{N}}$ under the map $\pi$ of {prf:ref}`lem-intervals-in-a-prescribed-order`(3). So $A\mapsto\Delta_A$ is a Borel map by {prf:ref}`prop-space-of-closed-subgroups`(2). The moving intervals of $\Delta_A$ are the intervals $J_i(A)$. If $q\in N_Q(\Delta_A)$, then there is an automorphism $f_q$ of $A$ with $q(J_i(A))=J_{f_q(i)}(A)$ for all $i$, and $q\mapsto f_q$ is a homomorphism. Let $f_q$ be the identity. Then $q$ fixes the end points of all intervals $J_i(A)$. Let $x$ be a point outside the union of these intervals. Since the union is dense, there are points $y$ of the union that are arbitrarily close to $x$, and the interval $J_i(A)$ that contains $y$ has an end point between $x$ and $y$. So $q(x)=x$ by continuity, and $q\in\Delta_A$. For every automorphism $f$ of $A$ the homeomorphism $q_f$ of {prf:ref}`lem-intervals-in-a-prescribed-order`(2) belongs to $N_Q(\Delta_A)$. Hence $N_Q(\Delta_A)/\Delta_A$ is isomorphic to the group $\mathrm{Aut}(A)$ of automorphisms of $A$. For $L\in\mathrm{LO}$ let $f(L)=\Delta_{A(L)}$. By {prf:ref}`lem-powers-of-omega-over-linear-orders` the group $\mathrm{Aut}(A(L))$ is trivial if and only if $L\in\mathrm{WO}$. So both sets are complete coanalytic by {prf:ref}`lem-well-orders-and-completeness`(2).
:::

(sec-real-flows-on-the-interval)=
## Groups isomorphic to the real line

:::{prf:lemma} Actions of the real line
:label: lem-real-flows-on-the-interval

Let $Q=\mathrm{Homeo}_+(I)$.

1. Let $f\colon\mathbb{R}\to Q$ be a nontrivial continuous homomorphism, and let $x\in I$ be a point that is not fixed by $f(\mathbb{R})$. Then $t\mapsto f(t)(x)$ is a homeomorphism from $\mathbb{R}$ onto the moving interval of $f(\mathbb{R})$ that contains $x$. The group $f(\mathbb{R})$ is closed in $Q$, and $f$ is an isomorphism of topological groups from $\mathbb{R}$ onto $f(\mathbb{R})$.
2. The set of all $\Gamma\in\mathrm{Sub}(Q)$ that are isomorphic to $\mathbb{R}$ as topological groups is Borel.
:::

:::{prf:proof}
(1) Suppose that $f(t)(x)=x$ for some $t\ne0$. If $m>0$ is an integer and $g=f(t/m)$, then $g^m(x)=x$, and $g(x)=x$ because $g$ is increasing. So $f(s)(x)=x$ for all rational multiples $s$ of $t$, and by continuity for all $s\in\mathbb{R}$. Hence for the given point $x$ the continuous map $t\mapsto f(t)(x)$ is injective. So it is strictly monotone, and it is a homeomorphism onto an open interval, the orbit of $x$. The end points of an orbit are fixed by $f(\mathbb{R})$. So the orbit of $x$ is the moving interval $J$ that contains $x$. Let $f(t_k)\to g\in Q$. Then $g(J)=J$ and $f(t_k)(x)\to g(x)\in J$, so $t_k$ converges to a number $t$, and $g=f(t)$. The same argument shows that $f^{-1}$ is continuous.

(2) Let $\mathcal{F}$ be the set of all homomorphisms $f\colon\mathbb{Q}\to Q$ that are continuous for the usual topology of $\mathbb{Q}$. It is a Borel subset of $Q^{\mathbb{Q}}$, because a homomorphism $f$ is continuous if and only if for every $n$ there is $m$ with $|f(t)(x)-x|<1/n$ for all $x\in I$ and all $t\in\mathbb{Q}$ with $|t|<1/m$. Every $f\in\mathcal{F}$ has a unique extension to a continuous homomorphism from $\mathbb{R}$ to $Q$. Indeed, if $t_k\in\mathbb{Q}$ and $t_k\to t\in\mathbb{R}$, then the maximum of $|f(t_k)(x)-f(t_l)(x)|$ over $x\in I$ is equal to that of $|f(t_k-t_l)(x)-x|$, and the same holds for $-t_k$ and $-t_l$. So $f(t_k)$ and $f(t_k)^{-1}$ converge uniformly. The limits are inverse to each other, so $f(t_k)$ converges in $Q$. The limit depends only on $t$. The extension is a homomorphism because the multiplication of $Q$ is continuous, and it is continuous at $0$, hence everywhere, because the condition on $n$ and $m$ passes to real numbers $t$ with $\le1/n$ in place of $<1/n$.

Fix an enumeration of $\mathbb{Q}\cap(0,1)$. For $f\in\mathcal{F}$ with $f\ne1$ let $s(f)$ be the first rational number that is not fixed by $f(\mathbb{Q})$, and let $b(f)=\sup\{f(t)(s(f)):t\in\mathbb{Q}\}$. Let $\mathcal{F}_0$ be the Borel set of all $f\in\mathcal{F}$ with $f\ne1$ such that $f(1)(s(f))$ is the midpoint of $s(f)$ and $b(f)$. The map $f\mapsto\overline{f(\mathbb{Q})}$ from $\mathcal{F}_0$ to $\mathrm{Sub}(Q)$ is Borel by {prf:ref}`prop-space-of-closed-subgroups`(2), and by (1) its values are isomorphic to $\mathbb{R}$. Let $\Gamma\in\mathrm{Sub}(Q)$ be isomorphic to $\mathbb{R}$, and let $f\colon\mathbb{R}\to\Gamma$ be an isomorphism of topological groups. The other isomorphisms of topological groups are the maps $t\mapsto f(ct)$ with $c\ne0$. The number $s$ and the right end point $b$ of the moving interval that contains $s$ depend only on $\Gamma$. By (1) there is exactly one $c$ for which $f(c)(s)$ is the midpoint of $s$ and $b$, and $c\ne0$. So $\Gamma$ is the value of our map at exactly one point of $\mathcal{F}_0$. Hence the map is injective, its image is the set of all $\Gamma$ that are isomorphic to $\mathbb{R}$, and this set is Borel by {prf:ref}`thm-lusin-souslin`.
:::

:::{prf:lemma} Order automorphisms of the rational numbers
:label: lem-bounded-automorphisms-of-the-rationals

Let $B$ be the group of all automorphisms of the ordered set $(\mathbb{Q},<)$ that are the identity outside some bounded interval. Every element of $B$ is a commutator of two elements of $B$. So $B$ is a nontrivial perfect group, and no group that has a subgroup with a quotient isomorphic to $B$ is solvable.
:::

:::{prf:proof}
Let $g\in B$, and let $a<b$ be rational numbers such that $g$ is the identity outside $[a,b]$. Choose a strictly increasing family $(c_n)_{n\in\mathbb{Z}}$ of rational numbers with $c_0=a$ and $c_1=b$ that has rational limits for $n\to\infty$ and for $n\to-\infty$. Let $h\in B$ map $[c_n,c_{n+1}]\cap\mathbb{Q}$ onto $[c_{n+1},c_{n+2}]\cap\mathbb{Q}$ by an increasing affine map for every $n\in\mathbb{Z}$, and let $h$ be the identity elsewhere. For $j\ge0$ the automorphism $h^jgh^{-j}$ is the identity outside $[c_j,c_{j+1}]$. So there is $k\in B$ that agrees with $h^jgh^{-j}$ on $[c_j,c_{j+1}]$ for all $j\ge0$ and is the identity elsewhere. Then $hkh^{-1}$ agrees with $h^jgh^{-j}$ on $[c_j,c_{j+1}]$ for all $j\ge1$ and is the identity elsewhere. So $khk^{-1}h^{-1}=k(hkh^{-1})^{-1}=g$. Subgroups and quotients of solvable groups are solvable, and a solvable perfect group is trivial ({prf:ref}`prop-derived-series`).
:::

:::{prf:theorem} Solvable quotients of normalisers
:label: thm-solvable-normaliser-quotients

Let $Q=\mathrm{Homeo}_+(I)$, and for $\Gamma\in\mathrm{Sub}(Q)$ let $N_Q(\Gamma)=\{q\in Q:q\Gamma q^{-1}=\Gamma\}$ be the normaliser of $\Gamma$. Let $\mathcal{R}$ be the Borel set of all $\Gamma\in\mathrm{Sub}(Q)$ that are isomorphic to $\mathbb{R}$ as topological groups.

1. The set of all $\Gamma\in\mathrm{Sub}(Q)$ for which the group $N_Q(\Gamma)/\Gamma$ is solvable is complete coanalytic. So is the set of all such groups in $\mathcal{R}$, as a subset of $\mathcal{R}$.
2. The set of all pairs $(\Gamma,\Delta)\in\mathcal{R}\times\mathcal{R}$ for which the abstract groups $N_Q(\Gamma)/\Gamma$ and $N_Q(\Delta)/\Delta$ are isomorphic is not analytic.
:::

:::{prf:proof}
The set $\mathcal{R}$ is Borel by {prf:ref}`lem-real-flows-on-the-interval`(2).

*Step 1: the upper bound.* For $n\ge0$ define words $\delta_n$ in $2^n$ variables by $\delta_0(x)=x$ and $\delta_{n+1}(x,y)=[\delta_n(x),\delta_n(y)]$, where $x$ and $y$ are disjoint lists of $2^n$ variables. We show by induction that for every group $G$ the derived subgroup $G^{(n)}$ is generated by the set $V_n$ of all values of $\delta_n$ in $G$. Let this be true for $n$. The subgroup $\langle V_{n+1}\rangle$ is normal, because $V_{n+1}$ is invariant under conjugation. The images of the elements of $V_n$ in $G/\langle V_{n+1}\rangle$ commute, so the image of $G^{(n)}$ is abelian, and $G^{(n+1)}\subseteq\langle V_{n+1}\rangle\subseteq G^{(n+1)}$. Hence $N_Q(\Gamma)/\Gamma$ is not solvable if and only if for every $n$ there are $q_1,\dots,q_{2^n}\in Q$ with $q_i\Gamma q_i^{-1}=\Gamma$ for all $i$ and $\delta_n(q_1,\dots,q_{2^n})\notin\Gamma$. By {prf:ref}`prop-space-of-closed-subgroups`(3) the set of these groups $\Gamma$ is analytic.

*Step 2: diagonal actions.* Let $\chi\colon(0,1)\to\mathbb{R}$ be an increasing homeomorphism, and for $t\in\mathbb{R}$ let $T_t\in Q$ be the extension of the map $x\mapsto\chi^{-1}(\chi(x)+t)$. For $A\in\mathrm{LO}$ let $f_A(t)=\pi(A,(T_t,T_t,\dots))$, where $\pi$ is the map of {prf:ref}`lem-intervals-in-a-prescribed-order`(3), and let $\Gamma_A=f_A(\mathbb{R})$. By {prf:ref}`lem-real-flows-on-the-interval`(1) the group $\Gamma_A$ belongs to $\mathcal{R}$, and its moving intervals are the intervals $J_i(A)$. The map $A\mapsto\Gamma_A$ is Borel. Let $\chi_i=\chi\lambda_J^{-1}$ for $J=J_i(A)$. So $\chi_i$ conjugates the restriction of $f_A(t)$ to $J_i(A)$ to the translation $x\mapsto x+t$ of $\mathbb{R}$.

Let $q\in N_Q(\Gamma_A)$. There is an automorphism $f_q$ of $A$ with $q(J_i(A))=J_{f_q(i)}(A)$ for all $i$. Conjugation by $q$ induces a continuous automorphism of $\Gamma_A\cong\mathbb{R}$, so there is $c_q\ne0$ with $qf_A(t)q^{-1}=f_A(c_qt)$ for all $t$. Since $q$ is increasing, $c_q>0$. The map $\psi_i=\chi_{f_q(i)}q\chi_i^{-1}$ satisfies $\psi_i(x+t)=\psi_i(x)+c_qt$. So there are numbers $b_i$ with $\psi_i(x)=c_qx+b_i$ for all $x\in\mathbb{R}$. Conversely, let $f$ be an automorphism of $A$, let $c>0$, and let $(b_i)\in\mathbb{R}^{\mathbb{N}}$. The maps $J_i(A)\to J_{f(i)}(A)$ that correspond to $x\mapsto cx+b_i$ under $\chi_i$ and $\chi_{f(i)}$ form an increasing bijection between dense subsets of $I$. Its extension $q\in Q$ ({prf:ref}`lem-increasing-maps-on-dense-sets`(1)) belongs to $N_Q(\Gamma_A)$, and $q$ is determined by $f$, $c$, and $(b_i)$. The elements of $\Gamma_A$ are those for which $f$ is the identity, $c=1$, and $(b_i)$ is constant.

*Step 3: the two cases.* Suppose that the only automorphism of $A$ is the identity. Then by Step 2 the group $N_Q(\Gamma_A)$ is isomorphic to the group $E$ of all pairs $(c,(b_i))$ with $c>0$ and $(b_i)\in\mathbb{R}^{\mathbb{N}}$ and with the multiplication $(c,(b_i))(c',(b'_i))=(cc',(cb'_i+b_i))$, and $N_Q(\Gamma_A)/\Gamma_A$ is isomorphic to the quotient $E_0$ of $E$ by the subgroup of the pairs $(1,(b,b,\dots))$. The group $E_0$ does not depend on $A$, and it is solvable, because the pairs with $c=1$ form an abelian normal subgroup of $E$ with an abelian quotient. In the general case $q\mapsto f_q$ is a homomorphism from $N_Q(\Gamma_A)$ onto $\mathrm{Aut}(A)$ that is trivial on $\Gamma_A$. So $\mathrm{Aut}(A)$ is a quotient of $N_Q(\Gamma_A)/\Gamma_A$.

For $L\in\mathrm{LO}$ let $A=A(L)$ be the order of {prf:ref}`lem-powers-of-omega-over-linear-orders`. If $L\in\mathrm{WO}$, then $N_Q(\Gamma_A)/\Gamma_A$ is isomorphic to $E_0$, so it is solvable. If $L\notin\mathrm{WO}$, then $\mathrm{Aut}(A)$ has a subgroup isomorphic to $\mathrm{Aut}(\mathbb{Q},<)$, and $N_Q(\Gamma_A)/\Gamma_A$ is not solvable by {prf:ref}`lem-bounded-automorphisms-of-the-rationals`. So (1) follows from Step 1 and {prf:ref}`lem-well-orders-and-completeness`(2). For (2) fix $L_0\in\mathrm{WO}$ and let $\Delta=\Gamma_{A(L_0)}$. Then $L\in\mathrm{WO}$ if and only if $N_Q(\Gamma_{A(L)})/\Gamma_{A(L)}$ is isomorphic to $N_Q(\Delta)/\Delta$. If the set in (2) were analytic, then $\mathrm{WO}$ would be analytic as its preimage under the Borel map $L\mapsto(\Gamma_{A(L)},\Delta)$. This contradicts {prf:ref}`prop-lo-wo`.
:::

(sec-closed-derived-series-interval-groups)=
## The closed derived series

The closed derived series $G^{[\alpha]}$ of a topological group $G$ is defined in {prf:ref}`def-closed-derived-series`. For a discrete group it is the transfinite derived series.

:::{prf:lemma} The last term of the closed derived series
:label: lem-stable-term-of-the-closed-derived-series

Let $G$ be a Polish group. There is a countable ordinal $\alpha$ with $G^{[\beta]}=G^{[\alpha]}$ for all $\beta\ge\alpha$. The group $G^{[\infty]}=G^{[\alpha]}$ satisfies $G^{[\infty]}=\overline{[G^{[\infty]},G^{[\infty]}]}$, and it contains every closed subgroup $F$ of $G$ with $F=\overline{[F,F]}$.
:::

:::{prf:proof}
Let $\mathcal{U}$ be a countable base of the topology of $G$. If $G^{[\alpha+1]}\ne G^{[\alpha]}$, there is $U\in\mathcal{U}$ that meets $G^{[\alpha]}$ and is disjoint from $G^{[\alpha+1]}$. Since the series is decreasing, different ordinals $\alpha$ need different sets $U$. So $G^{[\alpha+1]}=G^{[\alpha]}$ for some countable ordinal $\alpha$, and then the series is constant from $\alpha$ on. If $F=\overline{[F,F]}$, then $F\subseteq G^{[\alpha]}$ for all $\alpha$ by induction.
:::

The next examples give all countable lengths.

:::{prf:definition} Generalised McLain groups
:label: def-generalised-mclain-groups

Let $A$ be a countable totally ordered set. For a transitive relation $R$ on $A$ that is contained in the order $<$ of $A$ let $U_R$ be the set of all matrices $x=(x_{ij})_{i,j\in A}$ with rational entries such that $x_{ii}=1$ for all $i$, $x_{ij}=0$ if $i\ne j$ and not $i\mathrel{R}j$, and only finitely many entries $x_{ij}$ with $i\ne j$ are different from $0$. If $R$ is the order $<$, we write $U_A$ for $U_R$. With the multiplication of matrices $U_A$ is the *generalised McLain group* of $A$.
:::

We show below that the sets $U_R$ are groups.

:::{prf:theorem} Derived series of generalised McLain groups
:label: thm-derived-series-of-mclain-groups

Let $A$ be a countable totally ordered set. With the multiplication of matrices $U_A$ is a countable group. We regard it as a discrete group.

1. Every finitely generated subgroup of $U_A$ is nilpotent. The group $U_A$ is left-orderable. More precisely, for $x\in U_A$ and $j\in A$ let $x_{*j}=(x_{ij})_{i\in A}$ be the column of $x$ with the index $j$. Enumerate $A$, and for $x\ne y$ in $U_A$ let $x<y$ if $x_{ij}<y_{ij}$, where $j$ is the first element of $A$ in the enumeration with $x_{*j}\ne y_{*j}$ and $i$ is the greatest element of the ordered set $A$ with $x_{ij}\ne y_{ij}$. This is a left order of $U_A$.
2. $U_A^{[\infty]}=1$ if and only if $A$ has no subset that is isomorphic to the ordered set $\mathbb{Q}$.
3. If $A$ is a countable ordinal and $\alpha$ is an ordinal, then $U_A^{[\alpha]}=1$ if and only if $A\le2^\alpha$, with the exponentiation of ordinals. So for every countable ordinal $\alpha$ the least ordinal $\beta$ with $U_{2^\alpha}^{[\beta]}=1$ is $\alpha$.
:::

:::{prf:proof}
*Step 1: the groups $U_R$.* Let $R$ be a transitive relation that is contained in $<$. For $x,y\in U_R$ and $i\mathrel{R}j$ we have

$$
(xy)_{ij}=x_{ij}+y_{ij}+\sum_{k:\,i\mathrel{R}k\mathrel{R}j}x_{ik}y_{kj}.
$$ (eq-product-in-mclain-groups)

So $U_R$ is closed under multiplication. If $x=1+n$ with $x\in U_R$, then $n$ is an upper triangular matrix with finitely many nonzero entries, all of them above the diagonal, so $n^m=0$ for some $m$, and $x^{-1}=\sum_{k<m}(-n)^k\in U_R$. So $U_R$ is a group. For $i\mathrel{R}j$ and $a\in\mathbb{Q}$ let $t_{ij}(a)\in U_R$ be the matrix whose only nonzero entry outside the diagonal is $a$ at the place $(i,j)$. We show that these elements generate $U_R$. Let $x\in U_R$ with $x\ne1$, let $j$ be the greatest index of a column of $x$ that is different from the column of the identity matrix, and let $y$ be the matrix that arises from $x$ when this column is replaced by the column of the identity matrix. Then $y\in U_R$. Let $z$ be the product of the commuting elements $t_{ij}(x_{ij})$ with $i\mathrel{R}j$ and $x_{ij}\ne0$. The row of $y$ with the index $j$ is that of the identity matrix, because $x_{jk}=0$ for $k>j$. So $zy=y+\sum_ix_{ij}E_{ij}y=y+\sum_ix_{ij}E_{ij}=x$, where the sums are over $i\mathrel{R}j$ and $E_{ij}$ are the matrix units. The claim follows by induction on the number of columns that are different from those of the identity matrix.

Let $R^2$ be the set of all pairs $(i,j)$ such that $i\mathrel{R}k\mathrel{R}j$ for some $k$. It is a transitive relation, and $R^2\subseteq R$. We show that

$$
[U_R,U_R]=U_{R^2}.
$$ (eq-commutators-in-mclain-groups)

By {eq}`eq-product-in-mclain-groups` the map that assigns to $x\in U_R$ the family of the entries $x_{ij}$ with $(i,j)\in R\setminus R^2$ is a homomorphism into an abelian group, and its kernel is $U_{R^2}$. So $[U_R,U_R]\subseteq U_{R^2}$. If $i\mathrel{R}k\mathrel{R}j$, then a direct computation gives $t_{ij}(a)=[t_{ik}(a),t_{kj}(1)]$. Since these elements generate $U_{R^2}$, equality holds.

*Step 2: proof of (1).* A finitely generated subgroup of $U_A$ is contained in the group of all $x\in U_A$ with $x_{ij}=0$ for $i\ne j$ unless $i$ and $j$ belong to a finite set $\{i_1<\dots<i_m\}$. For $k\ge1$ let $V_k$ be the group of those elements of this group for which $x_{i_ai_b}=0$ if $0<b-a<k$. For $x=1+n$ in $V_1$ and $y=1+n'$ in $V_k$ the entries of $xy-yx=nn'-n'n$ vanish at the places $(i_a,i_b)$ with $b-a\le k$. So the same holds for $[x,y]-1=(xy-yx)x^{-1}y^{-1}$, and $[V_1,V_k]\subseteq V_{k+1}$. Since $V_m=1$, the group $V_1$ is nilpotent.

Let $E$ be the vector space of the families $(v_i)_{i\in A}$ of rational numbers with finitely many nonzero entries. For $v\ne w$ in $E$ let $v<w$ if $v_i<w_i$ for the greatest $i$ with $v_i\ne w_i$. This is a total order on $E$ that is invariant under addition. Let $x\in U_A$, let $v\in E$ be different from $0$, and let $i$ be the greatest index with $v_i\ne0$. Then $(xv)_i=v_i$ and $(xv)_k=0$ for $k>i$. So $v>0$ implies $xv>0$, and the linear map $v\mapsto xv$ preserves the order of $E$. The columns of $xy$ are the products of $x$ with the columns of $y$. So if $y<z$ in the sense of (1), then $xy<xz$. The relation is a strict total order, because it compares the sequences of the columns lexicographically.

*Step 3: the relations $R_\alpha$.* Let $R_0$ be the order $<$ of $A$, $R_{\alpha+1}=R_\alpha^2$, and $R_\lambda=\bigcap_{\alpha<\lambda}R_\alpha$ for limit ordinals $\lambda$. These are transitive relations, and $U_A^{[\alpha]}=U_{R_\alpha}$ for all $\alpha$ by {eq}`eq-commutators-in-mclain-groups`. Let $R_\infty$ be the intersection of all $R_\alpha$. Since $A$ is countable, $R_\infty=R_\alpha$ for some $\alpha$, and $R_\infty^2=R_\infty$. We show that $i\mathrel{R_\infty}j$ if and only if $i<j$ and the interval $(i,j)$ of $A$ has a subset that is isomorphic to $\mathbb{Q}$. Let $S$ be the set of the pairs $(i,j)$ with the second property. If $C\subseteq(i,j)$ is isomorphic to $\mathbb{Q}$ and $k\in C$, then $C\cap(i,k)$ and $C\cap(k,j)$ are isomorphic to $\mathbb{Q}$. So $S\subseteq S^2$, and $S\subseteq R_\alpha$ for all $\alpha$ by induction. Conversely, let $i\mathrel{R_\infty}j$. By repeated use of $R_\infty=R_\infty^2$ we find elements $k_d\in(i,j)$ for all dyadic rational numbers $d\in(0,1)$ with $k_d\mathrel{R_\infty}k_e$ for $d<e$. The set of these elements is isomorphic to $\mathbb{Q}$ by {prf:ref}`thm-cantor`. This proves the claim. A set that is isomorphic to $\mathbb{Q}$ has a subset with the same property that is bounded by two of its elements. So $R_\infty=\emptyset$ if and only if $A$ has no subset that is isomorphic to $\mathbb{Q}$, which is (2).

*Step 4: proof of (3).* Let $A$ be an ordinal. We show by induction on $\alpha$ that for $i,j\in A$ we have $i\mathrel{R_\alpha}j$ if and only if $i+2^\alpha\le j$. For $\alpha=0$ this is clear. Let it be true for $\alpha$. If $i\mathrel{R_\alpha}k\mathrel{R_\alpha}j$, then $i+2^\alpha+2^\alpha\le k+2^\alpha\le j$. Conversely, if $i+2^\alpha+2^\alpha\le j$, then $k=i+2^\alpha$ has the property $i\mathrel{R_\alpha}k\mathrel{R_\alpha}j$. Since $2^\alpha+2^\alpha=2^{\alpha+1}$, the claim holds for $\alpha+1$. If $\lambda$ is a limit ordinal, then $i+2^\lambda$ is the supremum of the ordinals $i+2^\alpha$ with $\alpha<\lambda$, which gives the claim for $\lambda$. Now $U_A^{[\alpha]}=1$ if and only if $R_\alpha=\emptyset$. Since $i+2^\alpha\le j$ implies $0+2^\alpha\le j$, this means that there is no $j<A$ with $2^\alpha\le j$, that is, $A\le2^\alpha$. The last claim follows because $2^\beta<2^\alpha$ for $\beta<\alpha$ ({prf:ref}`prop-ordinal-arithmetic-laws`).
:::

:::{prf:theorem} Complexity of the closed derived series
:label: thm-closed-derived-series-interval-groups

Let $Q=\mathrm{Homeo}_+(I)$, and let $\mathcal{N}$ be the set of all discrete closed subgroups of $Q$ all of whose finitely generated subgroups are nilpotent.

1. The set $\mathcal{N}$ is Borel. The set of all $\Gamma\in\mathrm{Sub}(Q)$ with $\Gamma^{[\infty]}=1$ is complete coanalytic. So is the set of all such groups in $\mathcal{N}$, as a subset of $\mathcal{N}$.
2. For every countable ordinal $\alpha$ there is $\Gamma\in\mathcal{N}$ such that $\alpha$ is the least ordinal with $\Gamma^{[\alpha]}=1$.
:::

:::{prf:proof}
*Step 1: the upper bound.* Let $s_n$ be as in {prf:ref}`prop-borel-dense-sequences` for $X=Q$. A discrete closed group $\Gamma$ is equal to $\{s_n(\Gamma):n\in\mathbb{N}\}$. It belongs to $\mathcal{N}$ if and only if for every $n$ there is $c\ge1$ such that $[\dots[[g_1,g_2],g_3],\dots,g_{c+1}]=1$ for all elements $g_1,\dots,g_{c+1}$ of the group that is generated by $s_0(\Gamma),\dots,s_n(\Gamma)$. The elements of this group are the values of countably many words. So $\mathcal{N}$ is Borel by {prf:ref}`prop-space-of-closed-subgroups`(4). By {prf:ref}`lem-stable-term-of-the-closed-derived-series` we have $\Gamma^{[\infty]}\ne1$ if and only if there is $F\in\mathrm{Sub}(Q)$ with $F\subseteq\Gamma$, $F\ne1$, and $F=\overline{[F,F]}$. The group $\overline{[F,F]}$ is the closure of the group that is generated by the elements $[s_m(F),s_n(F)]$, so it depends in a Borel way on $F$ by {prf:ref}`prop-space-of-closed-subgroups`(2). Hence the set of all $\Gamma$ with $\Gamma^{[\infty]}\ne1$ is analytic.

*Step 2: completeness.* For $A\in\mathrm{LO}$ the group $U_A$ of {prf:ref}`thm-derived-series-of-mclain-groups`, with the index set $\mathbb{N}$ and the order $A$, is countably infinite. An element $x$ is described by the finite set of the triples $(i,j,x_{ij})$ with $i\ne j$ and $x_{ij}\ne0$. The finite sets that occur are those with at most one triple for each pair $(i,j)$ and such that $i$ precedes $j$ in $A$ for each triple. So an enumeration of all finite subsets of $\mathbb{N}\times\mathbb{N}\times(\mathbb{Q}\setminus\{0\})$ gives a bijection between $\mathbb{N}$ and $U_A$, for which the multiplication $m_A$ of $U_A$ and the left order of {prf:ref}`thm-derived-series-of-mclain-groups`(1) depend in a Borel way on $A$. With the notation of {prf:ref}`lem-left-orders-and-discrete-subgroups` we obtain a Borel map $A\mapsto\Sigma_A$ from $\mathrm{LO}$ to $\mathcal{N}$ such that $\Sigma_A$ is a discrete closed subgroup of $Q$ isomorphic to $U_A$. For $L\in\mathrm{LO}$ let $A(L)$ be as in {prf:ref}`lem-powers-of-omega-over-linear-orders`. If $L\in\mathrm{WO}$, then $A(L)$ is a well-order, so it has no subset that is isomorphic to $\mathbb{Q}$. If $L\notin\mathrm{WO}$, then $A(L)$ has such a subset. So $\Sigma_{A(L)}^{[\infty]}=1$ if and only if $L\in\mathrm{WO}$, by {prf:ref}`thm-derived-series-of-mclain-groups`(2). Now (1) follows from {prf:ref}`lem-well-orders-and-completeness`(2).

*Step 3: lengths.* For $\alpha=0$ let $\Gamma=1$. Let $\alpha\ge1$ be a countable ordinal. The group $U_{2^\alpha}$ is countably infinite, and it is isomorphic to a discrete closed subgroup $\Gamma$ of $Q$ by {prf:ref}`thm-derived-series-of-mclain-groups`(1) and {prf:ref}`lem-left-orders-and-discrete-subgroups`. So (2) follows from {prf:ref}`thm-derived-series-of-mclain-groups`(3).
:::

(sec-complexity-above-the-rooted-chain-kernel)=
## Groups of homeomorphisms of the pseudo-arc

Let $P$ be a pseudo-arc and $p\in P$. The groups $H_p$ and $N_p$ and the homomorphism $\theta_p\colon H_p\to\mathrm{Homeo}_+(I)$ are those of {prf:ref}`def-rooted-chain`. The homomorphism $\theta_p$ depends on a normalised Whitney map on $\mathcal{C}(P)$, which we fix. By {prf:ref}`prop-rooted-chain-basic-properties`(3) another choice replaces $\theta_p$ by $h\mapsto\sigma\circ\theta_p(h)\circ\sigma^{-1}$ for some $\sigma\in\mathrm{Homeo}_+(I)$, so the results do not depend on it. By {prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel` the results of this page on conjugacy of closed groups of increasing homeomorphisms of the interval are results on isomorphism of the closed groups between $N_p$ and $H_p$.

:::{prf:theorem} Complexity above the rooted-chain kernel
:label: thm-complexity-above-the-rooted-chain-kernel

Let $P$ be a pseudo-arc, $p\in P$, and $Q=\mathrm{Homeo}_+(I)$. Let $\mathcal{K}$ be the set of all closed subgroups $K$ of $H_p$ with $N_p\subseteq K$. Here $K/N_p$ has the quotient topology, $\mathrm{Out}(K)$ is the quotient of the group of automorphisms of the abstract group $K$ by the group of inner automorphisms, and $K\cong K'$ means that $K$ and $K'$ are isomorphic as abstract groups.

1. The set $\mathcal{K}$ is a Borel subset of $\mathrm{Sub}(H_p)$, and $K\mapsto\theta_p(K)$ is a Borel isomorphism from $\mathcal{K}$ onto $\mathrm{Sub}(Q)$. For $K,K'\in\mathcal{K}$ we have $K\cong K'$ if and only if $\theta_p(K)$ and $\theta_p(K')$ are conjugate in $Q$. The relation $\cong$ on $\mathcal{K}$ is analytic, and its classes are Borel.
2. On each of the following Borel subsets of $\mathcal{K}$ the relation $\cong$ is Borel bireducible with isomorphism of countable graphs: the set of all $K$ for which $K/N_p$ is infinite cyclic; abelian; discrete; isomorphic as an abstract group to $Q^R$, for a given nonempty countable set $R$; isomorphic to $G_0$, for a given nontrivial countable left-orderable group $G_0$; and the set of all $K$ such that the Roelcke precompact open subgroups of $K/N_p$ form a base of neighbourhoods of the identity.
3. There is a Borel subset of $\mathcal{K}$ that is invariant under $\cong$ and on which $\cong$ is Borel bireducible with isomorphism of countable graphs, such that it contains every $K$ for which $\theta_p(K)$ has only countably many orbitals, in particular every $K$ for which $\theta_p(K)$ has no crossed elements.
4. The set of all pairs $(K,K')$ with $K\cong K'$ for which $K/N_p$ and $K'/N_p$ are infinite cyclic is complete analytic, as a subset of the set of all pairs with the last property.
5. The set of all $K\in\mathcal{K}$ such that all automorphisms of the abstract group $K$ are inner is complete coanalytic. This remains true in the Borel set of all $K$ with $K/N_p\cong Q^{\mathbb{N}}$.
6. The set of all $K\in\mathcal{K}$ for which $\mathrm{Out}(K)$ is solvable is complete coanalytic. This remains true in the Borel set $\mathcal{K}_1$ of all $K$ for which $K/N_p$ is isomorphic to $\mathbb{R}$ as a topological group. The set of all pairs $(K,K')\in\mathcal{K}_1\times\mathcal{K}_1$ with $\mathrm{Out}(K)\cong\mathrm{Out}(K')$ is not analytic.
7. The set of all $K\in\mathcal{K}$ with $K^{[\infty]}=N_p$ is complete coanalytic. This remains true in the Borel set $\mathcal{K}_2$ of all $K$ such that $K/N_p$ is discrete and all its finitely generated subgroups are nilpotent. For every countable ordinal $\alpha$ there is $K\in\mathcal{K}_2$ such that $\alpha$ is the least ordinal with $K^{[\alpha]}=N_p$.
:::

:::{prf:proof}
By {prf:ref}`prop-space-of-closed-subgroups`(1), applied to the closed subgroup $H_p$ of $\mathrm{Homeo}(P)$, the sets $\mathrm{Sub}(H_p)$ and $\mathcal{K}$ are Borel. By {prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel`(1) and (4) the map $K\mapsto\theta_p(K)$ is a Borel isomorphism from $\mathcal{K}$ onto $\mathrm{Sub}(Q)$, whose inverse is $\Gamma\mapsto\theta_p^{-1}(\Gamma)$, and $K/N_p$ and $\theta_p(K)$ are isomorphic topological groups. By part (2) of the same theorem $K\cong K'$ if and only if $\theta_p(K)$ and $\theta_p(K')$ are conjugate in $Q$. So (1) follows from {prf:ref}`prop-space-of-closed-subgroups`(3), and every result on conjugacy on a Borel subset of $\mathrm{Sub}(Q)$ gives a result on $\cong$.

Now (2) follows from {prf:ref}`thm-cyclic-groups-of-interval-homeomorphisms`(2), {prf:ref}`thm-interval-groups-with-countably-many-orbitals`, {prf:ref}`thm-locally-roelcke-precompact-interval-groups`, {prf:ref}`thm-powers-of-the-interval-group`, and {prf:ref}`thm-countable-interval-groups`, (3) follows from {prf:ref}`thm-interval-groups-with-countably-many-orbitals`, and (4) follows from {prf:ref}`thm-cyclic-groups-of-interval-homeomorphisms`(3).

Let $K\in\mathcal{K}$ and $\Gamma=\theta_p(K)$. By {prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel`(3) the group $\mathrm{Out}(K)$ is isomorphic to $N_Q(\Gamma)/\Gamma$. So all automorphisms of $K$ are inner if and only if $N_Q(\Gamma)=\Gamma$, and (5) follows from {prf:ref}`thm-self-normalising-interval-groups`. In the same way (6) follows from {prf:ref}`thm-solvable-normaliser-quotients` and {prf:ref}`lem-real-flows-on-the-interval`(2). By {prf:ref}`thm-closed-derived-series-above-the-rooted-chain-kernel` we have $K^{[\alpha]}=\theta_p^{-1}(\Gamma^{[\alpha]})$ for all ordinals $\alpha$. So $K^{[\alpha]}=N_p$ if and only if $\Gamma^{[\alpha]}=1$, and (7) follows from {prf:ref}`thm-closed-derived-series-interval-groups`.
:::

All groups $K$ in this theorem have trivial centre: by {prf:ref}`thm-isomorphism-of-overgroups-of-the-rooted-chain-kernel`(3) different elements of $K$ induce different inner automorphisms. So the groups in (5) are the complete groups in $\mathcal{K}$, that is, those with trivial centre all of whose automorphisms are inner.

% history

The dense sequences of {prf:ref}`prop-borel-dense-sequences` come from the selection theorem of Kuratowski and Ryll-Nardzewski (Theorem 12.13, p. 76 of {cite}`Kechris1995`). Kechris used them in his book of 1995 to show that the closed subgroups of the group of homeomorphisms of the Hilbert cube form a standard Borel space, which serves as a space of all Polish groups (Section 12.E, p. 78 of {cite}`Kechris1995`). That the set of linear orders of $\mathbb{N}$ that are not well-orders is complete analytic is a theorem of Lusin and Sierpiński (Theorem 27.12, p. 213 of {cite}`Kechris1995`), and {prf:ref}`lem-category-in-closed-subgroups` is a variant of a theorem of Montgomery and Novikov (Theorem 16.1, p. 94 of {cite}`Kechris1995`).

Hjorth's book of 2000 has proofs that conjugacy of increasing homeomorphisms of the interval is classifiable by countable structures, and that isomorphism of countable structures is Borel reducible to it; it calls both results folklore (Theorem 4.6, pp. 61–62, and Corollary 4.11, p. 66 of {cite}`Hjorth2000`). Hjorth conjectured that every orbit equivalence relation of a continuous action of the group of increasing homeomorphisms of the interval on a Polish space admits such a classification (Conjecture 10.6, p. 178 of {cite}`Hjorth2000`). Bruin and Vejnar proved this in 2023 for the action by conjugation on the continuous maps of the interval into itself, and asked the same question for closed binary relations on the interval (Theorems 3.15 and 3.16, p. 570, and Question 5.8, p. 577 of {cite}`BruinVejnar2023`). Hevessy announced in 2026, in the abstract of a poster, that the action of the group of increasing homeomorphisms on the space of compact subsets of the square admits such a classification (p. 9 of {cite}`Hevessy2026`).

The theorems on conjugacy of closed groups and their consequences for the pseudo-arc are from a preprint of Codenotti and Lupini posted on Zenodo {cite:p}`CodenottiLupiniReconstruction2026`. It has not been refereed. The preprint asks whether conjugacy on the space of all closed groups of increasing homeomorphisms of the interval admits classification by countable structures. Hjorth's conjecture would give a positive answer.

Mann proved that every nontrivial homomorphism from the group of increasing homeomorphisms of the line to the group of orientation-preserving homeomorphisms of a one-dimensional manifold is topologically diagonal, in connection with left-orderable groups that do not act on the line (Definition 5, Section 4.3, and Theorem 4 of {cite}`Mann2015`). Militon had proved this, in a preprint of 2013, for the group of the increasing homeomorphisms of the line with compact support (Theorem 1.2 of {cite}`Militon2016`). Mann's proof uses his theorem. The proof on this page is different, and it uses the continuity of all such homomorphisms.

Malicki proved that isomorphism of the separable complete models of a countable theory in infinitary continuous logic is classifiable by countable structures if all these models are locally compact (Theorem 4.6, p. 654 of {cite}`Malicki2024`). He deduced that isometry of locally compact Polish metric spaces admits such a classification (Theorem 4.7, p. 655 of {cite}`Malicki2024`), as Gao and Kechris had conjectured (p. 3 of {cite}`GaoKechris2003`). The deduction used that the set of these spaces is Borel, which is not true. In an arXiv preprint of 2025, which has not been refereed, he closed this gap by extending the theorem to almost locally compact structures (Section 1, Theorem 3.6, and Proposition 3.7 of {cite}`Malicki2025`). This page uses only the theorem on the models of one theory. Nies and Schlicht used the set of the Roelcke precompact open subgroups of a non-Archimedean group, and the fact that it is countable, in their study of automorphism groups (Proposition 4.5 of {cite}`NiesSchlicht2026`).

Friedman and Stanley proved that the set of pairs of isomorphic countable linear orders is complete analytic (Theorem 3, p. 897, and Theorem 4, p. 898 of {cite}`FriedmanStanley1989`). Kechris wrote in his book of 1995 that the only proof known to him in ZFC that isomorphism of countable structures with one binary relation is complete analytic used methods of effective descriptive set theory (Section 27.D, p. 213 of {cite}`Kechris1995`). Dougherty found a proof that starts from the set of well-orders and compares a linear order with its double, and Kechris published it in the corrections to his book (pp. 3–6 of {cite}`Kechris2018Corrections`). The orders on this page are a variant of those in that proof. Thomas proved in 2018 that the set of the countable complete groups is complete coanalytic (Theorem 1.2, p. 602 of {cite}`Thomas2018`).

McLain introduced in 1954 the group of unitriangular matrices that are indexed by the rational numbers, with entries in a division ring, and proved that it has no characteristic subgroups besides itself and the trivial group (Theorem 1, p. 642 of {cite}`McLain1954`). So it is equal to its commutator subgroup. Munro computed in her thesis of 1974 the terms of the derived series up to the index $\omega$ for groups of this kind over all partially ordered index sets (Theorem 4.8 and Corollary 4.9, pp. 49–50 of {cite}`Munro1974`). Droste and Göbel studied such groups in 1995 for arbitrary rings of coefficients and unbounded partially ordered index sets (Section 1 of {cite}`DrosteGobel1995`). The groups of {prf:ref}`thm-derived-series-of-mclain-groups` have rational entries and totally ordered index sets, which may be bounded.
