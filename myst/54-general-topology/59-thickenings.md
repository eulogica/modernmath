(sec-thickenings)=
# Thickenings

The open and the closed $\delta$-thickening of a set $A$ in a pseudometric space consist of the points at distance less than $\delta$ and at most $\delta$ from $A$ ({prf:ref}`def-thickening`). For a one-point set they are balls, and
they have similar properties in general ({prf:ref}`prop-thickenings` and {prf:ref}`prop-thickenings-intersections`). The thickenings of a compact set form a fundamental system of its neighbourhoods
({prf:ref}`thm-compact-thickenings`). They are used to approximate the indicator function of a closed set by Lipschitz functions ({prf:ref}`prop-thickened-indicator`). The entry ends with sets that have a positive distance from each other
({prf:ref}`def-positively-separated`).

As in {prf:ref}`def-neighbourhood` and {prf:ref}`def-distance-to-set`, a neighbourhood of a set $A$ is a set that contains an open set containing $A$, and $d(x,A)=\inf_{a\in A}d(x,a)$ for nonempty $A$.

:::{prf:definition} Thickening
:label: def-thickening

Let $X$ be a pseudometric space and $A\subseteq X$ a nonempty set. For $\delta>0$ the *open $\delta$-thickening* of $A$ is
$$
B(A,\delta)=\{x\in X:d(x,A)<\delta\},
$$
and for $\delta\ge0$ the *closed $\delta$-thickening* of $A$ is
$$
B[A,\delta]=\{x\in X:d(x,A)\le\delta\}.
$$
The thickenings of the empty set are empty. The set $B(A,\delta)$ is also called the *$\delta$-ball about $A$* or the *$\delta$-neighbourhood of $A$*.
:::

:::{prf:proposition} Thickenings
:label: prop-thickenings

Let $X$ be a pseudometric space, $A,A'\subseteq X$, and $\delta,\varepsilon>0$.

1. We have $B(A,\delta)=\bigcup_{a\in A}B(a,\delta)$. In particular $B(\{x\},\delta)=B(x,\delta)$, and $B[\{x\},\delta]=B[x,\delta]$, for $x\in X$. The set $B(A,\delta)$ is open, the set $B[A,\delta]$ is closed, and $B[A,0]=\overline{A}$.
1. If $A\subseteq A'$, then $B(A,\delta)\subseteq B(A',\delta)$ and $B[A,\delta]\subseteq B[A',\delta]$. We have $B(A,\delta)\subseteq B[A,\delta]$, and $B[A,\delta]\subseteq B(A,\varepsilon)$ if $\delta<\varepsilon$.
1. We have $\overline{A}\subseteq B(A,\delta)$, $B(\overline{A},\delta)=B(A,\delta)$, and $B[\overline{A},\delta]=B[A,\delta]$. So $B(A,\delta)$ is a neighbourhood of $\overline{A}$.
1. We have $\overline{B(A,\delta)}\subseteq B[A,\delta]$ and $B(A,\delta)\subseteq\operatorname{int}B[A,\delta]$. If $A$ is not empty, the frontiers of $B(A,\delta)$ and of $B[A,\delta]$ are contained in $\{x\in X:d(x,A)=\delta\}$. In
   particular the frontiers of the sets $B(A,\delta)$ with $\delta>0$ are pairwise disjoint, and so are those of the sets $B[A,\delta]$.
1. If $A=\bigcup_{i\in I}A_i$, then $B(A,\delta)=\bigcup_{i\in I}B(A_i,\delta)$. Moreover $B[A\cup A',\delta]=B[A,\delta]\cup B[A',\delta]$.
1. We have $\operatorname{diam}B[A,\delta]\le\operatorname{diam}A+2\delta$. So the thickenings of a bounded set are bounded.
1. We have $B(B(A,\delta),\varepsilon)\subseteq B(A,\delta+\varepsilon)$ and $B[B[A,\delta],\varepsilon]\subseteq B[A,\delta+\varepsilon]$.

:::

:::{prf:proof}
We can assume that $A$ and $A'$ are not empty. (1) We have $d(x,A)<\delta$ if and only if $d(x,a)<\delta$ for some $a\in A$. So $B(A,\delta)$ is a union of open balls, and it is open ({prf:ref}`prop-metric-balls`). For $A=\{a\}$ we have
$d(x,A)=d(x,a)$. By {prf:ref}`prop-distance-to-set` the function $x\mapsto d(x,A)$ is continuous, so $B[A,\delta]$ is closed, and $\overline{A}$ is the set of its zeros.

(2) If $A\subseteq A'$, then $d(x,A')\le d(x,A)$. The other claims are clear.

(3) If $x\in\overline{A}$, then $d(x,A)=0<\delta$. The equalities hold because $d(x,\overline{A})=d(x,A)$ ({prf:ref}`prop-distance-to-set`).

(4) The set $B[A,\delta]$ is closed and contains $B(A,\delta)$, and $B(A,\delta)$ is open. So the frontier of $B(A,\delta)$ is contained in $B[A,\delta]\setminus B(A,\delta)$, and the frontier of $B[A,\delta]$ is contained in
$B[A,\delta]\setminus\operatorname{int}B[A,\delta]\subseteq B[A,\delta]\setminus B(A,\delta)$.

(5) The first claim follows from (1), and the second one from $d(x,A\cup A')=\min(d(x,A),d(x,A'))$.

(6) Let $x,y\in B[A,\delta]$ and $\eta>0$. There are $a,b\in A$ with $d(x,a)<\delta+\eta$ and $d(y,b)<\delta+\eta$. So $d(x,y)\le d(x,a)+d(a,b)+d(b,y)<\operatorname{diam}A+2\delta+2\eta$, if $A$ is bounded.

(7) If $d(x,y)<\varepsilon$ and $d(y,a)<\delta$ with $a\in A$, then $d(x,a)<\delta+\varepsilon$. This is the first claim. By {prf:ref}`prop-distance-to-set` we have $d(x,A)\le d(x,y)+d(y,A)\le d(x,y)+\delta$ for all $y\in B[A,\delta]$, and the
infimum over $y$ is at most $\varepsilon+\delta$ if $x\in B[B[A,\delta],\varepsilon]$.
:::

:::{prf:proposition} Intersections of thickenings
:label: prop-thickenings-intersections

Let $X$ be a pseudometric space and $A\subseteq X$.

1. For $\delta\ge0$ we have $B[A,\delta]=\bigcap_{\varepsilon>\delta}B(A,\varepsilon)=\bigcap_{\varepsilon>\delta}B[A,\varepsilon]$. In particular
   $$
   \overline{A}=\bigcap_{\varepsilon>0}B(A,\varepsilon)=\bigcap_{\varepsilon>0}B[A,\varepsilon].
   $$
   It is enough to take the intersections over a set of numbers $\varepsilon>\delta$ with infimum $\delta$. So every closed set is the intersection of a sequence of open sets.
1. For every $x\in X$ there is $\delta_0>0$ such that for all $\delta\in(0,\delta_0)$ the conditions $x\in B(A,\delta)$, $x\in B[A,\delta]$, and $x\in\overline{A}$ are equivalent.
1. If $B(A,\delta)\subseteq A$ for some $\delta>0$, then $A$ is open and closed.

:::

:::{prf:proof}
We can assume that $A$ is not empty. (1) If $S$ is a set of real numbers $\varepsilon>\delta$ with infimum $\delta$, then $d(x,A)\le\delta$ if and only if $d(x,A)<\varepsilon$ for all $\varepsilon\in S$, and if and only if $d(x,A)\le\varepsilon$ for all
$\varepsilon\in S$. For $\delta=0$ we have $B[A,0]=\overline{A}$ ({prf:ref}`prop-thickenings`).

(2) If $x\in\overline{A}$, then $x$ lies in all thickenings, and every $\delta_0$ has the property. If $x\notin\overline{A}$, then $d(x,A)>0$ ({prf:ref}`prop-distance-to-set`), and we can take $\delta_0=d(x,A)$.

(3) By {prf:ref}`prop-thickenings` we have $A\subseteq\overline{A}\subseteq B(A,\delta)\subseteq A$, and $B(A,\delta)$ is open.
:::

:::{prf:theorem} Thickenings of compact sets
:label: thm-compact-thickenings

Let $X$ be a pseudometric space and $K\subseteq X$ a compact set.

1. If $F\subseteq X$ is closed and disjoint from $K$, there is $\delta>0$ such that $B[K,\delta]$ and $B[F,\delta]$ are disjoint.
1. If $U\subseteq X$ is open and $K\subseteq U$, there is $\delta>0$ with $B[K,\delta]\subseteq U$. So the sets $B(K,\delta)$ with $\delta>0$ form a fundamental system of neighbourhoods of $K$, and so do the sets $B[K,\delta]$ with $\delta>0$.
1. Let $K$ be nonempty, and let $f\colon I\to X$ be a map of a set $I$ with a filter $\mathcal{F}$. Then $f^{-1}(U)\in\mathcal{F}$ for every neighbourhood $U$ of $K$ if and only if $i\mapsto d(f(i),K)$ converges to $0$ along $\mathcal{F}$.
1. Let $Y$ be a pseudometric space, $f\colon X\to Y$ a map that is continuous at every point of $K$, and $U\subseteq Y$ an open set with $f(K)\subseteq U$. Then there are $\varepsilon>0$ and a neighbourhood $V$ of $K$ with
   $B(f(V),\varepsilon)\subseteq U$.
1. If $X$ is locally compact, there is $\delta>0$ such that $B[K,\delta]$ is compact.

:::

:::{prf:proof}
(1) If $K$ or $F$ is empty, there is nothing to prove. Otherwise there is $r>0$ with $d(a,b)\ge r$ for all $a\in K$ and $b\in F$ ({prf:ref}`prop-distance-to-compact`). Let $\delta=\frac r4$. If $x$ lies in the two closed thickenings, there
are $a\in K$ and $b\in F$ with $d(x,a)<2\delta$ and $d(x,b)<2\delta$, and $d(a,b)<r$, a contradiction.

(2) Apply (1) to $F=X\setminus U$. As $F\subseteq B[F,\delta]$, the set $B[K,\delta]$ is disjoint from $F$. The sets $B(K,\delta)$ and $B[K,\delta]$ are neighbourhoods of $K$ ({prf:ref}`prop-thickenings`).

(3) We have $d(f(i),K)<\delta$ if and only if $f(i)\in B(K,\delta)$, and by (2) every neighbourhood of $K$ contains some $B(K,\delta)$.

(4) For every $x\in K$ choose $r_x>0$ with $B(f(x),2r_x)\subseteq U$ and an open neighbourhood $V_x$ of $x$ with $f(V_x)\subseteq B(f(x),r_x)$. As $K$ is compact, there are $x_1,\dots,x_n\in K$ with $K\subseteq V=\bigcup_iV_{x_i}$. Let
$\varepsilon=\min(1,r_{x_1},\dots,r_{x_n})$. If $d(y,f(v))<\varepsilon$ with $v\in V_{x_i}$, then $d(y,f(x_i))<\varepsilon+r_{x_i}\le2r_{x_i}$, and $y\in U$.

(5) The set $K$ has a compact neighbourhood $L$ ({prf:ref}`prop-compact-neighbourhoods`). By (2) there is $\delta>0$ with $B[K,\delta]\subseteq\operatorname{int}L$. So $B[K,\delta]$ is a closed subset of the compact set $L$, and it is compact
({prf:ref}`prop-compact-sets`).
:::

:::{prf:proposition} Closed thickenings and closed balls
:label: prop-closed-thickenings

Let $X$ be a pseudometric space, $A\subseteq X$, and $\delta\ge0$.

1. We have $\bigcup_{a\in A}B[a,\delta]\subseteq B[A,\delta]\subseteq\bigcup_{a\in A}B[a,\varepsilon]$ for every $\varepsilon>\delta$.
1. If $A$ is compact, then $B[A,\delta]=\bigcup_{a\in A}B[a,\delta]$.
1. If $X$ is proper, then $B[A,\delta]=\bigcup_{a\in\overline{A}}B[a,\delta]$. If moreover $A$ is bounded, $B[A,\delta]$ is compact.

:::

:::{prf:proof}
We can assume that $A$ is not empty. (1) If $d(x,a)\le\delta$ with $a\in A$, then $d(x,A)\le\delta$, and if $d(x,A)\le\delta<\varepsilon$, there is $a\in A$ with $d(x,a)<\varepsilon$.

(2) If $A$ is compact, there is $a\in A$ with $d(x,a)=d(x,A)$ for every $x\in X$ ({prf:ref}`prop-distance-to-compact`).

(3) We have $B[A,\delta]=B[\overline{A},\delta]$ ({prf:ref}`prop-thickenings`), and for every $x\in X$ there is $a\in\overline{A}$ with $d(x,a)=d(x,\overline{A})$ ({prf:ref}`prop-minimum-proper-space`). If $A$ is bounded, $B[A,\delta]$ is
closed and bounded ({prf:ref}`prop-thickenings`), so it is compact ({prf:ref}`thm-heine-borel`).
:::

:::{prf:proposition} Thickened indicator functions
:label: prop-thickened-indicator

Let $X$ be a pseudometric space, $A\subseteq X$ a nonempty set, and $\delta>0$. The function
$$
\varphi_{A,\delta}\colon X\to[0,1],\qquad\varphi_{A,\delta}(x)=\max\Bigl(0,1-\frac{d(x,A)}{\delta}\Bigr),
$$
has the following properties.

1. It is $\frac1\delta$-Lipschitz. It is equal to $1$ on $\overline{A}$ and equal to $0$ outside $B(A,\delta)$. So $1_{\overline{A}}\le\varphi_{A,\delta}\le1_{B(A,\delta)}$ for the indicator functions.
1. If $\emptyset\ne A\subseteq A'$ and $\delta\le\delta'$, then $\varphi_{A,\delta}\le\varphi_{A',\delta'}$.
1. If $(\delta_n)$ is a sequence of positive real numbers with $\delta_n\to0$, then $\varphi_{A,\delta_n}(x)\to1_{\overline{A}}(x)$ for every $x\in X$. The indicator functions of $B(A,\delta_n)$ and of $B[A,\delta_n]$ converge to $1_{\overline{A}}$ in the same way.

:::

:::{prf:proof}
(1) The function $x\mapsto d(x,A)$ is $1$-Lipschitz ({prf:ref}`prop-lipschitz-maps`), so $x\mapsto1-\frac1\delta d(x,A)$ is $\frac1\delta$-Lipschitz, and so is its maximum with $0$ ({prf:ref}`prop-lipschitz-functions`). We have
$d(x,A)=0$ for $x\in\overline{A}$ ({prf:ref}`prop-distance-to-set`), and $d(x,A)\ge\delta$ for $x\notin B(A,\delta)$.

(2) We have $\frac{d(x,A')}{\delta'}\le\frac{d(x,A)}{\delta}$.

(3) By {prf:ref}`prop-thickenings-intersections`, for every $x\in X$ and all large $n$ the point $x$ lies in $B(A,\delta_n)$, or in $B[A,\delta_n]$, if and only if it lies in $\overline{A}$. So the values of the three functions at $x$ are
equal for all large $n$, by the inequalities in (1).
:::

:::{prf:definition} Positively separated sets
:label: def-positively-separated

Two subsets $A$ and $B$ of a pseudometric space are *positively separated* if there is $r>0$ with $d(a,b)\ge r$ for all $a\in A$ and $b\in B$.
:::

:::{prf:proposition} Positively separated sets
:label: prop-positively-separated

Let $X$ be a pseudometric space and $A,B\subseteq X$.

1. If $A$ and $B$ are positively separated, they are disjoint, and all sets $A'\subseteq A$ and $B'\subseteq B$ are positively separated.
1. If $A=\bigcup_{i\in I}A_i$ and $I$ is finite, then $A$ and $B$ are positively separated if and only if $A_i$ and $B$ are positively separated for every $i\in I$.

:::

:::{prf:proof}
(1) If $x\in A\cap B$, then $d(x,x)=0$. The second claim is clear. (2) If $d(a,b)\ge r_i>0$ for all $a\in A_i$ and $b\in B$, take the minimum of $1$ and the numbers $r_i$. The other direction follows from (1).
:::

A compact set and a closed set that are disjoint are positively separated by {prf:ref}`prop-distance-to-compact`(3). Two sets $A$ and $B$ are positively separated if and only if $B(A,\delta)$ and $B(B,\delta)$ are disjoint for some $\delta>0$. Indeed, if
$d(a,b)\ge r$ for all $a\in A$ and $b\in B$, then no point has distance less than $\frac r2$ from both a point of $A$ and a point of $B$. Conversely, if there are $a\in A$ and $b\in B$ with $d(a,b)<\delta$, then $b\in B(A,\delta)\cap B(B,\delta)$.

:::{prf:example}
:label: ex-thickenings

1. In $\mathbb{Z}$ with the metric $|x-y|$ we have $\overline{B(\{0\},1)}=\{0\}$ and $B[\{0\},1]=\{-1,0,1\}$, and $B(B(\{0\},\frac34),\frac34)=\{0\}$ is different from $B(\{0\},\frac32)=\{-1,0,1\}$. So the inclusions in (4) and (7) of
   {prf:ref}`prop-thickenings` can be strict.
1. Let $X=\{0\}\cup\{1+\frac1n:n\ge1\}\subseteq\mathbb{R}$ and $A=X\setminus\{0\}$. Then $A$ is closed in $X$ and $d(0,A)=1$, so $0\in B[A,1]$, but $0\notin B[a,1]$ for all $a\in A$. So compactness is needed in
   {prf:ref}`prop-closed-thickenings`(2).
1. The hyperbola $\{(x,y)\in\mathbb{R}^2:xy=1\}$ and the line $\{(x,y)\in\mathbb{R}^2:y=0\}$ are disjoint closed subsets of $\mathbb{R}^2$, and the points $(n,\frac1n)$ and $(n,0)$ have distance $\frac1n$. So these sets are not positively
   separated, and none of the thickenings of the line is contained in the complement of the hyperbola.

:::

% history

The thickenings of a set measure how far another set is from it. In this way they lie behind the
distance that Hausdorff defined in 1914 for the sets of a metric space (Chapter VIII, §6, p. 293
of {cite}`Hausdorff1914`): two sets are close if each of them lies in a small thickening of the
other ([](#sec-hausdorff-distance)). Bridson and Haefliger define the distance by the open
thickenings, which they call neighbourhoods (Chapter I.5, Definition 5.30 of
{cite}`BridsonHaefliger1999`).

Engelking calls the open thickening of a set a ball about the set, and proves that every
neighbourhood of a compact set contains one (Section 4.1, p. 249, and Corollary 4.1.14 of
{cite}`Engelking1989`). The functions of {prf:ref}`prop-thickened-indicator` are used in
probability theory, where Billingsley shows with them that a probability measure on a metric
space is determined by the integrals of the bounded uniformly continuous functions (Section 1,
p. 8 of {cite}`Billingsley1999`). The word thickening, the statements on intersections, and the
positively separated sets follow Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the files `Thickening.lean` and `ThickenedIndicator.lean` of the folder `Topology/MetricSpace`, by Kalle Kytölä. Positively separated sets are treated in the file
`MetricSeparated.lean` of the same folder, by Yury Kudryashov and Yaël Dillies.
