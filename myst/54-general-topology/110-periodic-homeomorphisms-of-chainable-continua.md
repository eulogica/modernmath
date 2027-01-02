(sec-periodic-homeomorphisms-of-chainable-continua)=
# Periodic homeomorphisms of chainable continua

For every $n\ge2$ the pseudo-arc has a homeomorphism of period $n$ for which exactly one point is fixed and all other orbits have $n$ points. The arc is much more rigid, because its only homeomorphisms of finite order are the identity and the homeomorphisms of period two that exchange the end points. The constructions write the pseudo-arc as the limit of an inverse sequence of arcs, or of cones over finite sets, whose bonding maps commute with a symmetry. The same method gives a homeomorphism of the pseudo-arc for which all points except one converge to an attracting fixed point.

This page contains

1. crooked maps of the interval that commute with the reflection, and involutions of the pseudo-arc with exactly one fixed point, which can be prescribed ({prf:ref}`thm-pseudo-arc-involution`);
2. crooked maps of the interval that commute with a translation, and homeomorphisms of the pseudo-arc with an attracting and a repelling fixed point in different composants ({prf:ref}`thm-pseudo-arc-north-south`);
3. the theorem that a sequence of chains that is symmetric under the reversal of the chains defines an involution ({prf:ref}`thm-involution-from-reflected-chains`), with two examples that show what can go wrong ({prf:ref}`ex-incoherent-choice-of-links` and {prf:ref}`ex-incomplete-ambient-space`), and symmetric crooked refinements of chains of rectangles ({prf:ref}`prop-rectangular-refinement`);
4. actions of finite solvable groups and of their inverse limits on the pseudo-arc with exactly one fixed point for all elements except the identity ({prf:ref}`thm-profinite-semifree-actions` and {prf:ref}`cor-pseudo-arc-every-period`), periodic homeomorphisms of unions of two continua ({prf:ref}`ex-arc-attached-to-a-pseudo-arc` and {prf:ref}`ex-two-pseudo-arcs-with-a-common-point`), and a chainable continuum for which infinitely many points are fixed by every homeomorphism ({prf:ref}`ex-arcs-and-pseudo-arcs-converging-to-a-point`);
5. the finite sets that are mapped onto themselves by a pointwise periodic homeomorphism of the pseudo-arc and that belong to a given invariant continuum of finite sets ({prf:ref}`thm-fixed-configurations` and {prf:ref}`prop-closed-families-of-finite-sets`).

Continua are compact connected metrizable spaces ({prf:ref}`def-continuum`), and subcontinua are subspaces that are continua. We write $I=[0,1]$, $P$ for a pseudo-arc ({prf:ref}`def-pseudo-arc`), and $\mathrm{Homeo}(X)$ for the group of homeomorphisms of a compact metrizable space $X$ with the topology of {prf:ref}`def-homeomorphism-group`. All pseudo-arcs are homeomorphic ({prf:ref}`thm-pseudo-arc-unique`). The letter $d$ stands for a metric that defines the topology of the space in question. The limit of an inverse sequence $(X_n,\varphi_n)_{n\in\mathbb{N}}$ with the bonding maps $\varphi_n\colon X_{n+1}\to X_n$ and the maps $\varphi_{n,m}\colon X_m\to X_n$ are as in {prf:ref}`def-inverse-limit-sequence`, and $\pi_n$ is the projection of the limit to $X_n$.

(sec-involutions-of-the-pseudo-arc)=
## Involutions of the pseudo-arc

:::{prf:definition} Periodic homeomorphisms and involutions
:label: def-periodic-homeomorphism

Let $X$ be a topological space and $h\colon X\to X$ a homeomorphism. We write $h^n$ for its iterates, with $h^0=\mathrm{id}_X$, and $\mathrm{Fix}(h)=\{x\in X:h(x)=x\}$. The homeomorphism $h$ is *periodic* if $h^n=\mathrm{id}_X$ for some $n\ge1$, and the least such $n$ is the *period* of $h$. It is *pointwise periodic* if for every $x\in X$ there is $n\ge1$ with $h^n(x)=x$. An *involution* of $X$ is a homeomorphism $h$ with $h^2=\mathrm{id}_X$.
:::

So the involutions are the identity and the homeomorphisms of period two. We construct them from walks on the integers.

:::{prf:definition} Crooked walks and standard walks
:label: def-standard-walks

A *walk* of length $\ell\in\mathbb{N}$ is a map $c\colon\{0,\dots,\ell\}\to\mathbb{Z}$ with $|c(j+1)-c(j)|=1$ for $0\le j<\ell$. Its *reverse* is the walk $\bar c$ with $\bar c(j)=c(\ell-j)$. If $c$ and $c'$ are walks of lengths $\ell$ and $\ell'$ with $c(\ell)=c'(0)$, then $c*c'$ is the walk of length $\ell+\ell'$ that is equal to $c(j)$ at $j\le\ell$ and to $c'(j-\ell)$ at $j\ge\ell$. For $k\in\mathbb{Z}$ the walk $c+k$ has the values $c(j)+k$.

A walk $c$ is *crooked* if for all $a<b$ in its domain with $|c(a)-c(b)|\ge2$ there are $k$ and $l$ with

$$
a<k\le l<b,\qquad|c(k)-c(b)|=1,\qquad|c(l)-c(a)|=1.
$$

The *standard walks* $c_m$, for $m\in\mathbb{N}$, have the lengths $\ell_m$ and are defined as follows. The walk $c_0$ has length $0$ and the value $0$, the walk $c_1$ has length $1$ and the values $0,1$, and

$$
c_m=c_{m-1}*(\bar c_{m-2}+1)*(c_{m-1}+1)\qquad\text{for }m\ge2.
$$
:::

The walk $c_m$ goes from $0$ to $m$: the first part ends at $m-1$, the second part goes from $m-1$ to $1$, and the third part goes from $1$ to $m$. For example $c_2$ has the values $0,1,2$, and $c_3$ has the values $0,1,2,1,2,3$. The lengths satisfy $\ell_m=2\ell_{m-1}+\ell_{m-2}$. If we add $1$ to all values, we obtain the walks in the proof of {prf:ref}`lem-crooked-walks`. Here we need more exact statements about them.

:::{prf:lemma} Standard walks
:label: lem-standard-walks

Let $m\in\mathbb{N}$.

1. We have $c_m(0)=0$, $c_m(\ell_m)=m$, and $0<c_m(j)<m$ for $0<j<\ell_m$.
2. We have $c_m(\ell_m-j)=m-c_m(j)$ for $0\le j\le\ell_m$.
3. The walk $c_m$ is crooked. If a walk $c$ is crooked, then the reverse of $c$, the walks $c+k$ with $k\in\mathbb{Z}$, and the walk $-c$ are crooked.
:::

:::{prf:proof}
We use induction on $m$. The assertions about $c_0$ and $c_1$ are clear. Let $m\ge2$, and let $e=\ell_{m-1}$ and $e'=\ell_{m-1}+\ell_{m-2}$ be the positions at which the three parts of $c_m$ meet, so that $c_m(e)=m-1$, $c_m(e')=1$, and $1\le e\le e'<\ell_m$.

(1) By the inductive hypothesis the values on the first part belong to $\{0,\dots,m-1\}$ and are $0$ only at the position $0$. The values on the second part belong to $\{1,\dots,m-1\}$. The values on the third part belong to $\{1,\dots,m\}$ and are $m$ only at the position $\ell_m$.

(2) For $j\le e$ we have $c_m(\ell_m-j)=1+c_{m-1}(\ell_{m-1}-j)=1+(m-1)-c_{m-1}(j)=m-c_m(j)$. This also gives the assertion for $j\ge e'$. For $j=e+i$ with $0\le i\le\ell_{m-2}$ we have $\ell_m-j=e+(\ell_{m-2}-i)$, hence $c_m(\ell_m-j)=1+c_{m-2}(i)$ and $c_m(j)=1+c_{m-2}(\ell_{m-2}-i)=1+(m-2)-c_{m-2}(i)$. The sum of these two numbers is $m$.

(3) The assertions about $c+k$ and $-c$ are clear. For the reverse of $c$ the two positions $k$ and $l$ exchange their roles. Now let $a<b$ be positions of $c_m$ with $|c_m(a)-c_m(b)|\ge2$. Among all pairs $a'<b'$ of positions in $\{a,\dots,b\}$ with $c_m(a')=c_m(a)$ and $c_m(b')=c_m(b)$ we take one for which $b'-a'$ is least. It is enough to find $k$ and $l$ for $a'$ and $b'$. Let $u=c_m(a')$ and $v=c_m(b')$. At the positions strictly between $a'$ and $b'$ all values of $c_m$ lie strictly between $u$ and $v$. They are not equal to $u$ or $v$, because $b'-a'$ is least. If one of them were not between $u$ and $v$, then $u$ or $v$ would be the value at another position strictly between $a'$ and $b'$, because the walk changes by $1$ in each step.

If neither $e$ nor $e'$ lies strictly between $a'$ and $b'$, then $a'$ and $b'$ belong to the same part of $c_m$, which is crooked by the inductive hypothesis and the remarks above. Suppose that $a'<e<b'$. Then $m-1$ lies strictly between $u$ and $v$, so one of $u$ and $v$ is $m$. By (1) this means $b'=\ell_m$ and $v=m$. Hence $a'<e'<b'$ too, so that $1$ lies strictly between $u$ and $m$, and $u=0$. So $k=e$ and $l=e'$ have the required properties. Suppose that $a'<e'<b'$. Then $1$ lies strictly between $u$ and $v$, so one of them is $0$, and $a'=0$ by (1). Hence $a'<e<b'$, and we are in the previous case.
:::

:::{prf:lemma} From integers to real numbers
:label: lem-interpolated-walks

Let $J=[0,\ell]$ for some integer $\ell\ge1$, or let $J=\mathbb{R}$. Let $v\colon J\to\mathbb{R}$ be a $1$-Lipschitz function such that for all integers $a<b$ in $J$ with $|v(a)-v(b)|>1$ there are integers $k$ and $l$ with $a\le k\le l\le b$, $|v(k)-v(b)|\le1$, and $|v(l)-v(a)|\le1$. Then for all $s\le t$ in $J$ there are $x$ and $y$ with

$$
s\le x\le y\le t,\qquad|v(x)-v(t)|\le2,\qquad|v(y)-v(s)|\le2.
$$
:::

:::{prf:proof}
If $[s,t]$ contains no integer, then $t-s<1$, and we take $x=y=s$. Otherwise let $a$ be the least and $b$ the greatest integer in $[s,t]$. Then $|v(a)-v(s)|\le1$ and $|v(b)-v(t)|\le1$. If $|v(a)-v(b)|\le1$, we take $x=y=a$. Otherwise $a<b$, and we take $x=k$ and $y=l$.
:::

:::{prf:lemma} Crooked maps that commute with the reflection
:label: lem-reflection-symmetric-crooked-maps

For every $\varepsilon>0$ there is an $\varepsilon$-crooked continuous surjective map $\varphi\colon I\to I$ with $\varphi(1-t)=1-\varphi(t)$ for all $t\in I$, $\varphi(0)=0$, $\varphi(1)=1$, and $\varphi((0,1))\subseteq(0,1)$.
:::

:::{prf:proof}
Let $m\ge1$ be an integer with $\frac2m\le\varepsilon$. Let $v\colon[0,\ell_m]\to\mathbb{R}$ be the function that is equal to $c_m$ at the integers and affine between consecutive integers, and let $\varphi(t)=\frac1mv(\ell_mt)$. The function $v$ is $1$-Lipschitz, and by {prf:ref}`lem-standard-walks`(3) it satisfies the hypothesis of {prf:ref}`lem-interpolated-walks`. So $\varphi$ is $\frac2m$-crooked. The other properties follow from {prf:ref}`lem-standard-walks`(1) and (2).
:::

:::{prf:lemma} Homeomorphisms of the limit
:label: lem-equivariant-inverse-limits

Let $T\colon I\to I$ be a homeomorphism. Suppose that for every $\varepsilon>0$ there is an $\varepsilon$-crooked continuous surjective map $\varphi\colon I\to I$ with $\varphi\circ T=T\circ\varphi$, $\varphi(0)=0$, $\varphi(1)=1$, and $\varphi((0,1))\subseteq(0,1)$. Then there is an inverse sequence $(I,\varphi_n)_{n\in\mathbb{N}}$ of such maps, for suitable $\varepsilon$, whose limit $Q$ is a pseudo-arc, and the following holds.

1. The points $\mathbf{0}=(0,0,\dots)$ and $\mathbf{1}=(1,1,\dots)$ belong to different composants of $Q$. All coordinates of the other points of $Q$ belong to $(0,1)$.
2. The map $\widehat T\colon Q\to Q$ with $\widehat T((x_n)_{n\in\mathbb{N}})=(T(x_n))_{n\in\mathbb{N}}$ is a homeomorphism.
:::

:::{prf:proof}
We choose the maps $\varphi_n$ one after the other. If $\varphi_k$ is given for $k<n$, then by uniform continuity ({prf:ref}`thm-heine-cantor`) there is $\varepsilon_n>0$ such that $|s-t|\le\varepsilon_n$ implies $|\varphi_{k,n}(s)-\varphi_{k,n}(t)|\le2^{-n}$ for all $k\le n$. Let $\varphi_n$ be a map as in the hypothesis that is $\varepsilon_n$-crooked. By {prf:ref}`prop-crooked-maps`(2) the map $\varphi_{k,n+1}=\varphi_{k,n}\circ\varphi_n$ is $2^{-n}$-crooked for all $k\le n$. So the limit $Q$ is hereditarily indecomposable by {prf:ref}`thm-crooked-inverse-limit`. It is a nondegenerate chainable continuum by {prf:ref}`thm-chainable-inverse-limit`(1), so it is a pseudo-arc.

(1) By {prf:ref}`thm-chainable-inverse-limit`(2), for $F=\{0,1\}$, the points $\mathbf{0}$ and $\mathbf{1}$ are opposite end points of $Q$, so they belong to different composants by {prf:ref}`thm-hereditarily-indecomposable-end-points`(2). Let $x\in Q$ have a coordinate $x_n=i$ with $i\in\{0,1\}$. Then $x_k=\varphi_{k,n}(i)=i$ for $k\le n$. For $m\ge n$ the map $\varphi_{n,m}$ maps $(0,1)$ into $(0,1)$ and fixes $0$ and $1$, so $\varphi_{n,m}(x_m)=i$ implies $x_m=i$. Hence $x\in\{\mathbf{0},\mathbf{1}\}$.

(2) The map $\widehat T$ is well defined, because $\varphi_n(T(x_{n+1}))=T(\varphi_n(x_{n+1}))=T(x_n)$. It is continuous, because its coordinates are. The homeomorphism $T^{-1}$ commutes with all $\varphi_n$ too, and the map that it defines is the inverse of $\widehat T$.
:::

:::{prf:theorem} Involutions with one fixed point
:label: thm-pseudo-arc-involution

Let $P$ be a pseudo-arc.

1. For every $p\in P$ there is a homeomorphism of $P$ of period two whose only fixed point is $p$.
2. If $p,q\in P$ belong to different composants of $P$, there is a homeomorphism $h$ of $P$ of period two with $h(p)=q$ and $h(q)=p$ that has exactly one fixed point.
3. There are uncountably many homeomorphisms of $P$ of period two with exactly one fixed point.
:::

:::{prf:proof}
Let $T(t)=1-t$ for $t\in I$. By {prf:ref}`lem-reflection-symmetric-crooked-maps` the hypothesis of {prf:ref}`lem-equivariant-inverse-limits` holds for $T$. Let $(I,\varphi_n)_{n\in\mathbb{N}}$ and $Q$ be as in the latter lemma. The homeomorphism $\widehat T$ of $Q$ satisfies $\widehat T{}^2=\mathrm{id}_Q$ and exchanges $\mathbf{0}$ and $\mathbf{1}$, so it has period two. A point $x\in Q$ is a fixed point of $\widehat T$ if and only if $x_n=\frac12$ for all $n$. As $\varphi_n(\frac12)=1-\varphi_n(\frac12)$, we have $\varphi_n(\frac12)=\frac12$, so the point $r=(\frac12,\frac12,\dots)$ belongs to $Q$. It is the only fixed point of $\widehat T$.

By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous` there is a homeomorphism $g\colon Q\to P$ with $g(r)=p$, and if $p$ and $q$ belong to different composants of $P$, there is one with $g(\mathbf{0})=p$ and $g(\mathbf{1})=q$. The homeomorphism $g\circ\widehat T\circ g^{-1}$ has the properties required in (1) in the first case and those required in (2) in the second case. The homeomorphisms of (1) for different points $p$ are different, and $P$ is uncountable by {prf:ref}`thm-composants`(2). This proves (3).
:::

(sec-north-south-homeomorphisms)=
## Homeomorphisms with an attracting and a repelling fixed point

:::{prf:definition} North-south homeomorphism
:label: def-north-south-homeomorphism

Let $X$ be a compact metrizable space, and let $a$ and $b$ be two different points of $X$. A homeomorphism $z$ of $X$ is a *north-south homeomorphism* with the *attracting pole* $a$ and the *repelling pole* $b$ if $z(a)=a$, $z(b)=b$, and, as $n\to\infty$, the maps $z^n$ converge to $a$ uniformly on every compact subset of $X\setminus\{b\}$, and the maps $z^{-n}$ converge to $b$ uniformly on every compact subset of $X\setminus\{a\}$.
:::

In other words, for all open sets $U$ and $V$ with $a\in U$ and $b\in V$ there is $N\in\mathbb{N}$ such that $z^n(X\setminus V)\subseteq U$ and $z^{-n}(X\setminus U)\subseteq V$ for all $n\ge N$. It is enough that the convergence holds at every point.

:::{prf:lemma} Pointwise convergence to the poles
:label: lem-north-south-pointwise

Let $X$ be a compact metrizable space, $a$ and $b$ two different points of $X$, and $z$ a homeomorphism of $X$ such that, as $n\to\infty$, $z^n(x)$ converges to $a$ for every $x\in X\setminus\{b\}$ and $z^{-n}(x)$ converges to $b$ for every $x\in X\setminus\{a\}$. Then $z$ is a north-south homeomorphism with the attracting pole $a$ and the repelling pole $b$.
:::

:::{prf:proof}
As $z^n(a)$ converges to $a$, and $z^{n+1}(a)=z(z^n(a))$, we have $z(a)=a$, and $z(b)=b$ in the same way. Let $U$ and $V$ be open sets with $a\in U$ and $b\in V$. The condition on $U$ and $V$ becomes stronger if they become smaller, so we may assume that $b\notin\overline U$.

We show that there is an open set $W$ with $a\in W$ and $z^n(W)\subseteq U$ for all $n\in\mathbb{N}$. Suppose not. Then there are points $x_i$ that converge to $a$ and numbers $n_i\in\mathbb{N}$ with $z^{n_i}(x_i)\notin U$. We take $n_i$ least. For every $j$ the points $z^j(x_i)$ converge to $z^j(a)=a$, so $n_i\to\infty$. The points $y_i=z^{n_i}(x_i)$ belong to the compact set $X\setminus U$, and we may assume that they converge to a point $y\notin U$ ({prf:ref}`thm-compact-metric-spaces`). Let $j\ge1$. For all large $i$ we have $n_i\ge j$ and $z^{-j}(y_i)=z^{n_i-j}(x_i)\in U$, because $n_i$ is least. Hence $z^{-j}(y)\in\overline U$ for all $j\ge1$. But $y\ne a$, so $z^{-j}(y)$ converges to $b\notin\overline U$, a contradiction.

For every $x\in X\setminus V$ there is $n_x\in\mathbb{N}$ with $z^{n_x}(x)\in W$. So $x$ has an open neighbourhood $O_x$ with $z^{n_x}(O_x)\subseteq W$, and then $z^n(O_x)\subseteq U$ for all $n\ge n_x$. Finitely many of the sets $O_x$ cover the compact set $X\setminus V$, so there is $N$ with $z^n(X\setminus V)\subseteq U$ for all $n\ge N$. The other inclusion follows in the same way for $z^{-1}$, with $a$ and $b$ exchanged.
:::

To obtain such a homeomorphism from {prf:ref}`lem-equivariant-inverse-limits`, we identify $(0,1)$ with the real line and use the translation by $1$ in place of the reflection. The crooked maps then come from a walk on all integers that goes up and down by a large number and gains only $1$ in every round.

:::{prf:lemma} Crooked maps that commute with a translation
:label: lem-translation-symmetric-crooked-maps

Let $\chi\colon\mathbb{R}\to(0,1)$ be the increasing homeomorphism $\chi(x)=\frac12+\frac x{2(1+|x|)}$, and let $T\colon I\to I$ be the homeomorphism with $T(0)=0$, $T(1)=1$, and $T(\chi(x))=\chi(x+1)$ for $x\in\mathbb{R}$. For every $\varepsilon>0$ there is an $\varepsilon$-crooked continuous surjective map $f\colon I\to I$ with $f\circ T=T\circ f$, $f(0)=0$, $f(1)=1$, and $f((0,1))\subseteq(0,1)$.
:::

:::{prf:proof}
*A walk on the integers.* Let $R\ge1$ be an integer and $M=R+1$. Let $n=\ell_{2M}+\ell_{2M-1}$, and let $w\colon\mathbb{Z}\to\mathbb{Z}$ be the map with

$$
\begin{aligned}
w(i)&=c_{2M}(i)-M&&\text{for }0\le i\le\ell_{2M},\\
w(\ell_{2M}+i)&=\bar c_{2M-1}(i)+1-M&&\text{for }0\le i\le\ell_{2M-1},
\end{aligned}
$$

and $w(i+n)=w(i)+1$ for all $i\in\mathbb{Z}$. This is consistent, because both formulas give $w(\ell_{2M})=M$, and because $w(n)=1-M=w(0)+1$. Neighbouring values of $w$ differ by $1$. For $k\in\mathbb{Z}$ let $e_k=kn$ and $e_k'=kn+\ell_{2M}$. So $w$ goes from $w(e_k)=k-M$ to $w(e'_k)=k+M$ between $e_k$ and $e'_k$, and from $k+M$ to $k+1-M$ between $e'_k$ and $e_{k+1}$. We call the sets $\{e_k,\dots,e'_k\}$ and $\{e'_k,\dots,e_{k+1}\}$ blocks. By {prf:ref}`lem-standard-walks`(1) we have $w(i)\le k+M$ for $e_k\le i\le e_{k+1}$ and $w(i)\ge k-M$ for $e'_{k-1}\le i\le e'_k$.

*Claim.* Let $a'<b'$ be integers with $w(a'),w(b')\in[-R,R]$ such that $w(i)$ lies strictly between $w(a')$ and $w(b')$ for all $i$ with $a'<i<b'$. Then $a'$ and $b'$ belong to the same block. Otherwise some $e_k$ or some $e'_k$ lies strictly between $a'$ and $b'$. Suppose first that $a'<e'_k<b'$. Then $w(e'_k)=k+M$ is less than the greater one of $w(a')$ and $w(b')$. So $k+M<R$, and the position of this greater value does not belong to $[e_k,e_{k+1}]$. Hence $e_k$ or $e_{k+1}$ lies strictly between $a'$ and $b'$. So the value of $w$ there is greater than $-R$, but it is at most $k+1-M<R+1-2M=-R-1$. This is a contradiction. Suppose now that $a'<e_k<b'$. Then $w(e_k)=k-M$ is greater than the smaller one of $w(a')$ and $w(b')$. So $k-M>-R$, that is, $k\ge2$, and the position of this smaller value does not belong to $[e'_{k-1},e'_k]$. Hence $e'_{k-1}$ or $e'_k$ lies strictly between $a'$ and $b'$. So the value of $w$ there is less than $R$, but it is at least $k-1+M\ge M+1>R$. This is a contradiction.

*Truncation.* Let $r(x)=\max\{-R,\min\{R,x\}\}$ for $x\in\mathbb{R}$. Let $u\colon\mathbb{R}\to\mathbb{R}$ be the function that is equal to $w$ at the integers and affine between consecutive integers, and let $v=r\circ u$. The functions $u$, $r$, and $v$ are $1$-Lipschitz. We show that $v$ satisfies the hypothesis of {prf:ref}`lem-interpolated-walks`. Let $a<b$ be integers with $|v(a)-v(b)|>1$. Suppose that $v(a)<v(b)$. Then $v(a)<R$ and $v(b)>-R$, hence $w(a)\le v(a)$ and $v(b)\le w(b)$. So $w$ takes the value $v(b)$ on $\{a,\dots,b\}$. Let $b'$ be the least position in this set with $w(b')=v(b)$, and $a'$ the greatest position in $\{a,\dots,b'\}$ with $w(a')=v(a)$. Then $a'<b'$, and $w$ lies strictly between $v(a)$ and $v(b)$ at all positions strictly between $a'$ and $b'$. If $v(a)>v(b)$, we find such $a'$ and $b'$ in the same way. By the claim $a'$ and $b'$ belong to one block. By {prf:ref}`lem-standard-walks`(3) the restriction of $w$ to a block is crooked, and $|v(a)-v(b)|\ge2$, because these numbers are integers. So there are $k$ and $l$ with $a'<k\le l<b'$, $|w(k)-v(b)|=1$, and $|w(l)-v(a)|=1$. As $r$ is $1$-Lipschitz and fixes $v(a)$ and $v(b)$, we have $|v(k)-v(b)|\le1$ and $|v(l)-v(a)|\le1$.

*The map.* The derivative of $\chi$ is at most $\frac12$, so $|\chi(x)-\chi(y)|\le\frac12|x-y|$ for all $x,y\in\mathbb{R}$. Let $S>0$ be such that $\chi(-S)\le\frac\varepsilon8$ and $\chi(S)\ge1-\frac\varepsilon8$. Let $m\ge1$ be an integer with $m\ge\frac4\varepsilon$, let $R\ge1$ be an integer with $R\ge mS$, and let $u$, $v$, and $n$ be as above for this $R$. Put $F(x)=\frac1mu(mnx)$ for $x\in\mathbb{R}$. As $u(x+n)=u(x)+1$, we have $F(x+1)=F(x)+1$. So $F(x)-x$ is a continuous function with period $1$. It is bounded, and $F(x)$ tends to $\infty$ and to $-\infty$ when $x$ does. Therefore the map $f\colon I\to I$ with $f(0)=0$, $f(1)=1$, and $f(\chi(x))=\chi(F(x))$ for $x\in\mathbb{R}$ is continuous and surjective. It commutes with $T$, because $F$ commutes with the translation by $1$.

Let $s\le t$ be real numbers, and for $\xi\in\mathbb{R}$ let $\xi^*=\frac1mr(m\xi)$. {prf:ref}`lem-interpolated-walks` for $v$ and the numbers $mns\le mnt$ gives $x$ and $y$ with $s\le x\le y\le t$, $|F(x)^*-F(t)^*|\le\frac2m$, and $|F(y)^*-F(s)^*|\le\frac2m$. The number $\xi^*$ is the point of $[-\frac Rm,\frac Rm]$ closest to $\xi$, and $\frac Rm\ge S$. So $\chi(\xi)$ and $\chi(\xi^*)$ differ by at most $\frac\varepsilon8$. Hence

$$
|\chi(F(x))-\chi(F(t))|\le\tfrac\varepsilon4+\tfrac1m\le\tfrac\varepsilon2,
$$

and $|\chi(F(y))-\chi(F(s))|\le\frac\varepsilon2$ in the same way. So the condition of {prf:ref}`def-crooked-map` holds for $f$, with $\frac\varepsilon2$ in place of $\varepsilon$, for all pairs of points of $(0,1)$. Now let $a\le b$ be arbitrary points of $I$. If $a=b$, there is nothing to show. If $a<b$, there are $a'\le b'$ in $(0,1)\cap[a,b]$ with $|f(a')-f(a)|\le\frac\varepsilon2$ and $|f(b')-f(b)|\le\frac\varepsilon2$, and the two numbers for $a'$ and $b'$ show that the condition holds for $a$, $b$, and $\varepsilon$.
:::

:::{prf:theorem} North-south homeomorphisms of the pseudo-arc
:label: thm-pseudo-arc-north-south

Let $P$ be a pseudo-arc, and let $a,b\in P$ belong to different composants of $P$. There is a north-south homeomorphism of $P$ with the attracting pole $a$ and the repelling pole $b$.
:::

:::{prf:proof}
Let $T$ be as in {prf:ref}`lem-translation-symmetric-crooked-maps`. This lemma shows that the hypothesis of {prf:ref}`lem-equivariant-inverse-limits` holds for $T$. Let $Q$ be the limit given by the latter lemma. Let $x\in Q\setminus\{\mathbf{0}\}$. All coordinates $x_n$ of $x$ are positive by {prf:ref}`lem-equivariant-inverse-limits`(1), and $T^k(t)$ converges to $1$ for $k\to\infty$ and every $t\in(0,1]$. So $\widehat T{}^k(x)$ converges to $\mathbf{1}$. In the same way $\widehat T{}^{-k}(x)$ converges to $\mathbf{0}$ for every $x\in Q\setminus\{\mathbf{1}\}$. By {prf:ref}`lem-north-south-pointwise` the homeomorphism $\widehat T$ is a north-south homeomorphism with the attracting pole $\mathbf{1}$ and the repelling pole $\mathbf{0}$. These points belong to different composants of $Q$. By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`(2) there is a homeomorphism $g\colon Q\to P$ with $g(\mathbf{1})=a$ and $g(\mathbf{0})=b$, and $g\circ\widehat T\circ g^{-1}$ is the required homeomorphism.
:::

(sec-reflected-chains)=
## Chains that are symmetric under reversal

An involution of a continuum can also be obtained from a sequence of chains, if the chains refine each other in a pattern that is compatible with the reversal of their order. The idea is to map a point, given as the intersection of links, to the intersection of the reflected links. We use closed links, and we allow them to lie in a larger space.

:::{prf:definition} Reflected sequence of chains
:label: def-reflected-chains

Let $Y$ be a metric space and $X\subseteq Y$ a subcontinuum. A *reflected sequence of chains* for $X$ in $Y$ consists, for every $n\in\mathbb{N}$, of an integer $m_n\ge1$, of nonempty closed bounded sets $K_{n,1},\dots,K_{n,m_n}\subseteq Y$, the *links*, and of a map $p_n\colon\{1,\dots,m_{n+1}\}\to\{1,\dots,m_n\}$ with the following properties. For an index $i\in\{1,\dots,m_n\}$ of the level $n$ we write $i^*=m_n+1-i$.

1. $K_{n,i}\cap K_{n,j}\ne\emptyset$ if and only if $|i-j|\le1$.
2. The greatest diameter $\varepsilon_n$ of the sets $K_{n,1},\dots,K_{n,m_n}$ tends to $0$ for $n\to\infty$.
3. $X=\bigcap_{n\in\mathbb{N}}(K_{n,1}\cup\dots\cup K_{n,m_n})$.
4. $K_{n+1,j}\subseteq K_{n,p_n(j)}$ and $K_{n+1,j^*}\subseteq K_{n,p_n(j)^*}$ for all $n\in\mathbb{N}$ and $1\le j\le m_{n+1}$.

A *coherent sequence* for a point $x\in X$ is a sequence $(i_n)_{n\in\mathbb{N}}$ with $x\in K_{n,i_n}$ and $p_n(i_{n+1})=i_n$ for all $n\in\mathbb{N}$.
:::

It is not required that $p_n(j^*)=p_n(j)^*$.

:::{prf:theorem} Involutions from reflected sequences of chains
:label: thm-involution-from-reflected-chains

Let $X$ be a subcontinuum of a metric space $Y$ with a reflected sequence of chains, in the notation of {prf:ref}`def-reflected-chains`. Suppose that $Y$ is complete or that every link $K_{n,i}$ meets $X$.

1. Every $x\in X$ has a coherent sequence. There is exactly one map $h\colon X\to X$ such that for every $x\in X$ and every coherent sequence $(i_n)_{n\in\mathbb{N}}$ for $x$ we have

   $$
   h(x)\in\bigcap_{n\in\mathbb{N}}K_{n,i_n^*}.
   $$
2. The map $h$ is an involution of $X$ with exactly one fixed point. So it has period two if $X$ has more than one point.
3. If $a,b\in X$ are points with $a\in K_{n,1}$ and $b\in K_{n,m_n}$ for all $n\in\mathbb{N}$, then $h(a)=b$ and $h(b)=a$.
:::

:::{prf:proof}
We have $|i^*-j^*|=|i-j|$ for indices of the same level. If $K_{n,i}$ and $K_{n,j}$ have a common point, their union has a diameter of at most $2\varepsilon_n$.

(1) Let $x\in X$. For $N\in\mathbb{N}$ let $S_N$ be the set of all sequences $(i_n)_{n\in\mathbb{N}}$ in the space $\prod_{n\in\mathbb{N}}\{1,\dots,m_n\}$, which is compact ({prf:ref}`thm-tychonoff`), with $x\in K_{n,i_n}$ for $n\le N$ and $p_n(i_{n+1})=i_n$ for $n<N$. This is a closed set, and $S_{N+1}\subseteq S_N$. It is not empty, because $x$ belongs to some $K_{N,i_N}$, and with $i_n=p_n(i_{n+1})$ for $n<N$ we have $x\in K_{n,i_n}$ by (4). So the intersection of the sets $S_N$ is not empty ({prf:ref}`prop-compact-intersections`), and its elements are coherent sequences for $x$.

Let $(i_n)$ be a coherent sequence for $x$. By (4) the nonempty closed sets $K_{n,i_n^*}$ decrease, and their diameters tend to $0$. So their intersection has at most one point. It is not empty. If $Y$ is complete, this is clear, and the point belongs to $X$ by (3). If all links meet $X$, we choose points $y_n\in X\cap K_{n,i_n^*}$. Some subsequence converges to a point of $X$, and this point belongs to all the sets, because they are closed and decreasing. Let $y\in X$ be the point of the intersection, and let $y'$ be the point that belongs in this way to another coherent sequence $(i_n')$ for $x$. As $x\in K_{n,i_n}\cap K_{n,i'_n}$, we have $|i_n-i_n'|\le1$. So $K_{n,i_n^*}$ and $K_{n,i_n'^*}$ have a common point, and $d(y,y')\le2\varepsilon_n$ for all $n$. Hence $y=y'$, and $h(x)=y$ is well defined.

(2) *The map $h$ is continuous.* Let $x_k\to x$ in $X$. It is enough to show that every subsequence of $(x_k)$ has a further subsequence whose images converge to $h(x)$. We choose a coherent sequence for every $x_k$. By compactness of the product a subsequence of these sequences converges to a sequence $(i_n)$, which means that for every $n$ the indices of the level $n$ are equal to $i_n$ for all large $k$ of the subsequence. Since the links are closed, $(i_n)$ is a coherent sequence for $x$. For every $n$ the points $h(x_k)$, for all large $k$ of the subsequence, and $h(x)$ belong to $K_{n,i_n^*}$, so $d(h(x_k),h(x))\le\varepsilon_n$.

*We have $h^2=\mathrm{id}_X$.* Let $x\in X$ and $y=h(x)$, and let $(i_n)$ and $(j_n)$ be coherent sequences for $x$ and $y$. Then $y\in K_{n,i_n^*}\cap K_{n,j_n}$, so $|i_n^*-j_n|\le1$ and $|i_n-j_n^*|\le1$. As $x\in K_{n,i_n}$ and $h(y)\in K_{n,j_n^*}$, we have $d(x,h(y))\le2\varepsilon_n$ for all $n$. Hence $h(h(x))=x$. In particular $h$ is a homeomorphism.

*There is at most one fixed point.* We call an index $i$ of the level $n$ central if $|i-i^*|\le1$. There is one central index if $m_n$ is odd, and there are two neighbouring ones, which are exchanged by $i\mapsto i^*$, if $m_n$ is even. If $h(x)=x$ and $(i_n)$ is a coherent sequence for $x$, then $x\in K_{n,i_n}\cap K_{n,i_n^*}$, so $i_n$ is central. So all fixed points belong to the union of the links with central indices of the level $n$, which has a diameter of at most $2\varepsilon_n$.

*There is a fixed point.* Let $D_n$ be the intersection of the links $K_{n,i}$ with a central index $i$. This is a nonempty closed set with a diameter of at most $\varepsilon_n$. We have $D_{n+1}\subseteq D_n$. For let $z\in D_{n+1}$, and let $j$ be a central index of the level $n+1$. Then $z\in K_{n+1,j}\cap K_{n+1,j^*}$, so $z\in K_{n,i}\cap K_{n,i^*}$ for $i=p_n(j)$ by (4). Hence $|i-i^*|\le1$, the indices $i$ and $i^*$ are all central indices of the level $n$, and $z\in D_n$. The sets $D_n$ have a common point $z\in X$. This is clear if $Y$ is complete. Otherwise choose $z_n\in D_n$ and a point $x_n$ of $X$ in a link of the level $n$ with a central index, so that $d(x_n,z_n)\le\varepsilon_n$. A subsequence of $(x_n)$ converges to a point $z\in X$, and $z_n$ converges to $z$ along the same subsequence. So $z\in D_n$ for all $n$. Let $(i_n)$ be a coherent sequence for $z$, and let $c_n$ be a central index of the level $n$. Then $z\in K_{n,i_n}\cap K_{n,c_n}$, so $|i_n-c_n|\le1$ and $|i_n^*-c_n^*|\le1$. As $h(z)\in K_{n,i_n^*}$ and $z\in K_{n,c_n^*}$, we have $d(h(z),z)\le2\varepsilon_n$ for all $n$. Hence $h(z)=z$.

(3) Let $(i_n)$ be a coherent sequence for $a$. As $a\in K_{n,1}\cap K_{n,i_n}$, we have $|i_n-1|\le1$ and $|i_n^*-m_n|\le1$. As $h(a)\in K_{n,i_n^*}$ and $b\in K_{n,m_n}$, we have $d(h(a),b)\le2\varepsilon_n$ for all $n$. Hence $h(a)=b$, and $h(b)=h(h(a))=a$.
:::

The links of the different levels have to be chosen along a coherent sequence. An arbitrary choice of links that contain the point can fail already in an interval.

:::{prf:example} An incoherent choice of links
:label: ex-incoherent-choice-of-links

There are a reflected sequence of chains for $I$ in $I$ and, for the point $x=\frac{13}{20}$, indices $i_n$ with $x\in K_{n,i_n}$ for all $n\in\mathbb{N}$ such that $\bigcap_{n\in\mathbb{N}}K_{n,i_n^*}=\emptyset$.
:::

:::{prf:proof}
Let $m_0=2$, $K_{0,1}=[0,\frac7{10}]$, and $K_{0,2}=[\frac25,1]$. For $n\ge1$ let $q_n=21^n$ and $m_n=q_n+1$, and for $0\le j\le q_n$ let

$$
K_{n,j+1}=I\cap\Bigl[\frac{j-\frac23}{q_n},\frac{j+\frac23}{q_n}\Bigr].
$$

As $q_1$ is odd, no $\frac j{q_1}$ is $\frac12$. Let $p_0(j+1)=1$ if $\frac j{q_1}<\frac12$, and $p_0(j+1)=2$ otherwise. Then $p_0(j^*)=p_0(j)^*$ for all $j$. Since $\frac12+\frac2{3q_1}<\frac7{10}$ and $\frac12-\frac2{3q_1}>\frac25$, condition (4) of {prf:ref}`def-reflected-chains` holds for $n=0$. Let $n\ge1$ and $0\le j\le q_{n+1}$. There is exactly one $i$ for which $|\frac j{q_{n+1}}-\frac i{q_n}|$ is least, because $21$ is odd. This distance is at most $\frac{10}{21q_n}$, and $\frac{10}{21}+\frac2{3\cdot21}<\frac23$. So $K_{n+1,j+1}\subseteq K_{n,i+1}$, and we put $p_n(j+1)=i+1$. By the uniqueness of $i$ we have $p_n(j^*)=p_n(j)^*$ for all $j$, so (4) holds for $n$. The other conditions are clear.

Let $i_0=1$, and for $n\ge1$ let $i_n$ be any index with $x\in K_{n,i_n}$. As $x<\frac7{10}$, we have $x\in K_{0,i_0}$. For $n\ge1$ the set $K_{n,i_n^*}$ is the image of $K_{n,i_n}$ under $t\mapsto1-t$. So it contains $1-x=\frac7{20}$, and its diameter is less than $\frac2{q_n}$. So these sets have only the point $\frac7{20}$ in common, and it does not belong to $K_{0,i_0^*}=[\frac25,1]$.
:::

The coherent sequences for $x$ begin with $2$, because the links of the level $1$ that contain $x$ are all assigned to $K_{0,2}$. The involution of {prf:ref}`thm-involution-from-reflected-chains` is the map $t\mapsto1-t$ in this example.

The pseudo-arc has reflected sequences of chains that consist of the closures of open chains. We take the links of one chain as the preimages of intervals under a projection to $I$.

:::{prf:proposition} Reflected chains of the pseudo-arc
:label: prop-pseudo-arc-reflected-chains

Let $P$ be a pseudo-arc with a metric $d$, and let $p,q\in P$ belong to different composants of $P$. For every $n\in\mathbb{N}$ there is a chain $(U_{n,1},\dots,U_{n,m_n})$ with union $P$ such that the closures $K_{n,i}=\overline{U_{n,i}}$, with suitable maps $p_n$, form a reflected sequence of chains for $P$ in $P$, and such that for all $n$ we have

$$
K_{n+1,j}\subseteq U_{n,p_n(j)},\qquad K_{n+1,j^*}\subseteq U_{n,p_n(j)^*}\qquad\text{for }1\le j\le m_{n+1},
$$

$p$ belongs to $K_{n,1}$ and to no other link of the level $n$, and $q$ belongs to $K_{n,m_n}$ and to no other link of the level $n$.
:::

:::{prf:proof}
Let $T(t)=1-t$. {prf:ref}`lem-reflection-symmetric-crooked-maps` and {prf:ref}`lem-equivariant-inverse-limits` give an inverse sequence $(I,\varphi_n)_{n\in\mathbb{N}}$ of surjective maps that commute with $T$ and fix $0$ and $1$ such that the limit $Q$ is a pseudo-arc and $\mathbf{0}$ and $\mathbf{1}$ belong to different composants of $Q$. By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`(2) we may assume that $P=Q$, $p=\mathbf{0}$, and $q=\mathbf{1}$.

For an odd integer $r\ge3$ and $0\le i\le r$ let $V^r_i=I\cap(\frac{i-2/3}r,\frac{i+2/3}r)$. These open subsets of $I$ cover $I$, their closures meet if and only if the indices differ by at most $1$, and neighbouring sets $V^r_i$ meet. We have $T(V^r_i)=V^r_{r-i}$. The point $0$ belongs to the closure of $V^r_0$ and to no other of the closures, and the same holds for $1$ and $V^r_r$. Every subset of $I$ with a diameter of at most $\frac1{7r}$ is contained in some $V^r_i$, because each of its points has distance at most $\frac1{2r}$ from some $\frac ir$, and $\frac12+\frac17<\frac23$.

By {prf:ref}`prop-inverse-limit-sequence`(3) there are positive numbers $\eta_n$ that tend to $0$ such that $\pi_n$ is an $\eta_n$-map for every $n$. We choose odd integers $r_0,r_1,\dots\ge3$ one after the other. By {prf:ref}`prop-epsilon-maps`(1) we can choose $r_n$ so large that $\pi_n^{-1}(A)$ has a diameter of at most $\eta_n$ for every set $A\subseteq I$ with a diameter of at most $\frac4{3r_n}$. For $n\ge1$ we also require that $\varphi_{n-1}(A)$ has a diameter of at most $\frac1{7r_{n-1}}$ for these sets $A$. This is possible by {prf:ref}`thm-heine-cantor`.

Let $m_n=r_n+1$ and $U_{n,i+1}=\pi_n^{-1}(V^{r_n}_i)$ for $0\le i\le r_n$. As $\pi_n$ is surjective, $(U_{n,1},\dots,U_{n,m_n})$ is a chain with union $P$. The closure $K_{n,i+1}$ of $U_{n,i+1}$ is contained in $\pi_n^{-1}(\overline{V^{r_n}_i})$. So the closures satisfy the conditions (1)–(3) of {prf:ref}`def-reflected-chains`, and they contain $p$ and $q$ as required. For $0\le j<\frac{r_{n+1}}2$ there is $i$ such that $\varphi_n$ maps the closure of $V^{r_{n+1}}_j$ into $V^{r_n}_i$. Since $\varphi_n$ commutes with $T$, it maps the closure of $V^{r_{n+1}}_{r_{n+1}-j}$ into $V^{r_n}_{r_n-i}$. Let $p_n(j+1)=i+1$ and $p_n(r_{n+1}-j+1)=r_n-i+1$. As $r_{n+1}$ is odd, this defines $p_n$ on all indices. We have $\pi_n=\varphi_n\circ\pi_{n+1}$, so $K_{n+1,j}\subseteq U_{n,p_n(j)}$ for all $j$. The second inclusion follows, because $p_n(j^*)=p_n(j)^*$.
:::

With {prf:ref}`thm-involution-from-reflected-chains` this gives a second proof of {prf:ref}`thm-pseudo-arc-involution`(2), in which the involution is given by chains.

In {prf:ref}`thm-involution-from-reflected-chains` one cannot omit both the completeness of $Y$ and the condition that the links meet $X$. In the following example an involution of a larger compact space is given by symmetric chains, and then the larger space is made smaller at the lowest level.

:::{prf:example} An incomplete ambient space
:label: ex-incomplete-ambient-space

Let $S\subseteq\mathbb{R}^2$ be the closure of $\{(x,\sin(1/x)):0<x\le1\}$.

1. The only periodic homeomorphism of the chainable continuum $S$ is the identity.
2. There is a metric space $Y$ that contains $S$ as a subspace and in which $S$ has a reflected sequence of chains.
:::

:::{prf:proof}
The space $S$ is a chainable continuum by {prf:ref}`ex-knaster-continuum`(1). For $t\ge1$ let $\gamma(t)=(\frac1t,\sin t)$, and let $V=\{0\}\times[-1,1]$. Then $S=V\cup\gamma([1,\infty))$, and $\gamma$ is a homeomorphism from $[1,\infty)$ onto $S\setminus V$, since the first coordinate determines $t$.

(1) The sets $V$ and $S\setminus V$ are path-connected. There is no path in $S$ from a point of $V$ to a point of $S\setminus V$. Suppose that $\alpha\colon I\to S$ is such a path. We may assume that $\alpha(0)\in V$ and $\alpha(s)\notin V$ for $s>0$, because $\alpha^{-1}(V)$ has a greatest element. Then $\alpha(s)=\gamma(\tau(s))$ for $s>0$ with a continuous function $\tau\colon(0,1]\to[1,\infty)$, and $\tau(s)\to\infty$ for $s\to0$. So in every interval $(0,\delta)$ the function $\sin\tau(s)$ takes the values $1$ and $-1$. This contradicts the continuity of the second coordinate of $\alpha$ at $0$. So $V$ and $S\setminus V$ are the path components of $S$. The first is compact, and the second is not. Hence every homeomorphism $h$ of $S$ maps $S\setminus V$ onto itself ({prf:ref}`prop-path-components`(3)), and there is a homeomorphism $\rho$ of $[1,\infty)$ with $h(\gamma(t))=\gamma(\rho(t))$. It is increasing. If $h^n=\mathrm{id}_S$ with $n\ge1$, then $\rho^n$ is the identity, and so is $\rho$, because $\rho(t)>t$ implies $\rho^n(t)>t$, and $\rho(t)<t$ implies $\rho^n(t)<t$. As $S\setminus V$ is dense in $S$, $h$ is the identity.

(2) *The double of $S$.* Let $c=\gamma(1)=(1,\sin1)$, let $\sigma$ be the isometry $\sigma(z)=2c-z$ of $\mathbb{R}^2$, and let $W=S\cup\sigma(S)$. This is a compact set with $\sigma(W)=W$. The first coordinate is less than $1$ on $S\setminus\{c\}$ and greater than $1$ on $\sigma(S)\setminus\{c\}$, so $S\cap\sigma(S)=\{c\}$. We show that for every $\eta>0$ there is a continuous map $H\colon W\to[-1,1]$ with $H(\sigma(z))=-H(z)$ for all $z\in W$ and $H(c)=0$ whose fibres have diameters less than $\eta$. Let $\theta>1$ be a number with $\sin\theta=1$ and $\frac1\theta<\eta$. Let $f\colon S\to I$ be defined by

$$
\begin{aligned}
f(\gamma(t))&=\frac{t-1}{3(\theta-1)}&&\text{for }1\le t\le\theta,\\
f(x,y)&=\frac{2-y}3&&\text{for }(x,y)\in S\text{ with }x\le\frac1\theta.
\end{aligned}
$$

Both formulas give $\frac13$ at $\gamma(\theta)=(\frac1\theta,1)$. So $f$ is well defined and continuous. Its fibres over the points $s<\frac13$ have one point, and its fibre over $0$ is $\{c\}$. For $s\ge\frac13$ the fibre over $s$ is contained in $[0,\frac1\theta]\times\{2-3s\}$. So all fibres have diameters less than $\eta$. Let $H=f$ on $S$ and $H(\sigma(z))=-f(z)$ for $z\in S$. This is well defined and continuous, because $S\cap\sigma(S)=\{c\}$ and $f(c)=0$. The fibres of $H$ are fibres of $f$ and their images under $\sigma$.

*Chains in the double.* The map $H$ is surjective, because $f$ is: it is equal to $0$ at $c$ and to $1$ at the points of $S$ with the second coordinate $-1$ and $x\le\frac1\theta$, and $S$ is connected. For an integer $N\ge1$ and $-N\le k\le N$ let $C_k=H^{-1}([\frac{k-2/3}N,\frac{k+2/3}N])$. These are nonempty closed sets with union $W$, we have $C_k\cap C_l\ne\emptyset$ if and only if $|k-l|\le1$, and $\sigma(C_k)=C_{-k}$. By {prf:ref}`prop-epsilon-maps`(1) their diameters are less than $\eta$ if $N$ is large. We apply this to a sequence of numbers $\eta_n\le2^{-n}$ and obtain sets $C_{n,k}$ with $-N_n\le k\le N_n$ for $n\in\mathbb{N}$. Here we choose $\eta_{n+1}$, when $H_n$ and $N_n$ are given, as follows. Let $C_{n,k}^\circ$ be the preimage of $(\frac{k-2/3}{N_n},\frac{k+2/3}{N_n})$ under $H_n$. These open sets cover $W$, and $c\in C^\circ_{n,0}$. By {prf:ref}`thm-lebesgue-number` we can choose $\eta_{n+1}$ so small that every set of a diameter less than $\eta_{n+1}$ is contained in some $C_{n,k}$, and that it is contained in $C_{n,0}$ if it contains $c$. So there is a map $p_n$ with $p_n(0)=0$, $p_n(-j)=-p_n(j)$, and $C_{n+1,j}\subseteq C_{n,p_n(j)}$ for all $j$: we choose $p_n(j)$ for $j>0$ with this property and use $\sigma$ for $j<0$, and $c\in C_{n+1,0}$.

*The space $Y$.* Let

$$
Y=(W\times(0,1])\cup(S\times\{0\})\subseteq\mathbb{R}^2\times\mathbb{R}
$$

with the metric $d((z,s),(z',s'))=\max\{|z-z'|,|s-s'|\}$. We identify $S$ with $S\times\{0\}$. Let $K_{n,k}=(C_{n,k}\times[0,2^{-n}])\cap Y$ for $-N_n\le k\le N_n$. After the indices are shifted by $N_n+1$, these sets and the maps $p_n$ form a reflected sequence of chains for $S$ in $Y$. They are closed and not empty, and $K_{n,k}\cap K_{n,l}\ne\emptyset$ if and only if $C_{n,k}\cap C_{n,l}\neq\emptyset$, because $W\times\{2^{-n}\}\subseteq Y$. The diameter of $K_{n,k}$ is at most $2^{-n}$. The union of the links of the level $n$ is $Y\cap(W\times[0,2^{-n}])$, and the intersection of these unions is $S\times\{0\}$. The condition (4) follows from $C_{n+1,j}\subseteq C_{n,p_n(j)}$ and $C_{n+1,-j}\subseteq C_{n,-p_n(j)}$.
:::

By {prf:ref}`thm-involution-from-reflected-chains` the space $S$ has no reflected sequence of chains in a complete metric space, and none whose links all meet $S$. In the example the intersection of the reflected links for a point $(z,0)$ with $z\ne c$ is empty, because in the completion $W\times I$ of $Y$ it consists of the point $(\sigma(z),0)$, which does not belong to $Y$.

In the plane one can construct reflected sequences of chains that consist of rectangles. The first step is a symmetric and crooked refinement of a chain of rectangles. Let a rectangle be divided into $n$ rectangles by segments that are parallel to two of its sides. There is a homeomorphism from it onto the unit square that is affine on each of the $n$ rectangles and maps them onto the strips $S_i=[\frac{i-1}n,\frac in]\times I$. Its inverse is uniformly continuous, and it maps every rectangle that is contained in one of the strips and has sides parallel to the axes onto a rectangle. So it is enough to refine the strips.

:::{prf:proposition} Symmetric crooked refinements by rectangles
:label: prop-rectangular-refinement

Let $n\ge1$, and let $S_i=[\frac{i-1}n,\frac in]\times I$ for $1\le i\le n$. For every $\eta>0$ there are $L\in\mathbb{N}$, closed rectangles $T_0,\dots,T_L\subseteq I^2$ with diameters less than $\eta$ whose sides are parallel to the axes, and a map $p\colon\{0,\dots,L\}\to\{1,\dots,n\}$ with the following properties.

1. $T_i\cap T_j=\emptyset$ if $|i-j|\ge2$, and $T_i\cap T_{i+1}$ is a nondegenerate segment that is contained in a vertical side of $T_i$ and in a vertical side of $T_{i+1}$. For every $j$ the set $T_0\cup\dots\cup T_j$ is homeomorphic to $I^2$.
2. The point $(0,0)$ belongs to $T_0$ and to no other $T_j$, and $(1,1)$ belongs to $T_L$ and to no other $T_j$.
3. $T_j\subseteq S_{p(j)}$ and $p(L-j)=n+1-p(j)$ for all $j$.
4. Let $i<j$, and suppose that $T_i$ meets $S_h$ and $T_j$ meets $S_k$ with $|h-k|\ge3$. Let $h'$ be the neighbour of $h$ and $k'$ the neighbour of $k$ between $h$ and $k$. There are $r$ and $s$ with $i<r<s<j$, $T_r\subseteq S_{k'}$, and $T_s\subseteq S_{h'}$.
:::

:::{prf:proof}
Let $K\ge3$ be an integer, $m=nK-1$, $L=\ell_m$, and $w=c_m$. For $0\le v\le m$ let $J_v=[\frac v{nK},\frac{v+1}{nK}]$, so that $J_v\times I\subseteq S_i$ if and only if $(i-1)K\le v\le iK-1$. Let

$$
T_j=J_{w(j)}\times\Bigl(I\cap\Bigl[\frac{j-\frac35}L,\frac{j+\frac35}L\Bigr]\Bigr)\qquad\text{for }0\le j\le L.
$$

If $K$ is large, the diameters are less than $\eta$, because $L\ge m$.

(1) The intervals of heights of $T_i$ and $T_j$ meet if and only if $|i-j|\le1$, and those of $T_j$ and $T_{j+1}$ have the nondegenerate interval $[\frac{j+2/5}L,\frac{j+3/5}L]$ in common. As $|w(j+1)-w(j)|=1$, the intervals $J_{w(j)}$ and $J_{w(j+1)}$ have exactly one end point in common. This gives the first two assertions. For $0\le j<L$ let $B_j=T_j\cap T_{j+1}$. We use that every homeomorphism between the boundaries of two rectangles extends to a homeomorphism between the rectangles, along the segments from the centres. We show by induction that for $0\le j<L$ there is a homeomorphism $f_j$ from $T_0\cup\dots\cup T_j$ onto $I^2$ with $f_j(B_j)=\{1\}\times I$. For $j=0$ this is clear. Let $j+1<L$. The segments $B_j$ and $B_{j+1}$ are contained in vertical sides of $T_{j+1}$, and they are disjoint, because $T_j\cap T_{j+2}=\emptyset$. So there is a homeomorphism $g$ from $T_{j+1}$ onto $[1,2]\times I$ with $g=f_j$ on $B_j$ and $g(B_{j+1})=\{2\}\times I$. As $(T_0\cup\dots\cup T_j)\cap T_{j+1}=B_j$, the maps $f_j$ and $g$ form a homeomorphism from $T_0\cup\dots\cup T_{j+1}$ onto $[0,2]\times I$, and we divide the first coordinate by $2$. In the same way, without a condition on $B_{j+1}$, the union of all rectangles is homeomorphic to $I^2$.

(2) We have $w(0)=0$ and $w(L)=m$, and the heights $0$ and $1$ belong only to $T_0$ and to $T_L$.

(3) Let $p(j)$ be the number with $(p(j)-1)K\le w(j)\le p(j)K-1$. By {prf:ref}`lem-standard-walks`(2) we have $w(L-j)=nK-1-w(j)$, so $p(L-j)=n+1-p(j)$.

(4) The reflection of $I^2$ in the line $x=\frac12$ exchanges $S_i$ and $S_{n+1-i}$ and replaces $w$ by $m-w$, which is a crooked walk too ({prf:ref}`lem-standard-walks`(3)). In the following argument we use only that $w$ is crooked. So we may assume that $k\ge h+3$. As $T_i$ meets $S_h$ and $T_j$ meets $S_k$, we have $w(i)\le hK$ and $w(j)\ge(k-1)K-1$. The difference $w(j)-w(i)$ is at least $2K-1\ge2$. So there are $r'$ and $s'$ with $i<r'\le s'<j$, $w(r')\ge(k-1)K-2$, and $w(s')\le hK+1$. Since

$$
w(i)\le hK<(k-1)K-3<w(r'),\qquad w(r')\ge(k-1)K-2>hK+2>w(s'),
$$

where we use $(k-1)K\ge(h+2)K$ and $K\ge3$, there are $r$ with $i<r<r'$ and $w(r)=(k-1)K-3$ and $s$ with $r'<s<s'$ and $w(s)=hK+2$. Then $T_r\subseteq S_{k-1}$ and $T_s\subseteq S_{h+1}$, again because $K\ge3$.
:::

For chains of open sets a refinement with the property (4) is called strongly crooked in {prf:ref}`def-crooked-chain`.

(sec-semifree-actions)=
## Actions of finite and profinite groups

The homeomorphism of period two in {prf:ref}`thm-pseudo-arc-involution`(1) generates a group with two elements that acts on $P$ such that the element different from the identity has exactly one fixed point. We construct such actions for all finite solvable groups and for their inverse limits. In place of the interval and the reflection we use a union of arcs with a common end, one for each element of the group, which is permuted by the group.

:::{prf:definition} Cone over a finite group
:label: def-cone-over-finite-group

Let $G$ be a finite group. The *cone* $T_G$ over $G$ is the set of all pairs $(g,s)\in G\times I$, where the pairs $(g,0)$ are identified with one point $w$. We write $[g,s]$ for the point given by $(g,s)$, so that $[g,0]=w$ for all $g\in G$. The metric of $T_G$ is given by

$$
d([g,s],[h,t])=\begin{cases}|s-t|&\text{if }g=h,\\s+t&\text{if }g\ne h.\end{cases}
$$

The group acts on $T_G$ by $g[h,s]=[gh,s]$. For $t\in I$ we put $t[g,s]=[g,ts]$. The sets $\{[g,s]:s\in I\}$ are the *arms* of $T_G$.
:::

The cone is a compact connected metric space, and the group acts by isometries that commute with the maps $z\mapsto tz$. The point $w$ is fixed by all elements of $G$, and $gz\ne z$ if $z\ne w$ and $g\ne1$. We have $d(tz,tz')\le d(z,z')$ and $d(tz,t'z)\le|t-t'|$ for $z,z'\in T_G$ and $t,t'\in I$. For $x,y\in T_G$ the *arc* from $x$ to $y$ is the segment between them if $x$ and $y$ belong to the same arm, and otherwise it consists of the segments from $x$ to $w$ and from $w$ to $y$. It is contained in every connected subset of $T_G$ that contains $x$ and $y$, because the removal of any other point of the arc separates $x$ from $y$ in $T_G$.

:::{prf:lemma} Loops that are almost invariant up to a change of time
:label: lem-winding-loops

Let $G$ be a finite solvable group and $\varepsilon>0$. There are a continuous map $\lambda\colon I\to T_G$ and continuous maps $e_h\colon I\to I$ for $h\in G$ with the following properties.

1. $\lambda(0)=\lambda(1)=w$, and $\lambda(s)=[g,1]$ for some $s\in I$ and $g\in G$.
2. $e_h(0)=0$, $e_h(1)=1$, and $d(h\lambda(s),\lambda(e_h(s)))\le\varepsilon$ for all $h\in G$ and $s\in I$.
:::

:::{prf:proof}
We use induction on the number of elements of $G$. If $G$ is trivial, let $\lambda(s)=[1,1-|1-2s|]$ and $e_1(s)=s$. Let $G$ be nontrivial. Since $G$ is solvable, the abelian group $G/[G,G]$ is not trivial, and it has a nontrivial finite cyclic quotient. So there are a normal subgroup $H\ne G$ of $G$ and $x\in G$ such that $G/H$ is cyclic of order $m\ge2$ and generated by $xH$. The group $H$ is solvable. By the inductive hypothesis there are maps $\mu\colon I\to T_H$ and $e'_k\colon I\to I$ for $k\in H$ with the properties (1) and (2) for $H$ and $\frac\varepsilon2$. We regard $T_H$ as the union of those arms of $T_G$ that belong to elements of $H$.

*Definition of $\lambda$.* Let $M\ge1$ be an integer with $M\ge\frac{2m}\varepsilon$, and let $\ell=2m+2M+1$. We define numbers $t_0,\dots,t_{\ell-1}\in I$ by

$$
\begin{aligned}
t_{m+j}&=\frac jM\quad\text{and}\quad t_{m+M+j}=1-\frac jM&&\text{for }0\le j\le M,\\
t_i&=0&&\text{for }i<m\text{ and for }i>m+2M.
\end{aligned}
$$

So $|t_i-t_{i+r}|\le\frac rM$ for $i,i+r\in\{0,\dots,\ell-1\}$ with $r\ge0$. Let

$$
\lambda\Bigl(\frac{i+s}\ell\Bigr)=t_ix^i\mu(s)\qquad\text{for }0\le i<\ell\text{ and }s\in I.
$$

This is a well-defined continuous map, because $\mu(0)=\mu(1)=w$. It is equal to $w$ on $[0,\frac m\ell]$ and on $[\frac{\ell-m}\ell,1]$, because $t_i=0$ for $i<m$ and for $i\ge\ell-m=m+2M+1$. As $t_{m+M}=1$, and $\mu$ takes a value $[k,1]$ with $k\in H$, the map $\lambda$ takes the value $[x^{m+M}k,1]$. So (1) holds.

*Definition of $e_h$.* Let $h\in G$. There are $r$ and $k$ with $0\le r<m$, $k\in H$, and $h=x^rk$. For $i\in\{0,\dots,\ell-1\}$ let $k_i=x^{-i}kx^i\in H$. For $s\in I$ let

$$
e_h\Bigl(\frac{i+s}\ell\Bigr)=\frac{i+r+e'_{k_i}(s)}\ell\qquad\text{for }m\le i<\ell-m.
$$

This defines a continuous function on $[\frac m\ell,\frac{\ell-m}\ell]$ with the values $\frac{m+r}\ell$ and $\frac{\ell-m+r}\ell$ at the end points. Let $e_h$ be affine on $[0,\frac m\ell]$ and on $[\frac{\ell-m}\ell,1]$ with $e_h(0)=0$ and $e_h(1)=1$. So $e_h$ is continuous with values in $I$.

*Proof of (2).* Let $m\le i<\ell-m$ and $s\in I$. Since $hx^i=x^rkx^i=x^{i+r}k_i$, we have

$$
h\lambda\Bigl(\frac{i+s}\ell\Bigr)=t_ix^{i+r}k_i\mu(s).
$$

By the inductive hypothesis the distance of this point from $t_ix^{i+r}\mu(e'_{k_i}(s))$ is at most $\frac\varepsilon2$. The distance of the latter point from $t_{i+r}x^{i+r}\mu(e'_{k_i}(s))=\lambda(e_h(\frac{i+s}\ell))$ is at most $|t_i-t_{i+r}|\le\frac rM\le\frac\varepsilon2$. Now let $u\in[0,\frac m\ell]$. Then $h\lambda(u)=w$, and $e_h(u)\in[0,\frac{m+r}\ell]$. All points of this interval are mapped by $\lambda$ to points whose distance from $w$ is at most $\max_{0\le i<m+r}t_i\le\frac rM\le\frac\varepsilon2$. Finally let $u\in[\frac{\ell-m}\ell,1]$. Then $h\lambda(u)=w$ and $e_h(u)\ge\frac{\ell-m+r}\ell\ge\frac{\ell-m}\ell$, so $\lambda(e_h(u))=w$.
:::

The loop $\lambda$ runs through the cosets of $H$ in cyclic order, first further and further into the arms and then less and less far. A multiplication by $x$ has nearly the same effect as waiting for one round. We combine this loop with crooked maps of the interval.

:::{prf:lemma} Crooked equivariant maps of cones
:label: lem-crooked-maps-of-cones

Let $G$ be a finite solvable group and $\varepsilon>0$. There are continuous surjective maps $f\colon T_G\to T_G$ and $\psi\colon T_G\to I$ with the following properties.

1. $f(w)=w$ and $f(gz)=gf(z)$ for all $g\in G$ and $z\in T_G$.
2. If $\psi(x)=\psi(y)$, then $d(f(x),f(y))\le\varepsilon$.
3. For all $x,y\in T_G$ there are points $c$ and $c'$ on the arc from $x$ to $y$, in the order $x,c,c',y$, with $d(f(c),f(y))\le\varepsilon$ and $d(f(c'),f(x))\le\varepsilon$.
:::

:::{prf:proof}
Let $\lambda$ and $e_h$ for $h\in G$ be as in {prf:ref}`lem-winding-loops` for $\frac\varepsilon3$. By {prf:ref}`thm-heine-cantor` there is $\theta>0$ such that $|s-t|\le\theta$ implies $d(\lambda(s),\lambda(t))\le\frac\varepsilon3$, and there is $\delta>0$ such that $|s-t|\le\delta$ implies $|e_h(s)-e_h(t)|\le\theta$ for all $h\in G$. Let $\varphi\colon I\to I$ be a $\delta$-crooked continuous surjective map with $\varphi(0)=0$ ({prf:ref}`lem-reflection-symmetric-crooked-maps`). Let

$$
f([h,s])=h\lambda(\varphi(s))\qquad\text{and}\qquad\psi([h,s])=e_h(\varphi(s)).
$$

These maps are well defined at $w$, because $\lambda(0)=w$ and $e_h(0)=0$, and they are continuous. The map $\psi$ is surjective, because $\varphi$ and $e_h$ are. The set $\lambda(I)$ is connected and contains $w$ and a point $[g,1]$. So it contains the arm of $g$, and $f(T_G)=\bigcup_{h\in G}h\lambda(I)$ is equal to $T_G$. Property (1) is clear. By the choice of $e_h$ we have

$$
d\bigl(f(z),\lambda(\psi(z))\bigr)\le\tfrac\varepsilon3\qquad\text{for all }z\in T_G.
$$

This implies (2). It also implies $d(f(z),f(z'))\le\varepsilon$ if $|\psi(z)-\psi(z')|\le\theta$. So for (3) it is enough to find points $c$ and $c'$ on the arc, in the order $x,c,c',y$, with $|\psi(c)-\psi(y)|\le\theta$ and $|\psi(c')-\psi(x)|\le\theta$. If $c$ and $c'$ have these properties for $x$ and $y$, then $c'$ and $c$ have them for $y$ and $x$.

First let $x=[h,s]$ and $y=[h,t]$ belong to the same arm. By the last remark we may assume that $s\le t$. As $\varphi$ is $\delta$-crooked, there are $s\le u\le u'\le t$ with $|\varphi(u)-\varphi(t)|\le\delta$ and $|\varphi(u')-\varphi(s)|\le\delta$. The points $c=[h,u]$ and $c'=[h,u']$ have the required properties by the choice of $\delta$.

Now let $x=[h,s]$ and $y=[g,t]$ with $g\ne h$ and $s,t>0$. By the remark we may assume that $\psi(x)\le\psi(y)$. We apply the first case to the points $w$ and $y$ of the arm of $g$ and obtain points $c$ and $c_1$ in the order $w,c,c_1,y$ with $|\psi(c)-\psi(y)|\le\theta$ and $\psi(c_1)\le\theta$, since $\psi(w)=0$. If $\psi(x)\le\theta$, then $|\psi(c_1)-\psi(x)|\le\theta$, and we take $c'=c_1$. If $\psi(x)>\theta$, then $\psi(c_1)<\psi(x)\le\psi(y)$, so there is a point $c'$ between $c_1$ and $y$ with $\psi(c')=\psi(x)$. In both cases $x,w,c,c',y$ is the order on the arc from $x$ to $y$.
:::

:::{prf:theorem} Actions with one fixed point
:label: thm-profinite-semifree-actions

Let $(G_i,\rho_i)_{i\in\mathbb{N}}$ be an inverse sequence of finite solvable groups with surjective homomorphisms $\rho_i\colon G_{i+1}\to G_i$, and let $G$ be its limit, which is a compact metrizable topological group with the operations defined in each coordinate. Let $P$ be a pseudo-arc and $a\in P$. There is a continuous action $G\times P\to P$ such that

$$
ga=a\quad\text{for all }g\in G,\qquad gx\ne x\quad\text{for all }g\in G\setminus\{1\}\text{ and }x\in P\setminus\{a\}.
$$
:::

:::{prf:proof}
*The inverse sequence.* Let $T_i=T_{G_i}$, and let $r_i\colon T_{i+1}\to T_i$ be the map with $r_i([g,s])=[\rho_i(g),s]$. It is surjective and $1$-Lipschitz, $r_i(w)=w$, and $r_i(gz)=\rho_i(g)r_i(z)$ for $g\in G_{i+1}$ and $z\in T_{i+1}$. We construct surjective continuous maps $\beta_i\colon T_{i+1}\to T_i$, and for $k\le m$ we write $\beta_{k,m}=\beta_k\circ\dots\circ\beta_{m-1}\colon T_m\to T_k$. If $\beta_i$ is given for $i<m$, there is $\varepsilon_m>0$ such that for all $k\le m$ and $u,v\in T_m$

$$
d(u,v)\le\varepsilon_m\quad\text{implies}\quad d(\beta_{k,m}(u),\beta_{k,m}(v))\le2^{-m}.
$$ (eq-cone-sequence-tolerance)

Let $f_{m+1}\colon T_{m+1}\to T_{m+1}$ and $\psi_{m+1}\colon T_{m+1}\to I$ be the maps of {prf:ref}`lem-crooked-maps-of-cones` for the group $G_{m+1}$ and $\varepsilon_m$, and let $\beta_m=r_m\circ f_{m+1}$.

Let $X$ be the limit of the inverse sequence $(T_i,\beta_i)_{i\in\mathbb{N}}$. By {prf:ref}`prop-inverse-limit-sequence` it is a continuum, and its projections $\pi_i$ to $T_i$ are surjective. So it is nondegenerate.

*The continuum $X$ is chainable.* We use the metric $d(x,y)=\sum_{k\in\mathbb{N}}2^{-k}d(x_k,y_k)$ on $X$. Let $m\in\mathbb{N}$. The map $\psi_{m+1}\circ\pi_{m+1}\colon X\to I$ is continuous and surjective. Let $x,y\in X$ have the same image under it. Then the distance of $f_{m+1}(x_{m+1})$ and $f_{m+1}(y_{m+1})$ is at most $\varepsilon_m$ by {prf:ref}`lem-crooked-maps-of-cones`(2), so $d(x_m,y_m)\le\varepsilon_m$, and $d(x_k,y_k)\le2^{-m}$ for all $k\le m$ by {eq}`eq-cone-sequence-tolerance`. As the diameters of the spaces $T_k$ are at most $2$, we have $d(x,y)\le2\cdot2^{-m}+2\cdot2^{-m}$. So $X$ is chainable by {prf:ref}`prop-chainable-epsilon-maps`.

*The continuum $X$ is hereditarily indecomposable.* By {prf:ref}`prop-hereditarily-indecomposable`(1) it is enough to show that of two subcontinua $K$ and $L$ of $X$ with a common point one contains the other. Suppose that there are points $x\in K\setminus L$ and $y\in L\setminus K$. By {prf:ref}`prop-inverse-limit-sequence`(2) there is $k$ with $x_k\notin\pi_k(L)$ and $y_k\notin\pi_k(K)$. Let $m\ge k$ be such that $2^{-m}$ is smaller than the distances of $x_k$ from $\pi_k(L)$ and of $y_k$ from $\pi_k(K)$. The set $\pi_{m+1}(K)\cup\pi_{m+1}(L)$ is connected and contains $x_{m+1}$ and $y_{m+1}$, so it contains the arc from $x_{m+1}$ to $y_{m+1}$. Let $c$ and $c'$ be the points of this arc given by {prf:ref}`lem-crooked-maps-of-cones`(3) for $f_{m+1}$. Since $r_m$ is $1$-Lipschitz, the distance of $\beta_m(c)$ and $y_m$ is at most $\varepsilon_m$. So the distance of $\beta_{k,m+1}(c)$ and $y_k$ is at most $2^{-m}$ by {eq}`eq-cone-sequence-tolerance`, and $\beta_{k,m+1}(c)\notin\pi_k(K)$. Hence $c\notin\pi_{m+1}(K)$, and $c\in\pi_{m+1}(L)$. In the same way $c'\notin\pi_{m+1}(L)$. But $\pi_{m+1}(L)$ is connected and contains $c$ and $y_{m+1}$, so it contains the arc between them, and this arc contains $c'$. This is a contradiction. So $X$ is a pseudo-arc.

*The action.* For $g=(g_i)_{i\in\mathbb{N}}\in G$ and $x=(x_i)_{i\in\mathbb{N}}\in X$ let $gx=(g_ix_i)_{i\in\mathbb{N}}$. This is a point of $X$, because

$$
\beta_i(g_{i+1}x_{i+1})=r_i(g_{i+1}f_{i+1}(x_{i+1}))=\rho_i(g_{i+1})\beta_i(x_{i+1})=g_ix_i.
$$

So $G$ acts on $X$. The action is continuous, because the coordinate with the index $i$ of $gx$ depends continuously on $g_i$ and $x_i$. The point $\mathbf{w}=(w,w,\dots)$ belongs to $X$, and it is fixed by $G$. Let $g\ne1$ and $x\ne\mathbf{w}$. There is $i$ with $x_i\ne w$, and then $x_j\ne w$ for all $j\ge i$, because $\beta_{i,j}(w)=w$. There is also $i'$ with $g_{i'}\ne1$, and then $g_j\ne1$ for all $j\ge i'$. For $j\ge\max\{i,i'\}$ we have $g_jx_j\ne x_j$. So $gx\ne x$.

By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`(1) there is a homeomorphism from $X$ onto $P$ that maps $\mathbf{w}$ to $a$. It carries the action over to $P$.
:::

A finite solvable group $G$ is the limit of the constant sequence with $G_i=G$. The $p$-adic integers, for a prime number $p$, are the limit of the groups $\mathbb{Z}/p^i$. The theorem makes no assertion about finite groups that are not solvable.

:::{prf:corollary} Homeomorphisms of every period
:label: cor-pseudo-arc-every-period

Let $P$ be a pseudo-arc and $a\in P$.

1. For every $n\ge2$ there is a homeomorphism $h$ of $P$ of period $n$ with $h(a)=a$ such that for every $x\in P\setminus\{a\}$ the points $x,h(x),\dots,h^{n-1}(x)$ are different.
2. For every prime number $p$ there is a homeomorphism $h$ of $P$ with $h(a)=a$ such that $h^{p^k}$ converges to the identity in $\mathrm{Homeo}(P)$ for $k\to\infty$ and for every $x\in P\setminus\{a\}$ the points $h^n(x)$ with $n\in\mathbb{Z}$ are different.
:::

:::{prf:proof}
(1) We apply {prf:ref}`thm-profinite-semifree-actions` to the constant sequence of the cyclic group with $n$ elements, and let $h$ be the action of a generator. If $h^i(x)=h^j(x)$ with $0\le i<j<n$ and $x\ne a$, then $h^{j-i}$ has the fixed point $x$, so $h^{j-i}$ is the action of the neutral element, which is false.

(2) We apply the theorem to the groups $\mathbb{Z}/p^i$ with $i\in\mathbb{N}$ and the natural homomorphisms, and let $h$ be the action of the element $g=(1,1,\dots)$ of the limit $G$. No power $g^n$ with $n\ne0$ is the neutral element, because $n$ is not divisible by all powers of $p$. So the points $h^n(x)$ with $n\in\mathbb{Z}$ are different for $x\ne a$. The coordinates of $g^{p^k}$ with an index $i\le k$ are $0$. So $g^{p^k}$ converges to the neutral element. The action $G\times P\to P$ is uniformly continuous, because $G\times P$ is compact. So $h^{p^k}$ and $h^{-p^k}$ converge to the identity uniformly.
:::

(sec-unions-of-two-continua)=
## Unions of two continua with a common end point

From homeomorphisms of two continua one obtains homeomorphisms of their union, if the continua have exactly one common point and this point is fixed. End points of chainable continua are defined in {prf:ref}`def-end-point-chainable`.

:::{prf:lemma} Unions of two chainable continua
:label: lem-union-of-chainable-continua

Let $X$ be a metrizable space that is the union of two nondegenerate chainable subcontinua $X_1$ and $X_2$ with $X_1\cap X_2=\{p\}$ such that $p$ is an end point of $X_1$ and of $X_2$. Then $X$ is a chainable continuum.
:::

:::{prf:proof}
The space $X$ is compact and connected. Let $d$ be a metric for $X$ and $\varepsilon>0$. There are surjective $\frac\varepsilon2$-maps $f_i\colon X_i\to I$ with $f_i(p)=0$. Let $f(x)=\frac12-\frac12f_1(x)$ for $x\in X_1$ and $f(x)=\frac12+\frac12f_2(x)$ for $x\in X_2$. This is a well-defined continuous surjective map from $X$ to $I$. The fibre of $f$ over $\frac12$ is the union of the fibres of $f_1$ and $f_2$ over $0$, which both contain $p$, so its diameter is less than $\varepsilon$. The other fibres of $f$ are fibres of $f_1$ or of $f_2$. So $X$ is chainable by {prf:ref}`prop-chainable-epsilon-maps`.
:::

:::{prf:example} An arc attached to a pseudo-arc
:label: ex-arc-attached-to-a-pseudo-arc

Let $X$ be a metrizable space that is the union of a pseudo-arc $P$ and an arc $J$ such that $P\cap J$ consists of one end point $p$ of $J$.

1. The space $X$ is a chainable continuum, and it has a homeomorphism of period two.
2. Every periodic homeomorphism of $X$ is the identity on $J$. So $X$ has no reflected sequence of chains in a complete metric space, and none whose links all meet $X$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-hereditarily-indecomposable-end-points`(1) the point $p$ is an end point of $P$, and it is an end point of $J$. So $X$ is a chainable continuum by {prf:ref}`lem-union-of-chainable-continua`. By {prf:ref}`thm-pseudo-arc-involution`(1) there is a homeomorphism of $P$ of period two that fixes $p$. Together with the identity of $J$ it is a homeomorphism of $X$ of period two.

(2) Every arc in $X$ is contained in $J$. For if an arc $A\subseteq X$ is not contained in $J$, then $A\setminus J$ is a nonempty open subset of $A$ and contains an arc. This arc is contained in $P$, which is impossible by {prf:ref}`prop-hereditarily-indecomposable`(2). So $J$ is the union of all arcs in $X$, and every homeomorphism $h$ of $X$ maps $J$ onto itself. The point $p$ is the only point of $J$ in the closure of $X\setminus J=P\setminus\{p\}$, because $P$ has no isolated points. So $h(p)=p$. Hence the restriction of $h$ to $J$ preserves the order of $J$ in which $p$ is the least point. If $h$ is periodic, this restriction is the identity, because $h(x)>x$ implies $h^n(x)>x$ for all $n\ge1$, and $h(x)<x$ implies $h^n(x)<x$. So no involution of $X$ has exactly one fixed point, and the last assertion follows from {prf:ref}`thm-involution-from-reflected-chains`.
:::

:::{prf:example} Two pseudo-arcs with a common point
:label: ex-two-pseudo-arcs-with-a-common-point

Let $X$ be a metrizable space that is the union of two pseudo-arcs $P_1$ and $P_2$ with $P_1\cap P_2=\{p\}$, and let $n\ge2$. The space $X$ is a chainable continuum that is not hereditarily indecomposable. It has a homeomorphism of period $2n$ whose only fixed point is $p$ and for which all other orbits have $2n$ points.
:::

:::{prf:proof}
By {prf:ref}`thm-hereditarily-indecomposable-end-points`(1) and {prf:ref}`lem-union-of-chainable-continua` the space $X$ is a chainable continuum. It is decomposable, because it is the union of two proper subcontinua. By {prf:ref}`cor-pseudo-arc-every-period`(1) there is a homeomorphism $h$ of $P_1$ of period $n$ with $h(p)=p$ for which all orbits except $\{p\}$ have $n$ points. By {prf:ref}`thm-pseudo-arc-unique` and {prf:ref}`thm-pseudo-arc-homogeneous`(1) there is a homeomorphism $g\colon P_1\to P_2$ with $g(p)=p$. Let $k\colon X\to X$ be equal to $g\circ h$ on $P_1$ and to $g^{-1}$ on $P_2$. This is a homeomorphism that exchanges $P_1$ and $P_2$. Its square is equal to $h$ on $P_1$ and to $g\circ h\circ g^{-1}$ on $P_2$. Let $x\in X\setminus\{p\}$. The points $k^i(x)$ for even $i$ belong to one of the sets $P_1\setminus\{p\}$ and $P_2\setminus\{p\}$, and those for odd $i$ belong to the other. So the orbit of $x$ under $k$ has $2n$ points, and $k$ has period $2n$.
:::

(sec-sequence-of-arcs-and-pseudo-arcs)=
## A sequence of arcs and pseudo-arcs

The next example is a chainable continuum that is composed of infinitely many arcs and pseudo-arcs in such a way that every homeomorphism fixes infinitely many points. Composants are defined in {prf:ref}`def-composant`.

:::{prf:example} Arcs and pseudo-arcs that converge to a point
:label: ex-arcs-and-pseudo-arcs-converging-to-a-point

Let $X$ be a compact metrizable space, $o\in X$ a point, $x_1,x_2,\dots$ different points of $X\setminus\{o\}$, and $A_1,A_2,\dots$ subspaces of $X\setminus\{o\}$ with the following properties.

- (a) If $i$ is odd, $A_i$ is an arc with the end points $x_i$ and $x_{i+1}$. If $i$ is even, $A_i$ is a pseudo-arc, and $x_i$ and $x_{i+1}$ belong to different composants of $A_i$.
- (b) $A_i\cap A_{i+1}=\{x_{i+1}\}$ for all $i$, and $A_i\cap A_j=\emptyset$ for $|i-j|\ge2$.
- (c) $X=\{o\}\cup\bigcup_{i\ge1}A_i$, and every neighbourhood of $o$ contains all but finitely many of the sets $A_i$.

Such a space exists, and every such space $X$ has the following properties.

1. The space $X$ is a chainable continuum.
2. Every homeomorphism $h\colon X\to X$ satisfies $h(A_i)=A_i$ and $h(x_i)=x_i$ for all $i\ge1$, and $h(o)=o$.
3. The continuum $X$ has no reflected sequence of chains in a complete metric space, and none whose links all meet $X$.
:::

:::{prf:proof}
*Existence.* For odd $i$ let $B_i=I$, $s_i=0$, and $e_i=1$. For even $i$ let $B_i$ be a pseudo-arc and let $s_i$ and $e_i$ be points of different composants of $B_i$ ({prf:ref}`thm-composants`(2)). The product $\prod_{i\ge1}B_i$ is compact and metrizable ({prf:ref}`thm-tychonoff` and {prf:ref}`prop-countable-product-metric`). Let $o=(e_1,e_2,\dots)$, let

$$
A_i=\{(e_1,\dots,e_{i-1},b,s_{i+1},s_{i+2},\dots):b\in B_i\}\qquad(i\ge1),
$$

let $x_i$ be the point of $A_i$ with $b=s_i$, and let $X$ be the union of $\{o\}$ and all sets $A_i$. The set $A_i$ is homeomorphic to $B_i$, and it does not contain $o$, because $s_{i+1}\ne e_{i+1}$. The point of $A_i$ with $b=e_i$ is $x_{i+1}$, and it is the only common point of $A_i$ and $A_{i+1}$. If $j\ge i+2$, the coordinate with the index $i+1$ is $s_{i+1}$ for the points of $A_i$ and $e_{i+1}$ for those of $A_j$, so $A_i\cap A_j=\emptyset$. This proves (a) and (b), and the points $x_i$ are different. All points of $A_i$ agree with $o$ in the first $i-1$ coordinates, so every neighbourhood of $o$ contains all but finitely many of the sets $A_i$. Hence a sequence in $X$ has a subsequence that converges to $o$ or one that is contained in a compact set $A_i$. So $X$ is compact.

For the rest of the proof let $X$ be a space as in the example. For $k\ge1$ let $T_k=\{o\}\cup\bigcup_{i\ge k}A_i$, and for $k\ge2$ let $H_k=A_1\cup\dots\cup A_{k-1}$. The set $H_k$ is compact. By (c) the set $T_k$ is compact as well, because a sequence in $T_k$ has a subsequence that converges to $o$ or one that is contained in a set $A_i$ with $i\ge k$. By (c) we have $H_k\cup T_k=X$, and by (b) we have $H_k\cap T_k=\{x_k\}$.

(1) The sets $H_k$ are connected by (b), and so is their union ({prf:ref}`prop-connected-unions`). This union is dense in $X$ by (c), so $X$ is a continuum. Let $d$ be a metric for $X$ and $\varepsilon>0$. By (c) there is $n\ge1$ such that $T_{n+1}$ has a diameter less than $\frac\varepsilon2$. For $i\le n$ the points $x_i$ and $x_{i+1}$ are opposite end points of $A_i$. This is clear if $A_i$ is an arc, and it is {prf:ref}`thm-hereditarily-indecomposable-end-points`(2) if $A_i$ is a pseudo-arc. So there is a surjective $\frac\varepsilon2$-map $f_i\colon A_i\to[i-1,i]$ with $f_i(x_i)=i-1$ and $f_i(x_{i+1})=i$. Let $f\colon X\to[0,n]$ be equal to $f_i$ on $A_i$ for $i\le n$ and to $n$ on $T_{n+1}$. This is well defined by (b) and continuous by {prf:ref}`prop-pasting`. The fibre of $f$ over an integer $j$ with $1\le j\le n-1$ is the union of a fibre of $f_j$ and a fibre of $f_{j+1}$ that both contain $x_{j+1}$, and the fibre over $n$ is the union of a fibre of $f_n$ and $T_{n+1}$, which both contain $x_{n+1}$. All other fibres are fibres of one map $f_i$. So the fibres have diameters less than $\varepsilon$. Hence $\frac1nf\colon X\to I$ is a surjective $\varepsilon$-map, and $X$ is chainable by {prf:ref}`prop-chainable-epsilon-maps`.

(2) We first show that every nondegenerate indecomposable subcontinuum $C$ of $X$ is contained in a set $A_k$ with $k$ even. Let $k\ge2$. If $x_k\notin C$, then $C$ is contained in $H_k$ or in $T_k$, because it is connected. Let $x_k\in C$. The map $X\to H_k$ that is the identity on $H_k$ and maps $T_k$ to $x_k$ is continuous, and it maps $C$ onto $C\cap H_k$. So $C\cap H_k$ is a continuum, and in the same way $C\cap T_k$ is a continuum. Their union is $C$, so one of them is equal to $C$. Hence $C\subseteq H_k$ or $C\subseteq T_k$ in every case. We have $C\subseteq X=T_1$, and $C$ is not contained in $\bigcap_{k\ge1}T_k=\{o\}$. So there is $k\ge1$ with $C\subseteq T_k$ and $C\not\subseteq T_{k+1}$. Then $C\subseteq T_k\cap H_{k+1}=A_k$. The subcontinua of an arc are arcs and points, so an arc contains no nondegenerate indecomposable continuum, and $k$ is even.

So the sets $A_k$ with $k$ even are the maximal nondegenerate indecomposable subcontinua of $X$. Let $h\colon X\to X$ be a homeomorphism. It permutes these sets. The point $o$ is the only point of $X$ all of whose neighbourhoods meet infinitely many of them, because by (c) every other point has a neighbourhood that is disjoint from all but finitely many. So $h(o)=o$. Therefore $h$ maps the complement $V$ of $\{o\}\cup\bigcup_{k\text{ even}}A_k$ onto itself. The set $V$ is the disjoint union of the sets $V_1=A_1\setminus\{x_2\}$ and $V_i=A_i\setminus\{x_i,x_{i+1}\}$ for odd $i\ge3$. They are connected, and they are open in $X$, because $X\setminus V_1=T_2$ and $X\setminus V_i=H_i\cup T_{i+1}$. So they are the connected components of $V$, and $h$ permutes them. As $A_i$ is the closure of $V_i$, the homeomorphism $h$ also permutes the sets $A_i$ with $i$ odd.

Hence there is a bijection $\sigma$ of the set of positive integers with $h(A_i)=A_{\sigma(i)}$ for all $i$. By (b) two different sets $A_i$ and $A_j$ meet if and only if $|i-j|=1$. So $|i-j|=1$ if and only if $|\sigma(i)-\sigma(j)|=1$. The number $1$ is the only positive integer with exactly one neighbour, so $\sigma(1)=1$. If $\sigma(j)=j$ for all $j\le i$, then $\sigma(i+1)$ is a neighbour of $i$ that is different from $i-1$, so $\sigma(i+1)=i+1$. By induction $\sigma$ is the identity. So $h(A_i)=A_i$ for all $i$, and $h(x_{i+1})=x_{i+1}$ by (b). Finally $h$ maps the end points of the arc $A_1$ to end points and fixes $x_2$, so it fixes $x_1$.

(3) By {prf:ref}`thm-involution-from-reflected-chains`(2) a continuum with a reflected sequence of chains in a complete metric space, or with one whose links all meet it, has a homeomorphism with exactly one fixed point. By (2) the space $X$ has no such homeomorphism.
:::

(sec-invariant-finite-sets)=
## Invariant finite sets

A homeomorphism of a space also acts on the finite subsets of this space. We ask when every connected family of finite sets that is mapped onto itself contains a set that is mapped onto itself.

:::{prf:definition} Spaces of finite subsets
:label: def-finite-subset-hyperspaces

Let $X$ be a compact metrizable space and $n\ge1$. We write

$$
F_n(X)=\{A\subseteq X:1\le|A|\le n\}\qquad\text{and}\qquad[X]^n=\{A\subseteq X:|A|=n\}.
$$

These are subspaces of the space $\mathcal{K}(X)$ of nonempty compact subsets of $X$ with the topology of the Hausdorff metric. For a continuous map $h\colon X\to X$ we write $h(A)$ for the image of $A\in F_n(X)$, which belongs to $F_n(X)$. A set $B\subseteq F_n(X)$ is *invariant* under $h$ if $\{h(A):A\in B\}=B$, and *forward invariant* under $h$ if $h(A)\in B$ for all $A\in B$.
:::

The topology of $F_n(X)$ does not depend on the metric of $X$ ({prf:ref}`thm-hausdorff-vietoris`). The map

$$
q_n\colon X^n\to F_n(X),\qquad q_n(x_1,\dots,x_n)=\{x_1,\dots,x_n\},
$$

is surjective, and it is continuous, because the Hausdorff distance of $\{x_1,\dots,x_n\}$ and $\{y_1,\dots,y_n\}$ is at most $\max_id(x_i,y_i)$. So $F_n(X)$ is compact, and it is a continuum if $X$ is one. The map $x\mapsto\{x\}$ is a homeomorphism from $X$ onto $F_1(X)$. The map $A\mapsto h(A)$ is continuous on $F_n(X)$ by {prf:ref}`prop-hausdorff-metric-maps`(5).

A finite set $A$ with $h(A)=A$ contains with each of its points all images of this point under the iterates of $h$. So a fixed set with at most $n$ points is a union of finite orbits with at most $n$ points in total. This gives obstructions in all continua.

:::{prf:proposition} Invariant families without a fixed set
:label: prop-families-without-fixed-set

Let $X$ be a continuum and $h\colon X\to X$ a continuous surjective map.

1. Suppose that there is a point $a\in X$ with $h^m(a)=a$ for some $m\ge1$ whose orbit $\{h^i(a):i\in\mathbb{N}\}$ has at least three points. For every $n\ge2$ there is an invariant subcontinuum of $F_n(X)$ that contains no $A$ with $h(A)=A$.
2. Suppose that $h$ is an involution and not the identity. For every $n\ge3$ there is an invariant subcontinuum of $F_n(X)$ that contains no $A$ with $h(A)=A$.
:::

:::{prf:proof}
We use the maps $q_n$. Note that $F_j(X)\subseteq F_n(X)$ for $j\le n$.

(1) Let $O$ be the orbit of $a$, so that $h(O)=O$. For $b\in O$ let $B_b=\{\{b,x\}:x\in X\}$. This is the image of $X$ under a continuous map, so it is a subcontinuum of $F_2(X)$. Any two of the sets $B_b$ and $B_{b'}$ have the point $\{b,b'\}$ in common, so the finite union $B$ of these sets is a subcontinuum of $F_2(X)$. As $h$ is surjective, the images of the elements of $B_b$ are exactly the elements of $B_{h(b)}$. So $B$ is invariant. Every element $A$ of $B$ contains a point of $O$. If $h(A)=A$, then $O\subseteq A$, which is impossible, because $A$ has at most two points.

(2) The set $\{x\in X:h(x)\ne x\}$ is open and not empty. It is infinite, because a connected metrizable space with more than one point has no nonempty finite open subset. So there are points $a$, $b$, $c$ with $h(a)\neq a$, $h(b)\ne b$, and $h(c)\ne c$ whose orbits $\{a,h(a)\}$, $\{b,h(b)\}$, and $\{c,h(c)\}$ are pairwise disjoint. The subcontinua

$$
X\times\{b\}\times\{c\},\qquad\{h(a)\}\times X\times\{c\},\qquad\{h(a)\}\times\{h(b)\}\times X
$$

of $X^3$ form a union $E'$ that is connected, because the first and the second contain $(h(a),b,c)$, and the second and the third contain $(h(a),h(b),c)$. It contains $(a,b,c)$ and $(h(a),h(b),h(c))$. Let $E=q_3(E')$ and $h(E)=\{h(A):A\in E\}$. Both sets are subcontinua of $F_3(X)$ that contain $\{a,b,c\}$ and $\{h(a),h(b),h(c)\}$, because $h^2=\mathrm{id}_X$. So $E\cup h(E)$ is a subcontinuum, and it is invariant. Each element of $E$ meets at least two of the three orbits, and so does each element of $h(E)$. So if $A\in E\cup h(E)$ satisfies $h(A)=A$, then $A$ contains two of the orbits and has at least four points, which is impossible.
:::

The remaining case is that of an involution and the space $F_2(P)$. Here every invariant subcontinuum contains a fixed set. The proof uses that the set of fixed points of an involution is connected.

:::{prf:lemma} Maps to the circle
:label: lem-chainable-maps-to-the-circle

Let $X$ be a chainable continuum and $\vartheta\colon X\to\{z\in\mathbb{C}:|z|=1\}$ a continuous map. There is a continuous function $t\colon X\to\mathbb{R}$ with $\vartheta(x)=e^{\pi it(x)}$ for all $x\in X$.
:::

:::{prf:proof}
Let $d$ be a metric for $X$. By {prf:ref}`thm-heine-cantor` there is $\varepsilon>0$ such that $d(x,y)<\varepsilon$ implies $|\vartheta(x)-\vartheta(y)|<1$. Let $(U_1,\dots,U_n)$ be a chain with union $X$ whose links have diameters less than $\varepsilon$. The set of points of the unit circle with a distance less than $1$ from a given point $e^{\pi i\tau}$ is $\{e^{\pi is}:|s-\tau|<\frac13\}$, and $s$ is determined by $e^{\pi is}$ in this set and depends continuously on it. So for every $j$ there is a continuous function $t_j\colon U_j\to\mathbb{R}$ with $\vartheta(x)=e^{\pi it_j(x)}$ on $U_j$ whose values differ by less than $\frac23$. On $U_j\cap U_{j+1}$ the function $t_j-t_{j+1}$ has even integers as values, and its values differ by less than $\frac43$. So it is constant. We add even integers to $t_2,\dots,t_n$, one after the other, such that $t_j=t_{j+1}$ on $U_j\cap U_{j+1}$ for all $j$. As $U_i\cap U_j=\emptyset$ for $|i-j|\ge2$, the functions $t_1,\dots,t_n$ define a continuous function $t$ on $X$.
:::

:::{prf:proposition} Fixed points of involutions of chainable continua
:label: prop-fixed-points-of-involutions

Let $h$ be an involution of a chainable continuum $X$. The set $\mathrm{Fix}(h)$ is a subcontinuum of $X$.
:::

:::{prf:proof}
The set $\mathrm{Fix}(h)$ is closed, and it is not empty by {prf:ref}`thm-chainable-coincidence`. Suppose that it is not connected. Then it is the union of two disjoint nonempty closed sets $A$ and $B$. By {prf:ref}`thm-compact-normal` and {prf:ref}`thm-urysohn-lemma` there is a continuous function $F_0\colon X\to[-1,1]$ with the value $1$ on $A$ and $-1$ on $B$. The function $F=\frac12(F_0+F_0\circ h)$ has the same properties, and $F\circ h=F$. The compact set $D=F^{-1}(\{0\})$ contains no fixed point of $h$. So there is $\varepsilon>0$ with $d(x,h(x))\ge\varepsilon$ for all $x\in D$. The continuum $X$ has more than one point. Let $f\colon X\to I$ be an $\varepsilon$-map ({prf:ref}`prop-chainable-epsilon-maps`), and let $g=f-f\circ h$. Then $g\circ h=-g$, and $g=0$ on $\mathrm{Fix}(h)$. For $x\in D$ we have $g(x)\ne0$, because $f(x)=f(h(x))$ implies $d(x,h(x))<\varepsilon$.

So the function $F+ig$ has no zero, and $\vartheta=\frac{F+ig}{|F+ig|}$ is a continuous map from $X$ to the unit circle. We have $\vartheta=1$ on $A$ and $\vartheta=-1$ on $B$, and $\vartheta(h(x))$ is the complex conjugate of $\vartheta(x)$ for all $x\in X$. Let $t$ be a function as in {prf:ref}`lem-chainable-maps-to-the-circle` for $\vartheta$. Since $\vartheta(x)\vartheta(h(x))=1$, the continuous function $t+t\circ h$ has even integers as values. As $X$ is connected, it is equal to a constant $2k$ with $k\in\mathbb{Z}$. For $x\in\mathrm{Fix}(h)$ this gives $t(x)=k$. So $\vartheta$ has the same value $e^{\pi ik}$ at all points of $A\cup B$, a contradiction.
:::

:::{prf:proposition} Involutions and pairs of points
:label: prop-fixed-pairs-of-involutions

Let $h$ be an involution of a pseudo-arc $P$. Every subcontinuum of $F_2(P)$ that is invariant under $h$ contains an element $A$ with $h(A)=A$.
:::

:::{prf:proof}
Let $B$ be an invariant subcontinuum of $F_2(P)$, and let $Z=q_2^{-1}(B)\subseteq P\times P$. This is a nonempty compact set. Let $p_1$ and $p_2$ be the two projections of $P\times P$ to $P$. The homeomorphisms $s(x,y)=(y,x)$ and $H(x,y)=(h(x),h(y))$ of $P\times P$ commute, and their squares are the identity. As $B$ is invariant, $s(Z)=Z$ and $H(Z)=Z$. It is enough to find a point $(x,y)\in Z$ with $x=h(y)$, because then $h(x)=y$, and $A=\{x,y\}$ satisfies $h(A)=A$.

We use the following consequence of {prf:ref}`thm-chainable-coincidence`. Let $D$ be a continuum and let $u,v\colon D\to P$ be continuous maps with $u(D)\subseteq v(D)$. Then there is $z\in D$ with $u(z)=v(z)$. For the subcontinuum $v(D)$ of $P$ is chainable by {prf:ref}`thm-chainable-permanence`(1), and $v\colon D\to v(D)$ is surjective.

*The case that $Z$ is connected.* As $s(Z)=Z$, we have $p_1(Z)=p_2(Z)$. As $H(Z)=Z$, we have $h(p_2(Z))=p_2(H(Z))=p_2(Z)=p_1(Z)$. So the two maps $p_1$ and $h\circ p_2$ on $Z$ have the same image, and there is $(x,y)\in Z$ with $x=h(y)$.

*The case that $Z$ is not connected.* Let $D$ be a clopen subset of $Z$ with $\emptyset\ne D\ne Z$. Both $D\cup s(D)$ and its complement in $Z$ are closed and mapped onto themselves by $s$. So their images under $q_2$ are closed and disjoint, and the union of these images is the connected set $B$. Hence $D\cup s(D)=Z$. In the same way $D\cap s(D)$ is empty or equal to $Z$. As $D\ne Z$, we have $D\cap s(D)=\emptyset$. This holds for every such set $D$. So $D$ is connected: if $D$ were the union of two disjoint nonempty clopen subsets $D_1$ and $D_2$, then $Z=D_1\cup s(D_1)$ would be disjoint from $D_2$. So $D$ and $s(D)$ are the connected components of $Z$, and $H$ maps $D$ onto $D$ or onto $s(D)$.

If $H(D)=s(D)$, then $h(p_2(D))=p_2(H(D))=p_2(s(D))=p_1(D)$. So $p_1$ and $h\circ p_2$ have the same image on $D$, and there is $(x,y)\in D$ with $x=h(y)$.

Suppose that $H(D)=D$. Then $K_1=p_1(D)$ and $K_2=p_2(D)$ are subcontinua of $P$ with $h(K_1)=K_1$ and $h(K_2)=K_2$. If $K_1\cap K_2\ne\emptyset$, one of them contains the other ({prf:ref}`prop-hereditarily-indecomposable`(1)). As $h(p_2(D))=K_2$, the image of one of the maps $p_1$ and $h\circ p_2$ on $D$ contains the image of the other, and there is $(x,y)\in D$ with $x=h(y)$. Now let $K_1\cap K_2=\emptyset$. The set $\mathrm{Fix}(h)$ is a subcontinuum of $P$ by {prf:ref}`prop-fixed-points-of-involutions`. By {prf:ref}`thm-chainable-coincidence` the restriction of $h$ to $K_1$ has a fixed point, and so has the restriction to $K_2$. So $\mathrm{Fix}(h)$ meets $K_1$, and it is not contained in $K_1$, because it meets $K_2$. Hence $K_1\subseteq\mathrm{Fix}(h)$. In the same way $K_2\subseteq\mathrm{Fix}(h)$. So for every $(x,y)\in D$ both $x$ and $y$ are fixed points of $h$, and $\{x,y\}$ is an element $A$ of $B$ with $h(A)=A$.
:::

:::{prf:theorem} Fixed sets in invariant families
:label: thm-fixed-configurations

Let $h$ be a pointwise periodic homeomorphism of a pseudo-arc $P$, and let $n\ge1$. Every subcontinuum of $F_n(P)$ that is invariant under $h$ contains an element $A$ with $h(A)=A$ if and only if one of the following conditions holds.

- (a) $n=1$.
- (b) $n=2$ and $h^2=\mathrm{id}_P$.
- (c) $n\ge3$ and $h=\mathrm{id}_P$.
:::

:::{prf:proof}
Let $n=1$. An invariant subcontinuum of $F_1(P)$ consists of the sets $\{x\}$ for the points $x$ of a subcontinuum $K$ of $P$ with $h(K)=K$. The continuum $K$ is chainable by {prf:ref}`thm-chainable-permanence`(1), so $h$ has a fixed point in $K$ by {prf:ref}`thm-chainable-coincidence`. In the case (b) the assertion is {prf:ref}`prop-fixed-pairs-of-involutions`, and in the case (c) it is clear.

Suppose that none of the conditions holds. Then $n\ge2$. If $h^2\ne\mathrm{id}_P$, there is a point $a$ with $h^2(a)\ne a$. As $h$ is pointwise periodic, the orbit of $a$ is finite, and it has at least three points. So {prf:ref}`prop-families-without-fixed-set`(1) gives an invariant subcontinuum of $F_n(P)$ without a fixed element. If $h^2=\mathrm{id}_P$, then $n\ge3$ and $h\ne\mathrm{id}_P$, and we use {prf:ref}`prop-families-without-fixed-set`(2).
:::

By {prf:ref}`cor-pseudo-arc-every-period` all cases occur. The proof uses the pointwise periodicity only to find a finite orbit with at least three points if $h^2\ne\mathrm{id}_P$. For continuous maps of the interval the same obstruction occurs.

:::{prf:example} A map of the interval
:label: ex-three-cycle-of-the-interval

There is a continuous surjective map $h\colon I\to I$ such that for every $n\ge2$ the space $F_n(I)$ has a subcontinuum that is invariant under $h$ and contains no $A$ with $h(A)=A$.
:::

:::{prf:proof}
Let $h$ be the map with $h(0)=\frac12$, $h(\frac12)=1$, and $h(1)=0$ that is affine on $[0,\frac12]$ and on $[\frac12,1]$. It is surjective, and the orbit of $0$ has the three points $0$, $\frac12$, and $1$. So we can apply {prf:ref}`prop-families-without-fixed-set`(1).
:::

For families of finite sets that need not be connected, the condition is stronger. It concerns the closed sets that the map maps into themselves, and it does not depend on $n$.

:::{prf:proposition} Closed families of finite sets
:label: prop-closed-families-of-finite-sets

Let $X$ be a compact metrizable space, $h\colon X\to X$ a continuous map, and $n\ge1$. The following two conditions are equivalent.

- (a) Every nonempty closed subset of $F_n(X)$ that is forward invariant under $h$ contains an element $A$ with $h(A)=A$.
- (b) Every nonempty closed set $M\subseteq X$ with $h(M)\subseteq M$ contains a fixed point of $h$.

If they hold, the set $A$ in (a) can be chosen such that all its points are fixed points of $h$.
:::

:::{prf:proof}
Suppose that (a) holds, and let $M\subseteq X$ be nonempty and closed with $h(M)\subseteq M$. The set $\{\{x\}:x\in M\}$ is nonempty, closed, and forward invariant in $F_n(X)$. So $M$ contains a point $x$ with $h(\{x\})=\{x\}$.

Suppose that (b) holds, and let $B\subseteq F_n(X)$ be nonempty, closed, and forward invariant. Let $h^{(n)}$ be the map from $X^n$ to $X^n$ that is equal to $h$ in every coordinate. The set $q_n^{-1}(B)$ is nonempty and compact, and $h^{(n)}$ maps it into itself. By Zorn's lemma ({prf:ref}`thm-zorn-lemma`) and {prf:ref}`prop-compact-intersections` it contains a minimal set $M$ among the nonempty closed sets that $h^{(n)}$ maps into themselves. Let $1\le i\le n$. The projection $M_i\subseteq X$ of $M$ to the coordinate with the index $i$ is a nonempty closed set with $h(M_i)\subseteq M_i$, so it contains a fixed point $x_i$ of $h$. The set of all points of $M$ with the coordinate $x_i$ at the index $i$ is nonempty, closed, and mapped into itself by $h^{(n)}$, so it is equal to $M$. Hence $M=\{(x_1,\dots,x_n)\}$, and $A=\{x_1,\dots,x_n\}$ belongs to $B$ and consists of fixed points of $h$.
:::

For a pointwise periodic homeomorphism $h$ every orbit is a closed set that is mapped into itself. So the condition (b) holds only if $h$ is the identity.

% history

Moise asserted in 1949, without a proof, that the pseudo-arc has a homeomorphism of order two that exchanges the two end points that are given by its construction (p. 58 of {cite}`Moise1949`). A preprint of Lupini posted on Zenodo {cite:p}`LupiniQuasi2026` gives a proof with these chains. Jones constructed in 1963 an involution of the pseudo-arc with exactly one fixed point, by means of chains that are symmetric under the exchange of the two ends (p. 73 of {cite}`Jones1963`). He used it to show that for a pseudo-arc $M$ in the plane and a composant $K$ of $M$ the connected set $M\setminus K$ has a homeomorphism of period two without fixed points. Brechner began in 1969 a systematic study of the periodic homeomorphisms of chainable continua {cite:p}`Brechner1969`. She isolated the condition that the chains refine each other in a pattern that is symmetric under the reversal of the chains, derived an involution with one fixed point from it, and showed that the pseudo-arc satisfies the condition. She also named three chainable continua that do not satisfy it, with at most a brief reason: the closure of the graph of $\sin(1/x)$, an arc attached to a pseudo-arc, and a union of segments and pseudo-arcs that converge to a point ({prf:ref}`ex-incomplete-ambient-space`, {prf:ref}`ex-arc-attached-to-a-pseudo-arc`, and {prf:ref}`ex-arcs-and-pseudo-arcs-converging-to-a-point`). She constructed a chainable continuum with a homeomorphism of period four, and asked whether the pseudo-arc has homeomorphisms of a period greater than two, whether all its homeomorphisms of period two are conjugate, and whether they can have more than one fixed point (pp. 199–201 of {cite}`Brechner1969`). Smith and Young proved in 1979 that a chainable continuum with a homeomorphism of a period greater than two contains an indecomposable continuum with more than one point, and they proved a corresponding theorem for $T$-like continua, where $T$ is a tree with $k$ end points and the period is not the order of a permutation of $k$ elements (p. 223 of {cite}`SmithYoung1979`). They also constructed periodic homeomorphisms of the union of $k$ pseudo-arcs any two of which meet exactly in one and the same point; for $k=2$ their construction gives the period four (pp. 223–224 of {cite}`SmithYoung1979`). A note in their paper reports that Lewis had announced, for every prime number $p$, a homeomorphism of the pseudo-arc of period $p$ (p. 221 of {cite}`SmithYoung1979`).

Lewis answered the question on the periods in 1983. For every $n$ he constructed a chainable continuum with a homeomorphism of period $n$ as the limit of an inverse sequence of unions of $n$ arcs with a common end point, and he obtained such a homeomorphism of the pseudo-arc by the remark that the bonding maps can be made crooked (Corollary 2, p. 83 of {cite}`Lewis1983Periodic`). Lewis also remarked that two copies of this continuum with a common end point have a homeomorphism of period $2n$ (pp. 83–84 of {cite}`Lewis1983Periodic`), for which {prf:ref}`ex-two-pseudo-arcs-with-a-common-point` is the corresponding statement about pseudo-arcs, and that the $p$-adic integers have a nontrivial action on the pseudo-arc (p. 83 of {cite}`Lewis1983Periodic`). The second claim, to which {prf:ref}`cor-pseudo-arc-every-period`(2) corresponds, comes with an indication of the construction and without a proof. In 1985 Lewis extended the construction to inverse limits of finite solvable groups (Theorem 2, p. 228, and p. 235 of {cite}`Lewis1985Compact`), and asked whether every compact group of dimension zero acts effectively on some chainable continuum (p. 235 of {cite}`Lewis1985Compact`). The proof of {prf:ref}`thm-profinite-semifree-actions` given here follows the same idea, but the maps and the use of crookedness are different and are given in full. The result that the action can be chosen with one fixed point for all elements except the identity is stated by Lewis as a property of the construction (p. 226 of {cite}`Lewis1985Compact`), and a preprint of Codenotti and Lupini posted on Zenodo {cite:p}`CodenottiLupiniFixed2026` derives it from the existence of faithful actions.

The other two questions of Brechner were answered by Toledo. As Lewis reports, Toledo constructed for every $n>1$ a homeomorphism of the pseudo-arc of period $n$ whose fixed points form a nondegenerate proper subcontinuum (p. 226 of {cite}`Lewis1985Compact`). Such a homeomorphism is not conjugate to one with exactly one fixed point. In 1984 Toledo showed that every periodic homeomorphism of a tree-like continuum is induced by periodic homeomorphisms of the graphs of an inverse sequence {cite:p}`Toledo1984`, and in 1986 that every action of a compact group on the pseudo-arc is conjugate to actions that move all points as little as desired (Theorem 3.5, p. 565 of {cite}`Toledo1986`). That the set of fixed points of a periodic homeomorphism of a tree-like continuum is a continuum was proved by Fugate and McLean in 1981 (Corollary 1.5, p. 613 of {cite}`FugateMcLean1981`). {prf:ref}`prop-fixed-points-of-involutions` is a special case, for which a direct proof is given here. In the same year Duda showed that the pointwise periodic homeomorphisms of certain chainable continua without small indecomposable subcontinua have at most the period two {cite:p}`Duda1981`. Lewis announced in 1984 that the pseudo-arc has a pointwise periodic homeomorphism that is not periodic (Theorem 4, p. 334 of {cite}`Lewis1984Observations`). The construction is not given there, and a paper of 1985 lists the existence of such a homeomorphism as a question (Question 4, p. 236 of {cite}`Lewis1985Compact`).

{prf:ref}`thm-involution-from-reflected-chains`, the two examples that follow it, and the proofs of {prf:ref}`prop-pseudo-arc-reflected-chains` and {prf:ref}`prop-rectangular-refinement` are from a preprint of Lupini posted on Zenodo {cite:p}`LupiniReflected2026`. It shows that the choice of links in the printed proof of 1969 can fail and that the statement needs a condition on the space that contains the chains, and it supplies the arguments that are missing there, also for the examples. For the union of segments and pseudo-arcs ({prf:ref}`ex-arcs-and-pseudo-arcs-converging-to-a-point`) it also specifies how the pseudo-arcs are joined to the segments, which the description of 1969 leaves open. The symmetric walk is the walk of Bartoš and Kubiś, who trace it to maps considered by Lewis and Minc in 2010 (Construction 2.23 of {cite}`BartosKubis2026`).

Henderson described the pseudo-arc in 1964 as the limit of an inverse sequence with one bonding map $f\colon I\to I$, which satisfies $f(x)<x$ for $0<x<1$ {cite:p}`Henderson1964`. A preprint of Codenotti and Lupini posted on Zenodo notes that the homeomorphism $(x_0,x_1,\dots)\mapsto(f(x_0),x_0,x_1,\dots)$ of this limit has exactly two fixed points, $(0,0,\dots)$ and $(1,1,\dots)$, that they belong to different composants, and that its iterates converge to the first and the iterates of its inverse to the second, uniformly on the compact sets that do not contain the other fixed point (§3.1 of {cite}`CodenottiLupiniGenerators2026`). So it is a north-south homeomorphism. The construction by maps that commute with a translation is from the same preprint, where these homeomorphisms are used to find two generators of a dense subgroup of the homeomorphism group.

In a collection of problems of 2018 Boroński asked whether for a continuous map $h$ of an arc-like continuum $X$ every subcontinuum of $F_n(X)$ that is invariant under $h$ contains a fixed set (Question 18, p. 288 of {cite}`Boronski2018`). Boroński and Kupka proved in 2020 the corresponding statement for the space of subcontinua of $X$ (Theorem 3.1 of {cite}`BoronskiKupka2020`), and report that Illanes and Martínez-de-la-Vega have shown that the answer for $F_n(X)$ is negative (footnote 1 of {cite}`BoronskiKupka2020`). For chainable $X$ the space $F_3(X)$ has the fixed point property (Corollary 5, p. 616 of {cite}`Illanes2009`). {prf:ref}`thm-fixed-configurations`, {prf:ref}`prop-closed-families-of-finite-sets`, and the example of the interval are from the preprint of Codenotti and Lupini on invariant finite sets {cite:p}`CodenottiLupiniFixed2026`. It leaves open whether every invariant subcontinuum of $F_2(P)$ contains a fixed set if $h$ is a homeomorphism of the pseudo-arc $P$ that is not an involution and has no finite orbit with more than two points. None of these preprints has been refereed.
