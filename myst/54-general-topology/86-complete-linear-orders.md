(sec-complete-linear-orders)=
# Compactness and connectedness in linearly ordered spaces

Compactness and connectedness of a linearly ordered space are properties of the order. The space is compact if and only if every
subset has a supremum ({prf:ref}`thm-compact-linear-order`). It is connected if and only if it is densely ordered and every nonempty set
that is bounded above has a supremum ({prf:ref}`thm-connected-linear-order`). So the theorems of analysis on continuous functions on an
interval hold for all such orders. These are the intermediate value theorem ({prf:ref}`thm-intermediate-value-order`), the
theorem on maxima and minima ({prf:ref}`prop-extreme-values-order`), and the theorem that injective continuous functions are
strictly monotone ({prf:ref}`thm-injective-continuous-order`). Every linearly ordered space is a subspace of a compact connected linearly
ordered space ({prf:ref}`thm-order-completion`).

The notation for rays and intervals is the notation of {prf:ref}`def-order-topology`. Connected sets of real numbers are described in
{prf:ref}`thm-connected-subsets-line`, and the maxima and minima of continuous real-valued functions are the subject of
{prf:ref}`thm-extreme-values`.

:::{prf:definition} Complete linear order, linear continuum
:label: def-complete-linear-order

Let $X$ be a linearly ordered set.

1. $X$ is *complete* if every subset of $X$ has a supremum in $X$.
1. $X$ is *Dedekind complete* if every nonempty subset of $X$ that has an upper bound has a supremum in $X$.
1. $X$ is a *linear continuum* if it has at least two points, is densely ordered, and is Dedekind complete.

:::

The supremum of the empty set is the least element of $X$. So a complete linearly ordered set is not empty. The infimum of a set $A$ is the
supremum of the set of the lower bounds of $A$. So in a complete linearly ordered set every subset has an infimum, and in a Dedekind complete one every
nonempty set that has a lower bound has an infimum. A linearly ordered set is complete if and only if it is Dedekind complete and has a least
and a greatest element.

:::{prf:theorem} Compact linearly ordered spaces
:label: thm-compact-linear-order

Let $X$ be a linearly ordered space.

1. If $X$ is not empty, it is compact if and only if it is complete.
1. The intervals $[a,b]$ with $a,b\in X$ are all compact if and only if $X$ is Dedekind complete.
1. Every nonempty compact subset of $X$ is closed and has a least and a greatest element. If $X$ is Dedekind complete, a nonempty subset of $X$ is
   compact if and only if it is closed and has an upper and a lower bound.

:::

:::{prf:proof}
(1) Let $X$ be complete, and let $\mathcal{U}$ be an ultrafilter on $X$. Let $s$ be the supremum of the set $P$ of the points $a\in X$ with
$[a,\to)\in\mathcal{U}$. If $c<s$, there is $a\in P$ with $a>c$, and so $(c,\to)\supseteq[a,\to)$ belongs to $\mathcal{U}$. If $d>s$, then
$[d,\to)\notin\mathcal{U}$, and so its complement $(\leftarrow,d)$ belongs to $\mathcal{U}$. So $\mathcal{U}$ converges to $s$
({prf:ref}`prop-order-topology-base`(3)), and $X$ is compact ({prf:ref}`thm-compact-criteria`).

Conversely, suppose that $X$ is not empty and that a set $A\subseteq X$ has no supremum. The rays $(\leftarrow,a)$ with $a\in A$ and the rays
$(b,\to)$, where $b$ is an upper bound of $A$, cover $X$. Indeed, a point that is not an upper bound of $A$ belongs to a ray of the first kind. An
upper bound of $A$ is not the least upper bound, and so it belongs to a ray of the second kind. Suppose that finitely many of these rays cover
$X$, say for the points $a_1,\dots,a_m$ and $b_1,\dots,b_n$. If $m\ge1$, the greatest of the points $a_i$ does not belong to any of them. If $m=0$
and $A$ is not empty, the points of $A$ do not belong to any of them. If $m=0$ and $A$ is empty, then $n\ge1$, and the least of the points $b_j$
does not belong to any of them. So $X$ is not compact.

(2) If $a\le b$, then $[a,b]$ is convex, so the subspace $[a,b]$ carries its order topology ({prf:ref}`prop-order-topology-subspace`(2)). By
(1) it is compact if and only if every subset of $[a,b]$ has a supremum in $[a,b]$. If $X$ is Dedekind complete, this is so: the supremum of a nonempty
set $S\subseteq[a,b]$ in $X$ belongs to $[a,b]$, and the supremum of the empty set in $[a,b]$ is $a$. Conversely, suppose that all these intervals are
compact, let $A\subseteq X$ be a nonempty set with an upper bound $b$, and let $a\in A$. Then $A\cap[a,b]$ has a supremum in $[a,b]$, and
this is the supremum of $A$ in $X$.

(3) Let $K\subseteq X$ be compact and not empty. It is closed because $X$ is a Hausdorff space ({prf:ref}`thm-compact-sets-hausdorff`). If $K$ had no
greatest element, the rays $(\leftarrow,a)$ with $a\in K$ would cover $K$, but finitely many of them do not contain the greatest of their
endpoints. So $K$ has a greatest element, and in the same way a least element. If $X$ is Dedekind complete, a closed set with a lower bound $a$ and
an upper bound $b$ is a closed subset of the compact set $[a,b]$, so it is compact ({prf:ref}`prop-compact-sets`).
:::

:::{prf:theorem} Connected linearly ordered spaces
:label: thm-connected-linear-order

Let $X$ be a linearly ordered space.

1. Every preconnected subset of $X$ is convex.
1. If $X$ has at least two points, it is connected if and only if it is a linear continuum.
1. If $X$ is a linear continuum, the preconnected subsets of $X$ are the convex sets. These are the sets $\emptyset$, $X$, the rays
   $(a,\to)$, $[a,\to)$, $(\leftarrow,b)$, and $(\leftarrow,b]$, and the intervals $(a,b)$, $[a,b)$, $(a,b]$, and $[a,b]$ with
   $a,b\in X$. The space $X$ is locally connected and locally compact.

:::

:::{prf:proof}
(1) Let $A\subseteq X$ be preconnected and let $a<x<b$ with $a,b\in A$. If $x\notin A$, then $A$ is the union of the disjoint nonempty sets
$A\cap(\leftarrow,x)$ and $A\cap(x,\to)$, which are open in $A$.

(2) Let $X$ be connected with at least two points. If $a<b$ and $(a,b)$ is empty, then $(\leftarrow,b)$ and $(a,\to)$ are disjoint nonempty open sets with
union $X$. This is not possible, so $X$ is densely ordered. Let $A\subseteq X$ be a nonempty set with an upper bound, and suppose that $A$ has no supremum. Let $U$ be
the set of the upper bounds of $A$. If $x\in U$, there is an upper bound $y<x$, and $x\in(y,\to)\subseteq U$. If $x\notin U$, there is $a\in A$ with $x<a$, and
$x\in(\leftarrow,a)\subseteq X\setminus U$. So $U$ is clopen. It is not empty, and it is not $X$, because $A$ is not empty and has no greatest element. This is not possible.
So $X$ is Dedekind complete. The converse is a case of (3).

(3) Let $C\subseteq X$ be convex, and suppose that $C$ is the union of two disjoint nonempty sets $P$ and $Q$ that are open in $C$. We may assume that there are
$a\in P$ and $b\in Q$ with $a<b$. Then $[a,b]\subseteq C$. Let $s$ be the supremum of the set $S$ of the points $x\in[a,b]$ with $[a,x]\subseteq P$. We have
$a\in S$ and $s\in[a,b]$. If $t<s$ and $t\geq a$, then $t<x$ for some $x\in S$, and so $t\in P$. So $[a,s)\subseteq P$. Suppose that $s\in P$. Then $s<b$,
and there is $c\in(s,b]$ with $[s,c)\subseteq P$, because $P$ is open in $C$. Since $X$ is densely ordered, there is $d\in(s,c)$, and $[a,d]\subseteq P$. This
contradicts the choice of $s$. Suppose that $s\in Q$. Then $a<s$, and there is $c\in[a,s)$ with $(c,s]\subseteq Q$. Since $X$ is densely ordered, $(c,s)$ is not
empty. It is contained in $P$ and in $Q$, which is not possible. So $C$ is preconnected. With (1) this is the first claim.

Let $C$ be convex and not empty. If $C$ has an upper bound, let $b=\sup C$. For $x\in C$ and $x\le y<b$ there is $z\in C$ with $y<z$, and so $y\in C$. So
$C\cap[x,\to)$ is $[x,b)$ or $[x,b]$. If $C$ has no upper bound, $C\cap[x,\to)=[x,\to)$. The same holds for lower bounds. So $C$ is one of the sets of the list.

The base of {prf:ref}`prop-order-topology-base`(1) consists of convex sets, so $X$ is locally connected
({prf:ref}`prop-locally-connected-criteria`). Every point has a neighbourhood of the form $[a,b]$ ({prf:ref}`prop-order-topology-base`(2)). It
is compact by {prf:ref}`thm-compact-linear-order`(2). So $X$ is locally compact ({prf:ref}`prop-locally-compact-r1`).
:::

:::{prf:theorem} Intermediate value theorem
:label: thm-intermediate-value-order

Let $X$ be a connected topological space, $Y$ a topological space with a closed linear order, for example a linearly ordered space, and let $f,g\colon X\to Y$
be continuous maps.

1. If $a,b\in X$ satisfy $f(a)\le g(a)$ and $g(b)\le f(b)$, there is $x\in X$ with $f(x)=g(x)$.
1. If $a,b\in X$ and $y\in Y$ satisfy $f(a)\le y\le f(b)$, there is $x\in X$ with $f(x)=y$.

:::

:::{prf:proof}
(1) The sets $\{x:f(x)<g(x)\}$ and $\{x:g(x)<f(x)\}$ are open ({prf:ref}`prop-comparison-continuous-maps`(2)) and disjoint. If
$f(x)\ne g(x)$ for all $x\in X$, they cover $X$, the first one contains $a$, and the second one contains $b$. This is not possible, because $X$ is
connected.

(2) This is (1) for the constant map $g$ with value $y$.
:::

:::{prf:corollary} Fixed points of continuous maps of intervals
:label: cor-fixed-points-intervals

Let $X$ be a linear continuum with the order topology, $a\le b$ in $X$, and let $f\colon[a,b]\to X$ be a continuous map.

1. If $a\le f(a)$ and $f(b)\le b$, there is $x\in[a,b]$ with $f(x)=x$. In particular every continuous map $[a,b]\to[a,b]$ has a fixed point.
1. If $[a,b]\subseteq f([a,b])$, there is $x\in[a,b]$ with $f(x)=x$.

:::

:::{prf:proof}
The space $[a,b]$ is connected ({prf:ref}`thm-connected-linear-order`(3)). For (1) we apply {prf:ref}`thm-intermediate-value-order`(1) to the
inclusion $[a,b]\to X$ and $f$. For (2) there are $c,d\in[a,b]$ with $f(c)=a\le c$ and $f(d)=b\ge d$, and we apply the theorem to $f$ and the inclusion.
:::

:::{prf:proposition} Maxima and minima
:label: prop-extreme-values-order

Let $Y$ be a topological space with a closed linear order.

1. Let $X$ be a nonempty compact space and $f\colon X\to Y$ a continuous map. Then there are $c,d\in X$ with $f(c)\le f(x)\le f(d)$ for all $x\in X$.
1. Let $X$ be a topological space and $f\colon X\to Y$ a continuous map. If there are a compact set $K\subseteq X$ and a point $x_0\in X$ such that
   $f(x)\ge f(x_0)$ for all $x\in X\setminus K$, then there is $c\in X$ with $f(c)\le f(x)$ for all $x\in X$.
1. Let $X$ be a linear continuum with the order topology, $a<b$ in $X$, and let $f\colon[a,b]\to Y$ be a continuous map. Then $f([a,b])=[m,M]$, where $m$ is the least and $M$ is the greatest
   value of $f$.
1. If in (3) moreover $f(a)=f(b)$, then there is $c\in(a,b)$ with $f(c)=m$ or $f(c)=M$.

:::

:::{prf:proof}
(1) The topology of $Y$ is finer than the order topology ({prf:ref}`prop-closed-order-constructions`(3)). So $f$ is continuous for the order topology of $Y$, and
$f(X)$ is a compact subset of $Y$ with the order topology. It has a least and a greatest element by {prf:ref}`thm-compact-linear-order`(3).

(2) If $K$ is empty, take $c=x_0$. Otherwise let $c'\in K$ be a point at which the restriction of $f$ to $K$ has its least value, and let $c$ be one of the
points $c'$ and $x_0$ at which the value of $f$ is least.

(3) The space $[a,b]$ is compact and connected ({prf:ref}`thm-compact-linear-order`(2) and {prf:ref}`thm-connected-linear-order`(3)). So $m$ and
$M$ exist by (1), and every $y\in[m,M]$ is a value of $f$ by {prf:ref}`thm-intermediate-value-order`(2).

(4) If $f$ is constant, every point $c\in(a,b)$ has the property, and $(a,b)$ is not empty. Otherwise one of the values $m$ and $M$ is different from
$f(a)=f(b)$. It is the value of $f$ at a point of $(a,b)$.
:::

:::{prf:theorem} Injective continuous maps are strictly monotone
:label: thm-injective-continuous-order

Let $X$ be a connected linearly ordered space, let $Y$ be a topological space with a closed linear order, and let $f\colon X\to Y$ be an injective continuous
map. Then $f$ is strictly increasing or strictly decreasing. If $Y$ is a linearly ordered space, then $f$ is an embedding, and $f(X)$ is a convex subset of
$Y$.
:::

:::{prf:proof}
Let $x<y<z$ in $X$. We claim that $f(y)$ lies between $f(x)$ and $f(z)$. Suppose not. Passing to the opposite orders of $X$ and of $Y$ if necessary, we may
assume that $f(x)<f(z)<f(y)$. The interval $[x,y]$ is connected ({prf:ref}`thm-connected-linear-order`), so there is $w\in[x,y]$ with $f(w)=f(z)$
({prf:ref}`thm-intermediate-value-order`). Since $w\le y<z$, this contradicts the injectivity of $f$.

So for $x<y<z$ the map $f$ preserves the order of all three pairs $(x,y)$, $(y,z)$, and $(x,z)$, or it reverses the order of all of them. Let
$p<q$ and $x<y$ in $X$, let $u$ be the least of the points $p$ and $x$, and let $v$ be the greatest of the points $q$ and $y$. The map preserves the
order of the pair $(p,q)$ if and only if it preserves the order of $(u,q)$, if and only if it preserves the order of $(u,v)$. The same holds for $(x,y)$ in place of
$(p,q)$. So $f$ is strictly increasing or strictly decreasing.

Let $Y$ be a linearly ordered space. The set $f(X)$ is connected ({prf:ref}`thm-connected-image`), so it is convex by
{prf:ref}`thm-connected-linear-order`(1). By {prf:ref}`prop-order-topology-subspace`(4), applied to $Y$ or to $Y$ with the opposite order, $f$ is an
embedding.
:::

:::{prf:theorem} Completions of linearly ordered spaces
:label: thm-order-completion

Let $X$ be a nonempty linearly ordered space.

1. There are a complete linearly ordered space $Y$ and a strictly increasing embedding $i\colon X\to Y$ with dense image.
1. There are a complete linear continuum $Z$ and a strictly increasing map $j\colon X\to Z$ that is an embedding for the order topologies. So $X$ is homeomorphic
   to a subspace of a compact connected linearly ordered space.

:::

:::{prf:proof}
(1) Let $Y$ be the set of the lower sets $C\subseteq X$ with the following property: if $C$ has a supremum in $X$, this supremum belongs to $C$. Of two lower sets of a
linearly ordered set one contains the other one, so $Y$ is linearly ordered by inclusion. For $x\in X$ let $i(x)=(\leftarrow,x]\in Y$. The map $i$ is
strictly increasing.

The set $Y$ is complete. Let $\mathcal{C}\subseteq Y$, and let $C$ be the union of the sets in $\mathcal{C}$, which is a lower set. If $C\in Y$, it is the supremum of
$\mathcal{C}$. Otherwise $C$ has a supremum $s\notin C$. Then $C=(\leftarrow,s)$, and $(\leftarrow,s]\in Y$ is an upper bound of $\mathcal{C}$. Let $D\in Y$
be another upper bound. If $s\notin D$, then $D\subseteq(\leftarrow,s)=C$. So $D=C$, which is not possible because $C\notin Y$. So
$(\leftarrow,s]\subseteq D$, and $(\leftarrow,s]$ is the supremum of $\mathcal{C}$.

Let $C\subsetneq D$ be elements of $Y$. We show that there are $x,x'\in X$ with $C\subseteq i(x)\subsetneq D$ and $C\subsetneq i(x')\subseteq D$. Every point
$x'\in D\setminus C$ has the second property. If $D\setminus C$ has two points $x<x'$, then $x$ has the first property. Suppose that $D\setminus C$ has only one
point $x'$. If $C$ has a greatest element $x$, then $C=i(x)$. If $C$ has no greatest element, the upper bounds of $C$ are the points of
$X\setminus C$. The point $x'$ is the least of them, because a point $z<x'$ of $X\setminus C$ would belong to $D\setminus C$. So $x'$ is the
supremum of $C$ and $x'\notin C$, which contradicts $C\in Y$.

So the set $i(X)$ has the property of {prf:ref}`prop-order-topology-subspace`(3), and $i$ is an embedding. The image is dense. Indeed, let $y\in Y\setminus i(X)$. By
{prf:ref}`prop-order-topology-base`(2) every neighbourhood of $y$ contains $(c,y]$ for some $c<y$, or $[y,d)$ for some $d>y$, because $Y$ has at
least two points. Both sets meet $i(X)$.

(2) Let $Y$ and $i$ be as in (1). If $Y$ has only one point, we can take $Z=[0,1]$. Let $Y$ have at least two points, and let $J$ be the set of the points $y\in Y$ that
have an immediate successor $y^+$. Let
$$
Z=(Y\times\{0\})\cup(J\times(0,1))\subseteq Y\times[0,1)
$$
with the lexicographic order: $(y,t)<(y',t')$ if and only if $y<y'$, or $y=y'$ and $t<t'$.

The set $Z$ is densely ordered. Let $(y,t)<(y',t')$. If $y=y'$, there is a point between them because $y\in J$. If $y\in J$ and $y'=y^+$, the points $(y,u)$ with $t<u<1$ are
between them. Otherwise there is $y''\in Y$ with $y<y''<y'$, and $(y'',0)$ is between them.

The set $Z$ is complete. Let $S\subseteq Z$, and let $p$ be the supremum in $Y$ of the set $S'$ of the first coordinates of the points of $S$. If $p\notin S'$, then $(p,0)$ is the
supremum of $S$. If $p\in S'$, let $\tau$ be the supremum of the numbers $t$ with $(p,t)\in S$. If $\tau<1$, then $(p,\tau)\in Z$ is the supremum of $S$. If $\tau=1$, then
$p\in J$ and $(p^+,0)$ is the supremum of $S$.

Let $k(y)=(y,0)$ for $y\in Y$. This map is strictly increasing. We show that it is continuous. For $(p,t)\in Z$ the inverse image of $((p,t),\to)$ under $k$ is $(p,\to)$. The
inverse image of $(\leftarrow,(p,t))$ is $(\leftarrow,p)$ if $t=0$, and it is $(\leftarrow,p]=(\leftarrow,p^+)$ if $t>0$. So $k$ is an embedding by
{prf:ref}`prop-order-topology-subspace`(4), and $j=k\circ i$ is an embedding. The space $Z$ is compact and connected by
{prf:ref}`thm-compact-linear-order` and {prf:ref}`thm-connected-linear-order`.
:::

:::{prf:example}
:label: ex-complete-linear-orders

1. The extended real line $[-\infty,\infty]$ is a complete linear continuum, and $\mathbb{R}$ is a linear continuum that is not complete. The set $\mathbb{Q}$ is densely ordered
   and not Dedekind complete. Its order topology is the usual topology by {prf:ref}`prop-order-topology-subspace`(3), and it is totally disconnected.
1. Every nonempty ordinal is Dedekind complete, because every nonempty set of ordinals has a least element. So a nonempty ordinal with the order topology is compact if and
   only if it has a greatest element, that is, if it is not a limit ordinal.
1. Let $Q=[0,1]\times[0,1]$ with the lexicographic order. It is complete: the supremum of a set $S$ with $p=\sup\{s:(s,t)\in S\}$ is $(p,0)$ if there is no
   $t$ with $(p,t)\in S$, and it is $(p,\sup\{t:(p,t)\in S\})$ otherwise. It is densely ordered. So $Q$ with the order topology is compact and connected. It is not separable, because the
   uncountably many sets $\{s\}\times(0,1)$ with $s\in[0,1]$ are open, disjoint, and not empty.
1. The two arrows space $X$ of {prf:ref}`ex-order-topology` has the least element $(0,1)$. It is complete, by the same argument as in (3), and so it is compact. It is totally disconnected. Indeed, let $C\subseteq X$ be a
   convex set with at least two points. If it contains $(s,i)$ and $(t,j)$ with $s<t$, let $u\in(s,t)$. Otherwise it is $\{(u,0),(u,1)\}$ for some $u$. In both
   cases $C$ contains $(u,0)$ and its immediate successor $(u,1)$, so it is not connected.

:::

% history

In 1817 Bolzano proved the intermediate value theorem for real functions, as Bourbaki reports in
the historical note on real numbers (Chapter IV, Historical Note of {cite}`Bourbaki1989`). In 1911
Haar and König extended the theorem of Heine and Borel to linearly ordered sets. Let $N$ be a
linearly ordered set without gaps, that is, a complete one, and let $M\subseteq N$ be a closed
set. Then every cover of $M$ by open rays and open intervals of $N$ contains a finite cover
(Theorem B, pp. 20–21 of {cite}`HaarKonig1911`). They mention that these conditions are also
necessary, and that F. Riesz had proved the theorem in the case in which $N$ is perfect and
connected and $M$ is an interval. In 1942 Frink studied the interval topology of a lattice, in
which the closed intervals form a subbase of the closed sets. It is the order topology if the
lattice is linearly ordered, and every complete lattice is compact in it (Theorems 3 and 9 of
{cite}`Frink1942`). This contains the compactness of the linearly ordered spaces in which all
nonempty sets have a supremum and an infimum (notes to Section 17 of {cite}`Willard1970`).

The page follows Munkres (Sections 24 and 27 of {cite}`Munkres2000`), Bourbaki (Chapter IV, §2,
Exercises 6 to 8, and §5, Exercise 7 of {cite}`Bourbaki1989`), Engelking (Problem 3.12.3 of
{cite}`Engelking1989`), and Willard (Problems 17E, 19D, and 26G of {cite}`Willard1970`). For
homeomorphisms between intervals of $\mathbb{R}$, {prf:ref}`thm-injective-continuous-order` is in
Bourbaki's text (Chapter IV, §2, no. 6, Theorem 5 of {cite}`Bourbaki1989`). The proof of
{prf:ref}`prop-extreme-values-order`(4) is a part of the usual proof of the mean value theorem
(Theorem 5.9 of {cite}`Rudin1976`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Compact.lean` (Patrick Massot and Yury Kudryashov), `IsLUB.lean` (Johannes Hölzl, Mario
Carneiro, and Yury Kudryashov), `IntermediateValue.lean` (Yury Kudryashov, Alistair Tucker, and Wen Yang), `Rolle.lean` (Yury Kudryashov), and `Completion.lean`
(Violeta Hernández Palacios and Antoine Chambert-Loir) of the folder `Topology/Order`.
