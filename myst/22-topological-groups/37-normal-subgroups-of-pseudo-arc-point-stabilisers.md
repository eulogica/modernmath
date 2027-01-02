(sec-normal-subgroups-of-point-stabilisers-of-the-pseudo-arc)=
# Normal subgroups of point stabilisers of the pseudo-arc

The stabiliser of a point $p$ of the pseudo-arc has many normal subgroups that are not closed, and many of them can be described by sets of positive real numbers. An element of the stabiliser that maps every subcontinuum containing $p$ onto itself can still permute the composants of such a subcontinuum, and it can do so at some sizes of the subcontinuum and not at others. This page determines which sets of sizes occur, and it describes all normal subgroups that consist of such elements and for which membership can be read off from these sets.

This page contains

1. the hull of two points, which is the least subcontinuum that contains them, and the facts on the hulls of a point and its image under a homeomorphism ({prf:ref}`def-hull-of-two-points` and {prf:ref}`lem-hulls-of-two-points` and {prf:ref}`lem-moving-to-another-composant`);
2. the two rooted level sets $B(n)$ and $A(n)$ of an element $n$ of the rooted-chain kernel $N_p$, their properties, and the theorem that every admissible pair of sets occurs ({prf:ref}`def-rooted-level-sets`, {prf:ref}`prop-properties-of-rooted-level-sets`, and {prf:ref}`thm-realisation-of-level-sets`);
3. the correspondence between the normal subgroups of the stabiliser $H_p$ that are determined by the level sets and the invariant ideals of admissible pairs ({prf:ref}`thm-normal-subgroups-determined-by-level-sets`);
4. the normal subgroups $Z_p$, $E_p$, $T_p$, $R_p$, and $L_p$ of $H_p$, products of homeomorphisms that are supported in disjoint open sets converging to $p$, and the proof that the inclusions between these groups are strict ({prf:ref}`def-moved-hull-subgroups`, {prf:ref}`lem-products-over-shrinking-families`, and {prf:ref}`prop-properties-of-moved-hull-subgroups` and {prf:ref}`prop-strict-inclusions-of-moved-hull-subgroups`);
5. a parametrisation by ordinals of the normal subgroups between $Z_p$ and $E_p$ that are determined by the level sets ({prf:ref}`thm-ordinal-parameters`);
6. the list of the normal subgroups of the group of increasing homeomorphisms of the interval ({prf:ref}`thm-normal-subgroups-increasing-homeomorphisms`), and the normal subgroups of $H_p$ that act nontrivially on the rooted chain ({prf:ref}`prop-normal-subgroups-with-given-intersection-and-image`, {prf:ref}`thm-normal-subgroups-with-given-chain-image`, {prf:ref}`prop-arbitrary-intersections-with-the-kernel`, and {prf:ref}`cor-normal-subgroups-without-chain-image`).

Throughout, $I=[0,1]$, and $\mathcal{C}(X)$ is the space of subcontinua of $X$ ({prf:ref}`thm-space-of-subcontinua`). The rooted chain $(D_t)_{t\in I}$ and the groups $H_p$, $N_p$, and $S_p$ are those of {prf:ref}`def-rooted-chain`. For points $x,y$ of a pseudo-arc $[x,y]$ denotes the least subcontinuum that contains them, and never a commutator. Commutators are written in full.

(sec-hulls-of-two-points)=
## Hulls of two points

:::{prf:definition} Least subcontinuum with two given points
:label: def-hull-of-two-points

Let $P$ be a pseudo-arc and $x,y\in P$. The *hull* $[x,y]$ of $x$ and $y$ is the least subcontinuum of $P$ that contains $x$ and $y$. It is the intersection of all subcontinua that contain both points, which is a subcontinuum by {prf:ref}`prop-hereditarily-indecomposable`(1) and {prf:ref}`prop-nested-continua`. For a homeomorphism $h\in\mathrm{Homeo}(P)$ the sets $[x,h(x)]$ with $x\in P$ are the *moved hulls* of $h$.
:::

:::{prf:lemma} Properties of hulls
:label: lem-hulls-of-two-points

Let $P$ be a pseudo-arc with a metric that defines its topology, and let $w\colon\mathcal{C}(P)\to I$ be a normalised Whitney map. For $x\in P$ and $t\in I$ let $D_t(x)$ be the subcontinuum of $P$ with $x\in D_t(x)$ and $w(D_t(x))=t$.

1. For $x,y\in P$ and $t\in I$ we have $y\in D_t(x)$ if and only if $w([x,y])\le t$. Let $K$ be a nondegenerate subcontinuum of $P$ and $x,y\in K$. Then $[x,y]=K$ if and only if $x$ and $y$ lie in different composants of $K$.
2. Let $x,y,z\in P$. One of the sets $[x,y]$ and $[y,z]$ contains the other, and it contains $[x,z]$. So $w([x,z])\le\max\{w([x,y]),w([y,z])\}$. If $g\in\mathrm{Homeo}(P)$, then $g([x,y])=[g(x),g(y)]$.
3. If $h\in\mathrm{Homeo}(P)$ and $h(x)\ne x$, then $[x,h(x)]$ is contained in the support of $h$.
4. Let $h\in\mathrm{Homeo}(P)$, $x\in P$, $K=[x,h(x)]$, and $0\le r<w(K)$. The set $\{y\in K:w([y,h(y)])>r\}$ is dense in $K$.
5. A sequence $(K_j)$ of subcontinua of $P$ satisfies $\operatorname{diam}(K_j)\to0$ if and only if $w(K_j)\to0$. If $K$ is a subcontinuum of $P$ and $w(K)<r\le1$, there is an open set $O\subseteq P$ with $K\subseteq O$ such that $w(M)<r$ for every subcontinuum $M$ of $P$ with $M\subseteq\overline{O}$.
:::

:::{prf:proof}
Two subcontinua of $P$ that intersect are comparable, by {prf:ref}`prop-hereditarily-indecomposable`(1). This is used throughout.

*Item (1).* By {prf:ref}`prop-whitney-levels` the subcontinuum $[x,y]$ is the set $D_s(x)$ with $s=w([x,y])$. The point $y$ lies in $D_t(x)$ if and only if $D_s(x)\subseteq D_t(x)$, and this means $s\le t$. For the second statement, $[x,y]\subseteq K$, and $[x,y]\ne K$ holds if and only if some proper subcontinuum of $K$ contains $x$ and $y$. By the definition of a composant this means that $x$ and $y$ lie in one composant of $K$, since different composants of an indecomposable continuum are disjoint ({prf:ref}`thm-composants`(2)).

*Item (2).* Both sets contain $y$, so they are comparable. The larger one contains $x$ and $z$, hence $[x,z]$. The last statement is clear, since $g$ maps the subcontinua that contain $x$ and $y$ onto those that contain $g(x)$ and $g(y)$.

*Item (3).* Let $U$ be the complement of the support of $h$. This set is open, and $h$ is the identity on $U$. If $U\ne\emptyset$, then $[x,h(x)]\cap U=\emptyset$ by {prf:ref}`lem-moved-point-and-fixed-open-set`(1). So $[x,h(x)]$ is contained in the support of $h$.

*Item (4).* Let $W$ be a nonempty relatively open subset of $K$. The composant of $x$ in $K$ is dense, so there is a proper subcontinuum $M_0$ of $K$ with $x\in M_0$ and $M_0\cap W\ne\emptyset$. Put $t=\max\{r,w(M_0)\}$ and $M=D_t(x)$. Since $t<w(K)$, we have $M_0\subseteq M\subsetneq K$. In particular $h(x)\notin M$, so $x\in M\setminus h^{-1}(M)$. If the subcontinuum $h^{-1}(M)$ meets $M$, it is comparable with $M$, and so it is a proper subcontinuum of $M$. Then it is nowhere dense in the indecomposable continuum $M$ by {prf:ref}`prop-indecomposable-interior`. In both cases the nonempty relatively open subset $M\cap W$ of $M$ contains a point $y$ with $y\notin h^{-1}(M)$. Since $r\le w(M)$, we have $D_r(y)\subseteq M$. So $h(y)\notin D_r(y)$, that is, $w([y,h(y)])>r$ by (1).

*Item (5).* The space $\mathcal{C}(P)$ is compact by {prf:ref}`thm-space-of-subcontinua`. The functions $w$ and $\operatorname{diam}$ on $\mathcal{C}(P)$ are continuous, and both vanish exactly at the sets with one point. So for every $\varepsilon>0$ each of them has a positive minimum on the compact set where the other one is at least $\varepsilon$, if this set is not empty. This proves the first statement. If the second statement is false, there are subcontinua $M_j$ of $P$ with $w(M_j)\ge r$ whose points have distance at most $\frac1j$ from $K$. A subsequence converges in $\mathcal{C}(P)$ to a subcontinuum $M\subseteq K$ with $w(M)\ge r>w(K)$, which is impossible.
:::

:::{prf:lemma} Moving a point to another composant
:label: lem-moving-to-another-composant

Let $P$ be a pseudo-arc, $F$ a nondegenerate proper subcontinuum of $P$, $x\in F$, and $O\subseteq P$ an open set with $F\subseteq O$. In every neighbourhood of the identity in $\mathrm{Homeo}(P)$ there is $g$ such that $g$ is supported in $O$, $g(F)=F$, and $[x,g(x)]=F$.
:::

:::{prf:proof}
Let $\mathcal{W}$ be a neighbourhood of the identity in $\mathrm{Homeo}(P)$. By {prf:ref}`cor-supported-extension-preserves-larger-continua` there is a neighbourhood $\mathcal{W}_0$ of the identity in $\mathrm{Homeo}(F)$ such that every $f\in\mathcal{W}_0$ extends to some $g\in\mathcal{W}$ that is supported in $O$. The continuum $F$ is a pseudo-arc by {prf:ref}`thm-pseudo-arc-subcontinua`(1). So $\{f(x):f\in\mathcal{W}_0\}$ is a neighbourhood of $x$ in $F$ by {prf:ref}`prop-open-evaluation-pseudo-arc`. The composant of $x$ in $F$ is meagre by {prf:ref}`thm-composants`(2), and nonempty open subsets of $F$ are not meagre by {prf:ref}`thm-baire-category`. So there is $f\in\mathcal{W}_0$ such that $f(x)$ is not in the composant of $x$ in $F$. Let $g\in\mathcal{W}$ be an extension of $f$ that is supported in $O$. Then $[x,g(x)]=[x,f(x)]=F$ by {prf:ref}`lem-hulls-of-two-points`(1).
:::

(sec-rooted-level-sets)=
## Rooted level sets

An element $n$ of the rooted-chain kernel maps each set $D_t$ onto itself. At some levels $t$ it may permute the composants of $D_t$. The set of these levels is closed under limits from below, but not under limits from above. A second set records what happens immediately above a level.

:::{prf:definition} Rooted level sets, admissible pairs
:label: def-rooted-level-sets

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with the rooted chain $(D_t)_{t\in I}$ and the rooted-chain kernel $N_p$ of {prf:ref}`def-rooted-chain`.

1. For $n\in N_p$ and $t\in(0,1]$ put $a_n(t)=\sup\{w([x,n(x)]):x\in D_t\}$. Since $n(D_t)=D_t$, we have $[x,n(x)]\subseteq D_t$ for $x\in D_t$. So $a_n$ is a nondecreasing function with $a_n(t)\le t$. For $0<t<1$ let $a_n(t+)$ be its limit from the right at $t$.
2. The *rooted level sets* of $n\in N_p$ are the set $B(n)$ of all $t\in(0,1]$ for which $n(C)\ne C$ for some composant $C$ of $D_t$, and the set

   $$
   A(n)=\{t\in(0,1):a_n(t+)=t\}\cup(B(n)\cap\{1\}).
   $$
3. Let $X\subseteq(0,1]$. A point $t\in(0,1]$ is a *limit of $X$ from the left* if $X\cap(t-\varepsilon,t)\ne\emptyset$ for all $\varepsilon>0$. A pair $(B,A)$ of subsets of $(0,1]$ is *admissible* if $B\subseteq A$, $A$ is closed in $(0,1]$, every limit of $A$ from the left belongs to $B$, and $1\in A$ implies $1\in B$.

For two pairs we write $(B,A)\le(B',A')$ if $B\subseteq B'$ and $A\subseteq A'$, and we put $(B,A)\cup(B',A')=(B\cup B',A\cup A')$.
:::

The union of two admissible pairs is admissible, because a limit of $A\cup A'$ from the left is a limit of $A$ or of $A'$ from the left.

:::{prf:lemma} Level sets and moved hulls
:label: lem-level-sets-and-moved-hulls

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with $(D_t)_{t\in I}$ and $N_p$ as in {prf:ref}`def-rooted-chain` and $a_n$, $B(n)$, and $A(n)$ as in {prf:ref}`def-rooted-level-sets`. Let $n\in N_p$.

1. Let $0<s<t\le1$. Then $a_n(t)\le s$ if and only if $n(D)=D$ for every subcontinuum $D\subseteq D_t$ with $w(D)=s$. The set $V(t,s)=\{m\in N_p:a_m(t)\le s\}$ is a closed subgroup of $N_p$.
2. Let $t\in(0,1]$. Then $t\in B(n)$ if and only if $a_n(t)=t$, and if and only if there is $x\in D_t$ with $[x,n(x)]=D_t$.
3. Let $0<t<1$. Then $t\in A(n)$ if and only if there are numbers $t_j\in(t,1]$ with $t_j\to t$ and points $x_j\in D_{t_j}$ such that the sets $[x_j,n(x_j)]$ converge to $D_t$ in $\mathcal{C}(P)$.
:::

:::{prf:proof}
For $x\in P$ and $s\in I$ let $D_s(x)$ be the subcontinuum with $x\in D_s(x)$ and $w(D_s(x))=s$ ({prf:ref}`prop-whitney-levels`).

*Item (1).* For $x\in D_t$ the sets $D_s(x)$ and $D_t$ are comparable and $s<t$, so $D_s(x)\subseteq D_t$. Hence the subcontinua $D\subseteq D_t$ with $w(D)=s$ form a partition of $D_t$. By {prf:ref}`lem-hulls-of-two-points`(1) the inequality $a_n(t)\le s$ means that $n(x)\in D_s(x)$ for all $x\in D_t$, that is, $n(D)\subseteq D$ for all sets $D$ of the partition. Since $n$ maps $D_t$ onto itself and maps every set of the partition into itself, it maps every set of the partition onto itself. This proves the first statement, and it follows that $V(t,s)$ is a subgroup. It is closed, because for each $x\in D_t$ the condition $m(x)\in D_s(x)$ defines a closed set of homeomorphisms $m$.

*Item (2).* If $t\in B(n)$, there is a point $x\in D_t$ such that $n(x)$ is not in the composant of $x$ in $D_t$. Then $[x,n(x)]=D_t$ by {prf:ref}`lem-hulls-of-two-points`(1). This implies $a_n(t)=t$. Now let $t\notin B(n)$. The continuum $D_t$ is a pseudo-arc by {prf:ref}`thm-pseudo-arc-subcontinua`(1), the function $K\mapsto w(K)/t$ is a normalised Whitney map on $\mathcal{C}(D_t)$, and $n|_{D_t}$ is a composant-preserving homeomorphism of $D_t$. By {prf:ref}`thm-composant-preserving-homeomorphisms` there is $s\in(0,t)$ such that $n(D)=D$ for every subcontinuum $D\subseteq D_t$ with $w(D)=s$. So $a_n(t)\le s<t$ by (1).

*Item (3).* Let $a_n(t+)=t$, and choose $t_j\in(t,1]$ with $t_j\to t$. Since $a_n$ is nondecreasing, $a_n(t_j)\ge t$. So there are $x_j\in D_{t_j}$ with $w([x_j,n(x_j)])>t-\frac1j$. Let $K$ be the limit of a convergent subsequence of the sets $[x_j,n(x_j)]$. These sets are contained in $D_{t_j}$, and $D_{t_j}\to D_t$, so $K\subseteq D_t$. Moreover $w(K)\ge t$. Hence $K=D_t$. As $\mathcal{C}(P)$ is compact, the whole sequence converges to $D_t$. Conversely let $t_j$ and $x_j$ be as in the statement. Then $a_n(t_j)\ge w([x_j,n(x_j)])\to w(D_t)=t$, so $a_n(t+)\ge t$. The inequality $a_n(t+)\le t$ follows from $a_n(u)\le u$.
:::

:::{prf:proposition} Properties of the level sets
:label: prop-properties-of-rooted-level-sets

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with $(D_t)_{t\in I}$, $H_p$, $N_p$, $S_p$, and $\theta_p$ as in {prf:ref}`def-rooted-chain` and the level sets $B(n)$ and $A(n)$ of {prf:ref}`def-rooted-level-sets`. Let $m,n\in N_p$ and $h\in H_p$.

1. The pair $(B(n),A(n))$ is admissible.
2. $B(mn)\subseteq B(m)\cup B(n)$ and $A(mn)\subseteq A(m)\cup A(n)$. Moreover $B(n^{-1})=B(n)$ and $A(n^{-1})=A(n)$.
3. $B(hnh^{-1})=\theta_p(h)(B(n))$ and $A(hnh^{-1})=\theta_p(h)(A(n))$.
4. If $n\in S_p$, then $B(n)=A(n)=\emptyset$. If $m^{-1}n\in S_p$, then $B(m)=B(n)$ and $A(m)=A(n)$.
5. Let $w'$ be another normalised Whitney map on $\mathcal{C}(P)$ and $\sigma(t)=w'(D_t)$ for $t\in I$. Then $\sigma\in\mathrm{Homeo}_+(I)$, and the level sets of $n$ with respect to $w'$ are $\sigma(B(n))$ and $\sigma(A(n))$.
:::

:::{prf:proof}
*Item (1).* Let $t\in B(n)$ with $t<1$. For $u>t$ we have $t=a_n(t)\le a_n(u)\le u$ by {prf:ref}`lem-level-sets-and-moved-hulls`(2), so $a_n(t+)=t$ and $t\in A(n)$. Hence $B(n)\subseteq A(n)$. By definition $1\in A(n)$ implies $1\in B(n)$. We use the following remark: if $r\in A(n)$ and $r<u\le1$, then $r<1$ and $a_n(u)\ge a_n(r+)=r$. Let $t$ be a limit of $A(n)$ from the left. By the remark $a_n(t)\ge r$ for numbers $r$ arbitrarily close to $t$, so $a_n(t)=t$ and $t\in B(n)$. It remains to show that $A(n)$ is closed in $(0,1]$. Let $t\in(0,1]$ be the limit of numbers $r_j\in A(n)$ with $r_j>t$. Then $t<1$. For $u>t$ there is $j$ with $r_j<u$, and the remark gives $a_n(u)\ge r_j>t$. So $a_n(t+)\ge t$, and $t\in A(n)$.

*Item (2).* Let $t\in(0,1]$ and $x\in D_t$. Then $n(x)\in D_t$, and by {prf:ref}`lem-hulls-of-two-points`(2)

$$
w([x,mn(x)])\le\max\{w([x,n(x)]),w([n(x),m(n(x))])\}\le\max\{a_n(t),a_m(t)\}.
$$

So $a_{mn}\le\max\{a_m,a_n\}$, and the same inequality holds for the limits from the right. If $t\in B(mn)$, then $t=a_{mn}(t)\le\max\{a_m(t),a_n(t)\}\le t$, so $t\in B(m)\cup B(n)$ by {prf:ref}`lem-level-sets-and-moved-hulls`(2). If $t<1$ and $t\in A(mn)$, the same argument with the limits from the right gives $t\in A(m)\cup A(n)$. For $t=1$ the statement on $A$ is the statement on $B$. Finally $[x,n^{-1}(x)]=[n(y),y]$ for $y=n^{-1}(x)$, and $y$ runs through $D_t$ when $x$ does. So $a_{n^{-1}}=a_n$.

*Item (3).* The homeomorphism $h$ maps $D_t$ onto $D_{\theta_p(h)(t)}$ and the composants of the first set onto the composants of the second. So $n$ moves a composant of $D_t$ if and only if $hnh^{-1}$ moves a composant of $D_{\theta_p(h)(t)}$. This is the equality for $B$, and it contains the equality for $A$ at the level $1$. Let $0<t<1$ and $t\in A(n)$, and choose $t_j$ and $x_j$ as in {prf:ref}`lem-level-sets-and-moved-hulls`(3). Put $y_j=h(x_j)$. By {prf:ref}`lem-hulls-of-two-points`(2)

$$
[y_j,hnh^{-1}(y_j)]=h([x_j,n(x_j)])\longrightarrow h(D_t)=D_{\theta_p(h)(t)},
$$

and $y_j\in D_{\theta_p(h)(t_j)}$. So $\theta_p(h)(t)\in A(hnh^{-1})$. The other inclusion follows when this is applied to $h^{-1}$ and $hnh^{-1}$.

*Item (4).* Let $n\in S_p$ be the identity on an open set $U$ with $p\in U$. By {prf:ref}`lem-hulls-of-two-points`(3) every nondegenerate moved hull of $n$ is contained in the closed set $P\setminus U$. So no moved hull of $n$ is one of the sets $D_t$ with $t>0$, and no sequence of moved hulls of $n$ converges to such a set, since the moved hulls in such a sequence would be nondegenerate from some index on. By {prf:ref}`lem-level-sets-and-moved-hulls`(2) and (3) both level sets of $n$ are empty. If $s=m^{-1}n\in S_p$, then $n=ms$ and $m=ns^{-1}$, and (2) gives the equalities.

*Item (5).* By {prf:ref}`prop-rooted-chain-basic-properties`(3) we have $\sigma\in\mathrm{Homeo}_+(I)$, and $D_t$ is the set with index $\sigma(t)$ in the rooted chain of $w'$. The definition of $B(n)$ and the description of $A(n)$ in {prf:ref}`lem-level-sets-and-moved-hulls`(3) use only the sets $D_t$ and their order, so the level sets for $w'$ are the images under $\sigma$.
:::

(sec-realisation-of-level-sets)=
## Realisation of admissible pairs

Every admissible pair is the pair of level sets of some element of $N_p$. The element is a limit of products of small homeomorphisms in $S_p$, and each factor creates a large moved hull at one prescribed level.

:::{prf:lemma} Small perturbations at a level
:label: lem-small-perturbations-at-a-level

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with $(D_t)_{t\in I}$ and $S_p$ as in {prf:ref}`def-rooted-chain` and $a_g$ as in {prf:ref}`def-rooted-level-sets`. Let $0\le d<v\le1$ and $0<u<b\le v$. In every neighbourhood of the identity in $\mathrm{Homeo}(P)$ there is $g\in S_p$ that is the identity on a neighbourhood of $D_d$ and satisfies $a_g(1)\le b$ and $a_g(v)>u$.
:::

:::{prf:proof}
Choose $s$ with $u<s<b$, and put $c=\max\{s,d\}$. Then $c<v$, so there is $x\in D_v\setminus D_c$. Let $F$ be the subcontinuum with $x\in F$ and $w(F)=s$. It is contained in $D_v$, because it is comparable with $D_v$ and $s<v$. It does not meet $D_c$: otherwise the two sets are comparable, and $s\le c$ gives $x\in F\subseteq D_c$. So $F\cap D_d=\emptyset$. By {prf:ref}`lem-hulls-of-two-points`(5) there is an open set $O$ with $F\subseteq O$ and $\overline{O}\cap D_d=\emptyset$ such that $w(M)<b$ for every subcontinuum $M\subseteq\overline{O}$. By {prf:ref}`lem-moving-to-another-composant` the given neighbourhood of the identity contains some $g$ that is supported in $O$ and satisfies $[x,g(x)]=F$. This $g$ is the identity on the open set $P\setminus\overline{O}$, which contains $D_d$ and $p$. So $g\in S_p\subseteq N_p$. By {prf:ref}`lem-hulls-of-two-points`(3) every nondegenerate moved hull of $g$ is contained in $\overline{O}$, so $a_g(1)\le b$. Finally $a_g(v)\ge w([x,g(x)])=s>u$.
:::

:::{prf:theorem} Realisation of admissible pairs
:label: thm-realisation-of-level-sets

Let $P$ be a pseudo-arc, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with $N_p$ as in {prf:ref}`def-rooted-chain` and the level sets of {prf:ref}`def-rooted-level-sets`. Let $(B,A)$ be an admissible pair, and let $M$ be a finite subset of $N_p$, which may be empty. There is $f\in N_p$ with $B(f)=B$ and $A(f)=A$ such that, for every $m\in M$,

$$
B\subseteq B(mf),\qquad A\subseteq A(mf),\qquad B\subseteq B(f^{-1}m),\qquad A\subseteq A(f^{-1}m).
$$
:::

:::{prf:proof}
We may add the identity to $M$. If $A=\emptyset$, take $f=\mathrm{id}$. Now let $A\ne\emptyset$.

*The levels to be treated.* A point $\ell\in A\setminus B$ is not a limit of $A$ from the left, so there is $\eta>0$ with $\ell-\eta>0$ and $(\ell-\eta,\ell)\cap A=\emptyset$. These intervals are pairwise disjoint for different $\ell$, since $\ell\in A$. So $A\setminus B$ is countable. Let $e_1,e_2,\dots$ be a finite or infinite sequence that enumerates $A\setminus B$. In the same way the set of the points of $B$ that are not limits of $B$ from the left is countable. Let $B_0$ be a countable dense subset of $B$ that contains this set. Every point of $B\setminus B_0$ is a limit of $B$ from the left, and so it is a limit of $B_0$ from the left.

For $\ell\in B_0\cup(A\setminus B)$ and $j\ge1$ put $u_j(\ell)=(1-2^{-j})\ell$. Put $v_j(\ell)=\ell$ if $\ell\in B_0$, and $v_j(\ell)=\min\{1,\ell+2^{-j}\}$ if $\ell\in A\setminus B$. In the second case $\ell<1$, because $1\in A$ implies $1\in B$, and so $v_j(\ell)>\ell$. Let $V_j(\ell)=\{n\in N_p:a_n(v_j(\ell))\le u_j(\ell)\}$. This is a closed subgroup of $N_p$ by {prf:ref}`lem-level-sets-and-moved-hulls`(1). Let $(\ell_k,j_k)_{k\ge1}$ be an enumeration of all pairs $(\ell,j)$ with $\ell\in B_0\cup(A\setminus B)$ and $j\ge1$.

For every $k$ we choose $d_k$. If $\ell_k\in A\setminus B$, let $d_k=\ell_k$. If $\ell_k\in B_0$, let $d_k\in[0,\ell_k)$ be so large that $\ell_k-d_k<\frac1k$ and $d_k\ge e_i$ for all $i\le k$ for which $e_i$ is defined and $e_i<\ell_k$.

*The construction.* Let $\rho$ be a complete metric on the Polish group $N_p$ that defines its topology. We construct $g_1,g_2,\dots\in S_p$ and closed balls $\mathcal{B}_0\supseteq\mathcal{B}_1\supseteq\dots$ of the metric space $(N_p,\rho)$ such that the following holds for $f_k=g_1g_2\cdots g_k$ and $f_0=\mathrm{id}$. The ball $\mathcal{B}_k$ has the centre $f_k$ and a positive radius of at most $2^{-k}$. The homeomorphism $g_k$ is the identity on $D_{d_k}$, and $a_{g_k}(1)\le\ell_k$. For all $f\in\mathcal{B}_k$ and $m\in M$ neither $mf$ nor $f^{-1}m$ belongs to $V_{j_k}(\ell_k)$.

Let $k\ge1$, and suppose that $f_{k-1}$ and $\mathcal{B}_{k-1}$ have been constructed. Put $V=V_{j_k}(\ell_k)$. By {prf:ref}`lem-small-perturbations-at-a-level`, applied with $d=d_k$, $v=v_{j_k}(\ell_k)$, $u=u_{j_k}(\ell_k)$, and $b=\ell_k$, there are elements $g\in S_p$ arbitrarily close to the identity that are the identity on $D_{d_k}$ and satisfy $a_g(1)\le\ell_k$ and $g\notin V$. Let $m\in M$. If $mf_{k-1}\in V$, then $mf_{k-1}g\notin V$, since $V$ is a subgroup. If $mf_{k-1}\notin V$, then $mf_{k-1}g\notin V$ for all $g$ sufficiently close to the identity, since $V$ is closed. In the same way $g^{-1}f_{k-1}^{-1}m\notin V$, always if $f_{k-1}^{-1}m\in V$, and for all $g$ sufficiently close to the identity if $f_{k-1}^{-1}m\notin V$. So we can choose $g_k$ such that $f_k=f_{k-1}g_k$ lies in the interior of $\mathcal{B}_{k-1}$ and $mf_k,f_k^{-1}m\notin V$ for all $m\in M$. These conditions on $f_k$ are open, so a sufficiently small closed ball $\mathcal{B}_k\subseteq\mathcal{B}_{k-1}$ with centre $f_k$ has the required property.

The sequence $(f_k)$ converges to an element $f$ of $N_p$ that belongs to all balls $\mathcal{B}_k$.

*The inclusions.* Let $m\in M$, and let $n$ be $mf$ or $f^{-1}m$. For all $\ell\in B_0\cup(A\setminus B)$ and all $j\ge1$ we have $n\notin V_j(\ell)$, that is, $a_n(v_j(\ell))>u_j(\ell)$. Let $\ell\in B_0$. Then $a_n(\ell)>(1-2^{-j})\ell$ for all $j$, so $a_n(\ell)=\ell$ and $\ell\in B(n)$. A point of $B\setminus B_0$ is a limit of $B_0$ from the left, so it is in $B(n)$, because the pair $(B(n),A(n))$ is admissible by {prf:ref}`prop-properties-of-rooted-level-sets`(1). Hence $B\subseteq B(n)\subseteq A(n)$. Let $\ell\in A\setminus B$. Then $a_n(v_j(\ell))>(1-2^{-j})\ell$ and $v_j(\ell)\to\ell$ from the right, so $a_n(\ell+)\ge\ell$ and $\ell\in A(n)$. Hence $A\subseteq A(n)$. For $m=\mathrm{id}$ we obtain $B\subseteq B(f)$ and $A\subseteq A(f)$.

*No other level in $A(f)$.* Let $t\in(0,1]\setminus A$. Since $A$ is closed in $(0,1]$, there is $\delta>0$ with $t-2\delta>0$ such that $A$ does not meet $[t-2\delta,t+2\delta]$. Put $t'=\min\{1,t+\delta\}$, and let $i>\frac1\delta$ be an integer. We claim that $a_{g_k}(t')\le t-2\delta$ for all $k>i$. If $\ell_k<t-2\delta$, this follows from $a_{g_k}(1)\le\ell_k$. Otherwise $\ell_k>t+2\delta$, and $d_k\ge\ell_k-\frac1k>t+\delta$. So $g_k$ is the identity on $D_{t'}$, and $a_{g_k}(t')=0$. The claim shows that $g_{i+1}g_{i+2}\cdots g_k$ belongs to the closed subgroup $V(t',t-2\delta)$ of {prf:ref}`lem-level-sets-and-moved-hulls`(1) for all $k>i$. So does the limit $f_i^{-1}f$ of these products for $k\to\infty$. Hence $a_{f_i^{-1}f}(t')\le t-2\delta<t$. If $t<1$, then $t'>t$, and we get $t\notin A(f_i^{-1}f)$. If $t=1$, then $t'=1$, and $1\notin B(f_i^{-1}f)$, which means $1\notin A(f_i^{-1}f)$. As $f_i\in S_p$, {prf:ref}`prop-properties-of-rooted-level-sets`(4) and (2) give $A(f)\subseteq A(f_i^{-1}f)$. So $t\notin A(f)$. Hence $A(f)=A$.

*No other level in $B(f)$.* Since $B(f)\subseteq A(f)=A$, it remains to exclude the points of $A\setminus B$. Let $t=e_i\in A\setminus B$, and let $\eta>0$ with $t-\eta>0$ and $(t-\eta,t)\cap A=\emptyset$. We claim that $a_{g_k}(t)\le t-\eta$ for all $k\ge i$. If $\ell_k<t$, then $\ell_k\le t-\eta$, and the claim follows from $a_{g_k}(1)\le\ell_k$. If $\ell_k\ge t$, then $d_k\ge t$: for $\ell_k\in A\setminus B$ this holds because $d_k=\ell_k$, and for $\ell_k\in B_0$ we have $\ell_k>t=e_i$, so $d_k\ge e_i$ by the choice of $d_k$. So $g_k$ is the identity on $D_t$, and $a_{g_k}(t)=0$. As before, the limit $f_i^{-1}f$ of the products $g_{i+1}\cdots g_k$ belongs to $V(t,t-\eta)$. So $t\notin B(f_i^{-1}f)$, and $t\notin B(f)$ because $f_i\in S_p$. Hence $B(f)=B$.
:::

(sec-ideals-of-admissible-pairs)=
## Ideals of admissible pairs

:::{prf:definition} Ideals of admissible pairs
:label: def-ideal-of-admissible-pairs

1. An *ideal of admissible pairs* is a set $\mathcal{J}$ of admissible pairs ({prf:ref}`def-rooted-level-sets`) that contains $(\emptyset,\emptyset)$, contains with a pair $(B,A)$ every admissible pair $(B',A')\le(B,A)$, and contains with two pairs their union. It is *invariant* if it contains $(\rho(B),\rho(A))$ for all $(B,A)\in\mathcal{J}$ and all $\rho\in\mathrm{Homeo}_+(I)$.
2. A subset $B$ of $(0,1]$ is *closed from the left* if it contains all its limits from the left in $(0,1]$. An *invariant ideal of sets closed from the left* is a set $\mathcal{B}$ of subsets of $(0,1]$ that are closed from the left such that $\emptyset\in\mathcal{B}$, such that $B'\in\mathcal{B}$ if $B'\subseteq B\in\mathcal{B}$ and $B'$ is closed from the left, and such that $B\cup B'\in\mathcal{B}$ and $\rho(B)\in\mathcal{B}$ for all $B,B'\in\mathcal{B}$ and $\rho\in\mathrm{Homeo}_+(I)$.
3. Let $P$ be a pseudo-arc, $p\in P$, and $w$ a normalised Whitney map on $\mathcal{C}(P)$, with $N_p$ as in {prf:ref}`def-rooted-chain`. For an invariant ideal $\mathcal{J}$ of admissible pairs put

   $$
   M_{\mathcal{J}}=\{n\in N_p:(B(n),A(n))\in\mathcal{J}\}.
   $$

   A subgroup $G$ of $N_p$ is *determined by the level sets* if $m\in G$ for all $m\in N_p$ and $n\in G$ with $B(m)=B(n)$ and $A(m)=A(n)$. It is *determined by the sets $B(n)$* if $m\in G$ for all $m\in N_p$ and $n\in G$ with $B(m)=B(n)$.
:::

By {prf:ref}`prop-properties-of-rooted-level-sets`(5) the group $M_{\mathcal{J}}$ and the two properties of a subgroup in (3) do not depend on the choice of $w$.

:::{prf:theorem} Normal subgroups determined by the level sets
:label: thm-normal-subgroups-determined-by-level-sets

Let $P$ be a pseudo-arc, $p\in P$, and $w$ a normalised Whitney map on $\mathcal{C}(P)$, with $H_p$ and $N_p$ as in {prf:ref}`def-rooted-chain`.

1. The map $\mathcal{J}\mapsto M_{\mathcal{J}}$ of {prf:ref}`def-ideal-of-admissible-pairs` is a bijection from the set of invariant ideals of admissible pairs onto the set of those normal subgroups of $H_p$ that are contained in $N_p$ and determined by the level sets. For two invariant ideals, $M_{\mathcal{J}}\subseteq M_{\mathcal{J}'}$ if and only if $\mathcal{J}\subseteq\mathcal{J}'$.
2. The map $\mathcal{B}\mapsto\{n\in N_p:B(n)\in\mathcal{B}\}$ is a bijection from the set of invariant ideals of sets closed from the left onto the set of those normal subgroups of $H_p$ that are contained in $N_p$ and determined by the sets $B(n)$.
:::

:::{prf:proof}
*Item (1).* Let $\mathcal{J}$ be an invariant ideal. By {prf:ref}`prop-properties-of-rooted-level-sets`(1)–(3) the set $M_{\mathcal{J}}$ is a normal subgroup of $H_p$, and it is determined by the level sets by its definition. Let $\mathcal{J}'$ be another invariant ideal with $M_{\mathcal{J}}\subseteq M_{\mathcal{J}'}$, and let $(B,A)\in\mathcal{J}$. By {prf:ref}`thm-realisation-of-level-sets` there is $n\in N_p$ with the level sets $B$ and $A$. Then $n\in M_{\mathcal{J}}\subseteq M_{\mathcal{J}'}$, so $(B,A)\in\mathcal{J}'$. This proves the last statement and that the map is injective.

Let $G\subseteq N_p$ be a normal subgroup of $H_p$ that is determined by the level sets, and put $\mathcal{J}=\{(B(n),A(n)):n\in G\}$. An element of $N_p$ belongs to $G$ if and only if its pair of level sets belongs to $\mathcal{J}$. So it suffices to show that $\mathcal{J}$ is an invariant ideal. It contains the pair $(\emptyset,\emptyset)$ of the identity. It is invariant by {prf:ref}`prop-properties-of-rooted-level-sets`(3), since $\theta_p$ maps $H_p$ onto $\mathrm{Homeo}_+(I)$ ({prf:ref}`thm-rooted-chain-action`).

Let $(B,A)\in\mathcal{J}$, and let $(B',A')\le(B,A)$ be admissible. By {prf:ref}`thm-realisation-of-level-sets` there is $m\in N_p$ with $B(m)=B'$ and $A(m)=A'$. By the same theorem, applied to the pair $(B,A)$ and the set $\{m\}$, there is $f\in N_p$ with $B(f)=B$ and $A(f)=A$ such that $B\subseteq B(f^{-1}m)$ and $A\subseteq A(f^{-1}m)$. By {prf:ref}`prop-properties-of-rooted-level-sets`(2) also $B(f^{-1}m)\subseteq B\cup B'=B$ and $A(f^{-1}m)\subseteq A\cup A'=A$. So both $f$ and $f^{-1}m$ have the pair $(B,A)$, and they belong to $G$. Hence $m=f(f^{-1}m)\in G$, and $(B',A')\in\mathcal{J}$.

Let $m,n\in G$. By {prf:ref}`thm-realisation-of-level-sets`, applied to the pair $(B(n),A(n))$ and the set $\{m\}$, there is $f\in N_p$ with the same level sets as $n$ such that $B(n)\subseteq B(mf)$ and $A(n)\subseteq A(mf)$. Then $f\in G$ and $mf\in G$. Since $m=(mf)f^{-1}$, {prf:ref}`prop-properties-of-rooted-level-sets`(2) gives

$$
B(m)\subseteq B(mf)\cup B(f)=B(mf)\cup B(n)=B(mf),
$$

and in the same way $A(m)\subseteq A(mf)$. On the other hand $B(mf)\subseteq B(m)\cup B(n)$ and $A(mf)\subseteq A(m)\cup A(n)$. So the pair of $mf$ is the union of the pairs of $m$ and $n$, and it belongs to $\mathcal{J}$.

*Item (2).* For a set $B\subseteq(0,1]$ that is closed from the left let $\overline{B}$ be its closure in $(0,1]$. The pair $(B,\overline{B})$ is admissible: a limit of $\overline{B}$ from the left is a limit of $B$ from the left, and if $1\in\overline{B}$, then $1$ belongs to $B$ or is a limit of $B$ from the left. By {prf:ref}`thm-realisation-of-level-sets` every set that is closed from the left is of the form $B(n)$. By {prf:ref}`prop-properties-of-rooted-level-sets`(1) every set $B(n)$ is closed from the left.

Let $\mathcal{B}$ be an invariant ideal of sets closed from the left. By {prf:ref}`prop-properties-of-rooted-level-sets` the set $\{n\in N_p:B(n)\in\mathcal{B}\}$ is a normal subgroup of $H_p$. It is determined by the sets $B(n)$, and it determines $\mathcal{B}$, since every set in $\mathcal{B}$ is of the form $B(n)$. Conversely let $G\subseteq N_p$ be a normal subgroup of $H_p$ that is determined by the sets $B(n)$, and put $\mathcal{B}=\{B(n):n\in G\}$. Then $G=\{n\in N_p:B(n)\in\mathcal{B}\}$. The group $G$ is also determined by the level sets, so $G=M_{\mathcal{J}}$ for an invariant ideal $\mathcal{J}$ of admissible pairs by (1), and $\mathcal{B}=\{B:(B,A)\in\mathcal{J}\text{ for some }A\}$. So $\mathcal{B}$ contains $\emptyset$, it is invariant, and it contains the union of any two of its members. Let $(B,A)\in\mathcal{J}$, and let $B'\subseteq B$ be closed from the left. Then $\overline{B'}\subseteq A$, so $(B',\overline{B'})\le(B,A)$ belongs to $\mathcal{J}$, and $B'\in\mathcal{B}$. So $\mathcal{B}$ is an invariant ideal of sets closed from the left.
:::

:::{prf:example} Some invariant ideals
:label: ex-ideals-of-admissible-pairs

Let $P$ be a pseudo-arc and $p\in P$. Each of the following conditions on an admissible pair $(B,A)$ defines an invariant ideal: $A$ is finite; $A$ is countable; $A$ is nowhere dense in $(0,1]$; $B=\emptyset$; $A\subseteq(0,t]$ for some $t<1$. So the stabiliser $H_p$ has five corresponding normal subgroups contained in $N_p$. They are different from each other, and none of them is $N_p$.
:::

:::{prf:proof}
Each condition holds for $(\emptyset,\emptyset)$, passes to smaller pairs and to the union of two pairs, and is invariant under increasing homeomorphisms of $I$. By {prf:ref}`thm-normal-subgroups-determined-by-level-sets`(1) different ideals give different subgroups, and $N_p$ corresponds to the ideal of all pairs. So it suffices to distinguish the five ideals from each other and from the set of all pairs. The pair $((0,1],(0,1])$ is admissible and violates all five conditions. Of the five conditions, the admissible pair $(\{1\},\{1\})$ satisfies exactly the first three. The pair $(\emptyset,\{2^{-i}:i\ge1\})$ is admissible, because the set has no limits from the left, and it satisfies all conditions except the first. If $X\subseteq[\frac13,\frac23]$ is an uncountable closed set without interior points, the pair $(X,X)$ satisfies the third condition but not the second. The pair $([\frac13,\frac23],[\frac13,\frac23])$ satisfies only the last condition. So the first ideal differs from the other four, the second from the third, the last from the first four, and the fourth from the first three by the pair $(\{1\},\{1\})$.
:::

(sec-moved-hull-subgroups)=
## Five normal subgroups of the stabiliser

:::{prf:definition} Subgroups defined by moved hulls
:label: def-moved-hull-subgroups

Let $P$ be a pseudo-arc with a metric that defines its topology, $p\in P$, and $w$ a normalised Whitney map on $\mathcal{C}(P)$, with $(D_t)_{t\in I}$, $H_p$, and $N_p$ as in {prf:ref}`def-rooted-chain` and the level sets $B(n)$ and $A(n)$ of {prf:ref}`def-rooted-level-sets`.

1. $L_p$ is the group of all $h\in H_p$ that are composant-preserving, that is, $h(C)=C$ for every composant $C$ of $P$.
2. $R_p$ is the group of all $h\in H_p$ that are the identity on $D_t$ for some $t>0$.
3. $T_p$ is the group of all $h\in H_p$ whose moved hulls shrink at $p$, that is, $\operatorname{diam}[x,h(x)]\to0$ for $x\to p$.
4. $E_p$ is the group of all $n\in N_p$ with $B(n)=\emptyset$. These are the $n\in N_p$ that map every composant of every nondegenerate subcontinuum containing $p$ onto itself.
5. $Z_p$ is the group of all $n\in N_p$ with $A(n)=\emptyset$.
:::

:::{prf:proposition} Properties of the five subgroups
:label: prop-properties-of-moved-hull-subgroups

Let $P$ be a pseudo-arc, $p\in P$, and $w$ a normalised Whitney map on $\mathcal{C}(P)$, with $H_p$, $N_p$, and $S_p$ as in {prf:ref}`def-rooted-chain`, the level sets $B(n)$ and $A(n)$ of {prf:ref}`def-rooted-level-sets`, and $L_p$, $R_p$, $T_p$, $E_p$, and $Z_p$ as in {prf:ref}`def-moved-hull-subgroups`.

1. The sets $L_p$, $R_p$, $T_p$, $E_p$, and $Z_p$ are normal subgroups of $H_p$. They do not depend on the metric and the Whitney map.
2. $S_p\subseteq T_p\cap R_p$ and $T_p\subseteq Z_p\subseteq E_p\subseteq N_p$.
3. Let $n\in N_p$. Then $n\in L_p$ if and only if $1\notin B(n)$, and if and only if $A(n)\subseteq(0,t]$ for some $t<1$. If $n\in R_p$, then $A(n)\subseteq[t,1]$ for some $t>0$.
4. The groups $Z_p$, $E_p$, and $L_p\cap N_p$ are determined by the level sets.
:::

:::{prf:proof}
*Item (1).* For $L_p$ and $R_p$ this is clear, since the elements of $H_p$ permute the composants of $P$ and the sets $D_t$ with $t>0$, and since the intersection of two sets $D_s$ and $D_t$ is one of them. For $E_p$ and $Z_p$ it follows from {prf:ref}`prop-properties-of-rooted-level-sets`(2), (3), and (5). Let $g,h\in T_p$ and $k\in H_p$. For $x\to p$ we have $g(x)\to p$. By {prf:ref}`lem-hulls-of-two-points`(2) the set $[x,hg(x)]$ is contained in $[x,g(x)]$ or in $[g(x),h(g(x))]$, so $\operatorname{diam}[x,hg(x)]\to0$. With $y=h^{-1}(x)$ we have $[x,h^{-1}(x)]=[y,h(y)]$ and $y\to p$. Finally $[k(x),khk^{-1}(k(x))]=k([x,h(x)])$, and the diameter of this set tends to $0$ because $k$ is uniformly continuous. So $T_p$ is a normal subgroup of $H_p$. By {prf:ref}`lem-hulls-of-two-points`(5) the condition on $h$ in the definition of $T_p$ is equivalent to $w([x,h(x)])\to0$ for $x\to p$. So it does not depend on the metric.

*Item (2).* If $h\in S_p$, then $[x,h(x)]=\{x\}$ for all $x$ close to $p$, so $h\in T_p$. Since $\operatorname{diam}D_t\to0$ for $t\to0$ by {prf:ref}`prop-whitney-levels`(3), the homeomorphism $h$ is the identity on some $D_t$ with $t>0$, so $h\in R_p$. The inclusions $Z_p\subseteq E_p\subseteq N_p$ hold because $B(n)\subseteq A(n)$.

Let $h\in T_p$. We show first that $h\in N_p$. Let $0<t<1$. The complement in $D_t$ of the composant of $p$ contains another composant of $D_t$, which is dense in $D_t$ ({prf:ref}`thm-composants`). So there are points $y_j\in D_t$ with $y_j\to p$ and $[p,y_j]=D_t$. By {prf:ref}`lem-hulls-of-two-points`(5) we have $w([y_j,h(y_j)])\to0$. For large $j$ the set $[y_j,h(y_j)]$ meets $D_t$ and has a value smaller than $t$, so it is contained in $D_t$. Then $p,h(y_j)\in D_t$, and

$$
h(D_t)=h([p,y_j])=[p,h(y_j)]\subseteq D_t .
$$

The same argument for $h^{-1}\in T_p$ gives $h^{-1}(D_t)\subseteq D_t$. So $h(D_t)=D_t$ for all $t$, and $h\in N_p$.

Suppose that $v\in A(h)$, and let $0<r<v$. By {prf:ref}`lem-level-sets-and-moved-hulls`(3) for $v<1$, and by {prf:ref}`lem-level-sets-and-moved-hulls`(2) for $v=1$, there are points $x_j\in P$ such that the sets $K_j=[x_j,h(x_j)]$ converge to $D_v$. Since $p\in D_v$, every neighbourhood of $p$ meets $K_j$ for all large $j$, and $w(K_j)>r$ for all large $j$. By {prf:ref}`lem-hulls-of-two-points`(4) every neighbourhood of $p$ contains a point $y$ with $w([y,h(y)])>r$. This contradicts $h\in T_p$, by {prf:ref}`lem-hulls-of-two-points`(5). So $A(h)=\emptyset$, and $h\in Z_p$.

*Item (3).* The definition of $B(n)$ for $t=1$ says that $n\in L_p$ if and only if $1\notin B(n)$. By {prf:ref}`prop-properties-of-rooted-level-sets`(1) this is equivalent to $1\notin A(n)$, and since $A(n)$ is closed in $(0,1]$, it is equivalent to the last condition. Let $n\in R_p$ be the identity on $D_t$, where $t>0$. Then $a_n(t)=0$. So $a_n(u+)=0$ for $0<u<t$, and $A(n)\subseteq[t,1]$.

*Item (4).* This is clear from the definitions and (3).
:::

:::{prf:lemma} Motion inside an open set
:label: lem-motion-inside-an-open-set

Let $P$ be a pseudo-arc, $D$ a nondegenerate subcontinuum of $P$, and $U\subseteq P$ an open set with $D\cap U\ne\emptyset$. There are a nondegenerate proper subcontinuum $F$ of $P$ with $F\subseteq D\cap U$ and a homeomorphism $h\in\mathrm{Homeo}(P)$ that is supported in $U$ and satisfies $h(F)=F$ such that $h(x)\ne x$ for some $x\in F$.
:::

:::{prf:proof}
By {prf:ref}`cor-growing-subcontinua` the set $D\cap U$ contains a nondegenerate subcontinuum $F$, and we can choose $F\ne P$. Since $F$ is a pseudo-arc, it is homogeneous, so it has a homeomorphism that is not the identity ({prf:ref}`thm-pseudo-arc-subcontinua` and {prf:ref}`thm-pseudo-arc-homogeneous`). By {prf:ref}`cor-supported-extension-preserves-larger-continua` it extends to a homeomorphism of $P$ that is supported in $U$.
:::

:::{prf:definition} Shrinking families of open sets
:label: def-shrinking-family-of-open-sets

Let $P$ be a pseudo-arc and $p\in P$. A *shrinking family* at $p$ is a sequence $(U_j)_{j\ge1}$ of pairwise disjoint open subsets of $P$ such that $p\notin\overline{U_j}$ for every $j$ and every neighbourhood of $p$ contains all but finitely many of the sets $U_j$. For every $j$ let $h_j\in\mathrm{Homeo}(P)$ be supported in $U_j$. The *product* $\prod_jh_j$ is the map $P\to P$ that agrees with $h_j$ on $U_j$ for every $j$ and is the identity on $P\setminus\bigcup_jU_j$.
:::

:::{prf:lemma} Products over shrinking families
:label: lem-products-over-shrinking-families

Let $P$ be a pseudo-arc and $p\in P$, with $S_p$ as in {prf:ref}`def-rooted-chain` and $T_p$ as in {prf:ref}`def-moved-hull-subgroups`.

1. For every $j\ge1$ let $G_j\subseteq P$ be an open set and $C_j\subseteq G_j$ a set such that $p$ lies in the closure of $C_j\setminus\{p\}$. There is a shrinking family $(U_j)_{j\ge1}$ at $p$ with $U_j\cap C_j\ne\emptyset$ and $\overline{U_j}\subseteq G_j$ for every $j$.
2. Let $(U_j)_{j\ge1}$ be a shrinking family at $p$, and for every $j$ let $h_j\in\mathrm{Homeo}(P)$ be supported in $U_j$. Then $h=\prod_jh_j$ is a homeomorphism that belongs to $T_p$. It is the limit of the homeomorphisms $h_1h_2\cdots h_m$ in $\mathrm{Homeo}(P)$ for $m\to\infty$. Moreover $h\in S_p$ if and only if $h_j=\mathrm{id}$ for all but finitely many $j$.
3. Let $(U_j)_{j\ge1}$ be a shrinking family at $p$, and let $G(U_j)$ be the group of all homeomorphisms of $P$ that are supported in $U_j$. The map $(h_j)_j\mapsto\prod_jh_j$ is an injective homomorphism from the group $\prod_jG(U_j)$ to $T_p$.
:::

:::{prf:proof}
Let $d$ be a metric that defines the topology of $P$.

*Item (1).* We choose recursively points $z_j\in C_j$ with $0<d(z_j,p)<\frac1j$ and open sets $U_j$ with $z_j\in U_j$, $\overline{U_j}\subseteq G_j\setminus\{p\}$, and $\operatorname{diam}U_j<\frac1j$ such that the sets $\overline{U_j}$ are pairwise disjoint. This is possible because the closed set $\overline{U_1}\cup\dots\cup\overline{U_{j-1}}$ does not contain $p$.

*Item (2).* The diameters of the sets $U_j$ tend to $0$, since every ball with centre $p$ contains all but finitely many of them. By {prf:ref}`lem-countable-pasting` the map $h$ is a homeomorphism and the limit of the finite products. It fixes $p$. If $h(x)\ne x$, then $x\in U_j$ for some $j$, and $[x,h(x)]=[x,h_j(x)]\subseteq U_j$ by {prf:ref}`lem-hulls-of-two-points`(3). Since $p\notin\overline{U_j}$ for all $j$, the index $j$ tends to infinity when $x$ tends to $p$ inside $\bigcup_jU_j$. So $\operatorname{diam}[x,h(x)]\to0$ for $x\to p$, that is, $h\in T_p$. If $h_j=\mathrm{id}$ for all $j>m$, then $h$ is the identity on the neighbourhood $P\setminus(\overline{U_1}\cup\dots\cup\overline{U_m})$ of $p$. If $h_j\ne\mathrm{id}$ for infinitely many $j$, then every neighbourhood of $p$ contains a set $U_j$ with $h_j\ne\mathrm{id}$, and $h$ moves a point of $U_j$.

*Item (3).* A homeomorphism that is supported in $U_j$ maps $U_j$ onto itself. So the map is a homomorphism. It is injective, since $h_j$ is determined by its restriction to $U_j$.
:::

:::{prf:proposition} Strict inclusions
:label: prop-strict-inclusions-of-moved-hull-subgroups

Let $P$ be a pseudo-arc and $p\in P$, with $N_p$ and $S_p$ as in {prf:ref}`def-rooted-chain` and $R_p$, $T_p$, $E_p$, and $Z_p$ as in {prf:ref}`def-moved-hull-subgroups`. All inclusions in

$$
S_p\subsetneq T_p\cap R_p\subsetneq T_p\subsetneq Z_p\subsetneq E_p\subsetneq N_p
$$

are strict. None of the groups $S_p$, $T_p\cap R_p$, $T_p$, and $R_p\cap N_p$ is determined by the level sets.
:::

:::{prf:proof}
The inclusions hold by {prf:ref}`prop-properties-of-moved-hull-subgroups`(2). Let $d$ be a metric that defines the topology of $P$, and let $w$ be a normalised Whitney map on $\mathcal{C}(P)$ with the rooted chain $(D_t)_{t\in I}$.

*The first two inclusions.* Let $(C_j)_{j\ge1}$ be a sequence of nondegenerate subcontinua of $P$, and let $G\subseteq P$ be an open set such that $p$ lies in the closure of $(C_j\cap G)\setminus\{p\}$ for every $j$. By {prf:ref}`lem-products-over-shrinking-families`(1) there is a shrinking family $(U_j)_{j\ge1}$ at $p$ with $U_j\cap C_j\ne\emptyset$ and $U_j\subseteq G$ for every $j$. By {prf:ref}`lem-motion-inside-an-open-set` there is a homeomorphism $h_j$ of $P$ that is supported in $U_j$ and moves a point of $C_j$. The product $a=\prod_jh_j$ belongs to $T_p\setminus S_p$ by {prf:ref}`lem-products-over-shrinking-families`(2).

For the first inclusion choose $0<t<1$, $C_j=P$ for all $j$, and $G=P\setminus D_t$. This is possible because $D_t$ is nowhere dense in $P$ and $p\in D_t$. Then $a$ is the identity on $D_t$, so $a\in(T_p\cap R_p)\setminus S_p$. For the second inclusion choose $C_j=D_{1/j}$ and $G=P$. This is possible because no nondegenerate continuum has an isolated point. Then $a$ moves a point of $D_{1/j}$ for every $j$, so $a\in T_p\setminus R_p$.

*The third inclusion.* Let $0<s<r<t<1$, and for $x\in P$ let $D_s(x)$ be the subcontinuum with $x\in D_s(x)$ and $w(D_s(x))=s$. If $x\notin D_t$, then $D_s(x)\cap D_t=\emptyset$, since otherwise the two sets are comparable and $s<t$ gives $D_s(x)\subseteq D_t$. As $D_t$ is nowhere dense, we can choose recursively points $y_j\in P\setminus D_t$ with $y_j\to p$ such that $y_j$ does not lie in the closed set $F_1\cup\dots\cup F_{j-1}$, where $F_i=D_s(y_i)$. This is possible because $p\notin F_i$. The sets $F_j$ are pairwise disjoint, they are disjoint from $D_t$, and $F_j\to D_s(p)=D_s$ by {prf:ref}`prop-whitney-levels`(3). So for every $j$ the set $D_t\cup\bigcup_{i\ne j}F_i$ is closed, and it has a positive distance $3\eta_j$ from $F_j$. Let $O_j'$ be the set of all points whose distance from $F_j$ is less than $\eta_j$. These sets are pairwise disjoint: if $z\in O_i'\cap O_j'$ with $i\ne j$, the distance of $F_i$ and $F_j$ is less than $\eta_i+\eta_j$, but it is at least $3\max\{\eta_i,\eta_j\}$. By {prf:ref}`lem-hulls-of-two-points`(5) there are open sets $O_j$ with $F_j\subseteq O_j\subseteq O_j'$ such that $w(M)<r$ for every subcontinuum $M\subseteq O_j$. By {prf:ref}`lem-moving-to-another-composant` there is $h_j\in\mathrm{Homeo}(P)$ that is supported in $O_j$, has $d(h_j(x),x)<\frac1j$ for all $x\in P$, and satisfies $[y_j,h_j(y_j)]=F_j$. By {prf:ref}`lem-countable-pasting` the map $g$ that agrees with $h_j$ on $O_j$ for all $j$ and is the identity elsewhere is a homeomorphism of $P$.

The map $g$ is the identity on $D_t$, and $w([x,g(x)])<r$ for all $x\in P$ by {prf:ref}`lem-hulls-of-two-points`(3). The same holds for $g^{-1}$. Let $u>t$. For $x\in D_u$ the set $[x,g(x)]$ has a value smaller than $u$ and meets $D_u$, so it is contained in $D_u$. Hence $g(D_u)\subseteq D_u$, and in the same way $g^{-1}(D_u)\subseteq D_u$. This shows $g\in N_p$. We have $a_g(u)=0$ for $u\le t$ and $a_g(u)\le r<t$ for $u>t$. So $a_g(u+)<u$ for all $u\in(0,1)$ and $a_g(1)<1$, and $A(g)=\emptyset$. This means $g\in Z_p$. On the other hand $y_j\to p$ and $w([y_j,g(y_j)])=w(F_j)=s$ for all $j$. So $g\notin T_p$ by {prf:ref}`lem-hulls-of-two-points`(5).

*The last two inclusions.* The pairs $(\emptyset,\{\frac12\})$ and $(\{\frac12\},\{\frac12\})$ are admissible. By {prf:ref}`thm-realisation-of-level-sets` the first one is the pair of level sets of an element of $E_p\setminus Z_p$, and the second one is the pair of level sets of an element of $N_p\setminus E_p$.

*The last statement.* The level sets of all elements of $Z_p$ are empty, like those of the identity. So a subgroup of $N_p$ that is determined by the level sets contains $Z_p$. The groups $S_p$, $T_p\cap R_p$, and $T_p$ are proper subgroups of $Z_p$, and $R_p\cap N_p$ does not contain the elements of $T_p\setminus R_p$, which belong to $Z_p$.
:::

(sec-ordinal-parameters)=
## Ordinal parameters

If $B(n)=\emptyset$, the set $A(n)$ is well-ordered by the relation $>$. So the normal subgroups between $Z_p$ and $E_p$ that are determined by the level sets can be described by ordinals. This subsection contains the facts on sets of real numbers and on ordinals that are needed, and the resulting list of subgroups.

:::{prf:lemma} Closed sets without limits from the left
:label: lem-closed-sets-without-limits-from-the-left

Let $\mathcal{F}$ be the set of all $F\subseteq(0,1]$ such that the pair $(\emptyset,F)$ is admissible ({prf:ref}`def-rooted-level-sets`). This means that $F$ is closed in $(0,1]$, has no limit from the left in $(0,1]$, and does not contain $1$.

1. Let $F\in\mathcal{F}$. The set $F$ is countable and contained in $(0,t]$ for some $t<1$, and it is well-ordered by the relation $>$. Let $\nu(F)$ be the order type of $(F,>)$. Every subset of $F$ that is closed in $(0,1]$ belongs to $\mathcal{F}$, and $F\cup F'\in\mathcal{F}$ for all $F'\in\mathcal{F}$.
2. Let $F\in\mathcal{F}$ be nonempty. If $F$ is compact, then $\nu(F)$ is a successor ordinal. If $F$ is not compact, then $\inf F=0$ and $\nu(F)$ is a limit ordinal.
3. For $F,F'\in\mathcal{F}$ we have $\nu(F)=\nu(F')$ if and only if $F'=\rho(F)$ for some $\rho\in\mathrm{Homeo}_+(I)$.
4. Every countable ordinal is $\nu(F)$ for some $F\in\mathcal{F}$.
5. Let $F\in\mathcal{F}$ and $\lambda=\nu(F)$, and let $f\colon\lambda\to F$ be the bijection with $f(\xi)>f(\eta)$ for $\xi<\eta<\lambda$. Let $C\subseteq\lambda$ be a set that contains the supremum of each of its nonempty subsets that has an upper bound in $\lambda$. Then $f(C)\in\mathcal{F}$.
:::

:::{prf:proof}
*Item (1).* Since $1\notin F$ and $1$ is not a limit of $F$ from the left, $F\subseteq(0,t]$ for some $t<1$. Let $G\subseteq F$ be nonempty. If $G$ has no greatest element, then $\sup G$ is a limit of $F$ from the left in $(0,1]$, which is impossible. So every nonempty subset of $F$ has a greatest element, and $>$ is a well-order on $F$. For every $x\in F$ there is $\varepsilon_x>0$ with $(x-\varepsilon_x,x)\cap F=\emptyset$. These intervals are pairwise disjoint, so $F$ is countable. The other statements are clear from the description of $\mathcal{F}$.

*Item (2).* Since $F$ is closed in $(0,1]$, it is compact if and only if $\inf F>0$, and if and only if it has a least element. A least element of $F$ is a last element of $(F,>)$, and it exists if and only if $\nu(F)$ is a successor ordinal.

*Item (3).* If $F'=\rho(F)$, then $\rho$ is an isomorphism of $(F,>)$ onto $(F',>)$. Let $\nu(F)=\nu(F')$. There is an isomorphism of $(F,>)$ onto $(F',>)$, which is an increasing bijection $F\to F'$. We extend it to an increasing bijection $\varphi$ of $F\cup\{0,1\}$ onto $F'\cup\{0,1\}$ with $\varphi(0)=0$ and $\varphi(1)=1$. These two sets are closed in $I$. If $(a,b)$ is a connected component of the complement of the first set in $I$, no point of the second set lies between $\varphi(a)$ and $\varphi(b)$, and every component of the complement of the second set is of the form $(\varphi(a),\varphi(b))$. So $\varphi$ extends to an increasing bijection $\rho$ of $I$ that is affine on all intervals $[a,b]$ of this kind. An increasing bijection of $I$ is a homeomorphism.

*Item (4).* We have $\nu(\emptyset)=0$. Let $\lambda\ge1$ be a countable ordinal. Choose numbers $c_\eta>0$ for $\eta<\lambda$ with $\sum_{\eta<\lambda}c_\eta=\frac12$, and put

$$
f(\xi)=\sum_{\xi\le\eta<\lambda}c_\eta=\frac12-\sum_{\eta<\xi}c_\eta\qquad(\xi<\lambda).
$$

Then $0<f(\xi)\le\frac12$, and $f$ is strictly decreasing. Let $F$ be the image of $f$, and let $x\in(0,1]$ be the limit of a sequence $(f(\xi_k))_k$ of points of $F\setminus\{x\}$. We may assume that the sequence is strictly monotone. It is not increasing, because there is no strictly decreasing sequence of ordinals. So it is decreasing, and $(\xi_k)$ is strictly increasing. Let $\sigma=\sup_k\xi_k\le\lambda$. Then

$$
x=\lim_kf(\xi_k)=\frac12-\sum_{\eta<\sigma}c_\eta .
$$

If $\sigma=\lambda$, this is $0$, which is excluded. So $\sigma<\lambda$ and $x=f(\sigma)\in F$. Hence $F$ is closed in $(0,1]$ and has no limits from the left, so $F\in\mathcal{F}$, and $\nu(F)=\lambda$.

*Item (5).* By (1) it suffices to show that $f(C)$ is closed in $(0,1]$. Let $x\in(0,1]$ be the limit of points of $f(C)\setminus\{x\}$. Then $x\in F$, so $x=f(\sigma)$ for some $\sigma<\lambda$. As $x$ is not a limit of $F$ from the left, there are $\xi_k\in C$ with $f(\xi_k)>x$ and $f(\xi_k)\to x$. Then $\xi_k<\sigma$. Put $\tau=\sup_k\xi_k$. We have $\xi_k\le\tau\le\sigma$, so $f(\xi_k)\ge f(\tau)\ge x$ for all $k$. So $f(\tau)=x$, and $\tau=\sigma$. By the assumption $\tau\in C$, and so $x\in f(C)$.
:::

:::{prf:lemma} Partitions of powers of omega
:label: lem-partitions-of-powers-of-omega

Let $\gamma$ be an ordinal and $W$ a well-ordered set of order type $\omega^\gamma$. If $W=Y\cup Y'$, then $Y$ or $Y'$ has order type $\omega^\gamma$.
:::

:::{prf:proof}
We may assume $W=\omega^\gamma$. By {prf:ref}`prop-order-type-comparison`(3) the order types of $Y$ and $Y'$ are at most $\omega^\gamma$. So it suffices to show that one of them is at least $\omega^\gamma$. We use induction on $\gamma$. The case $\gamma=0$ is clear, since $\omega^0=1$.

Let $\gamma=\delta+1$. For $i\in\mathbb{N}$ the set $X_i=\{\omega^\delta i+\xi:\xi<\omega^\delta\}$ has order type $\omega^\delta$, and the elements of $X_i$ are smaller than those of $X_j$ for $i<j$. By the induction hypothesis $Y\cap X_i$ or $Y'\cap X_i$ has order type $\omega^\delta$ for every $i$. We may assume that this holds for $Y$ and infinitely many $i$. Then for every $k\in\mathbb{N}$ the set $Y$ has a subset of order type $\omega^\delta k$. So the order type of $Y$ is at least $\sup_k\omega^\delta k=\omega^\gamma$.

Let $\gamma$ be a limit ordinal. For every $\delta<\gamma$ the initial segment $\omega^\delta$ of $W$ has the order type $\omega^\delta$, so $Y\cap\omega^\delta$ or $Y'\cap\omega^\delta$ has the order type $\omega^\delta$. We may assume that this holds for $Y$ and for a cofinal set of ordinals $\delta<\gamma$. Then the order type of $Y$ is at least $\omega^\delta$ for all these $\delta$, hence at least $\omega^\gamma$.
:::

:::{prf:lemma} Closed cofinal copies
:label: lem-closed-cofinal-copies-of-powers-of-omega

Let $1\le\alpha\le\beta$ be countable ordinals. There is a cofinal subset $C$ of $\omega^\beta$ of order type $\omega^\alpha$ that contains the supremum of each of its nonempty subsets that has an upper bound in $\omega^\beta$.
:::

:::{prf:proof}
The ordinals $\omega^\alpha$ and $\omega^\beta$ are additively principal by {prf:ref}`thm-additively-principal`, and they are countable limit ordinals. By {prf:ref}`prop-cofinality-ordinals`(1) there are strictly increasing sequences $(\xi_i)_{i\in\mathbb{N}}$ and $(\eta_i)_{i\in\mathbb{N}}$ of ordinals with $\sup_i\xi_i=\omega^\alpha$ and $\sup_i\eta_i=\omega^\beta$. Put $\mu_0=0$ and $\mu_{i+1}=\max\{\mu_i+\xi_i+1,\eta_i\}$. Since $\xi_i<\omega^\alpha\le\omega^\beta$ and $\omega^\beta$ is additively principal, $\mu_i<\omega^\beta$ for all $i$. Let $C$ be the union of the intervals $J_i=\{\xi:\mu_i\le\xi\le\mu_i+\xi_i\}$. The elements of $J_i$ are smaller than those of $J_{i+1}$, and $\mu_{i+1}\ge\eta_i$, so $C$ is a cofinal subset of $\omega^\beta$. A nonempty subset of $C$ that has an upper bound in $\omega^\beta$ is contained in the union of finitely many intervals $J_i$. Its supremum is the supremum of its intersection with one of these intervals, and it belongs to this interval. The set $J_0\cup\dots\cup J_i$ has the order type $(\xi_0+1)+\dots+(\xi_i+1)$, which is smaller than $\omega^\alpha$, because $\omega^\alpha$ is additively principal and a limit ordinal, and which is greater than $\xi_i$. These sets are initial segments of $C$ with union $C$. So $C$ has the order type $\omega^\alpha$.
:::

:::{prf:definition} Parameters
:label: def-parameters-of-ordinal-ideals

Let $\omega_1$ be the least uncountable ordinal.

1. For a limit ordinal $\lambda$ let $\beta(\lambda)$ be the last exponent in the Cantor normal form of $\lambda$ to the base $\omega$. So $\beta(\lambda)\ge1$, and there is an ordinal $\lambda_0$ with $\lambda=\lambda_0+\omega^{\beta(\lambda)}$.
2. A *parameter* is a pair $(\kappa,\Gamma)$ such that $\kappa=\omega_1$ or $\kappa=\omega^\gamma$ for some countable ordinal $\gamma$, and such that $\Gamma$ is an initial segment of the set $\{\beta:1\le\beta<\omega_1,\ \omega^\beta\le\kappa\}$. Here $\Gamma=\emptyset$ is allowed. Let $\Lambda(\kappa,\Gamma)$ be the set of all countable ordinals $\lambda$ with one of the following properties: $\lambda$ is $0$ or a successor ordinal and $\lambda<\kappa$; or $\lambda$ is a limit ordinal, $\lambda\le\kappa$, and $\beta(\lambda)\in\Gamma$.
3. Let $P$ be a pseudo-arc, $p\in P$, and $w$ a normalised Whitney map on $\mathcal{C}(P)$. For $n\in E_p$ the pair $(\emptyset,A(n))$ is admissible, so $A(n)$ has an order type $\nu(A(n))$ for the relation $>$ by {prf:ref}`lem-closed-sets-without-limits-from-the-left`(1). By {prf:ref}`prop-properties-of-rooted-level-sets`(5) this order type does not depend on $w$. For a parameter $(\kappa,\Gamma)$ put

   $$
   E_p(\kappa,\Gamma)=\{n\in E_p:\nu(A(n))\in\Lambda(\kappa,\Gamma)\}.
   $$
:::

In terms of the set $F=A(n)$ the condition $\nu(F)\in\Lambda(\kappa,\Gamma)$ says the following, by {prf:ref}`lem-closed-sets-without-limits-from-the-left`(2). If $F$ is compact, then $\nu(F)<\kappa$. If $F$ has points arbitrarily close to $0$, then $\nu(F)\le\kappa$ and $\beta(\nu(F))\in\Gamma$.

:::{prf:theorem} Ordinal parameters
:label: thm-ordinal-parameters

Let $P$ be a pseudo-arc and $p\in P$, with $H_p$ as in {prf:ref}`def-rooted-chain` and $E_p$ and $Z_p$ as in {prf:ref}`def-moved-hull-subgroups`.

1. The normal subgroups of $H_p$ that are contained in $E_p$ and determined by the level sets are exactly the groups $E_p(\kappa,\Gamma)$ of {prf:ref}`def-parameters-of-ordinal-ideals`, where $(\kappa,\Gamma)$ runs through all parameters.
2. For two parameters, $E_p(\kappa,\Gamma)\subseteq E_p(\kappa',\Gamma')$ if and only if $\kappa\le\kappa'$ and $\Gamma\subseteq\Gamma'$. In particular different parameters give different groups.
3. $E_p(1,\emptyset)=Z_p$, and $E_p(\omega_1,\{\beta:1\le\beta<\omega_1\})=E_p$. The groups $E_p(\omega^\gamma,\emptyset)$ with $\gamma<\omega_1$ form a strictly increasing family of normal subgroups of $H_p$ between $Z_p$ and $E_p$ that is indexed by all countable ordinals.
:::

:::{prf:proof}
Let $\mathcal{F}$ and $\nu$ be as in {prf:ref}`lem-closed-sets-without-limits-from-the-left`. By {prf:ref}`thm-normal-subgroups-determined-by-level-sets`(1) the normal subgroups of $H_p$ that are contained in $E_p$ and determined by the level sets correspond to the invariant ideals of admissible pairs whose members have the form $(\emptyset,F)$. Such an ideal is given by the set $\mathcal{F}_0$ of all $F$ with $(\emptyset,F)$ in the ideal. By {prf:ref}`lem-closed-sets-without-limits-from-the-left`(3) and (4) the subsets $\mathcal{F}_0$ of $\mathcal{F}$ that are invariant under $\mathrm{Homeo}_+(I)$ are the sets $\nu^{-1}(\Lambda)$, where $\Lambda$ is a set of countable ordinals, and $\Lambda=\nu(\mathcal{F}_0)$. We call $\Lambda$ *good* if $\mathcal{F}_0=\nu^{-1}(\Lambda)$ contains $\emptyset$, contains with $F$ every $F'\in\mathcal{F}$ with $F'\subseteq F$, and contains with two sets their union. For (1) we have to show that the good sets are exactly the sets $\Lambda(\kappa,\Gamma)$.

For $F\in\mathcal{F}$ and $0<x<1$ let $F_x=F\cap[x,1]$. This is a compact initial segment of $(F,>)$. If $F$ is not compact, it is a proper initial segment, and $\nu(F_x)<\nu(F)$.

*Tails.* Let $F\in\mathcal{F}$ be not compact, $\lambda=\nu(F)$, $\beta=\beta(\lambda)$, and $\lambda=\lambda_0+\omega^\beta$. We claim that the set $F\cap(0,x)$ has order type $\omega^\beta$ for all sufficiently small $x>0$. Let $f\colon\lambda\to F$ be as in {prf:ref}`lem-closed-sets-without-limits-from-the-left`(5). If $x\le f(\lambda_0)$, then $F\cap(0,x)=\{f(\xi):\mu\le\xi<\lambda\}$ for some $\mu$ with $\lambda_0<\mu<\lambda$. Write $\mu=\lambda_0+\mu'$ with $\mu'<\omega^\beta$. Then $\mu+\omega^\beta=\lambda_0+(\mu'+\omega^\beta)=\lambda_0+\omega^\beta=\lambda$ by {prf:ref}`thm-additively-principal`. So the final segment of $\lambda$ that begins with $\mu$ has order type $\omega^\beta$.

*The sets $\Lambda(\kappa,\Gamma)$ are good.* Let $(\kappa,\Gamma)$ be a parameter and $\mathcal{F}_0=\nu^{-1}(\Lambda(\kappa,\Gamma))$. Then $\emptyset\in\mathcal{F}_0$, since $0<\kappa$. Let $F\in\mathcal{F}_0$. For $0<x<1$ we have $\nu(F_x)<\kappa$, because $\nu(F_x)\le\nu(F)<\kappa$ if $F$ is compact and $\nu(F_x)<\nu(F)\le\kappa$ otherwise.

Let $F'\in\mathcal{F}$ with $\emptyset\ne F'\subseteq F$. If $F'$ is compact and $x=\min F'$, then $F'\subseteq F_x$ and $\nu(F')\le\nu(F_x)<\kappa$, so $F'\in\mathcal{F}_0$. If $F'$ is not compact, then $\inf F'=0$, and so $F$ is not compact. Hence $\nu(F')\le\nu(F)\le\kappa$. For small $x$ the set $F'\cap(0,x)$ has order type $\omega^{\beta(\nu(F'))}$ and is contained in the set $F\cap(0,x)$ of order type $\omega^{\beta(\nu(F))}$. So $\beta(\nu(F'))\le\beta(\nu(F))$, and $\beta(\nu(F'))\in\Gamma$ because $\Gamma$ is an initial segment. Hence $F'\in\mathcal{F}_0$.

Let $F,F'\in\mathcal{F}_0$. Suppose first that both sets are compact and that $\nu(F\cup F')\ge\kappa$. Since $F\cup F'$ is countable, $\kappa=\omega^\gamma$ for a countable ordinal $\gamma$. Let $W$ be the initial segment of $(F\cup F',>)$ of order type $\omega^\gamma$. By {prf:ref}`lem-partitions-of-powers-of-omega` one of the sets $W\cap F$ and $W\cap F'$ has order type $\omega^\gamma$. So $\nu(F)\ge\kappa$ or $\nu(F')\ge\kappa$, a contradiction. Hence $\nu(F\cup F')<\kappa$, and $F\cup F'\in\mathcal{F}_0$. Now suppose that $F\cup F'$ is not compact. For $0<x<1$ the sets $F_x$ and $F'_x$ are compact with types smaller than $\kappa$, so $\nu(F_x\cup F'_x)<\kappa$ by the first case. Every proper initial segment of $(F\cup F',>)$ is contained in a set $F_x\cup F'_x$. So all ordinals smaller than $\nu(F\cup F')$ are smaller than $\kappa$, and $\nu(F\cup F')\le\kappa$. Let $\delta=\beta(\nu(F\cup F'))$. Then $\omega^\delta\le\nu(F\cup F')\le\kappa$. Suppose that $\delta\notin\Gamma$. Then $\beta<\delta$ for all $\beta\in\Gamma$. For small $x$ the set $(F\cup F')\cap(0,x)$ has order type $\omega^\delta$, and it is the union of $F\cap(0,x)$ and $F'\cap(0,x)$, each of which is empty or has an order type $\omega^\beta$ with $\beta\in\Gamma$. This contradicts {prf:ref}`lem-partitions-of-powers-of-omega`. So $\delta\in\Gamma$ and $F\cup F'\in\mathcal{F}_0$.

*Every good set is of this form.* Let $\Lambda$ be good and $\mathcal{F}_0=\nu^{-1}(\Lambda)$.

(a) If $\lambda\in\Lambda$ and $\xi\le\lambda$ is a successor ordinal, then $\xi\in\Lambda$. Let $\nu(F)=\lambda$, and let $f\colon\lambda\to F$ be as in {prf:ref}`lem-closed-sets-without-limits-from-the-left`(5). The set $C=\{\eta:\eta<\xi\}$ has a greatest element, so it satisfies the assumption of this lemma, and $f(C)\in\mathcal{F}$ is a subset of $F$ of type $\xi$.

(b) If $\xi,\zeta\in\Lambda$ are successor ordinals, then $\xi+\zeta\in\Lambda$. Sets of these types are compact subsets of $(0,1)$. By invariance there are $F,F'\in\mathcal{F}_0$ with $\nu(F)=\xi$, $\nu(F')=\zeta$, $F\subseteq(\frac12,1)$, and $F'\subseteq(0,\frac12)$. Then $\nu(F\cup F')=\xi+\zeta$.

(c) Let $\lambda$ be a countable limit ordinal, $\beta=\beta(\lambda)$, and $\lambda=\lambda_0+\omega^\beta$. Then $\lambda\in\Lambda$ if and only if $\omega^\beta\in\Lambda$ and all successor ordinals smaller than $\lambda$ belong to $\Lambda$. Let $\nu(F)=\lambda$, and let $f\colon\lambda\to F$ be as before. By {prf:ref}`lem-closed-sets-without-limits-from-the-left`(5) the sets $F^-=\{f(\eta):\eta\le\lambda_0\}$ and $F^+=\{f(\eta):\lambda_0\le\eta<\lambda\}$ belong to $\mathcal{F}$. Their types are $\lambda_0+1$ and $\omega^\beta$, and $\lambda_0+1<\lambda$. If $\lambda\in\Lambda$, then $F^+\in\mathcal{F}_0$, and the rest follows from (a). Conversely, if $\omega^\beta$ and $\lambda_0+1$ belong to $\Lambda$, then $F=F^-\cup F^+\in\mathcal{F}_0$.

(d) If $\omega^\beta\in\Lambda$ and $1\le\alpha\le\beta$, then $\omega^\alpha\in\Lambda$. This follows from {prf:ref}`lem-closed-cofinal-copies-of-powers-of-omega` and {prf:ref}`lem-closed-sets-without-limits-from-the-left`(5).

Let $\Sigma$ be the set of the successor ordinals in $\Lambda$. If $\Sigma=\emptyset$, then $\Lambda$ contains no limit ordinal by (a), so $\Lambda=\{0\}=\Lambda(1,\emptyset)$. Let $\Sigma\ne\emptyset$ and $\kappa=\sup\Sigma\le\omega_1$. By (a) we have $1\in\Sigma$, and by (b) $\sigma+1\in\Sigma$ for all $\sigma\in\Sigma$. So $\sigma<\kappa$ for all $\sigma\in\Sigma$. If $\xi<\kappa$, there is $\sigma\in\Sigma$ with $\xi+1\le\sigma$, and $\xi+1\in\Sigma$ by (a). So $\Sigma$ is the set of all successor ordinals smaller than $\kappa$. If $\xi,\zeta<\kappa$, then $(\xi+1)+(\zeta+1)\in\Sigma$ by (b), and so $\xi+\zeta<\kappa$. Hence $\kappa$ is additively principal. By {prf:ref}`thm-additively-principal` it is a power $\omega^\gamma$, and $\gamma\le\omega^\gamma$ is countable if $\kappa<\omega_1$. Let $\Gamma$ be the set of all countable $\beta\ge1$ with $\omega^\beta\in\Lambda$. If $\beta\in\Gamma$, all successor ordinals smaller than $\omega^\beta$ are in $\Sigma$ by (a), so $\omega^\beta\le\kappa$. By (d) the set $\Gamma$ is an initial segment of $\{\beta:1\le\beta<\omega_1,\omega^\beta\le\kappa\}$. So $(\kappa,\Gamma)$ is a parameter. By (c) a countable limit ordinal $\lambda$ belongs to $\Lambda$ if and only if $\beta(\lambda)\in\Gamma$ and $\lambda\le\kappa$. Hence $\Lambda=\Lambda(\kappa,\Gamma)$. This completes the proof of (1).

*Item (2).* By {prf:ref}`thm-normal-subgroups-determined-by-level-sets`(1) and {prf:ref}`lem-closed-sets-without-limits-from-the-left`(4) the inclusion of the groups is equivalent to $\Lambda(\kappa,\Gamma)\subseteq\Lambda(\kappa',\Gamma')$. This holds if $\kappa\le\kappa'$ and $\Gamma\subseteq\Gamma'$. Conversely suppose that $\Lambda(\kappa,\Gamma)\subseteq\Lambda(\kappa',\Gamma')$. If $\kappa'<\kappa$, then $\kappa>1$ is a limit ordinal, so the successor ordinal $\kappa'+1$ is smaller than $\kappa$ and belongs to $\Lambda(\kappa,\Gamma)$ but not to $\Lambda(\kappa',\Gamma')$. So $\kappa\le\kappa'$. If $\beta\in\Gamma$, then $\omega^\beta\in\Lambda(\kappa,\Gamma)\subseteq\Lambda(\kappa',\Gamma')$, and $\beta\in\Gamma'$.

*Item (3).* Since $\Lambda(1,\emptyset)=\{0\}$, the group $E_p(1,\emptyset)$ consists of the $n\in E_p$ with $A(n)=\emptyset$. The second equality holds because $\Lambda(\omega_1,\{\beta:1\le\beta<\omega_1\})$ contains all countable ordinals. The last statement follows from (2).
:::

(sec-normal-subgroups-increasing-homeomorphisms)=
## Normal subgroups of the increasing homeomorphisms of the interval

A normal subgroup $K$ of $H_p$ acts on the rooted chain by the normal subgroup $\theta_p(K)$ of $\mathrm{Homeo}_+(I)$. There are only five possibilities for this group.

:::{prf:definition} Homeomorphisms that are the identity near an end point
:label: def-end-point-subgroups-of-the-interval

Let $Q=\mathrm{Homeo}_+(I)$ be the group of increasing homeomorphisms of $I$. Let $Q_0$ be the set of all $f\in Q$ that are the identity on $[0,\varepsilon]$ for some $\varepsilon>0$, let $Q_1$ be the set of all $f\in Q$ that are the identity on $[1-\varepsilon,1]$ for some $\varepsilon>0$, and let $Q_{\mathrm{c}}=Q_0\cap Q_1$.
:::

:::{prf:theorem} Normal subgroups of the group of increasing homeomorphisms
:label: thm-normal-subgroups-increasing-homeomorphisms

Let $Q=\mathrm{Homeo}_+(I)$, $Q_0$, $Q_1$, and $Q_{\mathrm{c}}$ be as in {prf:ref}`def-end-point-subgroups-of-the-interval`.

1. The groups $\{\mathrm{id}\}$, $Q_{\mathrm{c}}$, $Q_0$, $Q_1$, and $Q$ are different from each other, and they are the only normal subgroups of $Q$.
2. Each of these groups is perfect.
:::

:::{prf:proof}
The five groups are normal in $Q$ and different from each other. In this proof an element of $Q$ is *supported in* a set $X\subseteq I$ if it is the identity on $I\setminus X$.

*Commutators on an interval.* Let $[c,d]\subseteq(c',d')\subseteq I$. We claim that every $f\in Q$ that is supported in $[c,d]$ is a commutator $f=vbv^{-1}b^{-1}$ of elements $v,b\in Q$ that are supported in a compact subset of $(c',d')$. Let $c'<c_0<c$ and $d<d_0<d'$, and let $b\in Q$ be supported in $[c_0,d_0]$ with $b(x)>x$ for $c_0<x<d_0$ and $b(c)>d$. The intervals $b^i([c,d])$ with $i\ge0$ are pairwise disjoint, and they converge to $d_0$. So there is $v\in Q$ that agrees with $b^ifb^{-i}$ on $b^i([c,d])$ for all $i\ge0$ and is the identity elsewhere. The homeomorphism $bvb^{-1}$ agrees with $b^ifb^{-i}$ on $b^i([c,d])$ for all $i\ge1$ and is the identity elsewhere. So $v(bvb^{-1})^{-1}=f$.

*An identity for commutators.* Let $X\subseteq I$ and $g\in Q$ with $g(X)\cap X=\emptyset$, and let $v,b\in Q$ be supported in $X$. Put $v'=gv^{-1}g^{-1}$. This element is supported in $g(X)$, so it commutes with $v$ and $b$. Let $y=vgv^{-1}g^{-1}=vv'$. Then

$$
yby^{-1}b^{-1}=vv'b(v')^{-1}v^{-1}b^{-1}=vbv^{-1}b^{-1}.
$$

If $g$ belongs to a normal subgroup $J$ of $Q$, then $y\in J$, and so $vbv^{-1}b^{-1}\in J$.

*The group $Q_{\mathrm{c}}$.* Let $J\ne\{\mathrm{id}\}$ be a normal subgroup of $Q$. We show $Q_{\mathrm{c}}\subseteq J$. Choose $g\in J$ and a point moved by $g$. There is an open interval $X$ around this point whose closure is contained in $(0,1)$ such that $g(X)\cap X=\emptyset$. Let $f\in Q_{\mathrm{c}}$. Some $\rho\in Q$ maps a compact interval in $(0,1)$ in which $f$ is supported into $X$. By the first two steps $\rho f\rho^{-1}\in J$, and so $f\in J$. The first step with $(c',d')=(0,1)$ also shows that $Q_{\mathrm{c}}$ is perfect.

*Sequences of intervals.* Let $J$ be a normal subgroup of $Q$ that is not contained in $Q_0$. We choose $g\in J\setminus Q_0$. It moves points arbitrarily close to $0$. So we can choose recursively compact intervals $X_1,X_2,\dots$ in $(0,1)$ with nonempty interior that converge to $0$ such that $X_{i+1}\cup g(X_{i+1})$ lies to the left of $X_i\cup g(X_i)$ and $g(X_i)\cap X_i=\emptyset$ for all $i\ge1$. Let $X=\bigcup_iX_i$. Then $g(X)\cap X=\emptyset$. Let $f\in Q$ be an element for which there are compact intervals $Y_i$ in the interior of $X_i$ such that $f$ is supported in $\bigcup_iY_i$. By the first step there are $v_i,b_i\in Q$, supported in $X_i$, such that $f$ agrees with $v_ib_iv_i^{-1}b_i^{-1}$ on $X_i$. Let $v\in Q$ agree with $v_i$ on $X_i$ for all $i$ and be the identity elsewhere, and define $b$ from the $b_i$ in the same way. Then $f=vbv^{-1}b^{-1}$, and $f\in J$ by the second step. Moreover $v,b\in Q_1$.

More generally, let $f\in Q$ be supported in $\bigcup_{i\ge1}Y_i'$, where the sets $Y_i'$ are pairwise disjoint compact intervals in $(0,1)$ that converge to $0$. After a renumbering $Y'_{i+1}$ lies to the left of $Y_i'$ for all $i$. There is $\rho\in Q$ that maps $Y_i'$ into the interior of $X_i$ for all $i$. So $\rho f\rho^{-1}\in J$, and hence $f\in J$. Moreover $f$ is a commutator of two elements of $Q_1$, since $\rho Q_1\rho^{-1}=Q_1$.

*The groups $Q_1$ and $Q_0$.* Let $J$ be as in the previous step. We show $Q_1\subseteq J$. Let $f\in Q_1$. Choose $s_1\in(0,1)$ and then recursively $s_2,s_3,\dots$ with $s_i\to0$ such that $\max\{s_{i+1},f(s_{i+1})\}<\min\{s_i,f(s_i)\}$ for all $i\ge1$. There are pairwise disjoint compact intervals $Y_i'$ in $(0,1)$ that contain $s_i$ and $f(s_i)$ in their interior, and they converge to $0$. Let $\alpha\in Q$ be supported in $\bigcup_iY_i'$ such that $\alpha$ agrees with $f$ on a neighbourhood of $s_i$ for all $i$. Then $\alpha\in J$ by the previous step. The element $\alpha^{-1}f$ is the identity on a neighbourhood of every $s_i$, and it is the identity near $1$, since $\alpha$ and $f$ are. So it is supported in the union of one compact interval in $(s_1,1)$ and of compact intervals in $(s_{i+1},s_i)$ for $i\ge1$. By the previous step $\alpha^{-1}f\in J$. So $f\in J$. The same decomposition, with $J=Q$, shows that every element of $Q_1$ is a product of two commutators of elements of $Q_1$, so $Q_1$ is perfect. Conjugation with the homeomorphism $x\mapsto1-x$ of $I$ shows that a normal subgroup that is not contained in $Q_1$ contains $Q_0$, and that $Q_0$ is perfect.

*Conclusion.* Every $f\in Q$ is a product of an element of $Q_1$ and an element of $Q_0$: choose $\alpha\in Q_1$ that agrees with $f$ near $0$, then $\alpha^{-1}f\in Q_0$. So $Q=Q_1Q_0$, and $Q$ is perfect. Let $J\ne\{\mathrm{id}\}$ be a normal subgroup of $Q$. Then $Q_{\mathrm{c}}\subseteq J$. If $J\subseteq Q_0$ and $J\subseteq Q_1$, then $J=Q_{\mathrm{c}}$. If $J\subseteq Q_0$ and $J\not\subseteq Q_1$, then $J=Q_0$. If $J\not\subseteq Q_0$ and $J\subseteq Q_1$, then $J=Q_1$. In the remaining case $J$ contains $Q_0$ and $Q_1$, so $J=Q$.
:::

(sec-normal-subgroups-with-chain-image)=
## Normal subgroups that act on the rooted chain

:::{prf:proposition} Normal subgroups with given intersection and image
:label: prop-normal-subgroups-with-given-intersection-and-image

Let $\theta\colon H\to Q$ be a surjective homomorphism of groups with kernel $N$, let $G\subseteq N$ be a normal subgroup of $H$, and let $J$ be a perfect normal subgroup of $Q$. Let $\bar\theta\colon H/G\to Q$ be the homomorphism induced by $\theta$, and let $C$ be the group of all elements of $\bar\theta^{-1}(J)$ that commute with all elements of $N/G$. There is a normal subgroup $K$ of $H$ with $K\cap N=G$ and $\theta(K)=J$ if and only if $\bar\theta(C)=J$ and the commutator subgroup $C'$ of $C$ has trivial intersection with $N/G$. In this case $K$ is unique, and $K/G=C'$.
:::

:::{prf:proof}
Let $K$ be a normal subgroup of $H$ with $K\cap N=G$ and $\theta(K)=J$. The normal subgroups $K/G$ and $N/G$ of $H/G$ have trivial intersection. A commutator of an element of the first and an element of the second belongs to both, so $K/G$ and $N/G$ commute. Hence $K/G\subseteq C$, and $\bar\theta(C)=J$. Moreover $\bar\theta$ maps $K/G$ isomorphically onto $J$, so $K/G$ is perfect. Let $c\in C$. There is $k\in K/G$ with $\bar\theta(k)=\bar\theta(c)$. The element $z=k^{-1}c$ belongs to $N/G$ and to $C$, so it lies in the centre $Z$ of $N/G$. So $C=(K/G)Z$. Since $K/G$ and $Z$ commute and $Z$ is abelian, $C'=(K/G)'=K/G$. This proves that $K$ is unique and that $C'\cap(N/G)$ is trivial.

Conversely suppose that $\bar\theta(C)=J$ and that $C'\cap(N/G)$ is trivial. The group $C$ is the intersection of two normal subgroups of $H/G$, so it is normal, and so is $C'$. Let $K$ be the preimage of $C'$ in $H$. Then $K$ is normal in $H$ and $K\cap N=G$. By {prf:ref}`prop-derived-series`(1) we have $\theta(K)=\bar\theta(C')=J'=J$.
:::

:::{prf:lemma} Images on the rooted chain
:label: lem-chain-images-of-moved-hull-subgroups

Let $P$ be a pseudo-arc, $p\in P$, and $w$ a normalised Whitney map on $\mathcal{C}(P)$, with $H_p$, $N_p$, and $\theta_p$ as in {prf:ref}`def-rooted-chain`, $L_p$ and $R_p$ as in {prf:ref}`def-moved-hull-subgroups`, and $Q_0$, $Q_1$, and $Q_{\mathrm{c}}$ as in {prf:ref}`def-end-point-subgroups-of-the-interval`. Then

$$
\theta_p(L_p)=Q_1,\qquad\theta_p(R_p)=Q_0,\qquad\theta_p(L_p\cap R_p)=Q_{\mathrm{c}},
$$

and $H_p=L_pR_p$ and $N_p=(L_p\cap N_p)(R_p\cap N_p)$.
:::

:::{prf:proof}
Let $(D_t)_{t\in I}$ be the rooted chain.

*Upper bounds.* Let $h\in L_p$. By {prf:ref}`thm-composant-preserving-homeomorphisms` there is $s\in(0,1)$ such that $h(D)=D$ for every subcontinuum $D$ of $P$ with $w(D)=s$. For $t\ge s$ the set $D_t$ is a union of such subcontinua, so $h(D_t)=D_t$. Hence $\theta_p(h)$ is the identity on $[s,1]$, and $\theta_p(h)\in Q_1$. If $h\in R_p$ is the identity on $D_t$, then $\theta_p(h)$ is the identity on $[0,t]$, and $\theta_p(h)\in Q_0$.

*Extensions.* Let $0<t<1$, and let $f$ be a homeomorphism of $D_t$ with $f(p)=p$. By {prf:ref}`cor-supported-extension-preserves-larger-continua` with $O=P$ there is $k\in\mathrm{Homeo}(P)$ with $k|_{D_t}=f$ that maps every $D_u$ with $u>t$ and every composant of $P$ onto itself. So $k\in L_p$.

*The image of $L_p$.* Let $\alpha\in Q_1$ be the identity on $[t,1]$, where $0<t<1$. The continuum $D_t$ is a pseudo-arc, $K\mapsto w(K)/t$ is a normalised Whitney map on $\mathcal{C}(D_t)$, and the sets $D_u$ with $u\le t$ are the members of the rooted chain of $(D_t,p)$. By {prf:ref}`thm-rooted-chain-action`(1), applied to $D_t$, there is a homeomorphism $f$ of $D_t$ with $f(p)=p$ and $f(D_u)=D_{\alpha(u)}$ for $0\le u\le t$. Let $k\in L_p$ be an extension as above. Then $\theta_p(k)=\alpha$.

*A correction.* Let $h\in H_p$ be such that $\theta_p(h)$ is the identity on $[0,t]$, where $0<t<1$. The inverse of $h|_{D_t}$ is a homeomorphism of $D_t$ that maps every $D_u$ with $u\le t$ onto itself. Let $k\in L_p$ be an extension as above. Then $k\in L_p\cap N_p$, and $kh$ is the identity on $D_t$. So $kh\in R_p$ and $\theta_p(kh)=\theta_p(h)$.

*The other images.* Let $\alpha\in Q_0$. By {prf:ref}`thm-rooted-chain-action`(1) there is $h\in H_p$ with $\theta_p(h)=\alpha$. The correction gives an element of $R_p$ with the image $\alpha$. If $\alpha\in Q_{\mathrm{c}}$, we can choose $h\in L_p$, and then $kh\in L_p\cap R_p$.

*The products.* Let $h\in H_p$. By {prf:ref}`thm-normal-subgroups-increasing-homeomorphisms`(1) the normal subgroup $Q_1Q_0$ of $\mathrm{Homeo}_+(I)$ is the whole group. So $\theta_p(h)=\alpha_1\alpha_0$ with $\alpha_1\in Q_1$ and $\alpha_0\in Q_0$. Let $l\in L_p$ with $\theta_p(l)=\alpha_1$. Then $\theta_p(l^{-1}h)=\alpha_0$ is the identity on some $[0,t]$ with $0<t<1$. The correction gives $k\in L_p\cap N_p$ with $kl^{-1}h\in R_p$. So $h=(lk^{-1})(kl^{-1}h)\in L_pR_p$. If $h\in N_p$, we can take $l=\mathrm{id}$, and then $h=k^{-1}(kh)$ with $k^{-1}\in L_p\cap N_p$ and $kh\in R_p\cap N_p$.
:::

:::{prf:theorem} Normal subgroups with given image on the rooted chain
:label: thm-normal-subgroups-with-given-chain-image

Let $P$ be a pseudo-arc, $p\in P$, and $w$ a normalised Whitney map on $\mathcal{C}(P)$, with $H_p$, $N_p$, and $\theta_p$ as in {prf:ref}`def-rooted-chain`, $L_p$ and $R_p$ as in {prf:ref}`def-moved-hull-subgroups`, and $Q_0$, $Q_1$, and $Q_{\mathrm{c}}$ as in {prf:ref}`def-end-point-subgroups-of-the-interval`. Let $\mathcal{J}$ be an invariant ideal of admissible pairs and $M_{\mathcal{J}}\subseteq N_p$ the corresponding group ({prf:ref}`def-ideal-of-admissible-pairs`). For every normal subgroup $J$ of $\mathrm{Homeo}_+(I)$ there is at most one normal subgroup $K$ of $H_p$ with $K\cap N_p=M_{\mathcal{J}}$ and $\theta_p(K)=J$. For $J=\{\mathrm{id}\}$ it is $K=M_{\mathcal{J}}$. In the other cases the following holds.

1. For $J=Q_{\mathrm{c}}$ the group $K$ exists if and only if $\mathcal{J}$ contains all admissible pairs $(B,A)$ with $A\subseteq[a,b]$ for some $0<a<b<1$. Then $K=M_{\mathcal{J}}(L_p\cap R_p)$.
2. For $J=Q_1$ the group $K$ exists if and only if $\mathcal{J}$ contains all admissible pairs $(B,A)$ with $A\subseteq(0,b]$ for some $b<1$. Then $K=M_{\mathcal{J}}L_p$.
3. For $J=Q_0$ the group $K$ exists if and only if $\mathcal{J}$ contains all admissible pairs $(B,A)$ with $A\subseteq[a,1]$ for some $a>0$. Then $K=M_{\mathcal{J}}R_p$.
4. For $J=\mathrm{Homeo}_+(I)$ the group $K$ exists if and only if $\mathcal{J}$ contains all admissible pairs. Then $K=H_p$.
:::

:::{prf:proof}
By {prf:ref}`thm-rooted-chain-action`(1) the map $\theta_p\colon H_p\to\mathrm{Homeo}_+(I)$ is a surjective homomorphism with kernel $N_p$, and by {prf:ref}`thm-normal-subgroups-increasing-homeomorphisms`(2) all normal subgroups of $\mathrm{Homeo}_+(I)$ are perfect. So the uniqueness follows from {prf:ref}`prop-normal-subgroups-with-given-intersection-and-image`. The case $J=\{\mathrm{id}\}$ is clear.

*Necessity.* Let $K$ be a normal subgroup of $H_p$ with $K\cap N_p=M_{\mathcal{J}}$ and $\theta_p(K)=J\ne\{\mathrm{id}\}$. Let $(B',A')$ be an admissible pair of the kind that is named in the statement for the group $J$. We have to show $(B',A')\in\mathcal{J}$. We may assume $A'\ne\emptyset$. Choose $a,b$ with $0\le a<b\le1$ as follows. If $J\subseteq Q_0$, let $0<a<\inf A'$, and otherwise let $a=0$. If $J\subseteq Q_1$, let $\sup A'<b<1$, and otherwise let $b=1$. Then $A'\subseteq[a,b]$ and $B'\subseteq(a,b]$. Choose $\alpha\in\mathrm{Homeo}_+(I)$ with $\alpha(x)>x$ for $a<x<b$ and $\alpha(x)=x$ for all other $x\in I$. By the choice of $a$ and $b$ we have $\alpha\in J$. Fix $s_0\in(a,b)$, and put $s_j=\alpha^j(s_0)$ for $j\in\mathbb{Z}$. Then $s_j\to b$ for $j\to\infty$ and $s_j\to a$ for $j\to-\infty$. Let

$$
F=\{b\}\cup\bigcup_{j\ \mathrm{even}}(s_{j-1},s_j].
$$

Every limit of $F$ from the left in $(0,1]$ belongs to $F$: it is $b$, or it lies in an interval $(s_{j-1},s_j]$, and then $j$ is even. So the pair of $F$ and its closure in $(0,1]$ is admissible, and by {prf:ref}`thm-realisation-of-level-sets` there is $n\in N_p$ with $B(n)=F$. Let $k\in K$ with $\theta_p(k)=\alpha$, and put $g=knk^{-1}n^{-1}$. Since $K$ and $N_p$ are normal in $H_p$, we have $g\in K\cap N_p=M_{\mathcal{J}}$.

By {prf:ref}`prop-properties-of-rooted-level-sets`(3) we have $B(knk^{-1})=\alpha(F)=\{b\}\cup\bigcup_{j\ \mathrm{odd}}(s_{j-1},s_j]$. So every $t\in(a,b)$ belongs to exactly one of the sets $B(knk^{-1})$ and $B(n^{-1})=B(n)$. By {prf:ref}`prop-properties-of-rooted-level-sets`(2), applied to $knk^{-1}=gn$ and to $n^{-1}=(knk^{-1})^{-1}g$, every such $t$ belongs to $B(g)$. So $(a,b)\subseteq B(g)$. As the pair of level sets of $g$ is admissible, $(a,b]\subseteq B(g)$ and $[a,b]\cap(0,1]\subseteq A(g)$. Hence $(B',A')\le(B(g),A(g))\in\mathcal{J}$, and so $(B',A')\in\mathcal{J}$.

*Sufficiency.* Let $G$ be the group $L_p\cap R_p$, $L_p$, $R_p$, or $H_p$ in the cases (1) to (4). By {prf:ref}`lem-chain-images-of-moved-hull-subgroups` we have $\theta_p(G)=J$. By {prf:ref}`prop-properties-of-moved-hull-subgroups`(3) the level sets of the elements of $G\cap N_p$ form admissible pairs of the kind named in the statement, in case (1) because $A(n)\subseteq[a,1]\cap(0,b]$ for some $a>0$ and $b<1$. So $G\cap N_p\subseteq M_{\mathcal{J}}$ by the assumption on $\mathcal{J}$. The group $K=M_{\mathcal{J}}G$ is normal in $H_p$, and $\theta_p(K)=J$. As $M_{\mathcal{J}}\subseteq N_p$, we have $K\cap N_p=M_{\mathcal{J}}(G\cap N_p)=M_{\mathcal{J}}$. In case (4) this group is $H_p$.
:::

The next two statements concern normal subgroups $K$ of $H_p$ for which nothing is assumed on how the elements of $K\cap N_p$ are determined.

:::{prf:proposition} Arbitrary intersections with the kernel
:label: prop-arbitrary-intersections-with-the-kernel

Let $P$ be a pseudo-arc, $p\in P$, and $w$ a normalised Whitney map on $\mathcal{C}(P)$, with $H_p$, $N_p$, and $\theta_p$ as in {prf:ref}`def-rooted-chain`, $L_p$ and $R_p$ as in {prf:ref}`def-moved-hull-subgroups`, and $Q_0$, $Q_1$, and $Q_{\mathrm{c}}$ as in {prf:ref}`def-end-point-subgroups-of-the-interval`. Let $K$ be a normal subgroup of $H_p$.

1. If $K\cap N_p\subseteq R_p$, then $\theta_p(K)\subseteq Q_0$. If $K\cap N_p\subseteq L_p$, then $\theta_p(K)\subseteq Q_1$.
2. $K\cap N_p=R_p\cap N_p$ if and only if $K$ is one of the groups $R_p\cap N_p$, $R_p\cap\theta_p^{-1}(Q_{\mathrm{c}})$, and $R_p$.
3. $K\cap N_p=L_p\cap N_p$ if and only if $K$ is one of the groups $L_p\cap N_p$, $L_p\cap\theta_p^{-1}(Q_{\mathrm{c}})$, and $L_p$.
4. $K\cap N_p=L_p\cap R_p\cap N_p$ if and only if $K$ is one of the groups $L_p\cap R_p\cap N_p$ and $L_p\cap R_p$.
:::

:::{prf:proof}
*Item (1).* Let $\theta_p(K)\not\subseteq Q_0$, and choose $k\in K$ such that $\alpha=\theta_p(k)$ moves points arbitrarily close to $0$. There are $t_1,t_2,\dots\in(0,1)$ with $t_i\to0$ and $\alpha(t_i)\ne t_i$ such that $\max\{t_{i+1},\alpha(t_{i+1})\}<\min\{t_i,\alpha(t_i)\}$ for all $i$. The set $F=\{t_i:i\ge1\}$ is closed in $(0,1]$ and has no limits from the left in $(0,1]$. So $(F,F)$ is an admissible pair, and by {prf:ref}`thm-realisation-of-level-sets` there is $n\in N_p$ with $B(n)=F$. Then $B(knk^{-1})=\alpha(F)$ is disjoint from $F$. Let $g=knk^{-1}n^{-1}\in K\cap N_p$. By {prf:ref}`prop-properties-of-rooted-level-sets`(2), applied to $n^{-1}=(knk^{-1})^{-1}g$, we have $F\subseteq B(g)$. So $g\notin R_p$ by {prf:ref}`prop-properties-of-moved-hull-subgroups`(3).

Let $\theta_p(K)\not\subseteq Q_1$. In the same way there are $k\in K$ and $t_i\in(0,1)$ with $t_i\to1$ such that $\alpha=\theta_p(k)$ satisfies $\alpha(t_i)\ne t_i$ and $\max\{t_i,\alpha(t_i)\}<\min\{t_{i+1},\alpha(t_{i+1})\}$ for all $i$. Let $F=\{t_i:i\ge1\}\cup\{1\}$. The pair $(F,F)$ is admissible. Let $n\in N_p$ with $B(n)=F$, and let $g=knk^{-1}n^{-1}\in K\cap N_p$. As before, every $t_i$ belongs to $B(g)$. Since $1$ is a limit of these points from the left, $1\in B(g)$, and $g\notin L_p$.

*Items (2) to (4).* Let $G$ be $R_p$, $L_p$, or $L_p\cap R_p$. By {prf:ref}`lem-chain-images-of-moved-hull-subgroups` the image $\theta_p(G)$ is $Q_0$, $Q_1$, or $Q_{\mathrm{c}}$. Each of these groups contains $Q_{\mathrm{c}}$. So the groups $G\cap N_p$, $G\cap\theta_p^{-1}(Q_{\mathrm{c}})$, and $G$ are normal subgroups of $H_p$ with intersection $G\cap N_p$ with $N_p$ and with the images $\{\mathrm{id}\}$, $Q_{\mathrm{c}}$, and $\theta_p(G)$. Conversely let $K\cap N_p=G\cap N_p$. By (1) we have $\theta_p(K)\subseteq\theta_p(G)$. By {prf:ref}`thm-normal-subgroups-increasing-homeomorphisms`(1) the image $\theta_p(K)$ is one of the groups $\{\mathrm{id}\}$, $Q_{\mathrm{c}}$, and $\theta_p(G)$. By {prf:ref}`prop-normal-subgroups-with-given-intersection-and-image` and {prf:ref}`thm-normal-subgroups-increasing-homeomorphisms`(2) the group $K$ is determined by this image. So $K$ is one of the three groups. In case (4) the last two are equal.
:::

:::{prf:corollary} Normal subgroups with trivial image on the rooted chain
:label: cor-normal-subgroups-without-chain-image

Let $P$ be a pseudo-arc and $p\in P$, with $H_p$ and $N_p$ as in {prf:ref}`def-rooted-chain` and $E_p$ as in {prf:ref}`def-moved-hull-subgroups`. If $K$ is a normal subgroup of $H_p$ with $K\cap N_p\subseteq E_p$, then $K\subseteq N_p$.
:::

:::{prf:proof}
Suppose that $K\not\subseteq N_p$. Then $\theta_p(K)\ne\{\mathrm{id}\}$ for the homomorphism $\theta_p$ of {prf:ref}`def-rooted-chain`, which has the kernel $N_p$. By {prf:ref}`thm-realisation-of-level-sets` there is $n\in N_p$ with $B(n)=\{\frac12\}$. So $n$ permutes the composants of $D_{1/2}$ nontrivially. By {prf:ref}`prop-restriction-to-finitely-many-levels`(2) there is $g\in K\cap N_p$ that permutes the composants of $D_{1/2}$ in the same way as $n$. So $\frac12\in B(g)$, and $g\notin E_p$.
:::

% history

Fine and Schweigert proved in 1955 that the group of increasing homeomorphisms of the interval has exactly five normal subgroups (Theorem 14, p. 247 of {cite}`FineSchweigert1955`) and is equal to its commutator subgroup (Theorem 4, pp. 240–241 of {cite}`FineSchweigert1955`). In 1960 Whittaker gave a general construction of normal subgroups: families of fixed point sets with suitable closure properties define normal subgroups of the homeomorphism group of a space (Lemma 2, p. 1470 of {cite}`Whittaker1960`). In the introduction of that paper he recalled the results known for the line, the circle, and the sphere, and noted that the homeomorphism group of a cell of dimension at least two has infinitely many normal subgroups (p. 1469 of {cite}`Whittaker1960`). In 1978 McDuff studied the identity component of the homeomorphism group of the interior of a compact manifold with boundary. For a set $J$ of boundary components let $G_J$ be the group of its elements that are the identity near the components in $J$. Every nontrivial normal subgroup lies between $G_J$ and the commutator subgroup of $G_J$ for exactly one set $J$ (Theorem 1.1, p. 353 of {cite}`McDuff1978`). The identity for commutators in the proof of {prf:ref}`thm-normal-subgroups-increasing-homeomorphisms` was known before. Anderson used a related argument in 1958 to show that in certain groups of homeomorphisms every element that is the identity on some nonempty open set is a product of four conjugates of any given nontrivial element and its inverse (Theorem I, p. 959 of {cite}`Anderson1958Simplicity`). The identity itself is in a paper of Burago, Ivanov, and Polterovich of 2008 (p. 234 of {cite}`BuragoIvanovPolterovich2008`).

For the pseudo-arc Lewis considered in 1979 the hull of a point and its image under a homeomorphism. He noted that it does not meet an open set on which the homeomorphism is the identity (p. 364 of {cite}`Lewis1979`), which is {prf:ref}`lem-hulls-of-two-points`(3). The list of problems on continua that Lewis published in 1983 contains two questions that are related to this page. A note to one of the problems of Brechner asks for a characterisation of the normal subgroups of the homeomorphism group of the pseudo-arc, and a problem of Jones asks for the structure of the collection of homeomorphisms that leave a given point of the pseudo-arc fixed (Problems 72 and 73, p. 378 of {cite}`Lewis1983Problems`).

The results of this page on the stabiliser of a point come from a preprint of Codenotti and Lupini posted on Zenodo in 2026 {cite:p}`CodenottiLupiniNormal2026`. It has not been refereed. The pairs of level sets and the correspondence with invariant ideals are Theorem 2.1 there, the ordinal parameters are Theorem 3.1, and the normal subgroups with nontrivial image on the rooted chain are treated in Theorem 4.3 and Proposition 4.4. The preprint presents its results as a partial answer to the question of Jones. They do not describe all normal subgroups of the stabiliser. The correspondence with ideals covers those whose intersection with the rooted-chain kernel is determined by the level sets. Of the others, {prf:ref}`prop-arbitrary-intersections-with-the-kernel` describes completely only those for which this intersection is $R_p\cap N_p$ or $L_p\cap R_p\cap N_p$. The part of the lattice of normal subgroups that lies below the group $Z_p$ is the subject of Page [](#sec-germs-of-homeomorphisms-of-the-pseudo-arc).

Some proofs on this page differ from those of the preprint. The preprint bounds the order type of a union of two sets by the natural sum of their order types, which Carruth proved in 1942 (Theorem 1, pp. 263–264 of {cite}`Carruth1942`). This page uses instead that a well-ordered set of type $\omega^\gamma$ that is the union of two subsets has one of the same type ({prf:ref}`lem-partitions-of-powers-of-omega`). This also follows from the theorem of Carruth, because the natural sum of two ordinals smaller than $\omega^\gamma$ is smaller than $\omega^\gamma$. The preprint takes the list of the normal subgroups of the group of increasing homeomorphisms of the interval from Fine and Schweigert, and this page contains a proof of it.
