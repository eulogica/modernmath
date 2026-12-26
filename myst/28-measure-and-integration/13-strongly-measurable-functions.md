(sec-strongly-measurable-functions)=
# Strongly measurable functions

A real-valued function is measurable if and only if it is a pointwise limit of simple functions. For functions with values in a metric
space this is no longer true: a limit of a sequence of functions with finitely many values has a separable range, and a measurable
function need not have one. The functions that are limits of simple functions are called strongly measurable. They are closed under
limits, continuous maps, and pairs, whatever the size of the space of values, and for a separable space of values they are just the
measurable functions. This page develops their theory, for use in the study of convergence of functions and of integrals.

This page contains, as its main results, the characterisation of the strongly measurable functions by measurability and a separable range
({prf:ref}`thm-strongly-measurable-separable-range`); the Doob–Dynkin lemma, by which a function that is measurable for the
$\sigma$-algebra induced by a map factors through the map ({prf:ref}`thm-doob-dynkin-lemma`); and the theorem that a strongly
measurable function with values in a complete space has its values in a compact set, up to a set of small measure
({prf:ref}`thm-almost-compact-range`).

It also contains the definition ({prf:ref}`def-strongly-measurable-map`); limits of measurable maps
({prf:ref}`lem-limits-of-measurable-maps`); approximation by nearest points ({prf:ref}`prop-nearest-point-approximation`); the
operations that preserve strong measurability ({prf:ref}`prop-rules-for-strongly-measurable-maps`); the sets where two functions
agree or where a sequence converges ({prf:ref}`prop-coincidence-and-convergence-sets`); functions with few discontinuities
({prf:ref}`prop-measurability-of-almost-continuous-functions`); functions of two variables that are continuous in one of them
({prf:ref}`prop-caratheodory-functions`); functions that vanish outside a $\sigma$-finite set
({prf:ref}`prop-functions-on-sigma-finite-sets`); and a criterion for measurability by level sets
({prf:ref}`prop-measurability-from-level-sets`).

**Conventions.** A metric space $E$ carries the $\sigma$-algebra of its Borel sets, and $d$ is its metric. A map from a measurable
space $X$ to $E$ is *simple* if it is measurable and has only finitely many values. If $\mu$ is a measure on $X$, a property holds
almost everywhere if it holds outside a set of measure zero ({prf:ref}`def-almost-everywhere`). For $c\in E$ and $\varepsilon>0$,
$B(c,\varepsilon)$ is the open ball. The function $1_A$ is $1$ on $A$ and $0$ outside $A$.

(sec-sm-definition)=
## Definition and characterisation

:::{prf:definition} Strongly measurable functions
:label: def-strongly-measurable-map

Let $X$ be a measurable space and $E$ a metric space.

1. A function $f\colon X\to E$ is *strongly measurable* if there is a sequence of simple maps $f_n\colon X\to E$ with
   $f_n(x)\to f(x)$ for every $x\in X$.
1. Let $\mu$ be a measure on $X$. A function $f\colon X\to E$ is *almost everywhere strongly measurable* if it is equal almost
   everywhere to a strongly measurable function.
:::

The definition uses only the topology of $E$, not the metric. On [](#sec-bochner-integral), where functions that are equal almost
everywhere are identified, the word strongly measurable is used for the second notion; see
{prf:ref}`prop-functions-on-sigma-finite-sets`(3).

:::{prf:lemma} Limits of measurable maps
:label: lem-limits-of-measurable-maps

Let $X$ be a measurable space, $E$ a metric space, and $f_1,f_2,\dots$ measurable maps $X\to E$ such that $f_n(x)\to f(x)$ for every
$x\in X$. Then $f\colon X\to E$ is measurable.
:::

:::{prf:proof}
Let $F\subseteq E$ be closed and nonempty, and let $U_k$ be the open set of the points whose distance from $F$ is less than $1/k$. We
claim that

$$
f^{-1}(F)=\bigcap_{k\geq1}\bigcup_{m\geq1}\bigcap_{n\geq m}f_n^{-1}(U_k).
$$

If $f(x)\in F$, then for every $k$ the points $f_n(x)$ belong to the neighbourhood $U_k$ of $f(x)$ for all large $n$. Conversely, if for
every $k$ we have $f_n(x)\in U_k$ for all large $n$, then the distance of $f(x)$ from $F$ is at most $1/k$ for every $k$, and $f(x)\in F$
since $F$ is closed. So $f^{-1}(F)$ is measurable. The closed sets generate the Borel sets, and {prf:ref}`prop-measurable-maps`(2)
gives the claim.
:::

:::{prf:proposition} Approximation by nearest points
:label: prop-nearest-point-approximation

Let $X$ be a measurable space, $E$ a metric space, $f\colon X\to E$ a measurable map, and $y_0,y_1,\dots$ a sequence of points of $E$. For
$n\geq0$ and $x\in X$ let

$$
f_n(x)=y_j,\qquad\text{where }j\leq n\text{ is the smallest index with }d(y_j,f(x))=\min_{i\leq n}d(y_i,f(x)).
$$

1. The maps $f_n$ are simple, and their values are among $y_0,\dots,y_n$.
1. For every $x\in X$ the numbers $d(f_n(x),f(x))$ do not increase with $n$. Moreover $d(f_n(x),f(x))\leq d(y_0,f(x))$ and
   $d(y_0,f_n(x))\leq2d(y_0,f(x))$.
1. If $f(x)$ belongs to the closure of $\{y_0,y_1,\dots\}$, then $f_n(x)\to f(x)$.
:::

:::{prf:proof}
(1) The functions $h_i(x)=d(y_i,f(x))$ are compositions of $f$ with continuous functions, so they are measurable. The set of the points
$x$ with $f_n(x)=y_j$ is a finite union of sets that are described by finitely many conditions $h_i(x)<h_k(x)$ or $h_i(x)\leq h_k(x)$, and
it is measurable by {prf:ref}`prop-operations-on-measurable-functions`(2).

(2) By definition $d(f_n(x),f(x))=\min_{i\leq n}d(y_i,f(x))$, which does not increase with $n$ and is at most $d(y_0,f(x))$. The last
inequality follows from the triangle inequality.

(3) If $d(y_i,f(x))<\varepsilon$, then $d(f_n(x),f(x))<\varepsilon$ for all $n\geq i$.
:::

:::{prf:theorem} Strong measurability and separable ranges
:label: thm-strongly-measurable-separable-range

Let $X$ be a measurable space, $E$ a metric space, and $f\colon X\to E$ a function.

1. The function $f$ is strongly measurable if and only if it is measurable and the set $f(X)$ is separable.
1. Let $\mu$ be a measure on $X$. The function $f$ is almost everywhere strongly measurable if and only if it is equal almost
   everywhere to a measurable map $X\to E$ and there is a separable set $T\subseteq E$ with $f(x)\in T$ for almost every $x\in X$.

In particular, if $E$ is separable, then the strongly measurable functions $X\to E$ are the measurable maps.
:::

:::{prf:proof}
We may assume that $X$ is not empty.

(1) Let $f$ be the limit of the simple maps $f_n$. Then $f$ is measurable by {prf:ref}`lem-limits-of-measurable-maps`, and $f(X)$ is
contained in the closure of the countable set $\bigcup_nf_n(X)$. Conversely, let $f$ be measurable, and let $f(X)$ be contained in the
closure of a countable set. This set is not empty, and we write its elements as a sequence $y_0,y_1,\dots$, with repetitions if it is
finite. By {prf:ref}`prop-nearest-point-approximation` there are simple maps that converge to $f$ at every point.

(2) If $f$ is equal almost everywhere to the strongly measurable function $g$, then $g$ is measurable, and $T=g(X)$ is separable by (1).
Conversely, let $g\colon X\to E$ be measurable with $f=g$ almost everywhere, and let $T$ be a separable set that contains $f(x)$ for
almost every $x$. If $T$ is empty, then $\mu(X)=0$, and $f$ is equal almost everywhere to a constant function. Let $y\in T$. The closure
$\overline{T}$ is separable by {prf:ref}`prop-separable-sets`(2), and $A=g^{-1}(\overline{T})$ is a measurable set whose complement
has measure zero. Let $h=g$ on $A$, and $h=y$ outside $A$. Then $h$ is measurable by {prf:ref}`prop-measurable-in-pieces`(1), its
range is contained in $\overline{T}$, and it is equal to $f$ almost everywhere. By (1) it is strongly measurable.

If $E$ is separable, then all its subsets are separable by {prf:ref}`prop-separable-sets`(1).
:::

For example, the identity map of a metric space $E$ is measurable, and it is strongly measurable if and only if $E$ is separable.

(sec-sm-operations)=
## Operations

:::{prf:proposition} Rules for strongly measurable functions
:label: prop-rules-for-strongly-measurable-maps

Let $X$ and $Y$ be measurable spaces, and let $E$ and $F$ be metric spaces.

1. If $f_1,f_2,\dots$ are strongly measurable functions $X\to E$ and $f_n(x)\to f(x)$ for every $x\in X$, then $f$ is strongly
   measurable.
1. If $f\colon X\to E$ is strongly measurable, $\varphi\colon Y\to X$ is measurable, and $g\colon E\to F$ is continuous, then
   $g\circ f\circ\varphi\colon Y\to F$ is strongly measurable.
1. Let $f\colon X\to E$ and $g\colon X\to F$ be functions. The function $(f,g)\colon X\to E\times F$ is strongly measurable if and only
   if $f$ and $g$ are.
1. Let $X$ be the union of the measurable sets $A_1,A_2,\dots$. A function $f\colon X\to E$ is strongly measurable if and only if its
   restriction to $A_n$ is strongly measurable for every $n$.
1. If $j\colon E\to F$ is a homeomorphism from $E$ onto a subset of $F$ and $f\colon X\to E$ is a function such that $j\circ f$ is
   strongly measurable, then $f$ is strongly measurable.
1. Let $\mu$ be a measure on $X$. Items (1), (3), (4), and (5) remain true for almost everywhere strongly measurable functions; in (1)
   it is then enough that $f_n(x)\to f(x)$ for almost every $x$. Item (2) remains true if $Y$ has a measure and $\varphi$ is
   quasi-measure-preserving.
:::

So sums of strongly measurable functions with values in a normed space, and their products with strongly measurable scalar functions, are
strongly measurable, and so is $x\mapsto d(f(x),g(x))$ for strongly measurable functions $f,g\colon X\to E$.

:::{prf:proof}
(1) The function $f$ is measurable by {prf:ref}`lem-limits-of-measurable-maps`. Its range is contained in the closure of
$\bigcup_nf_n(X)$, which is separable by {prf:ref}`prop-separable-sets`(2). So the claim follows from
{prf:ref}`thm-strongly-measurable-separable-range`(1).

(2) If $(f_n)$ is a sequence of simple maps that converges to $f$, then the maps $g\circ f_n\circ\varphi$ are simple, and they converge to
$g\circ f\circ\varphi$.

(3) If $(f_n)$ and $(g_n)$ are sequences of simple maps that converge to $f$ and to $g$, then the maps $(f_n,g_n)$ are simple, and they
converge to $(f,g)$. The converse follows from (2) for the projections of $E\times F$.

(4) The condition is necessary by (2), for the inclusions of the sets $A_n$. Let it be satisfied. Then $f$ is measurable by
{prf:ref}`prop-measurable-in-pieces`(1), and $f(X)=\bigcup_nf(A_n)$ is separable by {prf:ref}`prop-separable-sets`(2). So
$f$ is strongly measurable by {prf:ref}`thm-strongly-measurable-separable-range`(1).

(5) The function $j\circ f$ has a separable range, and so has $f$, since $j(E)$ is homeomorphic to $E$. We use here that every subset of a
separable set of $F$ is a separable space ({prf:ref}`thm-separable-metric-spaces`). Let $U\subseteq E$ be open. There is an open set
$V\subseteq F$ with $U=j^{-1}(V)$, and so $f^{-1}(U)=(j\circ f)^{-1}(V)$ is measurable. Hence $f$ is measurable, and it is strongly
measurable by {prf:ref}`thm-strongly-measurable-separable-range`(1).

(6) In (1), let $g_n$ be a strongly measurable function that is equal to $f_n$ almost everywhere. There is a measurable set $N$ of measure
zero such that $g_n(x)=f_n(x)$ for every $n$ and $f_n(x)\to f(x)$ for every $x\in X\setminus N$. If $X=N$, then every function on $X$ is
equal almost everywhere to a constant function. Otherwise fix $y\in E$, and let $h_n=g_n$ and $h=f$ on $X\setminus N$, and $h_n=h=y$ on
$N$. The functions $h_n$ are strongly measurable by (4), and they converge to $h$. So $h$ is strongly measurable by (1), and it is equal
to $f$ almost everywhere. For (3), replace the functions by strongly measurable functions to which they are equal almost everywhere; and
for (2), note that $f=f'$ almost everywhere implies $f\circ\varphi=f'\circ\varphi$ almost everywhere, because $\varphi^{-1}(N)$ has
measure zero for every set $N$ of measure zero. For (4), let $B_n=A_n\setminus(A_1\cup\dots\cup A_{n-1})$, and let $g_n$ be a strongly
measurable function on $A_n$ that is equal to $f$ almost everywhere on $A_n$. The function that is equal to $g_n$ on $B_n$ for every $n$
is strongly measurable by (4), and it is equal to $f$ almost everywhere. For (5), let $h\colon X\to F$ be strongly measurable with
$h=j\circ f$ almost everywhere, and let $N$ be a measurable set of measure zero that contains all points where they differ. If $X\neq N$,
let $f'=f$ on $X\setminus N$, and let $f'$ be constant on $N$. Then $j\circ f'$ is strongly measurable by (4), and $f'$ is by (5).
:::

:::{prf:proposition} Sets of coincidence and of convergence
:label: prop-coincidence-and-convergence-sets

Let $X$ be a measurable space, $E$ a metric space, and $f,g,f_1,f_2,\dots$ strongly measurable functions $X\to E$.

1. The set $\{x\in X:f(x)=g(x)\}$ is measurable.
1. If $E$ is complete, then the set $C$ of the points $x\in X$ for which the sequence $(f_n(x))$ converges is measurable, and the
   function $C\to E$, $x\mapsto\lim_nf_n(x)$ is strongly measurable.
:::

:::{prf:proof}
(1) The function $x\mapsto d(f(x),g(x))$ is measurable by {prf:ref}`prop-rules-for-strongly-measurable-maps`, and the set in
question is the set of its zeros.

(2) Since $E$ is complete, $C$ is the set of the points at which $(f_n(x))$ is a Cauchy sequence, and so

$$
C=\bigcap_{k\geq1}\bigcup_{m\geq1}\bigcap_{i,j\geq m}\{x\in X:d(f_i(x),f_j(x))<1/k\}
$$

is measurable. The second claim is {prf:ref}`prop-rules-for-strongly-measurable-maps`(1) for the restrictions to $C$.
:::

:::{prf:proposition} Functions with few discontinuities
:label: prop-measurability-of-almost-continuous-functions

Let $E$ be a metric space, and let $X$ be a topological space with a $\sigma$-algebra that contains the open sets.

1. Let $f\colon X\to E$ be a function, and let $D\subseteq X$ be a countable set such that $\{x\}$ is measurable for every $x\in D$ and
   such that the restriction of $f$ to $X\setminus D$ is continuous. If $X$ is second countable or $E$ is separable, then $f$ is strongly
   measurable.
1. If $f\colon X\to E$ is continuous and there is a compact set $K\subseteq X$ such that $f$ is constant on $X\setminus K$, then $f$ is
   strongly measurable.
1. Let $X\subseteq\mathbb{R}$ be an interval. If $f\colon X\to E$ is continuous from the right at every point of $X$ that is not its
   right endpoint, then $f$ is strongly measurable. The same is true with left and right exchanged.
:::

:::{prf:proof}
(1) The set $Y=X\setminus D$ is measurable, and the restriction of $f$ to $Y$ is continuous, hence measurable, since the open subsets of
$Y$ are the intersections of $Y$ with open sets of $X$. Its range is separable: this is clear if $E$ is separable, and if $X$ is second
countable, then $Y$ is second countable and hence separable by {prf:ref}`prop-second-countable`, and so is its continuous image
$f(Y)$. By {prf:ref}`thm-strongly-measurable-separable-range`(1) the restriction of $f$ to $Y$ is strongly measurable. The restriction
to $\{x\}$ is constant for every $x\in D$, and the claim follows from {prf:ref}`prop-rules-for-strongly-measurable-maps`(4).

(2) The map $f$ is measurable, and $f(X)$ is the union of the compact set $f(K)$ and a set with at most one point. Compact metric spaces
are separable by {prf:ref}`thm-compact-metric-spaces`.

(3) Let $f$ be continuous from the right. We may assume that $X$ has more than one point. For $n\geq1$ and $x\in X$ let $r_n(x)$ be the
smallest number in $2^{-n}\mathbb{Z}$ that is greater than $x$. Fix a point $c\in E$, and take $c=f(b)$ if $X$ has a largest element $b$.
Let $f_n(x)=f(r_n(x))$ if $r_n(x)\in X$, and $f_n(x)=c$ otherwise. The function $f_n$ is constant on the intersection of $X$ with every
interval $[k2^{-n},(k+1)2^{-n})$, $k\in\mathbb{Z}$, so it is strongly measurable by
{prf:ref}`prop-rules-for-strongly-measurable-maps`(4). If $x\in X$ is not the largest element of $X$, then $r_n(x)\in X$ for all
large $n$, and $r_n(x)>x$ converges to $x$, so that $f_n(x)\to f(x)$. If $x=b$ is the largest element, then $f_n(b)=c=f(b)$. Hence $f$ is
strongly measurable by {prf:ref}`prop-rules-for-strongly-measurable-maps`(1). The other case follows with the map $x\mapsto-x$.
:::

:::{prf:proposition} Functions continuous in one variable
:label: prop-caratheodory-functions

Let $T$ be a separable metric space, $X$ a measurable space, and $E$ a metric space. Let $u\colon T\times X\to E$ be a function such that
$t\mapsto u(t,x)$ is continuous for every $x\in X$ and $x\mapsto u(t,x)$ is strongly measurable for every $t\in T$. Then $u$ is strongly
measurable for the product of the Borel $\sigma$-algebra of $T$ and the $\sigma$-algebra of $X$.
:::

:::{prf:proof}
We may assume that $T$ is not empty. Let $t_0,t_1,\dots$ be a sequence that is dense in $T$. By
{prf:ref}`prop-nearest-point-approximation`, applied to the identity map of $T$, there are simple maps $\varphi_n\colon T\to T$
with values in $\{t_0,\dots,t_n\}$ such that $\varphi_n(t)\to t$ for every $t\in T$. Let $u_n(t,x)=u(\varphi_n(t),x)$. On the measurable
set $\{t:\varphi_n(t)=t_j\}\times X$ we have $u_n(t,x)=u(t_j,x)$, and this is a strongly measurable function of $(t,x)$ by
{prf:ref}`prop-rules-for-strongly-measurable-maps`(2). So $u_n$ is strongly measurable by item (4) of the same proposition. Since
$u$ is continuous in the first variable, $u_n(t,x)\to u(t,x)$, and item (1) gives the claim.
:::

(sec-sm-factorisation)=
## Factorisation

:::{prf:theorem} Doob–Dynkin lemma
:label: thm-doob-dynkin-lemma

Let $X$ be a set, $(Y,\mathcal{B})$ a measurable space, and $\varphi\colon X\to Y$ a map. Let $X$ carry the $\sigma$-algebra
$\varphi^{-1}(\mathcal{B})$ of the sets $\varphi^{-1}(B)$ with $B\in\mathcal{B}$.

1. Let $E$ be a nonempty complete metric space. A function $f\colon X\to E$ is strongly measurable if and only if there is a strongly
   measurable function $h\colon Y\to E$ with $f=h\circ\varphi$.
1. Let $E$ be a nonempty standard Borel space. A function $f\colon X\to E$ is measurable if and only if there is a measurable function
   $h\colon Y\to E$ with $f=h\circ\varphi$.

In particular, such a function $f$ has the same value at two points $x,x'\in X$ with $\varphi(x)=\varphi(x')$.
:::

:::{prf:proof}
The map $\varphi$ is measurable from $X$ to $Y$, so the conditions are sufficient.

(1) Let $f$ be the limit of the simple maps $f_n\colon X\to E$. For fixed $n$ let $c_1,\dots,c_m$ be the values of $f_n$, and let
$B_i\in\mathcal{B}$ with $\{f_n=c_i\}=\varphi^{-1}(B_i)$. We define $h_n\colon Y\to E$ to have the value $c_i$ on
$B_i\setminus(B_1\cup\dots\cup B_{i-1})$ for $i=1,\dots,m$, and a fixed value $c\in E$ outside $B_1\cup\dots\cup B_m$. Then $h_n$ is
simple. For $x\in X$ there is exactly one $i$ with $\varphi(x)\in B_i$, namely the one with $f_n(x)=c_i$. So $h_n\circ\varphi=f_n$. By
{prf:ref}`prop-coincidence-and-convergence-sets`(2) the set $C$ of the points $y\in Y$ for which $(h_n(y))$ converges is
measurable, and the function $h$ with $h(y)=\lim_nh_n(y)$ for $y\in C$ and $h(y)=c$ for $y\notin C$ is strongly measurable. For $x\in X$
we have $h_n(\varphi(x))=f_n(x)\to f(x)$. Hence $\varphi(x)\in C$ and $h(\varphi(x))=f(x)$.

(2) There is a complete and separable metric on $E$ whose Borel sets are the measurable sets of $E$. For this metric the strongly
measurable functions with values in $E$ are the measurable ones by {prf:ref}`thm-strongly-measurable-separable-range`, and the claim
follows from (1).
:::

For example, let $Y=X_1\times X_2$ be a product of measurable spaces, and let $f$ be a real-valued function on $Y$ that is measurable for
the $\sigma$-algebra of the sets $B\times X_2$ with $B\subseteq X_1$ measurable. Then $f(x_1,x_2)$ is a measurable function of $x_1$
alone. In probability theory the theorem says that a random variable which is measurable for the information contained in another one is a
function of it.

(sec-sm-measures)=
## Measures

:::{prf:theorem} Values in a compact set
:label: thm-almost-compact-range

Let $\mu$ be a finite measure on a measurable space $X$, let $E$ be a complete metric space, and let $f\colon X\to E$ be a strongly
measurable function. For every $\varepsilon>0$ there is a compact set $K\subseteq E$ with $\mu(\{x\in X:f(x)\notin K\})<\varepsilon$. The
same holds for an almost everywhere strongly measurable function $f$, with the measure of a measurable set that contains
$\{x\in X:f(x)\notin K\}$.
:::

:::{prf:proof}
We may assume that $X$ is not empty. Let $f$ be strongly measurable. By {prf:ref}`thm-strongly-measurable-separable-range`(1) there is
a sequence $y_0,y_1,\dots$ in $E$ whose closure contains $f(X)$. For $k\geq1$ the sets
$\{x:f(x)\in B(y_0,\frac1k)\cup\dots\cup B(y_n,\frac1k)\}$ increase with $n$, and their union is $X$. Since $\mu$ is finite,
{prf:ref}`prop-measure-properties` gives a number $n_k$ such that the complement of this set for $n=n_k$ has measure less than
$2^{-k}\varepsilon$. Let $A=\bigcap_k\big(B(y_0,\frac1k)\cup\dots\cup B(y_{n_k},\frac1k)\big)$. The set $A$ is totally bounded, and since
$E$ is complete, its closure $K$ is compact by {prf:ref}`cor-compact-closure-complete`. Moreover
$\mu(\{f\notin K\})\leq\mu(\{f\notin A\})<\sum_k2^{-k}\varepsilon=\varepsilon$.

If $f$ is equal to a strongly measurable function $g$ outside a measurable set $N$ of measure zero, let $K$ be the compact set for $g$.
The set $\{f\notin K\}$ is contained in $N\cup\{g\notin K\}$.
:::

:::{prf:proposition} Functions that vanish outside a sigma-finite set
:label: prop-functions-on-sigma-finite-sets

Let $(X,\mathcal{A},\mu)$ be a measure space, $E$ a normed space, and $f\colon X\to E$ a function.

1. The following are equivalent:

- (a) there are simple maps $f_n\colon X\to E$ with $\mu(\{f_n\neq0\})<\infty$ such that $f_n(x)\to f(x)$ for every $x\in X$;
- (b) $f$ is strongly measurable, and there are sets $A_1,A_2,\dots\in\mathcal{A}$ of finite measure such that $f(x)=0$ for every
   $x\notin\bigcup_kA_k$.

1. If (a) and (b) hold, the maps $f_n$ in (a) can be chosen such that also $\|f_n(x)-f(x)\|\leq\|f(x)\|$ and $\|f_n(x)\|\leq2\|f(x)\|$
   for all $n$ and $x$.
1. If $\mu$ is $\sigma$-finite and $E$ is a real Banach space, then $f$ is almost everywhere strongly measurable if and only if it is
   strongly measurable in the sense of {prf:ref}`def-strongly-measurable`.
:::

:::{prf:proof}
Assume (a). Then $f$ is strongly measurable, and it vanishes outside the union of the sets $\{f_n\neq0\}$, which have finite measure. This
proves (b). Now assume (b), where we may take $A_1\subseteq A_2\subseteq\cdots$. By
{prf:ref}`thm-strongly-measurable-separable-range`(1) there is a sequence $y_0,y_1,\dots$ in $E$ with $y_0=0$ whose closure contains
$f(X)$. Let $g_n$ be the maps of {prf:ref}`prop-nearest-point-approximation` for this sequence, and let $f_n=1_{A_n}g_n$. They are
simple, and they vanish outside $A_n$. If $x\in A_k$, then $f_n(x)=g_n(x)$ for $n\geq k$, and these points converge to $f(x)$. If $x$ is
in none of the sets $A_k$, then $f_n(x)=0=f(x)$. The inequalities in (2) hold for $g_n(x)$ by
{prf:ref}`prop-nearest-point-approximation`(2), and they hold for $f_n(x)=0$. This proves (a) and (2).

(3) If $f$ is equal almost everywhere to a strongly measurable function $g$, then $g$ satisfies (b), since $\mu$ is $\sigma$-finite. So
$f$ is the limit almost everywhere of the maps $f_n$ in (a) for $g$, which are the simple functions of
{prf:ref}`def-strongly-measurable`. Conversely, a limit almost everywhere of such functions is almost everywhere strongly measurable
by {prf:ref}`prop-rules-for-strongly-measurable-maps`(6).
:::

A strongly measurable function $f$ with $\int\|f\|^p\,d\mu<\infty$ for some $p>0$ satisfies condition (b) with the sets
$\{\|f\|\geq\frac1k\}$, which have finite measure by Markov's inequality ({prf:ref}`prop-markov-inequality`).

:::{prf:proposition} Measurability from level sets
:label: prop-measurability-from-level-sets

Let $(X,\mathcal{A},\mu)$ be a measure space, let $D\subseteq\mathbb{R}$ be a countable dense set, and let $f\colon X\to[-\infty,\infty]$
be a function. Suppose that for all $p,q\in D$ with $p<q$ there are sets $U,V\in\mathcal{A}$ with $\{f<p\}\subseteq U$,
$\{f>q\}\subseteq V$, and $\mu(U\cap V)=0$. Then $f$ is equal almost everywhere to a measurable function $g\colon X\to[-\infty,\infty]$.
:::

:::{prf:proof}
For $p<q$ in $D$ let $U_{pq}$ and $V_{pq}$ be sets as in the assumption. The union $N$ of the sets $U_{pq}\cap V_{pq}$ has measure zero.
For $p\in D$ let $U_p$ be the intersection of the sets $U_{pq}$ with $q\in D$ and $q>p$. It is measurable, and $\{f<p\}\subseteq U_p$. Let

$$
g(x)=\inf\{p\in D:x\in U_p\},
$$

with $\inf\emptyset=\infty$. For $c\in\mathbb{R}$ the set $\{g<c\}$ is the union of the sets $U_p$ with $p\in D$ and $p<c$, so $g$ is
measurable by {prf:ref}`prop-operations-on-measurable-functions`(1).

Let $x\in X\setminus N$. If $p\in D$ and $f(x)<p$, then $x\in U_p$ and $g(x)\leq p$. Since $D$ is dense, $g(x)\leq f(x)$. Suppose that
$g(x)<f(x)$. Then there are $p\in D$ with $x\in U_p$ and $p<f(x)$, and $q\in D$ with $p<q<f(x)$. So $x\in U_p\subseteq U_{pq}$ and
$x\in\{f>q\}\subseteq V_{pq}$, and hence $x\in N$, a contradiction. Therefore $f=g$ outside $N$.
:::

The proposition applies to functions that are obtained from sets by an infimum or a limit, and whose level sets can be compared with
measurable sets although their measurability is not known in advance. The derivative of one measure with respect to another is an example.

% history

Bochner called a function with values in a Banach space measurable if it is a limit almost everywhere of functions with finitely many
values, in the paper of 1933 in which he extended the Lebesgue integral to such functions (Section 2, I, p. 263 of {cite}`Bochner1933`). The
book of Cohn takes the characterisation in {prf:ref}`thm-strongly-measurable-separable-range`(1) as the definition of strongly
measurable functions, and proves that these are the pointwise limits of simple measurable functions (Appendix E of {cite}`Cohn2013`). For the
weak measurability of functions with values in a Banach space see [](#sec-bochner-integral).

Kallenberg names the lemma on the factorisation of a measurable function after Doob, and states it for functions with values in a standard
Borel space (Lemma 1.14 of {cite}`Kallenberg2021`). Billingsley has the case of finitely many real-valued functions, with the same proof
(Theorem 20.1 of {cite}`Billingsley1995`). The proof of {prf:ref}`thm-almost-compact-range` is the one by which Cohn shows that finite Borel
measures on complete separable metric spaces are regular (Proposition 8.1.12 of {cite}`Cohn2013`).
{prf:ref}`prop-caratheodory-functions` and {prf:ref}`prop-measurability-from-level-sets` and the case of right-continuous functions are
taken from Mathlib, with the proof of the second one.

% formalisation-note

The formalisation links on this page point to Mathlib, where the space of values is a topological space, metrizable where this is needed.
Strongly measurable functions are in the directory `Mathlib/MeasureTheory/Function/StronglyMeasurable` (by Rémy Degenne and
Sébastien Gouëzel), and the approximation by nearest points is in `Mathlib/MeasureTheory/Function/SimpleFuncDense.lean` (by
Zhouhang Zhou, Yury Kudryashov, and Heather Macbeth). The Doob–Dynkin lemma is in `FactorsThrough.lean` (by Etienne Marion),
and the compact range and the criterion by level sets are in `AlmostCompactRange.lean` and `AEMeasurableOrder.lean`
(by Sébastien Gouëzel), all in `Mathlib/MeasureTheory/Function`.
