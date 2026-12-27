(sec-chainable-continua)=
# Chainable continua

A chainable continuum is a compact connected metrizable space that can be covered by arbitrarily fine chains, that is, by finite sequences of small open sets in which two different sets meet exactly when they are neighbours. Closed intervals are chainable, and at every fixed scale a chainable continuum with more than one point looks like an interval: for every $\varepsilon>0$ it has a continuous map onto
$[0,1]$ whose fibres have diameters less than $\varepsilon$. As a whole the space can be much more complicated. The Knaster continuum of {prf:ref}`ex-knaster-continuum` is chainable, although it is not the union of two proper subcontinua, and the pseudo-arc ({prf:ref}`def-pseudo-arc`) is chainable, although it contains no arc.

This page contains

1. limits of inverse sequences and maps with small fibres ({prf:ref}`prop-inverse-limit-sequence` and {prf:ref}`prop-epsilon-maps`);
1. the description of chainable continua by maps onto the interval and as inverse limits of intervals ({prf:ref}`prop-chainable-epsilon-maps` and {prf:ref}`thm-chainable-inverse-limit`), and the example of the Knaster continuum ({prf:ref}`ex-knaster-continuum`);
1. the theorem that the subcontinua of a chainable continuum, and its images under continuous maps with connected fibres, are chainable ({prf:ref}`thm-chainable-permanence`), and the behaviour of intersections and unions of subcontinua ({prf:ref}`prop-chainable-subcontinua`);
1. the fixed-point theorem for chainable continua ({prf:ref}`thm-chainable-coincidence`) and their embedding in the plane ({prf:ref}`thm-chainable-planar`).

Continua are compact connected metrizable spaces ({prf:ref}`def-continuum`). On this page $I$ is the interval $[0,1]$, and for a continuum $X$ the letter $d$ stands for any metric that defines its topology. Continuous maps between compact metric spaces are uniformly continuous ({prf:ref}`thm-heine-cantor`).

(sec-inverse-sequences-continua)=
## Inverse sequences and maps with small fibres

Chainable continua are described below as limits of inverse sequences of intervals. The projections from such a limit to the intervals need not be injective, but their fibres become arbitrarily small. This first part contains what is needed about inverse sequences and about maps of this kind.

:::{prf:definition} Limit of an inverse sequence
:label: def-inverse-limit-sequence

An *inverse sequence* $(X_n,\varphi_n)_{n\in\mathbb{N}}$ of topological spaces consists of topological spaces $X_n$ and continuous maps $\varphi_n\colon X_{n+1}\to X_n$, its *bonding maps*. For $n\le m$ let $\varphi_{n,m}=\varphi_n\circ\varphi_{n+1}\circ\dots\circ\varphi_{m-1}\colon X_m\to X_n$, where $\varphi_{n,n}$ is the identity. The *limit* of the inverse sequence is the subspace

$$
\varprojlim(X_n,\varphi_n)=\Bigl\{(x_n)_{n\in\mathbb{N}}\in\prod_{n\in\mathbb{N}}X_n:\varphi_n(x_{n+1})=x_n\text{ for all }n\in\mathbb{N}\Bigr\}
$$

of the product. The restrictions $\pi_n$ of the projections to the limit satisfy $\pi_n=\varphi_{n,m}\circ\pi_m$ for $n\le m$.
:::

:::{prf:definition} Map with small fibres
:label: def-epsilon-map

Let $X$ be a compact metric space, $Y$ a Hausdorff space, and $\varepsilon>0$. An *$\varepsilon$-map* from $X$ to $Y$ is a continuous map $f\colon X\to Y$ such that $f^{-1}(\{y\})$ has a diameter less than $\varepsilon$ for every $y\in Y$. An $\varepsilon$-map need not be surjective.
:::

:::{prf:proposition} Limits of inverse sequences
:label: prop-inverse-limit-sequence

Let $(X_n,\varphi_n)_{n\in\mathbb{N}}$ be an inverse sequence of nonempty compact metrizable spaces with surjective bonding maps, and let $X$ be its limit.

1. The space $X$ is compact and metrizable, and every projection $\pi_n\colon X\to X_n$ is surjective.
1. The sets $\pi_n^{-1}(U)$ with $n\in\mathbb{N}$ and $U\subseteq X_n$ open form a base of $X$. If $A$ and $B$ are closed subsets of $X$ and $\pi_n(A)\subseteq\pi_n(B)$ for infinitely many $n$, then $A\subseteq B$.
1. For every metric that defines the topology of $X$ and every $\varepsilon>0$ there is $n\in\mathbb{N}$ such that $\pi_m$ is an $\varepsilon$-map for every $m\ge n$.
1. If all spaces $X_n$ are continua, $X$ is a continuum.

:::

:::{prf:proof}
(1) The product of the spaces $X_n$ is compact and metrizable, and $X$ is a closed subset of it, because the maps $\varphi_n$ and the projections are continuous. Let $t\in X_n$. There are points $x_m\in X_m$ for $m\ge n$ with $x_n=t$ and $\varphi_m(x_{m+1})=x_m$. With $x_k=\varphi_{k,n}(t)$ for $k<n$ they form a point $x\in X$ with $\pi_n(x)=t$.

(2) Finite intersections of sets $\pi_{n_i}^{-1}(U_i)$ form a base of $X$. If $m\ge n_i$ for all $i$, such an intersection is $\pi_m^{-1}(U)$ with $U=\bigcap_i\varphi_{n_i,m}^{-1}(U_i)$. This proves the first claim, and it shows that $m$ can be taken as large as we want. If $x\in A\setminus B$, there is therefore a number $n$ with $\pi_n(A)\subseteq\pi_n(B)$ and an open set $U\subseteq X_n$ such that $\pi_n^{-1}(U)$ contains $x$ and is disjoint from $B$. Then $\pi_n(x)\in U$ does not belong to $\pi_n(B)$, a contradiction.

(3) By (2) and compactness, $X$ is a union of finitely many sets $\pi_{n_i}^{-1}(U_i)$ of diameter less than $\varepsilon$. Let $m\ge n_i$ for all $i$. If $\pi_m(x)=\pi_m(y)$ and $x\in\pi_{n_i}^{-1}(U_i)$, then $y\in\pi_{n_i}^{-1}(U_i)$, so $d(x,y)<\varepsilon$. The fibres of $\pi_m$ are compact, so their diameters are attained and less than $\varepsilon$.

(4) Suppose that $X$ is the union of disjoint nonempty closed sets $A$ and $B$. As $X_n=\pi_n(A)\cup\pi_n(B)$ is connected, $\pi_n(A)$ and $\pi_n(B)$ are not disjoint. So the compact sets $\{(a,b)\in A\times B:\pi_n(a)=\pi_n(b)\}$ are not empty. They decrease with $n$, so they have a common element $(a,b)$ by {prf:ref}`prop-compact-intersections`. Then $a=b$, a contradiction.
:::

:::{prf:proposition} Maps with small fibres
:label: prop-epsilon-maps

Let $X$ and $Y$ be compact metric spaces, $f\colon X\to Y$ a continuous map, and $\varepsilon>0$.

1. The map $f$ is an $\varepsilon$-map if and only if there is $\delta>0$ such that $d(f(a),f(b))<\delta$ implies $d(a,b)<\varepsilon$ for all $a,b\in X$.
1. Let $f$ be an $\varepsilon$-map and let $\delta$ be as in (1). Let $g\colon X\to Z$ and $k\colon Z\to Y$ be continuous maps, where $Z$ is a compact metric space, with $d(k(g(a)),f(a))<\delta/2$ for all $a\in X$. Then $g$ is an $\varepsilon$-map.

In particular the set of $\varepsilon$-maps is open in the space $C(X,Y)$ of continuous maps with the metric $(f,g)\mapsto\sup_{a\in X}d(f(a),g(a))$.
:::

:::{prf:proof}
(1) The set of all $(a,b)\in X\times X$ with $d(a,b)\ge\varepsilon$ is compact. If $f$ is an $\varepsilon$-map, the continuous function $(a,b)\mapsto d(f(a),f(b))$ has no zero on this set, and $\delta$ can be its minimum there, or any positive number if the set is empty. Conversely let $\delta$ have the property. Fibres of $f$ are compact, so the diameter of a nonempty fibre is $d(a,b)$ for two of its points, and it is less than $\varepsilon$.

(2) If $g(a)=g(b)$, then $d(f(a),f(b))<\delta$ and so $d(a,b)<\varepsilon$. As fibres are compact, their diameters are less than $\varepsilon$. The last claim is the case that $k$ is the identity of $Y$.
:::

The next lemma constructs a map to the limit of an inverse sequence from maps to its terms that are compatible with the bonding maps only up to small errors.

:::{prf:lemma} Approximate threads
:label: lem-approximate-threads

Let $(X_n,\varphi_n)_{n\in\mathbb{N}}$ be an inverse sequence of nonempty compact metric spaces and $(\theta_n)_{n\in\mathbb{N}}$ a sequence of positive numbers. For $n\in\mathbb{N}$ let $\delta_n>0$ be such that $d(s,t)<\delta_n$ implies $d(\varphi_{k,n}(s),\varphi_{k,n}(t))<2^{-n-3}\theta_k$ for all $s,t\in X_n$ and $k\le n$. Let $A$ be a nonempty compact space, $N\in\mathbb{N}$, and let $x_n\colon A\to X_n$, for $n\ge N$, be continuous maps with

$$
d\bigl(\varphi_n(x_{n+1}(a)),x_n(a)\bigr)<\delta_n\qquad\text{for all }a\in A\text{ and }n\ge N.
$$

1. There is a continuous map $y\colon A\to\varprojlim(X_n,\varphi_n)$ such that $d(\pi_n(y(a)),x_n(a))\le\theta_n/4$ for all $a\in A$ and $n\ge N$. If $a\in A$ satisfies $\varphi_n(x_{n+1}(a))=x_n(a)$ for all $n\ge N$, then $\pi_n(y(a))=x_n(a)$ for all $n\ge N$.
1. If all maps $\varphi_n$ and $x_n$ are surjective, $y$ is surjective.

:::

The number $\delta_n$ depends only on $\theta_0,\dots,\theta_n$ and on the maps $\varphi_k$ with $k<n$. So the lemma can also be applied to a sequence that is constructed step by step, where the spaces and maps with larger indices are chosen later.

:::{prf:proof}
(1) For $m\ge k\ge N$ let $y_{k,m}=\varphi_{k,m}\circ x_m$. By the choice of $\delta_m$ we have

$$
d(y_{k,m+1}(a),y_{k,m}(a))=d\bigl(\varphi_{k,m}(\varphi_m(x_{m+1}(a))),\varphi_{k,m}(x_m(a))\bigr)<2^{-m-3}\theta_k.
$$

So $(y_{k,m})_{m\ge k}$ converges uniformly to a continuous map $y_k\colon A\to X_k$, and $d(y_k(a),x_k(a))\le\sum_{m\ge k}2^{-m-3}\theta_k\le\theta_k/4$. From $\varphi_k\circ y_{k+1,m}=y_{k,m}$ we obtain $\varphi_k\circ y_{k+1}=y_k$. Let $y_k=\varphi_{k,N}\circ y_N$ for $k<N$. Then $y(a)=(y_k(a))_{k\in\mathbb{N}}$ defines a continuous map to the limit. In the case of the second claim $y_{k,m}(a)=x_k(a)$ for all $m\ge k$.

(2) Let $k\ge N$ and $t\in X_k$. The maps $y_{k,m}$ are surjective, so there are $a_m\in A$ with $y_{k,m}(a_m)=t$. The image of $y_k$ is compact, and the distance of $t$ to it is at most $d(t,y_k(a_m))=d(y_{k,m}(a_m),y_k(a_m))$, which tends to $0$. So $t$ belongs to the image, and $\pi_k(y(A))=X_k$ for all $k\ge N$. By {prf:ref}`prop-inverse-limit-sequence`(2) the closed set $y(A)$ is the whole limit.
:::

(sec-chains-inverse-limits)=
## Chains, maps onto the interval, and inverse limits

:::{prf:definition} Chainable continuum
:label: def-chainable-continuum

A *chain* in a topological space is a finite sequence $(U_1,\dots,U_n)$ of nonempty open sets, its *links*, such that $U_i\cap U_j\ne\emptyset$ if and only if $|i-j|\le1$. A continuum $X$ is *chainable* if for every open cover $\mathcal{U}$ of $X$ there is a chain with union $X$ each of whose links is contained in an element of $\mathcal{U}$. Chainable continua are also called *arc-like* or *snake-like*.
:::

By {prf:ref}`thm-lebesgue-number`, $X$ is chainable if and only if for every $\varepsilon>0$ it is the union of a chain whose links have diameters less than $\varepsilon$. A continuum with only one point is chainable.

:::{prf:lemma} Chains from covers
:label: lem-chain-from-cover

Let $X$ be a connected space and let $V_1,\dots,V_m$ be open sets with union $X$ such that $V_i\cap V_j=\emptyset$ if $|i-j|\ge2$. The nonempty sets among them have consecutive indices, and they form a chain.
:::

:::{prf:proof}
Let $V_i$ and $V_k$ be nonempty and $i\le j<k$. The open sets $V_1\cup\dots\cup V_j$ and $V_{j+1}\cup\dots\cup V_m$ are not empty and have the union $X$, so they are not disjoint. Their intersection is $V_j\cap V_{j+1}$ by the assumption. So $V_j\cap V_{j+1}\ne\emptyset$ for all $j$ with $i\le j<k$.
:::

:::{prf:proposition} Chainable continua and maps onto the interval
:label: prop-chainable-epsilon-maps

A nondegenerate continuum $X$ is chainable if and only if for every $\varepsilon>0$ there is a surjective $\varepsilon$-map from $X$ to $I$.
:::

:::{prf:proof}
Let $X$ be chainable and $0<\varepsilon<\operatorname{diam}X$. Let $(U_1,\dots,U_n)$ be a chain with union $X$ whose links have diameters less than $\varepsilon$. So no link is equal to $X$, and the functions $f_i(x)=d(x,X\setminus U_i)$ are continuous, with $f_i(x)>0$ if and only if $x\in U_i$. Let

$$
g(x)=\frac{\sum_{i=1}^ni\,f_i(x)}{\sum_{i=1}^nf_i(x)}.
$$

A point $x$ that belongs to only one link $U_i$ has $g(x)=i$. A point of $U_i\cap U_{i+1}$ belongs to no other link, and $i<g(x)<i+1$. So every fibre of $g$ is contained in a link, and $g$ is an $\varepsilon$-map. Its image is a compact interval $[u,v]$. We have $u<v$, because $\operatorname{diam}X>\varepsilon$. So $x\mapsto(g(x)-u)/(v-u)$ is a surjective $\varepsilon$-map from $X$ to $I$.

Conversely let $f\colon X\to I$ be a surjective $\varepsilon$-map, and let $\delta$ be as in {prf:ref}`prop-epsilon-maps`(1). For $n\ge1$ and $1\le k\le n$ let $J_k$ be the set of all $t\in I$ with $\frac{k-1}n-\frac1{4n}<t<\frac kn+\frac1{4n}$. These open sets cover $I$, and $J_i\cap J_j\ne\emptyset$ if and only if $|i-j|\le1$. As $f$ is surjective, $(f^{-1}(J_1),\dots,f^{-1}(J_n))$ is a chain with union $X$. If $\frac3{2n}<\delta$, its links have diameters at most $\varepsilon$.
:::

:::{prf:definition} End points and marked chainable continua
:label: def-end-point-chainable

Let $X$ be a nondegenerate chainable continuum. A point $p\in X$ is an *end point* of $X$ if for every $\varepsilon>0$ there is a surjective $\varepsilon$-map $f\colon X\to I$ with $f(p)=0$. Two points $p,q\in X$ are *opposite end points* of $X$ if for every $\varepsilon>0$ there is a surjective $\varepsilon$-map $f\colon X\to I$ with $f(p)=0$ and $f(q)=1$.

Let $F$ be a subset of $\{0,1\}$. An *$F$-marked chainable continuum* is a nondegenerate chainable continuum $X$ with a point $x_i\in X$ for every $i\in F$, such that for every $\varepsilon>0$ there is a surjective $\varepsilon$-map $f\colon X\to I$ with $f(x_i)=i$ for all $i\in F$. A continuous map $f\colon X\to Y$ of $F$-marked chainable continua is *marked* if $f(x_i)=y_i$ for all $i\in F$. The interval $I$ is marked by the points $i\in F$.
:::

So for $F=\emptyset$ there are no points and no conditions on them, for $F=\{0\}$ the point $x_0$ is an end point, and for $F=\{0,1\}$ the points $x_0$ and $x_1$ are opposite end points. The map $t\mapsto1-t$ of $I$ exchanges $0$ and $1$, so the case $F=\{1\}$ is not different from the case $F=\{0\}$. These notions do not depend on the metric, because the identity of $X$ is uniformly continuous for any two metrics that define its topology.

:::{prf:lemma} Factorisation through maps with small fibres
:label: lem-epsilon-map-factorisation

Let $X$ be a compact metric space, $f\colon X\to I$ a continuous surjective map, and $\delta>0$. There is $\eta>0$ with the following property. If $x\colon X\to I$ is a surjective $\eta$-map, there is a continuous surjective map $\varphi\colon I\to I$ with $|\varphi(x(a))-f(a)|<\delta$ for all $a\in X$. If moreover $F\subseteq\{0,1\}$ and for every $i\in F$ there is a point $a\in X$ with $f(a)=x(a)=i$, then $\varphi$ can be chosen with $\varphi(i)=i$ for $i\in F$.
:::

:::{prf:proof}
We may assume that $\delta\le1$. Let $\eta>0$ be such that $d(a,b)<\eta$ implies $|f(a)-f(b)|<\delta/4$, and let $x$ be a surjective $\eta$-map. By {prf:ref}`prop-epsilon-maps`(1) there is $\theta>0$ such that $|x(a)-x(b)|<\theta$ implies $d(a,b)<\eta$. Let $0=t_0<t_1<\dots<t_m=1$ be numbers with $t_j-t_{j-1}<\theta$, and let $a_j\in X$ be points with $x(a_j)=t_j$. If $0\in F$, we choose $a_0$ with $f(a_0)=0$, and if $1\in F$, we choose $a_m$ with $f(a_m)=1$. Let $\psi\colon I\to I$ be the continuous map with $\psi(t_j)=f(a_j)$ that is affine on the intervals $[t_{j-1},t_j]$. If $x(a)\in[t_{j-1},t_j]$, then $a$ has distance less than $\eta$ from $a_{j-1}$ and $a_j$, so $f(a)$ differs from $f(a_{j-1})$ and $f(a_j)$ by less than $\delta/4$. The number $\psi(x(a))$ lies between them, so $|\psi(x(a))-f(a)|<\delta/4$.

Let $[u,v]$ be the image of $\psi$. As $f$ is surjective, $u<\delta/4$ and $v>1-\delta/4$, so $u<v$. The affine map $\lambda\colon[u,v]\to I$ with $\lambda(u)=0$ and $\lambda(v)=1$ satisfies $|\lambda(t)-t|\le\max\{u,1-v\}<\delta/4$. So $\varphi=\lambda\circ\psi$ is surjective, and $|\varphi(x(a))-f(a)|<\delta$ for all $a\in X$. If $0\in F$, then $\psi(0)=0$, so $u=0$ and $\varphi(0)=0$. If $1\in F$, then $\psi(1)=1$, so $v=1$ and $\varphi(1)=1$.
:::

:::{prf:theorem} Chainable continua as inverse limits
:label: thm-chainable-inverse-limit

1. A nondegenerate continuum is chainable if and only if it is homeomorphic to the limit of an inverse sequence $(I,\varphi_n)_{n\in\mathbb{N}}$ with surjective bonding maps $\varphi_n\colon I\to I$.
1. Let $F\subseteq\{0,1\}$. If $\varphi_n(i)=i$ for all $n\in\mathbb{N}$ and $i\in F$, the limit of such an inverse sequence is an $F$-marked chainable continuum with the points $(i,i,i,\dots)$ for $i\in F$. Conversely let $X$ be an $F$-marked chainable continuum, $f\colon X\to I$ a marked continuous surjective map, and $\varepsilon>0$. There are continuous surjective maps $\varphi_n\colon I\to I$ with $\varphi_n(i)=i$ for $i\in F$ and a marked homeomorphism $y\colon X\to\varprojlim(I,\varphi_n)$ such that $|\pi_0(y(a))-f(a)|<\varepsilon$ for all $a\in X$.

:::

:::{prf:proof}
The first claim is (2) for $F=\emptyset$, because every nondegenerate chainable continuum has a continuous surjective map to $I$. In (2) the limit is a continuum by {prf:ref}`prop-inverse-limit-sequence`(4). It has more than one point, because $\pi_0$ is surjective. For every $\varepsilon>0$ some $\pi_n$ is an $\varepsilon$-map by {prf:ref}`prop-inverse-limit-sequence`(3). This map $\pi_n$ is surjective, and it maps $(i,i,\dots)$ to $i$ for $i\in F$. So the limit is chainable by {prf:ref}`prop-chainable-epsilon-maps`, and it is $F$-marked.

For the converse write $p_i$ for the marked points of $X$, $i\in F$. We construct marked continuous surjective maps $x_n\colon X\to I$ and $\varphi_n\colon I\to I$ and numbers $\theta_n>0$. Let $x_0=f$ and $\theta_0=\varepsilon$. Suppose that $x_k$ and $\theta_k$ for $k\le n$ and $\varphi_k$ for $k<n$ are given, and let $\delta_n$ be as in {prf:ref}`lem-approximate-threads`. Let $\eta_n>0$ be the number given by {prf:ref}`lem-epsilon-map-factorisation` for $x_n$ and $\delta_n$. Since $X$ is $F$-marked, choose a marked surjective $\min\{2^{-n-1},\eta_n\}$-map $x_{n+1}\colon X\to I$. It is both a $2^{-n-1}$-map and an $\eta_n$-map. As $x_n(p_i)=x_{n+1}(p_i)=i$ for every $i\in F$, the lemma gives a marked continuous surjective map $\varphi_n\colon I\to I$ with $|\varphi_n(x_{n+1}(a))-x_n(a)|<\delta_n$ for all $a\in X$. By {prf:ref}`prop-epsilon-maps`(1) there is $\theta_{n+1}>0$ such that $|x_{n+1}(a)-x_{n+1}(b)|<\theta_{n+1}$ implies $d(a,b)<2^{-n-1}$.

{prf:ref}`lem-approximate-threads` gives a continuous surjective map $y\colon X\to\varprojlim(I,\varphi_n)$ with $|\pi_n(y(a))-x_n(a)|\le\theta_n/4$ for all $n$. For $n=0$ this is the last claim, and $y$ is marked, because $\varphi_n(x_{n+1}(p_i))=i=x_n(p_i)$ for $i\in F$. If $y(a)=y(b)$, then $|x_n(a)-x_n(b)|\le\theta_n/2<\theta_n$ for all $n$, so $d(a,b)<2^{-n}$ for all $n\ge1$ and $a=b$. By {prf:ref}`thm-compact-to-hausdorff` the map $y$ is a homeomorphism.
:::

:::{prf:example} Chainable continua
:label: ex-knaster-continuum

1. The closure of $\{(x,\sin(1/x)):0<x\le1\}$ in $\mathbb{R}^2$ is chainable.
1. Let $T\colon I\to I$ be the map with $T(t)=1-|1-2t|$. The limit of the inverse sequence in which all spaces are $I$ and all bonding maps are $T$ is an indecomposable chainable continuum. It is called the *Knaster continuum* or the *buckethandle*.

:::

:::{prf:proof}
(1) Let $X$ be this space, and let $0<c<\varepsilon$ be a number with $\sin(1/c)=1$. The set of points $(x,y)\in X$ with $x\ge c$ is an arc with the end $(c,1)$. We map the points $(x,y)$ with $x\le c$ to $y\in[-1,1]$, and the arc homeomorphically to $[1,2]$ such that $(c,1)$ goes to $1$. The two maps agree at $(c,1)$, the only point with $x=c$. They give a surjective continuous map $X\to[-1,2]$. Two points with the same image are equal or of the form $(x,y)$ and $(x',y)$ with $x,x'\in[0,c]$, so it is an $\varepsilon$-map.

(2) The map $T$ is continuous and surjective, and it maps each of the intervals $[0,\frac12]$ and $[\frac12,1]$ onto $I$. So the limit $X$ is a chainable continuum by {prf:ref}`thm-chainable-inverse-limit`. Let $X=A\cup B$ with subcontinua $A$ and $B$. For every $n$ the sets $\pi_{n+1}(A)$ and $\pi_{n+1}(B)$ are closed intervals with union $I$. One of them contains two of the points $0,\frac12,1$, so it contains $[0,\frac12]$ or $[\frac12,1]$, and its image under $T$ is $I$. So for every $n$ we have $\pi_n(A)=I$ or $\pi_n(B)=I$. One of the two equations holds for infinitely many $n$, and then $A=X$ or $B=X$ by {prf:ref}`prop-inverse-limit-sequence`(2).
:::

(sec-chainable-permanence)=
## Subcontinua and images

:::{prf:theorem} Subcontinua and images of chainable continua
:label: thm-chainable-permanence

Let $X$ be a chainable continuum.

1. Every subcontinuum of $X$ is chainable.
1. If $f\colon X\to Y$ is a continuous surjective map to a Hausdorff space $Y$ such that $f^{-1}(\{y\})$ is connected for every $y\in Y$, then $Y$ is a chainable continuum.

:::

:::{prf:proof}
(1) Let $K$ be a nondegenerate subcontinuum and $0<\varepsilon<\operatorname{diam}K$. Let $f\colon X\to I$ be an $\varepsilon$-map. Its restriction to $K$ is an $\varepsilon$-map onto a compact interval, which has more than one point. After an affine map this is a surjective $\varepsilon$-map $K\to I$.

(2) The space $Y$ is a continuum by {prf:ref}`thm-connected-image` and {prf:ref}`thm-compact-metrizable`, and we may assume that it is nondegenerate. Let $\varepsilon>0$, and let $\delta>0$ be such that $d(a,b)<\delta$ implies $d(f(a),f(b))<\varepsilon/4$. By {prf:ref}`prop-chainable-epsilon-maps` and {prf:ref}`prop-epsilon-maps`(1) there are a surjective $\delta$-map $x\colon X\to I$ and a number $n\ge1$ such that the compact sets $P_s=x^{-1}([\frac{s-1}n,\frac sn])$ with $1\le s\le n$ have diameters less than $\delta$. We have $P_s\cap P_t\ne\emptyset$ if and only if $|s-t|\le1$. We say that a point $y\in Y$ *touches* $s$ if its fibre meets $P_s$. The set $x(f^{-1}(\{y\}))$ is an interval, so the numbers that $y$ touches are consecutive. Two points that touch the same number have distance less than $\varepsilon/4$.

Let $k_1=1$, and as long as $k_i<n$ let $k_{i+1}$ be the greatest number such that some point of $Y$ touches both $k_i$ and $k_{i+1}$. We have $k_{i+1}>k_i$, because $P_{k_i}$ and $P_{k_i+1}$ are not disjoint. So the construction ends with some $k_m=n$. Let $k_0=0$ and $k_{m+1}=n$. For $1\le i\le m$ let $V_i$ be the set of all $y\in Y$ that touch only numbers $s$ with $k_{i-1}<s\le k_{i+1}$. Its complement is the image under $f$ of a finite union of sets $P_s$, so $V_i$ is open. If $j\ge i+2$, then $k_{j-1}\ge k_{i+1}$, so $V_i\cap V_j=\emptyset$.

Every $y\in Y$ belongs to some $V_i$. To see this let $a$ and $b$ be the least and the greatest number that $y$ touches, and let $i\le m$ be the greatest index with $k_{i-1}<a$. Then $a\le k_i$. If $k_i\le b$, then $y$ touches $k_i$, so $b\le k_{i+1}$ by the choice of $k_{i+1}$, or because $k_{m+1}=n$. If $b<k_i$, then $b\le k_{i+1}$ too.

Finally let $y\in V_i$. There are points $y'$ and $y''$, which depend only on $i$, such that $y'$ touches $k_i$ and also $k_{i-1}$ if $i>1$, and $y''$ touches $k_i$ and $k_{i+1}$. If $y$ touches $s$, then $y'$ or $y''$ touches $s$, according to whether $s\le k_i$ or $s\ge k_i$. So $y$ has distance less than $\varepsilon/4$ from $y'$ or $y''$, and these two points have distance less than $\varepsilon/4$ from each other. Hence the diameter of $V_i$ is at most $\frac34\varepsilon$. By {prf:ref}`lem-chain-from-cover` the nonempty sets among $V_1,\dots,V_m$ form a chain with union $Y$ whose links have diameters less than $\varepsilon$.
:::

:::{prf:proposition} Intersections and unions of subcontinua
:label: prop-chainable-subcontinua

Let $X$ be a chainable continuum.

1. If two subcontinua of $X$ are not disjoint, their intersection is a subcontinuum.
1. If three subcontinua of $X$ have a common point, one of them is contained in the union of the two others.

:::

:::{prf:proof}
We may assume that $X$ is nondegenerate.

(1) Let $A$ and $B$ be subcontinua, and suppose that $A\cap B$ is the union of disjoint nonempty closed sets $P$ and $Q$. There are open sets $U\supseteq P$ and $V\supseteq Q$ with disjoint closures. The compact set $A\setminus(U\cup V)$ is disjoint from $B$. So there is $\varepsilon>0$ such that every point of $A$ with distance less than $\varepsilon$ from a point of $B$ belongs to $U\cup V$, and such that no set of diameter less than $\varepsilon$ meets both $\overline{U}$ and $\overline{V}$. Let $f\colon X\to I$ be an $\varepsilon$-map, let $p\in P$ and $q\in Q$, and let $J$ be the closed interval between $f(p)$ and $f(q)$. It is contained in $f(A)$ and in $f(B)$. So for $t\in J$ the fibre $f^{-1}(\{t\})$ contains a point of $A$ and a point of $B$, and hence it meets exactly one of the sets $\overline{U}$ and $\overline{V}$. So $J$ is the union of the disjoint closed sets $J\cap f(\overline{U})$ and $J\cap f(\overline{V})$. They contain $f(p)$ and $f(q)$, which contradicts the connectedness of $J$.

(2) Let $A_1$, $A_2$, and $A_3$ be subcontinua with a common point. For $n\ge1$ let $f_n\colon X\to I$ be a $\frac1n$-map. The images $f_n(A_1)$, $f_n(A_2)$, and $f_n(A_3)$ are compact intervals with a common point. One of them has the least lower end and one has the greatest upper end. If these are two different intervals, their union contains the third one. If they are the same interval, it contains the two others. So there is $k\in\{1,2,3\}$ such that for infinitely many $n$ the interval $f_n(A_k)$ is contained in the union of the two others. For these $n$ every point of $A_k$ has distance less than $\frac1n$ from the union of the two other subcontinua, and this union is closed. So it contains $A_k$.
:::

:::{prf:theorem} Coincidences and fixed points
:label: thm-chainable-coincidence

Let $X$ be a continuum and $Y$ a chainable continuum, and let $f,g\colon X\to Y$ be continuous maps. If $f$ is surjective, there is a point $a\in X$ with $f(a)=g(a)$. In particular every continuous map from a chainable continuum to itself has a fixed point.
:::

:::{prf:proof}
We may assume that $Y$ is nondegenerate. Let $\varepsilon>0$, and let $y\colon Y\to I$ be a surjective $\varepsilon$-map. The closed sets $\{a\in X:y(f(a))\le y(g(a))\}$ and $\{a\in X:y(f(a))\ge y(g(a))\}$ cover $X$. The first one contains the points $a$ with $y(f(a))=0$ and the second one those with $y(f(a))=1$, and there are such points, because $y\circ f$ is surjective. As $X$ is connected, the two sets have a common point $a$. Then $f(a)$ and $g(a)$ belong to the same fibre of $y$, so $d(f(a),g(a))<\varepsilon$. So the continuous function $a\mapsto d(f(a),g(a))$ on the compact space $X$ has the minimum $0$. The last claim is the case that $X=Y$ and $f$ is the identity.
:::

A circle is not chainable, because its rotation by the angle $\pi$ has no fixed point.

:::{prf:theorem} Embedding in the plane
:label: thm-chainable-planar

Every chainable continuum is homeomorphic to a subspace of $\mathbb{R}^2$.
:::

:::{prf:proof}
We may assume that the continuum is nondegenerate. By {prf:ref}`thm-chainable-inverse-limit` we may assume that it is the limit $X$ of an inverse sequence $(I,\varphi_n)_{n\in\mathbb{N}}$ with continuous surjective maps $\varphi_n$. For numbers $\eta_n\in(0,1)$, which we choose below, let

$$
\sigma_n\colon I\times I\to I\times I,\qquad\sigma_n(s,r)=\bigl((1-\eta_n)\varphi_n(s)+\eta_nr,\ \tfrac13(1+s)\bigr).
$$

This map is continuous. It is injective, because the second coordinate determines $s$, and then the first one determines $r$. Let $e_n=\sigma_0\circ\dots\circ\sigma_{n-1}$, where $e_0$ is the identity. The map $e_n$ depends only on the numbers $\eta_k$ with $k<n$. So by {prf:ref}`thm-heine-cantor` we can choose $\eta_n$ successively such that

- (a) $|e_n(u)-e_n(v)|\le2^{-n}$ for all $u,v\in I\times I$ with $|u-v|\le\eta_n$;
- (b) $|\varphi_{k,n}(s)-\varphi_{k,n}(t)|\le2^{-n}$ for all $k\le n$ and $s,t\in I$ with $|s-t|\le\eta_n$.

For $x\in X$ and $m\in\mathbb{N}$ let $E_m(x)=e_m(\pi_m(x),0)$, and let $r=\frac13(1+\pi_{m+1}(x))$. Then $E_{m+1}(x)=e_m((1-\eta_m)\pi_m(x),r)$, and by (a) it has distance at most $2^{-m}$ from $e_m(\pi_m(x),r)$. If $m\ge1$, the points $\sigma_{m-1}(\pi_m(x),r)$ and $\sigma_{m-1}(\pi_m(x),0)$ have distance at most $\eta_{m-1}$, so by (a) for $m-1$ the distance of $e_m(\pi_m(x),r)$ and $E_m(x)$ is at most $2^{-m+1}$. So $|E_{m+1}(x)-E_m(x)|\le3\cdot2^{-m}$ for $m\ge1$, and the continuous maps $E_m$ converge uniformly to a continuous map $E\colon X\to\mathbb{R}^2$. We show that $E$ is injective; then it is an embedding by {prf:ref}`thm-compact-to-hausdorff`.

For $n\le m$ let $a_{n,m}(x)=\sigma_n\circ\dots\circ\sigma_{m-1}(\pi_m(x),0)$, and let $s_{n,m}(x)$ be the first coordinate of this point. So $E_m=e_n\circ a_{n,m}$ and $s_{m,m}(x)=\pi_m(x)$. For $n<m$ we have $a_{n,m}(x)=\sigma_n(a_{n+1,m}(x))$, so $|s_{n,m}(x)-\varphi_n(s_{n+1,m}(x))|\le\eta_n$, and by (b)

$$
|\varphi_{k,n}(s_{n,m}(x))-\varphi_{k,n+1}(s_{n+1,m}(x))|\le2^{-n}\qquad\text{for }k\le n<m.
$$

We add these inequalities for $n,n+1,\dots,m-1$. As $\varphi_{k,m}(s_{m,m}(x))=\pi_k(x)$, we obtain $|\varphi_{k,n}(s_{n,m}(x))-\pi_k(x)|\le2^{1-n}$ for $k\le n\le m$.

Now let $E(x)=E(x')$ and $k\le n$. Then $|e_n(a_{n,m}(x))-e_n(a_{n,m}(x'))|$ tends to $0$ as $m\to\infty$. The map $e_n$ is a homeomorphism onto its compact image, and its inverse is uniformly continuous, so $|a_{n,m}(x)-a_{n,m}(x')|$ and $|s_{n,m}(x)-s_{n,m}(x')|$ tend to $0$, and so does $|\varphi_{k,n}(s_{n,m}(x))-\varphi_{k,n}(s_{n,m}(x'))|$. Hence $|\pi_k(x)-\pi_k(x')|\le2^{2-n}$. This holds for all $n\ge k$, so $\pi_k(x)=\pi_k(x')$ for all $k$, and $x=x'$.
:::

% history

Chains of small open sets served Moise and Bing in 1948 for the construction of the continua of [](#sec-pseudo-arc) {cite:p}`Moise1948`, {cite:p}`Bing1948`. Bing studied the continua that can be covered by arbitrarily fine chains in 1951 under the name of snake-like continua, which Choquet had suggested (p. 653 of {cite}`Bing1951Snake`). Nadler calls them chainable, and calls a continuum arc-like if it has maps with arbitrarily small fibres onto an arc; that the two notions agree is {prf:ref}`prop-chainable-epsilon-maps` (Definition 12.8 and Theorem 12.11 of {cite}`Nadler1992`). Irwin and Solecki define chainable continua by refinements of open covers, as {prf:ref}`def-chainable-continuum` does (p. 3078 of {cite}`IrwinSolecki2006`).

Bing proved that every chainable continuum can be embedded in the plane, with chains of rectangles that follow the patterns of the given chains (Theorem 4 of {cite}`Bing1951Snake`). Nadler derives the theorem from the representation by inverse limits (Theorem 12.20 of {cite}`Nadler1992`); so does the proof of {prf:ref}`thm-chainable-planar` given here, which writes down explicit injective maps of a square into itself. The end points also come from Bing, who calls a point $p$ an end point if for every $\varepsilon>0$ the continuum is covered by a chain with links of diameter less than $\varepsilon$ of which only the first contains $p$, and who defines opposite end points in the same way (Section 5 of {cite}`Bing1951Snake`). {prf:ref}`def-end-point-chainable` uses surjective maps with small fibres in the place of chains. {prf:ref}`thm-chainable-permanence`(2) is a result of Bing of the same year, stated for upper semicontinuous collections of continua that fill the given continuum (Theorem 3 of {cite}`Bing1951Hereditarily`), (Theorem 12.14 of {cite}`Nadler1992`).

The fixed-point theorem for chainable continua was published by Hamilton in 1951, and Bing already refers to it in the same year (p. 653 of {cite}`Bing1951Snake`), (Corollary 12.30 of {cite}`Nadler1992`). Of the more general {prf:ref}`thm-chainable-coincidence` Nadler writes that it had been known for some time, but that it is not clear who proved it first (Theorem 12.29 of {cite}`Nadler1992`). It is expressed there by the word universal: a continuous map $f\colon X\to Y$ is universal if for every continuous map $g\colon X\to Y$ there is a point $a$ with $f(a)=g(a)$.

The definitions and most of the results follow Nadler (Chapters II and XII of {cite}`Nadler1992`). The unmarked representation as inverse limits of intervals in {prf:ref}`thm-chainable-inverse-limit` is a special case of a theorem on inverse limits of polyhedra, which Nadler compiles from several sources (Theorems 2.13 and 12.19 of {cite}`Nadler1992`). {prf:ref}`lem-epsilon-map-factorisation` is taken there from a more general lemma of Mardešić and Segal of 1963 (Lemma 12.17 of {cite}`Nadler1992`), and Irwin and Solecki give the unmarked version with a surjective interval map (Lemma 4.10 of {cite}`IrwinSolecki2006`). Here the choice of the interpolation points over the marked ends preserves those ends, and the inverse limit construction keeps the prescribed marks. The two parts of {prf:ref}`prop-chainable-subcontinua` appear in Nadler as the statements that chainable continua are hereditarily unicoherent and contain no weak triods (Theorem 12.2 and Corollary 12.7 of {cite}`Nadler1992`). The continuum of {prf:ref}`ex-knaster-continuum`(2) is called the buckethandle continuum there (Example 2.9 of {cite}`Nadler1992`).
