(sec-connected-spaces)=
# Connected spaces

A topological space is connected if it is not empty and cannot be divided into two disjoint nonempty open sets
({prf:ref}`def-connected-space`). Continuous images ({prf:ref}`thm-connected-image`), closures
({prf:ref}`prop-connected-closure`), unions of sets that meet ({prf:ref}`prop-connected-unions`), and products
({prf:ref}`thm-products-connected-spaces`) of connected sets are connected, and the connected sets of real numbers are the
nonempty intervals ({prf:ref}`thm-connected-subsets-line`).

A connected space is not empty here; a space that is empty or connected is called preconnected.
Elsewhere the empty space is often counted as connected, and then the connected spaces are the
preconnected spaces of this page. The propositions about preconnected sets also hold for
connected sets when the sets in question are not empty.

:::{prf:definition} Connected space
:label: def-connected-space

A topological space $X$ is *preconnected* if it is not the union of two disjoint nonempty open sets. It is
*connected* if it is preconnected and not empty. A subset of a topological space is *preconnected*, or
*connected*, if it is so as a subspace.
:::

For example, a set with at most one point is preconnected.

:::{prf:proposition} Criteria for connectedness
:label: prop-connected-criteria

For a topological space $X$ the following conditions are equivalent.

1. $X$ is preconnected.
1. $X$ is not the union of two disjoint nonempty closed sets.
1. The only clopen subsets of $X$ are $\emptyset$ and $X$.
1. Every subset of $X$ other than $\emptyset$ and $X$ has a nonempty frontier.
1. Every continuous map from $X$ to a discrete space is constant.
1. Every continuous map from $X$ to the discrete space $\{0,1\}$ is constant.
:::

:::{prf:proof}
The complements of two disjoint sets with union $X$ are the same two sets, so (1), (2), and (3) are equivalent. A set has an empty
frontier if and only if it is clopen ({prf:ref}`prop-frontier`), so (3) and (4) are equivalent.

(3) implies (5). Let $f$ be a continuous map from $X$ to a discrete space and $x\in X$. The set $f^{-1}(\{f(x)\})$ is clopen and
contains $x$, so it is $X$, and $f$ is constant. Clearly (5) implies (6).

(6) implies (1). If $X$ is the union of two disjoint nonempty open sets $U$ and $V$, the map that is $0$ on $U$ and $1$ on $V$ is
continuous, and it is not constant.
:::

:::{prf:proposition} Connected subsets
:label: prop-connected-subsets

Let $S$ be a subset of a topological space $X$.

1. $S$ is preconnected if and only if for all open sets $U,V\subseteq X$ with $S\subseteq U\cup V$ that meet $S$ the set
   $S\cap U\cap V$ is not empty. The same is true with closed sets $U$ and $V$.
1. If $S$ is preconnected and contained in the union of two open sets $U$ and $V$ with $S\cap U\cap V=\emptyset$, then
   $S\subseteq U$ or $S\subseteq V$. The same is true for closed sets $U$ and $V$.
1. If $S$ is preconnected and meets a clopen set $C\subseteq X$, then $S\subseteq C$.

:::

:::{prf:proof}
(1) The open subsets of the subspace $S$ are the sets $S\cap U$ with $U\subseteq X$ open. So $S$ is the union of two disjoint nonempty
open subsets of $S$ if and only if there are open sets $U,V\subseteq X$ that meet $S$ with $S\subseteq U\cup V$ and
$S\cap U\cap V=\emptyset$. For closed sets the assertion follows in the same way from the criterion with closed sets
({prf:ref}`prop-subspaces` and {prf:ref}`prop-connected-criteria`).

(2) By (1) one of the two sets does not meet $S$, so $S$ is contained in the other one.

(3) Apply (2) to the open sets $C$ and $X\setminus C$.
:::

:::{prf:proposition} Connected sets and frontiers
:label: prop-connected-frontier

Let $A$ and $S$ be subsets of a topological space $X$. If $S$ is connected and meets both $A$ and $X\setminus A$, then $S$ meets
the frontier of $A$.
:::

:::{prf:proof}
The space $X$ is the disjoint union of the interior of $A$, the interior of $X\setminus A$, and the frontier of $A$
({prf:ref}`prop-frontier`). If $S$ does not meet the frontier, it is contained in the union of the two interiors, which are
open and disjoint, so it is contained in one of them ({prf:ref}`prop-connected-subsets`(2)). Then $S\subseteq A$ or
$S\subseteq X\setminus A$, contrary to the hypothesis.
:::

:::{prf:theorem} Continuous images of connected spaces
:label: thm-connected-image

Let $f\colon X\to Y$ be a map between topological spaces and $S\subseteq X$.

1. If $S$ is connected and the restriction of $f$ to $S$ is continuous, then $f(S)$ is connected. In particular, if $X$ is
   connected and $f$ is continuous and surjective, $Y$ is connected, and quotient spaces of connected spaces are connected.
1. If $f$ is inducing, $f(S)$ is connected if and only if $S$ is connected.
1. If $f$ is injective and either open or closed, and $T\subseteq f(X)$ is connected, then $f^{-1}(T)$ is connected.

The same is true with “preconnected” in the place of “connected”.
:::

:::{prf:proof}
A set is empty if and only if its image is empty, so it suffices to treat preconnected sets.

(1) The map $S\to f(S)$ given by $f$ is continuous and surjective ({prf:ref}`prop-subspace-maps`). If $C\subseteq f(S)$ is
clopen in $f(S)$, its inverse image in $S$ is clopen, so it is $\emptyset$ or $S$, and $C$ is $\emptyset$ or $f(S)$. So $f(S)$ is
preconnected ({prf:ref}`prop-connected-criteria`).

(2) An inducing map is continuous, so by (1) it remains to assume that $f(S)$ is preconnected. Let $U,V\subseteq X$ be open sets
that meet $S$, with $S\subseteq U\cup V$. There are open sets $U',V'\subseteq Y$ with $U=f^{-1}(U')$ and $V=f^{-1}(V')$. They meet
$f(S)$, and $f(S)\subseteq U'\cup V'$, so $f(S)$ contains a point $f(s)$ of $U'\cap V'$ with $s\in S$
({prf:ref}`prop-connected-subsets`(1)). Then $s\in S\cap U\cap V$, and $S$ is preconnected.

(3) Let $f$ be open. If $U,V\subseteq X$ are open sets that meet $f^{-1}(T)$, with $f^{-1}(T)\subseteq U\cup V$, then $f(U)$ and
$f(V)$ are open, they meet $T$, and $T=f(f^{-1}(T))\subseteq f(U)\cup f(V)$. So there is a point $y\in T\cap f(U)\cap f(V)$. Since
$f$ is injective, the only point $x$ of $X$ with $f(x)=y$ belongs to $f^{-1}(T)\cap U\cap V$. If $f$ is closed, the same argument
applies to closed sets $U$ and $V$.
:::

:::{prf:proposition} Closures of connected sets
:label: prop-connected-closure

Let $S\subseteq T\subseteq\overline{S}$ be subsets of a topological space. If $S$ is connected, $T$ is connected. In particular the closure of a connected set is connected, and a space with a
connected dense subset is connected; so if $X$ is a connected space, $Y$ is a topological space, and there is a continuous map
$X\to Y$ with dense image, $Y$ is connected. The same is true with “preconnected” in the place of “connected”.
:::

:::{prf:proof}
Let $U$ and $V$ be open sets that meet $T$, with $T\subseteq U\cup V$. An open set that contains a point of $\overline{S}$ meets $S$
({prf:ref}`prop-closure`), so $U$ and $V$ meet $S$. If $S$ is preconnected, $S\cap U\cap V$ is not empty
({prf:ref}`prop-connected-subsets`(1)), and neither is $T\cap U\cap V$. So $T$ is preconnected. If $S$ is not empty, neither is
$T$. The last assertion follows from the case $T=\overline{S}$, applied to the image of $X$, which is connected by
{prf:ref}`thm-connected-image`.
:::

:::{prf:proposition} Unions of connected sets
:label: prop-connected-unions

Let $X$ be a topological space and $(S_i)_{i\in I}$ a family of preconnected subsets of $X$.

1. If the sets $S_i$ have a common point, their union is preconnected.
1. If any two points of a set $S\subseteq X$ belong to a preconnected subset of $S$, then $S$ is preconnected.
1. If any two of the sets $S_i$ are contained in a third one, their union is preconnected.
1. Suppose that for all $i,j\in I$ there are $i_0,\dots,i_n\in I$ with $i_0=i$ and $i_n=j$ such that $S_{i_{k-1}}\cap S_{i_k}$ is
   not empty for $1\le k\le n$. Then the union of the $S_i$ is preconnected. In particular $\bigcup_{n\in\mathbb{N}}S_n$ is
   preconnected if $S_n\cap S_{n+1}$ is not empty for every $n\in\mathbb{N}$.

:::

:::{prf:proof}
(2) Let $U$ and $V$ be open sets that meet $S$, with $S\subseteq U\cup V$. Choose $x\in S\cap U$ and $y\in S\cap V$, and a preconnected
set $T\subseteq S$ that contains $x$ and $y$. Then $T\cap U\cap V$ is not empty ({prf:ref}`prop-connected-subsets`(1)), and
neither is $S\cap U\cap V$.

(1) Let $S$ be the union, $x$ a common point of the $S_i$, and $U$, $V$ open sets that meet $S$, with $S\subseteq U\cup V$. If
$S\cap U\cap V$ is empty, every $S_i$ is contained in $U$ or in $V$ ({prf:ref}`prop-connected-subsets`(2)). The set $U$ or $V$
that contains $x$ then contains all the $S_i$, and the other one does not meet $S$, a contradiction.

(3) Any two points of the union belong to one of the sets $S_i$, so the assertion follows from (2).

(4) Let $x\in S_i$ and $y\in S_j$, and let $i_0,\dots,i_n$ be as in the statement. By (1) and induction on $k$ the set
$S_{i_0}\cup\dots\cup S_{i_k}$ is preconnected for every $k\le n$. For $k=n$ it contains $x$ and $y$. So the assertion follows from (2).
:::

:::{prf:theorem} Products of connected spaces
:label: thm-products-connected-spaces

Let $(X_i)_{i\in I}$ be a family of topological spaces and $S_i\subseteq X_i$ for every $i\in I$. If every $S_i$ is preconnected,
$\prod_{i\in I}S_i$ is a preconnected subset of $\prod_{i\in I}X_i$. The set $\prod_{i\in I}S_i$ is connected if and only if every
$S_i$ is connected. In particular a product of nonempty spaces is connected if and only if every factor is connected.
:::

:::{prf:proof}
Let $P=\prod_{i\in I}S_i$. The product topology induces on $P$ the product of the topologies of the $S_i$
({prf:ref}`prop-product-subspaces`), so we may assume that $S_i=X_i$ for every $i$.

Suppose that every $X_i$ is preconnected. If $P$ is empty, there is nothing to prove. Otherwise let $a=(a_i)_{i\in I}$ be a point of
$P$. For a finite set $J\subseteq I$ let $P_J$ be the set of the points $x\in P$ with $x_i=a_i$ for every $i\in I\setminus J$. We show
by induction on the number of elements of $J$ that $P_J$ is preconnected. The set $P_\emptyset=\{a\}$ is preconnected. Let
$J=J'\cup\{j\}$ with $j\notin J'$, and suppose that $P_{J'}$ is preconnected. For $z\in P_{J'}$ let $L_z$ be the set of the points of
$P$ that have the same coordinates as $z$ except possibly the coordinate $j$. It is the image of $X_j$ under a continuous map
({prf:ref}`prop-product-continuity`), so it is preconnected ({prf:ref}`thm-connected-image`), and it contains $z$. So
$P_{J'}\cup L_z$ is preconnected ({prf:ref}`prop-connected-unions`(1)). The set $P_J$ is the union of $P_{J'}$ and of the sets
$P_{J'}\cup L_z$, which all contain $a$, so it is preconnected ({prf:ref}`prop-connected-unions`(1)).

The union $D$ of the sets $P_J$, which all contain $a$, is preconnected ({prf:ref}`prop-connected-unions`(1)). A nonempty open
subset of $P$ contains a nonempty set of the form $\prod_{i\in I}U_i$ in which $U_i=X_i$ for all $i$ outside a finite set $J$
({prf:ref}`prop-product-topology`), and such a set meets $P_J$. So $D$ is dense in $P$, and $P$ is preconnected
({prf:ref}`prop-connected-closure`).

The product $P$ is not empty if and only if no $X_i$ is empty. If $P$ is connected, every $X_i$ is the image of $P$ under the
continuous projection $P\to X_i$, which is surjective since $P$ is not empty, so $X_i$ is connected
({prf:ref}`thm-connected-image`).
:::

:::{prf:proposition} Connected subsets of a sum
:label: prop-connected-sums

Let $(X_i)_{i\in I}$ be a family of topological spaces and $X$ their sum.

1. A subset of $X$ is connected if and only if it is the image of a connected subset of some $X_i$ under the inclusion
   $X_i\to X$. In particular a sum of at least two nonempty spaces is not connected.
1. Let $Y$ be a connected space and $f\colon Y\to X$ a continuous map. There are $i\in I$ and a continuous map
   $g\colon Y\to X_i$ such that $f$ is the composite of $g$ and the inclusion $X_i\to X$.

:::

:::{prf:proof}
The inclusion $X_i\to X$ is an embedding with clopen image ({prf:ref}`prop-sum-topology`).

(1) The image of a connected subset of $X_i$ is connected ({prf:ref}`thm-connected-image`). Conversely let $S\subseteq X$ be
connected. It has a point, which belongs to the image of some $X_i$. This image is clopen, so it contains $S$
({prf:ref}`prop-connected-subsets`(3)), and $S$ is the image of its inverse image in $X_i$, which is connected
({prf:ref}`thm-connected-image`(2)).

(2) The set $f(Y)$ is connected ({prf:ref}`thm-connected-image`), so by (1) it is contained in the image of some $X_i$. Since the
inclusion $X_i\to X$ is an embedding, $f$ defines a continuous map $Y\to X_i$ ({prf:ref}`prop-subspace-maps`).
:::

:::{prf:proposition} Chains
:label: prop-connected-chains

Let $X$ be a topological space.

1. Let $R$ be a symmetric and transitive relation on $X$ such that every point $x\in X$ has a neighbourhood that consists of points
   $y$ with $x\mathrel{R}y$. If $X$ is preconnected, $x\mathrel{R}y$ for all $x,y\in X$.
1. The space $X$ is preconnected if and only if for every family $(U_i)_{i\in I}$ of nonempty open sets with union $X$ and all
   $i,j\in I$ there are $i_0,\dots,i_n\in I$ with $i_0=i$ and $i_n=j$ such that $U_{i_{k-1}}\cap U_{i_k}$ is not empty for
   $1\le k\le n$.

:::

:::{prf:proof}
(1) Let $x\in X$ and $C=\{y\in X:x\mathrel{R}y\}$. If $y\in C$ and $V$ is a neighbourhood of $y$ that consists of points $z$ with
$y\mathrel{R}z$, then $V\subseteq C$, because $R$ is transitive. So $C$ is open. If $y\in X\setminus C$ and $V$ is such a neighbourhood
of $y$, no point $z$ of $V$ belongs to $C$, because $x\mathrel{R}z$ and $z\mathrel{R}y$ would give $x\mathrel{R}y$. So $C$ is
closed. It contains $x$, because $x$ belongs to its neighbourhoods, so $C=X$ ({prf:ref}`prop-connected-criteria`).

(2) Let $X$ be preconnected, $(U_i)_{i\in I}$ a family as in the statement, and $i\in I$. Let $J$ be the set of the $j\in I$ that can be
reached from $i$ by a finite sequence as in the statement. If $j\in J$ and $U_j$ meets $U_k$, then $k\in J$. So the open sets
$\bigcup_{j\in J}U_j$ and $\bigcup_{k\in I\setminus J}U_k$ are disjoint. Their union is $X$ and the first one is not empty, so the second
one is empty. Since the $U_k$ are not empty, $J=I$.

Conversely suppose that $X$ is not preconnected. Then $X$ is the union of two disjoint nonempty open sets $U_0$ and $U_1$, and the
family $(U_i)_{i\in\{0,1\}}$ does not have the property of the statement.
:::

:::{prf:proposition} Quotient maps with connected fibres
:label: prop-connected-fibres

Let $f\colon X\to Y$ be a quotient map such that $f^{-1}(\{y\})$ is connected for every $y\in Y$. If $T\subseteq Y$ is closed and
connected, $f^{-1}(T)$ is connected. In particular $X$ is connected if and only if $Y$ is connected.
:::

:::{prf:proof}
The set $S=f^{-1}(T)$ is closed, and it is not empty, because $f$ is surjective. Suppose that $S$ is the union of two disjoint sets $A$
and $B$ that are closed in $S$, and so in $X$ ({prf:ref}`prop-subspaces`). For $y\in T$ the connected set $f^{-1}(\{y\})$ is
contained in $A$ or in $B$ ({prf:ref}`prop-connected-subsets`(2)). So $A=f^{-1}(f(A))$ and $B=f^{-1}(f(B))$, and $T$ is the
disjoint union of $f(A)$ and $f(B)$. These sets are closed in $Y$, because their inverse images $A$ and $B$ are closed
({prf:ref}`prop-quotient-maps`). Since $T$ is connected, one of them is empty, and so is $A$ or $B$. So $S$ is connected
({prf:ref}`prop-connected-criteria`). For $T=Y$ this gives one half of the last assertion, and the other half is
{prf:ref}`thm-connected-image`(1).
:::

:::{prf:theorem} Connected sets of real numbers
:label: thm-connected-subsets-line

A set $S\subseteq\mathbb{R}$ is preconnected if and only if it is an interval, that is, if and only if $[a,b]\subseteq S$ for all
$a,b\in S$ with $a\le b$. In particular $\mathbb{R}$ and $[0,1]$ are connected.
:::

:::{prf:proof}
Let $S$ be preconnected, $a,b\in S$, and $a<c<b$. If $c\notin S$, the disjoint open sets $\{t:t<c\}$ and $\{t:t>c\}$ cover $S$ and both
meet $S$, a contradiction ({prf:ref}`prop-connected-subsets`(1)). So $[a,b]\subseteq S$.

For the converse it suffices to show that $[a,b]$ is preconnected for $a<b$ ({prf:ref}`prop-connected-unions`(2)). Let
$[a,b]=A\cup B$ with $A$ and $B$ closed, disjoint, and nonempty. Choose $x\in A$ and $y\in B$. We may assume that $x<y$. Let $s$ be the
least upper bound of $A\cap[x,y]$. Since $A$ is closed, $s\in A$, so $s<y$. The points $t$ with $s<t\le y$ belong to $B$. Since $B$ is
closed, $s\in B$, a contradiction.
:::

:::{prf:proposition} Connected spaces with separation axioms
:label: prop-connected-t1

1. A discrete space is connected if and only if it has exactly one point.
1. In a connected $T_1$ space with at least two points no set $\{x\}$ is open. A connected
   subset of a $T_1$ space that has at least two points is infinite.
1. A connected Tychonoff space with at least two points has at least $2^{\aleph_0}$ points.

:::

:::{prf:proof}
(1) In a discrete space every set is clopen, so the assertion follows from {prf:ref}`prop-connected-criteria`.

(2) If $X$ is a connected $T_1$ space and $\{x\}$ is open, then $\{x\}$ is clopen ({prf:ref}`thm-t1-criteria`), so $X=\{x\}$. A
subspace of a $T_1$ space is a $T_1$ space ({prf:ref}`prop-t0-t1-permanence`), and a finite $T_1$ space is discrete, because all
its subsets are closed. So the second assertion follows from (1).

(3) Let $X$ be such a space and $x,y\in X$ distinct points. There is a continuous function $f\colon X\to[0,1]$ with $f(x)=0$ and
$f(y)=1$. The set $f(X)$ is connected ({prf:ref}`thm-connected-image`) and contains $0$ and $1$, so $f(X)=[0,1]$
({prf:ref}`thm-connected-subsets-line`), a set with $2^{\aleph_0}$ elements ({prf:ref}`thm-continuum-cardinality`).
:::

:::{prf:proposition} Connected compactifications
:label: prop-connected-compactifications

Let $X$ be a topological space.

1. If $X$ is connected and not compact, its one-point compactification is connected.
1. The Stone–Čech compactification of $X$ is connected if and only if $X$ is connected.

:::

:::{prf:proof}
(1) The space $X$ is a dense subspace of its one-point compactification, because it is not compact
({prf:ref}`thm-one-point-compactification`). So the assertion follows from {prf:ref}`prop-connected-closure`.

(2) The canonical map $i_X\colon X\to\beta X$ is continuous and has a dense image ({prf:ref}`thm-stone-cech-universal`). If $X$ is
connected, so is $\beta X$ ({prf:ref}`prop-connected-closure`). Conversely let $\beta X$ be connected. Then $X$ is not empty. Let
$f\colon X\to\{0,1\}$ be a continuous map to the discrete space $\{0,1\}$. This space is compact and Hausdorff, so $f=g\circ i_X$ for a
continuous map $g\colon\beta X\to\{0,1\}$ ({prf:ref}`thm-stone-cech-universal`). The map $g$ is constant, and so is $f$. So $X$ is
connected ({prf:ref}`prop-connected-criteria`).
:::

% history

In 1883 Cantor called a point set connected if any two of its points can be joined, for every
$\varepsilon>0$, by a finite chain of points of the set with steps shorter than $\varepsilon$
(p. 575 of {cite}`Cantor1883`). For compact metric spaces this agrees with the present notion.
The present definition was given by Jordan in 1893 for compact subsets of the plane
({cite}`Jordan1893`; p. 359 of {cite}`Engelking1989`).

Riesz and Lennes found, independently of each other, definitions that apply to arbitrary sets,
not only to compact ones (p. 24 of {cite}`Thron1997`). That of Riesz is for abstract spaces,
with limit points as the primitive notion (pp. 320–321 of {cite}`Riesz1907`). That of Lennes,
also in terms of limit points, is for sets of points of a plane (Section 3, p. 303 of
{cite}`Lennes1911`). Hausdorff came to the same notion in 1914 and began its systematic study:
the results on unions, on closures, and on frontiers are in the *Grundzüge* (Chapter VII, §7 of
{cite}`Hausdorff1914`), and that a connected space with at least two points has no isolated
point is proved there for Hausdorff spaces (Chapter VII, §7, Theorem VI of
{cite}`Hausdorff1914`). That unions of connected sets with a common point are connected is
already in Riesz (Satz III, p. 321 of {cite}`Riesz1907`).

Knaster and Kuratowski devoted a long paper to connected sets in 1921
{cite:p}`KnasterKuratowski1921`. They call two sets separated if neither of them meets the closure
of the other, and prove that a connected set contained in the union of two separated sets is
contained in one of them (Théorème III, p. 209 of {cite}`KnasterKuratowski1921`), which gives
{prf:ref}`prop-connected-subsets`(2). They also prove that the union of a family of connected sets
is connected if one of the sets is not separated from any of the others (Corollaire V, p. 210 of
{cite}`KnasterKuratowski1921`), which contains {prf:ref}`prop-connected-unions`(1).

The theorem on products was proved for finitely many factors by
van Dantzig in 1930 {cite:p}`VanDantzig1930`. Continuous maps with connected fibres were first
studied by R. L. Moore in 1925, in the form of decompositions of continua {cite:p}`MooreRL1925`,
and as a class of maps by Whyburn in 1934 {cite:p}`Whyburn1934`. These credits are given by
Engelking (p. 359 of {cite}`Engelking1989`).

Hausdorff requires a connected set to be nonempty, as the text does. For Engelking (Section 6.1
of {cite}`Engelking1989`), Bourbaki (Chapter I, §11 of {cite}`Bourbaki1989`), and Willard
(Section 26 of {cite}`Willard1970`) the empty space is connected. The text follows these books;
{prf:ref}`prop-connected-fibres` is also in the Stacks Project (Tag 0377 of
{cite}`StacksProject`), and the statement on the Stone–Čech compactification is Engelking's
theorem for Tychonoff spaces (Theorem 6.1.14 of {cite}`Engelking1989`).

% formalisation-note

The convention that a connected space is not empty is that of Mathlib. The statements are
formalised in Mathlib, in the files `Topology/Connected/Basic.lean` and
`Topology/Connected/Clopen.lean`, by Johannes Hölzl, Mario Carneiro, and Yury Kudryashov, and
`Topology/Order/IntermediateValue.lean`, by Yury Kudryashov, Alistair Tucker, and Wen Yang.
