(sec-interval-maps-with-pseudo-arc-inverse-limits)=
# Interval maps whose inverse limit is the pseudo-arc

The inverse limit of a continuous map of $[0,1]$ onto itself is the space of its backward orbits; it is a pseudo-arc if and only if, for every $\varepsilon>0$, some iterate of the map is $\varepsilon$-crooked. Such a map need not have complicated orbits: there are maps with this property whose forward orbits all decrease to a fixed point. Then the forward orbits in the inverse limit converge to fixed points as well, and the map and the homeomorphism that it induces on the pseudo-arc have topological entropy zero. For maps of this kind one can ask which part of the inverse limit has to be examined in order to recognise the pseudo-arc, which sets of fixed points occur, how many of the maps are essentially different, and which homeomorphisms of the plane have their inverse limits as attractors.

This page contains

1. the inverse limit of a single interval map, its shift, and the description of the maps whose inverse limit is a pseudo-arc by crookedness between two values ({prf:ref}`prop-interval-map-inverse-limit`, {prf:ref}`prop-crooked-interval-map`, and {prf:ref}`prop-crookedness-by-values`);
2. the construction of a map $f$ with $f(x)<x$ for $0<x<1$ whose inverse limit is a pseudo-arc, with prescribed values on an interval $[0,c]$, and the proof that no such map is injective or continuously differentiable near the point $1$ ({prf:ref}`thm-crooked-map-below-diagonal` and {prf:ref}`prop-crooked-map-near-one`);
3. the component of the constant thread $1$ in the set of threads $x$ with $x_0\ge t$, the composant of this thread, and the existence of an orbit that tends to $0$ ({prf:ref}`prop-terminal-intervals` and {prf:ref}`prop-attracted-point`);
4. a map $f$ with $f(x)<x$ for $0<x<1$ for which all these components are pseudo-arcs, although the inverse limit contains an arc ({prf:ref}`thm-terminal-components-insufficient`), and criteria that examine all components ({prf:ref}`prop-crookedness-on-components` and {prf:ref}`thm-upper-slice-criterion`);
5. maps that are not conjugate to each other, whose inverse limits are pseudo-arcs and whose shifts are conjugate ({prf:ref}`thm-nonconjugate-crooked-maps`), and maps with a prescribed set of fixed points whose inverse limits are pseudo-arcs ({prf:ref}`prop-finitely-many-fixed-points` and {prf:ref}`thm-prescribed-fixed-points`);
6. the theorem that a continuous map of a compact metrizable space has entropy zero if its recurrent points are fixed ({prf:ref}`thm-recurrent-points-fixed`), the realisation of inverse limits of interval maps as attractors of homeomorphisms of the plane ({prf:ref}`thm-planar-realisation`), and a family of pseudo-arcs in the plane that are such attractors with different sets of fixed points ({prf:ref}`thm-planar-pseudo-arc-attractors`);
7. the inverse limits of piecewise monotone maps, which are never pseudo-arcs, the maps below the diagonal whose inverse limit is an arc ({prf:ref}`thm-piecewise-monotone-arc` and {prf:ref}`thm-arc-below-diagonal`), and an inverse limit that is an infinite chain of continua in which two half-lines approach an arc, with the two end points of the chain ({prf:ref}`ex-chain-of-double-sine-continua` and {prf:ref}`prop-continua-with-two-half-lines`).

Continua are compact connected metrizable spaces ({prf:ref}`def-continuum`), $I$ is the interval $[0,1]$, and $\mathbb{N}$ contains $0$. The $n$th iterate of a map $f$ is $f^n$, where $f^0$ is the identity, and $\operatorname{Fix}(f)$ is the set of fixed points of $f$. The coordinates of a point $x$ of the limit of an inverse sequence are $x_0,x_1,\dots$, and $\pi_n(x)=x_n$ ({prf:ref}`def-inverse-limit-sequence`). For real numbers $x$ and $y$ the phrase *from $x$ to $y$* refers to the interval with the ends $x$ and $y$, traversed in the direction from $x$ to $y$, whichever of the two numbers is larger.

(sec-single-bonding-map)=
## Inverse limits with a single bonding map

:::{prf:definition} Interval map, inverse limit, and shift
:label: def-interval-map-inverse-limit

An *interval map* is a continuous surjective map $f\colon I\to I$. More generally let $J$ be a nonempty compact interval and $f\colon J\to J$ a continuous surjective map. The *inverse limit* of $f$ is the limit of the inverse sequence all of whose spaces are $J$ and all of whose bonding maps are $f$,

$$
X_f=\{(x_0,x_1,x_2,\dots)\in J^{\mathbb{N}}:f(x_{n+1})=x_n\text{ for all }n\in\mathbb{N}\}.
$$

Its points are the *threads* of $f$. The *shift* of $f$ is the map $\sigma_f\colon X_f\to X_f$ with $\sigma_f(x_0,x_1,x_2,\dots)=(f(x_0),x_0,x_1,\dots)$. For $t\in\operatorname{Fix}(f)$ the sequence $\mathbf{t}=(t,t,t,\dots)$ is the *constant thread* at $t$.

Two maps $f\colon X\to X$ and $g\colon Y\to Y$ of topological spaces to themselves are *conjugate* if there is a homeomorphism $h\colon X\to Y$ with $h\circ f=g\circ h$. Such a homeomorphism is a *conjugacy* from $f$ to $g$.
:::

:::{prf:proposition} Properties of the inverse limit
:label: prop-interval-map-inverse-limit

Let $J$ be a nonempty compact interval and $f\colon J\to J$ a continuous surjective map.

1. The space $X_f$ is a chainable continuum, and it is nondegenerate if $J$ has more than one point. The shift $\sigma_f$ is a homeomorphism with the inverse $(x_0,x_1,x_2,\dots)\mapsto(x_1,x_2,x_3,\dots)$, and $\pi_n=\pi_0\circ\sigma_f^{-n}$ for all $n\in\mathbb{N}$.
2. The map $t\mapsto\mathbf{t}$ is a homeomorphism from $\operatorname{Fix}(f)$ onto $\operatorname{Fix}(\sigma_f)$.
3. If $C$ is a subcontinuum of $X_f$, the sets $\pi_n(C)$ are compact intervals with $f(\pi_{n+1}(C))=\pi_n(C)$. Conversely, let $J_0,J_1,\dots$ be nonempty compact intervals in $J$ with $f(J_{n+1})=J_n$ for all $n$. The set $C$ of all threads $x$ with $x_n\in J_n$ for all $n$ is a subcontinuum of $X_f$ with $\pi_n(C)=J_n$ for all $n$.
4. If $A$ and $B$ are closed subsets of $X_f$ with $A\not\subseteq B$, then $\pi_n(A)\not\subseteq\pi_n(B)$ for all but finitely many $n$.
5. For every nonempty compact interval $K\subseteq J$ there is a subcontinuum $C$ of $X_f$ with $\pi_0(C)=K$.
6. If $J'$ is a nonempty compact interval and $g\colon J'\to J'$ is conjugate to $f$, then $\sigma_g$ is conjugate to $\sigma_f$. In particular $X_g$ is homeomorphic to $X_f$.
:::

:::{prf:proof}
(1) If $J$ is a point, so is $X_f$. Otherwise an affine homeomorphism $J\to I$ turns $f$ into an interval map and $X_f$ into its inverse limit, which is a nondegenerate chainable continuum by {prf:ref}`thm-chainable-inverse-limit`(1). The map $\sigma_f$ and the map that omits the first coordinate are continuous, because their components are, and they are inverse to each other. The last equation is clear.

(2) A thread $x$ is fixed by $\sigma_f$ if and only if $x_{n+1}=x_n$ for all $n$ and $f(x_0)=x_0$. The map $t\mapsto\mathbf{t}$ is continuous, and so is its inverse $\pi_0$.

(3) The sets $\pi_n(C)$ are nonempty, compact, and connected, and $f\circ\pi_{n+1}=\pi_n$. The set $C$ of the second claim is the limit of the inverse sequence of the spaces $J_n$ with the restrictions of $f$ as bonding maps, which are surjective. By {prf:ref}`prop-inverse-limit-sequence`(1) and (4) it is a continuum, and its projections to the spaces $J_n$ are surjective.

(4) This is {prf:ref}`prop-inverse-limit-sequence`(2).

(5) It is enough to show that for every nonempty compact interval $K\subseteq J$ there is a compact interval $K'\subseteq J$ with $f(K')=K$. For then we obtain successively intervals $J_0=K,J_1,J_2,\dots$ as in (3). Let $K=[u,v]$. If $u=v$, let $K'$ consist of one point of $f^{-1}(\{u\})$. Otherwise choose $s,s'\in J$ with $f(s)=u$ and $f(s')=v$. Let $y$ be the first point from $s$ to $s'$ with $f(y)=v$, and $x$ the last point from $s$ to $y$ with $f(x)=u$. By the intermediate value theorem ({prf:ref}`thm-intermediate-value-order`) the values of $f$ between $x$ and $y$ lie in $[u,v]$, and all numbers in $[u,v]$ occur. So the interval $K'$ with the ends $x$ and $y$ has the required property.

(6) If $h$ is a conjugacy from $f$ to $g$, then $(x_n)_{n\in\mathbb{N}}\mapsto(h(x_n))_{n\in\mathbb{N}}$ is a homeomorphism from $X_f$ onto $X_g$, and it is a conjugacy from $\sigma_f$ to $\sigma_g$.
:::

Crookedness of a map $I\to I$ ({prf:ref}`def-crooked-map`) is a condition on all pairs of points. It is often convenient to fix two values and to look only at the points at which the map takes values outside the interval between them.

:::{prf:definition} Crookedness between two values
:label: def-crooked-between-values

Let $J$ be a nonempty compact interval, $\varphi\colon J\to\mathbb{R}$ a continuous function, $\varepsilon\ge0$, and let $a$ and $b$ be real numbers with $a<b$. The function $\varphi$ is *$\varepsilon$-crooked between $a$ and $b$* if for all $x,y\in J$ with $\varphi(x)\le a$ and $\varphi(y)\ge b$ there are $u,v\in J$ with

$$
\varphi(u)\ge b-\varepsilon,\qquad\varphi(v)\le a+\varepsilon,\qquad\text{and}\qquad x\le u\le v\le y\quad\text{or}\quad x\ge u\ge v\ge y.
$$

It is *$\varepsilon$-crooked* if it is $\varepsilon$-crooked between $a$ and $b$ for all $a<b$.
:::

For maps $I\to I$ the last notion is that of {prf:ref}`def-crooked-map`. This is part (1) of the following lemma.

:::{prf:lemma} Rules for crookedness between two values
:label: lem-crooked-between-values

Let $J$ be a nonempty compact interval, $\varphi\colon J\to\mathbb{R}$ a continuous function, and $\varepsilon\ge0$.

1. The function $\varphi$ is $\varepsilon$-crooked if and only if for all $x,y\in J$ with $x\le y$ there are $u,v$ with $x\le u\le v\le y$, $|\varphi(u)-\varphi(y)|\le\varepsilon$, and $|\varphi(v)-\varphi(x)|\le\varepsilon$.
2. Let $J'$ be a nonempty compact interval and $\psi\colon J'\to J$ a continuous map. If $\varphi$ is $\varepsilon$-crooked between $a$ and $b$, then so is $\varphi\circ\psi$. In particular the restrictions of $\varphi$ to compact subintervals of $J$ are $\varepsilon$-crooked between $a$ and $b$.
3. Let $\varphi$ be $\varepsilon$-crooked, let $\varepsilon'\ge0$, and let $G\colon\varphi(J)\to\mathbb{R}$ be a continuous function such that $|G(s)-G(t)|\le\varepsilon'$ for all $s,t\in\varphi(J)$ with $|s-t|\le\varepsilon$. Then $G\circ\varphi$ is $\varepsilon'$-crooked.
4. Let $\varphi(J)\subseteq I$ and $\eta>0$, and let $t_1<t_2<\dots<t_k$ be numbers in $I$ with $t_1\le\eta$, $t_k\ge1-\eta$, and $t_{i+1}-t_i\le\eta$ for $1\le i<k$. If $\varphi$ is $\varepsilon$-crooked between $t_i$ and $t_j$ for all $i<j$, then $\varphi$ is $(\varepsilon+2\eta)$-crooked.
:::

:::{prf:proof}
(1) Let $\varphi$ be $\varepsilon$-crooked and $x\le y$. If $\varphi(x)=\varphi(y)$, we take $u=v=x$. Let $\varphi(x)<\varphi(y)$. There are $x\le u\le v\le y$ with $\varphi(u)\ge\varphi(y)-\varepsilon$ and $\varphi(v)\le\varphi(x)+\varepsilon$. If $\varphi(u)>\varphi(y)$, we replace $u$ by a point between $x$ and $u$ with the value $\varphi(y)$. If $\varphi(v)<\varphi(x)$, we replace $v$ by a point between $v$ and $y$ with the value $\varphi(x)$. Then $u$ and $v$ are as required. Let $\varphi(x)>\varphi(y)$. In the same way there are $y\ge u'\ge v'\ge x$ with $|\varphi(u')-\varphi(x)|\le\varepsilon$ and $|\varphi(v')-\varphi(y)|\le\varepsilon$, and we take $u=v'$ and $v=u'$.

Conversely let the condition hold, and let $\varphi(x)\le a<b\le\varphi(y)$. If $x\le y$, the points $u$ and $v$ of the condition satisfy $\varphi(u)\ge b-\varepsilon$ and $\varphi(v)\le a+\varepsilon$. If $x\ge y$, the condition for the pair $y\le x$ gives $y\le u'\le v'\le x$ with $|\varphi(u')-\varphi(x)|\le\varepsilon$ and $|\varphi(v')-\varphi(y)|\le\varepsilon$, and we take $u=v'$ and $v=u'$.

(2) Let $\varphi(\psi(x))\le a$ and $\varphi(\psi(y))\ge b$. From $\psi(x)$ to $\psi(y)$ there are first a point $u'$ and then a point $v'$ with $\varphi(u')\ge b-\varepsilon$ and $\varphi(v')\le a+\varepsilon$. By the intermediate value theorem ({prf:ref}`thm-intermediate-value-order`) there is a point $u$ from $x$ to $y$ with $\psi(u)=u'$, and then a point $v$ from $u$ to $y$ with $\psi(v)=v'$. The last claim is the case of an inclusion.

(3) This follows from (1) with the same points $u$ and $v$.

(4) Let $a<b$, $\varphi(x)\le a$, and $\varphi(y)\ge b$. If $b\le a+2\eta$, we take for $u=v$ a point from $x$ to $y$ with the value $b$. Let $b>a+2\eta$. We have $0\le a$ and $b\le1$. Let $i$ be the least index with $t_i\ge a$. It exists, because $a<b-2\eta<t_k$, and $t_i\le a+\eta$, because $i=1$ or $t_{i-1}<a$. Let $j$ be the greatest index with $t_j\le b$. It exists, because $b>2\eta>t_1$, and $t_j\ge b-\eta$. Hence $t_i<t_j$. As $\varphi(x)\le t_i$ and $\varphi(y)\ge t_j$, there are, from $x$ to $y$, first a point $u$ with $\varphi(u)\ge t_j-\varepsilon\ge b-\varepsilon-\eta$ and then a point $v$ with $\varphi(v)\le t_i+\varepsilon\le a+\varepsilon+\eta$.
:::

:::{prf:definition} Crooked interval map
:label: def-crooked-interval-map

An interval map $f$ is *crooked* if for every $\varepsilon>0$ there is an integer $n\ge1$ such that the iterate $f^n$ is $\varepsilon$-crooked.
:::

If $f^n$ is $\varepsilon$-crooked, so is $f^m=f^n\circ f^{m-n}$ for every $m\ge n$ ({prf:ref}`prop-crooked-maps`(1)). So one may replace “there is” by “for all sufficiently large” in the definition.

:::{prf:proposition} Crooked maps and the pseudo-arc
:label: prop-crooked-interval-map

Let $f$ be an interval map. Its inverse limit $X_f$ is a pseudo-arc if and only if $f$ is crooked. If $g$ is an interval map such that $X_g$ is homeomorphic to $X_f$, in particular if $g$ or $\sigma_g$ is conjugate to $f$ or $\sigma_f$, respectively, then $g$ is crooked if and only if $f$ is crooked.
:::

:::{prf:proof}
By {prf:ref}`prop-interval-map-inverse-limit`(1) the space $X_f$ is a nondegenerate chainable continuum. So it is a pseudo-arc if and only if it is hereditarily indecomposable. By {prf:ref}`thm-crooked-inverse-limit` this holds if and only if for every $\varepsilon>0$ there is $k\ge0$ such that $f^k$ is $\varepsilon$-crooked. If $k=0$ has this property, so has $k=1$ by {prf:ref}`prop-crooked-maps`(1). The second claim follows from the first one and {prf:ref}`prop-interval-map-inverse-limit`(6).
:::

:::{prf:proposition} Crookedness tested on pairs of values
:label: prop-crookedness-by-values

1. Let $(J_n,\varphi_n)_{n\in\mathbb{N}}$ be an inverse sequence of nondegenerate compact intervals with surjective bonding maps, and for every $n$ let $D_n$ be a dense subset of the interior of $J_n$. The limit of the inverse sequence is hereditarily indecomposable if and only if for all $n\in\mathbb{N}$, all $a,b\in D_n$ with $a<b$, and all $\varepsilon>0$ there is $m\ge n$ such that $\varphi_{n,m}$ is $\varepsilon$-crooked between $a$ and $b$.
2. Let $f$ be an interval map and $D$ a dense subset of $(0,1)$. Then $f$ is crooked if and only if for all $a,b\in D$ with $a<b$ and all $\varepsilon>0$ there is $n\ge1$ such that $f^n$ is $\varepsilon$-crooked between $a$ and $b$.
:::

:::{prf:proof}
(1) Let $h_n\colon J_n\to I$ be the increasing affine homeomorphism, and let $\psi_n=h_n\circ\varphi_n\circ h_{n+1}^{-1}$. The maps $h_n$ define a homeomorphism from the limit of the given sequence onto the limit of $(I,\psi_n)_{n\in\mathbb{N}}$, and $\psi_{n,m}=h_n\circ\varphi_{n,m}\circ h_m^{-1}$. If $\lambda_n$ is the length of $J_n$, then $\varphi_{n,m}$ is $\varepsilon$-crooked between $a$ and $b$ if and only if $\psi_{n,m}$ is $\varepsilon/\lambda_n$-crooked between $h_n(a)$ and $h_n(b)$. So we may assume that $J_n=I$ for all $n$.

If the limit is hereditarily indecomposable, the condition holds by {prf:ref}`thm-crooked-inverse-limit` and {prf:ref}`lem-crooked-between-values`(1). Conversely let the condition hold, and let $n\in\mathbb{N}$ and $\varepsilon>0$. Choose numbers $t_1<\dots<t_k$ in $D_n$ as in {prf:ref}`lem-crooked-between-values`(4) for $\eta=\varepsilon/4$. For $i<j$ there is $m_{ij}\ge n$ such that $\varphi_{n,m_{ij}}$ is $\varepsilon/2$-crooked between $t_i$ and $t_j$. Let $m$ be the greatest of these numbers. By {prf:ref}`lem-crooked-between-values`(2) the map $\varphi_{n,m}=\varphi_{n,m_{ij}}\circ\varphi_{m_{ij},m}$ is $\varepsilon/2$-crooked between $t_i$ and $t_j$ for all $i<j$. So it is $\varepsilon$-crooked by {prf:ref}`lem-crooked-between-values`(4), and {prf:ref}`thm-crooked-inverse-limit` applies.

(2) If $f$ is crooked, the condition holds by {prf:ref}`lem-crooked-between-values`(1). If the condition holds, then (1), applied with $J_n=I$, $\varphi_n=f$, and $D_n=D$, shows that $X_f$ is hereditarily indecomposable. So it is a pseudo-arc by {prf:ref}`prop-interval-map-inverse-limit`(1), and $f$ is crooked by {prf:ref}`prop-crooked-interval-map`.
:::

The maps in which every orbit is monotone are those whose graph lies on one side of the diagonal.

:::{prf:definition} Maps below the diagonal
:label: def-map-below-diagonal

An interval map $f$ is *below the diagonal* if $f(x)\le x$ for all $x\in I$, and *$0$-attracted* if $f(x)<x$ for all $x\in(0,1)$. It is *above the diagonal* if $f(x)\ge x$ for all $x\in I$, and *$1$-attracted* if $f(x)>x$ for all $x\in(0,1)$.
:::

By continuity a $0$-attracted map is below the diagonal. The reflection $x\mapsto1-x$ is a conjugacy between an interval map $f$ and the map $x\mapsto1-f(1-x)$. It exchanges the maps below and above the diagonal, and the $0$-attracted and $1$-attracted maps. So every statement about maps below the diagonal gives one about maps above the diagonal, in which $0$ and $1$ are exchanged, and only the former are formulated.

:::{prf:lemma} Orbits and threads of maps below the diagonal
:label: lem-maps-below-diagonal

Let $f$ be an interval map below the diagonal.

1. We have $f(0)=0$ and $f^{-1}(\{1\})=\{1\}$. For every $x\in I$ the sequence $(f^n(x))_{n\in\mathbb{N}}$ is decreasing and converges to a fixed point of $f$. For every $x\in X_f$ the sequence $(x_n)_{n\in\mathbb{N}}$ is increasing and converges to a fixed point of $f$, and $\sigma_f^n(x)$ converges for $n\to\infty$ to the constant thread at $\lim_{n\to\infty}f^n(x_0)$.
2. Let $f$ be $0$-attracted. Then $\operatorname{Fix}(f)=\{0,1\}$. For every $r\in[0,1)$ the maximum of $f^n$ on $[0,r]$ tends to $0$ for $n\to\infty$. Every thread $x\ne\mathbf{0}$ satisfies $\lim_{n\to\infty}x_n=1$.
:::

:::{prf:proof}
(1) As $0\le f(0)\le0$, we have $f(0)=0$. There is $x$ with $f(x)=1$, and $x\ge f(x)$ shows that only $x=1$ has this property. Monotone bounded sequences converge, and if $f^n(x)\to t$, then $f(t)=t$ by continuity. For a thread $x$ we have $x_n=f(x_{n+1})\le x_{n+1}$, and the limit of $(x_n)$ is a fixed point, again by continuity. For $n\ge j$ the coordinate of $\sigma_f^n(x)$ with the index $j$ is $f^{n-j}(x_0)$, which converges to $\lim_{n\to\infty}f^n(x_0)$.

(2) The first claim is clear. For $s\in[0,r]$ let $M(s)$ be the maximum of $f$ on $[0,s]$. The function $M$ is continuous and increasing, $M(0)=0$, and $M(s)<s$ for $s>0$. By induction $f^n([0,r])\subseteq[0,M^n(r)]$. The decreasing sequence $M^n(r)$ converges to a number $s\in[0,r]$ with $M(s)=s$, so to $0$. Let $x\ne\mathbf{0}$ be a thread. Then $x_n>0$ for some $n$, so the limit of the increasing sequence $(x_n)$ is a positive fixed point.
:::

(sec-crooked-map-below-diagonal)=
## A crooked map below the diagonal

There are crooked maps that are $0$-attracted. They arise from a map whose graph is a straight line near $1$ by the insertion of infinitely many notches, which accumulate only at the point $1$. A notch is an interval on which the map, instead of increasing, first decreases and then increases. If the map takes the values $a$ and $b$ in this order on the way through an interval, a notch in a suitable place makes a later iterate take the values $b$ and $a$ in between. As the notches are placed near $1$, they do not change the map on the interval where its first iterates have been determined. The theorem includes a freedom that is used below: the map can be prescribed on an interval $[0,c]$.

:::{prf:theorem} Crooked maps below the diagonal
:label: thm-crooked-map-below-diagonal

1. There is a crooked $0$-attracted interval map.
2. Let $0<c<1$, and let $g\colon[0,c]\to[0,1)$ be a continuous map with $g(0)=0$ and $g(x)<x$ for $0<x\le c$. There is a crooked $0$-attracted interval map $f$ with $f(x)=g(x)$ for $0\le x\le c$ such that for every $r\in(c,1)$ the interval $[c,r]$ is a union of finitely many intervals on which $f$ is affine. In particular there is such a map with $f(x)=x/2$ for $0\le x\le\frac12$.
:::

:::{prf:proof}
Item (1) follows from item (2), and the last claim is the case $c=\frac12$ and $g(x)=x/2$. So let $c$ and $g$ be as in (2).

*The stages.* Let $\ell\colon[c,1]\to[g(c),1]$ be the increasing affine homeomorphism. We have $\ell(x)<x$ for $x<1$. Let $(a_j,b_j,\varepsilon_j)_{j\ge1}$ be an enumeration of all triples of rational numbers with $0<a_j<b_j<1$ and $\varepsilon_j>0$. Starting with $c_0=c$ and $f=g$ on $[0,c]$, we construct numbers $c_0<c_1<c_2<\dots$ with $c_j>1-\frac1j$ for $j\ge1$ and successive continuous extensions of $f$ to the intervals $[0,c_j]$ such that for $j\ge1$

- (a) $f(x)<x$ and $\ell(c_{j-1})\le f(x)\le\ell(x)$ for $c_{j-1}\le x\le c_j$, and $f(c_j)=\ell(c_j)$;
- (b) $[c_{j-1},c_j]$ is a union of finitely many intervals on which $f$ is affine.

Then we put $f(1)=1$. By (a) the map $f$ is continuous at $1$, because $\ell(c_{j-1})\to1$. So $f$ is a $0$-attracted interval map. Stage $j$ will ensure that some iterate of $f$ is $\varepsilon_j$-crooked between $a_j$ and $b_j$, whatever is done at the later stages. By {prf:ref}`prop-crookedness-by-values`(2) this proves the theorem.

*Stage $j$.* Let $s=c_{j-1}$, $a=a_j$, $b=b_j$, and $\varepsilon=\varepsilon_j$. Let $f_0\colon I\to I$ be the map that is equal to the given map $f$ on $[0,s]$ and to $\ell$ on $[s,1]$. It is a $0$-attracted interval map. By {prf:ref}`lem-maps-below-diagonal`(2) there is $n\ge2$ such that $f_0^{n-1}(x)<a$ for all $x\in[0,s]$. We fix such a number $n$. If $h$ is an interval map below the diagonal that is equal to $f_0$ on $[0,s]$, then also $h^{n-1}<a$ on $[0,s]$, because the orbits of the points of $[0,s]$ do not leave $[0,s]$. In the same way, if two maps below the diagonal are equal on an interval $[0,z]$, their iterates are equal on $[0,z]$. This is used repeatedly.

For $i\ge1$ let $\lambda_i=b$ and $\lambda'_i=a$ if $i$ is odd, and $\lambda_i=a$ and $\lambda'_i=b$ if $i$ is even. Let $z_0=q_0=s$. Suppose that for some $i\ge1$ a $0$-attracted interval map $f_{i-1}$ and points $s\le z_{i-1}\le q_{i-1}<1$ have been constructed such that $f_{i-1}=f_0$ on $[0,s]$, $f_{i-1}=\ell$ on $[q_{i-1},1]$, and, for $i\ge2$, $f_{i-1}^{n-1}(z_{i-1})=\lambda_{i-1}$ and $q_{i-1}=\ell^{-1}(z_{i-1})$. Let $T_{i-1}=f_{i-1}^{n-1}$. If $T_{i-1}$ does not take the value $\lambda_i$ on $[z_{i-1},1]$, the stage is complete, and we put $m=i-1$. This happens only if $i$ is even, since $T_{i-1}(z_{i-1})\le a$ for odd $i$ and $T_{i-1}(1)=1$. Otherwise let

$$
\begin{aligned}
z_i&=\min\{x\in[z_{i-1},1]:T_{i-1}(x)=\lambda_i\},\\
l_i&=\max\{x\in[z_{i-1},z_i]:T_{i-1}(x)=\lambda'_i\}.
\end{aligned}
$$

The point $l_i$ exists: for even $i$ we have $T_{i-1}(z_{i-1})=b$, and for odd $i$ we have $T_{i-1}(z_{i-1})\le a<b=T_{i-1}(z_i)$. So $z_{i-1}\le l_i<z_i<1$, the values of $T_{i-1}$ on $(l_i,z_i)$ lie strictly between $a$ and $b$, and $l_1>s$, because $T_0(s)<a$. As $\ell^{-1}(z_i)>z_i$, we can choose $\delta_i>0$ so small that $l_i+\delta_i<z_i-\delta_i$, that $p_i=\ell^{-1}(z_i-\delta_i)$ is greater than $z_i$, and that

$$
\begin{aligned}
|T_{i-1}(x)-\lambda_i|&\le\varepsilon&&\text{for }z_i-\delta_i\le x\le z_i,\\
|T_{i-1}(x)-\lambda'_i|&\le\varepsilon&&\text{for }l_i\le x\le l_i+\delta_i.
\end{aligned}
$$

Let $q_i=\ell^{-1}(z_i)$, $N_i=[p_i,q_i]$, and let $r_i$ be the midpoint of $N_i$. We have $p_i>q_{i-1}$: for $i=1$ because $p_1>z_1>s$, and for $i\ge2$ because $z_i-\delta_i>l_i\ge z_{i-1}$. So $f_{i-1}=\ell$ on $N_i$. Let $f_i$ be equal to $f_{i-1}$ outside the *notch* $N_i$, and let it be affine on $[p_i,r_i]$ and on $[r_i,q_i]$ with

$$
f_i(p_i)=z_i-\delta_i,\qquad f_i(r_i)=l_i+\delta_i,\qquad f_i(q_i)=z_i.
$$

This map is continuous. Its values on $N_i$ lie in $[l_i+\delta_i,z_i]$, so they are smaller than $p_i$, and they are at most $\ell$. So $f_i$ is a $0$-attracted interval map, and $f_i=f_{i-1}$ on $[0,p_i]\supseteq[0,z_i]$. Hence $f_i^{n-1}(z_i)=T_{i-1}(z_i)=\lambda_i$, and the next step can begin.

*The stage is complete after finitely many steps.* Suppose that it is not. The sequence $(z_i)$ is increasing, with a limit $z_*\le1$. The notches are pairwise disjoint, and they accumulate only at $q_*=\ell^{-1}(z_*)$. Let $f_*$ be equal to $f_i$ on $N_i$ for every $i\ge1$, and to $f_0$ outside the notches. The values of $f_*$ on $N_i$ lie in $[z_{i-1},z_i]$, so they converge to $z_*=\ell(q_*)$. Hence $f_*$ is continuous. It is below the diagonal and equal to $f_{i-1}$ on $[0,z_i]$, so $f_*^{n-1}(z_i)=\lambda_i$ for all $i\ge1$. These numbers converge to $f_*^{n-1}(z_*)$ by continuity, but they are alternately $b$ and $a$. This is a contradiction.

So there is an odd number $m$ such that $T_m=f_m^{n-1}$ does not take the value $a$ on $[z_m,1]$, and therefore $T_m>a$ there. We choose $c_j$ with $q_m<c_j<1$ and $c_j>1-\frac1j$ and put $f=f_m$ on $[0,c_j]$. Conditions (a) and (b) hold, because the values of $f_m$ on the notches are at least $s$.

*The iterate.* Let $f$ be the map that is obtained after all stages. We show that $f^n$ is $\varepsilon$-crooked between $a$ and $b$. Let $F=f^{n-1}$. The map $f$ is equal to $f_m$ on $[0,c_j]$ and to $f_{i-1}$ on $[0,z_i]$ for $1\le i\le m$. So $F=T_{i-1}$ on $[0,z_i]$, and in particular $F<a$ on $[0,s]$ and $F(z_i)=\lambda_i$. By (a), $f\ge\ell(c_j)>z_m$ on $[c_j,1]$.

We have $F>a$ on $[z_m,1]$. To prove this let $x\in[z_m,1]$. If none of the points $x,f(x),\dots,f^{n-1}(x)$ lies in $[0,c_j]$, then $F(x)>c_j>z_m\ge F(z_m)=b$. Otherwise let $y=f^k(x)$ be the first of them in $[0,c_j]$. Then $y\ge z_m$: this is clear for $k=0$, and for $k\ge1$ the point $y$ is a value of $f$ on $[c_j,1]$. So $F(x)=f^{n-1-k}(y)\ge f^{n-1}(y)=T_m(y)>a$.

A *crossing* of $F$ is an interval $[u,v]$ with $\{F(u),F(v)\}=\{a,b\}$ and $a<F<b$ on $(u,v)$. Every crossing of $F$ is one of the intervals $[l_i,z_i]$ with $1\le i\le m$. Indeed, it is disjoint from $[0,s]$, one of its ends is smaller than $z_m$, and no $z_i$ with $1\le i\le m$ lies in its interior. So it is contained in $[z_{i-1},z_i]$ for some $i\le m$. By the choice of $z_i$ this is the only point of $[z_{i-1},z_i]$ at which $F$ has the value $\lambda_i$. So $z_i$ is an end of the crossing, and the other end is the last point of $[z_{i-1},z_i]$ with the value $\lambda'_i$, that is, $l_i$.

For $1\le i\le m$ we have $f^{-1}(\{z_i\})=\{q_i\}$ and $f>z_i$ on $(q_i,1]$. To see this, note that $f(x)<x\le z_i$ for $0<x\le z_i$, and $f(x)\le\ell(x)<z_i$ for $z_i<x<q_i$. On $(q_i,1]$ the map $f$ has values $\ell(x)>z_i$, or values on a notch $N_k$ with $i<k\le m$, which are at least $l_k+\delta_k>z_{k-1}\ge z_i$, or values on $[c_j,1]$, which are greater than $z_m$.

Now let $x,y\in I$ with $f^n(x)\le a$ and $f^n(y)\ge b$. Let $y'$ be the first point from $x$ to $y$ with $f^n(y')=b$, and let $x'$ be the last point from $x$ to $y'$ with $f^n(x')=a$. Then $f^n$ takes values strictly between $a$ and $b$ between $x'$ and $y'$. Let $K$ be the interval with the ends $x'$ and $y'$. As $f^n=F\circ f$, the values of $F$ lie strictly between $a$ and $b$ on the image of the interior of $K$. So the interval between $f(x')$ and $f(y')$ is a crossing of $F$, and it is equal to $[l_i,z_i]$ for some $i\le m$. If $f$ took a value outside $[l_i,z_i]$ on $K$, then it would take the value $l_i$ or $z_i$ in the interior of $K$, by the intermediate value theorem, and $F$ has the values $a$ and $b$ there. So $f(K)=[l_i,z_i]$. By the last paragraph $K=[w,q_i]$ for a point $w$ with $f(w)=l_i$. As $f>l_i$ on $N_i$, we have $w<p_i$. So $N_i\subseteq K$, and

$$
|f^n(p_i)-\lambda_i|=|T_{i-1}(z_i-\delta_i)-\lambda_i|\le\varepsilon,\qquad|f^n(r_i)-\lambda'_i|=|T_{i-1}(l_i+\delta_i)-\lambda'_i|\le\varepsilon.
$$

If $\lambda_i=b$, then $f^n(q_i)=b$, so $y'=q_i$ and $x'=w$, and the points $u=p_i$ and $v=r_i$ satisfy $x'\le u\le v\le y'$, $f^n(u)\ge b-\varepsilon$, and $f^n(v)\le a+\varepsilon$. If $\lambda_i=a$, then $x'=q_i$ and $y'=w$, and the points $u=r_i$ and $v=p_i$ satisfy $x'\ge u\ge v\ge y'$, $f^n(u)\ge b-\varepsilon$, and $f^n(v)\le a+\varepsilon$.
:::

Near the point $1$ a crooked map below the diagonal cannot be as simple as $x\mapsto x^2$, and it cannot be continuously differentiable there. It can be differentiable at the point $1$ itself.

:::{prf:proposition} Behaviour near the end point and fixed points
:label: prop-crooked-map-near-one

Let $f$ be a crooked interval map below the diagonal.

1. For every $r\in[0,1)$ the map $f$ is not injective on $[r,1]$, and it is not continuously differentiable on $[r,1]$.
2. The set $\operatorname{Fix}(f)$ is nowhere dense in $I$.
3. There is an increasing homeomorphism $h\colon I\to I$ such that the map $g=h\circ f\circ h^{-1}$ is differentiable at $1$ with $g'(1)=1$. The map $g$ is again a crooked interval map below the diagonal, and it is $0$-attracted if $f$ is.
:::

:::{prf:proof}
By {prf:ref}`prop-crooked-interval-map` the space $X_f$ is a pseudo-arc. So no subspace of it is an arc ({prf:ref}`prop-hereditarily-indecomposable`(2)).

(1) Suppose that $f$ is injective on $[r,1]$ and $r<1$. As $f(1)=1$ is the greatest value, $f$ is increasing on $[r,1]$, and it maps $[r,1]$ onto $[f(r),1]\supseteq[r,1]$. Let $g\colon[r,1]\to[r,1]$ be the map that assigns to $t$ the point of $[r,1]$ with $f(g(t))=t$. It is continuous. The map $t\mapsto(t,g(t),g^2(t),\dots)$ from $[r,1]$ to $X_f$ is continuous and injective. So its image is an arc, a contradiction. If $f$ is continuously differentiable on $[r,1]$, then $f'(1)\ge1$, because $1-f(x)\ge1-x$ for all $x$. Hence $f'>0$ on an interval $[r',1]$ with $r\le r'<1$. By the mean value theorem ({prf:ref}`thm-mean-value`) $f$ is injective there, a contradiction.

(2) The set $\operatorname{Fix}(f)$ is closed. If it is not nowhere dense, it contains an interval $[a,b]$ with $a<b$. The constant threads at the points of $[a,b]$ form an arc, a contradiction.

(3) We choose numbers $0=x_0<x_1<x_2<\dots$ in $[0,1)$ with $x_k\ge1-\frac1k$ and $f(x)>x_{k-1}$ for $x_k\le x\le1$ and $k\ge1$. If $x_{k-1}$ is given, the closed set of all $x\in I$ with $f(x)\le x_{k-1}$ does not contain $1$, so all sufficiently large numbers $x_k<1$ are suitable. Let $y_k=\frac k{k+1}$. There is an increasing homeomorphism $h\colon I\to I$ with $h(x_k)=y_k$ for all $k$ that is affine on every interval $[x_k,x_{k+1}]$. Let $g=h\circ f\circ h^{-1}$. Since $h$ is increasing, $g$ is below the diagonal, and it is $0$-attracted if $f$ is. It is crooked by {prf:ref}`prop-crooked-interval-map`. Let $k\ge1$ and $y_k\le y\le y_{k+1}$. Then $h^{-1}(y)\ge x_k$, so $f(h^{-1}(y))>x_{k-1}$ and $g(y)>y_{k-1}$. Hence

$$
1\le\frac{1-g(y)}{1-y}\le\frac{1-y_{k-1}}{1-y_{k+1}}=\frac{k+2}k .
$$

For $y\to1$ we have $k\to\infty$, and the quotient tends to $1$. So $g$ is differentiable at $1$ with $g'(1)=1$.
:::

(sec-terminal-intervals)=
## Terminal intervals and attracted points

Subcontinua of the inverse limit can be found by fixing a lower bound for the first coordinate. For a map below the diagonal this bound then holds for all coordinates.

:::{prf:definition} Upper slices
:label: def-upper-slice

Let $f$ be an interval map and $0<t<1$. The *upper slice* of $X_f$ at $t$ is the closed set $\{x\in X_f:x_0\ge t\}$. If $f$ is below the diagonal, the upper slice contains the constant thread $\mathbf{1}$. Its connected component that contains $\mathbf{1}$ is the *terminal component* at $t$ and is denoted by $P_t(f)$.
:::

:::{prf:proposition} Terminal components and the composant of the thread at the end
:label: prop-terminal-intervals

Let $f$ be an interval map below the diagonal and $0<t<1$. Let $T_0=[t,1]$, and for $n\in\mathbb{N}$ let $T_{n+1}$ be the connected component of $f^{-1}(T_n)$ that contains $1$.

1. For every $n$ the set $T_n$ is the connected component of $\{y\in I:f^n(y)\ge t\}$ that contains $1$. It is an interval $[\tau_n,1]$ with $0<\tau_n<1$, and $f(\tau_{n+1})=\tau_n$ and $f(T_{n+1})=T_n$.
2. We have $P_t(f)=\{x\in X_f:x_n\in T_n\text{ for all }n\in\mathbb{N}\}$ and $\pi_n(P_t(f))=T_n$ for all $n$.
3. The composant of $\mathbf{1}$ in $X_f$ is the union of the sets $\sigma_f^k(P_r(f))$ with $k\in\mathbb{N}$ and $0<r<1$. It is the union of the sets $P_r(f)$ with $0<r<1$ if and only if $f^{-1}(\{0\})=\{0\}$.
4. Let $f$ be $0$-attracted. Then $\tau_n\to1$ for $n\to\infty$. For every $r\in(0,1)$ there is $k\in\mathbb{N}$ with $\sigma_f^{-k}(P_r(f))\subseteq P_t(f)$. If $P_t(f)$ is a pseudo-arc, then $P_r(f)$ is a pseudo-arc for every $r\in(0,1)$.
:::

:::{prf:proof}
(1) Let $T'_n$ be the component of $\{f^n\ge t\}$ that contains $1$. It is a compact interval $[\tau_n,1]$. As $f^n$ is continuous with $f^n(0)=0$ and $f^n(1)=1$, we have $0<\tau_n<1$. The set $f(T'_{n+1})$ is connected, contains $1$, and is contained in $\{f^n\ge t\}$. So $f(T'_{n+1})\subseteq T'_n$, and $T'_{n+1}$ is contained in the component of $f^{-1}(T'_n)$ that contains $1$. This component is mapped into $[t,1]$ by $f^{n+1}$, so it is contained in $T'_{n+1}$. By induction $T'_n=T_n$ for all $n$. If $f(\tau_{n+1})>\tau_n$, then $f\ge\tau_n$ on a neighbourhood of $\tau_{n+1}$, which contradicts the definition of $T_{n+1}$. So $f(\tau_{n+1})=\tau_n$, and $f(T_{n+1})$ is an interval that contains $\tau_n$ and $1$ and is contained in $T_n$.

(2) Let $Q$ be the set on the right-hand side. By (1) and {prf:ref}`prop-interval-map-inverse-limit`(3) it is a subcontinuum with $\pi_n(Q)=T_n$ for all $n$. It contains $\mathbf{1}$ and is contained in the upper slice at $t$. So $Q\subseteq P_t(f)$. Conversely $\pi_n(P_t(f))$ is connected and contains $1$, and $f^n(\pi_n(P_t(f)))=\pi_0(P_t(f))\subseteq[t,1]$. Hence $\pi_n(P_t(f))\subseteq T_n$.

(3) By (2) the sets $\sigma_f^k(P_r(f))$ are proper subcontinua of $X_f$, and they contain $\mathbf{1}$. Let $C$ be a proper subcontinuum that contains $\mathbf{1}$. By {prf:ref}`prop-interval-map-inverse-limit`(4) there is $k$ with $\pi_k(C)\ne I$. As $1\in\pi_k(C)$, there is $r\in(0,1)$ with $\pi_k(C)\subseteq[r,1]$. The continuum $\sigma_f^{-k}(C)$ contains $\mathbf{1}$, and $\pi_0(\sigma_f^{-k}(C))=\pi_k(C)$. So $\sigma_f^{-k}(C)\subseteq P_r(f)$ and $C\subseteq\sigma_f^k(P_r(f))$. This proves the first claim.

Let $f^{-1}(\{0\})=\{0\}$. If $C$ is as above and $0\in\pi_0(C)$, then $C$ contains a thread $x$ with $x_0=0$, and $x=\mathbf{0}$. So $0,1\in\pi_n(C)$ and $\pi_n(C)=I$ for all $n$, which contradicts $C\ne X_f$. Hence $\pi_0(C)\subseteq[r,1]$ for some $r\in(0,1)$, and $C\subseteq P_r(f)$. Now let $f(y)=0$ with $0<y$. Then $y<1$. By (2) there is a thread $x\in P_y(f)$ with $x_0=y$. The thread $\sigma_f(x)$ belongs to the composant by the first claim, but its first coordinate is $0$, so it belongs to no set $P_r(f)$ with $r>0$.

(4) Let $r<1$. By {prf:ref}`lem-maps-below-diagonal`(2) we have $f^n([0,r])\subseteq[0,t)$ for all large $n$, and then $\tau_n>r$. Let $0<r<1$, and let $k$ be such that $f^k([0,t])\subseteq[0,r)$. For $x\in P_r(f)$ we have $f^k(x_k)=x_0\ge r$, so $x_k>t$. Hence $\sigma_f^{-k}(P_r(f))$ is a connected subset of the upper slice at $t$ that contains $\mathbf{1}$, and it is contained in $P_t(f)$. It is homeomorphic to $P_r(f)$, which is nondegenerate by (2). So the last claim follows from {prf:ref}`thm-pseudo-arc-subcontinua`(1).
:::

:::{prf:proposition} Attracted points
:label: prop-attracted-point

Let $f$ be an interval map below the diagonal whose inverse limit $X_f$ is indecomposable. There is a point $x\in(0,1)$ with $f^n(x)\to0$ for $n\to\infty$. In particular this holds for every crooked interval map below the diagonal.
:::

:::{prf:proof}
For $0<b<1$ the minimum of $f$ on $[b,1]$ is smaller than $b$. Suppose that this is not so. Then $f(b)=b$, $f([b,1])=[b,1]$, and $f([0,b])=[0,b]$. If a thread $x$ has a coordinate $x_n<b$, then $x_k<b$ for all $k$: for $k\le n$ because $x_k\le x_n$, and for $k>n$ because $x_k\ge b$ would imply $x_n=f^{k-n}(x_k)\ge b$. So $X_f$ is the union of the sets $\{x:x_n\le b\text{ for all }n\}$ and $\{x:x_n\ge b\text{ for all }n\}$, which are proper subcontinua by {prf:ref}`prop-interval-map-inverse-limit`(3). This contradicts the assumption.

If $f(x)=0$ for some $x\in(0,1)$, this point has the required property. If there is $p\in(0,1]$ such that $f$ has no fixed points in $(0,p)$, then $f^n(x)\to0$ for all $x\in(0,p)$ by {prf:ref}`lem-maps-below-diagonal`(1). So we may assume that $f>0$ on $(0,1]$ and that there are fixed points $p_1>p_2>\dots$ in $(0,1)$ with $p_j\to0$.

For $j\ge1$ choose $a_j$ with $0<a_j<\min f([p_j,1])$. Then $a_j<p_j$. Let $J_j=[a_j,p_j]$, and let $h_j(s)$ be the minimum of $f$ on $[s,p_j]$ for $0<s\le p_j$. We have $h_j(s)>0$, and $f([s,p_j])=[h_j(s),p_j]$, because $f(p_j)=p_j$ and $f$ is below the diagonal. If $s\le a_j$, then $h_j(s)<s$, because the minimum of $f$ on $[s,1]$ is smaller than $s$ and $f>a_j\ge s$ on $[p_j,1]$. So $f^n(J_j)=[h_j^n(a_j),p_j]$ for all $n$, and the sequence $h_j^n(a_j)$ is decreasing. Its limit is $0$, since a positive limit $s$ would satisfy $s\le a_j$ and $h_j(s)=s$ by the continuity of $h_j$. Hence there is $n_j\ge1$ with $f^{n_j}(J_j)\supseteq J_{j+1}$.

Let $m_j=n_1+\dots+n_j$, and let $K_j$ be the set of all $x\in J_1$ with $f^{m_i}(x)\in J_{i+1}$ for $1\le i\le j$. This set is compact, and it is not empty: we start with a point of $J_{j+1}$ and choose successively preimages under $f^{n_j},f^{n_{j-1}},\dots,f^{n_1}$ in $J_j,J_{j-1},\dots,J_1$. So there is a point $x$ in the intersection of the decreasing sequence $(K_j)$. We have $0<a_1\le x\le p_1<1$, and $f^{m_j}(x)\le p_{j+1}$ for all $j$. As the sequence $(f^n(x))$ is decreasing, it converges to $0$.

The last claim follows from {prf:ref}`prop-crooked-interval-map`, since a pseudo-arc is indecomposable.
:::

(sec-terminal-components-insufficient)=
## Terminal components do not suffice

If $f$ is crooked and below the diagonal, all terminal components $P_r(f)$ are pseudo-arcs, since they are nondegenerate subcontinua of $X_f$. The converse is false, even for $0$-attracted maps and even if all terminal components are considered.

:::{prf:theorem} A map whose terminal components are pseudo-arcs
:label: thm-terminal-components-insufficient

There is a $0$-attracted interval map $f$ such that $P_r(f)$ is a pseudo-arc for every $r\in(0,1)$, while $X_f$ contains an arc. In particular $f$ is not crooked.
:::

The map is constructed in stages from the left to the right. Each stage contains an interval on which the map goes down and then up again in a very crooked way. These intervals make the terminal components hereditarily indecomposable. Each stage also contains intervals that the map sends homeomorphically onto the corresponding intervals of the preceding stage. The threads that run through them form an arc.

:::{prf:proof}
Let $\kappa_k=2^{-k-3}$ for $k\in\mathbb{N}$.

*The data before stage $k$.* Before stage $k\in\mathbb{N}$ we have a number $c_k\in(0,1)$, a continuous map $f\colon[0,c_k]\to[0,1)$ with $f(0)=0$ and $f(x)<x$ for $0<x\le c_k$, a number $Y_{k-1}\in[0,c_k)$, and

- (a) points $\frac12=t_0<t_1<\dots<t_k<c_k$ with $f(t_{i+1})=t_i$ for $0\le i<k$ and $Y_{k-1}<t_k$;
- (b) nondegenerate compact intervals $U_0,U_1,\dots,U_{m_k}$ in $(0,c_k]$ such that $f$ maps $U_{i+1}$ homeomorphically onto $U_i$ for $0\le i<m_k$, and $U_{m_k}\subseteq(f(c_k),c_k]$.

We also have $f(c_k)\ge Y_{k-1}$. For $k=0$ let $c_0=\frac34$, $f(x)=x/2$ on $[0,\frac34]$, $Y_{-1}=0$, $t_0=\frac12$, $m_0=0$, and $U_0=[\frac12,\frac58]$. As $f(c_0)=\frac38$, the conditions hold.

*Stage $k$.* Let $\ell\colon[c_k,1]\to[f(c_k),1]$ be the increasing affine homeomorphism, and let $\hat f\colon I\to I$ be equal to $f$ on $[0,c_k]$ and to $\ell$ on $[c_k,1]$. This is a $0$-attracted interval map. As $U_{m_k}\subseteq(f(c_k),c_k]$, the intervals $U_{m_k+i}=\ell^{-i}(U_{m_k})$ are defined for $i\ge1$. They are contained in $(c_k,1)$, and they converge to $1$ for $i\to\infty$. So there are numbers $Y_k<B_k$ in $(c_k,1)$ and an integer $M_k>m_k$ such that

$$
\begin{gathered}
\ell(Y_k)>t_k,\qquad U_{M_k}\subseteq(Y_k,B_k),\\
\hat f^L(x)>1-\kappa_k\quad\text{for }Y_k\le x\le1\text{ and }0\le L\le k+1,
\end{gathered}
$$

and such that the intervals $U_i$ with $m_k<i\le M_k$ are contained in $[c_k,B_k]$. We put $f=\ell$ on $[c_k,B_k]$.

By the continuity of the iterates of $f$ there is $w_k$ with $\max\{0,Y_{k-1}\}<w_k<t_k$ such that

$$
|f^i(x)-t_{k-i}|\le\kappa_k\qquad\text{for }w_k\le x\le t_k\text{ and }0\le i\le k.
$$ (eq-close-to-the-cuts)

Choose $d_k$ and $e_k$ with $B_k<d_k<e_k<1$. Let $f$ map $[B_k,d_k]$ onto $[w_k,\ell(B_k)]$ with $f(B_k)=\ell(B_k)$ and $f(d_k)=w_k$, and $[d_k,e_k]$ onto $[w_k,Y_k]$ with $f(d_k)=w_k$ and $f(e_k)=Y_k$, in such a way that the restrictions of $f^{L+1}$ to $[B_k,d_k]$ and to $[d_k,e_k]$ are $\kappa_k$-crooked for $0\le L\le k$. This is possible. Indeed, the two image intervals are contained in $[0,B_k]$, where $f$ is already defined, so the maps $f^L$ are given on them and uniformly continuous. So there is $\varepsilon>0$ such that $|f^L(s)-f^L(s')|\le\kappa_k$ for $0\le L\le k$ whenever $|s-s'|\le\varepsilon$. By {prf:ref}`cor-crooked-maps-exist` there is an $\varepsilon$-crooked map $\psi\colon I\to I$ with $\psi(0)=0$ and $\psi(1)=1$. We compose $\psi$ with affine homeomorphisms from $[B_k,d_k]$ onto $I$ and from $I$ onto $[w_k,\ell(B_k)]$, and in the same way for the second interval. Affine maps onto intervals of a length at most $1$ do not increase distances, so the assertion follows from {prf:ref}`lem-crooked-between-values`(2) and (3).

Let $t_{k+1}=\sup\{x\in[d_k,e_k]:f(x)<t_k\}$. As $f(d_k)=w_k<t_k<Y_k=f(e_k)$, we have $d_k<t_{k+1}<e_k$, $f(t_{k+1})=t_k$, and $f\ge t_k$ on $[t_{k+1},e_k]$.

Finally choose $c_{k+1}$ with $e_k<c_{k+1}<1$ and $c_{k+1}>1-2^{-k}$, and let $f$ be affine on $[e_k,c_{k+1}]$ with $f(e_k)=Y_k$ and $f(c_{k+1})=B_k$. Let $m_{k+1}=M_k+1$, and let $U_{m_{k+1}}$ be the interval in $(e_k,c_{k+1})$ that $f$ maps onto $U_{M_k}\subseteq(Y_k,B_k)$. All values of $f$ on $[B_k,c_{k+1}]$ are at most $B_k$, and $f(B_k)=\ell(B_k)<B_k$, so $f(x)<x$ there. The conditions for $k+1$ hold: $f(c_{k+1})=B_k>Y_k$, $t_{k+1}>B_k>Y_k$, and $U_{m_{k+1}}\subseteq(B_k,c_{k+1}]$.

*The map.* After all stages $f$ is defined on $[0,1)$, and we put $f(1)=1$. The values of $f$ on $[c_k,c_{k+1}]$ are at least $\min\{f(c_k),w_k,Y_k\}\ge Y_{k-1}$, and the numbers $Y_k>c_k$ increase to $1$. So $f$ is continuous, it is a $0$-attracted interval map, and

$$
f\ge Y_k\ \text{ on }[e_k,1],\qquad f\ge w_k\ \text{ on }[Y_k,1].
$$ (eq-floor-of-later-stages)

For the second part note that $f=\ell\ge\ell(Y_k)>t_k$ on $[Y_k,B_k]$.

*The arc.* Let $A$ be the set of all threads $x$ with $x_i\in U_i$ for all $i\in\mathbb{N}$. As $f$ maps $U_{i+1}$ homeomorphically onto $U_i$ for every $i$, the projection $\pi_0$ restricts to a bijection from the compact set $A$ onto $U_0$. It is a homeomorphism, so $A$ is an arc. By {prf:ref}`prop-crooked-interval-map` and {prf:ref}`prop-hereditarily-indecomposable`(2) the map $f$ is not crooked.

*The terminal intervals.* Let $T_0,T_1,\dots$ be the intervals of {prf:ref}`prop-terminal-intervals` for $t=\frac12$. We have $T_n=[t_n,1]$ for all $n$. This is clear for $n=0$. Suppose that it holds for $n=k$. By the choice of $t_{k+1}$ and by {eq}`eq-floor-of-later-stages` we have $f\ge t_k$ on $[t_{k+1},1]$, as $Y_k>t_k$, and there are points $x<t_{k+1}$ arbitrarily close to $t_{k+1}$ with $f(x)<t_k$. So $[t_{k+1},1]$ is the component of $f^{-1}([t_k,1])$ that contains $1$. Hence

$$
f^i([t_n,1])=[t_{n-i},1]\qquad\text{for }0\le i\le n.
$$ (eq-cuts-are-terminal)

*Crookedness near the end.* Let $k\in\mathbb{N}$, and write $\kappa,Y,B,d,e,w$ for $\kappa_k,Y_k,B_k,d_k,e_k,w_k$. We prove by induction on $L$ that for $0\le L\le k+1$ the restriction of $f^L$ to $[Y,1]$ is $3\kappa$-crooked between $a$ and $b$ for all real numbers $a<b$ with $b\le1-\kappa$.

Let $L=0$. By the choice of $Y$ we have $x>1-\kappa$ for all $x\in[Y,1]$. So there is no $x\in[Y,1]$ with $f^0(x)\le a$, and nothing has to be proved. Let $1\le L\le k+1$, suppose that the claim holds for $L-1$, and let $G$ be the restriction of $f^L$ to $[Y,1]$ and $\tau=t_{k+1-L}$. Then

- (i) $G\ge\tau-\kappa$, and $G(d)\le\tau+\kappa$;
- (ii) $G>1-\kappa$ on $[Y,B]$, and $G(e)>1-\kappa$;
- (iii) the restrictions of $G$ to $[B,d]$ and to $[d,e]$ are $\kappa$-crooked, and the restriction of $G$ to $[e,1]$ is $3\kappa$-crooked between $a$ and $b$ for all $a<b$ with $b\le1-\kappa$.

To prove (i) let $x\in[Y,1]$ and $y=f(x)$. By {eq}`eq-floor-of-later-stages` we have $y\ge w$. If $y\le t_k$, then $|f^{L-1}(y)-\tau|\le\kappa$ by {eq}`eq-close-to-the-cuts`, and this applies in particular to $x=d$, where $y=w$. If $y\ge t_k$, then $f^{L-1}(y)\ge\tau$ by {eq}`eq-cuts-are-terminal`. In (ii) the map $f$ is equal to $\hat f$ on $[0,B]$, and it maps $[0,B]$ into itself. So $G=\hat f^L>1-\kappa$ on $[Y,B]$, and $G(e)=f^{L-1}(Y)=\hat f^{L-1}(Y)>1-\kappa$. In (iii) the first claim holds by construction. The restriction of $G$ to $[e,1]$ is the composite of the restriction of $f$ to $[e,1]$, whose values lie in $[Y,1]$ by {eq}`eq-floor-of-later-stages`, and of the restriction of $f^{L-1}$ to $[Y,1]$. So the second claim follows from the induction hypothesis and {prf:ref}`lem-crooked-between-values`(2).

Let $a<b\le1-\kappa$, and let $x,y\in[Y,1]$ with $G(x)\le a$ and $G(y)\ge b$. We look for points $u$ and $v$, in this order from $x$ to $y$, with $G(u)\ge b-3\kappa$ and $G(v)\le a+3\kappa$. If $b\le a+3\kappa$, we take for $u=v$ a point from $x$ to $y$ with $G(u)=b$. So let $b>a+3\kappa$. By (i) we have $\tau-\kappa\le a$, hence $G(d)\le a+2\kappa<b$. By (ii) we have $x\notin[Y,B]$ and $x\ne e$, and $G(B)$ and $G(e)$ are greater than $b$. By (iii) the restrictions of $G$ to $[B,d]$ and $[d,e]$ are $\kappa$-crooked between $a$ and $b$ and between $a+2\kappa$ and $b$. In each of the following cases we indicate two points, and $u$ and $v$ are given by the crookedness of $G$ on the interval with these ends.

Let $B<x\le d$. If $y\in[B,d]$, we take the points $x$ and $y$. If $y<B$, we take $x$ and $B$. If $y>d$, we take $d$ and $\min\{y,e\}$, and the values $a+2\kappa$ and $b$. In the last case $G(u)\ge b-\kappa$ and $G(v)\le a+3\kappa$.

Let $d<x<e$. If $y\in[d,e]$, we take $x$ and $y$. If $y>e$, we take $x$ and $e$. If $y<d$, we take $d$ and $\max\{y,B\}$, and the values $a+2\kappa$ and $b$.

Let $x>e$. If $y\ge e$, we take $x$ and $y$, and if $y<e$, we take $x$ and $e$.

In all cases the two points lie from $x$ to $y$ in this order, and the values of $G$ at them are as required in {prf:ref}`def-crooked-between-values`. This completes the induction.

*The terminal components.* By {prf:ref}`prop-terminal-intervals`(2) the space $P_{1/2}(f)$ is the limit of the inverse sequence of the intervals $T_n=[t_n,1]$ with the restrictions of $f$ as bonding maps. Let $n\in\mathbb{N}$, $t_n<a<b<1$, and $\varepsilon>0$. Choose $k\ge n$ with $3\kappa_k\le\varepsilon$ and $b\le1-\kappa_k$. We have $T_{k+1}\subseteq[Y_k,1]$, and $L=k+1-n$ satisfies $0\le L\le k+1$. So the restriction of $f^{k+1-n}$ to $T_{k+1}$ is $\varepsilon$-crooked between $a$ and $b$. By {prf:ref}`prop-crookedness-by-values`(1) the continuum $P_{1/2}(f)$ is hereditarily indecomposable. It is nondegenerate, and it is chainable by {prf:ref}`thm-chainable-permanence`(1). So it is a pseudo-arc, and by {prf:ref}`prop-terminal-intervals`(4) all sets $P_r(f)$ with $0<r<1$ are pseudo-arcs.
:::

If one admits a fixed point in the interior of $I$, there is a much simpler example. In it even all nondegenerate components of an upper slice are pseudo-arcs, at a number $r$ whose orbit reaches $0$.

:::{prf:example} A map with three fixed points
:label: ex-three-fixed-points

Let $H$ be a crooked $0$-attracted interval map with $H(x)=x/2$ for $0\le x\le\frac12$ ({prf:ref}`thm-crooked-map-below-diagonal`). Let $f\colon I\to I$ be the continuous map with $f(x)=8x^2$ on $[0,\frac18]$ and $f=H$ on $[\frac12,1]$ that is affine on $[\frac18,\frac14]$ and on $[\frac14,\frac12]$ with $f(\frac14)=0$. This map is below the diagonal, $\operatorname{Fix}(f)=\{0,\frac18,1\}$, and $f^2(\frac12)=0$. Every nondegenerate component of the upper slice of $X_f$ at $\frac12$ is a pseudo-arc, and for every $\varepsilon>0$ there is $n\ge1$ such that $f^n$ is $\varepsilon$-crooked on every connected component of $\{y\in I:f^n(y)\ge\frac12\}$. But $X_f$ contains an arc, and $f$ is not crooked.
:::

:::{prf:proof}
We have $f(\frac18)=\frac18$ and $f(\frac12)=\frac14=H(\frac12)$. So $f$ is well defined. On $(0,\frac18)$ we have $8x^2<x$. On $[\frac18,\frac14]$ the map decreases from $\frac18$ to $0$, and on $[\frac14,\frac12]$ it is $x\mapsto x-\frac14$. So $f$ is below the diagonal, its fixed points are as stated, and $f^2(\frac12)=f(\frac14)=0$.

Let $x$ be a sequence in $I$ with $x_0\ge\frac12$. If it is a thread of $f$ or of $H$, then $x_n\ge x_0\ge\frac12$ for all $n$. As $f=H$ on $[\frac12,1]$, the threads of $f$ with $x_0\ge\frac12$ are those of $H$. So the two upper slices at $\frac12$ are equal, and the nondegenerate components are subcontinua of the pseudo-arc $X_H$. They are pseudo-arcs by {prf:ref}`thm-pseudo-arc-subcontinua`(1). In the same way, if $f^n(y)\ge\frac12$ or $H^n(y)\ge\frac12$, then the points $y,f(y),\dots,f^n(y)$ or $y,H(y),\dots,H^n(y)$ belong to $[\frac12,1]$. So $\{f^n\ge\frac12\}=\{H^n\ge\frac12\}$, and $f^n=H^n$ on this set. Choose $n$ such that $H^n$ is $\varepsilon$-crooked. Then the restrictions to the components are $\varepsilon$-crooked ({prf:ref}`lem-crooked-between-values`(2)).

The map $f$ maps $[0,\frac18]$ homeomorphically onto itself. So $\pi_0$ maps the compact set of all threads $x$ of $f$ with $x_n\le\frac18$ for all $n$ homeomorphically onto $[0,\frac18]$, and this set is an arc. By {prf:ref}`prop-crooked-interval-map` and {prf:ref}`prop-hereditarily-indecomposable`(2) the map $f$ is not crooked.
:::

(sec-all-components-of-slices)=
## Criteria that examine all components

If all components are taken into account, upper slices decide whether the inverse limit is a pseudo-arc. There is a condition on the iterates of the map and one on the inverse limit.

:::{prf:proposition} Crookedness on the components of a set of large values
:label: prop-crookedness-on-components

Let $f$ be an interval map.

1. The map $f$ is crooked if and only if for every $\varepsilon\in(0,1)$ there are $t\in(0,\varepsilon)$ and $n\ge1$ such that the restriction of $f^n$ to every connected component of $\{y\in I:f^n(y)\ge t\}$ is $\varepsilon$-crooked.
2. Let $f$ be $0$-attracted and $0<r<1$. Then $f$ is crooked if and only if for every $\varepsilon>0$ there is $n\ge1$ such that the restriction of $f^n$ to every connected component of $\{y\in I:f^n(y)\ge r\}$ is $\varepsilon$-crooked.
:::

:::{prf:proof}
The components in question are compact intervals. If $f$ is crooked, both conditions hold by {prf:ref}`lem-crooked-between-values`(2), in (1) with any $t\in(0,\varepsilon)$. For the converse let $0<a<b<1$ and $\varepsilon>0$. By {prf:ref}`prop-crookedness-by-values`(2) it is enough to find an iterate $F$ of $f$ that is $\varepsilon$-crooked between $a$ and $b$. Let $x,y\in I$ with $F(x)\le a$ and $F(y)\ge b$. Let $x'$ be the last point from $x$ to $y$ with $F(x')=a$. Then $F\ge a$ on the interval $K$ with the ends $x'$ and $y$. So it is enough to find points $u$ and $v$ from $x'$ to $y$, in this order, with $F(u)\ge b-\varepsilon$ and $F(v)\le a+\varepsilon$.

(1) Let $\varepsilon'=\min\{\varepsilon,a\}$, let $t\in(0,\varepsilon')$ and $n$ be given by the condition for $\varepsilon'$, and let $F=f^n$. As $F\ge a>t$ on $K$, this interval is contained in a component of $\{F\ge t\}$. So $F$ is $\varepsilon$-crooked on $K$, and the points $u$ and $v$ exist.

(2) By {prf:ref}`lem-maps-below-diagonal`(2) there is $N$ with $f^N([0,r])\subseteq[0,a)$. Let $\delta>0$ be such that $|f^N(s)-f^N(s')|\le\varepsilon$ whenever $|s-s'|\le\delta$, let $n$ be given by the condition for $\delta$, and let $F=f^{N+n}$. If $z\in K$, then $f^N(f^n(z))=F(z)\ge a$, so $f^n(z)>r$. Hence $K$ is contained in a component of $\{f^n\ge r\}$, and the restriction of $f^n$ to $K$ is $\delta$-crooked. By {prf:ref}`lem-crooked-between-values`(3) the restriction of $F=f^N\circ f^n$ to $K$ is $\varepsilon$-crooked, and the points $u$ and $v$ exist.
:::

:::{prf:theorem} Pseudo-arcs recognised on upper slices
:label: thm-upper-slice-criterion

Let $f$ be an interval map.

1. The map $f$ is crooked if and only if for every $\varepsilon\in(0,1)$ there is $t\in(0,\varepsilon)$ such that every nondegenerate component of the upper slice of $X_f$ at $t$ is a pseudo-arc.
2. Let $f$ be $0$-attracted and $0<r<1$. Then $f$ is crooked if and only if every nondegenerate component of the upper slice of $X_f$ at $r$ is a pseudo-arc.
:::

:::{prf:proof}
If $f$ is crooked, every nondegenerate subcontinuum of $X_f$ is a pseudo-arc ({prf:ref}`thm-pseudo-arc-subcontinua`(1)), so both conditions hold. Conversely suppose that $f$ is not crooked. Then the nondegenerate chainable continuum $X_f$ is not hereditarily indecomposable. By {prf:ref}`prop-hereditarily-indecomposable`(1) there are subcontinua $A$ and $B$ with a common point $z$ and with $A\not\subseteq B$ and $B\not\subseteq A$. By {prf:ref}`prop-interval-map-inverse-limit`(4) there is $m$ such that neither of the intervals $\pi_m(A)$ and $\pi_m(B)$ contains the other. They contain $z_m$. So we may assume that

$$
\pi_m(A)=[a,b],\qquad\pi_m(B)=[c,d],\qquad a<c\le z_m\le b<d.
$$

*A pair of subcontinua with large coordinates.* Let $0<t<c$. We claim that there is a subcontinuum $D\subseteq A$ with $D\cap B\ne\emptyset$, $D\not\subseteq B$, $B\not\subseteq D$, and $x_m\ge t$ for all $x\in D\cup B$. If $a\ge t$, we take $D=A$. Let $a<t$. The set $E=\{x\in A:x_m\ge t\}$ is closed in $A$ and different from $A$, and it contains $z$. Let $D$ be the component of $E$ that contains $z$. By {prf:ref}`thm-boundary-bumping` it contains a point of the frontier of $E$ in $A$, and such a point satisfies $x_m=t<c$. So $D\not\subseteq B$. As $\pi_m(D)\subseteq[a,b]$ and $d>b$, we have $B\not\subseteq D$.

(1) Suppose that the condition of (1) holds. We choose $t\in(0,c)$ as in the condition and $D$ as above. The set $\sigma_f^{-m}(D\cup B)$ is connected. Its points satisfy $x_0\ge t$, because $\pi_0\circ\sigma_f^{-m}=\pi_m$. So it is contained in a component of the upper slice at $t$, which is nondegenerate and hence a pseudo-arc. But $\sigma_f^{-m}(D)$ and $\sigma_f^{-m}(B)$ are subcontinua with a common point, and neither of them contains the other. This contradicts {prf:ref}`prop-hereditarily-indecomposable`(1).

(2) Let $t\in(0,c)$ be arbitrary and $D$ as above. By {prf:ref}`lem-maps-below-diagonal`(2) there is $j$ with $f^j([0,r])\subseteq[0,t)$. For $x\in D\cup B$ we have $f^j(x_{m+j})=x_m\ge t$, so $x_{m+j}>r$. Hence $\sigma_f^{-m-j}(D\cup B)$ is contained in a component of the upper slice at $r$. If this component were a pseudo-arc, we would have the same contradiction as in (1).
:::

By {prf:ref}`ex-three-fixed-points` the assumption in {prf:ref}`prop-crookedness-on-components`(2) and {prf:ref}`thm-upper-slice-criterion`(2) that $f$ is $0$-attracted cannot be replaced by the assumption that $f$ is below the diagonal and $f^n(r)\to0$.

(sec-maps-that-agree-near-one)=
## Maps that agree near the end point

The values of a $0$-attracted map on an interval $[0,r]$ with $r<1$ have no influence on the shift, up to conjugacy. To see this one replaces all coordinates smaller than $r$ by $r$.

:::{prf:lemma} Clipping
:label: lem-clipping

Let $f$ be an interval map below the diagonal, $p\in\operatorname{Fix}(f)$, and $0\le r<p$. Let $K=\{x\in X_f:x_n\le p\text{ for all }n\}$, let $q\colon[0,p]\to[r,p]$ be the map $q(x)=\max\{r,x\}$, and let $k\colon[r,p]\to[r,p]$ be the map $k(x)=\max\{r,f(x)\}$.

1. The set $K$ is a subcontinuum of $X_f$ with $\sigma_f(K)=K$, and $k$ is continuous and surjective. The formula $Q(x)=(q(x_n))_{n\in\mathbb{N}}$ defines a continuous surjective map $Q\colon K\to X_k$ with $Q\circ\sigma_f=\sigma_k\circ Q$ on $K$.
2. We have $Q^{-1}(\{\mathbf{r}\})=\{x\in X_f:x_n\le r\text{ for all }n\}$, and every other fibre of $Q$ consists of one point.
:::

:::{prf:proof}
As $f$ is below the diagonal and $f(p)=p$, we have $f([0,p])=[0,p]$. So $K$ is a subcontinuum by {prf:ref}`prop-interval-map-inverse-limit`(3), and $\sigma_f(K)=K$. We have $k(r)=r$ and $k(p)=p$, so $k$ is surjective. For $x\in[0,p]$ we have $q(f(x))=k(q(x))$: if $x\ge r$, both sides are $\max\{r,f(x)\}$, and if $x\le r$, both are $r$, because $f(x)\le r$ and $f(r)\le r$. Hence $Q$ maps threads of $f$ to threads of $k$, and it is continuous and compatible with the shifts.

We have $Q(x)=\mathbf{r}$ if and only if $x_n\le r$ for all $n$. This set contains $\mathbf{0}$. Let $y\in X_k$ with $y\ne\mathbf{r}$. As $k(x)\le x$ for all $x\in[r,p]$, the sequence $(y_n)$ is increasing. So there is $i$ with $y_n>r$ for all $n\ge i$. For $n\ge i$ we have $k(y_{n+1})=y_n>r$, hence $f(y_{n+1})=y_n$. Let $x_n=y_n$ for $n\ge i$ and $x_n=f^{i-n}(y_i)$ for $n<i$. This is a thread $x\in K$, and for $n<i$ we have $q(x_n)=k^{i-n}(q(y_i))=k^{i-n}(y_i)=y_n$. So $Q(x)=y$. If $x'\in K$ and $Q(x')=y$, then $x'_n=y_n$ for $n\ge i$, because $q(x'_n)>r$. So $x'=x$.
:::

:::{prf:proposition} Maps that agree near the end point
:label: prop-maps-that-agree-near-one

Let $f$ and $g$ be $0$-attracted interval maps and $0<r<1$ with $f(x)=g(x)$ for all $x\in[r,1]$. Let $k\colon[r,1]\to[r,1]$ be the map $k(x)=\max\{r,f(x)\}$. The shifts $\sigma_f$, $\sigma_g$, and $\sigma_k$ are conjugate. In particular $f$ is crooked if and only if $g$ is crooked, and if and only if $X_k$ is a pseudo-arc.
:::

:::{prf:proof}
Let $Q\colon X_f\to X_k$ be the map of {prf:ref}`lem-clipping` for $p=1$. By {prf:ref}`lem-maps-below-diagonal`(2) the thread $\mathbf{0}$ is the only thread of $f$ whose coordinates are all at most $r$. So $Q$ is bijective. It is a homeomorphism by {prf:ref}`thm-compact-to-hausdorff`(2), and it is a conjugacy from $\sigma_f$ to $\sigma_k$. The same is true for $g$, which gives the same map $k$. The last claim follows from {prf:ref}`prop-crooked-interval-map`.
:::

So crookedness of a $0$-attracted map depends only on its values near $1$, and below a number $r<1$ the map can be changed freely. This gives many maps that are different as maps of the interval and the same as homeomorphisms of the pseudo-arc.

:::{prf:theorem} Crooked maps that are not conjugate and have conjugate shifts
:label: thm-nonconjugate-crooked-maps

There is a family $(f_\theta)$ of crooked $0$-attracted interval maps, indexed by the sequences $\theta\in\{0,1\}^{\mathbb{N}}$, such that

1. for $\theta\ne\theta'$ the maps $f_\theta$ and $f_{\theta'}$ are not conjugate;
2. the shifts $\sigma_{f_\theta}$ are all conjugate to each other.
:::

:::{prf:proof}
Let $H$ be a crooked $0$-attracted map with $H(x)=x/2$ on $[0,\frac12]$ such that for every $r\in(\frac12,1)$ the interval $[\frac12,r]$ is a union of finitely many intervals on which $H$ is affine ({prf:ref}`thm-crooked-map-below-diagonal`(2)).

*The maps.* For $n\in\mathbb{N}$ let $c_n=2^{-n-2}$. Let $\theta\in\{0,1\}^{\mathbb{N}}$, and let $s_n=1$ if $\theta_n=1$ and $s_n=-1$ if $\theta_n=0$. For $n\in\mathbb{N}$ and $m\ge2$ let

$$
c_{n,m}=c_n(1+s_n2^{-m}),\qquad w_{n,m}=c_n2^{-m-2},\qquad J_{n,m}=[c_{n,m}-w_{n,m},\,c_{n,m}+w_{n,m}].
$$

For fixed $n$ these intervals lie on one side of $c_n$, to the right if $\theta_n=1$ and to the left if $\theta_n=0$. They are pairwise disjoint, because $2^{-m}-2^{-m-2}>2^{-m-1}+2^{-m-3}$, and they converge to $c_n$ for $m\to\infty$. They lie between $\frac{11}{16}c_n$ and $\frac{21}{16}c_n$. As $\frac{21}{16}c_{n+1}<\frac{11}{16}c_n$ and $\frac{21}{16}c_0<\frac12$, all intervals $J_{n,m}$ are pairwise disjoint and contained in $(0,\frac12)$. Let $f_\theta=H$ on $[\frac12,1]$ and

$$
f_\theta(x)=\frac x2+\sum_{n,m}\max\{0,\,w_{n,m}-|x-c_{n,m}|\}\qquad\text{for }0\le x\le\tfrac12 .
$$

At most one of the terms of the sum is different from $0$ at any point, and for every $\varepsilon>0$ only finitely many terms take a value greater than $\varepsilon$. So the sum converges uniformly, and $f_\theta$ is continuous, with $f_\theta(0)=0$ and $f_\theta(\frac12)=\frac14=H(\frac12)$. On $J_{n,m}$ we have $w_{n,m}\le\frac1{16}c_n<\frac x2$, so $f_\theta(x)<x$ for $0<x\le\frac12$. Hence $f_\theta$ is a $0$-attracted interval map that agrees with $H$ on $[\frac12,1]$. By {prf:ref}`prop-maps-that-agree-near-one` it is crooked, and $\sigma_{f_\theta}$ is conjugate to $\sigma_H$.

*The maps are not conjugate.* For an interval map $f$ let $E(f)$ be the set of all $x\in(0,1)$ at which $f$ has a strict local maximum or minimum. On $J_{n,m}$ the slope of $f_\theta$ is $\frac32$ to the left of $c_{n,m}$ and $-\frac12$ to the right, and outside these intervals it is $\frac12$ on $[0,\frac12]$. So $E(f_\theta)\cap J_{n,m}$ consists of the centre and the right end of $J_{n,m}$. The set $E(f_\theta)\cap[\frac12,r]$ is finite for every $r<1$. Hence the set of the accumulation points of $E(f_\theta)$ in the open interval $(0,1)$ is $\{c_n:n\in\mathbb{N}\}$, and the points of $E(f_\theta)$ accumulate at $c_n$ from the right only if $\theta_n=1$, and from the left only if $\theta_n=0$.

Let $h$ be a conjugacy from $f_\theta$ to $f_{\theta'}$. It is a homeomorphism of $I$, so it is monotone and maps $(0,1)$ onto itself. Let $x\in(0,1)$. By {prf:ref}`lem-maps-below-diagonal`(2) we have $h(0)=\lim_nh(f_\theta^n(x))=\lim_nf_{\theta'}^n(h(x))=0$. So $h$ is increasing. Therefore it maps $E(f_\theta)$ onto $E(f_{\theta'})$, and the set of accumulation points $\{c_n:n\in\mathbb{N}\}$ onto itself. As $c_0>c_1>c_2>\cdots$ and $h$ is increasing, $h(c_n)=c_n$ for all $n$. Since $h$ preserves the two sides of $c_n$, we have $\theta_n=\theta'_n$ for all $n$.
:::

(sec-prescribed-fixed-points)=
## Prescribed fixed points

By {prf:ref}`prop-crooked-map-near-one`(2) the set of fixed points of a crooked map below the diagonal is nowhere dense. Conversely every closed nowhere dense set that contains $0$ and $1$ as isolated points is the set of fixed points of such a map. The first step is a description of the crooked maps with finitely many fixed points. Between two neighbouring fixed points the map has to be crooked if its values are clipped at the lower one, and its values have to go below every fixed point other than $0$ on the interval that follows it.

:::{prf:proposition} Crooked maps with finitely many fixed points
:label: prop-finitely-many-fixed-points

Let $f$ be an interval map below the diagonal such that $\operatorname{Fix}(f)$ consists of the numbers $0=p_0<p_1<\dots<p_m=1$, where $m\ge1$. For $1\le i\le m$ let $k_i\colon[p_{i-1},p_i]\to[p_{i-1},p_i]$ be the map $k_i(x)=\max\{p_{i-1},f(x)\}$. The map $f$ is crooked if and only if

1. $X_{k_i}$ is a pseudo-arc for $1\le i\le m$; and
2. for $2\le i\le m$ there is $x\in[p_{i-1},p_i]$ with $f(x)<p_{i-1}$.
:::

:::{prf:proof}
For $0\le i\le m$ let $K_i=\{x\in X_f:x_n\le p_i\text{ for all }n\}$. So $K_0=\{\mathbf{0}\}$ and $K_m=X_f$. For $i\ge1$ let $Q_i\colon K_i\to X_{k_i}$ be the map of {prf:ref}`lem-clipping` for $p=p_i$ and $r=p_{i-1}$. Its fibre over the constant thread at $p_{i-1}$ is $K_{i-1}$, and its other fibres are single points. By {prf:ref}`prop-crooked-interval-map` the map $f$ is crooked if and only if $X_f$ is a pseudo-arc.

*Necessity.* Let $X_f$ be a pseudo-arc. Then $K_i$ is a pseudo-arc for $i\ge1$, the fibres of $Q_i$ are connected, and $X_{k_i}$ has more than one point. So (1) follows from {prf:ref}`thm-pseudo-arc-subcontinua`. Suppose that (2) fails for some $i\ge2$. Then $f([p_{i-1},p_i])=[p_{i-1},p_i]$. By {prf:ref}`prop-interval-map-inverse-limit`(3) there are subcontinua whose projections are all equal to $[p_{i-1},p_i]$ and all equal to $[0,p_{i-1}]$, respectively. Both contain the constant thread at $p_{i-1}$, and neither contains the other, because $p_{i-1}>0$. This contradicts {prf:ref}`prop-hereditarily-indecomposable`(1).

*A consequence of (2).* Let (2) hold, let $0\le i<m$, and let $C$ be a subcontinuum of $X_f$ with $C\cap K_i\ne\emptyset$ and $C\not\subseteq K_i$. We claim that $K_i\subseteq C$. This is clear for $i=0$. Let $i\ge1$ and $\pi_n(C)=[u_n,v_n]$. As $f([u_{n+1},v_{n+1}])=[u_n,v_n]$ and $f$ is below the diagonal, $u_n\le f(u_{n+1})\le u_{n+1}$ and $v_n\le v_{n+1}$. Let $u_n\to u$ and $v_n\to v$. Since $C$ meets $K_i$, we have $u\le p_i$. Since $C\not\subseteq K_i$, there are $x\in C$ and $l\in\mathbb{N}$ with $x_l>p_i$, and $v\ge v_n\ge x_n\ge x_l>p_i$ for $n\ge l$. By the uniform continuity of $f$ we obtain $f([u,v])=[u,v]$. Hence $f(u)\ge u$, so $u$ is a fixed point, and $v=f(x)\le x$ for some $x\in[u,v]$, so $v$ is a fixed point as well. Let $u=p_j$. Then $j\le i$ and $p_{j+1}\le v$. If $j\ge1$, there is $x\in[p_j,p_{j+1}]$ with $f(x)<p_j=u$ by (2), which contradicts $f([u,v])=[u,v]$. So $u=0$, and $u_n=0$ for all $n$. Therefore $\pi_n(C)=[0,v_n]\supseteq[0,p_i]\supseteq\pi_n(K_i)$ for all $n\ge l$, and $K_i\subseteq C$ by {prf:ref}`prop-interval-map-inverse-limit`(4).

*Sufficiency.* Let (1) and (2) hold. We show by induction on $i$ that $K_i$ is hereditarily indecomposable. This is clear for $i=0$. Let $i\ge1$, and let $A$ and $B$ be subcontinua of $K_i$ with a common point. By {prf:ref}`prop-hereditarily-indecomposable`(1) it is enough to show that one of them contains the other. If both are contained in $K_{i-1}$, this holds by the induction hypothesis. If $A\subseteq K_{i-1}$ and $B\not\subseteq K_{i-1}$, then $B$ meets $K_{i-1}$, so $A\subseteq K_{i-1}\subseteq B$. Suppose that neither of them is contained in $K_{i-1}$. The subcontinua $Q_i(A)$ and $Q_i(B)$ of the pseudo-arc $X_{k_i}$ have a common point, so we may assume that $Q_i(A)\subseteq Q_i(B)$. Let $x\in A$. If $x\notin K_{i-1}$, the fibre of $Q_i$ that contains $x$ is $\{x\}$, and $Q_i(x)\in Q_i(B)$ shows that $x\in B$. If $x\in K_{i-1}$, then $Q_i(B)$ contains the constant thread at $p_{i-1}$. So $B$ meets $K_{i-1}$, and $x\in K_{i-1}\subseteq B$. Hence $A\subseteq B$.

For $i=m$ we see that $X_f$ is hereditarily indecomposable. By {prf:ref}`prop-interval-map-inverse-limit`(1) it is a pseudo-arc.
:::

:::{prf:theorem} Crooked maps with prescribed fixed points
:label: thm-prescribed-fixed-points

Let $S\subseteq(0,1)$ be a compact nowhere dense set. There is a family of crooked interval maps below the diagonal with the set of fixed points $S\cup\{0,1\}$, indexed by $\{0,1\}^{\mathbb{N}}$, such that no two different members are conjugate.
:::

The proof fills the intervals between the fixed points with copies of crooked maps that go slightly below the next fixed point on the left. The map is approximated by maps with finitely many fixed points, which are obtained by collapsing all but finitely many of these intervals.

:::{prf:proof}
Let $(f_\theta)$ be the family of {prf:ref}`thm-nonconjugate-crooked-maps`. If $S=\emptyset$, it has the required properties. Let $S\ne\emptyset$, $F=S\cup\{0,1\}$, and $s=\min S$. We call the connected components of $I\setminus F$ the *gaps*. One of them is $(0,s)$. Fix $\theta\in\{0,1\}^{\mathbb{N}}$.

*Reduction.* We may assume that $F$ has Lebesgue measure zero, that is, that the sum of the lengths of the gaps is $1$. For we can assign to the gaps $G$ positive numbers $\alpha(G)$ with the sum $1$ and define $h(x)$ as the sum of the numbers $\alpha(G)\,|G\cap[0,x]|/|G|$, where the bars denote lengths. As $F$ is nowhere dense, $h$ is strictly increasing, and it is an increasing homeomorphism of $I$. The gaps of $h(F)$ are the intervals $h(G)$, and their lengths have the sum $1$. If $f$ is a crooked map below the diagonal with the set of fixed points $h(F)$, then $h^{-1}\circ f\circ h$ is such a map with the set of fixed points $F$, and conjugacy is an equivalence relation.

*The map.* Let $G_1,G_2,\dots$ be the gaps, in a finite or infinite sequence without repetitions, with $G_1=(0,s)$. Let $G_n=(a_n,b_n)$ and $L_n=b_n-a_n$. For $n\ge2$ we have $a_n\in S$. Let $q_n$ be the greatest of the numbers $b_i$ with $i<n$ and $b_i\le a_n$; the number $b_1=s$ is one of them. So $0<q_n\le a_n$. Let $H$ be a crooked $0$-attracted map with $H(x)=x/2$ on $[0,\frac12]$, and let $e_n\in(0,q_n)$ for $n\ge2$ be numbers that are chosen below, with $e_n\le\frac1n$. We define $f\colon I\to I$ by $f(x)=x$ for $x\in F$, by $f(x)=s\,f_\theta(x/s)$ for $x\in G_1$, and for $n\ge2$ and $x\in G_n$ by

- (a) $f(x)=a_n+L_n\,H\bigl((x-a_n)/L_n\bigr)$ if $x\ge a_n+\frac12L_n$;
- (b) $f$ is affine on $[a_n,a_n+\frac14L_n]$ and on $[a_n+\frac14L_n,a_n+\frac12L_n]$ with $f(a_n+\frac14L_n)=q_n-e_n$.

As $H(\frac12)=\frac14$, this is well defined, and $f$ is continuous on the closure of every gap. We have $f(x)<x$ for all $x$ in the gaps. So $\operatorname{Fix}(f)=F$, and $f$ is below the diagonal.

Let $\Lambda_n=L_1+\dots+L_n$. No gap $G_i$ with $i<n$ is contained in $(q_n,a_n)$, by the choice of $q_n$, and no point of $G_n$ lies in this interval. So $a_n-q_n\le1-\Lambda_n$. For $x\in G_n$ we have $q_n-e_n\le f(x)\le x\le b_n$, and hence

$$
0\le x-f(x)\le L_n+(1-\Lambda_n)+e_n .
$$

If there are infinitely many gaps, the right-hand side tends to $0$ for $n\to\infty$. Therefore $f$ is continuous at the points of $F$. It is an interval map.

*Collapsing.* For $j\ge1$ not greater than the number of gaps and $x\in I$ let $\gamma_j(x)$ be the length of $[0,x]\cap(G_1\cup\dots\cup G_j)$. The map $\gamma_j\colon I\to[0,\Lambda_j]$ is increasing, continuous, and surjective. It satisfies $|\gamma_j(x)-\gamma_j(y)|\le|x-y|$ and $0\le x-\gamma_j(x)\le1-\Lambda_j$. The closures of $G_1,\dots,G_j$ are mapped isometrically onto intervals that cover $[0,\Lambda_j]$ and have only end points in common, and $\gamma_j$ is constant on every interval that is disjoint from $G_1\cup\dots\cup G_j$. Let $\bar f_j\colon[0,\Lambda_j]\to[0,\Lambda_j]$ be the map with

$$
\bar f_j(\gamma_j(x))=\gamma_j(f(x))\qquad\text{for all }x\in\overline{G_1}\cup\dots\cup\overline{G_j}.
$$

It is well defined, because points $x\ne y$ of this set with $\gamma_j(x)=\gamma_j(y)$ belong to $F$, where $f$ is the identity. It is continuous, and it is determined by the numbers $e_i$ with $2\le i\le j$.

We show that the map $\bar f_j$, rescaled to an interval map, is crooked. Clearly $\bar f_j(y)\le y$ for all $y$. The images $\gamma_j(a_i)$ and $\gamma_j(b_i)$ with $i\le j$ are fixed points. If $y=\gamma_j(x)$ with $x\in G_i$ and $i\le j$, then $\bar f_j(y)<y$: if $f(x)\ge a_i$, this holds because $\gamma_j$ is isometric on $\overline{G_i}$, and if $f(x)<a_i$, then $\gamma_j(f(x))\le\gamma_j(a_i)<y$. So $\bar f_j$ has finitely many fixed points, and we can apply {prf:ref}`prop-finitely-many-fixed-points`. Consider the interval $\gamma_j(\overline{G_i})$ between two neighbouring fixed points. For $i=1$ it is $[0,s]$, and $\bar f_j$ is a rescaled copy of the crooked map $f_\theta$ there. Let $i\ge2$. The map $\max\{\gamma_j(a_i),\bar f_j\}$ on $\gamma_j(\overline{G_i})$ corresponds under $\gamma_j$ to the map $\max\{a_i,f\}$ on $\overline{G_i}$. Rescaled to $I$, this is a $0$-attracted map that is equal to $H$ on $[\frac12,1]$. So its inverse limit is a pseudo-arc by {prf:ref}`prop-maps-that-agree-near-one`. This is condition (1) of {prf:ref}`prop-finitely-many-fixed-points`. For condition (2) let $x=a_i+\frac14L_i$. Then $f(x)=q_i-e_i$, and $q_i=b_l$ for some $l<i$. As $\gamma_j$ is strictly increasing on $\overline{G_l}$, we have $\bar f_j(\gamma_j(x))=\gamma_j(q_i-e_i)<\gamma_j(q_i)\le\gamma_j(a_i)$. So $\bar f_j$ is crooked.

If there are only finitely many gaps, $N$ say, then $\Lambda_N=1$, $\gamma_N$ is the identity, and $f=\bar f_N$ is crooked for every choice of the numbers $e_n$. So let there be infinitely many gaps.

*Comparison.* For all $j\ge1$ and $x\in I$ we have

$$
|\gamma_j(f(x))-\bar f_j(\gamma_j(x))|\le\sup_{n>j}e_n .
$$ (eq-collapsed-map)

This is clear if $x$ belongs to the closure of one of the gaps $G_1,\dots,G_j$. Otherwise let $z$ be the greatest of the numbers $b_i$ with $i\le j$ and $b_i<x$; the number $b_1$ is one of them, since $G_1=(0,s)$. Then $\gamma_j(x)=\gamma_j(z)$, and $\bar f_j(\gamma_j(x))=\gamma_j(z)$, because $z\in F$. If $x\in F$, then $f(x)=x$, and the left-hand side of {eq}`eq-collapsed-map` is $0$. If $x\in G_n$ with $n>j$, then $z\le q_n\le a_n<x$, so $\gamma_j(q_n)=\gamma_j(z)$. As $q_n-e_n\le f(x)\le x$, we obtain $\gamma_j(z)-e_n\le\gamma_j(f(x))\le\gamma_j(z)$.

*The choice of the numbers $e_n$.* Suppose that $e_i$ has been chosen for $2\le i\le j$. Then $\bar f_j$ is given. As it is crooked, there is $m_j\ge1$ such that $\bar f_j^{\,m_j}$ is $\frac1j$-crooked. There is $\eta_j>0$ such that for every map $g\colon I\to I$ with $|\gamma_j(g(x))-\bar f_j(\gamma_j(x))|\le\eta_j$ for all $x$ we have

$$
|\gamma_j(g^{m_j}(x))-\bar f_j^{\,m_j}(\gamma_j(x))|\le\tfrac1j\qquad\text{for all }x\in I.
$$

For let $\omega(\delta)$ be the supremum of the numbers $|\bar f_j(y)-\bar f_j(y')|$ with $|y-y'|\le\delta$, and let $\delta_0=0$ and $\delta_{i+1}=\eta_j+\omega(\delta_i)$. By induction $|\gamma_j(g^i(x))-\bar f_j^{\,i}(\gamma_j(x))|\le\delta_i$ for all $i$ and $x$, and for fixed $i$ the number $\delta_i$ tends to $0$ for $\eta_j\to0$, because $\bar f_j$ is uniformly continuous. Now we choose $e_{j+1}>0$ with

$$
e_{j+1}\le\min\{\eta_1,\dots,\eta_j,\tfrac1{j+1},\tfrac12q_{j+1}\}.
$$

In this way all numbers $e_n$ are chosen successively, and $\sup_{n>j}e_n\le\eta_j$ for all $j$.

*The map is crooked.* Let $j\ge1$. By {eq}`eq-collapsed-map` and the choice of $\eta_j$ the maps $\gamma_j\circ f^{m_j}$ and $\bar f_j^{\,m_j}\circ\gamma_j$ differ by at most $\frac1j$, and $\gamma_j$ differs from the identity by at most $1-\Lambda_j$. So $f^{m_j}$ and $\bar f_j^{\,m_j}\circ\gamma_j$ differ by at most $\frac1j+1-\Lambda_j$. The second map is $\frac1j$-crooked by {prf:ref}`lem-crooked-between-values`(2). By {prf:ref}`prop-crooked-maps`(3) the map $f^{m_j}$ is $\bigl(\frac3j+2(1-\Lambda_j)\bigr)$-crooked. This number tends to $0$ for $j\to\infty$. So $f$ is crooked.

*Different sequences.* Let $f^{\theta}$ be the map constructed for $\theta$, and let $h$ be a conjugacy from $f^{\theta}$ to $f^{\theta'}$. It is a monotone homeomorphism of $I$ with $h(F)=F$. Suppose that $h$ is decreasing. Then $h(0)=1$. For $x\in(0,s)$ the points $(f^{\theta})^n(x)$ converge to $0$, so the points $(f^{\theta'})^n(h(x))$ converge to $1$. This is impossible, since they form a decreasing sequence and $h(x)<1$. So $h$ is increasing, $h(0)=0$, and $h(s)=s$, as $s$ is the least element of $F\setminus\{0\}$. Hence $h$ restricts to a conjugacy between the restrictions of $f^{\theta}$ and $f^{\theta'}$ to $[0,s]$, which are rescaled copies of $f_\theta$ and $f_{\theta'}$. So $\theta=\theta'$ by {prf:ref}`thm-nonconjugate-crooked-maps`.
:::

(sec-entropy-below-diagonal)=
## Entropy

The orbits of a map below the diagonal converge to fixed points. Therefore its topological entropy is zero, and so is that of its shift. This follows from a general theorem on maps without recurrent points other than fixed points.

:::{prf:theorem} Entropy zero if the recurrent points are fixed
:label: thm-recurrent-points-fixed

Let $X$ be a nonempty compact metrizable space and $T\colon X\to X$ a continuous map such that every recurrent point of $T$ is a fixed point. Then the topological entropy of $T$ is $0$.
:::

:::{prf:proof}
Let $d$ be a metric that defines the topology of $X$. Let $\eta>0$, and let $\varphi\colon X\to[0,1]$ be the continuous function $\varphi(x)=\min\{1,d(x,T(x))/\eta\}$. Let $\mu$ be a regular invariant probability measure of $T$. By {prf:ref}`thm-finite-invariant-measures-are-conservative`(2) the map $T$ is conservative for $\mu$, so almost every point is recurrent ({prf:ref}`thm-almost-every-point-is-recurrent`) and hence fixed. So $\int\varphi\,d\mu=0$. Let $\alpha_n$ be the maximum over $x\in X$ of the averages $A_n\varphi(x)=\frac1n\sum_{k=0}^{n-1}\varphi(T^k(x))$. By {prf:ref}`thm-maximal-orbit-averages` we have $\alpha_n\to0$ for $n\to\infty$.

Let $\varepsilon>0$, and let $E\subseteq X$ be a finite set such that every point of $X$ has distance at most $\varepsilon$ from a point of $E$. Let $N$ be the number of its points. Let $x\in X$ and $n\ge1$, and let $x_k=T^k(x)$. We define the *jump times* $0=k_0<k_1<\dots<k_j<n$ of $x$: if $k_i$ is given, $k_{i+1}$ is the least $k$ with $k_i<k<n$ and $d(x_{k_i},x_k)>\varepsilon$, if there is such a number. For $i<j$ the sum of the distances $d(x_k,x_{k+1})$ with $k_i\le k<k_{i+1}$ is greater than $\varepsilon$. So one of these distances is at least $\eta$, or $k_{i+1}-k_i>\varepsilon/\eta$. The number of all $k<n$ with $d(x_k,x_{k+1})\ge\eta$ is at most $n\alpha_n$. Hence $j\le\beta_nn$ with $\beta_n=\alpha_n+\eta/\varepsilon$. For every $i\le j$ choose a point of $E$ at distance at most $\varepsilon$ from $x_{k_i}$. Until the next jump time it has distance at most $2\varepsilon$ from $x_k$. So if two points $x$ and $y$ have the same jump times and the same chosen points, then $d(T^k(x),T^k(y))\le4\varepsilon$ for $0\le k<n$. Therefore $s_n(4\varepsilon,X)$ is at most the number of these data, and for $0<\tau\le1$

$$
s_n(4\varepsilon,X)\le\sum_{j\le\beta_nn}\binom njN^{j+1}\le N^{\beta_nn+1}\,\tau^{-\beta_nn}\sum_{j=0}^n\binom nj\tau^j\le N^{\beta_nn+1}\,\tau^{-\beta_nn}\,e^{\tau n}.
$$

Hence

$$
\limsup_{n\to\infty}\frac1n\log s_n(4\varepsilon,X)\le\frac\eta\varepsilon\Bigl(\log N+\log\frac1\tau\Bigr)+\tau .
$$

The left-hand side and $N$ do not depend on $\eta$ and $\tau$. For $\eta\to0$ and then $\tau\to0$ we see that the left-hand side is at most $0$. It is at least $0$, because $X$ is not empty. By {prf:ref}`thm-entropy-by-spanning-and-separated-sets` the entropy of $T$ is $0$.
:::

:::{prf:corollary} Entropy of maps below the diagonal
:label: cor-entropy-below-diagonal

Let $f$ be an interval map below the diagonal. The topological entropies of $f$ and of its shift $\sigma_f$ are $0$.
:::

:::{prf:proof}
By {prf:ref}`lem-maps-below-diagonal`(1) the sequences $(f^n(x))$ for $x\in I$ and $(\sigma_f^n(x))$ for $x\in X_f$ converge to fixed points. If $x$ is recurrent, every neighbourhood of $x$ contains infinitely many terms of the sequence, so $x$ is its limit and hence a fixed point. So {prf:ref}`thm-recurrent-points-fixed` applies to $I$ and $f$ and to the compact metrizable space $X_f$ and $\sigma_f$.
:::

In particular all the maps of {prf:ref}`thm-nonconjugate-crooked-maps` and {prf:ref}`thm-prescribed-fixed-points` and their shifts, which are homeomorphisms of the pseudo-arc, have entropy zero.

(sec-planar-attractors)=
## Attractors in the plane

Every chainable continuum is homeomorphic to a subset of the plane ({prf:ref}`thm-chainable-planar`). For the inverse limit of an interval map more is true: the shift extends to a homeomorphism of the plane under which all orbits approach the continuum. The construction extends the interval map to a map of the plane that is not injective but is a uniform limit of homeomorphisms. The following theorem shows that the inverse limit of such a map is again a plane.

:::{prf:theorem} Limits of uniform limits of homeomorphisms
:label: thm-limits-of-near-homeomorphisms

Let $Y$ be a nonempty compact metrizable space, and for $n\in\mathbb{N}$ let $\varphi_n\colon Y\to Y$ be a uniform limit of homeomorphisms of $Y$ onto itself. The limit of the inverse sequence $(Y,\varphi_n)_{n\in\mathbb{N}}$ is homeomorphic to $Y$.
:::

:::{prf:proof}
Choose a metric of $Y$. A uniform limit of surjective continuous maps $Y\to Y$ is surjective, because its image is compact and dense. So the maps $\varphi_n$ are surjective, the limit $X$ is compact and metrizable, and its projections are surjective ({prf:ref}`prop-inverse-limit-sequence`(1)). Choose a metric of $X$. Composites of uniform limits of homeomorphisms are uniform limits of homeomorphisms: if $g$ is uniformly close to $\varphi$ and $g'$ to $\varphi'$, then $g\circ g'$ is close to $\varphi\circ g'$, which is close to $\varphi\circ\varphi'$ by the uniform continuity of $\varphi$. So the maps $\varphi_{n,m}$ have this property as well.

The space $C(X,Y)$ of continuous maps with the metric $\|u-v\|=\sup_xd(u(x),v(x))$ is complete ({prf:ref}`prop-uniform-metric` and {prf:ref}`thm-function-space-complete`). Let $\mathcal{F}$ be the closure in it of the set of all maps $g\circ\pi_n$, where $n\in\mathbb{N}$ and $g$ is a homeomorphism of $Y$ onto itself. All maps in $\mathcal{F}$ are surjective. For $k\ge1$ let $\mathcal{F}_k$ be the set of all $u\in\mathcal{F}$ that are $\frac1k$-maps. It is open in $\mathcal{F}$ by {prf:ref}`prop-epsilon-maps`. It is also dense. To see this let $g\circ\pi_n$ be as above and $\delta>0$. By {prf:ref}`prop-inverse-limit-sequence`(3) there is $m\ge n$ such that $\pi_m$ is a $\frac1k$-map. We have $g\circ\pi_n=g\circ\varphi_{n,m}\circ\pi_m$, and there is a homeomorphism $g'$ of $Y$ with $\|g'-g\circ\varphi_{n,m}\|<\delta$. The map $g'\circ\pi_m$ belongs to $\mathcal{F}$, its distance from $g\circ\pi_n$ is less than $\delta$, and it is a $\frac1k$-map, because $g'$ is injective.

By the Baire category theorem ({prf:ref}`thm-baire-category`) there is a map $u$ in the intersection of the sets $\mathcal{F}_k$. Its fibres have the diameter $0$, so it is injective. So $u\colon X\to Y$ is a continuous bijection, and it is a homeomorphism by {prf:ref}`thm-compact-to-hausdorff`(2).
:::

:::{prf:definition} Global attractor and planar realisation
:label: def-planar-realisation

Let $\Phi\colon\mathbb{R}^2\to\mathbb{R}^2$ be a homeomorphism. A *global attractor* of $\Phi$ is a nonempty compact set $P\subseteq\mathbb{R}^2$ with $\Phi(P)=P$ such that for every compact set $C\subseteq\mathbb{R}^2$ and every open set $V\supseteq P$ there is $N\in\mathbb{N}$ with $\Phi^n(C)\subseteq V$ for all $n\ge N$. Let $X$ be a compact metrizable space and $\sigma\colon X\to X$ a homeomorphism. A *planar realisation* of $\sigma$ is a triple $(\Phi,P,E)$, where $\Phi$ is a homeomorphism of $\mathbb{R}^2$, $P$ is a global attractor of $\Phi$, and $E\colon X\to P$ is a homeomorphism with $E\circ\sigma=\Phi\circ E$.
:::

:::{prf:theorem} Inverse limits of interval maps as attractors
:label: thm-planar-realisation

For every interval map $f$ the shift $\sigma_f\colon X_f\to X_f$ has a planar realisation.
:::

:::{prf:proof}
We use the Euclidean norm of $\mathbb{R}^2$. Let $K=I\times\{0\}$. For $z\in\mathbb{R}^2$ let $c(z)$ be the nearest point of $K$ and $\varrho(z)=|z-c(z)|$. These maps are continuous. For $(x,y)\in\mathbb{R}^2$ the point $c(x,y)$ is $(x',0)$, where $x'$ is the point of $I$ nearest to $x$.

*Contractions towards the interval.* Let $\lambda\colon[0,\infty)\to[0,\infty)$ be a continuous increasing map with $\lambda(0)=0$. Let $R_\lambda(z)=z$ for $z\in K$ and

$$
R_\lambda(z)=c(z)+\frac{\lambda(\varrho(z))}{\varrho(z)}\bigl(z-c(z)\bigr)\qquad\text{for }z\notin K.
$$

The map $R_\lambda\colon\mathbb{R}^2\to\mathbb{R}^2$ moves every point on a ray that starts at $c(z)$ and all of whose points have $c(z)$ as their nearest point in $K$. So $c(R_\lambda(z))=c(z)$ and $\varrho(R_\lambda(z))=\lambda(\varrho(z))$. It is continuous, at the points of $K$ because $|R_\lambda(z)-c(z)|=\lambda(\varrho(z))$. If $\lambda$ is a homeomorphism, then $R_\lambda$ is a homeomorphism with the inverse $R_{\lambda^{-1}}$. Let $R=R_\lambda$ for $\lambda(s)=\max\{0,s-2\}$, and for $k\ge2$ let $R_k=R_{\lambda_k}$ for the homeomorphism $\lambda_k(s)=\max\{s/k,s-2\}$. If $s/k\ge s-2$, then $s\le2k/(k-1)$. So $0\le\lambda_k-\lambda\le2/(k-1)$, and $|R_k(z)-R(z)|\le2/(k-1)$ for all $z$.

*A homeomorphism that moves the interval into its graph.* For $|b|<1$ let $h_b\colon\mathbb{R}\to\mathbb{R}$ be the homeomorphism that is the identity outside $(-1,1)$ and affine on $[-1,0]$ and on $[0,1]$ with $h_b(0)=b$. Let $\beta(x)$ be $x/2$ for $0\le x\le1$, $(2-x)/2$ for $1\le x\le2$, and $0$ otherwise. Then $F_1(x,y)=(x,h_{\beta(x)}(y))$ defines a homeomorphism of $\mathbb{R}^2$ with $F_1(x,0)=(x,\frac x2)$ for $x\in I$.

For $y\in\mathbb{R}$ let $\gamma(y)=\min\{1,\max\{0,2y\}\}$, and let $\delta\colon\mathbb{R}\to I$ be the continuous function with $\delta=\gamma$ outside $(-1,1)$ and

$$
\delta(y)=
\begin{cases}
(1+y)f(0)&\text{for }-1\le y\le0,\\
f(2y)&\text{for }0\le y\le\frac12,\\
1-(2-2y)(1-f(1))&\text{for }\frac12\le y\le1.
\end{cases}
$$

Let $k_y\colon\mathbb{R}\to\mathbb{R}$ be the homeomorphism that is the identity outside $(-1,2)$ and affine on $[-1,\gamma(y)]$ and on $[\gamma(y),2]$ with $k_y(\gamma(y))=\delta(y)$. Then $F_2(x,y)=(k_y(x),y)$ defines a homeomorphism of $\mathbb{R}^2$, and $F_2(x,\frac x2)=(f(x),\frac x2)$ for $x\in I$. The homeomorphism $F=F_2\circ F_1$ satisfies $F(x,0)=(f(x),\frac x2)$ for $x\in I$. Both $F_1$ and $F_2$ are the identity outside the rectangle $B=[-1,2]\times[-1,1]$. So $F$ is the identity outside $B$ and $F(B)=B$. We have $\varrho\le\sqrt2<2$ on $B$.

*The map of the plane.* Let $G=R\circ F$. For $x\in I$ we have $G(x,0)=R(f(x),\frac x2)=(f(x),0)$. Moreover

$$
\varrho(G(z))=\max\{0,\varrho(z)-2\}\qquad\text{for all }z\in\mathbb{R}^2 .
$$ (eq-distance-decreases)

Indeed $\varrho(G(z))=\max\{0,\varrho(F(z))-2\}$. For $z\notin B$ we have $F(z)=z$, and for $z\in B$ both sides of {eq}`eq-distance-decreases` are $0$.

Let $S=\mathbb{R}^2\cup\{\infty\}$ be the one-point compactification of the plane. By {prf:ref}`thm-one-point-sphere` it is homeomorphic to the unit sphere in $\mathbb{R}^3$, in such a way that the distance of the images of $z,z'\in\mathbb{R}^2$ is

$$
\frac{2|z-z'|}{\sqrt{(1+|z|^2)(1+|z'|^2)}}\le2|z-z'| .
$$

By {eq}`eq-distance-decreases` the map $G$ extends to a continuous map $\bar G\colon S\to S$ with $\bar G(\infty)=\infty$, and $\bar G^{-1}(\{\infty\})=\{\infty\}$. The homeomorphisms $R_k\circ F$ of the plane extend to homeomorphisms of $S$ that fix $\infty$. By the estimate of $|R_k-R|$ these converge uniformly to $\bar G$. So by {prf:ref}`thm-limits-of-near-homeomorphisms` the limit $Y$ of the inverse sequence with all spaces $S$ and all bonding maps $\bar G$ is homeomorphic to $S$.

*The homeomorphism.* Let $\hat G\colon Y\to Y$ be the homeomorphism $(y_0,y_1,\dots)\mapsto(\bar G(y_0),y_0,y_1,\dots)$. A point of $Y$ that has a coordinate $\infty$ is equal to $y_\infty=(\infty,\infty,\dots)$. So $Y_0=Y\setminus\{y_\infty\}$ is the set of the points of $Y$ with all coordinates in $\mathbb{R}^2$. It is open in $Y$, and $\hat G(Y_0)=Y_0$. As $Y$ is homeomorphic to a sphere, $Y_0$ is homeomorphic to $\mathbb{R}^2$ by {prf:ref}`thm-one-point-sphere`(1). Let $v\colon Y_0\to\mathbb{R}^2$ be a homeomorphism, and let $\Phi=v\circ\hat G\circ v^{-1}$.

Let $E_0\colon X_f\to Y_0$ be the map $(x_0,x_1,\dots)\mapsto((x_0,0),(x_1,0),\dots)$. As $G(x,0)=(f(x),0)$ for $x\in I$, it is well defined. It is continuous and injective with $E_0\circ\sigma_f=\hat G\circ E_0$, and its image $P_0$ is the set of all $y\in Y_0$ with $y_n\in K$ for all $n$. So $E_0$ is a homeomorphism onto $P_0$. Let $P=v(P_0)$ and $E=v\circ E_0$. Then $P$ is compact, $\Phi(P)=P$, and $E\circ\sigma_f=\Phi\circ E$.

*The attractor.* Let $C\subseteq Y_0$ be compact and $V\subseteq Y_0$ open with $P_0\subseteq V$. For $i\in\mathbb{N}$ let $W_i$ be the set of all $y\in Y$ with $y_n\in K$ for $0\le n\le i$. These sets are closed in the compact space $Y$, they decrease, and their intersection is $P_0\subseteq V$. As $V$ is open in $Y$, there is $i$ with $W_i\subseteq V$. The function $\varrho$ is bounded on the compact set $\pi_0(C)$, by $2N$ for some $N\in\mathbb{N}$. For $y\in C$ and $0\le j\le n$ the coordinate of $\hat G^n(y)$ with the index $j$ is $G^{n-j}(y_0)$. By {eq}`eq-distance-decreases` it lies in $K$ if $n-j\ge N$. So $\hat G^n(C)\subseteq W_i\subseteq V$ for all $n\ge N+i$. Hence $P$ is a global attractor of $\Phi$.
:::

:::{prf:proposition} Planar realisations of maps below the diagonal
:label: prop-planar-realisations-below-diagonal

1. Let $f$ and $g$ be interval maps, let $(\Phi,P,E)$ be a planar realisation of $\sigma_f$, and let $h\colon X_g\to X_f$ be a conjugacy from $\sigma_g$ to $\sigma_f$. Then $(\Phi,P,E\circ h)$ is a planar realisation of $\sigma_g$.
2. Let $f$ be an interval map below the diagonal and $(\Phi,P,E)$ a planar realisation of $\sigma_f$. For every $z\in P$ the sequence $(\Phi^n(z))_{n\in\mathbb{N}}$ converges to a fixed point of $\Phi$. All fixed points of $\Phi$ belong to $P$, and $\operatorname{Fix}(\Phi)$ is homeomorphic to $\operatorname{Fix}(f)$. The homeomorphism $\Phi^{+}$ of the one-point compactification of $\mathbb{R}^2$ that extends $\Phi$ and fixes $\infty$ has topological entropy $0$.
:::

:::{prf:proof}
(1) We have $E\circ h\circ\sigma_g=E\circ\sigma_f\circ h=\Phi\circ E\circ h$.

(2) The first claim follows from {prf:ref}`lem-maps-below-diagonal`(1), applied to the thread $E^{-1}(z)$. Let $z\in\mathbb{R}^2\setminus P$. There are disjoint open sets $U$ and $V$ with $z\in U$ and $P\subseteq V$. As $P$ is a global attractor, $\Phi^n(z)\in V$ for all large $n$, so $z$ is not recurrent. In particular the fixed points of $\Phi$ lie in $P$. They correspond under $E$ to the fixed points of $\sigma_f$, and these form a space homeomorphic to $\operatorname{Fix}(f)$ by {prf:ref}`prop-interval-map-inverse-limit`(2). A recurrent point $z\in P$ is the limit of its orbit, so it is a fixed point. Hence every recurrent point of $\Phi^{+}$ is a fixed point. The one-point compactification of the plane is a compact metrizable space by {prf:ref}`thm-one-point-sphere`, and {prf:ref}`thm-recurrent-points-fixed` applies.
:::

By (1) the maps $f_\theta$ of {prf:ref}`thm-nonconjugate-crooked-maps`, which are not conjugate to each other, have a common planar realisation: the same homeomorphism $\Phi$ and the same pseudo-arc $P$ serve for all of them. So maps of the interval that are not conjugate need not give different attractors. By (2) the set of fixed points is an invariant that does distinguish attractors. Sufficiently many sets of fixed points are supplied by the next lemma.

:::{prf:lemma} Nowhere dense sets that are not homeomorphic
:label: lem-nowhere-dense-sets-of-different-type

For every infinite set $A$ of positive integers there is a compact nowhere dense set $S_A\subseteq(0,1)$ such that for $A\ne B$ the spaces $S_A\cup\{0,1\}$ and $S_B\cup\{0,1\}$ are not homeomorphic.
:::

:::{prf:proof}
For a topological space $X$ let $X^{(0)}=X$, and let $X^{(i+1)}$ be the derived set of $X^{(i)}$ in $X$ ({prf:ref}`def-derived-set`). We say that a compact set $C\subseteq\mathbb{R}$ has *height* $n\ge1$ if $C^{(n)}=\emptyset\ne C^{(n-1)}$. A set with one point has height $1$. If $D_1,D_2,\dots$ are sets of height $n$ in disjoint compact intervals that do not contain the point $p$ and converge to $p$, then $C=\{p\}\cup\bigcup_iD_i$ is compact, $C^{(i)}=\{p\}\cup\bigcup_jD_j^{(i)}$ for $i<n$, and $C^{(n)}=\{p\}$. So $C$ has height $n+1$. Hence every nondegenerate interval contains a compact countable set of height $n$, for every $n\ge1$.

*The sets.* Let $K\subseteq(0,1)$ be the image of the Cantor set under the map $x\mapsto\frac14+\frac x2$. It is compact and nowhere dense, and every neighbourhood of every point of $K$ contains uncountably many points of $K$ ({prf:ref}`thm-cantor-set-homeomorphic`). The complement of $K$ in its convex hull has infinitely many components. Their left ends belong to $K$ and are different from each other. So we can choose components $(u_n,v_n)$ for $n\ge1$, pairwise different, such that $u_n$ converges to a point $u\in K$ with $u\ne u_n$ for all $n$. We have $v_n-u_n\to0$. For $n\in A$ choose disjoint nondegenerate compact intervals $I_{n,1},I_{n,2},\dots$ in $(u_n,v_n)$ that converge to $u_n$, and in each interval $I_{n,i}$ a compact countable set $C_{n,i}$ of height $n$. Let

$$
S_A=K\cup\bigcup_{n\in A}\bigcup_{i\ge1}C_{n,i}.
$$

A sequence of points from different sets $C_{n,i}$ has a subsequence that converges to some $u_n$ or to $u$. So $S_A$ is compact. It is nowhere dense, because a nonempty open interval contained in $S_A$ would contain an open interval disjoint from $K$, and $S_A\setminus K$ is countable.

*The invariant.* Let $X=S_A\cup\{0,1\}$. The set $K$ is determined by the topology of $X$: it consists of the points all of whose neighbourhoods are uncountable, since $X\setminus K$ is open in $X$ and countable. For $i\ge0$ let $W_i$ be the intersection of $K$ with the closure of $X^{(i)}\setminus K$. A homeomorphism between two such spaces maps the corresponding sets $W_i$ onto each other. As $X\setminus K$ is open and the intervals $I_{n,i}$ do not accumulate in it, $X^{(i)}\setminus K$ is the union of the sets $C_{n,j}^{(i)}$ with $n\in A$ and $j\ge1$, together with $0$ and $1$ if $i=0$. The set $C_{n,j}^{(i)}$ is nonempty if and only if $i<n$. So

$$
W_i=\{u\}\cup\{u_n:n\in A,\ n>i\},
$$

where $u$ belongs to $W_i$ because $A$ is infinite. Hence $n\in A$ if and only if $W_{n-1}\ne W_n$, for every $n\ge1$. So $A$ is determined by the topology of $X$.
:::

:::{prf:theorem} Different pseudo-arcs as attractors with entropy zero
:label: thm-planar-pseudo-arc-attractors

There is a family of pairs $(\Phi_A,P_A)$, indexed by the infinite sets $A$ of positive integers, such that $\Phi_A$ is a homeomorphism of $\mathbb{R}^2$, $P_A\subseteq\mathbb{R}^2$ is a pseudo-arc that is a global attractor of $\Phi_A$, and the following hold.

1. For every $z\in P_A$ the sequence $(\Phi_A^n(z))_{n\in\mathbb{N}}$ converges to a fixed point of $\Phi_A$.
2. The homeomorphism of the one-point compactification of $\mathbb{R}^2$ that extends $\Phi_A$ has topological entropy $0$.
3. For $A\ne B$ the spaces $\operatorname{Fix}(\Phi_A)$ and $\operatorname{Fix}(\Phi_B)$ are not homeomorphic. In particular the restrictions of $\Phi_A$ to $P_A$ and of $\Phi_B$ to $P_B$ are not conjugate, and no homeomorphism $h$ of $\mathbb{R}^2$ with $h(P_A)=P_B$ satisfies $h\circ\Phi_A=\Phi_B\circ h$ on $P_A$.
:::

:::{prf:proof}
Let $S_A$ be the sets of {prf:ref}`lem-nowhere-dense-sets-of-different-type`. By {prf:ref}`thm-prescribed-fixed-points` there is a crooked interval map $f_A$ below the diagonal with $\operatorname{Fix}(f_A)=S_A\cup\{0,1\}$, and by {prf:ref}`thm-planar-realisation` its shift has a planar realisation $(\Phi_A,P_A,E_A)$. The space $P_A$ is homeomorphic to $X_{f_A}$, which is a pseudo-arc by {prf:ref}`prop-crooked-interval-map`. By {prf:ref}`prop-planar-realisations-below-diagonal`(2) the claims (1) and (2) hold, and $\operatorname{Fix}(\Phi_A)$ is contained in $P_A$ and homeomorphic to $S_A\cup\{0,1\}$. So the first part of (3) follows from {prf:ref}`lem-nowhere-dense-sets-of-different-type`. A conjugacy between the restrictions would map one set of fixed points homeomorphically onto the other.
:::

By (1) no orbit in such a pseudo-arc $P_A$ is dense in it. So these sets are not attractors in the narrower sense in which an attractor contains a dense orbit.

(sec-piecewise-monotone-interval-maps)=
## Piecewise monotone maps

The crooked maps constructed above have infinitely many local extrema. This is necessary.

:::{prf:definition} Piecewise monotone interval map
:label: def-piecewise-monotone-interval-map

An interval map $f$ is *piecewise monotone* if there are numbers $0=c_0<c_1<\dots<c_m=1$ such that $f$ is strictly monotone on $[c_{i-1},c_i]$ for $1\le i\le m$.
:::

:::{prf:theorem} Inverse limits of piecewise monotone maps
:label: thm-piecewise-monotone-arc

Let $f$ be a piecewise monotone interval map. The inverse limit $X_f$ contains an arc. In particular $f$ is not crooked.
:::

:::{prf:proof}
*A map $h$ with two fixed points.* We show that for $h=f$ or for $h=f^2$ there are $c<d$ in $I$ with $h(c)=0$ and $h(d)=1$. Choose $u$ and $v$ with $f(u)=1$ and $f(v)=0$. If $v<u$, we take $h=f$, $c=v$, and $d=u$. Let $u<v$. As $f(u)=1$ and $f(v)=0$, there is $c\in[u,v]$ with $f(c)=v$. As $f(c)=v>u\ge0=f(v)$, there is $d\in(c,v]$ with $f(d)=u$. Then $f^2(c)=0$ and $f^2(d)=1$, and we take $h=f^2$.

By the intermediate value theorem $h$ has a fixed point $p$ in $[0,c]$, because $h(0)\ge0$ and $h(c)\le c$, and a fixed point $p'$ in $[d,1]$, because $h(d)\ge d$ and $h(1)\le1$. So $p<p'$. The map $h$ is piecewise monotone as a composite of piecewise monotone maps.

*An arc in $X_h$.* If all points of $[p,p']$ are fixed points of $h$, the constant threads at these points form an arc. Otherwise there is an interval $(a,b)\subseteq(p,p')$ that contains no fixed points of $h$ and whose ends are fixed points. The sign of $h(x)-x$ is constant on $(a,b)$. Suppose that $h(x)>x$ for $x\in(a,b)$. There is $s\in(a,b)$ such that $h$ is strictly monotone on $[a,s]$, and as $h(s)>s>a=h(a)$, it is increasing there. So $h$ maps $[a,s]$ homeomorphically onto $[a,h(s)]\supseteq[a,s]$. Let $g\colon[a,s]\to[a,s]$ be the continuous injective map with $h(g(t))=t$ for all $t$. The map $t\mapsto(t,g(t),g^2(t),\dots)$ from $[a,s]$ to $X_h$ is continuous and injective, so its image is an arc. If $h(x)<x$ for $x\in(a,b)$, we argue in the same way with an interval $[s,b]$ on which $h$ is strictly monotone: $h$ is increasing on it, and $h([s,b])=[h(s),b]\supseteq[s,b]$.

*Conclusion.* The maps

$$
\begin{aligned}
X_f\to X_{f^2},\quad(x_0,x_1,x_2,\dots)&\mapsto(x_0,x_2,x_4,\dots),\\
X_{f^2}\to X_f,\quad(y_0,y_1,y_2,\dots)&\mapsto(y_0,f(y_1),y_1,f(y_2),y_2,\dots)
\end{aligned}
$$

are continuous and inverse to each other, so they are homeomorphisms. So $X_f$ contains an arc in both cases. By {prf:ref}`prop-hereditarily-indecomposable`(2) it is not a pseudo-arc, and $f$ is not crooked by {prf:ref}`prop-crooked-interval-map`.
:::

For maps below the diagonal one can say when the whole inverse limit is an arc.

:::{prf:theorem} Maps below the diagonal whose inverse limit is an arc
:label: thm-arc-below-diagonal

Let $f$ be an interval map below the diagonal. The connected components of $I\setminus\operatorname{Fix}(f)$ are called the gaps of $f$.

1. If $X_f$ is an arc, then $f([a,b])\subseteq[a,b]$ for every gap $(a,b)$.
2. Suppose that for every gap $(a,b)$ we have $f([a,b])\subseteq[a,b]$ and there is $r\in(a,b)$ such that $f$ is strictly increasing on $[r,b]$. Then $X_f$ is an arc.

In particular, if $f$ is piecewise monotone, $X_f$ is an arc if and only if $f([a,b])\subseteq[a,b]$ for every gap $(a,b)$.
:::

:::{prf:proof}
The ends of a gap are fixed points, because $0$ and $1$ are fixed points and $\operatorname{Fix}(f)$ is closed.

(1) Let $X_f$ be an arc, and suppose that $f(x)<a$ for some point $x$ of a gap $(a,b)$. As $f(b)=b$, there is $y\in(x,b)$ with $f(y)=a$. By {prf:ref}`prop-interval-map-inverse-limit`(5) there is a subcontinuum $C$ of $X_f$ with $\pi_0(C)=[x,y]$. It contains no fixed point of $\sigma_f$, because $[x,y]$ contains no fixed point of $f$. Under a homeomorphism $X_f\to I$ the shift corresponds to a homeomorphism $\tau$ of $I$. It has at least two fixed points, which correspond to $\mathbf{0}$ and $\mathbf{1}$. So $\tau$ is increasing, since a decreasing homeomorphism of $I$ has only one fixed point. The image of $C$ is contained in a connected component of $I\setminus\operatorname{Fix}(\tau)$, and for all points of such a component the sequence of the images under $\tau^n$ has the same limit. So $\lim_n\sigma_f^n(z)$ is the same for all $z\in C$. Let $z,z'\in C$ with $z_0=x$ and $z'_0=y$. By {prf:ref}`lem-maps-below-diagonal`(1) the limits are the constant threads at $\lim_nf^n(x)\le f(x)<a$ and at $\lim_nf^n(y)=a$. This is a contradiction.

(2) *One gap.* Let $(a,b)$ be a gap, and let $A_{(a,b)}$ be the set of all threads $x$ with $a\le x_n\le b$ for all $n$. We show that there is a homeomorphism $\gamma_{(a,b)}$ from $[a,b]$ onto $A_{(a,b)}$ that maps $a$ and $b$ to the constant threads at $a$ and $b$. By assumption $f$ restricts to a map from $[a,b]$ onto itself, and $A_{(a,b)}$ is the inverse limit of this restriction. Choose $r\in(a,b)$ such that $f$ is strictly increasing on $[r,b]$ and $f(r)>a$. Let $g\colon[a,b]\to[a,b]$ be equal to $f$ on $[r,b]$ and affine on $[a,r]$ with $g(a)=a$. Then $g$ is an increasing homeomorphism of $[a,b]$ with $g(x)<x$ on $(a,b)$, and $\pi_0\colon X_g\to[a,b]$ is a homeomorphism that turns $\sigma_g$ into $g$. By {prf:ref}`prop-maps-that-agree-near-one`, applied after rescaling $[a,b]$ to $I$, there is a conjugacy from $\sigma_g$ to the restriction of $\sigma_f$ to $A_{(a,b)}$. So there is a homeomorphism $\gamma_{(a,b)}\colon[a,b]\to A_{(a,b)}$ with $\gamma_{(a,b)}\circ g=\sigma_f\circ\gamma_{(a,b)}$. It maps the two fixed points $a$ and $b$ of $g$ to the two constant threads in $A_{(a,b)}$. For $x\in(a,b)$ we have $g^n(x)\to a$, and for a thread $z\in A_{(a,b)}$ that is not constant $\sigma_f^n(z)$ converges to the constant thread at $a$. So $\gamma_{(a,b)}(a)$ is this thread.

*All gaps.* Let $\gamma\colon I\to X_f$ be the map with $\gamma(t)=\mathbf{t}$ for $t\in\operatorname{Fix}(f)$ that is equal to $\gamma_{(a,b)}$ on $[a,b]$ for every gap $(a,b)$. It is well defined.

We show that $\gamma$ is bijective. A thread that is not constant has a coordinate that is not a fixed point. Let $x$ be such a thread and $x_n\in(a,b)$ for a gap $(a,b)$. Then $x_j\in[a,b]$ for $j\le n$, because $f([a,b])\subseteq[a,b]$. If $x_{n+1}$ did not belong to $(a,b)$, it would be a fixed point or belong to another gap $(a',b')$. In the first case $x_n=x_{n+1}$ would be a fixed point. In the second case $a'\ge b$, because $x_{n+1}\ge x_n$, and $x_n=f(x_{n+1})\ge a'\ge b$. Both are impossible. So $x_{n+1}\in(a,b)$, and by induction $x_j\in(a,b)$ for all $j\ge n$. Hence $x\in A_{(a,b)}$, and the gap $(a,b)$ is determined by $x$. So every thread that is not constant is the image of exactly one point, which lies in a gap, and the constant thread at $t$ is the image of $t$ only.

We show that $\gamma$ is continuous. This is clear at the points of the gaps. Let $t$ be a fixed point, and let $(t_i)$ be a sequence that converges to $t$. We have to show that $\gamma(t_i)\to\mathbf{t}$, and it is enough to do this for sequences of fixed points and for sequences of points in gaps. In the first case it is clear. In the second case let $t_i\in(a_i,b_i)$ for gaps $(a_i,b_i)$. If a gap $(a,b)$ occurs infinitely often, then $t\in\{a,b\}$, and the corresponding terms converge to $\gamma_{(a,b)}(t)=\mathbf{t}$. For a subsequence in which no gap occurs infinitely often, the lengths $b_i-a_i$ tend to $0$, so $a_i\to t$ and $b_i\to t$. All coordinates of $\gamma(t_i)$ lie in $[a_i,b_i]$, so $\gamma(t_i)\to\mathbf{t}$.

So $\gamma$ is a continuous bijection from $I$ onto $X_f$, and it is a homeomorphism by {prf:ref}`thm-compact-to-hausdorff`(2).

If $f$ is piecewise monotone and $(a,b)$ is a gap, there is $r\in(a,b)$ such that $f$ is strictly monotone on $[r,b]$. As $f(r)<r<b=f(b)$, it is increasing there. So the last claim follows from (1) and (2).
:::

:::{prf:example} Arcs and piecewise monotone maps
:label: ex-arcs-and-piecewise-monotone-maps

1. Let $f$ be the continuous map $I\to I$ with the values $0,\frac18,\frac12,\frac14,1$ at the points $0,\frac14,\frac12,\frac58,1$ that is affine between these points. It is piecewise monotone and below the diagonal, and $X_f$ is not an arc.
2. There is a $0$-attracted interval map with infinitely many strict local maxima whose inverse limit is an arc.
:::

:::{prf:proof}
(1) On $(0,\frac12)$ the graph of $f$ lies below the diagonal, because this holds at $\frac14$ and $f$ is affine on both sides with the fixed points $0$ and $\frac12$. On $[\frac12,\frac58]$ the map decreases from $\frac12$, and on $[\frac58,1]$ it is $x\mapsto2x-1$. So $f(x)\le x$ for all $x$, and $\operatorname{Fix}(f)=\{0,\frac12,1\}$. For the gap $(\frac12,1)$ we have $f(\frac58)=\frac14\notin[\frac12,1]$. So $X_f$ is not an arc by {prf:ref}`thm-arc-below-diagonal`(1).

(2) Let $f(x)=x^2$ on $[\frac12,1]$ and

$$
f(x)=\frac x2+\sum_{m\ge3}\max\{0,\,2^{-m-3}-|x-2^{-m}|\}\qquad\text{for }0\le x\le\tfrac12 .
$$

The $m$th term is different from $0$ only between $\frac782^{-m}$ and $\frac982^{-m}$, and these intervals are disjoint. So $f$ is continuous, and $f(\frac12)=\frac14$. For $x$ in such an interval $f(x)\le\frac x2+2^{-m-3}<x$. So $f$ is $0$-attracted. It has a strict local maximum at $2^{-m}$ for every $m\ge3$, since its slopes on the two sides are $\frac32$ and $-\frac12$. The only gap is $(0,1)$, and $f$ is strictly increasing on $[\frac12,1]$. So $X_f$ is an arc by {prf:ref}`thm-arc-below-diagonal`(2).
:::

With infinitely many local extrema the inverse limit can also be neither an arc nor a pseudo-arc. In the next example it consists of an infinite chain of continua in which two half-lines approach an arc from two sides, and of two further points, one at each end of the chain.

:::{prf:example} A chain of continua with two approaching half-lines
:label: ex-chain-of-double-sine-continua

Let $g\colon I\to I$ be the continuous map with the values $0,\frac23,\frac13,\frac23,\frac13,1$ at the points $0,\frac16,\frac13,\frac23,\frac56,1$ that is affine between these points. Let $\overline{\mathbb{R}}=\mathbb{R}\cup\{-\infty,+\infty\}$, let $G\colon\overline{\mathbb{R}}\to\overline{\mathbb{R}}$ be the map that fixes $-\infty$ and $+\infty$ with $G(j+t)=j+1+g(t)$ for $j\in\mathbb{Z}$ and $t\in I$, let $\theta\colon\overline{\mathbb{R}}\to I$ be an increasing homeomorphism, and let $f=\theta\circ G\circ\theta^{-1}$.

1. The space $X_g$ is the union of an arc $B$ and two disjoint subspaces $R_1$ and $R_2$ that are homeomorphic to $[0,\infty)$, are disjoint from $B$, and have the closures $R_1\cup B$ and $R_2\cup B$. It is not an arc.
2. The map $f$ is a $1$-attracted interval map. Its inverse limit $X_f$ is the union of $\{\mathbf{0},\mathbf{1}\}$ and of subcontinua $D_j$ with $j\in\mathbb{Z}$ that are homeomorphic to $X_g$ and do not contain $\mathbf{0}$ or $\mathbf{1}$. The intersection $D_i\cap D_j$ has one point if $|i-j|=1$, and it is empty if $|i-j|\ge2$. In particular $X_f$ is neither an arc nor a pseudo-arc.
:::

:::{prf:proof}
(1) The map $g$ is the identity on $[\frac13,\frac23]$. So the constant threads at the points of this interval form an arc $B$. Every other thread has a coordinate smaller than $\frac13$ or greater than $\frac23$, since otherwise all its coordinates would be equal. Let $R_1$ be the set of threads with a coordinate smaller than $\frac13$. As $g\ge\frac13$ on $[\frac16,1]$ and $g(s)=4s$ on $[0,\frac16]$, a number $s<\frac13$ has exactly one preimage under $g$, which is $s/4$. So if $x_n<\frac13$ for a thread $x$, then $x_m=4^{n-m}x_n$ for all $m\ge n$. For $s\in[0,\infty)$ let $\gamma(s)$ be the thread whose coordinates with large indices $n$ are $4^{-n}s$. Then $\gamma\colon[0,\infty)\to R_1$ is a bijection. It is continuous, since its coordinates are continuous, and its inverse is given by $x\mapsto4^nx_n$ on the open subset $\{x:x_n<\frac13\}$ of $X_g$. So $\gamma$ is a homeomorphism onto $R_1$.

Let $4^n/6\le s\le4^{n+1}/6$ for some $n\ge1$. The coordinate of $\gamma(s)$ with the index $n+1$ is $4^{-n-1}s\in[\frac1{24},\frac16]$. So the coordinate with the index $n$ is $4^{-n}s\in[\frac16,\frac23]$. The coordinate with the index $n-1$ is $g(4^{-n}s)\in[\frac13,\frac23]$, and it takes all values in $[\frac13,\frac23]$. The coordinates with smaller indices have the same value, because $g$ is the identity on $[\frac13,\frac23]$. For $n\to\infty$ we see that the accumulation points of $\gamma(s)$ for $s\to\infty$ are the points of $B$. So the closure of $R_1$ is $R_1\cup B$. As $g(1-t)=1-g(t)$, the reflection $(x_n)\mapsto(1-x_n)$ maps $X_g$ onto itself and $R_1$ onto the set $R_2$ of threads with a coordinate greater than $\frac23$. The sets $R_1$ and $R_2$ are disjoint, because all late coordinates are smaller than $\frac13$ in the first case and greater than $\frac23$ in the second. In an arc every subspace that is an arc has interior points. But $B$ has no interior points in $X_g$, since it is contained in the closure of $R_1$ and $R_1\cap B=\emptyset$. So $X_g$ is not an arc.

(2) The definitions of $G$ at the integers agree, since $g(0)=0$ and $g(1)=1$. For $t\in[0,1)$ we have $G(j+t)\ge j+1>j+t$. So $f$ is a $1$-attracted interval map. We describe threads of $f$ by the sequences $x$ in $\overline{\mathbb{R}}$ with $G(x_{n+1})=x_n$. If a coordinate is $\pm\infty$, the thread is constant. Let all coordinates be real. The map $G$ maps $[i,i+1]$ onto $[i+1,i+2]$, and as $g^{-1}(\{0\})=\{0\}$ and $g^{-1}(\{1\})=\{1\}$, only the integer $i$ is mapped to $i+1$. Let $D_j$ be the set of all sequences $x$ with $x_n\in[j-n,j-n+1]$ for all $n$. The map $x\mapsto(x_n-j+n)_{n\in\mathbb{N}}$ is a homeomorphism from $D_j$ onto $X_g$. If $x_0$ is not an integer and $x_0\in(j,j+1)$, then $x_n\in(j-n,j-n+1)$ for all $n$, so $x$ belongs to $D_j$ and to no other of these sets. If $x_0=j$ is an integer, then $x_n=j-n$ for all $n$, and $x$ belongs to $D_j$ and to $D_{j-1}$ and to no other of these sets. So the claims on $X_f$ and the sets $D_j$ hold. Every nondegenerate subcontinuum of an arc is an arc, so $X_f$ is not an arc by (1). It contains an arc, so it is not a pseudo-arc ({prf:ref}`prop-hereditarily-indecomposable`(2)).
:::

In this example the two constant threads lie outside the chain. No other choice of the continua can avoid this, and that is so for all $1$-attracted maps.

:::{prf:proposition} Two half-lines that approach an arc
:label: prop-continua-with-two-half-lines

Let $h$ be a $1$-attracted interval map, and let $D$ be a subcontinuum of $X_h$ that is the union of an arc $A$ and two disjoint subspaces $S_1$ and $S_2$ that are homeomorphic to $[0,\infty)$, are disjoint from $A$, and have the closures $S_1\cup A$ and $S_2\cup A$. Then $D$ contains neither $\mathbf{0}$ nor $\mathbf{1}$. So $X_h$ is not a union of such subcontinua.
:::

:::{prf:proof}
*The arc $A$.* We show that $A$ is the intersection of all subcontinua of $D$ that are neither a point nor an arc. Let $C$ be such a subcontinuum. It is contained neither in $A$ nor in $S_1$ nor in $S_2$, since all subcontinua of these spaces are points or arcs. By symmetry we may assume that $C$ meets $S_1$. Let $\gamma\colon[0,\infty)\to S_1$ be a homeomorphism, and let $\gamma(s)\in C$. Let $s'>s$. As $S_1=D\setminus(S_2\cup A)$ is open in $D$, so is $\gamma([0,s'))$, and the closure of this set is $\gamma([0,s'])$. So $\gamma(s')\in C$, since otherwise $C$ would be the union of two disjoint nonempty open subsets. Hence $C$ contains $\gamma([s,\infty))$ and its closure. This closure contains $A$, because $A$ is contained in the closure of $S_1$ and disjoint from the compact set $\gamma([0,s])$. So $A\subseteq C$. Conversely, for $s\ge0$ let $C_s$ be the union of $A$ and the images of $[s,\infty)$ in $S_1$ and $S_2$. It is a subcontinuum of $D$. The arc $A$ has no interior points in $C_s$, since it is contained in the closure of $C_s\setminus A$. So $C_s$ is not an arc, because every arc that is contained in an arc has interior points in it. The intersection of the sets $C_s$ is $A$.

In particular $D=C_0$ is not an arc, and every homeomorphism of $D$ onto itself maps $A$ onto itself.

*Subcontinua that contain a constant thread.* By the reflection $x\mapsto1-x$, {prf:ref}`lem-maps-below-diagonal` gives the following facts on $h$. We have $h^{-1}(\{0\})=\{0\}$. The coordinates of every thread decrease, and they converge to $0$ if the thread is not $\mathbf{1}$. For $c\in(0,1]$ the minimum of $h^n$ on $[c,1]$ tends to $1$ for $n\to\infty$. If two subcontinua $C$ and $C'$ of $X_h$ contain $\mathbf{0}$, one of them is contained in the other. For the intervals $\pi_n(C)$ and $\pi_n(C')$ have the left end $0$, so one of them is contained in the other, and one of the two inclusions holds for infinitely many $n$. By {prf:ref}`prop-interval-map-inverse-limit`(4) it holds for $C$ and $C'$. The same is true of two subcontinua that contain $\mathbf{1}$.

*The case $\mathbf{0}\in D$ and $\mathbf{1}\notin D$.* Let $\pi_n(D)=[0,d_n]$. The sequence $(d_n)$ is decreasing. Let $d$ be its limit. By {prf:ref}`prop-interval-map-inverse-limit`(4), applied to $\{\mathbf{1}\}$ and $D$, we have $d<1$. As $h([0,d_{n+1}])=[0,d_n]$ for all $n$, the continuity of $h$ gives $h([0,d])=[0,d]$. So $h(d)\le d$, and hence $d=0$. No $d_n$ is $0$, since otherwise $\pi_m(D)=\{0\}$ for all $m$. The continuum $\sigma_h^{-n}(D)$ contains $\mathbf{0}$, and $\pi_k(\sigma_h^{-n}(D))=\pi_{n+k}(D)=[0,d_{n+k}]$. If $n$ is so large that $d_n<d_0$, then $D\not\subseteq\sigma_h^{-n}(D)$, so $\sigma_h^{-n}(D)\subseteq D$. As $\sigma_h^{-n}(D)$ is homeomorphic to $D$, it is neither a point nor an arc, and $A\subseteq\sigma_h^{-n}(D)$. So $\pi_k(A)\subseteq[0,d_{n+k}]$ for every $k$ and all large $n$. Hence $A=\{\mathbf{0}\}$, a contradiction.

*The case $\mathbf{1}\in D$ and $\mathbf{0}\notin D$.* There is $j$ with $\pi_j(D)\ne\{1\}$. We may replace $D$ by $\sigma_h^{-j}(D)$ and assume that $j=0$. Let $c$ be the least element of $\pi_0(D)$. We have $c<1$, and $c>0$, because the only thread with the coordinate $x_0=0$ is $\mathbf{0}$. For $n\ge k$ we have $\pi_k(\sigma_h^n(D))=h^{n-k}([c,1])$, and the least element of this interval tends to $1$ for $n\to\infty$. So for all large $n$ we have $D\not\subseteq\sigma_h^n(D)$, hence $\sigma_h^n(D)\subseteq D$ and $A\subseteq\sigma_h^n(D)$. Therefore $\pi_k(A)=\{1\}$ for every $k$, and $A=\{\mathbf{1}\}$, a contradiction.

*The case $\mathbf{0},\mathbf{1}\in D$.* Then $\pi_n(D)=I$ for all $n$, and $D=X_h$ by {prf:ref}`prop-interval-map-inverse-limit`(4). So $\sigma_h(A)=A$. The arc $A$ contains a thread $x$ that is different from $\mathbf{0}$ and $\mathbf{1}$. For $n\to\infty$ the threads $\sigma_h^n(x)$ converge to $\mathbf{1}$ and the threads $\sigma_h^{-n}(x)$ to $\mathbf{0}$. So $\mathbf{0},\mathbf{1}\in A$, and as before $A=X_h=D$. This is a contradiction, since $S_1$ is not empty.
:::

In particular the space $X_f$ of {prf:ref}`ex-chain-of-double-sine-continua` is not a union of subcontinua of this kind, although it is the union of the continua $D_j$, which are of this kind, and the two points $\mathbf{0}$ and $\mathbf{1}$.

% history

For a long time it was not known whether the pseudo-arc is the inverse limit of a single map of the interval (p. 176 of {cite}`DrwiegaOprocha2014`). Henderson constructed such a map in 1964. It is obtained from $x\mapsto x^2$ by cutting V-shaped notches into the graph, one after the other, so that suitable iterates become crooked, and the notches accumulate at the point $(1,1)$ (pp. 421–425 of {cite}`Henderson1964`). All orbits of this map, except that of the point $1$, converge to $0$ (p. 1165 of {cite}`MincTransue1991`). {prf:ref}`thm-crooked-map-below-diagonal` follows Henderson's idea. The form given here allows the map to be prescribed on an interval $[0,c]$ and uses crookedness between two values, a notion that occurs in the work of Minc and Transue (p. 1166 of {cite}`MincTransue1991`).

Crooked maps with more complicated orbits came later. Minc and Transue constructed in 1991 a map with a dense orbit whose inverse limit is the pseudo-arc, which answered a question of Barge of 1988 (p. 1165 of {cite}`MincTransue1991`). Činč and Oprocha proved in 2022 that, among the continuous maps of the interval that preserve Lebesgue measure, those whose inverse limit is the pseudo-arc form a residual set (Theorem 1.1 of {cite}`CincOprocha2022`). The entropy of crooked maps is restricted: by a theorem of Mouron of 2012 the map and its shift have either both entropy $0$ or both entropy $\infty$, and Mouron notes that Henderson's map has entropy $0$ (p. 35 and Corollary 13 of {cite}`Mouron2012`). Homeomorphisms of the pseudo-arc of every entropy in $[0,\infty]$ were constructed by Boroński, Činč, and Oprocha, in answer to a question of Barge of 1989 (Question 1 and Theorem 1.1 of {cite}`BoronskiCincOprocha2026`).

Mahavier had shown in 1969 that piecewise monotone maps do not give pseudo-arcs: every nondegenerate subcontinuum of their inverse limits contains an arc (Theorem, p. 587 of {cite}`Mahavier1969`). Anušić and Činč determined in 2021 when the inverse limit of a piecewise monotone map is itself an arc, by the limits of the orbits (Theorem B.8 of {cite}`AnusicCinc2021`). Greenwood and Štimac gave a characterisation for all maps in 2022 (Theorem 4.7 of {cite}`GreenwoodStimac2022`).

Drwięga and Oprocha remarked in 2014 that Henderson's construction was probably the only known one that gives a pseudo-arc and a map with entropy zero (pp. 176–177 of {cite}`DrwiegaOprocha2014`). Činč took this up in 2024 and asked for maps with these properties that are not conjugate to Henderson's (pp. 1–2 of {cite}`Cinc2024`). The names for the maps below the diagonal and the $0$-attracted maps are taken from this work, with small changes. It states that there are uncountably many crooked $0$-attracted maps of which no two are conjugate, and uncountably many crooked maps below the diagonal with the set of fixed points $S\cup\{0,1\}$ for suitable sets $S$ (Theorems 4.1, 4.2, and 4.3 of {cite}`Cinc2024`). Its main tool is a criterion for crookedness by one component of an upper slice (Lemmas 4.5 and 4.6 and Theorem 4.4 of {cite}`Cinc2024`). The first version of the work, with the title *Henderson-like interval maps*, contains the same main statements, partly with other numbers {cite:p}`Cinc2024Henderson`.

A preprint of Lupini posted on Zenodo {cite:p}`LupiniUpper2026` shows that this criterion is false in one direction, by the map of {prf:ref}`thm-terminal-components-insufficient` and by {prf:ref}`ex-three-fixed-points`. It replaces the criterion by {prf:ref}`prop-crookedness-on-components` and {prf:ref}`thm-upper-slice-criterion`, and it proves the results on uncountable families by other means. It also contains the description of the composant in {prf:ref}`prop-terminal-intervals`, {prf:ref}`prop-attracted-point`, the corrected statements on piecewise monotone maps in {prf:ref}`thm-arc-below-diagonal` and the two examples after it, and {prf:ref}`prop-continua-with-two-half-lines`. The preprint has not been refereed. The page follows it, with several different proofs. The estimate in the proof of {prf:ref}`thm-terminal-components-insufficient` is shorter, {prf:ref}`prop-finitely-many-fixed-points` gives a necessary and sufficient condition where the preprint has a sufficient one, {prf:ref}`thm-prescribed-fixed-points` is proved by collapsing intervals and not by inserting fixed points, and the entropy is computed without the variational principle.

A theorem of Block of 1975 realises inverse limits of maps that need not be injective by diffeomorphisms. Let $f$ be a continuously differentiable map of a compact manifold $M$ without boundary into itself, and suppose that the orbit of every point at which the derivative of $f$ is not invertible approaches the orbit of a periodic point at which all eigenvalues of the derivative of $f^n$, where $n$ is the period, have absolute value less than one. Then a tubular neighbourhood of $M$ in a sphere has a diffeomorphism onto a subset of itself that is conjugate, on its nonwandering set, to the shift of the inverse limit of the restriction of $f$ to the nonwandering set of $f$ (Theorem A, p. 403, with the proof on pp. 406–408 of {cite}`Block1975`). Block describes this as a generalisation of a theorem and a construction of Williams of 1967 (p. 403 of {cite}`Block1975`). A transitive map of an interval has no attracting periodic orbit, and Misiurewicz remarks that the results of Block do not help with such maps (p. 24 of {cite}`Misiurewicz1985`). Misiurewicz proved in 1985 that every manifold of dimension at least $2$ has a homeomorphism with an attractor on which it is conjugate to the shift of the inverse limit of the map $t\mapsto1-|2t-1|$, and that in dimension at least $3$ it can be taken to be an infinitely differentiable diffeomorphism (Theorems A and B, p. 24 of {cite}`Misiurewicz1985`). Szczechla obtained in 1989 continuously differentiable diffeomorphisms of every manifold of dimension $2$ for a class of piecewise monotone maps, namely those for which no nondegenerate interval is mapped injectively by all iterates, and whose turning points have finite orbits and are never mapped to turning points (Theorem A, p. 2 of {cite}`Szczechla1989`). The attractors in these theorems attract a neighbourhood, and not necessarily every compact set. In the theorem of Szczechla the map on the attractor need not be topologically transitive, and he calls such a set a quasiattractor. For the same maps his Theorem B gives a continuously differentiable embedding of the plane in itself with such a set that attracts the whole plane (Theorem B, p. 2 of {cite}`Szczechla1989`). The maps are piecewise monotone, so their inverse limits are not pseudo-arcs ({prf:ref}`thm-piecewise-monotone-arc`). That the inverse limit of every interval map occurs as a global attractor in the plane was shown by Barge and Martin in 1990 {cite:p}`BargeMartin1990`. Their proof rests on a theorem of Brown of 1960 on inverse limits of maps that are uniform limits of homeomorphisms (Theorem 4 of {cite}`brownApplicationsApproximationTheorem1960`), here {prf:ref}`thm-limits-of-near-homeomorphisms`. The short proof of that theorem by the Baire category theorem is taken from Boyland, de Carvalho, and Hall, who adapt an argument of Ancel (Theorem 2.2 of {cite}`BoylandCarvalhoHall2013`); they also treat families of maps that depend on a parameter. Činč and Oprocha found uncountably many dynamically different embeddings of the pseudo-arc in the plane as attractors, for maps that preserve Lebesgue measure (Theorem 1.5 of {cite}`CincOprocha2022`). The embeddings of {prf:ref}`thm-planar-pseudo-arc-attractors` are distinguished by their sets of fixed points, as in the preprint of Lupini, where a planar realisation is taken from the literature; here it is constructed.
