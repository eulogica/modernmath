(sec-totally-disconnected-spaces)=
# Totally disconnected spaces

A space is totally disconnected if its connected components are points ({prf:ref}`def-totally-disconnected`), and totally separated if its
quasi-components are points ({prf:ref}`def-totally-separated`). A zero-dimensional $T_0$ space is totally separated, and a totally separated
space is totally disconnected ({prf:ref}`prop-totally-separated-spaces`). For locally compact Hausdorff spaces the three properties are
equivalent ({prf:ref}`thm-locally-compact-totally-disconnected`), but in general no two of them are
({prf:ref}`ex-erdos-space`). The space of components of a space is its largest totally disconnected quotient
({prf:ref}`thm-space-of-components`).

The names are those of Mathlib. A totally disconnected space in the sense of Chapter I, §11, no. 5 of {cite}`Bourbaki1989`, Definition 29.1 of {cite}`Willard1970` and {prf:ref}`def-totally-disconnected` is called *hereditarily disconnected* in
Section 6.2 of {cite}`Engelking1989`, where the totally separated spaces are called *totally disconnected*. See also
{prf:ref}`rem-kinds-of-disconnectedness`.

:::{prf:definition} Totally disconnected space
:label: def-totally-disconnected

A topological space is *totally disconnected* if its connected subsets have only one point, that is, if the connected component of every point
$x$ is $\{x\}$ (Chapter I, §11, no. 5 of {cite}`Bourbaki1989`). A subset of a topological space is *totally disconnected* if it is so as a subspace.
:::

:::{prf:definition} Totally separated space
:label: def-totally-separated

A topological space $X$ is *totally separated* if for all distinct $x,y\in X$ there is a clopen set $D$ with $x\in D$ and $y\notin D$, that is, if
the quasi-component of every point $x$ is $\{x\}$. In Section 6.2, p. 369 of {cite}`Engelking1989` this property is called total disconnectedness.
:::

:::{prf:proposition} Totally disconnected spaces
:label: prop-totally-disconnected-spaces

1. Every totally disconnected space is a $T_1$ space (Section 6.2 of {cite}`Engelking1989`).
1. If there is an injective continuous map from a space $X$ to a totally disconnected space, $X$ is totally disconnected. In particular subspaces of
   totally disconnected spaces are totally disconnected (Theorem 6.2.11 of {cite}`Engelking1989`). If $f\colon X\to Y$ is an embedding, a set
   $S\subseteq X$ is totally disconnected if and only if $f(S)$ is.
1. Products and sums of totally disconnected spaces are totally disconnected (Theorems 6.2.13 and 6.2.14 of {cite}`Engelking1989`).
1. Every continuous map from a connected space to a totally disconnected space is constant.

:::

:::{prf:proof}
(1) Components are closed ({prf:ref}`prop-connected-components`), so the points are closed ({prf:ref}`thm-t1-criteria`).

(2) and (4). The image of a connected set under a continuous map is connected ({prf:ref}`thm-connected-image`), so it has only one point if the
target is totally disconnected. This is (4), and if the map is injective, the connected set has only one point. The last assertion of (2) follows,
because $f$ defines a homeomorphism $S\to f(S)$ ({prf:ref}`prop-embeddings`).

(3) In a product of totally disconnected spaces the component of a point $(x_i)_{i\in I}$ is $\prod_{i\in I}\{x_i\}$
({prf:ref}`prop-components-products`). A connected subset of a sum is the image of a connected subset of a summand
({prf:ref}`prop-connected-sums`).
:::

:::{prf:proposition} Totally separated spaces
:label: prop-totally-separated-spaces

1. Every totally separated space is a totally disconnected Hausdorff space.
1. Every zero-dimensional $T_0$ space is totally separated (Section 6.2, p. 369 of {cite}`Engelking1989`). In particular discrete spaces and Tychonoff
   spaces with fewer than $2^{\aleph_0}$ points are totally separated.
1. Every extremally disconnected Hausdorff space is totally separated.

:::

:::{prf:proof}
(1) If $x\neq y$ and $D$ is a clopen set with $x\in D$ and $y\notin D$, the open sets $D$ and $X\setminus D$ are disjoint, so $X$ is a Hausdorff
space. The component of $x$ is contained in its quasi-component $\{x\}$ ({prf:ref}`prop-quasi-components`).

(2) Let $X$ be a zero-dimensional $T_0$ space and $x\neq y$ points of $X$. There is an open set that contains only one of the two points, and so there is
a clopen set that contains only this point. This set or its complement contains $x$ and does not contain $y$. Discrete spaces, and completely regular
spaces with fewer than $2^{\aleph_0}$ points, are zero-dimensional ({prf:ref}`prop-zero-dimensional-spaces`
and {prf:ref}`prop-small-completely-regular`).

(3) Let $x\neq y$ and let $U$ and $V$ be disjoint open sets with $x\in U$ and $y\in V$. The set $\overline{U}$ is open, so it is clopen. It contains $x$, and
it does not contain $y$, because $V$ is a neighbourhood of $y$ that does not meet $U$.
:::

:::{prf:theorem} Universal property of the space of components
:label: thm-space-of-components

Let $X$ be a topological space and $\pi_X\colon X\to\operatorname{Comp}(X)$ the canonical map to its space of components.

1. The space $\operatorname{Comp}(X)$ is totally disconnected (Chapter I, §11, no. 5, Proposition 9 of {cite}`Bourbaki1989`).
1. For every continuous map $f\colon X\to Y$ to a totally disconnected space $Y$ there is exactly one continuous map
   $g\colon\operatorname{Comp}(X)\to Y$ with $g\circ\pi_X=f$.
1. If $X$ is a compact Hausdorff space, so is $\operatorname{Comp}(X)$ (Chapter II, §4, no. 4, Proposition 7 of {cite}`Bourbaki1989`). See also
   Tag 0900 of {cite}`StacksProject`.

:::

:::{prf:proof}
(1) The map $\pi_X$ is a quotient map, and its fibres are connected ({prf:ref}`prop-space-of-components`). So the component of a point
$\pi_X(x)$ is $\pi_X(C(x))=\{\pi_X(x)\}$ ({prf:ref}`prop-components-quotient-maps`).

(2) The map $f$ is constant on the components of $X$ ({prf:ref}`prop-totally-disconnected-spaces`(4)), so the assertion follows from
{prf:ref}`prop-quotient-universal`.

(3) The space $\operatorname{Comp}(X)$ is compact ({prf:ref}`prop-space-of-components`(3)). Let $C$ and $C'$ be distinct components of $X$. Since $C'$ is
closed, there is a clopen set $D$ with $C\subseteq D\subseteq X\setminus C'$ ({prf:ref}`cor-clopen-neighbourhoods-components`). The clopen set $D$
is a union of components ({prf:ref}`prop-connected-components`(6)), so $D=\pi_X^{-1}(\pi_X(D))$ and $\pi_X(D)$ is clopen. It contains the point $C$ of
$\operatorname{Comp}(X)$ and does not contain the point $C'$. So $\operatorname{Comp}(X)$ is a Hausdorff space.
:::

:::{prf:theorem} Locally compact totally disconnected spaces
:label: thm-locally-compact-totally-disconnected

For a locally compact Hausdorff space $X$ the following conditions are equivalent.

- (a) $X$ is zero-dimensional.
- (b) $X$ is totally separated.
- (c) $X$ is totally disconnected.

See Theorem 6.2.9 of {cite}`Engelking1989` and Theorem 29.7 of {cite}`Willard1970`.
:::

:::{prf:proof}
{prf:ref}`prop-totally-separated-spaces` shows that (a) implies (b) and that (b) implies (c). Let $X$ be totally disconnected, $x\in X$ and $U$ a
neighbourhood of $x$. There is a compact neighbourhood $K$ of $x$ with $K\subseteq U$ ({prf:ref}`def-locally-compact-space`). Let $W$ be the interior of
$K$ in $X$. The space $K$ is a compact Hausdorff space, and it is totally disconnected ({prf:ref}`prop-totally-disconnected-spaces`), so $\{x\}$ is
one of its components, and $W$ is an open subset of $K$ that contains it. So there is a clopen subset $D$ of $K$ with $x\in D\subseteq W$
({prf:ref}`cor-clopen-neighbourhoods-components`). The set $D$ is closed in $X$, because $K$ is closed in $X$ ({prf:ref}`thm-compact-sets-hausdorff`), and it is open in $W$, so it is open in $X$
({prf:ref}`prop-subspaces`). So every neighbourhood of $x$ contains a clopen set that contains $x$, and $X$ is zero-dimensional.
:::

A compact Hausdorff space with these properties is also called a *profinite space*, a *Stone space* or a *Boolean space*.

:::{prf:proposition} Totally disconnected sets of real numbers
:label: prop-totally-disconnected-line

A set $S\subseteq\mathbb{R}$ is totally disconnected if and only if for all $x,y\in S$ with $x<y$ there is $z\in\mathbb{R}\setminus S$ with $x<z<y$, that is, if and
only if $S$ contains no interval with more than one point. See Chapter IV, §2, no. 5 of {cite}`Bourbaki1989`. If this is the case, $S$ is zero-dimensional.
:::

:::{prf:proof}
If $S$ is not totally disconnected, it has a connected subset with two points $x<y$. This subset is an interval ({prf:ref}`thm-connected-subsets-line`), so
$[x,y]\subseteq S$. Conversely an interval with more than one point is a connected set ({prf:ref}`thm-connected-subsets-line`), so no totally disconnected set
contains one.

Suppose that $S$ contains no interval with more than one point. Let $x\in S$ and let $U$ be a neighbourhood of $x$ in $\mathbb{R}$. There are real numbers $a<x<b$ with
$[a,b]\subseteq U$. The intervals $[a,x)$ and $(x,b]$ are not contained in $S$, so there are $c\in[a,x)\setminus S$ and $d\in(x,b]\setminus S$. The set
$S\cap(c,d)=S\cap[c,d]$ is clopen in $S$, and it contains $x$ and is contained in $U$.
:::

:::{prf:example} Totally disconnected spaces
:label: ex-totally-disconnected

1. The set $\mathbb{Q}$ of rational numbers is totally disconnected, and so is the set of irrational numbers, since between two real numbers there are rational
   and irrational numbers ({prf:ref}`prop-totally-disconnected-line`). They are not discrete.
1. The one-point compactification of a discrete space is totally separated: two distinct points $x\neq\infty$ and $y$ are separated by the set $\{x\}$, which is
   open and closed. If the discrete space is infinite, its one-point compactification is not discrete, because it is compact.
1. The Cantor set is a compact Hausdorff space that is totally disconnected and has no isolated points
   (Example 26.13 of {cite}`Willard1970`). See [](#sec-perfect-sets).

:::

:::{prf:example} Spaces that separate the three notions
:label: ex-erdos-space

Let $E$ be the set of the sequences $x=(x_n)_{n\in\mathbb{N}}$ of rational numbers with $\|x\|^2=\sum_nx_n^2<\infty$, a subspace of the Hilbert space $\ell^2$. The
space $E$, called *Erdős' example* in Example 6.2.19 of {cite}`Engelking1989`, is totally separated but not zero-dimensional; its dimension is $1$
(Theorem, p. 734 of {cite}`Erdos1940`). If $x\neq y$, say
$x_n<y_n$, there is an irrational number $t$ with $x_n<t<y_n$, and the set of the $z\in E$ with $z_n<t$ is clopen, contains $x$ and does not contain $y$. Suppose that
$E$ is zero-dimensional. Then there is a clopen set $D$ with $0\in D$ and $\|x\|<1$ for every $x\in D$. We define rational numbers $a_0,a_1,\dots$ such that the
sequence $a^{(n)}=(a_0,\dots,a_{n-1},0,0,\dots)$ belongs to $D$ for every $n$ and has a distance at most $1/(n+1)$ from some point of $E\setminus D$ for $n\ge1$. If
$a^{(n)}$ is defined, let $k$ be the least natural number such that the sequence that is obtained from $a^{(n)}$ by changing the coordinate $n$ to $k/(n+2)$ does not
belong to $D$. It exists because $D$ is bounded, and $k\ge1$. Let $a_n=(k-1)/(n+2)$. For every $n$ we have $a_0^2+\dots+a_{n-1}^2=\|a^{(n)}\|^2<1$, so
$a=(a_n)_{n\in\mathbb{N}}$ belongs to $E$, and it is the limit of the sequence $(a^{(n)})$. So $a\in D$, because $D$ is closed, and $a$ is in the closure of $E\setminus D$.
This contradicts the fact that $D$ is open.

The Knaster–Kuratowski fan without its vertex is a subspace of the plane that is totally disconnected but not totally separated
(Problem 6.3.23 of {cite}`Engelking1989`).
:::

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Connected/TotallyDisconnected.lean`, by Kenny Lau, Patrick Massot and Yury
Kudryashov, `Topology/Separation/Regular.lean` and `Topology/Separation/Connected.lean`, by Johannes Hölzl and Mario Carneiro,
`Topology/Order/IntermediateValue.lean`, by Yury Kudryashov, Alistair Tucker and Wen Yang, and other files.
