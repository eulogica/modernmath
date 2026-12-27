(sec-hereditarily-indecomposable-continua)=
# Hereditarily indecomposable continua

A hereditarily indecomposable continuum is a compact connected metrizable space in which no compact connected subset is the union of two smaller compact connected subsets. Equivalently, if two of its subcontinua have a common point, one of them contains the other. In particular such a continuum contains no arc. If it has more than one point, its continuous maps onto the interval $[0,1]$ can be lifted, up to an arbitrarily small error, through every continuous map of $[0,1]$ onto itself, and this property characterises the nondegenerate hereditarily indecomposable continua.

This page contains

1. the description of hereditarily indecomposable continua by pairs of subcontinua ({prf:ref}`prop-hereditarily-indecomposable`) and by covers with three closed sets ({prf:ref}`prop-hereditarily-indecomposable-separation`);
1. the approximate lifting of maps to the interval, first through folds and then through all surjective maps ({prf:ref}`lem-fold-lifting` and {prf:ref}`thm-hereditarily-indecomposable-lifting`);
1. the theorem that a nondegenerate hereditarily indecomposable continuum has continuous maps onto all chainable continua ({prf:ref}`thm-hereditarily-indecomposable-surjections`);
1. the theorem that a nondegenerate chainable continuum is hereditarily indecomposable if and only if all its points are end points ({prf:ref}`thm-hereditarily-indecomposable-end-points`);
1. crooked maps of the interval, the characterisation by such maps of the inverse limits of intervals that are hereditarily indecomposable, and the existence of nondegenerate continua of this kind ({prf:ref}`thm-crooked-inverse-limit` and {prf:ref}`thm-hereditarily-indecomposable-exists`).

Continua are compact connected metrizable spaces ({prf:ref}`def-continuum`), and $I$ is the interval $[0,1]$. For a continuum $X$ the letter $d$ stands for any metric that defines its topology. We write $\|f-g\|$ for the supremum of the distances $d(f(a),g(a))$, where $f$ and $g$ are maps from $X$ to a metric space.

(sec-hereditarily-indecomposable-basic)=
## Pairs of subcontinua and covers

:::{prf:definition} Hereditarily indecomposable continuum
:label: def-hereditarily-indecomposable-continuum

A continuum is *hereditarily indecomposable* if all its subcontinua are indecomposable ({prf:ref}`def-indecomposable-continuum`).
:::

:::{prf:proposition} Pairs of subcontinua
:label: prop-hereditarily-indecomposable

Let $X$ be a continuum.

1. $X$ is hereditarily indecomposable if and only if for any two subcontinua $K$ and $L$ of $X$ with $K\cap L\ne\emptyset$ we have $K\subseteq L$ or $L\subseteq K$.
1. Let $X$ be hereditarily indecomposable. Every subcontinuum of $X$ is hereditarily indecomposable, and no subspace of $X$ is an arc. If $f\colon X\to Y$ is a continuous surjective map to a Hausdorff space $Y$ such that $f^{-1}(\{y\})$ is connected for every $y\in Y$, then $Y$ is a hereditarily indecomposable continuum.

:::

:::{prf:proof}
(1) Let $X$ be hereditarily indecomposable and $K\cap L\ne\emptyset$. Then $K\cup L$ is a subcontinuum. It is indecomposable, so it is equal to $K$ or to $L$. Conversely let a subcontinuum of $X$ be the union of two subcontinua $K$ and $L$. It is connected, so $K\cap L\ne\emptyset$. By the condition the union is equal to $K$ or to $L$, so one of the two is not proper.

(2) The first claim is clear. An arc is decomposable. In the last claim $Y$ is a continuum. If $K$ and $L$ are subcontinua of $Y$ with a common point, then $f^{-1}(K)$ and $f^{-1}(L)$ are subcontinua of $X$ by {prf:ref}`prop-connected-fibres`, since $f$ is a quotient map by {prf:ref}`thm-compact-to-hausdorff`. They have a common point, so one of them contains the other, and the same is true for $K$ and $L$.
:::

:::{prf:proposition} Covers with three closed sets
:label: prop-hereditarily-indecomposable-separation

A continuum $X$ is hereditarily indecomposable if and only if for all disjoint closed sets $A,B\subseteq X$ and all open sets $U\supseteq A$ and $V\supseteq B$ there are disjoint closed sets $M_1\supseteq A$ and $M_3\supseteq B$ such that the closure $M_2$ of $X\setminus(M_1\cup M_3)$ satisfies

$$
M_1\cap M_2\subseteq V\qquad\text{and}\qquad M_2\cap M_3\subseteq U.
$$
:::

So $M_1$, $M_2$, and $M_3$ cover $X$. The first two of them meet only near $B$, although $M_1$ contains $A$, and the last two meet only near $A$, although $M_3$ contains $B$.

:::{prf:proof}
Let $X$ be hereditarily indecomposable. By {prf:ref}`thm-compact-normal` there are disjoint open sets $U'$ and $V'$ with $A\subseteq U'\subseteq\overline{U'}\subseteq U$ and $B\subseteq V'\subseteq\overline{V'}\subseteq V$. Let $P=X\setminus V'$ and $Q=X\setminus U'$. These are closed sets with $A\subseteq P$, $B\subseteq Q$, and $P\cup Q=X$. Let $C_A$ be the union of the components of $P$ that meet $A$, and $C_B$ the union of the components of $Q$ that meet $B$.

The set $C_A$ is closed. For if $x\in P\setminus C_A$, the component of $x$ in $P$ is contained in the open subset $P\setminus A$ of $P$. By {prf:ref}`cor-clopen-neighbourhoods-components` there is a set $D\subseteq P\setminus A$, open and closed in $P$, that contains this component. Every component of $P$ that meets $D$ is contained in $D$, so it does not meet $A$. Hence $D\cap C_A=\emptyset$. In the same way $C_B$ is closed.

The sets $C_A$ and $C_B$ are disjoint. Indeed, if $x$ is a common point, there are a component $K$ of $P$ that contains $x$ and meets $A$ and a component $L$ of $Q$ that contains $x$ and meets $B$. By {prf:ref}`prop-hereditarily-indecomposable`(1) one of them contains the other. But $K\not\subseteq L$, because $L\subseteq Q$ is disjoint from $A$, and $L\not\subseteq K$, because $K\subseteq P$ is disjoint from $B$.

Let $W_A\supseteq C_A$ and $W_B\supseteq C_B$ be disjoint open sets. By {prf:ref}`cor-clopen-neighbourhoods-components` the component in $P$ of every point of $A$ is contained in a subset of $P\cap W_A$ that is open and closed in $P$. Finitely many of these sets cover the compact set $A$. Let $M_1$ be their union. So $A\subseteq M_1\subseteq W_A$, and $M_1$ is open and closed in $P$. In the same way we obtain a set $M_3$, open and closed in $Q$, with $B\subseteq M_3\subseteq W_B$. The sets $M_1$ and $M_3$ are closed in $X$ and disjoint. As $M_1$ is open in $P$, the set $M_1\setminus\overline{V'}$ is open in $X$, so no point of it belongs to the closure of $X\setminus M_1$. Hence $M_1\cap M_2\subseteq\overline{V'}\subseteq V$, and in the same way $M_2\cap M_3\subseteq\overline{U'}\subseteq U$.

Conversely let $X$ have the property, and suppose that $K$ and $L$ are subcontinua with a common point and that there are points $a\in K\setminus L$ and $b\in L\setminus K$. We apply the property to $A=\{a\}$, $B=\{b\}$, $U=X\setminus L$, and $V=X\setminus K$. The connected set $K$ is the union of the disjoint closed sets $K\cap M_1$ and $K\cap(M_2\cup M_3)$, and it contains $a\in M_1$. So $K\subseteq M_1$. In the same way $L\subseteq M_3$. This contradicts $K\cap L\ne\emptyset$.
:::

(sec-approximate-lifting)=
## Approximate lifting

Maps from a hereditarily indecomposable continuum to $I$ can be lifted, up to small errors, through surjective maps from $I$ to $I$. The basic case is that of a map from $I$ to $I$ that increases, decreases, and increases again, and the general case is reduced to it.

:::{prf:definition} Simple fold
:label: def-simple-fold

For $0\le p<q\le1$ the *simple fold* $g_{p,q}\colon I\to I$ is the continuous map with the values $0,q,p,1$ at the points $0,\frac13,\frac23,1$ that is affine on the intervals $[0,\frac13]$, $[\frac13,\frac23]$, and $[\frac23,1]$.
:::

:::{prf:lemma} Lifting through a simple fold
:label: lem-fold-lifting

Let $X$ be a hereditarily indecomposable continuum, $f\colon X\to I$ a continuous map, $0\le p<q\le1$, and $\varepsilon>0$. There is a continuous map $h\colon X\to I$ with $\|g_{p,q}\circ h-f\|\le\varepsilon$ such that $h(a)=0$ for all $a$ with $f(a)=0$ and $h(a)=1$ for all $a$ with $f(a)=1$.
:::

:::{prf:proof}
We may assume that $2\varepsilon<q-p$. Let $A=f^{-1}([0,p])$, $B=f^{-1}([q,1])$, $U=\{a:f(a)<p+\varepsilon\}$, and $V=\{a:f(a)>q-\varepsilon\}$, and let $M_1$, $M_2$, and $M_3$ be as in {prf:ref}`prop-hereditarily-indecomposable-separation`. Let $\varrho\colon I\to I$ be the continuous map that is the identity on $[0,p]\cup[q,1]$, has the value $p$ on $[p,p+\varepsilon]$ and the value $q$ on $[q-\varepsilon,q]$, and is affine on $[p+\varepsilon,q-\varepsilon]$. Then $|\varrho(t)-t|\le\varepsilon$ for all $t\in I$.

Let $g_1\colon[0,\frac13]\to[0,q]$, $g_2\colon[\frac13,\frac23]\to[p,q]$, and $g_3\colon[\frac23,1]\to[p,1]$ be the restrictions of $g_{p,q}$. They are homeomorphisms. The set $M_1$ is disjoint from $B$, so $f(M_1)\subseteq[0,q]$. The set $M_3$ is disjoint from $A$, so $f(M_3)\subseteq[p,1]$. The set $X\setminus(M_1\cup M_3)$ is disjoint from $A$ and $B$, so $f(M_2)\subseteq[p,q]$. The map $\varrho$ maps each of these three intervals to itself. So we can define $h$ on $M_i$ as $g_i^{-1}\circ\varrho\circ f$. On $M_1\cap M_2\subseteq V$ we have $\varrho\circ f=q$, and both definitions give $\frac13$. On $M_2\cap M_3\subseteq U$ we have $\varrho\circ f=p$, and both definitions give $\frac23$. As $M_1\cap M_3=\emptyset$, the map $h$ is well defined and continuous, and $g_{p,q}\circ h=\varrho\circ f$. If $f(a)=0$, then $a\in A\subseteq M_1$ and $h(a)=g_1^{-1}(0)=0$. If $f(a)=1$, then $a\in B\subseteq M_3$ and $h(a)=g_3^{-1}(1)=1$.
:::

:::{prf:lemma} Decomposition into simple folds
:label: lem-fold-decomposition

Let $g\colon I\to I$ be a continuous map with $g(0)=0$ and $g(1)=1$, and suppose that there are $0=c_0<c_1<\dots<c_m=1$ such that $g$ is strictly monotone on $[c_{i-1},c_i]$ for $1\le i\le m$. Then $g$ is a composite of simple folds and increasing homeomorphisms of $I$.
:::

:::{prf:proof}
We use induction on the least possible number $m$. Then $g$ is alternately increasing and decreasing on the successive intervals, by the minimality of $m$. It is increasing on the first and the last one, because $0$ and $1$ are the least and the greatest value, so $m$ is odd. If $m=1$, then $g$ is an increasing homeomorphism. Let $m\ge3$, $v_i=g(c_i)$, and $\ell_i=|v_i-v_{i-1}|$. We have $\ell_2=v_1-v_2\le v_1=\ell_1$, and in the same way $\ell_{m-1}\le\ell_m$. So the least of the numbers $\ell_1,\dots,\ell_m$ is equal to $\ell_i$ for some $i$ with $1<i<m$. Let $J=[c_{i-2},c_{i+1}]$.

Suppose that $g$ is decreasing on $[c_{i-1},c_i]$. By the choice of $i$ we have $v_{i-2}\le v_i<v_{i-1}\le v_{i+1}$. Let $\bar g\colon I\to I$ be the map that agrees with $g$ outside $J$ and is affine on $J$. It is increasing on $J$ and maps $J$ onto $[v_{i-2},v_{i+1}]=g(J)$. If $g$ is increasing on $[c_{i-1},c_i]$, then $v_{i-2}\ge v_i>v_{i-1}\ge v_{i+1}$, and the same definition gives a map $\bar g$ that is decreasing on $J$ with $\bar g(J)=g(J)$. In both cases the intervals $[c_{i-3},c_{i-2}]$ and $[c_{i+1},c_{i+2}]$, if they exist, are intervals of monotonicity of the other kind, so $\bar g$ satisfies the assumptions with $m-2$ intervals. Let $s\colon I\to I$ be the identity outside $J$ and $(\bar g|_J)^{-1}\circ g|_J$ on $J$. Then $s$ is continuous, $g=\bar g\circ s$, and $s$ is strictly increasing on $[0,c_{i-1}]$, strictly decreasing on $[c_{i-1},c_i]$, and strictly increasing on $[c_i,1]$. With $q=s(c_{i-1})$ and $p=s(c_i)$ we have $p<q$, and $s=g_{p,q}\circ\kappa$ for the increasing homeomorphism $\kappa$ of $I$ that maps $c_{i-1}$ to $\frac13$ and $c_i$ to $\frac23$ and is defined on each of the three intervals by the inverse of a restriction of $g_{p,q}$. By the induction hypothesis $\bar g$ is a composite of simple folds and increasing homeomorphisms, and so is $g$.
:::

:::{prf:theorem} Approximate lifting
:label: thm-hereditarily-indecomposable-lifting

Let $X$ be a nondegenerate continuum.

1. Suppose that $X$ is hereditarily indecomposable. Let $f\colon X\to I$ and $g\colon I\to I$ be continuous surjective maps and $\varepsilon>0$. There is a continuous surjective map $h\colon X\to I$ with $\|g\circ h-f\|<\varepsilon$. If $F\subseteq\{0,1\}$ and $g(i)=i$ for all $i\in F$, then $h$ can be chosen such that $h(a)=i$ for all $i\in F$ and all $a\in X$ with $f(a)=i$.
1. Conversely, if for every continuous surjective map $f\colon X\to I$ there is a continuous map $h\colon X\to I$ with $\|g_{1/3,2/3}\circ h-f\|<\frac16$, then $X$ is hereditarily indecomposable.

:::

:::{prf:proof}
(1) Let $\mathcal{G}$ be the set of all continuous maps $g\colon I\to I$ with $g(0)=0$ and $g(1)=1$ such that for every continuous map $f\colon X\to I$ and every $\varepsilon>0$ there is a continuous map $h\colon X\to I$ with $\|g\circ h-f\|<\varepsilon$ for which $f(a)=0$ implies $h(a)=0$ and $f(a)=1$ implies $h(a)=1$. The increasing homeomorphisms of $I$ belong to $\mathcal{G}$, and so do the simple folds by {prf:ref}`lem-fold-lifting` applied with $\varepsilon/2$.

If $g,g'\in\mathcal{G}$, then $g\circ g'\in\mathcal{G}$. For given $f$ and $\varepsilon$ let $h$ be a map for $g$, $f$, and $\varepsilon/2$, let $\delta>0$ be such that $|s-t|<\delta$ implies $|g(s)-g(t)|<\varepsilon/2$, and let $h'$ be a map for $g'$, $h$, and $\delta$. Then $\|g\circ g'\circ h'-f\|\le\|g\circ(g'\circ h')-g\circ h\|+\|g\circ h-f\|<\varepsilon$, and if $f(a)$ is $0$ or $1$, then $h(a)$ and $h'(a)$ have the same value. By {prf:ref}`lem-fold-decomposition` all maps $g$ as in that lemma belong to $\mathcal{G}$. Every continuous map $g\colon I\to I$ with $g(0)=0$ and $g(1)=1$ is a uniform limit of such maps: we take a fine partition of $I$, change the values of $g$ at the interior points of the partition a little such that neighbouring values are different, and take the map that is affine between them. If $\|g-g'\|<\varepsilon/2$ and $h$ is a map for $g'$, $f$, and $\varepsilon/2$, then $\|g\circ h-f\|<\varepsilon$. So $\mathcal{G}$ contains all continuous maps $g\colon I\to I$ with $g(0)=0$ and $g(1)=1$.

Now let $f$, $g$, and $\varepsilon$ be as in the theorem. There are $s,t\in I$ with $g(s)=0$ and $g(t)=1$, and we take $s=0$ if $0\in F$ and $t=1$ if $1\in F$. Let $k\colon I\to I$ be the continuous map with the values $s,0,1,t$ at the points $0,\frac13,\frac23,1$ that is affine between them. It is surjective, and $g\circ k\in\mathcal{G}$. So there is a continuous map $h'\colon X\to I$ with $\|g\circ k\circ h'-f\|<\varepsilon$ that has the value $0$ where $f$ is $0$ and the value $1$ where $f$ is $1$. As $f$ is surjective and $X$ is connected, $h'$ is surjective, and so is $h=k\circ h'$. If $0\in F$ and $f(a)=0$, then $h(a)=k(0)=s=0$. If $1\in F$ and $f(a)=1$, then $h(a)=k(1)=t=1$.

(2) Suppose that $X$ is not hereditarily indecomposable. By {prf:ref}`prop-hereditarily-indecomposable`(1) there are subcontinua $K$ and $L$ with a common point and points $a\in K\setminus L$ and $b\in L\setminus K$. By {prf:ref}`thm-urysohn-lemma` there are a continuous function $K\to[0,\frac12]$ with the value $0$ at $a$ and the value $\frac12$ on $K\cap L$, and a continuous function $L\to[\frac12,1]$ with the value $\frac12$ on $K\cap L$ and the value $1$ at $b$. They define a continuous function on $K\cup L$, which has a continuous extension $f\colon X\to I$ by {prf:ref}`thm-tietze-extension`. It is surjective, because $X$ is connected. Let $g=g_{1/3,2/3}$, and let $h$ be a map as in the assumption. On $K$ we have $g\circ h<\frac12+\frac16=g(\frac13)$. So the interval $h(K)$ does not contain $\frac13$. As $g(h(a))<\frac16$ and $g(t)\ge\frac13$ for $t\ge\frac13$, we have $h(a)<\frac13$, so $h(K)\subseteq[0,\frac13)$. In the same way $g\circ h>\frac12-\frac16=g(\frac23)$ on $L$ and $g(h(b))>\frac56$, so $h(L)\subseteq(\frac23,1]$. This contradicts $K\cap L\ne\emptyset$.
:::

:::{prf:theorem} Maps onto chainable continua
:label: thm-hereditarily-indecomposable-surjections

Let $X$ be a nondegenerate hereditarily indecomposable continuum. Every chainable continuum is a continuous image of $X$. More precisely let $F\subseteq\{0,1\}$, let $Y$ be an $F$-marked chainable continuum with the points $y_i$ for $i\in F$, let $z\colon Y\to I$ be a marked continuous surjective map, $f\colon X\to I$ a continuous surjective map, and $\varepsilon>0$. There is a continuous surjective map $v\colon X\to Y$ with $\|z\circ v-f\|<\varepsilon$ such that $v(a)=y_i$ for all $i\in F$ and all $a\in X$ with $f(a)=i$.
:::

:::{prf:proof}
By {prf:ref}`thm-chainable-inverse-limit`(2) there are continuous surjective maps $\varphi_n\colon I\to I$ with $\varphi_n(i)=i$ for $i\in F$ and a homeomorphism $y\colon Y\to\varprojlim(I,\varphi_n)$ with $y(y_i)=(i,i,\dots)$ for $i\in F$ and $\|\pi_0\circ y-z\|<\varepsilon/2$. Let $\theta_0=\varepsilon$ and $\theta_n=1$ for $n\ge1$, and let $\delta_n$ be as in {prf:ref}`lem-approximate-threads`. Let $x_0=f$. By {prf:ref}`thm-hereditarily-indecomposable-lifting`(1) there are successively continuous surjective maps $x_{n+1}\colon X\to I$ with $\|\varphi_n\circ x_{n+1}-x_n\|<\delta_n$ such that $x_{n+1}(a)=i$ whenever $i\in F$ and $x_n(a)=i$. The lemma gives a continuous surjective map $w\colon X\to\varprojlim(I,\varphi_n)$ with $\|\pi_0\circ w-f\|\le\varepsilon/4$. If $i\in F$ and $f(a)=i$, then $x_n(a)=i$ for all $n$, so $w(a)=(i,i,\dots)$. The map $v=y^{-1}\circ w$ has the required properties, because

$$
\|z\circ v-f\|\le\|z\circ v-\pi_0\circ y\circ v\|+\|\pi_0\circ w-f\|<\varepsilon.
$$

For the first claim we may assume that the chainable continuum $Y$ is nondegenerate. Then there are continuous surjective maps $z\colon Y\to I$ and, by {prf:ref}`thm-urysohn-lemma` and the connectedness of $X$, $f\colon X\to I$.
:::

(sec-hereditarily-indecomposable-end-points)=
## End points

The next lemma replaces a map $f$ to $I$ by a map $h$ that has the value $0$ at a given point and from which $f$ can be recovered up to a small error. It is the main step in the proof that all points of a nondegenerate hereditarily indecomposable chainable continuum are end points.

:::{prf:lemma} Maps with a given point at the end
:label: lem-point-at-the-end

Let $X$ be a nondegenerate hereditarily indecomposable continuum, $p\in X$, $f\colon X\to I$ a continuous surjective map, and $\varepsilon>0$. There are a continuous surjective map $h\colon X\to I$ and a continuous map $g\colon I\to I$ with $h(p)=0$ and $\|g\circ h-f\|<\varepsilon$. If $q\in X$ does not belong to the composant of $p$ and $f(q)=1$, then $h$ can be chosen such that also $h(q)=1$.
:::

The proof constructs a decreasing sequence of neighbourhoods of $p$ on whose frontiers $f$ is constant, and defines $h$, from the outside to the inside, as the length of the path that the values of $f$ still have to cover until $p$ is reached.

:::{prf:proof}
*Notation.* We may assume that $\varepsilon\le\frac12$. Let $\eta=\varepsilon/2$. For $s\in[0,f(p)]$ let $L_s$ be the component of $p$ in $\{a\in X:f(a)\ge s\}$ and $M(s)=\max f(L_s)$. For $t\in[f(p),1]$ let $K_t$ be the component of $p$ in $\{a\in X:f(a)\le t\}$ and $m(t)=\min f(K_t)$. These sets are subcontinua. If $s$ increases, $L_s$ and $M(s)$ decrease or stay the same, and if $t$ increases, $K_t$ increases and $m(t)$ decreases, or they stay the same. By {prf:ref}`prop-hereditarily-indecomposable`(1) we have $L_s\subseteq K_t$ or $K_t\subseteq L_s$. Hence

- (a) if $t<M(s)$, then $L_s\not\subseteq K_t$, so $K_t\subseteq L_s$ and $m(t)\ge s$;
- (b) if $s>m(t)$, then $K_t\not\subseteq L_s$, so $L_s\subseteq K_t$ and $M(s)\le t$.

We call $s\in[0,f(p))$ *good* if there is $s'\in(s,f(p)]$ with $M(s')>M(s)-\eta/2$, and $t\in(f(p),1]$ *good* if there is $t'\in[f(p),t)$ with $m(t')<m(t)+\eta/2$. If $s_1<\dots<s_r$ are not good, then $M(s_{i+1})\le M(s_i)-\eta/2$ for $i<r$. So all but finitely many numbers of $[0,f(p))$ are good, and in the same way all but finitely many numbers of $(f(p),1]$ are good.

*The levels.* We construct $k\in\mathbb{N}$, numbers $r_0,\dots,r_{k+1}\in I$, and subcontinua $C_0,\dots,C_k$ that contain $p$. Let $r_0=1$ and $C_0=X$. If $f(p)\le\eta$, let $k=0$ and $r_1=\eta$. Otherwise let $r_1\in(0,\eta)$ be good and $C_1=L_{r_1}$. Now let $j\ge1$ and suppose that $r_j$ and $C_j$ are given, where $r_j<f(p)$ is good and $C_j=L_{r_j}$ if $j$ is odd, and $r_j>f(p)$ is good and $C_j=K_{r_j}$ if $j$ is even.

- (c) Let $j$ be odd. If $f(p)\ge M(r_j)-\eta$, we end the construction with $k=j$ and $r_{k+1}=\max\{r_k,M(r_k)-\eta\}\le f(p)$. Otherwise let $s'\in(r_j,f(p)]$ be such that $M(s')>M(r_j)-\eta/2$, and let $r_{j+1}$ be a good number with $M(r_j)-\eta<r_{j+1}<M(r_j)-\eta/2$. So $r_{j+1}>f(p)$. Let $C_{j+1}=K_{r_{j+1}}$. By (a) we have $C_{j+1}\subseteq L_{s'}\subseteq C_j$, and $f\ge s'>r_j$ on $C_{j+1}$.
- (d) Let $j$ be even. If $f(p)\le m(r_j)+\eta$, we end the construction with $k=j$ and $r_{k+1}=\min\{r_k,m(r_k)+\eta\}\ge f(p)$. Otherwise let $t'\in[f(p),r_j)$ be such that $m(t')<m(r_j)+\eta/2$, and let $r_{j+1}$ be a good number with $m(r_j)+\eta/2<r_{j+1}<m(r_j)+\eta$. So $r_{j+1}<f(p)$. Let $C_{j+1}=L_{r_{j+1}}$. By (b) we have $C_{j+1}\subseteq K_{t'}\subseteq C_j$, and $f\le t'<r_j$ on $C_{j+1}$.

The construction ends, because for odd $j$ we have $M(r_{j+2})\le r_{j+1}<M(r_j)-\eta/2$ by (c) and (d).

*The neighbourhoods.* For $1\le j\le k$ let $F_j$ be the set of all $a\in X$ with $f(a)\ge r_j$ if $j$ is odd, and with $f(a)\le r_j$ if $j$ is even. So $C_j$ is the component of $p$ in $F_j$. Let $G_0=X$. We construct sets $G_j\supseteq C_j$ for $1\le j\le k$ that are open and closed in $F_j$ and such that

- (e) $G_j\subseteq G_{j-1}\setminus f^{-1}(\{r_{j-1}\})$ if $j\ge2$;
- (f) $f<M(r_j)+\eta/2$ on $G_j$ if $j$ is odd, and $f>m(r_j)-\eta/2$ on $G_j$ if $j$ is even.

If $G_{j-1}$ is given and $j\ge2$, the set $G_{j-1}\setminus f^{-1}(\{r_{j-1}\})$ is open in $X$, because $G_{j-1}$ is open in $F_{j-1}$ and $F_{j-1}\setminus f^{-1}(\{r_{j-1}\})$ is open in $X$. It contains $C_j$ by (c) and (d). So $G_j$ exists by {prf:ref}`cor-clopen-neighbourhoods-components`, applied to the compact space $F_j$. If $q$ is a point as in the last claim and $k\ge1$, then $C_1$ is a proper subcontinuum, because $f\ge r_1>0$ on $C_1$. So $q\notin C_1$, and we can choose $G_1$ with $q\notin G_1$.

*The map $h$.* Let $\ell_{k+1}=0$ and $\ell_j=\ell_{j+1}+|r_j-r_{j+1}|$ for $0\le j\le k$. Let $S_k=G_k$, and for $j<k$ let $S_j=G_j\setminus\bigl(G_{j+1}\setminus f^{-1}(\{r_{j+1}\})\bigr)$. These sets are closed and cover $X$. For $a\in S_j$ let

$$
h_0(a)=\begin{cases}\ell_{j+1}+\max\{0,f(a)-r_{j+1}\}&\text{if $j$ is even,}\\\ell_{j+1}+\max\{0,r_{j+1}-f(a)\}&\text{if $j$ is odd.}\end{cases}
$$

If $j$ is even, then $f\le r_j$ on $G_j$ and $r_{j+1}\le r_j$, and if $j$ is odd, then $f\ge r_j$ on $G_j$ and $r_{j+1}\ge r_j$. So $h_0(S_j)\subseteq[\ell_{j+1},\ell_j]$. If $a\in S_i\cap S_j$ and $i<j$, then $a\in G_{i+1}$, so $f(a)=r_{i+1}$ by the definition of $S_i$, and (e) gives $j=i+1$. In this case both definitions give $h_0(a)=\ell_j$. So $h_0\colon X\to[0,\ell_0]$ is well defined and continuous. Let $g_0\colon[0,\ell_0]\to I$ be the continuous map with $g_0(\ell_j)=r_j$ for $0\le j\le k+1$ that is affine with slope $1$ or $-1$ on each interval $[\ell_{j+1},\ell_j]$ of positive length. If $\ell_{k+1}=\ell_k$, then $r_{k+1}=r_k$ and the two prescriptions agree. For $a\in S_j$ the number $g_0(h_0(a))$ is $\max\{f(a),r_{j+1}\}$ if $j$ is even and $\min\{f(a),r_{j+1}\}$ if $j$ is odd. For $j=0$ it differs from $f(a)$ by at most $r_1\le\eta$, and for $j\ge1$ by less than $\frac32\eta$, by (f) and the choice of $r_{j+1}$. So $\|g_0\circ h_0-f\|\le\frac32\eta<\varepsilon$.

We have $p\in G_k=S_k$ and $h_0(p)=0$, because $f(p)\le r_{k+1}$ if $k$ is even and $f(p)\ge r_{k+1}$ if $k$ is odd. So $h_0(X)=[0,\ell]$ for some $\ell\le\ell_0$. If $\ell$ were $0$, then $f$ would have distance at most $\frac32\eta<\frac12$ from a constant map, but $f$ is surjective. So $\ell>0$, and we can take $h(a)=h_0(a)/\ell$ and $g(t)=g_0(\ell t)$. In the case of the last claim $q\in S_0$ and $h_0(q)=\ell_1+(1-r_1)=\ell_0$, so $\ell=\ell_0$ and $h(q)=1$.
:::

:::{prf:theorem} End points
:label: thm-hereditarily-indecomposable-end-points

Let $X$ be a nondegenerate chainable continuum.

1. The continuum $X$ is hereditarily indecomposable if and only if every point of $X$ is an end point of $X$.
1. If $X$ is hereditarily indecomposable, two points of $X$ are opposite end points of $X$ if and only if they belong to different composants of $X$.

:::

:::{prf:proof}
Let $X$ be hereditarily indecomposable, $\varepsilon>0$, and $f\colon X\to I$ a surjective $\varepsilon$-map. Let $\delta$ be as in {prf:ref}`prop-epsilon-maps`(1). For $p\in X$ {prf:ref}`lem-point-at-the-end` gives a surjective map $h$ with $h(p)=0$ and a map $g$ with $\|g\circ h-f\|<\delta/2$. By {prf:ref}`prop-epsilon-maps`(2) the map $h$ is an $\varepsilon$-map. So $p$ is an end point. Let $q$ belong to another composant than $p$. We have just seen that there is a surjective $\varepsilon$-map $h_1\colon X\to I$ with $h_1(q)=0$. Put $f_1=1-h_1$, so $f_1(q)=1$, and choose $\delta_1>0$ as in {prf:ref}`prop-epsilon-maps`(1) for $f_1$ and $\varepsilon$. Apply the lemma to $p$, $q$, and $f_1$ with error $\delta_1/2$. It gives a surjection $h$ with $h(p)=0$ and $h(q)=1$ and a continuous map $g$ with $\|g\circ h-f_1\|<\delta_1/2$. Thus $h$ is an $\varepsilon$-map by {prf:ref}`prop-epsilon-maps`(2).

Now let $p$ and $q$ be opposite end points of a chainable continuum $X$, and let $K$ be a subcontinuum that contains both. For every $\varepsilon>0$ there is an $\varepsilon$-map $f\colon X\to I$ with $f(p)=0$ and $f(q)=1$. Then $f(K)=I$, so every point of $X$ has distance less than $\varepsilon$ from a point of $K$. Hence $K=X$, and $q$ does not belong to the composant of $p$. If $X$ is hereditarily indecomposable, different composants are disjoint by {prf:ref}`thm-composants`, and (2) follows.

Finally suppose that every point of $X$ is an end point, but that there are subcontinua $K$ and $L$ with a common point $p$ and points $a\in K\setminus L$ and $b\in L\setminus K$. Let $\varepsilon>0$ be smaller than the distances of $a$ from $L$ and of $b$ from $K$, and let $f\colon X\to I$ be an $\varepsilon$-map with $f(p)=0$. The images $f(K)$ and $f(L)$ are intervals that contain $0$, so one of them contains the other. If $f(K)\subseteq f(L)$, there is $c\in L$ with $f(c)=f(a)$, so $d(a,c)<\varepsilon$, a contradiction. The case $f(L)\subseteq f(K)$ is similar. By {prf:ref}`prop-hereditarily-indecomposable`(1) the continuum $X$ is hereditarily indecomposable.
:::

(sec-crooked-maps)=
## Crooked maps

Whether the limit of an inverse sequence of intervals is hereditarily indecomposable depends on how strongly the composites of its bonding maps oscillate. The next definition makes this precise.

:::{prf:definition} Crooked map
:label: def-crooked-map

Let $\varepsilon\ge0$. A continuous map $\varphi\colon I\to I$ is *$\varepsilon$-crooked* if for all $a,b\in I$ with $a\le b$ there are $c$ and $d$ with

$$
a\le c\le d\le b,\qquad|\varphi(c)-\varphi(b)|\le\varepsilon,\qquad|\varphi(d)-\varphi(a)|\le\varepsilon.
$$
:::

So on the way from $\varphi(a)$ to $\varphi(b)$ an $\varepsilon$-crooked map first comes close to $\varphi(b)$, then returns close to $\varphi(a)$, and only then goes to $\varphi(b)$.

:::{prf:proposition} Compositions of crooked maps
:label: prop-crooked-maps

Let $\varphi\colon I\to I$ be $\varepsilon$-crooked, let $\psi\colon I\to I$ be a continuous map, and let $\varepsilon'\ge0$.

1. The map $\varphi\circ\psi$ is $\varepsilon$-crooked.
1. If $|\psi(s)-\psi(t)|\le\varepsilon'$ for all $s,t\in I$ with $|s-t|\le\varepsilon$, then $\psi\circ\varphi$ is $\varepsilon'$-crooked.
1. If $\|\varphi-\psi\|\le\varepsilon'$, then $\psi$ is $(\varepsilon+2\varepsilon')$-crooked.

:::

:::{prf:proof}
(1) Let $a\le b$, and let $c'\le d'$ be the numbers of {prf:ref}`def-crooked-map` for $\varphi$ and the two numbers $\psi(a)$ and $\psi(b)$ in their natural order. If $\psi(a)\le\psi(b)$, there is $c\in[a,b]$ with $\psi(c)=c'$, and as $d'$ lies between $\psi(c)$ and $\psi(b)$, there is $d\in[c,b]$ with $\psi(d)=d'$. If $\psi(b)<\psi(a)$, then $\varphi(c')$ is close to $\varphi(\psi(a))$ and $\varphi(d')$ is close to $\varphi(\psi(b))$. In this case we take $c\in[a,b]$ with $\psi(c)=d'$ and $d\in[c,b]$ with $\psi(d)=c'$. (2) and (3) follow from the definition with the same $c$ and $d$.
:::

:::{prf:lemma} Crooked walks
:label: lem-crooked-walks

For every $n\ge1$ there are $N\in\mathbb{N}$ and a map $\sigma\colon\{0,\dots,N\}\to\{1,\dots,n\}$ with $\sigma(0)=1$, $\sigma(N)=n$, and $|\sigma(j)-\sigma(j-1)|=1$ for $1\le j\le N$ that has the following property: for all $a,b\in\{0,\dots,N\}$ with $a\le b$ there are $c$ and $d$ with

$$
a\le c\le d\le b,\qquad|\sigma(c)-\sigma(b)|\le1,\qquad|\sigma(d)-\sigma(a)|\le1.
$$
:::

:::{prf:proof}
We call a finite sequence of integers in which neighbouring terms differ by $1$ a *walk*, and we call it *crooked* if it has the last property. A walk that contains the terms $u$ and $v$ contains between them all integers between $u$ and $v$. If we add a constant to all terms of a crooked walk or reverse the order of its terms, we obtain a crooked walk. If $|\sigma(a)-\sigma(b)|\le1$, we can take $c=d=a$.

Let $\sigma_1$ be the walk $1$ and $\sigma_2$ the walk $1,2$. They are crooked. For $n\ge3$ let $\sigma_n$ consist of three blocks: first $\sigma_{n-1}$, which goes from $1$ to $n-1$; then the reverse of $1+\sigma_{n-2}$, which goes from $n-1$ to $2$; then $1+\sigma_{n-1}$, which goes from $2$ to $n$. The last term of a block is identified with the first term of the next one. Let $e$ and $e'$ be the positions of these two common terms, so $\sigma_n(e)=n-1$ and $\sigma_n(e')=2$. For example $\sigma_3$ is $1,2,3$, and $\sigma_4$ is $1,2,3,2,3,4$. We show by induction that $\sigma=\sigma_n$ is crooked. Each block is crooked. Let $a\le b$ be positions that do not belong to the same block.

Let $a$ be in the first and $b$ in the second block. All terms between them are at most $n-1$. Suppose that $\sigma(a)\le\sigma(b)$. As the first block is crooked and $\sigma(e)=n-1$, there are $a\le c_1\le d_1\le e$ with $\sigma(c_1)\ge n-2$ and $|\sigma(d_1)-\sigma(a)|\le1$. Between $a$ and $c_1$ there is a position $c$ with $|\sigma(c)-\sigma(b)|\le1$, because $\sigma(b)\le n-1$, and we take $d=d_1$. Now suppose that $\sigma(b)<\sigma(a)$. As the second block is crooked and $\sigma(e)=n-1$, there are $e\le c_2\le d_2\le b$ with $|\sigma(c_2)-\sigma(b)|\le1$ and $\sigma(d_2)\ge n-2$. Between $d_2$ and $b$ there is a position $d$ with $|\sigma(d)-\sigma(a)|\le1$, and we take $c=c_2$. The case that $a$ is in the second and $b$ in the third block follows by symmetry. For if $N$ is the last position of $\sigma_n$, then $n+1-\sigma_n(N-j)=\sigma_n(j)$ for all $j$, by induction on $n$. This symmetry exchanges the first and the third block, and it preserves crookedness.

Let $a$ be in the first and $b$ in the third block, so $\sigma(a)\le n-1$ and $\sigma(b)\ge2$. If $\sigma(a)\le\sigma(b)$, there is a position $c$ between $a$ and $e$ with $|\sigma(c)-\sigma(b)|\le1$, because $\sigma(e)=n-1$, and there is a position $d$ in the second block with $|\sigma(d)-\sigma(a)|\le1$, because this block contains all numbers from $2$ to $n-1$. If $\sigma(b)<\sigma(a)$, then $2\le\sigma(b)<\sigma(a)\le n-1$. As the second block is crooked, there are $e\le c_1\le d_1\le e'$ with $\sigma(c_1)\le3$ and $\sigma(d_1)\ge n-2$. Between $e$ and $c_1$ there is a position $c$ with $|\sigma(c)-\sigma(b)|\le1$, and between $c_1$ and $d_1$ there is a position $d$ with $|\sigma(d)-\sigma(a)|\le1$.
:::

:::{prf:corollary} Existence of crooked maps
:label: cor-crooked-maps-exist

For every $\varepsilon>0$ there is an $\varepsilon$-crooked continuous map $\varphi\colon I\to I$ with $\varphi(0)=0$ and $\varphi(1)=1$.
:::

:::{prf:proof}
Let $n\ge2$ be such that $\frac2{n-1}\le\varepsilon$, and let $\sigma$ and $N$ be as in {prf:ref}`lem-crooked-walks`. Let $\varphi$ be the continuous map with $\varphi(\frac jN)=\frac{\sigma(j)-1}{n-1}$ for $0\le j\le N$ that is affine between these points. On each interval $[\frac{j-1}N,\frac jN]$ the values of $\varphi$ differ by at most $\frac1{n-1}$. Let $a\le b$ in $I$. If no number $\frac jN$ belongs to $[a,b]$, we take $c=d=a$. Otherwise let $\frac{a'}N$ be the least and $\frac{b'}N$ the greatest of these numbers in $[a,b]$, and let $c'$ and $d'$ be the numbers of the lemma for $a'$ and $b'$. Then $c=\frac{c'}N$ and $d=\frac{d'}N$ satisfy $|\varphi(c)-\varphi(b)|\le|\varphi(\frac{c'}N)-\varphi(\frac{b'}N)|+|\varphi(\frac{b'}N)-\varphi(b)|\le\frac2{n-1}$ and in the same way $|\varphi(d)-\varphi(a)|\le\frac2{n-1}$.
:::

:::{prf:theorem} Inverse limits of intervals
:label: thm-crooked-inverse-limit

Let $(I,\varphi_n)_{n\in\mathbb{N}}$ be an inverse sequence with surjective bonding maps $\varphi_n\colon I\to I$. Its limit is hereditarily indecomposable if and only if for every $n\in\mathbb{N}$ and every $\varepsilon>0$ there is $m\ge n$ such that $\varphi_{n,m}$ is $\varepsilon$-crooked.
:::

:::{prf:proof}
Let $X$ be the limit. It is a continuum by {prf:ref}`prop-inverse-limit-sequence`(4), and it has more than one point, because $\pi_0$ is surjective. Suppose that the condition holds, but that there are subcontinua $K$ and $L$ of $X$ with a common point and points $a_0\in K\setminus L$ and $b_0\in L\setminus K$. By {prf:ref}`prop-inverse-limit-sequence`(2) there is $n$ with $\pi_n(a_0)\notin\pi_n(L)$ and $\pi_n(b_0)\notin\pi_n(K)$. Let $\varepsilon>0$ be smaller than the distances of $\pi_n(a_0)$ from $\pi_n(L)$ and of $\pi_n(b_0)$ from $\pi_n(K)$, and let $m\ge n$ be such that $\varphi_{n,m}$ is $\varepsilon$-crooked. Let $a=\pi_m(a_0)$ and $b=\pi_m(b_0)$. By symmetry we may assume that $a\le b$. Let $c$ and $d$ be as in {prf:ref}`def-crooked-map` for $\varphi_{n,m}$. The intervals $\pi_m(K)$ and $\pi_m(L)$ have a common point, so their union is an interval, which contains $a$ and $b$ and hence $c$ and $d$. As $\varphi_{n,m}(\pi_m(K))=\pi_n(K)$ and $|\varphi_{n,m}(c)-\pi_n(b_0)|\le\varepsilon$, we have $c\notin\pi_m(K)$. In the same way $d\notin\pi_m(L)$, so $d\in\pi_m(K)$. But $a\in\pi_m(K)$ and $a\le c\le d$, so $c\in\pi_m(K)$, a contradiction. So $X$ is hereditarily indecomposable by {prf:ref}`prop-hereditarily-indecomposable`(1).

Conversely let $X$ be hereditarily indecomposable, $n\in\mathbb{N}$, and $\varepsilon>0$. By {prf:ref}`cor-crooked-maps-exist` there is a surjective $\frac\varepsilon3$-crooked map $\psi$. By {prf:ref}`thm-hereditarily-indecomposable-lifting`(1) there is a continuous surjective map $h\colon X\to I$ with $\|\psi\circ h-\pi_n\|<\frac\varepsilon6$. Let $\delta>0$ be such that $|s-t|<\delta$ implies $|\psi(s)-\psi(t)|<\frac\varepsilon6$. Let $\eta>0$ be the number given by {prf:ref}`lem-epsilon-map-factorisation` for $h$ and $\delta$. By {prf:ref}`prop-inverse-limit-sequence`(3) there is $m\ge n$ such that $\pi_m$ is an $\eta$-map. As $\pi_m$ is surjective, the lemma gives a continuous map $\kappa\colon I\to I$ with $\|\kappa\circ\pi_m-h\|<\delta$. Then $\|\psi\circ\kappa\circ\pi_m-\varphi_{n,m}\circ\pi_m\|\le\frac\varepsilon3$, because $\pi_n=\varphi_{n,m}\circ\pi_m$. As $\pi_m$ is surjective, $\|\psi\circ\kappa-\varphi_{n,m}\|\le\frac\varepsilon3$. By {prf:ref}`prop-crooked-maps`(1) and (3) the map $\varphi_{n,m}$ is $\varepsilon$-crooked.
:::

:::{prf:theorem} Existence
:label: thm-hereditarily-indecomposable-exists

There is a nondegenerate hereditarily indecomposable chainable continuum.
:::

:::{prf:proof}
We choose continuous surjective maps $\varphi_n\colon I\to I$ successively. Suppose that $\varphi_k$ is given for $k<n$. By {prf:ref}`thm-heine-cantor` there is $\varepsilon_n>0$ such that $|\varphi_{k,n}(s)-\varphi_{k,n}(t)|\le2^{-n}$ for all $k\le n$ and all $s,t\in I$ with $|s-t|\le\varepsilon_n$. Let $\varphi_n$ be an $\varepsilon_n$-crooked surjective map as in {prf:ref}`cor-crooked-maps-exist`. By {prf:ref}`prop-crooked-maps`(2) the map $\varphi_{k,n+1}=\varphi_{k,n}\circ\varphi_n$ is $2^{-n}$-crooked for all $k\le n$. So the limit of the inverse sequence $(I,\varphi_n)_{n\in\mathbb{N}}$ is hereditarily indecomposable by {prf:ref}`thm-crooked-inverse-limit`. By {prf:ref}`thm-chainable-inverse-limit` it is a nondegenerate chainable continuum.
:::

% history

The question whether there is a continuum with more than one point all of whose subcontinua are indecomposable was Problem 15 in the second volume of *Fundamenta Mathematicae*. Knaster answered it in 1922, in a work that had been presented as a thesis in Warsaw in December 1921 (p. 247 of {cite}`Knaster1922`). In later terminology the continuum found there is chainable (pp. 49–50 of {cite}`Lewis2016`). Moise and Bing constructed further examples in 1948 from sequences of chains of small sets in which every chain runs through the preceding one in a crooked way (Definitions 6 and 7 and Theorems 6 and 7 of {cite}`Moise1948`), (p. 730 and Theorem 10 of {cite}`Bing1948`). In 1951 Bing proved that there are as many topologically different hereditarily indecomposable continua in the plane as there are real numbers (Theorem 5 of {cite}`Bing1951Hereditarily`). Nadler, from whom the definition is taken, outlines a construction with crooked chains in an exercise (Exercise 1.23 of {cite}`Nadler1992`).

The word crooked was used by Bing for chains, with a reference to the very crooked chains of Moise (p. 730 of {cite}`Bing1948`). By the account of Bartoš and Kubiś, Bing defined $\varepsilon$-crooked arcs in 1951 by the condition of {prf:ref}`def-crooked-map`, and Brown defined $\varepsilon$-crooked maps in 1960 (Remark 2.11 of {cite}`BartosKubis2026`). They define crooked spaces and crooked maps by a condition on two closed sets and their neighbourhoods; for maps of the interval it amounts to the condition of {prf:ref}`def-crooked-map` with strict inequalities (Definition 2.1 and Theorem 2.10 of {cite}`BartosKubis2026`). The condition on spaces, to which {prf:ref}`prop-hereditarily-indecomposable-separation` corresponds, was introduced by Krasinkiewicz and Minc, and the characterisation of hereditarily indecomposable continua by it follows from a theorem of theirs of 1977; the idea of crooked maps between spaces comes from Maćkowiak (Remark 2.3 of {cite}`BartosKubis2026`).

{prf:ref}`thm-crooked-inverse-limit` is proved by Bartoš and Kubiś for inverse sequences of arbitrary compact metric spaces (Theorem 2.18 of {cite}`BartosKubis2026`). The walks of {prf:ref}`lem-crooked-walks` are the crooked maps between finite paths that they use for the existence of crooked maps, and they trace them to maps considered by Lewis and Minc in 2010 (Definition 2.20 and Construction 2.23 of {cite}`BartosKubis2026`). Their crookedness factorisation theorem (Theorem 2.25 of {cite}`BartosKubis2026`) fixes a continuous surjection $g\colon I\to I$ and an error $\varepsilon>0$. It gives $\delta>0$ such that every $\delta$-crooked continuous surjection $f\colon I\to I$ admits a continuous surjection $h\colon I\to I$ with $\|g\circ h-f\|<\varepsilon$. They write that this theorem seems to be known, but that they could not find an explicit proof (p. 17 of {cite}`BartosKubis2026`). In {prf:ref}`thm-hereditarily-indecomposable-lifting`(1) the domain of $f$ is a nondegenerate hereditarily indecomposable continuum, $f$ is any continuous surjection onto $I$, and one may require $h(a)=i$ whenever $f(a)=g(i)=i$ and $i\in\{0,1\}$. The proof here uses simple folds.

That every nondegenerate hereditarily indecomposable continuum can be mapped onto the pseudo-arc is a result of Bellamy published in 1974 (p. 52 of {cite}`Lewis2016`), and Mioduszewski had proved in the early 1960s that the pseudo-arc can be mapped onto every chainable continuum (Theorem 4.4(i) of {cite}`IrwinSolecki2006`). The two results together give the first claim of {prf:ref}`thm-hereditarily-indecomposable-surjections`, which is proved here directly from approximate lifting.

{prf:ref}`thm-hereditarily-indecomposable-end-points`(1) is a result of Bing of 1951, who defines end points by chains and not by maps to the interval (Section 5 and Theorem 16 of {cite}`Bing1951Snake`). That two points of different composants are opposite end points was shown by Bing together with the uniqueness of the pseudo-arc (Theorem 1 of {cite}`Bing1951Hereditarily`), (p. 662 of {cite}`Bing1951Snake`). {prf:ref}`lem-point-at-the-end` replaces the arguments with chains here.
