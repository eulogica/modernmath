(sec-topological-mixing)=
# Topological mixing

A map of a topological space into itself is topologically mixing if for every two nonempty open sets the images of the first set under the
iterates of the map meet the second one from some time on. So every nonempty open set, however small, is spread over the whole space and
stays spread. For example, doubling the angle is a mixing map of the circle, because every arc covers the circle after finitely many
doublings. A rotation of the circle is not mixing, because it moves a short arc around without stretching it. A mixing map is topologically
transitive. The converse is false, as the rotations by irrational multiples of a full turn show. Weak mixing lies between the two notions.

This page contains, as its main results, the theorem that a continuous or open map $f$ is topologically mixing if and only if one of its
iterates $f^k$ with $k\geq1$ is ({prf:ref}`thm-iterates-of-mixing-maps`); the theorem that a flow of the real line is topologically mixing
if and only if one of its time maps for positive times is ({prf:ref}`thm-mixing-flows-and-time-maps`), and the same statement for semiflows
({prf:ref}`prop-mixing-semiflows-and-time-maps`); and the theorem that for a continuous and weakly mixing map $f$ all finite products of $f$
with itself are topologically transitive and all iterates $f^k$ with $k\geq1$ are weakly mixing ({prf:ref}`thm-weakly-mixing-maps`).

It also contains the definition of topologically mixing maps and flows and of weakly mixing maps ({prf:ref}`def-topological-mixing`); the
transitivity of mixing maps and flows ({prf:ref}`prop-mixing-implies-transitivity`); the behaviour under semiconjugacies
({prf:ref}`prop-factors-of-mixing-systems`) and products ({prf:ref}`prop-products-of-mixing-maps`); a criterion for weak mixing by long
intervals of transition times ({prf:ref}`prop-weak-mixing-from-long-intervals`); common times for the transitions between the points of
totally bounded sets ({prf:ref}`prop-common-times-for-transitions`); the definition of topologically exact maps
({prf:ref}`def-topologically-exact-map`) and the fact that they are mixing ({prf:ref}`prop-topologically-exact-maps`); the fact that
isometric maps of metric spaces with at least two points are not weakly mixing ({prf:ref}`prop-isometric-maps-are-not-weakly-mixing`); the
topological Markov shifts that are mixing ({prf:ref}`prop-mixing-markov-shifts`); and examples, among them multiplications on the circle,
shifts, and maps that are weakly mixing but not mixing ({prf:ref}`ex-topologically-mixing-maps`).

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$. For a map $f\colon X\to X$ the map $f^n$ is the $n$th iterate, and $f^{-n}(A)$ is the
preimage of $A$ under $f^n$. The set $N_f(U,V)$ of the transition times from $U$ to $V$ consists of the $n\in\mathbb{N}$ with
$f^n(U)\cap V\neq\emptyset$ ({prf:ref}`def-topologically-transitive-map`). A set of natural numbers contains arbitrarily long intervals if
for every $l\in\mathbb{N}$ it contains $l+1$ consecutive numbers. A map is assumed to be continuous only where this is said. Flows and
ordered topological monoids are as on [](#sec-flows-and-semiflows).

(sec-mixing-maps-and-flows)=
## Mixing maps and flows

:::{prf:definition} Topologically mixing, weakly mixing
:label: def-topological-mixing

Let $X$ be a topological space, and let $f\colon X\to X$ be a map. The map $f$ is *topologically mixing* if for all nonempty open sets
$U,V\subseteq X$ there is $m\in\mathbb{N}$ with

$$
f^n(U)\cap V\neq\emptyset\qquad\text{for all }n\geq m .
$$

It is *weakly mixing* if the map $f\times f\colon X\times X\to X\times X$, $(x,y)\mapsto(f(x),f(y))$, is topologically transitive.

Let $T$ be an ordered topological monoid in which every two elements have a common upper bound. A flow $\varphi$ of $T$ on $X$ is
*topologically mixing* if for all nonempty open sets $U,V\subseteq X$ there is $s\in T$ with $\varphi_t(U)\cap V\neq\emptyset$ for all
$t\geq s$.
:::

So $f$ is topologically mixing if and only if, for all nonempty open sets $U,V\subseteq X$, all but finitely many natural numbers belong to
$N_f(U,V)$. A continuous map $f$ is topologically mixing if and only if the flow of $\mathbb{N}$ by its iterates is, and for a homeomorphism
the same holds for the flow of $\mathbb{Z}$ with the time maps $f^n$. For a flow $\varphi$ of $\mathbb{Z}$ or $\mathbb{R}$ the sets
$\varphi_t(U)\cap V$ and $U\cap\varphi_{-t}(V)$ are both empty or both nonempty. Hence $\varphi$ is topologically mixing if and only if the
reversed flow is, and if and only if for all nonempty open sets $U$ and $V$ there is $s$ with $\varphi_t(U)\cap V\neq\emptyset$ for all $t$
with $|t|\geq s$. The weak mixing of actions that preserve a probability measure is another notion ({prf:ref}`def-weakly-mixing-action`).

:::{prf:proposition} Mixing and transitivity
:label: prop-mixing-implies-transitivity

1. Every topologically mixing map is topologically transitive.
1. Let $T$ be an ordered topological monoid in which every two elements have a common upper bound. Every topologically mixing flow of $T$ is
   forward transitive, and so it is topologically transitive.
:::

:::{prf:proof}
Let $U$ and $V$ be nonempty open sets. In (1) the number $m$ in {prf:ref}`def-topological-mixing` belongs to $N_f(U,V)$. In (2) let $s\in T$
be as in the definition, and let $t$ be a common upper bound of $s$ and $0$. Then $t\geq0$ and $\varphi_t(U)\cap V\neq\emptyset$.
:::

Mixing passes to every system whose space contains a dense continuous image of the given one, if the map respects the dynamics.

:::{prf:proposition} Factors of mixing systems
:label: prop-factors-of-mixing-systems

Let $X$ and $Y$ be topological spaces.

1. Let $f\colon X\to X$ and $g\colon Y\to Y$ be maps, and let $\pi\colon X\to Y$ be a continuous map with $\pi\circ f=g\circ\pi$ such that
   $\pi(X)$ is dense in $Y$. If $f$ is topologically mixing, then so is $g$.
1. Let $k\colon X\to Y$ be a homeomorphism. A map $f\colon X\to X$ is topologically mixing if and only if $k\circ f\circ k^{-1}$ is.
1. Let $T$ be an ordered topological monoid in which every two elements have a common upper bound. Every factor of a topologically mixing
   flow of $T$ is topologically mixing. If two flows of $T$ are conjugate and one of them is topologically mixing, then so is the other one.
:::

:::{prf:proof}
(1) Let $U,V\subseteq Y$ be nonempty open sets. The sets $\pi^{-1}(U)$ and $\pi^{-1}(V)$ are open, and they are not empty, because $\pi(X)$
is dense. If $x\in\pi^{-1}(U)$ and $f^n(x)\in\pi^{-1}(V)$, then $\pi(x)\in U$ and $g^n(\pi(x))=\pi(f^n(x))\in V$. So
$N_f(\pi^{-1}(U),\pi^{-1}(V))\subseteq N_g(U,V)$, and if only finitely many numbers are missing in the first set, then the same is true for
the second one.

(2) We apply (1) to $k$ and to $k^{-1}$.

(3) Let $\pi$ be a semiconjugacy from $\varphi$ to $\psi$, and let $U,V\subseteq Y$ be nonempty open sets. As in (1), if
$\varphi_t(\pi^{-1}(U))$ meets $\pi^{-1}(V)$, then $\psi_t(U)$ meets $V$. A conjugacy and its inverse are semiconjugacies.
:::

A transition time of a product is a common transition time of the factors. So a product of two transitive maps can fail to be transitive,
whereas mixing passes to products.

:::{prf:proposition} Products
:label: prop-products-of-mixing-maps

Let $f\colon X\to X$ and $g\colon Y\to Y$ be maps of nonempty topological spaces, and let $f\times g$ be the map $(x,y)\mapsto(f(x),g(y))$
of $X\times Y$ into itself.

1. The map $f\times g$ is topologically mixing if and only if $f$ and $g$ are topologically mixing.
1. If $f$ is topologically mixing and $N_g(U,V)$ is infinite for all nonempty open sets $U,V\subseteq Y$, then $f\times g$ is topologically
   transitive. In particular this holds if $f$ is topologically mixing and $g$ is continuous and topologically transitive with a dense image
   $g(Y)$. The image is dense if $Y$ is a Hausdorff space.
1. If $f$ is topologically mixing, then $f$ is weakly mixing. If $f$ is weakly mixing, then $f$ is topologically transitive.
1. Let $\pi\colon X\to Y$ be a continuous map with $\pi\circ f=g\circ\pi$ such that $\pi(X)$ is dense in $Y$. If $f$ is weakly mixing, then
   so is $g$.
:::

:::{prf:proof}
For $U,V\subseteq X$ and $U',V'\subseteq Y$ we have

$$
N_{f\times g}(U\times U',V\times V')=N_f(U,V)\cap N_g(U',V'),
$$

because $(f\times g)^n(x,y)=(f^n(x),g^n(y))$. By {prf:ref}`prop-product-topology`(2) every nonempty open subset of $X\times Y$ contains a
set $U\times U'$ with nonempty open sets $U\subseteq X$ and $U'\subseteq Y$. So it suffices to consider such sets.

(1) If only finitely many numbers are missing in $N_f(U,V)$ and in $N_g(U',V')$, then only finitely many are missing in the intersection.
Conversely the projections of $X\times Y$ to $X$ and to $Y$ are continuous ({prf:ref}`prop-product-continuity`(1)) and surjective, because
$X$ and $Y$ are not empty. They commute with the maps, and we can apply {prf:ref}`prop-factors-of-mixing-systems`(1).

(2) An infinite set of natural numbers meets every set in which only finitely many numbers are missing. The second claim follows from
{prf:ref}`prop-late-visits-of-maps`, and the third one is {prf:ref}`lem-image-of-a-transitive-map`(2).

(3) If $f$ is topologically mixing, then so is $f\times f$ by (1), and it is topologically transitive by
{prf:ref}`prop-mixing-implies-transitivity`(1). If $f\times f$ is topologically transitive, then so is $f$ by
{prf:ref}`prop-rules-for-transitive-maps`(1), applied to a projection.

(4) The map $\pi\times\pi$ is continuous ({prf:ref}`prop-product-continuity`(2)), and it satisfies
$(\pi\times\pi)\circ(f\times f)=(g\times g)\circ(\pi\times\pi)$. Its image is dense in $Y\times Y$, because it meets every set $U\times V$
with nonempty open sets $U,V\subseteq Y$. So the claim is {prf:ref}`prop-rules-for-transitive-maps`(1) for $\pi\times\pi$.
:::

(sec-weakly-mixing-maps)=
## Weakly mixing maps

If $f\times f$ is topologically transitive, then one time serves two pairs of open sets. The commutation of $f$ with its iterates allows one
to replace two pairs by one, and so one time serves any finite number of pairs.

:::{prf:theorem} Weakly mixing maps
:label: thm-weakly-mixing-maps

Let $f\colon X\to X$ be a continuous and weakly mixing map of a topological space $X$.

1. Let $r\geq1$, and let $U_1,\dots,U_r$ and $V_1,\dots,V_r$ be nonempty open subsets of $X$. Then there are nonempty open sets
   $A,B\subseteq X$ with $N_f(A,B)\subseteq N_f(U_i,V_i)$ for $1\leq i\leq r$. In particular the map $f\times\dots\times f$ of $X^r$ into
   itself is topologically transitive for every $r\geq1$.
1. If $f(X)$ is dense in $X$, for instance if $X$ is a Hausdorff space, then $N_f(U,V)$ contains arbitrarily long intervals for all nonempty
   open sets $U,V\subseteq X$.
1. The map $f^k$ is weakly mixing for every $k\geq1$.
:::

:::{prf:proof}
(1) For $r=1$ we take $A=U_1$ and $B=V_1$. Let $r=2$. Since $f\times f$ is topologically transitive, there is $n\in\mathbb{N}$ with
$f^n(U_1)\cap U_2\neq\emptyset$ and $f^n(V_1)\cap V_2\neq\emptyset$. The sets $A=U_1\cap f^{-n}(U_2)$ and $B=V_1\cap f^{-n}(V_2)$ are open
and not empty. Let $l\in N_f(A,B)$, and let $x\in A$ with $f^l(x)\in B$. Then $x\in U_1$ and $f^l(x)\in V_1$. Moreover $f^n(x)\in U_2$ and
$f^l(f^n(x))=f^n(f^l(x))\in V_2$. So $l$ belongs to $N_f(U_1,V_1)$ and to $N_f(U_2,V_2)$. If $r\geq3$ and $A'$ and $B'$ are sets for the
first $r-1$ pairs, then the sets for the two pairs $A',B'$ and $U_r,V_r$ have the required property.

The set $N_f(A,B)$ is not empty, since $f$ is topologically transitive by {prf:ref}`prop-products-of-mixing-maps`(3). Every nonempty open
subset of $X^r$ contains a product of nonempty open subsets of $X$ ({prf:ref}`prop-product-topology`(2)). Hence the map
$f\times\dots\times f$ is topologically transitive.

(2) The map $f$ is topologically transitive by {prf:ref}`prop-products-of-mixing-maps`(3), and so $f(X)$ is dense if $X$ is a Hausdorff
space ({prf:ref}`lem-image-of-a-transitive-map`(2)). Let $f(X)$ be dense. The preimage of a nonempty open set under $f$ is open, and it is
not empty, because the set meets $f(X)$. So $f^{-j}(V)$ is open and not empty for every nonempty open set $V$ and every $j\in\mathbb{N}$.
Let $U$ and $V$ be nonempty open sets, and let $l\in\mathbb{N}$. By (1) there are nonempty open sets $A$ and $B$ with
$N_f(A,B)\subseteq N_f(U,f^{-j}(V))$ for $0\leq j\leq l$. Since $f$ is topologically transitive, there is $n\in N_f(A,B)$. For
$0\leq j\leq l$ there is $x\in U$ with $f^n(x)\in f^{-j}(V)$, and so $n+j\in N_f(U,V)$. Therefore $N_f(U,V)$ contains the numbers
$n,n+1,\dots,n+l$.

(3) Let $U,U',V,V'\subseteq X$ be nonempty open sets. If $f(X)$ is not dense, then $U$ meets $V$ and $U'$ meets $V'$ by
{prf:ref}`lem-image-of-a-transitive-map`(1), and so $0$ is a common transition time of $f^k$. Let $f(X)$ be dense. By (1) there are nonempty
open sets $A$ and $B$ with $N_f(A,B)\subseteq N_f(U,V)\cap N_f(U',V')$. By (2) the set $N_f(A,B)$ contains $k$ consecutive numbers, and one
of them is a multiple $kn$ of $k$. Then $(f^k)^n(U)$ meets $V$, and $(f^k)^n(U')$ meets $V'$. In both cases there is a transition time of
$f^k\times f^k$ from $U\times U'$ to $V\times V'$. So $f^k\times f^k$ is topologically transitive ({prf:ref}`prop-product-topology`(2)).
:::

In (2) the hypothesis that $f(X)$ is dense cannot be omitted. For the constant map $f$ in {prf:ref}`ex-topologically-transitive-maps`(7) all
nonempty open subsets of $X$ contain the point $a$, and so all nonempty open subsets of $X\times X$ contain the point $(a,a)$. So $f$ is
weakly mixing, but $N_f(\{a\},\{a\})=\{0\}$. Conversely long intervals of transition times imply weak mixing, on every space.

:::{prf:proposition} Weak mixing and long intervals
:label: prop-weak-mixing-from-long-intervals

Let $f\colon X\to X$ be a continuous map of a topological space $X$ such that $N_f(U,V)$ contains arbitrarily long intervals for all
nonempty open sets $U,V\subseteq X$. Then $f$ is weakly mixing.
:::

:::{prf:proof}
We first show that $N_f(U,V)\cap N_f(U,W)\neq\emptyset$ for all nonempty open sets $U,V,W\subseteq X$. Let $k\in N_f(V,W)$. The set
$V'=V\cap f^{-k}(W)$ is open and not empty. By hypothesis there is $n\geq k$ such that $N_f(U,V')$ contains the numbers $n-k,n-k+1,\dots,n$.
Since $n\in N_f(U,V')$, we have $n\in N_f(U,V)$. Since $n-k\in N_f(U,V')$, there is $x\in U$ with $f^{n-k}(x)\in f^{-k}(W)$, and so
$n\in N_f(U,W)$.

Now let $U_1,U_2,V_1,V_2\subseteq X$ be nonempty open sets. We have shown that there is a number $n\in N_f(U_1,U_2)\cap N_f(U_1,V_2)$. So
the open sets $E_1=U_1\cap f^{-n}(U_2)$ and $E_2=U_1\cap f^{-n}(V_2)$ are not empty, and there is $t\in N_f(E_1,V_1)\cap N_f(E_1,E_2)$. Then
$t\in N_f(U_1,V_1)$. Moreover there is $y\in E_1$ with $f^t(y)\in E_2$. The point $f^n(y)$ lies in $U_2$, and
$f^t(f^n(y))=f^n(f^t(y))\in V_2$. So $t\in N_f(U_2,V_2)$, and $(f\times f)^t(U_1\times U_2)$ meets $V_1\times V_2$. By
{prf:ref}`prop-product-topology`(2) this shows that $f\times f$ is topologically transitive.
:::

(sec-iterates-and-time-maps)=
## Iterates and time maps

A transitive map can have iterates that are not transitive ({prf:ref}`ex-topologically-transitive-maps`(1)). For mixing this does not
happen. Conversely one mixing iterate suffices, if the map is continuous or open.

:::{prf:theorem} Iterates of mixing maps
:label: thm-iterates-of-mixing-maps

Let $f\colon X\to X$ be a map of a topological space $X$, and let $k\geq1$.

1. If $f$ is topologically mixing, then so is $f^k$.
1. Let $f$ be continuous, or let $f$ be an open map. If $f^k$ is topologically mixing, then so is $f$.
:::

:::{prf:proof}
Let $U,V\subseteq X$ be nonempty open sets.

(1) If $f^n(U)\cap V\neq\emptyset$ for all $n\geq m$, then $(f^k)^n(U)=f^{kn}(U)$ meets $V$ for all $n\geq m$.

(2) Suppose first that $f$ is continuous. Let $0\leq r<k$. Since $f^k$ is topologically mixing, there are $n\geq1$ and $x\in X$ with
$f^{kn}(x)\in V$. Then $f^{kn-r}(x)\in f^{-r}(V)$, and so the open set $f^{-r}(V)$ is not empty. Hence there is $m$ such that $f^{kq}(U)$
meets $f^{-r}(V)$ for all $q\geq m$ and all $r$ with $0\leq r<k$. Let $n\geq km$. We write $n=kq+r$ with $0\leq r<k$. Then $q\geq m$, and
there is $x\in U$ with $f^{kq}(x)\in f^{-r}(V)$, that is, $f^n(x)\in V$.

Now suppose that $f$ is an open map. The sets $f^r(U)$ with $0\leq r<k$ are open and not empty. So there is $m$ such that
$f^{kq}(f^r(U))=f^{kq+r}(U)$ meets $V$ for all $q\geq m$ and all these $r$. Hence $f^n(U)$ meets $V$ for all $n\geq km$.
:::

Without a hypothesis on $f$ the second part is false ({prf:ref}`ex-topologically-mixing-maps`(7)).

For a semiflow the time maps play the role of the iterates. Between two multiples of $t$ there is an interval of times, and since this
interval is compact, finitely many open sets serve for all of them.

:::{prf:proposition} Mixing semiflows and their time maps
:label: prop-mixing-semiflows-and-time-maps

Let $\varphi$ be a semiflow on a topological space $X$, and let $t>0$. Then $\varphi$ is topologically mixing if and only if the time map
$\varphi_t$ is topologically mixing. In particular, if one of the time maps for positive times is topologically mixing, then so are all
others.
:::

:::{prf:proof}
Let $U,V\subseteq X$ be nonempty open sets. If $\varphi_{t'}(U)\cap V\neq\emptyset$ for all $t'\geq s$, then
$(\varphi_t)^n(U)=\varphi_{nt}(U)$ ({prf:ref}`prop-time-maps`(1)) meets $V$ for all $n\in\mathbb{N}$ with $nt\geq s$.

Conversely let $\varphi_t$ be topologically mixing. Then there are an integer $n_0\geq1$ and a point $x_0\in X$ with
$\varphi_{n_0t}(x_0)\in V$. Let $r\in[0,t]$. The point $w=\varphi_{n_0t-r}(x_0)$ satisfies $\varphi_r(w)=\varphi_{n_0t}(x_0)\in V$. Since
the map $(r',x)\mapsto\varphi_{r'}(x)$ is continuous at $(r,w)$, there are an open interval $I_r\subseteq\mathbb{R}$ that contains $r$ and
an open neighbourhood $W_r$ of $w$ with $\varphi_{r'}(W_r)\subseteq V$ for all $r'\in I_r$ with $r'\geq0$. The compact interval $[0,t]$ is
covered by finitely many intervals $I_{r_1},\dots,I_{r_k}$. Since $\varphi_t$ is topologically mixing, there is $m\in\mathbb{N}$ such that
$\varphi_{nt}(U)$ meets $W_{r_i}$ for all $n\geq m$ and $1\leq i\leq k$. Let $s\geq mt$. We write $s=nt+r'$ with $n\in\mathbb{N}$ and
$0\leq r'<t$. Then $n\geq m$, and $r'\in I_{r_i}$ for some $i$. There is $x\in U$ with $\varphi_{nt}(x)\in W_{r_i}$. It follows that
$\varphi_s(x)=\varphi_{r'}(\varphi_{nt}(x))\in V$. Hence $\varphi_s(U)\cap V\neq\emptyset$ for all $s\geq mt$.
:::

For the mixing of a flow of $\mathbb{R}$ only the times $t\geq0$ matter, and so the statement passes to these flows.

:::{prf:theorem} Mixing flows and their time maps
:label: thm-mixing-flows-and-time-maps

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, and let $t>0$. Then $\varphi$ is topologically mixing if and only if the
time map $\varphi_t$ is topologically mixing.
:::

:::{prf:proof}
Let $\psi$ be the restriction of $\varphi$ to the times $s\geq0$ ({prf:ref}`def-operations-on-flows`(1)), which is a semiflow with
$\psi_s=\varphi_s$ for all $s\geq0$. If a time $s\in\mathbb{R}$ satisfies the condition in {prf:ref}`def-topological-mixing` for $\varphi$
and two nonempty open sets, then so does every greater time. So we can take $s\geq0$, and $\varphi$ is topologically mixing if and only if
$\psi$ is. Now the claim is {prf:ref}`prop-mixing-semiflows-and-time-maps` for $\psi$ and $\psi_t=\varphi_t$.
:::

(sec-common-times-for-transitions)=
## Common times

In the definition of mixing, the time after which the images of $U$ meet $V$ depends on $U$ and $V$. If $U$ and $V$ are balls with a given
radius around points of totally bounded sets, then one time serves for all of them.

:::{prf:proposition} Common times for transitions
:label: prop-common-times-for-transitions

Let $(X,d)$ be a pseudometric space, let $f\colon X\to X$ be a topologically mixing map, let $K,L\subseteq X$ be totally bounded, and let
$\varepsilon>0$. Then there is $m\in\mathbb{N}$ such that for all $n\geq m$, $x\in K$, and $z\in L$ there is $y\in X$ with

$$
d(y,x)<\varepsilon\qquad\text{and}\qquad d(f^n(y),z)<\varepsilon .
$$

If $X$ is compact, this holds for $K=L=X$.
:::

:::{prf:proof}
There are points $x_1,\dots,x_p$ and $z_1,\dots,z_q$ of $X$ such that the balls $B(x_i,\frac\varepsilon2)$ cover $K$ and the balls
$B(z_j,\frac\varepsilon2)$ cover $L$. Since $f$ is topologically mixing, there is $m$ such that $f^n(B(x_i,\frac\varepsilon2))$ meets
$B(z_j,\frac\varepsilon2)$ for all $n\geq m$, $1\leq i\leq p$, and $1\leq j\leq q$. Let $n\geq m$, $x\in K$, and $z\in L$. There are $i$ and
$j$ with $d(x,x_i)<\frac\varepsilon2$ and $d(z,z_j)<\frac\varepsilon2$, and there is $y\in B(x_i,\frac\varepsilon2)$ with
$f^n(y)\in B(z_j,\frac\varepsilon2)$. The claim follows from the triangle inequality. Compact spaces are totally bounded by
{prf:ref}`prop-totally-bounded-sets`(3).
:::

(sec-criteria-for-mixing)=
## Criteria and examples

A map is mixing if every nonempty open set covers the whole space after finitely many steps.

:::{prf:definition} Topologically exact map
:label: def-topologically-exact-map

A map $f\colon X\to X$ of a topological space $X$ is *topologically exact* if for every nonempty open set $U\subseteq X$ there is $n\geq1$
with $f^n(U)=X$.
:::

:::{prf:proposition} Topologically exact maps
:label: prop-topologically-exact-maps

Every topologically exact map is topologically mixing.
:::

:::{prf:proof}
Let $f\colon X\to X$ be topologically exact, let $U,V\subseteq X$ be nonempty open sets, and let $n\geq1$ with $f^n(U)=X$. Then
$X=f(f^{n-1}(U))$, and so $f$ is surjective. Hence $f^l(U)=f^{l-n}(X)=X$ meets $V$ for all $l\geq n$.
:::

Isometric maps are at the other extreme, because two points that are close to each other never move apart.

:::{prf:proposition} Isometric maps
:label: prop-isometric-maps-are-not-weakly-mixing

Let $(X,d)$ be a metric space with at least two points, and let $f\colon X\to X$ be an isometric map. Then $f$ is not weakly mixing, and so
it is not topologically mixing.
:::

:::{prf:proof}
Let $a$ and $b$ be two different points of $X$, and let $\delta=\frac14d(a,b)$. If $x,y\in B(a,\delta)$, then
$d(f^n(x),f^n(y))=d(x,y)<2\delta$ for all $n\in\mathbb{N}$. If $x'\in B(a,\delta)$ and $y'\in B(b,\delta)$, then
$d(x',y')>4\delta-2\delta=2\delta$. So $(f\times f)^n$ does not carry any point of the open set $B(a,\delta)\times B(a,\delta)$ into the
open set $B(a,\delta)\times B(b,\delta)$, and $f$ is not weakly mixing. The second claim follows from
{prf:ref}`prop-products-of-mixing-maps`(3).
:::

If every letter has a successor and a predecessor, then the shift of a topological Markov shift ({prf:ref}`def-topological-markov-shift`) is
topologically transitive if and only if the transition matrix is irreducible ({prf:ref}`thm-transitive-markov-shifts`). Irreducibility says
that some admissible word leads from any letter to any other letter. For mixing there must be such words of all large lengths.

:::{prf:proposition} Mixing topological Markov shifts
:label: prop-mixing-markov-shifts

Let $A$ be a nonempty discrete space, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$. Suppose
that every letter has a successor and a predecessor. The following are equivalent:

- (a) the shift $\sigma\colon X_T\to X_T$ is topologically mixing;
- (b) the shift $\sigma\colon X_T^+\to X_T^+$ is topologically mixing;
- (c) for all $a,b\in A$ there is $m\in\mathbb{N}$ such that for every $n\geq m$ there is an admissible word $a_0a_1\cdots a_n$ with $a_0=a$
  and $a_n=b$.

If $A$ is finite, then these conditions are also equivalent to the following one:

- (d) the matrix $T$ is primitive.
:::

:::{prf:proof}
Let $X$ be one of the spaces $X_T$ and $X_T^+$. By {prf:ref}`prop-admissible-words`(2) and {prf:ref}`cor-words-of-two-sided-markov-shifts`
every admissible word occurs in a point of $X$, for $X_T^+$ from the position $0$ on, and for $X_T$ from any given position on.

Let $\sigma\colon X\to X$ be topologically mixing, and let $a,b\in A$. The sets $\{x\in X:x_0=a\}$ and $\{x\in X:x_0=b\}$ are open, and they
are not empty, because words with one letter are admissible. So there is $m$ such that for every $n\geq m$ there is $x\in X$ with $x_0=a$
and $x_n=b$. The word $x_0x_1\cdots x_n$ is admissible. So (a) implies (c), and (b) implies (c).

Suppose that (c) holds. Let $U$ and $V$ be nonempty open subsets of $X$, and let $u\in U$ and $v\in V$. By
{prf:ref}`prop-product-topology`(2) there is $l\in\mathbb{N}$ such that $U$ contains all points of $X$ that agree with $u$ at the positions
from $q$ to $l$ and $V$ contains all points of $X$ that agree with $v$ at these positions, where $q=-l$ for $X=X_T$ and $q=0$ for $X=X_T^+$.
Let $m$ be the number in (c) for the letters $a=u_l$ and $b=v_q$, and let $n\geq l-q+m$. Since $n+q-l\geq m$, there is an admissible word
$w_lw_{l+1}\cdots w_{n+q}$ with $w_l=u_l$ and $w_{n+q}=v_q$. The word $z_qz_{q+1}\cdots z_{n+l}$ with

$$
\begin{aligned}
z_i&=u_i&&\text{for }q\leq i\leq l,\\
z_i&=w_i&&\text{for }l\leq i\leq n+q,\\
z_i&=v_{i-n}&&\text{for }n+q\leq i\leq n+l
\end{aligned}
$$

is well defined and admissible. So there is $x\in X$ with $x_i=z_i$ for $q\leq i\leq n+l$. Then $x\in U$, and $\sigma^n(x)\in V$, because
$\sigma^n(x)_i=x_{n+i}=v_i$ for $q\leq i\leq l$. Hence $\sigma\colon X\to X$ is topologically mixing.

Let $A$ be finite. The admissible words $a_0a_1\cdots a_n$ are the sequences of the vertices of the paths of length $n$ in the digraph of
$T$ ({prf:ref}`def-matrix-digraph`). So by {prf:ref}`thm-matrix-powers-paths` the entry of $T^n$ in the row $a$ and the column $b$ is
positive if and only if there is such a word with $a_0=a$ and $a_n=b$. If (c) holds, then there is $n\geq1$ that serves for all of the
finitely many pairs $(a,b)$. All entries of $T^n$ are positive, and $T$ is primitive. Conversely let all entries of $T^k$ be positive, where
$k\geq1$, let $a,b\in A$, and let $n\geq k$. Since every letter has a predecessor, there is an admissible word $a_k\cdots a_n$ with $a_n=b$.
There is also an admissible word $a_0\cdots a_k$ with $a_0=a$ that ends with the letter $a_k$ of the first one. Together they form an
admissible word $a_0a_1\cdots a_n$ from $a$ to $b$. So (c) holds with $m=k$.
:::

The hypothesis on the letters cannot be omitted. For the matrix in {prf:ref}`ex-markov-shifts`(3) both spaces have only one point, and so
the shifts are topologically mixing, but the matrix is not primitive.

For example, the golden mean shift of {prf:ref}`ex-markov-shifts`(1) is topologically mixing, because all entries of the square of its
transition matrix are positive. For the matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ the shift exchanges the two points of $X_T$, which is
a discrete space. It is topologically transitive ({prf:ref}`ex-topologically-transitive-maps`(1)), but it is not topologically mixing,
because no power of this matrix has only positive entries.

:::{prf:example} Topologically mixing maps
:label: ex-topologically-mixing-maps

1. Let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ be the circle, and let $\pi_1\colon\mathbb{R}\to\mathbb{T}$ be the canonical projection
   ({prf:ref}`def-circle-group`). For every integer $q$ with $|q|\geq2$ the map $u\mapsto qu$ of $\mathbb{T}$ into itself is topologically
   exact, and so it is topologically mixing.
1. Let $A$ be a nonempty topological space. The shift $\sigma$ of the full shift $A^{\mathbb{N}}$ ({prf:ref}`def-full-shift`) is
   topologically exact, and the shift $\sigma$ of the full shift $A^{\mathbb{Z}}$ is topologically mixing.
1. Let $X$ be a Hausdorff space with at least two points. The identity of $X$ is not topologically mixing. More generally a map
   $f\colon X\to X$ with $f^k=\mathrm{id}$ for some $k\geq1$ and a flow $\varphi$ of $\mathbb{R}$ on $X$ with $\varphi_t=\mathrm{id}$ for
   some $t>0$ are not topologically mixing. In particular the flow $\varphi_t(z)=e^{it}z$ of $\mathbb{R}$ on the circle
   $\{z\in\mathbb{C}:|z|=1\}$ is topologically transitive, but not topologically mixing.
1. Every irrational rotation of $\mathbb{T}$ ({prf:ref}`def-circle-rotation`) is minimal and topologically transitive, but not weakly
   mixing.
1. Let $D$ be a set of positive integers, and let $S_D$ be the set of the sequences $x\in\{0,1\}^{\mathbb{N}}$ such that $j-i\in D$ for all
   $i<j$ with $x_i=x_j=1$. This set is a one-sided subshift ({prf:ref}`def-subshift-over-monoid`), and it is a compact metrizable space. The
   shift $\sigma\colon S_D\to S_D$, for which $\sigma(x)_i=x_{i+1}$, is continuous. It is topologically mixing if and only if only finitely
   many positive integers do not belong to $D$. It is weakly mixing if and only if $D$ contains arbitrarily long intervals.
1. If $D$ is the set of the positive integers that are not powers of $2$, then the map $\sigma$ in (5) is weakly mixing, but not
   topologically mixing.
1. Let $A=\pi_1(\mathbb{Q})\subseteq\mathbb{T}$, let $B$ be a countably infinite set of points $\pi_1(s)$ with irrational $s\in(0,\frac12)$,
   let $b\colon A\to B$ be a bijection, and let $X$ be the subspace $A\cup B$ of $\mathbb{T}$. We define $f\colon X\to X$ by $f(a)=b(a)$ and
   $f(b(a))=2a$ for $a\in A$. Then $f^2$ is topologically mixing, but $f$ is not.
:::

:::{prf:proof}
(1) Let $U\subseteq\mathbb{T}$ be a nonempty open set. Its preimage in $\mathbb{R}$ is open and contains an interval $(\alpha,\beta)$ with
$\alpha<\beta$. Let $n\geq1$ with $|q|^n(\beta-\alpha)>1$. The $n$th iterate of the map is $u\mapsto q^nu$, and it maps $U$ onto a set that
contains the image of an interval of length greater than $1$ under $\pi_1$, that is, onto $\mathbb{T}$.

(2) Let $U$ and $V$ be nonempty open sets. By {prf:ref}`prop-product-topology`(2) there is $k\in\mathbb{N}$ such that $U$ contains a
nonempty set that is defined by conditions $x_i\in U_i$ with open sets $U_i\subseteq A$ for finitely many $i$ with $|i|\leq k$, and such
that $V$ contains a nonempty set that is defined by conditions $x_i\in V_i$ for finitely many $i$ with $|i|\leq k$. In the space
$A^{\mathbb{N}}$ every sequence $y$ is the image under $\sigma^{k+1}$ of a sequence $x\in U$. We choose $x_i$ for $i\leq k$ according to the
conditions and put $x_{k+1+i}=y_i$ for $i\in\mathbb{N}$. So $\sigma^{k+1}(U)=A^{\mathbb{N}}$. In the space $A^{\mathbb{Z}}$ let $n>2k$. The
conditions $x_i\in U_i$ and $x_{n+i}\in V_i$ concern different members of the sequence $x$, and so there is a point $x\in U$ with
$\sigma^n(x)\in V$.

(3) The identity of $X$ is not topologically transitive by {prf:ref}`ex-topologically-transitive-maps`(1), and so it is not topologically
mixing by {prf:ref}`prop-mixing-implies-transitivity`(1). If $f$ is topologically mixing, then so is $f^k$ by
{prf:ref}`thm-iterates-of-mixing-maps`(1), and if $\varphi$ is topologically mixing, then so is $\varphi_t$ by
{prf:ref}`thm-mixing-flows-and-time-maps`. The flow $\varphi_t(z)=e^{it}z$ is topologically transitive by
{prf:ref}`ex-topologically-transitive-maps`(3), and $\varphi_{2\pi}=\mathrm{id}$.

(4) The first claim is {prf:ref}`ex-topologically-transitive-maps`(2). A rotation is an isometric map for the metric of the circle
({prf:ref}`prop-rules-for-circle-rotations`(2)), and so it is not weakly mixing by {prf:ref}`prop-isometric-maps-are-not-weakly-mixing`.

(5) The set $S_D$ consists of the sequences in which none of the patterns with a support $\{0,n\}$ and the constant value $1$ occurs, where
$n\geq1$ and $n\notin D$. So it is a subshift by {prf:ref}`prop-forbidden-patterns-define-subshifts`. It is compact and metrizable by
{prf:ref}`prop-topology-of-subshifts`, because the discrete space $\{0,1\}$ is compact and Polish, and $\sigma$ is continuous by
{prf:ref}`prop-shift-maps`(2). For the nonempty open set $U_0=\{x\in S_D:x_0=1\}$ we have

$$
N_\sigma(U_0,U_0)=\{0\}\cup D .
$$

Indeed, if $x_0=1$ and $x_n=\sigma^n(x)_0=1$ with $n\geq1$, then $n\in D$, and if $n\in D$, then the sequence that has the value $1$ exactly
at $0$ and $n$ belongs to $S_D$. If $\sigma$ is topologically mixing, then only finitely many natural numbers are missing in this set. If
$\sigma$ is weakly mixing, then the set contains arbitrarily long intervals by {prf:ref}`thm-weakly-mixing-maps`(2), and then so does $D$.

For the converse let $U$ and $V$ be nonempty open subsets of $S_D$. There are points $x\in U$ and $y\in V$ and an integer $l\geq1$ such that
$U$ contains all points of $S_D$ that agree with $x$ at the places $0,\dots,l-1$ and $V$ contains all points of $S_D$ that agree with $y$ at
these places. Let $n$ be an integer such that the $2l-1$ integers $n-l+1,\dots,n+l-1$ belong to $D$. Then $n\geq l$. Let $z$ be the sequence
with $z_i=x_i$ and $z_{n+i}=y_i$ for $0\leq i<l$ and with the value $0$ at all other places. Let $i<j$ with $z_i=z_j=1$. If both places are
smaller than $l$ or both are at least $n$, then $j-i\in D$, because $x$ and $y$ belong to $S_D$. Otherwise $i<l$ and $n\leq j<n+l$, and so
$n-l+1\leq j-i\leq n+l-1$ and $j-i\in D$. Hence $z\in S_D$, and so $z\in U$ and $\sigma^n(z)\in V$. We have shown that $n\in N_\sigma(U,V)$
for every integer $n$ with $\{n-l+1,\dots,n+l-1\}\subseteq D$, and here $l$ can be replaced by any greater number. If only finitely many
positive integers do not belong to $D$, then all large $n$ have this property, and $\sigma$ is topologically mixing. If $D$ contains
arbitrarily long intervals and $U'$ and $V'$ are two further nonempty open sets, then we choose $l$ for both pairs, and there is a number
$n$ in $N_\sigma(U,V)\cap N_\sigma(U',V')$. So $\sigma$ is weakly mixing.

(6) The $2^k-1$ consecutive numbers $2^k+1,\dots,2^{k+1}-1$ belong to $D$ for every $k\geq1$, and infinitely many positive integers do not
belong to $D$. So the claim follows from (5).

(7) Let $U$ and $V$ be nonempty open subsets of $X$. There are nonempty open sets $U',V'\subseteq\mathbb{T}$ with $U=U'\cap X$ and
$V=V'\cap X$. The points of $A$ are dense in $\mathbb{T}$, and so there is a point $a\in A\cap V'$. By (1) with $q=2$ there is $m$ such that
for every $n\geq m$ there is $u\in U'$ with $2^nu=a$. The set $A$ consists of the elements of finite order of $\mathbb{T}$
({prf:ref}`prop-circle-torsion`(1)). Since $a$ has finite order, so does $u$, and hence $u\in A\cap U'\subseteq U$. By definition
$f^2(u')=2u'$ for $u'\in A$, and so $f^{2n}(u)=a\in V$. Therefore $f^2$ is topologically mixing. Now let $U=V$ be the set of the points of
$X$ in $\pi_1((\frac12,1))$. It is open and not empty, and it is contained in $A$. For $n\in\mathbb{N}$ and $u\in U$ we have
$f^{2n+1}(u)=b(2^nu)\in B$, and $B$ does not meet $U$. So $f^{2n+1}(U)\cap U=\emptyset$ for all $n\in\mathbb{N}$, and $f$ is not
topologically mixing.
:::

A continuous map that is mixing for a strictly positive probability measure is topologically mixing ({prf:ref}`prop-mixing-and-open-sets`).

% history

In 1936 Hedlund considered the geodesic flow of a surface of constant negative curvature. The article calls this flow asymptotically
transitive if for any two open sets $N$ and $N^*$ the images of $N$ meet $N^*$ at all sufficiently late times, and proves that it has this
property if the Fuchsian group that defines the surface is of the first kind (Definition 3.1 and Theorem 3.1, p. 539 of
{cite}`Hedlund1936`). This is topological mixing. Hedlund's survey of 1939 considers flows with an invariant measure on complete separable
metric spaces. It calls such a flow permanently regionally transitive if the condition holds for all times $t$ of sufficiently large
absolute value (p. 243 of {cite}`Hedlund1939`). A flow on the torus along suitable parallel lines serves there as an example of a flow that
is metrically transitive but does not have this property (p. 244 of {cite}`Hedlund1939`). In their book of 1955 Gottschalk and Hedlund call
an action of a topological group on a topological space mixing, or regionally mixing, if for any two nonempty open sets $U$ and $V$ the
images of $U$ meet $V$ for all times outside a compact set (9.02, p. 73 of {cite}`GottschalkHedlund1955`). The book remarks that the shift
on the sequences indexed by the integers with finitely many symbols is mixing (12.24(5), p. 105 of {cite}`GottschalkHedlund1955`).

Furstenberg defined weak mixing for continuous maps of compact metric spaces in 1967, by analogy with measure-preserving maps. The
topologically transitive maps are called ergodic there, and a map $f$ is weakly mixing if $f\times f$ is ergodic. The article proves that
then all products $f\times\dots\times f$ are ergodic, with the inclusion between sets of transition times that is used in the proof of
{prf:ref}`thm-weakly-mixing-maps`(1) (Part II, Section 3 and Proposition II.3, p. 26 of {cite}`Furstenberg1967`).

The maps in {prf:ref}`ex-topologically-mixing-maps`(5) are called spacing shifts. According to Kwietniak (Section 1, p. 1 of
{cite}`Kwietniak2013`) they were introduced by Lau and Zame, whose article {cite:p}`LauZame1972` we have not seen. The criterion for weak
mixing in this example is recalled in Kwietniak's article, with a reference to Lau and Zame among others (Section 3, p. 5 of
{cite}`Kwietniak2013`). The article also recalls that a continuous map of a compact metric space is weakly mixing if and only if the sets of
transition times between nonempty open sets contain arbitrarily long intervals (Theorem 1, pp. 4–5 of {cite}`Kwietniak2013`). The two halves
of this are {prf:ref}`thm-weakly-mixing-maps`(2) and {prf:ref}`prop-weak-mixing-from-long-intervals`. We cite Kwietniak's article in the
version on arXiv.

% formalisation-note

The formalisation links on this page point to Tau Ceti. The files are in the folder `TauCeti/Dynamics` and are by the Tau Ceti contributors,
except `TopologicalMixing.lean` (by Claude). This file contains the definition for maps, the transitivity of mixing maps, and the first
examples. The statements on factors and iterates of maps are in `TopologicalMixing/Iterate.lean`, the common times for transitions in
`TopologicalMixing/Transitions.lean`, and the statements on flows in `Flow/TopologicalMixing.lean`. For flows of a group, the existence of
the intervals $I_r$ and the sets $W_r$ in the proof of {prf:ref}`prop-mixing-semiflows-and-time-maps` is a statement of its own in
`Flow/Basic.lean`. The flow on the circle in {prf:ref}`ex-topologically-mixing-maps`(3) is treated in the folder
`TauCeti/Examples/Dynamics/Flow`. Topological weak mixing, products of mixing maps, semiflows, topologically exact maps, isometric maps, and
topological Markov shifts have no links.
