(sec-expansive-maps)=
# Expansive maps and actions

A homeomorphism of a metric space is expansive if there is a positive number such that any two different points are, at some time in the
past or in the future, further apart than this number. A map that need not be invertible is positively expansive if this happens at some
time $n\geq0$. More generally, an action of a monoid on a metric space is expansive if there is one bound for the distance such that any two
different points are moved further apart than this bound by some element of the monoid.

For example, the map $x\mapsto2x$ of the circle $\mathbb{R}/\mathbb{Z}$ doubles every distance that is at most $\frac14$. So the images of
two different points are at some time more than $\frac14$ apart, however close the points are at the beginning. Hence a point is determined
by the positions of its images at all times $n\geq0$, even if each position is known only up to an error of $\frac18$. A rotation of the
circle, by contrast, preserves all distances, and it is not expansive.

This page contains, as its main results, the theorem that for an expansive action by continuous maps on a compact space finitely many
elements of the monoid separate all pairs of points that are not close to each other ({prf:ref}`thm-finite-windows`); the metrizability of
every compact space with an expansive action of a countable monoid by continuous maps ({prf:ref}`thm-metrizability-and-expansive-actions`);
the theorem that a compact metric space with a continuous, injective, and positively expansive map is finite
({prf:ref}`thm-injective-positively-expansive-maps`); and the relation to symbolic dynamics. An expansive action of a group by continuous
maps on a compact space is a factor of a subshift over a finite alphabet ({prf:ref}`thm-expansive-actions-are-factors-of-subshifts`), and it
is conjugate to such a subshift if and only if the space is zero-dimensional ({prf:ref}`thm-zero-dimensional-expansive-actions`).

It also contains the definition of expansive actions and maps ({prf:ref}`def-expansive-action`) and of their expansive constants, with the
rules for these constants ({prf:ref}`prop-expansive-constants`); the behaviour under injective equivariant maps and on invariant subsets
({prf:ref}`prop-expansive-actions-and-maps`), on compact spaces under homeomorphisms and changes of the metric
({prf:ref}`cor-expansive-actions-on-compact-spaces`), under changes of the monoid ({prf:ref}`prop-expansive-larger-monoid` and
{prf:ref}`prop-expansive-submonoid`), for powers of a homeomorphism of a compact space ({prf:ref}`cor-powers-of-expansive-homeomorphisms`),
and for products ({prf:ref}`prop-products-of-expansive-actions`); isometries, which are expansive only if the points of the space are far
apart from each other ({prf:ref}`prop-expansive-isometries`), and homeomorphisms of compact intervals, which are never expansive
({prf:ref}`prop-expansive-homeomorphisms-of-intervals`); finite windows and periodic points of maps of compact metric spaces
({prf:ref}`cor-finite-windows-for-maps` and {prf:ref}`thm-periodic-points-of-expansive-maps`); subshifts
({prf:ref}`prop-subshifts-of-an-action-are-expansive` and {prf:ref}`cor-subshifts-are-expansive`); the uniformity of the metric of first
differences on the space of the one-sided sequences, and the expansiveness of the one-sided shifts
({prf:ref}`prop-uniformity-of-first-differences` and {prf:ref}`prop-one-sided-shifts-are-positively-expansive`); examples
({prf:ref}`ex-expansive-maps` and {prf:ref}`ex-factor-of-a-subshift-not-expansive`); and expansive flows of the real line
({prf:ref}`def-expansive-flow`), with their behaviour under equivariant maps ({prf:ref}`prop-expansive-flows-and-maps`), their rest points
({prf:ref}`prop-rest-points-of-expansive-flows`), the flow of the identity maps ({prf:ref}`cor-flow-of-the-identity-maps`), and examples on
the circle and on an annulus ({prf:ref}`ex-rotation-flow-is-expansive` and {prf:ref}`ex-flow-on-an-annulus`).

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$. A monoid $M$ is written multiplicatively, with the neutral element $1$. An action of $M$ on a
set $X$ is a map $M\times X\to X$, $(m,x)\mapsto mx$, with $1x=x$ and $m(nx)=(mn)x$. The maps $x\mapsto mx$ need not be continuous unless
this is said. For a map $T$ of a set into itself $T^0$ is the identity, $T^{n+1}=T\circ T^n$, and $T^{-n}=(T^{-1})^n$ if $T$ is bijective. A
uniform space ({prf:ref}`def-uniform-structure`) need not be a Hausdorff space, but compact spaces are Hausdorff spaces, as on the other
pages of this area. A compact space carries its unique compatible uniformity, whose entourages are the neighbourhoods of the diagonal
({prf:ref}`thm-compact-uniformity`). A metric space carries the uniformity of its metric ({prf:ref}`prop-metric-balls`(5)), subsets carry
the induced uniformity, and products carry the product uniformity ({prf:ref}`def-initial-uniformity`). The entourages of the discrete
uniformity on a set $A$ are all subsets of $A\times A$ that contain the diagonal ({prf:ref}`ex-uniformities`(1)). The circle
$\mathbb{R}/\mathbb{Z}$ carries the metric $d(x+\mathbb{Z},y+\mathbb{Z})=\min_{k\in\mathbb{Z}}|x-y+k|$. Full shifts, subshifts, and the
shift $\sigma$ are those of [](#sec-subshifts).

(sec-expansive-actions)=
## Expansive actions and maps

Two points can be told apart by an action if some element of the monoid moves them to points that are not close to each other. An action is
expansive if one measure of closeness serves for all pairs of points.

:::{prf:definition} Expansive action, expansive map, expansive constant
:label: def-expansive-action

Let a monoid $M$ act on a uniform space $X$. An entourage $U$ of $X$ is *expansive* for the action if for all $x,y\in X$ with $x\neq y$
there is $m\in M$ with $(mx,my)\notin U$. The action is *expansive* if it has an expansive entourage.

Let $T\colon X\to X$ be a map. It is *positively expansive* if the action $(n,x)\mapsto T^n(x)$ of the monoid $\mathbb{N}$ on $X$ is
expansive. If $T$ is bijective, then it is *expansive* if the action $(n,x)\mapsto T^n(x)$ of the group $\mathbb{Z}$ on $X$ is expansive.

Let $X$ be a metric space with the metric $d$, and let $\delta>0$. The number $\delta$ is an *expansive constant* of an action of $M$ on $X$
if for all $x,y\in X$ with $x\neq y$ there is $m\in M$ with $d(mx,my)>\delta$. The map $T$ is *positively expansive with the constant*
$\delta$ if $\delta$ is an expansive constant of the action of $\mathbb{N}$, and a bijective map $T$ is *expansive with the constant*
$\delta$ if $\delta$ is an expansive constant of the action of $\mathbb{Z}$.
:::

An entourage $U$ is thus expansive if and only if two points are equal as soon as their images under every element of $M$ are $U$-close.
Every entourage that is contained in an expansive entourage is expansive. If the maps $x\mapsto mx$ are continuous and the action is
expansive, then $X$ is a Hausdorff space. Indeed, let $x$ and $y$ be inseparable points. Continuous maps send inseparable points to
inseparable points, and inseparable points belong together to every entourage, so that $(mx,my)$ belongs to every entourage for every
$m\in M$, and $x=y$. By {prf:ref}`prop-uniform-separation` a uniform space in which different points are never inseparable is a Hausdorff
space.

Expansive homeomorphisms have also been called unstable homeomorphisms, and positively expansive maps are sometimes called expansive maps
for short.

On a metric space the entourages can be replaced by positive numbers.

:::{prf:proposition} Expansive constants
:label: prop-expansive-constants

Let $X$ be a metric space, and let $\delta>0$.

1. An action of a monoid on $X$ is expansive if and only if it has an expansive constant. In particular a map $T\colon X\to X$ is positively
   expansive if and only if it is positively expansive with some constant, and a bijective map $T\colon X\to X$ is expansive if and only if
   it is expansive with some constant.
1. Let $0<\delta'\leq\delta$. A map of $X$ into itself that is positively expansive with the constant $\delta$ is positively expansive with
   the constant $\delta'$, and a bijective map of $X$ onto itself that is expansive with the constant $\delta$ is expansive with the
   constant $\delta'$.
1. A bijective map $T\colon X\to X$ that is positively expansive with the constant $\delta$ is expansive with the constant $\delta$.
:::

:::{prf:proof}
(1) If $\delta$ is an expansive constant, then the entourage $\{(x,y):d(x,y)<\delta\}$ is expansive. Conversely, let $U$ be an expansive
entourage. By {prf:ref}`prop-metric-balls`(5) there is $\varepsilon>0$ such that $U$ contains all pairs $(x,y)$ with $d(x,y)<\varepsilon$.
If $x\neq y$, then there is $m$ with $(mx,my)\notin U$, and so $d(mx,my)\geq\varepsilon>\frac\varepsilon2$. Hence $\frac\varepsilon2$ is an
expansive constant.

(2) If two points have a distance greater than $\delta$, then their distance is greater than $\delta'$. (3) holds because
$\mathbb{N}\subseteq\mathbb{Z}$.
:::

For the same reason, if $\delta$ is an expansive constant of an action of an arbitrary monoid, then so is every number $\delta'$ with
$0<\delta'\leq\delta$.

Expansiveness passes from the target of an injective, equivariant, and uniformly continuous map to its source. This covers invariant subsets
and conjugacy.

:::{prf:proposition} Injective equivariant maps, invariant subsets, and conjugacy
:label: prop-expansive-actions-and-maps

Let a monoid $M$ act on uniform spaces $X$ and $Y$, and let $\varphi\colon X\to Y$ be a map with $\varphi(mx)=m\varphi(x)$ for all $m\in M$
and $x\in X$.

1. If $\varphi$ is injective and uniformly continuous, and if the action on $Y$ is expansive, then the action on $X$ is expansive.
1. If the action on $X$ is expansive, then so is its restriction to every invariant subset of $X$.
1. If $\varphi$ is a uniform isomorphism, then the action on $X$ is expansive if and only if the action on $Y$ is expansive.
:::

:::{prf:proof}
(1) Let $V$ be an expansive entourage of $Y$. The set $U=\{(x,y)\in X\times X:(\varphi(x),\varphi(y))\in V\}$ is an entourage of $X$,
because $\varphi$ is uniformly continuous. If $x\neq y$, then $\varphi(x)\neq\varphi(y)$. So there is $m\in M$ with
$(m\varphi(x),m\varphi(y))\notin V$, that is, with $(mx,my)\notin U$.

(2) This is (1) for the inclusion of the invariant subset. (3) Apply (1) to $\varphi$ and to $\varphi^{-1}$.
:::

:::{prf:corollary} Expansive actions on compact spaces
:label: cor-expansive-actions-on-compact-spaces

Let $M$ be a monoid.

1. Let $M$ act on a compact metrizable space $X$. If the action is expansive for the uniformity of one metric that induces the topology of
   $X$, then it is expansive for the uniformity of every such metric.
1. Let $M$ act on compact spaces $X$ and $Y$, and let $\varphi\colon X\to Y$ be a homeomorphism with $\varphi(mx)=m\varphi(x)$ for all
   $m\in M$ and $x\in X$. Then the action on $X$ is expansive if and only if the action on $Y$ is expansive.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-compact-uniformity` all these metrics have the same uniformity. (2) By {prf:ref}`thm-heine-cantor`(1) the map $\varphi$
is a uniform isomorphism, and the claim follows from {prf:ref}`prop-expansive-actions-and-maps`(3).
:::

So whether a map of a compact metrizable space is expansive, or positively expansive, depends only on the topology. The constants depend on
the metric. On a space that is not compact, the property itself depends on the metric, as the second of the following examples shows.

:::{prf:example} Expansive maps
:label: ex-expansive-maps

1. The map $T(x)=2x$ of the circle $\mathbb{R}/\mathbb{Z}$ is positively expansive with the constant $\frac14$.
1. The map $T(x)=2x$ of $\mathbb{R}$ is expansive for the metric $|x-y|$. The metric $|\arctan(x)-\arctan(y)|$ induces the same topology on
   $\mathbb{R}$, but $T$ is not expansive for it.
:::

:::{prf:proof}
(1) This is the second claim of {prf:ref}`prop-properties-of-the-doubling-map`(2).

(2) For $x\neq y$ the numbers $|T^n(x)-T^n(y)|=2^n|x-y|$ are not bounded. Since $\arctan$ is a homeomorphism of $\mathbb{R}$ onto an open
interval, the second metric induces the topology of $\mathbb{R}$. Let $\delta>0$. For $n\in\mathbb{Z}$ and $t=2^n$ we have

$$
0<\arctan(t(1+\delta))-\arctan(t)=\int_t^{t(1+\delta)}\frac{ds}{1+s^2}\leq\frac{t\delta}{1+t^2}\leq\frac\delta2<\delta.
$$

So the images of the different points $1$ and $1+\delta$ under $T^n$ have a distance less than $\delta$ for every $n\in\mathbb{Z}$, and
$\delta$ is not an expansive constant.
:::

The next two statements compare the actions of different monoids on the same space.

:::{prf:proposition} Larger monoids
:label: prop-expansive-larger-monoid

Let monoids $M$ and $N$ act on a uniform space $X$, and let $f\colon M\to N$ be a map with $f(m)x=mx$ for all $m\in M$ and $x\in X$. If the
action of $M$ is expansive, then so is the action of $N$. In particular an action of a monoid is expansive if its restriction to some
submonoid is expansive.
:::

:::{prf:proof}
Let $U$ be an expansive entourage for the action of $M$. If $x\neq y$, then there is $m\in M$ with $(f(m)x,f(m)y)=(mx,my)\notin U$. So $U$
is expansive for the action of $N$.
:::

:::{prf:proposition} Submonoids with finitely many translates
:label: prop-expansive-submonoid

Let a monoid $N$ act on a uniform space $X$ by uniformly continuous maps. Let $M\subseteq N$ be a submonoid for which there is a finite set
$K\subseteq N$ such that every element of $N$ has the form $km$ with $k\in K$ and $m\in M$. If the action of $N$ is expansive, then so is
its restriction to $M$.
:::

:::{prf:proof}
Let $U$ be an expansive entourage for the action of $N$. For $k\in K$ the set $\{(x,y):(kx,ky)\in U\}$ is an entourage, because
$x\mapsto kx$ is uniformly continuous. So the intersection $V$ of these finitely many sets is an entourage. Let $x\neq y$. There are
$k\in K$ and $m\in M$ with $(kmx,kmy)\notin U$, and hence $(mx,my)\notin V$. So $V$ is expansive for the action of $M$.
:::

For example, such a finite set $K$ exists for a subgroup of finite index in a group. For the multiples of a number $k\geq1$ in $\mathbb{N}$
or in $\mathbb{Z}$ one can take $K=\{0,1,\dots,k-1\}$.

:::{prf:corollary} Powers of expansive homeomorphisms
:label: cor-powers-of-expansive-homeomorphisms

Let $T$ be a homeomorphism of a compact metric space onto itself, and let $k$ be an integer with $k\neq0$. Then $T^k$ is expansive if and
only if $T$ is expansive.
:::

:::{prf:proof}
The action of $\mathbb{Z}$ that belongs to $T^k$ is $(n,x)\mapsto T^{kn}(x)$. So if $T^k$ is expansive, then $T$ is expansive by
{prf:ref}`prop-expansive-larger-monoid` with $f(n)=kn$. Conversely, let $T$ be expansive. All maps $T^n$ are uniformly continuous by
{prf:ref}`thm-heine-cantor`(1). By {prf:ref}`prop-expansive-submonoid` with $K=\{0,1,\dots,|k|-1\}$ the restriction of the action of
$\mathbb{Z}$ to the subgroup $k\mathbb{Z}$ is expansive. By {prf:ref}`prop-expansive-larger-monoid` with the map $k\mathbb{Z}\to\mathbb{Z}$,
$kn\mapsto n$, the action that belongs to $T^k$ is expansive.
:::

In the same way, for every $k\geq1$, a uniformly continuous map $T$ of a uniform space into itself is positively expansive if and only if
$T^k$ is positively expansive.

:::{prf:proposition} Products of expansive actions
:label: prop-products-of-expansive-actions

Let a monoid $M$ act on nonempty uniform spaces $X_i$ for $i\in I$, and let $M$ act on $X=\prod_{i\in I}X_i$ by
$m(x_i)_{i\in I}=(mx_i)_{i\in I}$. The action on $X$ is expansive if and only if the action on $X_i$ is expansive for every $i\in I$ and all
but finitely many of the spaces $X_i$ have exactly one point.
:::

:::{prf:proof}
Let the two conditions hold, and let $J$ be the finite set of all $i\in I$ for which $X_i$ has at least two points. For $i\in J$ let $U_i$
be an expansive entourage of $X_i$. The set $U$ of all pairs $(x,y)\in X\times X$ with $(x_i,y_i)\in U_i$ for every $i\in J$ is an entourage
of $X$, because $J$ is finite. If $x\neq y$, then $x_i\neq y_i$ for some $i$, and this $i$ belongs to $J$. So there is $m\in M$ with
$(mx_i,my_i)\notin U_i$, and $(mx,my)\notin U$. Hence $U$ is expansive.

Conversely, let $U$ be an expansive entourage of $X$. By {prf:ref}`def-initial-uniformity` there are a finite set $F\subseteq I$ and
entourages $V_i$ of $X_i$ for $i\in F$ such that $U$ contains all pairs $(x,y)$ with $(x_i,y_i)\in V_i$ for every $i\in F$. Let $j\in I$,
and let $a$ and $b$ be different points of $X_j$. Since the spaces $X_i$ are not empty, there are $x,y\in X$ with $x_j=a$, $y_j=b$, and
$x_i=y_i$ for all $i\neq j$. There is $m\in M$ with $(mx,my)\notin U$, and so $(mx_i,my_i)\notin V_i$ for some $i\in F$. This is impossible
for $i\neq j$, because then $mx_i=my_i$. So $i=j$. Hence $j\in F$, and $(ma,mb)\notin V_j$. This shows that $X_j$ has only one point if
$j\notin F$, and that $V_j$ is an expansive entourage of $X_j$ if $j\in F$. An action on a space with one point is expansive.
:::

In particular finite products of expansive actions are expansive. An infinite product is not expansive if every factor has at least two
points.

A map that preserves distances does not move points further apart. So it is expansive only if they are far apart from the beginning.

:::{prf:proposition} Isometries
:label: prop-expansive-isometries

Let $X$ be a metric space, and let $T\colon X\to X$ be an isometry.

1. Let $\delta>0$. Then $T$ is expansive with the constant $\delta$ if and only if $d(x,y)>\delta$ for all $x,y\in X$ with $x\neq y$.
1. If $X$ has a point that is not isolated, then $T$ is not expansive.
1. For every $a\in\mathbb{R}/\mathbb{Z}$ the rotation $x\mapsto x+a$ of the circle $\mathbb{R}/\mathbb{Z}$ is not expansive.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-isometric-maps`(2) all maps $T^n$ with $n\in\mathbb{Z}$ are isometric, and so $d(T^n(x),T^n(y))=d(x,y)$.

(2) Let $x$ be a point that is not isolated, and let $\delta>0$. The open ball with the centre $x$ and the radius $\delta$ contains a point
$y\neq x$. So $T$ is not expansive with the constant $\delta$ by (1), and $T$ is not expansive by {prf:ref}`prop-expansive-constants`(1).

(3) The rotation is an isometry of the circle, and no point is isolated, because $d(x,x+\frac1n+\mathbb{Z})=\frac1n$ for $n\geq2$. So the
claim follows from (2).
:::

In particular a compact metric space with an expansive isometry is finite, because by (1) it is discrete, and discrete compact spaces are
finite ({prf:ref}`prop-compact-sets`(6)). For homeomorphisms that are not isometric the space itself can be an obstacle. A compact interval
admits no expansive homeomorphism at all.

:::{prf:proposition} Homeomorphisms of compact intervals
:label: prop-expansive-homeomorphisms-of-intervals

Let $a<b$ be real numbers. No homeomorphism of the interval $[a,b]$ onto itself is expansive.
:::

:::{prf:proof}
Let $T$ be a homeomorphism of $[a,b]$, and suppose that it is expansive. It is strictly monotone
({prf:ref}`thm-injective-continuous-order`). By {prf:ref}`cor-powers-of-expansive-homeomorphisms` the increasing homeomorphism $T^2$ is
expansive as well, and so we assume that $T$ is increasing. The identity is not expansive by {prf:ref}`prop-expansive-isometries`(2). Hence
there is $x$ with $T(x)\neq x$. If $T(x)<x$, then $x<T^{-1}(x)$, and we replace $T$ by $T^{-1}$, which is expansive too. So we assume
$x<T(x)$. Let $\delta>0$ be a number such that $T$ is expansive with the constant $\delta$ ({prf:ref}`prop-expansive-constants`(1)).

Let $x_n=T^n(x)$ for $n\in\mathbb{Z}$. Since $T^n$ is increasing, $x_n<x_{n+1}$. The sequence is bounded, so it converges for $n\to\infty$
and for $n\to-\infty$. Hence there is $N\in\mathbb{N}$ with $x_{n+1}-x_n<\delta$ for $|n|>N$. The finitely many maps $T^n$ with $|n|\leq N$
are continuous at $x$. So there is $y$ with $x<y<T(x)$ and $|T^n(y)-T^n(x)|<\delta$ for $|n|\leq N$. For $|n|>N$ we have
$x_n<T^n(y)<x_{n+1}$ and therefore $|T^n(y)-T^n(x)|<\delta$. So this inequality holds for all $n\in\mathbb{Z}$, although $x\neq y$, which
contradicts the choice of $\delta$.
:::

The circle does not admit an expansive homeomorphism either; this is not proved here. The whole line $\mathbb{R}$ with its usual metric does
admit one, for example the map $x\mapsto2x$ ({prf:ref}`ex-expansive-maps`(2)).

(sec-expansive-compact-spaces)=
## Compact spaces

Let an expansive action by continuous maps on a compact space be given. If two points are not close to each other, then one of finitely many
elements of the monoid separates them, and these elements do not depend on the two points. They form a finite window through which the
action is observed. Most of the other results of this section rest on this fact.

:::{prf:theorem} Finite windows for expansive actions
:label: thm-finite-windows

Let a monoid $M$ act by continuous maps on a compact space $X$.

1. If the action is expansive, then it has a closed expansive entourage $V$. For every closed expansive entourage $V$ and every entourage
   $W$ of $X$ there is a finite set $F\subseteq M$ such that $(x,y)\in W$ for all $x,y\in X$ with $(mx,my)\in V$ for every $m\in F$.
1. The action is expansive if and only if there is an entourage $V$ of $X$ with the following property: for every entourage $W$ of $X$ there
   is a finite set $F\subseteq M$ such that $(x,y)\in W$ for all $x,y\in X$ with $(mx,my)\in V$ for every $m\in F$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-uniform-topology`(3) every expansive entourage contains a closed entourage, and this one is expansive too. Let $V$ be
a closed expansive entourage. For $m\in M$ the set

$$
O_m=\{(x,y)\in X\times X:(mx,my)\notin V\}
$$

is open, because $(x,y)\mapsto(mx,my)$ is continuous ({prf:ref}`prop-product-continuity`(2)). If $(x,y)$ belongs to none of these sets, then
$x=y$, because $V$ is expansive. The interior $W^\circ$ of $W$ in $X\times X$ contains the diagonal by {prf:ref}`prop-uniform-topology`(3).
So $W^\circ$ and the sets $O_m$ cover the space $X\times X$, which is compact by {prf:ref}`thm-tychonoff`. Hence there is a finite set
$F\subseteq M$ such that $W^\circ$ and the sets $O_m$ with $m\in F$ cover $X\times X$. If $(mx,my)\in V$ for every $m\in F$, then $(x,y)$
belongs to none of the sets $O_m$ with $m\in F$, and so it belongs to $W$.

(2) If the action is expansive, then a closed expansive entourage has the property by (1). Conversely, let $V$ have the property, and let
$(mx,my)\in V$ for all $m\in M$. Then $(x,y)\in W$ for every entourage $W$. Since $X$ is a Hausdorff space, $x=y$ by
{prf:ref}`prop-uniform-separation`(2). So $V$ is expansive.
:::

:::{prf:corollary} Finite windows for expansive maps
:label: cor-finite-windows-for-maps

Let $X$ be a compact metric space, let $\delta>0$, and let $\varepsilon>0$.

1. Let $T$ be a homeomorphism of $X$ onto itself that is expansive with the constant $\delta$. There is $N\in\mathbb{N}$ such that
   $d(x,y)<\varepsilon$ for all $x,y\in X$ with $d(T^n(x),T^n(y))\leq\delta$ for $-N\leq n\leq N$.
1. Let $T\colon X\to X$ be a continuous map that is positively expansive with the constant $\delta$. There is $N\in\mathbb{N}$ such that
   $d(x,y)<\varepsilon$ for all $x,y\in X$ with $d(T^n(x),T^n(y))\leq\delta$ for $0\leq n\leq N$.
:::

:::{prf:proof}
The set $V=\{(x,y):d(x,y)\leq\delta\}$ is a closed entourage, and it is expansive for the action of $\mathbb{Z}$ in (1) and of $\mathbb{N}$
in (2). Let $F$ be the finite set that belongs to $V$ and to $W=\{(x,y):d(x,y)<\varepsilon\}$ by {prf:ref}`thm-finite-windows`(1). Choose
$N$ with $|n|\leq N$ for all $n\in F$.
:::

A countable monoid has only countably many finite subsets. So for an expansive action of such a monoid the finite windows give a countable
fundamental system of entourages.

:::{prf:theorem} Metrizability
:label: thm-metrizability-and-expansive-actions

Let $X$ be a compact space. If a countable monoid has an expansive action on $X$ by continuous maps, then $X$ is metrizable.
:::

:::{prf:proof}
Let $M$ be the monoid, and let $V$ be a closed expansive entourage ({prf:ref}`thm-finite-windows`(1)). For a finite set $F\subseteq M$ let
$V_F$ be the set of all pairs $(x,y)$ with $(mx,my)\in V$ for every $m\in F$. The maps $x\mapsto mx$ are uniformly continuous by
{prf:ref}`thm-heine-cantor`(1). So $V_F$ is a finite intersection of entourages, and hence an entourage. By {prf:ref}`thm-finite-windows`(1)
every entourage of $X$ contains some $V_F$. Since $M$ has only countably many finite subsets, the uniformity of $X$ has a countable
fundamental system of entourages. The topology of $X$ is a Hausdorff topology, and so it is metrizable by
{prf:ref}`thm-metrizable-uniformity`(2).
:::

An expansive homeomorphism of a compact metric space can have infinitely many periodic points, but it has only finitely many of each period.
The same holds for positively expansive continuous maps.

:::{prf:theorem} Periodic points of expansive maps
:label: thm-periodic-points-of-expansive-maps

Let $X$ be a compact metric space, and let $T\colon X\to X$ be a continuous map that is positively expansive, or a homeomorphism that is
expansive. For every $n\geq1$ the map $T$ has only finitely many periodic points of period $n$. So it has only countably many periodic
points.
:::

:::{prf:proof}
Let $\delta$ be a constant with which $T$ is expansive or positively expansive ({prf:ref}`prop-expansive-constants`(1)), and let $n\geq1$.
The maps $T^k$ with $0\leq k<n$ are uniformly continuous by {prf:ref}`thm-heine-cantor`(1). So there is $\eta>0$ with
$d(T^k(x),T^k(y))\leq\delta$ for $0\leq k<n$ and for all $x,y\in X$ with $d(x,y)<\eta$. Let $x$ and $y$ be two different periodic points of
period $n$. Every point $T^k(x)$ with $k\in\mathbb{N}$ is equal to $T^r(x)$, where $r$ is the remainder of $k$ modulo $n$
({prf:ref}`prop-periodic-points`(2)). If $T$ is bijective, then this holds for $k\in\mathbb{Z}$ as well, because $x=T^{jn}(x)$ for all
$j\in\mathbb{Z}$. The same holds for $y$. Hence there is $r$ with $0\leq r<n$ and $d(T^r(x),T^r(y))>\delta$. So $d(x,y)\geq\eta$. By
{prf:ref}`prop-uniformly-discrete` the set of the periodic points of period $n$ is closed in $X$ and discrete. As a closed subset of a
compact space it is compact, and so it is finite ({prf:ref}`prop-compact-sets`(2) and (6)).
:::

In particular the zeta function of {prf:ref}`def-dynamical-zeta-function` is defined for such a map. The number of its periodic points of
period $n$ grows with $n$ at most as fast as the topological entropy allows ({prf:ref}`prop-periodic-points-and-entropy`), and this entropy
is finite ({prf:ref}`thm-entropy-of-expansive-maps`).

A homeomorphism of an infinite compact metric space can be expansive, but it is never positively expansive: for every $\delta>0$ there are
two different points whose images are at no time $n\geq0$ further apart than $\delta$. The idea of the proof is that closeness at a block of
successive times forces closeness at the time before this block.

:::{prf:theorem} Injective positively expansive maps
:label: thm-injective-positively-expansive-maps

Let $X$ be a compact metric space. If there is a continuous and injective map $T\colon X\to X$ that is positively expansive, then $X$ is
finite.
:::

:::{prf:proof}
Let $\delta$ be a constant with which $T$ is positively expansive ({prf:ref}`prop-expansive-constants`(1)). As $T$ is injective, it is a
homeomorphism of $X$ onto the compact set $T(X)$ by {prf:ref}`thm-compact-to-hausdorff`(2). The inverse of this homeomorphism is uniformly
continuous by {prf:ref}`thm-heine-cantor`(1). So there is $\eta>0$ with $d(x,y)\leq\delta$ for all $x,y\in X$ with $d(T(x),T(y))<\eta$. By
{prf:ref}`cor-finite-windows-for-maps`(2) there is $N\geq1$ such that $d(u,v)<\eta$ for all $u,v\in X$ with $d(T^n(u),T^n(v))\leq\delta$ for
$0\leq n<N$. With $u=T(x)$ and $v=T(y)$ we get the following: if $d(T^n(x),T^n(y))\leq\delta$ for $1\leq n\leq N$, then $d(x,y)\leq\delta$.
Applying this to the points $T^{k-1}(x)$ and $T^{k-1}(y)$, then to $T^{k-2}(x)$ and $T^{k-2}(y)$, and so on, we get for all $k\in\mathbb{N}$
and $x,y\in X$

$$
\begin{aligned}
&d(T^n(x),T^n(y))\leq\delta\ \text{ for }k\leq n<k+N\\
\text{implies}\quad&d(T^n(x),T^n(y))\leq\delta\ \text{ for }0\leq n<k+N.
\end{aligned}
$$

The maps $T^n$ with $0\leq n<N$ are uniformly continuous, and $X$ is covered by finitely many balls of any given radius. So $X$ is the union
of finitely many sets $A_1,\dots,A_r$ such that $d(T^n(x),T^n(y))\leq\delta$ for $0\leq n<N$ whenever $x$ and $y$ belong to the same set
$A_i$. Suppose that $X$ has $r+1$ different points $x_0,\dots,x_r$. For every $k\in\mathbb{N}$ there are $i<j$ such that $T^k(x_i)$ and
$T^k(x_j)$ belong to the same one of the sets $A_1,\dots,A_r$. Some pair $(i,j)$ occurs for infinitely many $k$. For these $k$ we have
$d(T^n(x_i),T^n(x_j))\leq\delta$ for $k\leq n<k+N$, and hence for $0\leq n<k+N$. As $k$ can be arbitrarily large, this holds for all
$n\in\mathbb{N}$, and so $x_i=x_j$, a contradiction. Hence $X$ has at most $r$ points.
:::

By {prf:ref}`thm-metrizability-and-expansive-actions` the assumption that $X$ is a metric space can be replaced by the assumption that $X$
is a compact space. The doubling map of {prf:ref}`ex-expansive-maps`(1) shows that a map that is not injective can be positively expansive
on an infinite compact space. Compactness cannot be omitted. The map $x\mapsto2x$ of $\mathbb{R}$ is injective, and it is positively
expansive for the metric $|x-y|$, because for $x\neq y$ the numbers $2^n|x-y|$ with $n\in\mathbb{N}$ are not bounded.

(sec-expansive-subshifts)=
## Subshifts and symbolic descriptions

Two different sequences of letters differ at some position, and some shift moves this position to the position $0$. So shifts are expansive.
Conversely, let a group act expansively, and let the space be covered by finitely many small sets. If one records for each element of the
group in which of these sets the image of a point lies, then the resulting family of letters determines the point.

:::{prf:proposition} Subshifts of an action on a set are expansive
:label: prop-subshifts-of-an-action-are-expansive

Let $\Gamma$ be a group that acts on a set $I$ with only finitely many orbits, and let $A$ be a set with the discrete uniformity. Then the
action of $\Gamma$ on every subshift $S\subseteq A^I$ for the action of $\Gamma$ on $I$ ({prf:ref}`def-subshift-of-an-action`) is expansive.
:::

:::{prf:proof}
Let $F\subseteq I$ be a finite set that contains an element of every orbit. Since $F$ is finite, the set $U$ of all pairs
$(x,y)\in S\times S$ with $x(i)=y(i)$ for every $i\in F$ is an entourage of $S$. Let $x\neq y$, and choose $i\in I$ with $x(i)\neq y(i)$ and
$\gamma\in\Gamma$ with $\gamma i\in F$. Then $(\gamma\cdot x)(\gamma i)=x(i)\neq y(i)=(\gamma\cdot y)(\gamma i)$, and so
$(\gamma\cdot x,\gamma\cdot y)\notin U$.
:::

The hypothesis on the orbits is necessary for the set $A^I$ of all configurations if $A$ has at least two elements. Indeed, every entourage
of $A^I$ contains all pairs of configurations that are equal on some finite set $F\subseteq I$. If the orbit of $i$ does not meet $F$, and
if $x$ and $y$ differ only at $i$, then $\gamma\cdot x$ and $\gamma\cdot y$ are equal on $F$ for every $\gamma\in\Gamma$.

:::{prf:corollary} Subshifts are expansive
:label: cor-subshifts-are-expansive

Let $\Gamma$ be a group, and let $A$ be a set with the discrete uniformity. The action of $\Gamma$ on every subshift $S\subseteq A^\Gamma$
that is given by $(\gamma\cdot x)(h)=x(\gamma^{-1}h)$ is expansive.
:::

:::{prf:proof}
By {prf:ref}`prop-subshifts-of-actions` this is {prf:ref}`prop-subshifts-of-an-action-are-expansive` for the action of $\Gamma$ on itself by
left multiplication, which has only one orbit.
:::

In particular the shift $\sigma$ of $A^{\mathbb{Z}}$ and its restriction to every two-sided subshift are expansive, because
$\sigma^n(x)=(-n)\cdot x$. For an uncountable group $\Gamma$ the compact space $\{0,1\}^\Gamma$ is not metrizable
({prf:ref}`ex-metrizable-spaces`), but the action of $\Gamma$ is expansive. So countability cannot be omitted in
{prf:ref}`thm-metrizability-and-expansive-actions`.

For one-sided sequences we use the metric of first differences ({prf:ref}`def-first-difference-metric`). In it two different sequences have
the distance $2^{-k}$, where $k$ is the first position at which they differ.

:::{prf:proposition} Uniformity of the metric of first differences
:label: prop-uniformity-of-first-differences

Let $A$ be a set with the discrete uniformity. The uniformity of the metric of first differences on $A^{\mathbb{N}}$ is the product
uniformity.
:::

:::{prf:proof}
Let $d$ be the metric, and let $E_n$ be the set of all pairs $(x,y)$ of sequences with $x_i=y_i$ for every $i<n$. By
{prf:ref}`prop-first-difference-metric`(2) it is the set of all pairs with $d(x,y)\leq2^{-n}$. It contains all pairs with $d(x,y)<2^{-n}$,
and it is contained in the set of all pairs with $d(x,y)<\varepsilon$ if $2^{-n}<\varepsilon$. So by {prf:ref}`prop-metric-balls`(5) the
sets $E_n$ with $n\in\mathbb{N}$ form a fundamental system of entourages of the uniformity of $d$. The diagonal of $A\times A$ is an
entourage of $A$, and so $E_n$ is an entourage of the product uniformity by {prf:ref}`def-initial-uniformity`. By the same definition every
entourage of the product uniformity contains, for some finite set $F\subseteq\mathbb{N}$, all pairs $(x,y)$ with $x_i=y_i$ for every
$i\in F$. So it contains $E_n$ if $n$ is greater than all elements of $F$. Hence the two uniformities have a common fundamental system of
entourages, and they are equal.
:::

:::{prf:proposition} One-sided shifts are positively expansive
:label: prop-one-sided-shifts-are-positively-expansive

Let $A$ be a set with the discrete uniformity, and let $S\subseteq A^{\mathbb{N}}$ be a set with $\sigma(S)\subseteq S$. The shift
$\sigma\colon S\to S$ is positively expansive, and for the metric of first differences it is positively expansive with the constant
$\frac12$.
:::

:::{prf:proof}
Let $x,y\in S$ be different sequences, and let $k$ be the first position at which they differ. Then $\sigma^k(x)$ and $\sigma^k(y)$ differ
at the position $0$, and so $d(\sigma^k(x),\sigma^k(y))=1>\frac12$ for the metric $d$ of first differences. This is the second claim. By
{prf:ref}`prop-expansive-constants`(1) the map $\sigma\colon S\to S$ is positively expansive for the uniformity of $d$, which by
{prf:ref}`prop-uniformity-of-first-differences` is the uniformity that is induced by the product uniformity. This is the first claim.
:::

The proof shows that, for this metric, $\sigma$ is positively expansive with every positive constant $\delta<1$.

By {prf:ref}`cor-subshifts-are-expansive` and {prf:ref}`prop-one-sided-shifts-are-positively-expansive` the topological Markov shifts of
{prf:ref}`def-topological-markov-shift` are expansive if they are two-sided, and positively expansive if they are one-sided.

Conversely, every expansive action of a group by continuous maps on a compact space is a factor of a subshift over a finite alphabet, and
positively expansive maps are factors of one-sided subshifts in the same way.

:::{prf:theorem} Expansive actions are factors of subshifts
:label: thm-expansive-actions-are-factors-of-subshifts

Let $X$ be a compact space.

1. Let a group $\Gamma$ act on $X$ by continuous maps, and let the action be expansive. There are a finite set $A$, a subshift
   $S\subseteq A^\Gamma$, and a continuous surjective map $\pi\colon S\to X$ with $\pi(\gamma\cdot s)=\gamma\pi(s)$ for all
   $\gamma\in\Gamma$ and $s\in S$, where $(\gamma\cdot s)(h)=s(\gamma^{-1}h)$.
1. Let $T\colon X\to X$ be a continuous map that is positively expansive. There are a finite set $A$, a subshift
   $S\subseteq A^{\mathbb{N}}$, and a continuous surjective map $\pi\colon S\to X$ with $\pi\circ\sigma=T\circ\pi$.
:::

:::{prf:proof}
In both cases there is a closed expansive entourage $U$ ({prf:ref}`thm-finite-windows`(1)). Let $V$ be a symmetric entourage with
$V\circ V\subseteq U$ ({prf:ref}`prop-entourage-bases`(2)). For $x\in X$ the set $V(x)=\{y:(x,y)\in V\}$ is a neighbourhood of $x$, and
$V(x)\times V(x)\subseteq V\circ V\subseteq U$. Since $U$ is closed in $X\times X$, the closure $C$ of $V(x)$ satisfies
$C\times C\subseteq U$ ({prf:ref}`prop-product-closure`). As $X$ is compact, there are a finite set $A$ and closed sets $C_a$ for $a\in A$
that cover $X$ and satisfy $C_a\times C_a\subseteq U$.

(1) Let $G$ be the set of all pairs $(s,x)\in A^\Gamma\times X$ with $\gamma^{-1}x\in C_{s(\gamma)}$ for every $\gamma\in\Gamma$. For fixed
$\gamma$ this condition defines the union of the finitely many sets $\{s:s(\gamma)=a\}\times\{x:\gamma^{-1}x\in C_a\}$ with $a\in A$. These
sets are closed by {prf:ref}`thm-continuity-criteria` and {prf:ref}`prop-product-closure`, because the projection $s\mapsto s(\gamma)$ and
the map $x\mapsto\gamma^{-1}x$ are continuous. So $G$ is closed. For every $s\in A^\Gamma$ there is at most one $x$ with $(s,x)\in G$.
Indeed, if also $(s,y)\in G$, then $(\gamma^{-1}x,\gamma^{-1}y)\in C_{s(\gamma)}\times C_{s(\gamma)}\subseteq U$ for all $\gamma\in\Gamma$,
and $x=y$, because $U$ is expansive. Let $S$ be the image of $G$ under the projection to $A^\Gamma$. It is closed by
{prf:ref}`thm-closed-projection`, and $G$ is the graph of a map $\pi\colon S\to X$, which is continuous by {prf:ref}`prop-closed-graph`(1).
It is surjective, because for every $x\in X$ and $\gamma\in\Gamma$ we can choose $s(\gamma)\in A$ with $\gamma^{-1}x\in C_{s(\gamma)}$.

Let $(s,x)\in G$ and $\delta\in\Gamma$. For every $\gamma\in\Gamma$ we have

$$
\gamma^{-1}(\delta x)=(\delta^{-1}\gamma)^{-1}x\in C_{s(\delta^{-1}\gamma)}=C_{(\delta\cdot s)(\gamma)}.
$$

So $(\delta\cdot s,\delta x)\in G$. This shows that $S$ is invariant under $\Gamma$ and that $\pi(\delta\cdot s)=\delta\pi(s)$. By
{prf:ref}`prop-subshifts-of-actions` the closed set $S$ is a subshift.

(2) The proof is the same, with the set $G$ of all pairs $(s,x)\in A^{\mathbb{N}}\times X$ with $T^n(x)\in C_{s_n}$ for every
$n\in\mathbb{N}$. If $(s,x)\in G$, then $T^n(T(x))=T^{n+1}(x)\in C_{s_{n+1}}$ for every $n$, and so $(\sigma(s),T(x))\in G$. Hence
$\sigma(S)\subseteq S$ and $\pi(\sigma(s))=T(\pi(s))$, and $S$ is a subshift by {prf:ref}`prop-invariant-sets-of-configurations`(2).
:::

The map $\pi$ need not be injective. A point that lies in several of the sets $C_a$ can have several sequences. This does not happen if $X$
can be divided into finitely many disjoint closed sets that are small enough.

:::{prf:theorem} Expansive actions on zero-dimensional spaces
:label: thm-zero-dimensional-expansive-actions

Let $X$ be a compact space.

1. Let a group $\Gamma$ act on $X$ by continuous maps. The space $X$ is zero-dimensional and the action is expansive if and only if there
   are a finite set $A$, a subshift $S\subseteq A^\Gamma$, and a homeomorphism $\varphi\colon X\to S$ with
   $\varphi(\gamma x)=\gamma\cdot\varphi(x)$ for all $\gamma\in\Gamma$ and $x\in X$, where $(\gamma\cdot s)(h)=s(\gamma^{-1}h)$.
1. Let $T\colon X\to X$ be a continuous map. The space $X$ is zero-dimensional and $T$ is positively expansive if and only if there are a
   finite set $A$, a subshift $S\subseteq A^{\mathbb{N}}$, and a homeomorphism $\varphi\colon X\to S$ with
   $\varphi\circ T=\sigma\circ\varphi$.
:::

:::{prf:proof}
(1) Let $X$ be zero-dimensional, let $U$ be an expansive entourage, and let $V$ be a symmetric entourage with $V\circ V\subseteq U$
({prf:ref}`prop-entourage-bases`(2)). For $x\in X$ the interior $O$ of the neighbourhood $\{y:(x,y)\in V\}$ of $x$ satisfies
$O\times O\subseteq V\circ V\subseteq U$. By {prf:ref}`thm-clopen-partitions`(3) there is a partition of $X$ into finitely many open and
closed sets $C_a$ with $a\in A$ such that $C_a\times C_a\subseteq U$ for every $a\in A$. For $x\in X$ and $\gamma\in\Gamma$ let
$\varphi(x)(\gamma)$ be the element $a$ of $A$ with $\gamma^{-1}x\in C_a$. This defines a map $\varphi\colon X\to A^\Gamma$. It is
continuous by {prf:ref}`prop-product-continuity`(1), since the sets $\{x:\gamma^{-1}x\in C_a\}$ are open. If $\varphi(x)=\varphi(y)$, then
$(\gamma^{-1}x,\gamma^{-1}y)\in U$ for all $\gamma\in\Gamma$, and so $x=y$. By {prf:ref}`thm-compact-to-hausdorff`(2) the set $S=\varphi(X)$
is closed, and $\varphi$ is a homeomorphism of $X$ onto $S$. For $\delta\in\Gamma$ we have
$\gamma^{-1}(\delta x)=(\delta^{-1}\gamma)^{-1}x$, and so
$\varphi(\delta x)(\gamma)=\varphi(x)(\delta^{-1}\gamma)=(\delta\cdot\varphi(x))(\gamma)$. In particular $S$ is invariant under $\Gamma$,
and it is a subshift by {prf:ref}`prop-subshifts-of-actions`.

Conversely, let $\varphi\colon X\to S$ be as stated. The space $S$ is zero-dimensional by {prf:ref}`prop-zero-dimensional-spaces`(2) and
(3), and it is compact by {prf:ref}`prop-topology-of-subshifts`(1). Its uniformity as a compact space is the one that is induced by the
product uniformity, because the latter is compatible with the topology ({prf:ref}`prop-initial-uniformity`(2) and
{prf:ref}`thm-compact-uniformity`(1)). So the action on $S$ is expansive by {prf:ref}`cor-subshifts-are-expansive`, and the action on $X$ is
expansive by {prf:ref}`cor-expansive-actions-on-compact-spaces`(2).

(2) The proof is the same, with $\varphi(x)_n=a$ if $T^n(x)\in C_a$, so that $\varphi(T(x))_n=\varphi(x)_{n+1}$, with
{prf:ref}`prop-invariant-sets-of-configurations`(2) in place of {prf:ref}`prop-subshifts-of-actions`, and with
{prf:ref}`prop-one-sided-shifts-are-positively-expansive` in place of {prf:ref}`cor-subshifts-are-expansive`.
:::

So the subshifts over finite alphabets are, up to conjugacy, the expansive actions of groups by continuous maps on compact zero-dimensional
spaces.

By {prf:ref}`thm-expansive-actions-are-factors-of-subshifts` the expansive actions on compact spaces are factors of subshifts, but not every
factor of a subshift is expansive. The factor can even be the identity map of an infinite space.

:::{prf:example} A factor of a subshift that is not expansive
:label: ex-factor-of-a-subshift-not-expansive

For $k\geq1$ let $S_k\subseteq\{0,1\}^{\mathbb{Z}}$ be the set of the $k$ sequences $x$ for which there is $r\in\mathbb{Z}$ such that
$x_n=1$ if and only if $k$ divides $n-r$. Let $S_\infty$ be the set of all $x\in\{0,1\}^{\mathbb{Z}}$ with at most one term equal to $1$.
Then $S=S_\infty\cup\bigcup_{k\geq1}S_k$ is a subshift, and the shift $\sigma\colon S\to S$ is expansive. Let
$Z=\{0\}\cup\{\frac1k:k\geq1\}\subseteq\mathbb{R}$. The map $\pi\colon S\to Z$ with $\pi(x)=\frac1k$ for $x\in S_k$ and $\pi(x)=0$ for
$x\in S_\infty$ is continuous and surjective, and $\pi\circ\sigma=\mathrm{id}_Z\circ\pi$. The map $\mathrm{id}_Z$ is not expansive.
:::

:::{prf:proof}
Clearly $\sigma(S_k)=S_k$ and $\sigma(S_\infty)=S_\infty$. Let $x$ be in the closure of $S$. If $x$ has at most one term equal to $1$, then
$x\in S$. Otherwise there are $i<j$ with $x_i=x_j=1$ and with $x_n=0$ for $i<n<j$. Let $k=j-i$. For every $m\in\mathbb{N}$ there is $s\in S$
that is equal to $x$ at all positions between $i-m$ and $j+m$, because the sequences with this property form a neighbourhood of $x$
({prf:ref}`prop-product-topology`(3)). As $1$ occurs in $s$ at $i$ and at $j$ and not between them, $s$ is the element of $S_k$ with
$s_i=1$. This element does not depend on $m$, and so $x=s\in S$. Hence $S$ is closed, and it is a subshift by
{prf:ref}`prop-invariant-sets-of-configurations`(3). The shift is expansive by {prf:ref}`cor-subshifts-are-expansive`.

For $k\geq1$ the set $S_k$ is open in $S$, because it consists of all $x\in S$ in which the word $10^{k-1}1$ occurs, where $0^{k-1}$ is the
word of $k-1$ zeros. So $\pi$ is continuous at the points of $S_k$. Let $x\in S_\infty$ and $K\geq1$. There are $K$ successive positions at
which $x$ has the term $0$. A sequence in $S_k$ with $k\leq K$ has the term $1$ at one of these positions. So every $y\in S$ that is equal
to $x$ at these $K$ positions satisfies $\pi(y)<\frac1K$. This shows that $\pi$ is continuous at $x$. The equation $\pi(\sigma(x))=\pi(x)$
is clear. The point $0$ of $Z$ is not isolated, and so $\mathrm{id}_Z$ is not expansive by {prf:ref}`prop-expansive-isometries`(2).
:::

(sec-expansive-flows)=
## Expansive flows

For a flow $\varphi$ of the real line on a compact metric space the condition of {prf:ref}`def-expansive-action` is too strong. Let
$\delta>0$. By {prf:ref}`prop-uniform-convergence-of-time-maps` there is $\eta>0$ with $d(\varphi_r(z),z)<\delta$ for all points $z$ and for
$|r|<\eta$. So the points $x$ and $y=\varphi_r(x)$ satisfy $d(\varphi_t(x),\varphi_t(y))<\delta$ for all $t\in\mathbb{R}$. If $\delta$ were
an expansive constant of the action of $\mathbb{R}$, then $\varphi_r(x)=x$ would hold for all $x$ and for $|r|<\eta$, and all points would
be rest points. One therefore allows a small shift of the time in the conclusion. In the hypothesis, on the other hand, the time of one of
the two points may run at a varying speed.

:::{prf:definition} Expansive flow
:label: def-expansive-flow

Let $\varphi$ be a flow of $\mathbb{R}$ on a metric space $X$. It is *expansive* if for every $\varepsilon>0$ there is $\delta>0$ with the
following property: if $x,y\in X$ are points and $s\colon\mathbb{R}\to\mathbb{R}$ is a continuous function with $s(0)=0$ such that
$d(\varphi_t(x),\varphi_{s(t)}(y))<\delta$ for all $t\in\mathbb{R}$, then $y=\varphi_u(x)$ for some $u\in\mathbb{R}$ with $|u|<\varepsilon$.
:::

If $c\neq0$ is a real number, then the flow $t\mapsto\varphi_{ct}$ is expansive if and only if $\varphi$ is, because $s$ can be replaced by
the function $t\mapsto cs(t/c)$ and $u$ by $u/c$.

:::{prf:proposition} Expansive flows and equivariant maps
:label: prop-expansive-flows-and-maps

Let $\varphi$ and $\psi$ be flows of $\mathbb{R}$ on metric spaces $X$ and $Y$.

1. Let $\pi\colon Y\to X$ be an injective and uniformly continuous map that is equivariant from $\psi$ to $\varphi$. If $\varphi$ is
   expansive, then $\psi$ is expansive. In particular the restriction of an expansive flow to an invariant subset is expansive.
1. Let $k\colon X\to Y$ be a conjugacy from $\varphi$ to $\psi$ such that $k^{-1}$ is uniformly continuous. If $\varphi$ is expansive, then
   $\psi$ is expansive.
1. Let $X$ be compact, and let $\varphi$ and $\psi$ be conjugate. Then $\varphi$ is expansive if and only if $\psi$ is expansive.
:::

:::{prf:proof}
(1) Let $\varepsilon>0$, and let $\delta$ belong to $\varepsilon$ by {prf:ref}`def-expansive-flow` for $\varphi$. There is $\eta>0$ such
that $d(\pi(y),\pi(y'))<\delta$ for all $y,y'\in Y$ with $d(y,y')<\eta$. Let $y,y'\in Y$, and let $s$ be a continuous function with $s(0)=0$
and $d(\psi_t(y),\psi_{s(t)}(y'))<\eta$ for all $t\in\mathbb{R}$. Since $\pi(\psi_t(y))=\varphi_t(\pi(y))$, we get
$d(\varphi_t(\pi(y)),\varphi_{s(t)}(\pi(y')))<\delta$ for all $t$. So there is $u$ with $|u|<\varepsilon$ and
$\pi(y')=\varphi_u(\pi(y))=\pi(\psi_u(y))$. As $\pi$ is injective, $y'=\psi_u(y)$. The last statement is the case of the inclusion of an
invariant subset.

(2) The map $k^{-1}$ is a conjugacy from $\psi$ to $\varphi$ ({prf:ref}`prop-semiconjugacies-of-flows`(3)), and so (1) applies to
$\pi=k^{-1}$. (3) Let $k$ be a conjugacy from $\varphi$ to $\psi$. The space $Y=k(X)$ is compact ({prf:ref}`prop-compact-sets`(3)), and $k$
and $k^{-1}$ are uniformly continuous by {prf:ref}`thm-heine-cantor`(1). So (2) applies to $k$ and to $k^{-1}$.
:::

With the identity map as the conjugacy, (3) shows that the expansiveness of a flow on a compact metrizable space does not depend on the
choice of the metric.

:::{prf:proposition} Rest points of expansive flows
:label: prop-rest-points-of-expansive-flows

Let $\varphi$ be an expansive flow of $\mathbb{R}$ on a metric space $X$.

1. Every rest point of $\varphi$ is an isolated point of $X$.
1. If $X$ is compact, then $\varphi$ has only finitely many rest points.
:::

:::{prf:proof}
(1) Let $\delta$ belong to $\varepsilon=1$ by {prf:ref}`def-expansive-flow`. Let $x$ be a rest point, and let $y\in X$ with $d(x,y)<\delta$.
For the function $s=0$ we have $d(\varphi_t(x),\varphi_{s(t)}(y))=d(x,y)<\delta$ for all $t\in\mathbb{R}$. So there is $u$ with
$y=\varphi_u(x)=x$. Hence the open ball with the centre $x$ and the radius $\delta$ contains only $x$.

(2) The set of the rest points is the intersection of the sets $\{x:\varphi_t(x)=x\}$ with $t\in\mathbb{R}$. They are closed by
{prf:ref}`prop-coincidence-set`, because the maps $\varphi_t$ are continuous ({prf:ref}`prop-time-maps`(1)). So it is compact, and it is
discrete by (1). By {prf:ref}`prop-compact-sets`(6) it is finite.
:::

:::{prf:corollary} The flow of the identity maps
:label: cor-flow-of-the-identity-maps

If a metric space has a point that is not isolated, then the flow of its identity maps is not expansive.
:::

:::{prf:proof}
All points are rest points of this flow. If it were expansive, then all points would be isolated by
{prf:ref}`prop-rest-points-of-expansive-flows`(1).
:::

In the following example all points lie on one orbit, and two points that are close to each other differ by a short time.

:::{prf:example} The rotation flow of the circle is expansive
:label: ex-rotation-flow-is-expansive

The flow $\varphi_t(x)=x+t+\mathbb{Z}$ of $\mathbb{R}$ on the circle $\mathbb{R}/\mathbb{Z}$ is expansive.
:::

:::{prf:proof}
Let $\varepsilon>0$ and $\delta=\varepsilon$. Let $x$, $y$, and $s$ be as in {prf:ref}`def-expansive-flow`. For $t=0$ we get
$d(x,y)<\varepsilon$. By the definition of the metric there is $u\in\mathbb{R}$ with $|u|=d(x,y)<\varepsilon$ and
$y=x+u+\mathbb{Z}=\varphi_u(x)$.
:::

A flow without rest points need not be expansive. If different orbits run next to each other at an arbitrarily small distance, then the flow
is not expansive.

:::{prf:example} A flow on an annulus that is not expansive
:label: ex-flow-on-an-annulus

Let $Z$ be a metric space with a point that is not isolated, for example $Z=[1,2]$. Let $Z\times(\mathbb{R}/\mathbb{Z})$ carry the metric
$\max(d(z,z'),d(x,x'))$. On this space the flow $\varphi_t(z,x)=(z,x+t+\mathbb{Z})$ of $\mathbb{R}$ has no rest points, but it is not
expansive.
:::

:::{prf:proof}
We have $\varphi_t(z,x)\neq(z,x)$ if $t$ is not an integer. So there are no rest points. Let $z\in Z$ be a point that is not isolated, let
$\delta>0$, and choose $z'\neq z$ with $d(z,z')<\delta$. For $s(t)=t$ and every $x\in\mathbb{R}/\mathbb{Z}$ the points $\varphi_t(z,x)$ and
$\varphi_t(z',x)$ have the distance $d(z,z')<\delta$ for all $t\in\mathbb{R}$, but $(z',x)$ is not in the orbit of $(z,x)$.
:::

For $Z=[1,2]$ this space is homeomorphic to an annulus in the plane, and all points move on concentric circles with the same angular speed.

% history

Expansive homeomorphisms were studied by Utz in 1950, under the name unstable homeomorphisms {cite:p}`Utz1950`. Gottschalk and Hedlund use
the word expansive in their book of 1955, for homeomorphisms of a compact metric space onto itself (10.31, p. 86 of
{cite}`GottschalkHedlund1955`). The book contains the statement on powers in both directions and the finiteness of the set of points with a
given period (10.32 and 10.34, pp. 86–87 of {cite}`GottschalkHedlund1955`), and it refers to Utz for both (10.45, p. 89 of
{cite}`GottschalkHedlund1955`). It also states that the shift of the two-sided sequences over a finite set with more than one element is
expansive (12.24(6), p. 105 of {cite}`GottschalkHedlund1955`). For an expansive homeomorphism of a compact metric space without isolated
points the book proves that there are two different points for which the distance of the $n$th images tends to $0$ as $n\to\infty$, and two
such points for $n\to-\infty$ (10.36, p. 87 of {cite}`GottschalkHedlund1955`). It attributes this theorem to Schwartzman's dissertation of
1952, which we have not seen, and a weaker form of it to Utz (10.45, p. 89 of {cite}`GottschalkHedlund1955`).

Bryant carried the definition over to compact uniform spaces in 1960 and proved that such a space is metrizable if it has an expansive
homeomorphism (p. 1163, and the corollary to Theorem 1, p. 1164 of {cite}`Bryant1960`). For semigroups with an identity element that carry a
topology, Eisenberg defined in 1966 expansive actions on uniform spaces, and with them positively expansive maps. The paper proves that a
compact uniform space with an expansive action of a separable semigroup is metrizable (Theorem 1, p. 314 of {cite}`Eisenberg1966`); a
countable monoid with the discrete topology is separable. It also states that the shift action of every discrete semigroup with an identity
element is expansive, over every discrete alphabet, it shows by an example that some countability assumption is needed for the
metrizability, and it states for continuous actions which products are expansive, as in {prf:ref}`prop-products-of-expansive-actions` (p.
315 of {cite}`Eisenberg1966`). Ceccherini-Silberstein and Coornaert treat expansive actions of groups on uniform spaces, among them the
subshifts over an arbitrary group and an arbitrary alphabet. For actions of groups by continuous maps on compact spaces their paper contains
{prf:ref}`thm-finite-windows`(1), from which it deduces the metrizability if the group is countable (Section 3 of
{cite}`CeccheriniSilbersteinCoornaert2021`). The proofs on this page are of the same kind.

Several papers show that certain spaces do not admit an expansive homeomorphism. Jakobsen and Utz report that Gottschalk had asked whether
the closed $n$-cell can have one, and that Bryant's thesis of 1954, which we have not seen, shows in essence that an arc has none; they
prove the same for the circle and for the closed disc (pp. 1319–1320 of {cite}`JakobsenUtz1960`). Kato proved in 1996 that no chainable
continuum admits an expansive homeomorphism (Theorem 2.6, p. 125 of {cite}`Kato1996`). An arc is a chainable continuum. A proof for the
circle is also in Walters's book (Theorem 5.27, p. 145 of {cite}`Walters1982`).

For homeomorphisms of compact metric spaces, {prf:ref}`thm-injective-positively-expansive-maps` was first proved in Schwartzman's
dissertation, as Coven and Keane report (p. 304 of {cite}`CovenKeane2006`). The book of Gottschalk and Hedlund states that for every
homeomorphism of a compact metric space without isolated points, and for every $\varepsilon>0$, there are two different points whose images
at all times $n\geq1$ have a distance less than $\varepsilon$ (10.30, pp. 85–86 of {cite}`GottschalkHedlund1955`). If $T$ is the
homeomorphism and $x$ and $y$ are these points, then $T(x)$ and $T(y)$ are different as well, and their images at all times $n\geq0$ have a
distance less than $\varepsilon$. So $T$ is not positively expansive. According to Coven and Keane the proof in the first edition of the
book has a mistake, which was corrected in the second one. Adler, Konheim, and McAndrew proved in 1965 that for a continuous map $T$ of an
infinite compact metric space into itself and an open cover of the space there is $\delta>0$ with the following property: for every $n\geq1$
some set of the form $T^{-1}(U_1)\cap\dots\cap T^{-n}(U_n)$, where $U_1,\dots,U_n$ are sets of the cover, has a diameter of at least
$\delta$ (Theorem, pp. 316–317 of {cite}`AdlerKonheimMcAndrew1965`). Two papers deduce from this theorem that an infinite compact metric
space has no positively expansive homeomorphism: a note of Conze of 1968, which calls such maps strongly expansive (Corollary, p. A150 of
{cite}`Conze1968`), and a paper of Keynes and Robertson of 1969, which was received in October 1967 (pp. 58–59 of
{cite}`KeynesRobertson1969`). Keynes and Robertson remark that this also gives a simple proof of the statement in the book of Gottschalk and
Hedlund, that this statement holds for all infinite compact metric spaces, and that the result on homeomorphisms extends to infinite compact
Hausdorff spaces. Coven and Keane state the theorem for continuous injective maps, which need not be surjective, and give a short proof,
whose basic idea they trace back to Boyle, Geller, and Propp in the late 1980s (pp. 304–305 of {cite}`CovenKeane2006`). The proof on this
page has the same two steps: closeness at finitely many positive times implies closeness at the time before them, and a finite cover then
bounds the number of points. The proof of Adler, Konheim, and McAndrew has these two steps as well, with open covers in place of distances.

According to Bowen and Walters, symbolic dynamics was brought into the subject by papers of Reddy and of Keynes and Robertson (p. 180 of
{cite}`BowenWalters1972`). Reddy proved in 1968 that a homeomorphism $T$ of a compact metric space is expansive if and only if there is a
finite open cover of the space such that for every sequence $(U_n)_{n\in\mathbb{Z}}$ of sets of the cover there is at most one point $x$ for
which $T^n(x)$ belongs to the closure of $U_n$ for all $n$ (Theorem, pp. 91–92 of {cite}`Reddy1968`). The sequences for which there is such
a point form a subshift, and $T$ is a quotient of it. If the space is zero-dimensional, then $T$ is expansive if and only if it is conjugate
to a subshift (Corollary, p. 92 of {cite}`Reddy1968`). Conze defined generators in the note of 1968, on the model of the generating
partitions of ergodic theory. There a generator for a homeomorphism $T$ of a compact metric space is an open cover such that two points $x$
and $y$ are equal if for every $n$ there are sets $U_{-n},\dots,U_n$ of the cover with $T^k(x),T^k(y)\in U_k$ for $-n\leq k\leq n$. The note
states without proof that a homeomorphism is expansive if and only if it has a generator, and that a continuous map is positively expansive
if and only if it has a generator in the corresponding sense, with $0\leq k\leq n$ (Definition 2 and Proposition, pp. A149–A150 of
{cite}`Conze1968`). Keynes and Robertson gave the name generators in 1969 to the covers of Reddy's theorem (Definition 2.4, p. 52 of
{cite}`KeynesRobertson1969`), and proved that a homeomorphism of a compact Hausdorff space has a generator if and only if it is expansive
(Theorem 3.2, p. 55 of {cite}`KeynesRobertson1969`). They also treated the actions of an arbitrary discrete group on compact Hausdorff
spaces: every expansive action is a quotient of a subshift over the group, and it is isomorphic to a subshift if the space is
zero-dimensional (Theorem 4.3, p. 57 of {cite}`KeynesRobertson1969`). They credit the second statement to unpublished work of Gottschalk (p.
57 of {cite}`KeynesRobertson1969`), and they note that both statements hold for positively expansive continuous maps, with one-sided
sequences (p. 58 of {cite}`KeynesRobertson1969`). Walters's book proves for compact metric spaces that the expansive homeomorphisms are
those that have a generator, which it credits to Reddy and to Keynes and Robertson (Definition 5.10, p. 137, and Theorem 5.22, p. 139 of
{cite}`Walters1982`), and that they are quotients of subshifts (Theorem 5.24, pp. 142–143 of {cite}`Walters1982`). The book also remarks
that finite products of expansive homeomorphisms are expansive and that infinite ones are not, and it gives examples of expansive
homeomorphisms with factors that are not expansive (pp. 140–142 of {cite}`Walters1982`). For countable groups Meyerovitch calls it well
known that every expansive action on a totally disconnected compact metrizable space is isomorphic to a subshift (Section 2 of
{cite}`Meyerovitch2019`).

Bowen and Walters introduced expansive flows in 1972, for compact metric spaces (Definition 1, p. 181 of {cite}`BowenWalters1972`). They
explain why the condition for homeomorphisms cannot be taken over, prove that the rest points of an expansive flow are isolated (Lemma 1, p.
181 of {cite}`BowenWalters1972`), and show that the property is preserved by homeomorphisms that map orbits onto orbits (Corollary 4, p. 184
of {cite}`BowenWalters1972`). They also prove that the suspension of a homeomorphism of a compact metric space, under a positive continuous
function, is expansive if and only if the homeomorphism is, and that every expansive flow without rest points on a compact metric space is a
quotient of a suspension of a subshift (Theorem 6, p. 187, and Theorem 10, p. 191 of {cite}`BowenWalters1972`).

% formalisation-note

The formalisation links on this page point to Tau Ceti, in the directory `TauCeti/Dynamics` (by the Tau Ceti contributors), and to Mathlib
for the metric on sequences. Mathlib does not define expansive maps. Expansive actions on uniform spaces, expansive permutations and
positively expansive maps with a given constant, and the results on isometries are in `Expansive.lean` (by Claude). There the constants are
defined for pseudometric spaces and for arbitrary real numbers, and the expansiveness of a bijective map is expressed by the action of the
cyclic group that the map generates. The finite windows are in `Expansive/FiniteWindow.lean`, the expansiveness of subshifts and of the
one-sided shift is in `SymbolicDynamics/Expansive.lean` (by Claude), and expansive flows are in `Expansive/Flow.lean`, where rest points
occur only in the flow of the identity maps. Two general facts are in the directory `TauCeti/Topology`. The one behind
{prf:ref}`prop-expansive-constants`(1), on families of maps that separate the points of a set, is in `MetricSpace/Pseudo/Basic.lean`, and
the one behind {prf:ref}`thm-finite-windows`(1), on families of continuous maps of a compact space, is in `UniformSpace/Compact.lean`. The
metric of first differences and its uniformity ({prf:ref}`prop-uniformity-of-first-differences`) are in
`Mathlib/Topology/MetricSpace/PiNat.lean` (by Sébastien Gouëzel). Powers, products, submonoids with finitely many translates, compact spaces
with two metrics or with a homeomorphism ({prf:ref}`cor-expansive-actions-on-compact-spaces`), homeomorphisms of intervals, the
metrizability theorem, periodic points, injective positively expansive maps, and the two theorems on factors and conjugates of subshifts are
not in these files.
