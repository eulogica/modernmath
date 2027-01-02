(sec-small-inductive-dimension)=
# Small inductive dimension

The small inductive dimension of a topological space is defined by recursion. The empty space has dimension $-1$, and a space has dimension at most $n$ if every point has arbitrarily small open neighbourhoods whose frontiers have dimension at most $n-1$. The nonempty spaces of dimension $0$ are the nonempty zero-dimensional spaces, that is, the nonempty spaces with a base of clopen sets
([](#sec-zero-dimensional-spaces)).

For regular spaces there is a second description, by partitions between points and closed sets ({prf:ref}`prop-ind-regular`). The dimensions of $\mathbb{R}^n$, of the cube $[0,1]^n$, and of the sphere $\mathbb{S}^n$ are at most $n$ ({prf:ref}`prop-ind-euclidean`). For Alexandrov-discrete $T_0$ spaces the dimension is the supremum of the lengths of the chains of the
specialisation order ({prf:ref}`thm-ind-alexandrov-discrete`), and so it agrees with the Krull dimension of [](#sec-noetherian-spaces). In general the two dimensions are different.

The definition is stated here for all topological spaces, and not only for regular spaces or for separable metrisable spaces. The frontier of a set $A$ is denoted by $\partial A$, and subsets of a topological space carry the subspace topology.

:::{prf:definition} Small inductive dimension
:label: def-small-inductive-dimension

For every integer $n\ge-1$ we define by recursion the topological spaces of *small inductive dimension at most* $n$. The empty space is the only space of small inductive dimension at most $-1$. If $n\ge0$, a topological space $X$ has small inductive dimension at most $n$ if for every $x\in X$ and every neighbourhood $V$ of $x$ there is an open set $U$ with $x\in U\subseteq V$ whose
frontier $\partial U$ has small inductive dimension at most $n-1$.

The *small inductive dimension* $\operatorname{ind}X$ of $X$ is the smallest integer $n\ge-1$ such that $X$ has small inductive dimension at most $n$, and it is $\infty$ if there is no such integer.
:::

:::{prf:proposition} First properties
:label: prop-ind-basic

Let $X$ be a topological space.

1. If $X$ has small inductive dimension at most $n$ and $m\ge n$, then $X$ has small inductive dimension at most $m$. So this holds for an integer $n\ge-1$ if and only if $\operatorname{ind}X\le n$.
1. We have $\operatorname{ind}X=-1$ if and only if $X$ is empty.
1. Let $n\ge0$ be an integer. We have $\operatorname{ind}X\le n$ if and only if the topology of $X$ has a base $\mathcal{B}$ with $\operatorname{ind}\partial U\le n-1$ for every $U\in\mathcal{B}$.
1. We have $\operatorname{ind}X\le0$ if and only if $X$ is zero-dimensional.

:::

:::{prf:proof}
(1) We use induction on $n$. The empty space has small inductive dimension at most $m$ for every $m\ge-1$. Let $n\ge0$ and let $U$ be an open set as in the definition for $n$. Its frontier has small inductive dimension at most $n-1$, and hence at most $m-1$ by the induction hypothesis. So the condition for $m$ holds. The second claim follows from the definition of $\operatorname{ind}X$.

(2) This is the case $n=-1$ of the definition.

(3) By (1) the condition in the definition says that the open sets $U$ with $\operatorname{ind}\partial U\le n-1$ form a base ({prf:ref}`prop-topological-basis`(1)). If a set of such open sets is a base, then so is the set of all of them.

(4) By (2) and (3) we have $\operatorname{ind}X\le0$ if and only if the open sets with empty frontier form a base. An open set $U$ has empty frontier if and only if $\overline{U}=U$, that is, if and only if it is clopen.
:::

:::{prf:theorem} Subspaces
:label: thm-ind-subspaces

Let $X$ and $Y$ be topological spaces and $f\colon Y\to X$ an inducing map. Then $\operatorname{ind}Y\le\operatorname{ind}X$. In particular $\operatorname{ind}A\le\operatorname{ind}X$ for every subspace $A$ of $X$, and homeomorphic spaces have the same small inductive dimension.
:::

:::{prf:proof}
We show by induction on $n$ that $\operatorname{ind}X\le n$ implies $\operatorname{ind}Y\le n$. If $n=-1$, then $X$ is empty, and so is $Y$. Let $n\ge0$, $y\in Y$, and let $V$ be a neighbourhood of $y$. By {prf:ref}`prop-embeddings`(1) there is a neighbourhood $W$ of $f(y)$ with $f^{-1}(W)\subseteq V$, and there is an open set $U\subseteq X$ with $f(y)\in U\subseteq W$ and
$\operatorname{ind}\partial U\le n-1$. The set $U'=f^{-1}(U)$ is open, and $y\in U'\subseteq V$. Since $f$ is continuous, $\overline{U'}\subseteq f^{-1}(\overline{U})$. Hence
$$
\partial U'=\overline{U'}\setminus U'\subseteq f^{-1}(\overline{U}\setminus U)=f^{-1}(\partial U).
$$
So $f$ restricts to a map $\partial U'\to\partial U$. This map is inducing by {prf:ref}`prop-embeddings`(2), because its composite with the inclusion of $\partial U$ in $X$ is the composite of the inclusion of $\partial U'$ in $Y$ with $f$. By the induction hypothesis $\operatorname{ind}\partial U'\le n-1$.
:::

:::{prf:proposition} Regular spaces
:label: prop-ind-regular

Let $X$ be a regular space and $n\ge0$ an integer.

1. We have $\operatorname{ind}X\le n$ if and only if for every closed set $F\subseteq X$ and every $x\in X\setminus F$ there are disjoint open sets $U$ and $W$ with $x\in U$, $F\subseteq W$, and $\operatorname{ind}(X\setminus(U\cup W))\le n-1$.
1. If every point of $X$ has a neighbourhood $N$ with $\operatorname{ind}N\le n$, then $\operatorname{ind}X\le n$.

:::

:::{prf:proof}
(1) Suppose that $\operatorname{ind}X\le n$, and let $F$ be closed and $x\in X\setminus F$. By {prf:ref}`thm-regular-criteria` there is an open set $V$ with $x\in V\subseteq\overline{V}\subseteq X\setminus F$, and there is an open set $U$ with $x\in U\subseteq V$ and $\operatorname{ind}\partial U\le n-1$. The set $W=X\setminus\overline{U}$ is open, it contains $F$, and
$X\setminus(U\cup W)=\partial U$.

Conversely, suppose that the condition holds. Let $V$ be a neighbourhood of a point $x$. For the closed set $F=X\setminus\operatorname{int}(V)$ there are $U$ and $W$ as in the condition. Then $x\in U\subseteq X\setminus F\subseteq V$. The set $X\setminus W$ is closed and contains $U$. So $\overline{U}\subseteq X\setminus W$, and $\partial U\subseteq X\setminus(U\cup W)$. By
{prf:ref}`thm-ind-subspaces` we have $\operatorname{ind}\partial U\le n-1$.

(2) Let $V$ be a neighbourhood of a point $x$. By {prf:ref}`thm-ind-subspaces` there is an open neighbourhood $N$ of $x$ with $\operatorname{ind}N\le n$. By {prf:ref}`thm-regular-criteria` there is a closed neighbourhood $C$ of $x$ in $X$ with $C\subseteq V\cap N$. The space $N$ has an open subset $U$ with $x\in U\subseteq C$ such that the frontier of $U$ in $N$ has small inductive
dimension at most $n-1$. The set $U$ is open in $X$. Its closure in $X$ is contained in $C$, and hence in $N$. So the frontier of $U$ in $X$ is equal to its frontier in $N$.
:::

:::{prf:proposition} Connected spaces and Euclidean spaces
:label: prop-ind-euclidean

1. If $X$ is a connected space with an open set different from $\emptyset$ and $X$, then $\operatorname{ind}X\ge1$. In particular this holds for every connected $T_0$ space with more than one point.
1. For every $A\subseteq\mathbb{R}$ we have $\operatorname{ind}A\le1$, and $\operatorname{ind}A=1$ if and only if $A$ contains an interval with more than one point. In particular $\operatorname{ind}\mathbb{R}=\operatorname{ind}[0,1]=1$.
1. For every $n\in\mathbb{N}$ the spaces $\mathbb{R}^n$ and $[0,1]^n$ and the unit sphere $\mathbb{S}^n$ of $\mathbb{R}^{n+1}$ have small inductive dimension at most $n$. The small inductive dimension of the circle $\mathbb{S}^1$ is $1$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-connected-criteria` the only clopen subsets of $X$ are $\emptyset$ and $X$. They do not form a base, and so $\operatorname{ind}X\le0$ is not true by {prf:ref}`prop-ind-basic`(4). In a $T_0$ space with more than one point there is an open set that contains exactly one of two given points.

(2) The bounded open intervals form a base of $\mathbb{R}$, and their frontiers have two points. So the frontiers are discrete spaces, and $\operatorname{ind}\mathbb{R}\le1$ by {prf:ref}`prop-ind-basic`. Hence $\operatorname{ind}A\le1$ by {prf:ref}`thm-ind-subspaces`. If $A$ contains an interval with more than one point, this interval is connected, and $\operatorname{ind}A\ge1$ by (1) and {prf:ref}`thm-ind-subspaces`.
Otherwise $A$ is zero-dimensional by {prf:ref}`prop-totally-disconnected-line`.

(3) We use induction on $n$. The spaces $\mathbb{R}^0$, $[0,1]^0$, and $\mathbb{S}^0$ are finite discrete spaces. Let $n\ge1$. The open balls form a base of $\mathbb{R}^n$, and the frontier of an open ball is homeomorphic to $\mathbb{S}^{n-1}$. So $\operatorname{ind}\mathbb{R}^n\le n$ by the induction hypothesis, and $\operatorname{ind}[0,1]^n\le n$. Let $p\in\mathbb{S}^n$, and let $E$ be the
orthogonal complement of $p$ in $\mathbb{R}^{n+1}$. The orthogonal projection onto $E$ maps the open neighbourhood $\{y\in\mathbb{S}^n:\langle y,p\rangle>0\}$ of $p$ homeomorphically onto the open unit ball of $E$, and the inverse map is $v\mapsto v+\sqrt{1-\lVert v\rVert^2}\,p$. By {prf:ref}`thm-ind-subspaces` this neighbourhood has small inductive dimension at most $\operatorname{ind}\mathbb{R}^n\le n$. The
space $\mathbb{S}^n$ is regular, and so $\operatorname{ind}\mathbb{S}^n\le n$ by {prf:ref}`prop-ind-regular`(2).

The circle is a continuous image of $\mathbb{R}$. So it is connected, and $\operatorname{ind}\mathbb{S}^1\ge1$ by (1).
:::

:::{prf:theorem} Alexandrov-discrete $T_0$ spaces
:label: thm-ind-alexandrov-discrete

Let $X$ be a nonempty Alexandrov-discrete $T_0$ space, with the partial order in which $x\le y$ if and only if $y\rightsquigarrow x$. Then $\operatorname{ind}X$ is the supremum of all $n\in\mathbb{N}$ for which there are $x_0,\dots,x_n\in X$ with $x_0<x_1<\dots<x_n$. So the small inductive dimension of $X$ is equal to its Krull dimension.
:::

:::{prf:proof}
By {prf:ref}`thm-alexandrov-preorders` the relation $\le$ is a partial order, and the topology of $X$ is its upper set topology. Every subspace of $X$ is an Alexandrov-discrete $T_0$ space again, and its order is the restriction of the order of $X$ ({prf:ref}`prop-alexandrov-constructions`(2) and {prf:ref}`prop-specialisation-maps`(2)). For $x\in X$ let $U_x=[x,\to)$. This is the smallest neighbourhood of $x$. By
{prf:ref}`prop-upper-set-topology`(1) its frontier is
$$
\partial U_x=\{y\in X:x\not\le y,\text{ and there is }z\in X\text{ with }x\le z\text{ and }y\le z\}.
$$
The only open set $U$ with $x\in U\subseteq U_x$ is $U_x$. So for $n\ge0$ we have $\operatorname{ind}X\le n$ if and only if $\operatorname{ind}\partial U_x\le n-1$ for every $x\in X$.

We say that a chain $x_0<x_1<\dots<x_n$ has length $n$. We show by induction on $n\ge-1$ that a partially ordered set $X$ with the upper set topology satisfies $\operatorname{ind}X\le n$ if and only if all chains in $X$ have length at most $n$. For $n=-1$ both conditions say that $X$ is empty. Let $n\ge0$.

Suppose that all chains in $X$ have length at most $n$. Let $x\in X$ and let $y_0<\dots<y_k$ be a chain in $\partial U_x$. There is $z\in X$ with $x\le z$ and $y_k\le z$. As $x\not\le y_k$, we have $y_k\neq z$. So $y_0<\dots<y_k<z$ is a chain in $X$, and $k\le n-1$. By the induction hypothesis $\operatorname{ind}\partial U_x\le n-1$. Hence $\operatorname{ind}X\le n$.

Conversely, let $\operatorname{ind}X\le n$, and let $x_0<\dots<x_k$ be a chain in $X$ with $k\ge1$. The points $x_0,\dots,x_{k-1}$ belong to $\partial U_{x_k}$, because they are smaller than $x_k$. By the induction hypothesis $k-1\le n-1$, because $\operatorname{ind}\partial U_{x_k}\le n-1$. So all chains in $X$ have length at most $n$.

This proves the first claim. By {prf:ref}`prop-upper-set-topology-chains`(4) the Krull dimension of $X$ is the same supremum.
:::

:::{prf:example} Spaces that are not Hausdorff spaces
:label: ex-ind-non-hausdorff

1. By {prf:ref}`thm-ind-alexandrov-discrete` the Sierpiński space has small inductive dimension $1$, and so has $\mathbb{Z}$ with the Khalimsky topology of {prf:ref}`ex-khalimsky-topology`. The set $\{0,\dots,n\}$ with the upper set topology has small inductive dimension $n$, and for $\mathbb{N}$ with the upper set topology it is $\infty$.
1. Let $X$ be an infinite set with the cofinite topology. The frontier of an open set $U$ that is different from $\emptyset$ and $X$ is the finite set $X\setminus U$, which is discrete. So $\operatorname{ind}X\le1$. The space $X$ is a connected $T_1$ space, and hence $\operatorname{ind}X=1$ by {prf:ref}`prop-ind-euclidean`(1).
1. The Krull dimension of a nonempty Hausdorff space is $0$ ({prf:ref}`prop-krull-dimension-zero`), but $\operatorname{ind}[0,1]=1$. So the two dimensions are different in general.

:::

% history

According to the notes in Engelking's book, the first definition of a dimension function was given
by Brouwer in 1913, for compact metric spaces. It was inductive as well, and used closed sets that
cut the space between two disjoint closed sets. The small inductive dimension was defined by
Urysohn in 1922, for the subsets of a compact metric space (p. 441 of
{cite}`Urysohn1922Cantoriennes`), and, independently, by Menger in 1923. The notes say that both
papers contain the theorem on subspaces, but the note of Urysohn, which has eight theorems without
proofs, does not state it (pp. 441–442 of {cite}`Urysohn1922Cantoriennes`). Tumarkin and Hurewicz extended the theory from compact metric spaces to separable
metric spaces between 1925 and 1927 (Section 1.1, historical and bibliographic notes of
{cite}`Engelking1978`). Menger's definition is for the subsets of a metric space, and uses the
intersections of a subset with the frontiers of neighbourhoods in the space (pp. 157–158 of
{cite}`Menger1923`). The theorem on subspaces is noted as a consequence of the definition (p. 159 of
{cite}`Menger1923`). The last note of the paper says that its definitions and main results were
deposited with the Academy of Sciences in Vienna in the autumn of 1921, and that the theory of
Urysohn, announced without proofs in September 1922, agrees with it in essentials (p. 160, note 13
of {cite}`Menger1923`).

The dimension is also called the Menger–Urysohn dimension, and it is
usually defined for regular spaces only (Definition 1.1.1 of {cite}`Engelking1978`). The book of
Hurewicz and Wallman, first published in 1941, treats separable metric spaces (Chapter III of
{cite}`HurewiczWallman1948`).

The fundamental theorem of dimension theory states that $\operatorname{ind}\mathbb{R}^n=n$ for
every $n$. By {prf:ref}`prop-ind-euclidean` only the inequality $\operatorname{ind}\mathbb{R}^n\ge
n$ has to be shown, and it is much more difficult than the other one (Theorem 1.8.2 of
{cite}`Engelking1978`); (Theorem IV 1 of {cite}`HurewiczWallman1948`). It also gives the dimension
of the cube and of the sphere (Corollary 1.8.3 of {cite}`Engelking1978`). The small inductive
dimension of Alexandrov-discrete spaces was studied by Wiederhold and Wilson for applications to
digital images. They called it the Alexandrov dimension, defined it by the frontiers of the
smallest neighbourhoods of the points, and proved in 1993 that it is given by the lengths of
chains (Definition 1, p. 15, and Proposition 6, p. 19 of {cite}`WiederholdWilson1993`). In 1996
they showed that it is also equal to a Krull dimension that is
defined by lattices of closed sets, and not by chains of irreducible closed sets as on
[](#sec-noetherian-spaces) (Sections 1 to 3 of {cite}`WiederholdWilson1996`).

% formalisation-note

The small inductive dimension is formalised in Mathlib, in the files `Classes.lean` and `Functions.lean` (by Fernando Chu, Andrew Yang, and Felix Pernegger) of the folder `Topology/InductiveDimension`. They contain the definition, the characterisation of zero-dimensional spaces, and the theorem on subspaces. The other results on this page are not in Mathlib.
