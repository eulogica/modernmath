(sec-rokhlin-lemma)=
# The Rokhlin lemma

By the Rokhlin lemma, if a bijective map of a standard Borel space preserves a probability measure and almost no point is periodic, then for
every $n$ the space consists, up to a set of small measure, of $n$ disjoint sets, each but the last mapped onto the next one. More
precisely, let $T$ be such a map. Then for every $n\geq1$ and $\varepsilon>0$ there is a measurable set $B$ such that
$B,T(B),\dots,T^{n-1}(B)$ are disjoint and cover the space up to a set of measure less than $\varepsilon$. For example, let $T$ be the
rotation of a circle by an angle that is an irrational multiple of the full angle. A single arc whose length is less than $\frac1{2n}$ of
the circle covers, together with its first $n-1$ images, less than half of the circle, but for a suitable union $B$ of short arcs almost
nothing is left out. If $T$ is not bijective, the lemma holds with preimages in the place of images. For bijective maps it has the
consequence that $T$ is equal, outside a set of small measure, to a map for which every point is periodic.

This page contains, as its main results, the construction of a tower over a set that almost every orbit visits, with a bound for the part of
the space that is left out ({prf:ref}`thm-towers-over-a-visited-set`); the existence, for a bijective map without periodic points, of
measurable sets that meet every orbit and to which no point returns before a given time
({prf:ref}`thm-separated-sets-that-meet-every-orbit`); the Rokhlin lemma for conservative and aperiodic maps, bijective or not, that
preserve a $\sigma$-finite measure ({prf:ref}`thm-rokhlin-lemma-without-invertibility`), and for bijective and aperiodic maps that preserve
a finite measure ({prf:ref}`thm-rokhlin-lemma`); its converse ({prf:ref}`thm-towers-and-aperiodic-maps`); and the approximation by periodic
maps ({prf:ref}`cor-approximation-by-periodic-maps`).

It also contains the definitions of Rokhlin towers and aperiodic maps ({prf:ref}`def-rokhlin-tower`); the first properties of aperiodic maps
({prf:ref}`prop-aperiodic-maps`); the towers for bijective maps and for ergodic maps ({prf:ref}`cor-towers-for-bijective-maps` and
{prf:ref}`cor-towers-for-ergodic-maps`); a covering by sets to which no point returns early ({prf:ref}`lem-covers-by-separated-sets`); sets
of this kind that almost every orbit visits ({prf:ref}`thm-separated-sets-visited-by-almost-every-orbit`), and those of small measure
({prf:ref}`prop-small-sets-visited-by-almost-every-orbit`); examples ({prf:ref}`ex-rokhlin-towers`); and an aperiodic map with an infinite
invariant measure for which the Rokhlin lemma fails ({prf:ref}`ex-towers-and-conservativity`).

**Conventions.** The conventions are those of [](#sec-measure-preserving-maps) and [](#sec-conservative-maps-recurrence). In particular
$\mathbb{N}=\{0,1,2,\dots\}$, and $T^{-n}(A)$ is the preimage of $A$ under the $n$th iterate $T^n$ of a map $T\colon X\to X$, whether $T$ is
bijective or not. The triple $(X,\mathcal{A},\mu)$ is a measure space. Negligible sets are the subsets of null sets
({prf:ref}`def-almost-everywhere`). A map $T\colon X\to X$ is *bijective with a measurable inverse* if it is measurable and bijective and if
$T^{-1}$ is measurable. The orbit of $x$ visits a set $A$ if $T^n(x)\in A$ for some $n\in\mathbb{N}$. A measurable space is countably
separated if there is a sequence of measurable sets that separates its points ({prf:ref}`def-countably-generated`); standard Borel spaces
have this property ({prf:ref}`prop-countably-generated`(3)).

(sec-rl-towers)=
## Towers and aperiodic maps

:::{prf:definition} Rokhlin towers and aperiodic maps
:label: def-rokhlin-tower

Let $T\colon X\to X$ be a measurable map of the measure space $(X,\mathcal{A},\mu)$, and let $n\geq1$ be an integer.

1. A *Rokhlin tower* of height $n$ for $T$ is a sequence $B,T^{-1}(B),\dots,T^{-(n-1)}(B)$ of pairwise disjoint sets with $B\in\mathcal{A}$.
   These sets are the *levels* of the tower.
1. The map $T$ is *aperiodic* for $\mu$ if for every integer $j\geq1$ the set $\{x\in X:T^j(x)=x\}$ is negligible.
:::

The sets $B,T^{-1}(B),\dots,T^{-(n-1)}(B)$ are pairwise disjoint if and only if $B\cap T^{-j}(B)=\varnothing$ for $1\leq j<n$, since
$T^{-i}(B)\cap T^{-(i+j)}(B)=T^{-i}(B\cap T^{-j}(B))$. In other words, no point of $B$ returns to $B$ at one of the times $1,\dots,n-1$. The
map $T$ takes each level except the first one, $B$, into the level before it. If $T$ is bijective with a measurable inverse, then the levels
are also the sets $B_0,T(B_0),\dots,T^{n-1}(B_0)$ with $B_0=T^{-(n-1)}(B)$. So for these maps it makes no difference whether towers are
formed with preimages or with images. If $T$ preserves $\mu$, then all levels have the measure $\mu(B)$, and $n\,\mu(B)\leq\mu(X)$. A
Kakutani tower ({prf:ref}`def-kakutani-tower`) is a different notion: it is a new space over a given map, and its height can vary from point
to point.

:::{prf:proposition} Aperiodic maps
:label: prop-aperiodic-maps

Let $T\colon X\to X$ be a measurable map.

1. If $T$ is nonsingular and aperiodic for $\mu$, then for almost every $x\in X$ the points $x,T(x),T^2(x),\dots$ are pairwise different.
1. If $\mu$ is $\sigma$-finite and atomless, and if $T$ is quasi-ergodic for $\mu$, then $T$ is aperiodic for $\mu$.
:::

:::{prf:proof}
(1) For $i\geq0$ and $j\geq1$ the set of the points $x$ with $T^{i+j}(x)=T^i(x)$ is the preimage under $T^i$ of the set $\{y:T^j(y)=y\}$. So
it is negligible by {prf:ref}`prop-nonsingular-maps`(2), and there are only countably many pairs $(i,j)$.

(2) Let $j\geq1$, and suppose that the set $P=\{x\in X:T^j(x)=x\}$ is not negligible. By {prf:ref}`thm-measurable-hulls`(2) it has a
measurable hull $H$, that is, a measurable set $H\supseteq P$ with $\mu(H\cap A)=\mu^*(P\cap A)$ for every $A\in\mathcal{A}$, and we have
$\mu(H)>0$. Since $\mu$ is atomless, every set of positive measure is the disjoint union of two sets of positive measure. So there are
disjoint measurable sets $E_0,\dots,E_j\subseteq H$ of positive measure. For $0\leq k\leq j$ the set $E_k\setminus T^{-j}(E_k)$ is contained
in $H$ and contains no point of $P$, and so it is a null set.

Let $G_k=\bigcup_{n\geq0}T^{-n}(E_k)$. Then $T^{-1}(G_k)\subseteq G_k$, and $G_k\setminus T^{-1}(G_k)$ is contained in
$E_k\setminus T^{-j}(E_k)$. So $G_k$ is almost invariant. It contains $E_k$, and hence it is conull, because $T$ is quasi-ergodic. So for
almost every $x\in X$ there are $n_0,\dots,n_j\in\mathbb{N}$ with $T^{n_k}(x)\in E_k$ for $0\leq k\leq j$. For almost every $x\in X$ it is
moreover true for all $n\in\mathbb{N}$ and $0\leq k\leq j$ that $T^n(x)\in E_k$ implies $T^{n+j}(x)\in E_k$, because the preimages of the
null sets $E_k\setminus T^{-j}(E_k)$ under the iterates of $T$ are null sets ({prf:ref}`prop-nonsingular-maps`(1)). Since $\mu(X)>0$, there
is a point $x$ with both properties. Two of the $j+1$ numbers $n_0,\dots,n_j$ are congruent modulo $j$, say $n_k\leq n_l$ with $k\neq l$.
Then $T^{n_l}(x)$ lies in $E_k$ and in $E_l$, which is a contradiction, because these sets are disjoint.
:::

:::{prf:theorem} Towers over a set that almost every orbit visits
:label: thm-towers-over-a-visited-set

Let $T\colon X\to X$ preserve $\mu$, let $A\in\mathcal{A}$, and suppose that for almost every $x\in X$ there is $k\in\mathbb{N}$ with
$T^k(x)\in A$. Then for every integer $n\geq1$ there is a set $B\in\mathcal{A}$ such that $B,T^{-1}(B),\dots,T^{-(n-1)}(B)$ are pairwise
disjoint and

$$
\mu\Big(X\setminus\bigcup_{i=0}^{n-1}T^{-i}(B)\Big)\leq(n-1)\,\mu(A).
$$
:::

:::{prf:proof}
Let $V=\bigcup_{k\geq0}T^{-k}(A)$, and for $x\in V$ let $h(x)$ be the least $k\in\mathbb{N}$ with $T^k(x)\in A$. If $x\in V$ and
$0\leq j\leq h(x)$, then $T^j(x)\in V$ and $h(T^j(x))=h(x)-j$. Let $B$ be the set of the points $x\in V$ with $h(x)=n-1+qn$ for some
$q\in\mathbb{N}$. It is measurable, since $\{h=k\}=T^{-k}(A)\setminus\bigcup_{i<k}T^{-i}(A)$.

Let $x\in B$ and $1\leq j<n$. Then $j\leq h(x)$, and $h(T^j(x))=h(x)-j$ is not congruent to $n-1$ modulo $n$. So $T^j(x)\notin B$. Hence
$B\cap T^{-j}(B)=\varnothing$, and the levels are pairwise disjoint.

Let $x\in V$ with $h(x)\geq n-1$, and let $j$ be the remainder of $h(x)-(n-1)$ on division by $n$. Then $0\leq j<n$ and $j\leq h(x)$, and
$h(T^j(x))-(n-1)=h(x)-(n-1)-j$ is a nonnegative multiple of $n$. So $T^j(x)\in B$, that is, $x\in T^{-j}(B)$. The points outside the tower
therefore lie in the null set $X\setminus V$ or in one of the $n-1$ sets $T^{-k}(A)$ with $0\leq k\leq n-2$, and each of these has the
measure $\mu(A)$.
:::

:::{prf:corollary} Towers for bijective maps
:label: cor-towers-for-bijective-maps

Let $T\colon X\to X$ be bijective with a measurable inverse, let $T$ preserve $\mu$, and let $A\in\mathcal{A}$ be a set such that almost
every point of $X$ lies in $\bigcup_{k\geq0}T^k(A)$. Then for every integer $n\geq1$ there is a set $B\in\mathcal{A}$ such that
$B,T(B),\dots,T^{n-1}(B)$ are pairwise disjoint and

$$
\mu\Big(X\setminus\bigcup_{i=0}^{n-1}T^i(B)\Big)\leq(n-1)\,\mu(A).
$$
:::

:::{prf:proof}
The map $T^{-1}$ preserves $\mu$ by {prf:ref}`prop-rules-for-measure-preserving-maps`(4), and for almost every $x$ there is $k\in\mathbb{N}$
such that $(T^{-1})^k(x)\in A$. So we can apply {prf:ref}`thm-towers-over-a-visited-set` to $T^{-1}$. The preimage of $B$ under $(T^{-1})^i$
is $T^i(B)$.
:::

:::{prf:corollary} Towers for ergodic maps
:label: cor-towers-for-ergodic-maps

Let $\mu$ be finite, let $T\colon X\to X$ be bijective with a measurable inverse, let $T$ be ergodic for $\mu$, and let $A\in\mathcal{A}$
with $\mu(A)>0$. Then for every integer $n\geq1$ there is a set $B\in\mathcal{A}$ such that $B,T(B),\dots,T^{n-1}(B)$ are pairwise disjoint
and

$$
\mu\Big(X\setminus\bigcup_{i=0}^{n-1}T^i(B)\Big)\leq(n-1)\,\mu(A).
$$
:::

:::{prf:proof}
The map $T^{-1}$ is ergodic for $\mu$ ({prf:ref}`prop-rules-for-ergodic-maps`(2)). By {prf:ref}`thm-orbits-of-ergodic-maps` almost every
orbit of $T^{-1}$ visits $A$. So the condition of {prf:ref}`cor-towers-for-bijective-maps` holds.
:::

If $T$ is ergodic and conservative, then almost every orbit of $T$ visits every set $A$ of positive measure
({prf:ref}`thm-orbits-of-ergodic-maps`), and {prf:ref}`thm-towers-over-a-visited-set` gives towers with the same bound and with preimages in
the place of images. Here $T$ need not be bijective, and $\mu$ need not be finite. No condition on the space $X$ is needed. If $\mu$ is
atomless and $\sigma$-finite, then $\mu(A)$ can be chosen as small as one likes. For maps that are not ergodic one needs small sets that
almost every orbit visits, and the next subsection constructs them.

(sec-rl-separated-sets)=
## Sets without early returns

:::{prf:lemma} A covering by sets without early returns
:label: lem-covers-by-separated-sets

Let $(X,\mathcal{A})$ be a countably separated measurable space, let $T\colon X\to X$ be measurable, and let $N\geq1$ be an integer. Then
there are sets $C_1,C_2,\dots$ in $\mathcal{A}$ with $C_m\cap T^{-j}(C_m)=\varnothing$ for all $m\geq1$ and $1\leq j<N$ and with

$$
\bigcup_{m\geq1}C_m=\{x\in X:T^j(x)\neq x\text{ for }1\leq j<N\}.
$$
:::

:::{prf:proof}
Let $\mathcal{D}\subseteq\mathcal{A}$ be a countable family that separates the points of $X$ and contains with a set its complement. Then
for any two different points $x$ and $y$ of $X$ there is $D\in\mathcal{D}$ with $x\in D$ and $y\notin D$. For every sequence
$u=(D_1,\dots,D_{N-1})$ of members of $\mathcal{D}$ let $C_u$ be the set of the points $x\in X$ with $x\in D_j$ and $T^j(x)\notin D_j$ for
$1\leq j<N$. There are only countably many sequences $u$, and the sets $C_u$ are measurable. If $x\in C_u$ and $1\leq j<N$, then
$T^j(x)\notin D_j$, and so $T^j(x)\notin C_u$. In particular $T^j(x)\neq x$. Conversely let $x$ be a point with $T^j(x)\neq x$ for
$1\leq j<N$. For every $j$ we choose $D_j\in\mathcal{D}$ with $x\in D_j$ and $T^j(x)\notin D_j$. Then $x\in C_u$ for
$u=(D_1,\dots,D_{N-1})$.
:::

:::{prf:theorem} Sets without early returns that meet every orbit
:label: thm-separated-sets-that-meet-every-orbit

Let $(X,\mathcal{A})$ be a countably separated measurable space, let $T\colon X\to X$ be bijective with a measurable inverse, and let
$N\geq1$ be an integer. Then there is a set $A\in\mathcal{A}$ with $A\cap T^{-j}(A)=\varnothing$ for $1\leq j<N$ such that for every
$x\in X$ with $T^j(x)\neq x$ for $1\leq j<N$ there is $k\in\mathbb{Z}$ with $T^k(x)\in A$.
:::

:::{prf:proof}
Let $C_1,C_2,\dots$ be as in {prf:ref}`lem-covers-by-separated-sets`. For $C\in\mathcal{A}$ let $O(C)=\bigcup_{k\in\mathbb{Z}}T^k(C)$. This
set is measurable, and it consists of the points $x$ for which some $T^k(x)$ with $k\in\mathbb{Z}$ is in $C$. Let

$$
A=\bigcup_{m\geq1}\Big(C_m\setminus\bigcup_{i<m}O(C_i)\Big).
$$

If $x\in A$, then $x$ is in the set with the index $m$, where $m$ is the least index with $x\in O(C_m)$. The points $x$ and $T^j(x)$ lie in
the same sets $O(C_i)$. So if both of them were in $A$, with $1\leq j<N$, then both would be in $C_m$ for the same $m$, in contradiction to
$C_m\cap T^{-j}(C_m)=\varnothing$.

Let $x\in X$ with $T^j(x)\neq x$ for $1\leq j<N$. Then $x$ is in some set $C_i\subseteq O(C_i)$. Let $m$ be the least index with
$x\in O(C_m)$, and let $k\in\mathbb{Z}$ with $T^k(x)\in C_m$. For $i<m$ the point $T^k(x)$ is not in $O(C_i)$, because $x$ is not. So
$T^k(x)\in A$.
:::

This theorem has no exceptional null set, and it does not involve a measure. For a map that is not bijective the set $O(C)$ is replaced by
the set of the points $x$ with $T^a(x)=T^b(y)$ for some $y\in C$ and $a,b\in\mathbb{N}$, which need not be measurable. For the map
$T(z,y)=(0,y)$ of $\mathbb{N}^{\mathbb{N}}\times2^{\mathbb{N}}$ and a closed set $C$ it consists of the points $(z,y)$ for which $y$ is in
the projection of $C$ to $2^{\mathbb{N}}$, and such a projection need not be a Borel set; compare {prf:ref}`thm-analytic-not-borel`. If $T$
is conservative for a measure, then the set of the points whose orbits visit $C$ infinitely often can take the place of $O(C)$.

:::{prf:theorem} Sets without early returns that almost every orbit visits
:label: thm-separated-sets-visited-by-almost-every-orbit

Let $(X,\mathcal{A})$ be a countably separated measurable space, let $T\colon X\to X$ be conservative for the measure $\mu$ on $X$, and let
$N\geq1$ be an integer. Then there is a set $A\in\mathcal{A}$ with $A\cap T^{-j}(A)=\varnothing$ for $1\leq j<N$ such that for almost every
$x\in X$ with $T^j(x)\neq x$ for $1\leq j<N$ we have $T^n(x)\in A$ for infinitely many $n\in\mathbb{N}$. If $T$ preserves $\mu$, then
$N\,\mu(A)\leq\mu(X)$.
:::

:::{prf:proof}
Let $C_1,C_2,\dots$ be as in {prf:ref}`lem-covers-by-separated-sets`, and let $W_m$ be the set of the points $x\in X$ with $T^n(x)\in C_m$
for infinitely many $n\in\mathbb{N}$. This set is measurable, and $x\in W_m$ if and only if $T(x)\in W_m$. Let

$$
A=\bigcup_{m\geq1}\Big((C_m\cap W_m)\setminus\bigcup_{i<m}W_i\Big).
$$

If $x\in A$, then $x\in C_m$, where $m$ is the least index with $x\in W_m$. For $1\leq j<N$ the points $x$ and $T^j(x)$ lie in the same sets
$W_i$. So if both of them were in $A$, then both would be in $C_m$ for the same $m$, in contradiction to $C_m\cap T^{-j}(C_m)=\varnothing$.

By the recurrence theorem ({prf:ref}`thm-poincare-recurrence`(1)) almost every point of $C_m$ is in $W_m$. So almost every
$x\in\bigcup_mC_m$ lies in some set $W_m$. Let $m$ be the least index of this kind. Then $T^n(x)\in C_m$ for infinitely many $n$, and for
each of them the point $T^n(x)$ is in $W_m$ and not in $W_i$ for $i<m$, and hence in $A$.

If $T$ preserves $\mu$, then the $N$ sets $A,T^{-1}(A),\dots,T^{-(N-1)}(A)$ have the measure $\mu(A)$. They are pairwise disjoint, because
$T^{-i}(A)\cap T^{-(i+j)}(A)=T^{-i}(A\cap T^{-j}(A))$. So $N\,\mu(A)\leq\mu(X)$.
:::

:::{prf:proposition} Small sets that almost every orbit visits
:label: prop-small-sets-visited-by-almost-every-orbit

Let $(X,\mathcal{A})$ be a countably separated measurable space, let $\mu$ be a $\sigma$-finite measure on $X$, for example a finite one,
and let $T\colon X\to X$ preserve $\mu$ and be conservative and aperiodic for $\mu$. Then for every $\varepsilon>0$ there is a set
$A\in\mathcal{A}$ with $\mu(A)<\varepsilon$ such that for almost every $x\in X$ we have $T^n(x)\in A$ for infinitely many $n\in\mathbb{N}$.
:::

:::{prf:proof}
First let $\mu$ be finite. We choose an integer $N\geq1$ with $\mu(X)<N\varepsilon$ and take the set $A$ of
{prf:ref}`thm-separated-sets-visited-by-almost-every-orbit`. Since $T$ is aperiodic, almost every point $x$ satisfies $T^j(x)\neq x$ for
$1\leq j<N$, and $\mu(A)\leq\mu(X)/N<\varepsilon$.

In the general case let $X$ be the union of the sets $Y_1,Y_2,\dots\in\mathcal{A}$ of finite measure. For $i\geq1$ let $T_i$ be the map that
$T$ induces on $Y_i$ ({prf:ref}`def-return-time-and-induced-map`). By {prf:ref}`thm-induced-maps-of-conservative-maps` it is conservative
for the finite measure $\mu|_{Y_i}$ and preserves it. It is also aperiodic for this measure: almost every $x\in Y_i$ returns to $Y_i$
infinitely often under $T$ ({prf:ref}`thm-poincare-recurrence`(1)), and then $T_i^j(x)=T^n(x)$ with some $n\geq j$, so that $T_i^j(x)\neq x$
for almost every $x\in Y_i$ and every $j\geq1$. By the first part there is a set $A_i\in\mathcal{A}$ with
$\mu(Y_i\cap A_i)<2^{-i}\varepsilon$ such that for almost every $x\in Y_i$ we have $T_i^j(x)\in A_i$ for infinitely many $j$. We may assume
that $A_i\subseteq Y_i$, since $T_i$ maps $Y_i$ into itself.

Let $A=\bigcup_iA_i$. Then $\mu(A)<\varepsilon$. For almost every $x\in Y_i$ the orbit of $x$ under $T$ visits $A_i$ at infinitely many
times, because the points $T_i^j(x)$ belong to this orbit, at times that increase with $j$. Since $X$ is the union of the sets $Y_i$, almost
every orbit visits $A$ infinitely often.
:::

This fails for maps that are not conservative. Under the map $x\mapsto x+1$ of $\mathbb{R}$, for Lebesgue measure $\lambda$, almost no orbit
visits a given set $A$ of finite measure infinitely often, because $\int_0^1\sum_{n\in\mathbb{Z}}1_A(x+n)\,dx=\lambda(A)$ is finite.

(sec-rl-lemma)=
## The Rokhlin lemma

:::{prf:theorem} Rokhlin lemma for maps that need not be bijective
:label: thm-rokhlin-lemma-without-invertibility

Let $(X,\mathcal{A})$ be a countably separated measurable space, for example a standard Borel space, let $\mu$ be a $\sigma$-finite measure
on $X$, and let $T\colon X\to X$ preserve $\mu$ and be conservative and aperiodic for $\mu$. Then for every integer $n\geq1$ and every
$\varepsilon>0$ there is a set $B\in\mathcal{A}$ such that $B,T^{-1}(B),\dots,T^{-(n-1)}(B)$ are pairwise disjoint and

$$
\mu\Big(X\setminus\bigcup_{i=0}^{n-1}T^{-i}(B)\Big)<\varepsilon .
$$

If $\mu$ is finite, then every map that preserves $\mu$ is conservative, and it is enough that $T$ preserves $\mu$ and is aperiodic.
:::

:::{prf:proof}
By {prf:ref}`prop-small-sets-visited-by-almost-every-orbit` there is a set $A\in\mathcal{A}$ with $\mu(A)<\frac\varepsilon n$ that almost
every orbit visits. The set $B$ of {prf:ref}`thm-towers-over-a-visited-set` leaves out a set of measure at most $(n-1)\,\mu(A)<\varepsilon$.
The last claim is {prf:ref}`thm-finite-invariant-measures-are-conservative`(2).
:::

For infinite measures the hypothesis that $T$ is conservative cannot be omitted ({prf:ref}`ex-towers-and-conservativity`). But it is not
needed if $T$ is bijective with a measurable inverse. For $W\in\mathcal{A}$ let $O(W)=\bigcup_{k\in\mathbb{Z}}T^k(W)$. We take a finite
measure $\nu$ with the same null sets as $\mu$ ({prf:ref}`prop-strictly-positive-integrable-function`) and wandering sets $W_1,W_2,\dots$
such that $\nu(O(W_i))$ converges to the supremum of the numbers $\nu(O(W'))$ over all wandering sets $W'$. The set
$W=\bigcup_i\big(W_i\setminus\bigcup_{i'<i}O(W_{i'})\big)$ is wandering, and $O(W)=\bigcup_iO(W_i)$. So $\nu(O(W))$ is the supremum. If $W'$
is a wandering set in the complement $C$ of $O(W)$, then $W\cup W'$ is wandering as well, and it follows that $W'$ is a null set. Hence $T$
is conservative for $\mu|_C$ ({prf:ref}`thm-conservative-criteria`(b)), and the theorem for $\mu|_C$ gives a set $B'\subseteq C$ whose tower
covers $C$ up to a set of measure less than $\varepsilon$. The sets $T^k(W)$ with $k\in\mathbb{Z}$ are pairwise disjoint, and so
$B''=\bigcup_{q\in\mathbb{Z}}T^{qn}(W)$ is the first level of a tower of height $n$ that covers all of $O(W)$. Now $B=B'\cup B''$ is a set
as in the theorem.

:::{prf:theorem} Rokhlin lemma
:label: thm-rokhlin-lemma

Let $(X,\mathcal{A})$ be a countably separated measurable space, for example a standard Borel space, let $\mu$ be a finite measure on $X$,
and let $T\colon X\to X$ be bijective with a measurable inverse, preserve $\mu$, and be aperiodic for $\mu$. Then for every integer $n\geq1$
and every $\varepsilon>0$ there is a set $B\in\mathcal{A}$ such that $B,T(B),\dots,T^{n-1}(B)$ are pairwise disjoint and

$$
\mu\Big(X\setminus\bigcup_{i=0}^{n-1}T^i(B)\Big)<\varepsilon .
$$
:::

:::{prf:proof}
Let $B'$ be the set of {prf:ref}`thm-rokhlin-lemma-without-invertibility`, and let $B=T^{-(n-1)}(B')$. For $0\leq i<n$ we have
$T^i(B)=T^{-(n-1-i)}(B')$. So the two sequences of sets are the same up to the order.
:::

For finite measures the towers of all heights characterise the aperiodic maps.

:::{prf:theorem} Towers and aperiodic maps
:label: thm-towers-and-aperiodic-maps

Let $(X,\mathcal{A})$ be a countably separated measurable space, let $\mu$ be a finite measure on $X$, and let $T\colon X\to X$ preserve
$\mu$. Then $T$ is aperiodic for $\mu$ if and only if for every integer $n\geq1$ and every $\varepsilon>0$ there is a Rokhlin tower of
height $n$ for $T$ whose levels cover $X$ up to a set of measure less than $\varepsilon$.
:::

:::{prf:proof}
If $T$ is aperiodic, then the towers exist by {prf:ref}`thm-rokhlin-lemma-without-invertibility`. Conversely suppose that the towers exist.
Let $j\geq1$, and let $x$ be a point with $T^j(x)=x$. We show that $x$ lies in no Rokhlin tower $B,T^{-1}(B),\dots,T^{-j}(B)$ of height
$j+1$. If $x$ were in the level $T^{-i}(B)$, then $y=T^i(x)$ would be a point of $B$ with $T^j(y)=T^i(T^j(x))=y$. So $y$ would lie in
$B\cap T^{-j}(B)$, which is empty. Hence the set $\{x:T^j(x)=x\}$ is contained in the complement of every tower of height $j+1$. By
hypothesis its outer measure is less than $\varepsilon$ for every $\varepsilon>0$, and it is negligible by
{prf:ref}`prop-negligible-sets`(2).
:::

The proof of the converse uses neither that $X$ is countably separated, nor that $\mu$ is finite or invariant. The Rokhlin lemma itself
fails for spaces that are not countably separated ({prf:ref}`ex-rokhlin-towers`(3)).

:::{prf:corollary} Approximation by periodic maps
:label: cor-approximation-by-periodic-maps

Let $(X,\mathcal{A})$ be a countably separated measurable space, let $\mu$ be a finite measure on $X$, and let $T\colon X\to X$ be bijective
with a measurable inverse, preserve $\mu$, and be aperiodic for $\mu$. Then for every integer $n\geq1$ and every $\varepsilon>0$ there is a
bijective map $S\colon X\to X$ with a measurable inverse that preserves $\mu$, satisfies $S^n(x)=x$ for every $x\in X$, and is equal to $T$
outside a set of measure at most $\frac1n\mu(X)+\varepsilon$.
:::

:::{prf:proof}
Let $B$ be the set of {prf:ref}`thm-rokhlin-lemma` for $n$ and $\varepsilon$, let $L_i=T^i(B)$ for $0\leq i<n$, and let
$R=X\setminus\bigcup_iL_i$. We define $S(x)=T(x)$ for $x\in L_i$ with $i<n-1$, $S(x)=T^{-(n-1)}(x)$ for $x\in L_{n-1}$, and $S(x)=x$ for
$x\in R$. The map $S$ takes $L_i$ onto $L_{i+1}$ for $i<n-1$, it takes $L_{n-1}$ onto $L_0$, and it fixes the points of $R$. So $S$ is
bijective, and $S$ and $S^{-1}$ are measurable ({prf:ref}`prop-measurable-in-pieces`(1)). For $x\in L_i$ we have
$S^{n-1-i}(x)=T^{n-1-i}(x)\in L_{n-1}$, then $S^{n-i}(x)=T^{-i}(x)\in L_0$, and hence $S^n(x)=T^i(T^{-i}(x))=x$. On each of the $n+1$ sets
$L_0,\dots,L_{n-1},R$ the map $S$ is equal to a power of $T$ with an integer exponent. These powers preserve $\mu$, and so $S$ preserves
$\mu$: for $E\in\mathcal{A}$ the set $S(E)$ is the disjoint union of the images of the intersections of $E$ with the $n+1$ sets, and so
$\mu(S(E))=\mu(E)$. Finally $S$ and $T$ are equal outside $L_{n-1}\cup R$. Since $n\,\mu(L_{n-1})\leq\mu(X)$, this set has a measure of at
most $\frac1n\mu(X)+\varepsilon$.
:::

The distance $\mu(\{x:S(x)\neq T(x)\})$ between two maps defines the uniform topology on the group of the bijective maps of $X$ with a
measurable inverse that preserve $\mu$, where maps that are equal almost everywhere are identified. So every aperiodic element of this group
is a limit of periodic ones in this topology.

(sec-rl-examples)=
## Examples

:::{prf:example} Towers for maps of the circle, and a space without towers
:label: ex-rokhlin-towers

Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, and let
$\pi\colon\mathbb{R}\to\mathbb{T}$ be the projection.

1. For $\alpha\in\mathbb{T}$ the rotation $R_\alpha(u)=u+\alpha$ is aperiodic for $\lambda$ if and only if $\alpha$ is the class of an
   irrational number. If $q\alpha=0$ with an integer $q\geq1$, then every Rokhlin tower of height greater than $q$ for $R_\alpha$ is empty.
1. Let $b$ be an integer with $|b|\geq2$. The map $E_b(u)=bu$ is aperiodic for $\lambda$, and it is not bijective. For all integers
   $n,m\geq1$ there is a Rokhlin tower of height $n$ for $E_b$ whose levels cover $\mathbb{T}$ up to a set of measure at most
   $(n-1)\,|b|^{-m}$.
1. Let $X=\mathbb{Z}$ with the $\sigma$-algebra $\{\varnothing,X\}$ and $\mu(X)=1$, and let $T(x)=x+1$. The map $T$ is bijective with a
   measurable inverse and preserves $\mu$, and no point is periodic, but the only Rokhlin towers of a height $n\geq2$ are empty.
:::

:::{prf:proof}
(1) We have $R_\alpha^j(u)=u$ if and only if $j\alpha=0$, and this does not depend on $u$. There is $j\geq1$ with $j\alpha=0$ if and only if
$\alpha$ is the class of a rational number ({prf:ref}`prop-circle-torsion`(1)). If $q\alpha=0$ and $B$ is the first level of a tower of
height greater than $q$, then $B=B\cap R_\alpha^{-q}(B)=\varnothing$.

(2) For $j\geq1$ the equation $E_b^j(u)=u$ means $(b^j-1)u=0$. It has only finitely many solutions, because $b^j\neq1$
({prf:ref}`prop-circle-torsion`(2)), and they form a null set. Every point has $|b|$ preimages under $E_b$. The map is ergodic by
{prf:ref}`ex-eigenvalues-on-the-circle`(2), and so almost every orbit visits the set $A=\pi([0,|b|^{-m}))$
({prf:ref}`thm-orbits-of-ergodic-maps`), which has the measure $|b|^{-m}$. The claim follows from {prf:ref}`thm-towers-over-a-visited-set`.

(3) The first level of a tower of height $n\geq2$ is $\varnothing$ or $X$, and $X\cap T^{-1}(X)=X$.
:::

:::{prf:example} An aperiodic map without good towers
:label: ex-towers-and-conservativity

Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, and let
$\pi\colon\mathbb{R}\to\mathbb{T}$ be the projection. Let $d(u)=1$ for $u\in\pi([0,\frac12))$ and $d(u)=2$ for $u\in\pi([\frac12,1))$, and
let $T(u,k)=(2u,k+d(u))$ on $\mathbb{T}\times\mathbb{Z}$, with the product of $\lambda$ and counting measure. This measure is
$\sigma$-finite, and $T$ preserves it and is aperiodic. But for every Rokhlin tower of height $2$ for $T$ the points outside the tower form
a set of infinite measure. In particular $T$ is not conservative.
:::

:::{prf:proof}
Let $E(u)=2u$. By a dyadic arc of order $n\in\mathbb{N}$ we mean a set $I=\pi([i2^{-n},(i+1)2^{-n}))$ with $0\leq i<2^n$. The map $E^n$
takes $I$ bijectively onto $\mathbb{T}$, and $\lambda(I\cap E^{-n}(D))=2^{-n}\lambda(D)$ for every Borel set $D$, because $E^n(\pi(x))$ is
the class of $2^nx-i$ and the measure of an arc is its length ({prf:ref}`ex-measure-preserving-maps`). For a Borel set
$D\subseteq\mathbb{T}$ and $l\in\mathbb{Z}$ the set $T^{-1}(D\times\{l\})$ consists of the points $(u,l-1)$ with
$u\in\pi([0,\frac12))\cap E^{-1}(D)$ and of the points $(u,l-2)$ with $u\in\pi([\frac12,1))\cap E^{-1}(D)$, and so its measure is
$\lambda(D)$. Hence $T$ preserves the measure. It is aperiodic, because it increases the second coordinate.

Let $B,T^{-1}(B)$ be a Rokhlin tower, let $R$ be the complement of $B\cup T^{-1}(B)$, and suppose that $R$ has finite measure. Let
$r_l=\lambda(\{u:(u,l)\in R\})$ for $l\in\mathbb{Z}$ and $\varrho_k=\sum_{l\geq k}r_l$ for $k\in\mathbb{Z}$. Then $\varrho_k\to0$ for
$k\to\infty$. Let $f$ be the function that is $1$ on $B$, $-1$ on $T^{-1}(B)$, and $0$ on $R$. If neither $z$ nor $T(z)$ is in $R$, then
$f(T(z))=-f(z)$, since $T$ takes $T^{-1}(B)$ into $B$ and no point of $B$ into $B$.

Let $k\in\mathbb{Z}$, and let $M$ be the set of the points $u\in\mathbb{T}$ with $T^n(u,k)\in R$ for some $n\in\mathbb{N}$. We show that
$\lambda(M)\leq\varrho_k$. On a dyadic arc $I$ of order $n$ the functions $u\mapsto d(E^i(u))$ with $i<n$ are constant. So there is an
integer $s_I\geq n$ with $T^n(u,k)=(E^n(u),k+s_I)$ for $u\in I$, and the points $u\in I$ with $T^n(u,k)\in R$ form a set of the measure
$\lambda(I)\,r_{k+s_I}$. For a given $l\geq k$ the arcs $I$ of all orders with $k+s_I=l$ are pairwise disjoint, because the second
coordinate takes the value $l$ at most once along an orbit. So the points $u$ for which the orbit of $(u,k)$ meets $R$ in a point $(v,l)$
form a set of a measure of at most $r_l$, and the claim follows by summation over $l$.

For $u\notin M$ and $n\in\mathbb{N}$ we have $f(u,k)=(-1)^nf(T^n(u,k))$. Let $\varphi(l)=\int f(u,l)\,d\lambda(u)$. The integral of
$f(T^n(u,k))$ over a dyadic arc $I$ of order $n$ is $2^{-n}\varphi(k+s_I)$. Hence for every $n\in\mathbb{N}$

$$
\sum_I\Big|\int_If(u,k)\,d\lambda(u)-(-1)^n2^{-n}\varphi(k+s_I)\Big|\leq2\varrho_k ,
$$

where the sum is over the $2^n$ dyadic arcs of order $n$. For $n=1$ this gives
$|\varphi(k)+\frac12\varphi(k+1)+\frac12\varphi(k+2)|\leq2\varrho_k$. If we insert the same estimate for $k+1$ in the place of $k$, we
obtain $|\varphi(k)+\frac14\varphi(k+2)-\frac14\varphi(k+3)|\leq3\varrho_k$. So the supremum $m_k$ of the numbers $|\varphi(l)|$ with
$l\geq k$, which is at most $1$, satisfies $m_k\leq\frac12m_k+3\varrho_k$, that is, $m_k\leq6\varrho_k$.

It follows that $\sum_I|\int_If(u,k)\,d\lambda(u)|\leq m_k+2\varrho_k\leq8\varrho_k$ for every $n$. So
$|\int f(u,k)g(u)\,d\lambda(u)|\leq8\varrho_k$ for every function $g$ with values in $[-1,1]$ that is constant on the dyadic arcs of some
order. The function $u\mapsto f(u,k)$ is the difference of the indicator functions of two disjoint Borel sets, and the dyadic arcs together
with $\varnothing$ form a semiring that generates the Borel sets of $\mathbb{T}$. By {prf:ref}`thm-approximation-by-generators` there are
such functions $g$ for which $\int|f(u,k)-g(u)|\,d\lambda(u)$ is as small as one likes. Therefore
$1-r_k=\int f(u,k)^2\,d\lambda(u)\leq8\varrho_k$, and hence $1\leq9\varrho_k$. This holds for every $k$, which is a contradiction.

The last claim follows from {prf:ref}`thm-rokhlin-lemma-without-invertibility`.
:::

% history

Halmos proved in 1944 that for every invertible measure-preserving transformation $T$ of the unit interval whose periodic points form a null
set, and for every $n\geq1$, there is a measure-preserving transformation which has the period $n$ almost everywhere and is equal to $T$
outside a set of measure at most $\frac4n$ (Lemma 2, p. 788 of {cite}`Halmos1944`). The proof starts with a set $b$ of a measure at least
$\frac1{2n-1}$ for which $b,T(b),\dots,T^{n-1}(b)$ are disjoint; such sets are taken from an earlier paper of the same year ((1), p. 787 of
{cite}`Halmos1944`).

The lemma is stated without a proof in a note of Rokhlin of 1948, whose subject is that in the sense of category most automorphisms of the
unit interval are not mixing. For an automorphism $T$ that is nowhere periodic, for $n\geq1$, and for $\varepsilon>0$ it gives a measurable
set that does not meet its images under $T,T^2,\dots,T^{n-1}$ and has a measure greater than $\frac1n-\varepsilon$. As a simple consequence
the note states that the distance of $T$ from the set of the automorphisms of period $n$ is equal to $\frac1n$, where the distance of two
maps is the measure of the set on which they differ, and that this sharpens the bound $\frac4n$ of Halmos (pp. 350–351 of
{cite}`Rokhlin1948`). Avila and Candela write that the lemma was stated explicitly there for the first time (p. 1529 of
{cite}`AvilaCandela2016`). Weiss's article on the work of Rokhlin formulates it for aperiodic invertible maps of the unit interval that
preserve Lebesgue measure, deduces the approximation by maps of the period $n$ outside a set of measure less than $\frac1n+\varepsilon$, and
says that the note contains no proof of the lemma (pp. 620–621 of {cite}`Weiss1989Rokhlin`). Halmos's lectures credit the approximation in
this form to the note as well (p. 75 of {cite}`Halmos1956`).

Halmos's lectures of 1956 contain the lemma in the form of disjoint images, for invertible transformations of the unit interval for which
almost no point is periodic, with a proof whose idea is credited to Ornstein (Lemma 2, pp. 71–72 of {cite}`Halmos1956`), and deduce the
approximation by transformations for which every point has the period $n$ (p. 75 of {cite}`Halmos1956`). For ergodic transformations of a
nonatomic probability space there is a short proof with the tower over a set of small measure, which is called Kakutani's skyscraper (p. 45
of {cite}`LehrerWeiss1982`). Weiss gives this proof as well, and reduces the case of aperiodic transformations to it by means of maximal
sets $A$ that do not meet $T(A),\dots,T^{N-1}(A)$ (pp. 620–621 of {cite}`Weiss1989Rokhlin`). Because of these towers the name of Kakutani is
also associated with the lemma (p. 1529, note 1 of {cite}`AvilaCandela2016`). His paper of 1943 on induced transformations does not state it
{cite:p}`Kakutani1943`.

Eisner, Farkas, Haase, and Nagel call the theorem the Kakutani–Rokhlin lemma. They prove it for ergodic maps that preserve a probability
measure and need not be invertible, with preimages, and with the bound $n\,\mu(A)$ in the place of $(n-1)\,\mu(A)$ (Theorem 6.24, pp.
108–110 of {cite}`EisnerFarkasHaaseNagel2015`). The construction in {prf:ref}`thm-towers-over-a-visited-set` is similar. They base their
proof on a paper of Rosenthal of 1988 (p. 108 of {cite}`EisnerFarkasHaaseNagel2015`), which we have not seen. A proof for aperiodic maps
that need not be invertible was given by Heinemann and Schmitt, for surjective maps of a separable metric space that preserve a Borel
probability measure (Theorem 2.5 and Corollary 2.6 of {cite}`HeinemannSchmitt2000`). We cite the preprint of 2000; the paper appeared in
2001 in the journal Dynamic Systems and Applications, in a version that we have not seen. Avila and Candela remark that this seems to be the
first publication with a full proof for such maps, and that the result was folklore before (p. 1530 of {cite}`AvilaCandela2016`). They
extend it to free actions of $\mathbb{N}^d$ by commuting maps that preserve the measure of an atomless standard probability space (Theorem
1.2, p. 1531 of {cite}`AvilaCandela2016`). Hochman's lecture notes deduce the lemma for invertible aperiodic maps of a standard Borel space
from the existence of sets of small measure whose images cover the space (Theorem 8.1.1 and Proposition 8.1.4, pp. 91–93 of
{cite}`Hochman2013`). The proofs described in this paragraph and in the one before it are for probability measures.

Weiss's article of 1984 on measurable dynamics treats bijective Borel maps of standard Borel spaces without periodic points and does not fix
a measure. It constructs a set as in {prf:ref}`thm-separated-sets-that-meet-every-orbit` in a similar way (Lemma 2, pp. 416–417 of
{cite}`Weiss1984`). It also proves that for every prime number $p$ there is a tower of height $p$ that covers a given Borel set $A$ up to a
set in the $\sigma$-ideal which the wandering sets generate, provided that the complement of $A$ has positive measure for every nonzero
atomless measure for which the map and its inverse are quasi-ergodic (Theorem 1, p. 416 of {cite}`Weiss1984`).

There are many extensions. Ornstein and Weiss announced in 1980 a form for free nonsingular actions of countable amenable groups on a
nonatomic Lebesgue space of finite measure, where finite sets that tile the group take the place of $\{0,1,\dots,n-1\}$ (Theorem 2, p. 161
of {cite}`OrnsteinWeiss1980`). The survey of Danilenko and Silva states the lemma for aperiodic, invertible, and nonsingular transformations
of a standard probability space (Lemma 2.8, p. 237 of {cite}`DanilenkoSilva2023`). Lehrer and Weiss proved in 1982 a form without
$\varepsilon$, for an ergodic, nonsingular, and invertible transformation $T$ of a nonatomic measure space $X$, whose measure may be
infinite: if $A$ is a measurable set such that the sets $T^{-kn}(X\setminus A)$ with $k\geq0$ cover $X$ up to a null set, then there is a
tower of height $n$ whose levels cover $A$ up to a null set (Theorem 1, p. 46 of {cite}`LehrerWeiss1982`). If $T^n$ is ergodic, this holds
for every $A$ whose complement is not a null set.

% formalisation-note

The formalisation links on this page point to the file `TauCeti/Dynamics/Ergodic/Rokhlin.lean` (by the Tau Ceti contributors), which treats
bijective maps with a measurable inverse. It calls a set $A$ for which almost every point lies in $\bigcup_{k\in\mathbb{Z}}T^k(A)$ a
complete section. For a finite invariant measure almost every orbit then visits $A$, in both directions of time. The towers of this file
consist of the images of their first set. Neither towers nor aperiodic maps have a name there: the conditions of
{prf:ref}`def-rokhlin-tower` are written out in the statements. The covering of {prf:ref}`lem-covers-by-separated-sets` is a private lemma
of the file, for bijective maps, and has no link for this reason. {prf:ref}`thm-towers-over-a-visited-set` and
{prf:ref}`thm-rokhlin-lemma-without-invertibility`, for maps that need not be bijective, have no links here, and neither have
{prf:ref}`prop-aperiodic-maps`, {prf:ref}`thm-towers-and-aperiodic-maps`, {prf:ref}`cor-approximation-by-periodic-maps`, and
{prf:ref}`ex-towers-and-conservativity`.
