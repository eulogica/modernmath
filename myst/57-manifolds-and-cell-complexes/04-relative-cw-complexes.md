(sec-relative-cw-complexes)=
# Relative CW complexes

A CW complex is a space that is partitioned into cells, which are open discs of various dimensions, and every cell is attached along its boundary to finitely many cells of smaller dimensions ({prf:ref}`def-cw-complex`). A relative CW complex contains in addition a closed subspace, its base, that is not divided into cells. It can be any Hausdorff space. Relative CW complexes arise if one starts with a space that is not a CW complex and attaches cells to it, and proofs by induction on the skeletons of a CW complex often use the pairs of two successive skeletons.

This page describes the closures of the cells and the topology ({prf:ref}`prop-cw-closed-cells`), the compact subsets ({prf:ref}`prop-cw-compact-subsets`), subcomplexes ({prf:ref}`prop-cw-subcomplexes`), and the skeletons ({prf:ref}`prop-cw-skeletons`). If there are only finitely many cells, the finiteness in the condition (b) of the definition and the condition (c) hold automatically ({prf:ref}`prop-finite-cw-complexes`). The cells of dimension $0$ and $1$ of a CW complex are the vertices and the edges of a multigraph ({prf:ref}`def-one-skeleton-multigraph`). The last theorem says that a relative CW complex with the base $A$ is the same as a space that is obtained from $A$ by attaching points, then intervals, then discs of dimension $2$, and so on ({prf:ref}`thm-cw-decomposition`).

The disc $D^n$ is the set of all $x\in\mathbb{R}^n$ with $\|x\|\le1$, the sphere $S^{n-1}$ is the set of all $x$ with $\|x\|=1$, and we write $E^n=D^n\setminus S^{n-1}$ for the open disc. So $D^0=E^0$ is a point, and $S^{-1}$ is empty.

## Cells and the topology

:::{prf:definition} Relative CW complex
:label: def-relative-cw-complex

Let $X$ be a Hausdorff space and $A\subseteq X$ a closed set. The pair $(X,A)$ is a *relative CW complex* with the *base* $A$ if the set $X\setminus A$ is partitioned into subsets, called *cells*, and every cell $e$ has a *dimension* $n\ge0$ and a *characteristic map*, a continuous map $\Phi_e\colon D^n\to X$, such that the following holds.

- (a) For every cell $e$ of dimension $n$ the map $\Phi_e$ restricts to a homeomorphism from $E^n$ onto $e$.
- (b) For every cell $e$ of dimension $n$ the set $\Phi_e(S^{n-1})$ is contained in the union of $A$ and of finitely many cells of dimension less than $n$.
- (c) A set $F\subseteq X$ is closed if $F\cap A$ is closed and $\Phi_e^{-1}(F)$ is closed for every cell $e$.

A cell of dimension $n$ is called an *$n$-cell*. The closure $\overline e$ of a cell $e$ in $X$ is called a *closed cell*, and $\partial e=\overline e\setminus e$ is the *frontier* of $e$. For $n\ge-1$ the *$n$-skeleton* $X_n$ is the union of $A$ and of all cells of dimension at most $n$. So $X_{-1}=A$.
:::

For $A=\varnothing$ the conditions are those of {prf:ref}`def-cw-complex`. So a CW complex $X$ is the same as a relative CW complex $(X,\varnothing)$, and all statements of this page about relative CW complexes apply to CW complexes. {prf:ref}`prop-cw-compact-subsets` and {prf:ref}`prop-cw-subcomplexes` extend parts of {prf:ref}`prop-cw-basic` to relative CW complexes. The cells are the sets $e$, which need not be open in $X$. The finiteness in the condition (b) is called *closure finiteness*, and one says that $X$ has the *weak topology* if (c) holds. The letters C and W in the name of CW complexes stand for these two conditions.

:::{prf:proposition} Closed cells and closed sets
:label: prop-cw-closed-cells

Let $(X,A)$ be a relative CW complex.

1. Let $e$ be a cell of dimension $n$. Then $\overline e=\Phi_e(D^n)$ and $\partial e=\Phi_e(S^{n-1})$. These sets are compact, and $\partial e\subseteq X_{n-1}$. If $n=0$, then $e=\overline e$ is a point. If $n=1$, then $\partial e=\{\Phi_e(-1),\Phi_e(1)\}$.
1. A set $F\subseteq X$ is closed if and only if $F\cap A$ and all sets $F\cap\overline e$, where $e$ is a cell, are closed.
1. Let $F\subseteq X$ be a set such that $F\cap A$ is closed and such that for every cell $e$ of positive dimension at least one of the sets $F\cap e$ and $F\cap\overline e$ is closed in $X$. Then $F$ is closed.
1. The interior of $A$ in $X$ is disjoint from all closed cells.

:::

:::{prf:proof}
(1) The set $\Phi_e(D^n)$ is compact ({prf:ref}`prop-compact-sets`(3)), so it is closed ({prf:ref}`thm-compact-sets-hausdorff`), and it contains $e=\Phi_e(E^n)$. Hence $\overline e\subseteq\Phi_e(D^n)$. Since $E^n$ is dense in $D^n$ and $\Phi_e$ is continuous, $\Phi_e(D^n)\subseteq\overline e$. By (b) the compact set $\Phi_e(S^{n-1})$ is contained in $X_{n-1}$, which is disjoint from $e$. Since $\overline e=e\cup\Phi_e(S^{n-1})$, we get $\partial e=\Phi_e(S^{n-1})$. The last two assertions are the cases $E^0=D^0$ and $S^0=\{-1,1\}$.

(2) If $F$ is closed, so are the intersections with the closed sets $A$ and $\overline e$. Conversely, if these are closed, then $\Phi_e^{-1}(F)=\Phi_e^{-1}(F\cap\overline e)$ is closed for every cell $e$, and $F$ is closed by (c).

(3) By (2) it suffices to show that $F\cap\overline e$ is closed for every cell $e$. We use induction on the dimension $n$ of $e$. For $n=0$ the set $\overline e$ is a point. Let $n>0$, and suppose that the assertion holds for all cells of smaller dimension. We may assume that $F\cap e$ is closed. By (b) there are cells $e_1,\dots,e_r$ of dimension less than $n$ with $\partial e\subseteq A\cup e_1\cup\dots\cup e_r$. So
$$
F\cap\partial e=\partial e\cap\bigl((F\cap A)\cup(F\cap\overline{e_1})\cup\dots\cup(F\cap\overline{e_r})\bigr)
$$
is closed, and so is $F\cap\overline e=(F\cap e)\cup(F\cap\partial e)$.

(4) The interior of $A$ is an open set that is disjoint from every cell $e$, so it is disjoint from $\overline e$.
:::

By part (2) the topology of $X$ is coherent with the set whose elements are $A$ and the closed cells ({prf:ref}`def-coherent-topology`). So a map from $X$ to a topological space is continuous if and only if its restrictions to $A$ and to the closed cells are continuous ({prf:ref}`prop-coherent-criteria`). Part (3) is often applied to sets $F$ that meet only some of the cells. If $F\cap e$ is empty, nothing has to be checked for the cell $e$.

:::{prf:proposition} Compact subsets
:label: prop-cw-compact-subsets

Let $(X,A)$ be a relative CW complex. Every compact subset of $X$ meets only finitely many cells. The space $X$ is compact if and only if $A$ is compact and there are only finitely many cells.
:::

:::{prf:proof}
Let $C\subseteq X$ be compact, and let $Z$ be a set that contains exactly one point of $C\cap e$ for every cell $e$ that meets $C$, and no other points. Let $S\subseteq Z$. Then $S\cap A=\varnothing$, and $S\cap e$ has at most one point for every cell $e$. So $S$ is closed by {prf:ref}`prop-cw-closed-cells`(3). Hence all subsets of $Z$ are closed in $X$, and $Z$ is a closed subset of $C$ whose subspace topology is discrete. Since $C$ is compact, $Z$ is compact and hence finite ({prf:ref}`prop-compact-sets`(2) and (6)).

If $X$ is compact, then its closed subset $A$ is compact, and there are only finitely many cells by the first part. Conversely $X$ is the union of $A$ and of the closed cells, which are compact by {prf:ref}`prop-cw-closed-cells`(1).
:::

## Subcomplexes and skeletons

:::{prf:definition} Subcomplex
:label: def-relative-cw-subcomplex

Let $(X,A)$ be a relative CW complex. A *subcomplex* of $(X,A)$ is a subset $Y$ of $X$ that is the union of $A$ and of a set of cells, such that $\overline e\subseteq Y$ for every cell $e\subseteq Y$.
:::

The union and the intersection of a nonempty family of subcomplexes are subcomplexes.

:::{prf:proposition} Characterisation of subcomplexes
:label: prop-cw-subcomplexes

Let $(X,A)$ be a relative CW complex, let $\mathcal{E}$ be a set of cells, and let $Y$ be the union of $A$ and of the cells in $\mathcal{E}$. Then every cell that meets $Y$ belongs to $\mathcal{E}$, and the following are equivalent.

- (a) The set $Y$ is a subcomplex of $(X,A)$.
- (b) The set $Y$ is closed in $X$.
- (c) The pair $(Y,A)$, where $Y$ has the subspace topology, is a relative CW complex whose cells are the elements of $\mathcal{E}$, with the same dimensions and the same characteristic maps as in $X$.

:::

:::{prf:proof}
The first assertion holds because $A$ and the cells are pairwise disjoint.

(a) implies (b): we have $Y\cap A=A$. For a cell $e$ either $e\in\mathcal{E}$ and $Y\cap\overline e=\overline e$, or $Y\cap e=\varnothing$. So $Y$ is closed by {prf:ref}`prop-cw-closed-cells`(3).

(b) implies (a): if $e\subseteq Y$, then $\overline e\subseteq Y$.

(a) and (b) imply (c): the space $Y$ is Hausdorff, $A$ is closed in $Y$, and $\Phi_e$ is a map to $\overline e\subseteq Y$ for $e\in\mathcal{E}$. The condition (a) of {prf:ref}`def-relative-cw-complex` is clear. If $e\in\mathcal{E}$ and $\partial e\subseteq A\cup e_1\cup\dots\cup e_r$ as in (b) of {prf:ref}`def-relative-cw-complex`, then $\partial e\subseteq Y$ is contained in the union of $A$ and of those cells $e_i$ that meet $Y$, and they belong to $\mathcal{E}$. Let $F\subseteq Y$ be a set such that $F\cap A$ and $\Phi_e^{-1}(F)$ are closed for all $e\in\mathcal{E}$. Then $F\cap\overline e=\Phi_e(\Phi_e^{-1}(F))$ is compact for $e\in\mathcal{E}$, so it is closed ({prf:ref}`thm-compact-sets-hausdorff`). For all other cells $e$ the set $F\cap e$ is empty. So $F$ is closed in $X$ by {prf:ref}`prop-cw-closed-cells`(3), and hence in $Y$.

(c) implies (a): let $e$ be a cell with $e\subseteq Y$. Then $e\in\mathcal{E}$, and $\Phi_e$ is a map from a disc $D^n$ to $Y$. So $\overline e=\Phi_e(D^n)\subseteq Y$ by {prf:ref}`prop-cw-closed-cells`(1).
:::

:::{prf:proposition} Skeletons
:label: prop-cw-skeletons

Let $(X,A)$ be a relative CW complex and $n\ge0$.

1. The skeletons are subcomplexes, $A=X_{-1}\subseteq X_0\subseteq X_1\subseteq\cdots$, and their union is $X$.
1. The skeleton $X_n$ is the union of $X_{n-1}$ and of the closed cells $\overline e$ of all $n$-cells $e$.
1. If $e$ is a cell of dimension greater than $n$, then $X_n\cap e=\varnothing$ and $X_n\cap\overline e=X_n\cap\partial e$.
1. The union of all $0$-cells is a closed subset of $X$, and its subspace topology is discrete.

:::

:::{prf:proof}
If $e$ is a cell of dimension $m\le n$, then $\overline e=e\cup\partial e$ and $\partial e\subseteq X_{m-1}\subseteq X_n$ by {prf:ref}`prop-cw-closed-cells`(1). So $X_n$ is a subcomplex. This proves (1) and (2). A cell $e$ of dimension greater than $n$ is disjoint from $A$ and from all cells of dimension at most $n$, and (3) follows. A set of points that are $0$-cells is disjoint from $A$ and from the cells of positive dimension. So it is closed by {prf:ref}`prop-cw-closed-cells`(3), and this proves (4).
:::

:::{prf:definition} Finite complexes
:label: def-finite-cw-complex

A relative CW complex is *finite* if it has only finitely many cells. It is *of finite type* if for every $n\ge0$ it has only finitely many cells of dimension $n$. It is *finite-dimensional* if there is an $N$ such that all its cells have dimension at most $N$.
:::

:::{prf:proposition} Finite complexes
:label: prop-finite-cw-complexes

1. A relative CW complex is finite if and only if it is of finite type and finite-dimensional.
1. If $(X,A)$ is a finite relative CW complex and $Y$ is a subcomplex, then the relative CW complex $(Y,A)$ of {prf:ref}`prop-cw-subcomplexes` is finite. The same holds for finite type and for finite dimension.
1. Let $X$ be a Hausdorff space and $A\subseteq X$ a closed set. Let $X\setminus A$ be partitioned into cells with dimensions and characteristic maps that satisfy the condition (a) of {prf:ref}`def-relative-cw-complex`, and let $\Phi_e(S^{n-1})$ be contained in the union of $A$ and of the cells of dimension less than $n$ for every $n\ge0$ and every $n$-cell $e$. If for every $n$ there are only finitely many $n$-cells, then the condition (b) holds. If there are only finitely many cells, then (b) and (c) hold, and $(X,A)$ is a finite relative CW complex.

:::

:::{prf:proof}
(1) and (2) are clear, since the cells of $(Y,A)$ are cells of $(X,A)$ with the same dimensions.

(3) If there are finitely many cells of every dimension, there are only finitely many cells of dimension less than $n$, and (b) follows. Let the number of cells be finite, and let $F\subseteq X$ be a set such that $F\cap A$ and all sets $\Phi_e^{-1}(F)$ are closed. The sets $\Phi_e(\Phi_e^{-1}(F))\subseteq F$ are compact, so they are closed ({prf:ref}`thm-compact-sets-hausdorff`). The set $F$ is the union of these finitely many sets and of $F\cap A$, because the images of the characteristic maps contain the cells. So $F$ is closed.
:::

:::{prf:example}
:label: ex-relative-cw-complexes

1. Every discrete space is a CW complex whose cells are its points, all of dimension $0$. Conversely, a CW complex without cells of positive dimension is a discrete space by {prf:ref}`prop-cw-skeletons`(4).
1. The pair $(D^n,S^{n-1})$ is a relative CW complex. It has one cell, the open disc $E^n$, whose characteristic map is the identity map of $D^n$. For every Hausdorff space $X$ the pair $(X,X)$ is a relative CW complex without cells.
1. Let $Y$ be a subcomplex of a relative CW complex $(X,A)$. Then $(X,Y)$ is a relative CW complex, whose cells are the cells of $(X,A)$ that are not contained in $Y$. Indeed the set $Y$ is closed by {prf:ref}`prop-cw-subcomplexes`, and the conditions (a) and (b) hold because $A$ and the cells contained in $Y$ are subsets of $Y$. For the condition (c) let $F\subseteq X$ be a set such that $F\cap Y$ is closed and $\Phi_e^{-1}(F)$ is closed for all these cells. The sets $F\cap A$ and $F\cap\overline e$ for the cells $e\subseteq Y$ are closed, because they are intersections of $F\cap Y$ with closed sets. For the other cells $F\cap\overline e=\Phi_e(\Phi_e^{-1}(F))$ is compact and hence closed ({prf:ref}`thm-compact-sets-hausdorff`). So $F$ is closed by {prf:ref}`prop-cw-closed-cells`(2). In particular $(X,X_n)$ is a relative CW complex for every $n\ge-1$.
1. The conditions (b) and (c) are independent of each other. The disc $D^2$ is the union of the open disc $E^2$ and of the points of $S^1$. If we take $E^2$ as a cell of dimension $2$, with the identity map as its characteristic map, and the points of $S^1$ as cells of dimension $0$, then (a) and (c) hold for $A=\varnothing$, but (b) does not. If we divide $S^1$ into its points, then (a) and (b) hold, but (c) does not, since every subset of $S^1$ would have to be closed.

:::

## The 1-skeleton of a CW complex as a multigraph

A CW complex whose cells have dimension at most $1$ is often called a graph. Its topology is determined by a combinatorial object, a multigraph, which records for every $1$-cell the two $0$-cells, or the only one, in its frontier.

:::{prf:definition} Multigraph of a CW complex
:label: def-one-skeleton-multigraph

Let $K$ be a CW complex. By {prf:ref}`prop-cw-closed-cells`(1) the frontier of a $1$-cell $e$ is the set $\{\Phi_e(-1),\Phi_e(1)\}\subseteq K_0$, so it consists of one or two $0$-cells. The *multigraph* $G(K)$ of $K$ has the $0$-cells of $K$ as its vertices and the $1$-cells of $K$ as its edges, and the ends of an edge $e$ are the $0$-cells that are contained in $\partial e$.
:::

:::{prf:proposition} Properties of the multigraph
:label: prop-one-skeleton-multigraph

Let $K$ be a CW complex and $G(K)$ its multigraph.

1. A $1$-cell $e$ joins the $0$-cells $x$ and $y$ in $G(K)$ if and only if $\partial e=x\cup y$. So $x$ and $y$ are adjacent if and only if there is a $1$-cell $e$ with $\partial e=x\cup y$.
1. A $1$-cell $e$ is a loop of $G(K)$ if and only if $\partial e$ is a point, that is, if and only if $\Phi_e(-1)=\Phi_e(1)$.
1. Let $V$ be a set of $0$-cells and $E$ a set of $1$-cells of $K$. The union of the cells in $V$ and $E$ is a subcomplex of $K$ if and only if there is a subgraph of $G(K)$ with the vertices $V$ and the edges $E$.

:::

:::{prf:proof}
(1) and (2) follow from the definition, since $0$-cells are points and different $0$-cells are disjoint. In (3) the union is a subcomplex if and only if $\partial e$ is contained in it for every $e\in E$, because $\overline e=e\cup\partial e$ ({prf:ref}`prop-cw-closed-cells`(1)). Since $\partial e$ consists of $0$-cells, this means that the ends of all edges in $E$ belong to $V$.
:::

## Attaching cells

:::{prf:definition} Attaching cells, CW decomposition
:label: def-cw-decomposition

Let $Y$ be a topological space, $B\subseteq Y$ a closed subspace, and $n\ge0$. The space $Y$ *is obtained from $B$ by attaching $n$-cells* if there is a family $(\Phi_j)_{j\in J}$ of continuous maps $\Phi_j\colon D^n\to Y$ with $\Phi_j(S^{n-1})\subseteq B$ such that the following holds.

- (a) For every $y\in Y\setminus B$ there is exactly one pair $(j,x)$ with $j\in J$ and $x\in E^n$ such that $\Phi_j(x)=y$, and $\Phi_j(E^n)\subseteq Y\setminus B$ for all $j\in J$.
- (b) Let $Q$ be the sum of the space $B$ and of the discs $D^n_j=D^n$ for $j\in J$. The map $q\colon Q\to Y$ that is the inclusion on $B$ and $\Phi_j$ on $D^n_j$ is a quotient map.

The maps $\varphi_j\colon S^{n-1}\to B$, $s\mapsto\Phi_j(s)$, are the *attaching maps*, and the $\Phi_j$ are the *characteristic maps*.

Let $X$ be a topological space and $A\subseteq X$ a subspace. A *CW decomposition* of $(X,A)$ is a sequence $A=X_{-1}\subseteq X_0\subseteq X_1\subseteq\cdots$ of subspaces of $X$ with union $X$ such that for every $n\ge0$ the space $X_n$ is obtained from $X_{n-1}$ by attaching $n$-cells, and such that the topology of $X$ is coherent with the set of these subspaces.
:::

If $Y$ is obtained from $B$ by attaching $n$-cells, then $Y$ is the quotient space of $Q$ in which every point $s\in S^{n-1}\subseteq D^n_j$ is identified with $\varphi_j(s)\in B$. Conversely, for every space $B$ and every family of continuous maps $\varphi_j\colon S^{n-1}\to B$ this quotient space is obtained from $B$ by attaching $n$-cells. Indeed the map from $B$ to it is injective, and it maps every closed set $F\subseteq B$ onto a closed set, since the inverse image of the image of $F$ in $Q$ consists of $F$ and of the closed sets $\varphi_j^{-1}(F)\subseteq D^n_j$. The set $J$ may be empty, and then $Y=B$. To attach $0$-cells means to add isolated points. By {prf:ref}`prop-coherent-criteria` the last condition in the definition says that a set $F\subseteq X$ is closed if $F\cap X_n$ is closed in $X_n$ for every $n$.

:::{prf:theorem} CW complexes and the attaching of cells
:label: thm-cw-decomposition

1. Let $(X,A)$ be a relative CW complex. Its skeletons $X_n$ form a CW decomposition of $(X,A)$, and $X_n$ is obtained from $X_{n-1}$ by attaching $n$-cells with the characteristic maps $\Phi_e$ of all $n$-cells $e$.
1. Let $(X_n)_{n\ge-1}$ be a CW decomposition of a pair $(X,A)$, where $A$ is a Hausdorff space. Then $X$ is a Hausdorff space, and $(X,A)$ is a relative CW complex with the $n$-skeletons $X_n$. Its $n$-cells are the sets $\Phi(E^n)$ for the characteristic maps $\Phi\colon D^n\to X_n$ of the CW decomposition, and these $\Phi$ are the characteristic maps of the cells.

:::

:::{prf:proof}
(1) The set $X_{n-1}$ is closed in $X$ ({prf:ref}`prop-cw-skeletons`(1) and {prf:ref}`prop-cw-subcomplexes`). It contains $\Phi_e(S^{n-1})$ for all $n$-cells $e$, and $X_n\setminus X_{n-1}$ is the union of the disjoint sets $e=\Phi_e(E^n)$. Let $q\colon Q\to X_n$ be the map of {prf:ref}`def-cw-decomposition`(b). It is continuous and surjective. Let $F\subseteq X_n$ be a set for which $q^{-1}(F)$ is closed. Then $F\cap X_{n-1}$ is closed, and $\Phi_e^{-1}(F)$ is closed for every $n$-cell $e$. The sets $F\cap A$ and $F\cap\overline e$ for the cells $e$ of dimension less than $n$ are intersections of $F\cap X_{n-1}$ with closed sets. For an $n$-cell $e$ the set $F\cap\overline e=\Phi_e(\Phi_e^{-1}(F))$ is compact and hence closed ({prf:ref}`thm-compact-sets-hausdorff`), and for a cell $e$ of dimension greater than $n$ the set $F\cap e$ is empty. So $F$ is closed by {prf:ref}`prop-cw-closed-cells`(3). Hence $q$ is a quotient map ({prf:ref}`prop-quotient-maps`).

Let $F\subseteq X$ be a set such that $F\cap X_n$ is closed for every $n$. Then $F\cap A$ is closed, and for a cell $e$ of dimension $n$ the set $F\cap\overline e=(F\cap X_n)\cap\overline e$ is closed. So $F$ is closed by {prf:ref}`prop-cw-closed-cells`(2). Hence the topology of $X$ is coherent with the set of the skeletons ({prf:ref}`prop-coherent-criteria`).

(2) For $n\ge0$ let $\Phi_j$ with $j\in J_n$ be the characteristic maps of $X_n$, and let $q_n\colon Q_n\to X_n$ be the quotient map of {prf:ref}`def-cw-decomposition`(b). Since $X_{m}$ is closed in $X_{m+1}$ for every $m$, it is closed in $X_n$ for all $n\ge m$, and so it is closed in $X$. We use the following remark. Let $F\subseteq X$ be a set. If $F\cap A$ is closed in $A$ and $\Phi_j^{-1}(F)$ is closed in $D^n$ for all $n\ge0$ and $j\in J_n$, then $F$ is closed in $X$. Indeed, if $F\cap X_{n-1}$ is closed in $X_{n-1}$, then $q_n^{-1}(F\cap X_n)$ is closed, and $F\cap X_n$ is closed in $X_n$. By induction this holds for all $n$, and so $F$ is closed.

The sets $e_j=\Phi_j(E^n)$ form a partition of $X\setminus A$. If $V\subseteq E^n$ is open, then the inverse image of $\Phi_j(V)$ under $q_n$ is the subset $V$ of the disc with the index $j$. So $\Phi_j(V)$ is open in $X_n$, and $\Phi_j$ restricts to a homeomorphism from $E^n$ onto $e_j$. This is the condition (a) of {prf:ref}`def-relative-cw-complex`, and (c) is the remark above.

We show that every compact set $C\subseteq X$ meets only finitely many of the sets $e_j$. Let $Z$ be a set that contains exactly one point of $C\cap e_j$ for every $j$ with $C\cap e_j\ne\varnothing$, and no other points, and let $S\subseteq Z$. Then $S\cap A=\varnothing$. Suppose that $S\cap X_{n-1}$ is closed in $X_{n-1}$. For $j\in J_n$ the set $\Phi_j^{-1}(S)$ is the union of the closed set $\varphi_j^{-1}(S\cap X_{n-1})$ and of at most one point of $E^n$. So $q_n^{-1}(S\cap X_n)$ is closed, and $S\cap X_n$ is closed in $X_n$. By induction this holds for all $n$, and $S$ is closed in $X$. So $Z$ is a closed subset of $C$ whose subspace topology is discrete, and $Z$ is finite ({prf:ref}`prop-compact-sets`(2) and (6)). For $C=\Phi_j(S^{n-1})\subseteq X_{n-1}$ this gives the condition (b) of {prf:ref}`def-relative-cw-complex`.

It remains to show that $X$ is a Hausdorff space. Let $n\ge0$, and let $U$ be an open subset of $X_{n-1}$. Let $U'\subseteq X_n$ be the union of $U$ and of the sets $\Phi_j(\{ts:s\in S^{n-1},\ \varphi_j(s)\in U,\ \tfrac12<t\le1\})$ for all $j\in J_n$. The inverse image of $U'$ under $q_n$ is the union of $U$ and of the open subsets $\{ts:s\in S^{n-1},\ \varphi_j(s)\in U,\ \tfrac12<t\le1\}$ of the discs. So $U'$ is open in $X_n$, and $U'\cap X_{n-1}=U$. If $V$ is another open subset of $X_{n-1}$ and $U\cap V=\varnothing$, then $U'\cap V'=\varnothing$. We repeat the construction and obtain from an open subset $U$ of $X_n$, where $n\ge-1$, a sequence $U\subseteq U'\subseteq U''\subseteq\cdots$ of open subsets of $X_n$, $X_{n+1}$, $X_{n+2}$, and so on. The union of this sequence is an open subset of $X$, because its intersection with every $X_m$ is open in $X_m$. Disjoint open subsets of $X_n$ give disjoint open subsets of $X$.

So it suffices to show that any two different points $x$ and $y$ of $X$ have disjoint neighbourhoods in some $X_n$. Let $n$ be the smallest number with $x,y\in X_n$. If $n=-1$, we use that $A$ is a Hausdorff space. Let $n\ge0$. We may assume that $x\notin X_{n-1}$, so that $x=\Phi_j(u)$ with $j\in J_n$ and $u\in E^n$. If $y$ belongs to $e_j$, then $x$ and $y$ have disjoint neighbourhoods in $e_j$, which is open in $X_n$ and homeomorphic to $E^n$. If $y\notin e_j$, we choose $r$ with $\|u\|<r<1$. The set $\Phi_j(\{z:\|z\|\le r\})$ is closed in $X_n$, since its inverse image under $q_n$ is a closed ball in one of the discs. Its complement in $X_n$ and the open set $\Phi_j(\{z:\|z\|<r\})$ are disjoint neighbourhoods of $y$ and $x$.
:::

For $A=\varnothing$ the theorem says that CW complexes are the spaces that are obtained from the empty space by attaching cells of dimension $0$, $1$, $2$, and so on. The Hausdorff property does not have to be required in this description. The first part of {prf:ref}`thm-cw-attaching` is a consequence. If $K'$ is obtained from a CW complex $K$ by attaching $n$-cells along maps $S^{n-1}\to K_{n-1}$, then the sets $K_m$ for $m<n$ and the unions of $K_m$ with the new cells for $m\ge n$ form a CW decomposition of $(K',\varnothing)$. If $P_0\subseteq P_1\subseteq\cdots$ are CW complexes such that every one is a subcomplex of the next one, then the unions $\bigcup_i(P_i)_n$ of their $n$-skeletons for $n\ge-1$ form a CW decomposition of $(\bigcup_iP_i,\varnothing)$.

% history

CW complexes were introduced by J. H. C. Whitehead in the first part of his paper on combinatorial
homotopy, which grew out of an address of 1946 and appeared in 1949. A cell complex is there a
Hausdorff space with a partition into cells and characteristic maps, and a CW complex is one that
is closure finite and has the weak topology. Whitehead explains that he does not want to restrict
himself to finite complexes, because he wants to include open manifolds and infinite covering
complexes, nor to locally finite ones, because mapping cylinders of infinite complexes would then
cause difficulties. The paper contains the two examples that show that the two conditions are
independent, the topology of subcomplexes, and the fact that compact sets are contained in finite
subcomplexes (Introduction and Sections 4 and 5 of {cite}`Whitehead1949`). According to a footnote
the use of these complexes had been suggested in a paper of 1941, where they are called membrane
complexes (Section 4 of {cite}`Whitehead1949`).

Textbooks use both descriptions of {prf:ref}`thm-cw-decomposition`. Jänich's introduction starts
from the partition into cells, and the equivalent conditions for a subcomplex are taken from there
(Chapter VII of {cite}`Janich1984`). Hatcher and the monograph of Fritsch and Piccinini construct
a complex by attaching cells and derive the other description (Appendix of {cite}`Hatcher2002`;
Sections 1.2 and 1.6 of {cite}`FritschPiccinini1990`). Tom Dieck uses the name Whitehead complex
for the spaces with a partition into cells and the name CW complex for the spaces with a CW
decomposition. He treats relative CW complexes by means of CW decompositions (Sections 8.2 and 8.3
of {cite}`tomDieck2008`). The proof given here that $X$ is a Hausdorff space enlarges open sets
radially from one skeleton to the next. Whitehead's proof that CW complexes are normal uses the
same idea (Section 5 of {cite}`Whitehead1949`).

% formalisation-note

The definition by cells and characteristic maps is formalised in Mathlib by Floris van Doorn and Hannah Scholz, in the files `Basic.lean`, `Finite.lean`, and `Subcomplex.lean` of the folder `Topology/CWComplex/Classical`. There a relative CW complex is a subset of a topological space $X$, and its base is closed in $X$. The space $X$ need not be a Hausdorff space in the definition. If it is one, then the subset is closed. The characteristic maps are defined on cubes, the unit balls of $\mathbb{R}^n$ for the maximum norm. The multigraph of a CW complex is in the file `Graph.lean` of the same folder, by Jun Kwon. The description by attaching cells is in the file `Topology/CWComplex/Abstract/Basic.lean` by Jiazhen Xia, Elliot Dean Young, and Joël Riou. The equivalence of the two definitions, {prf:ref}`thm-cw-decomposition`, is not in Mathlib. The same holds for {prf:ref}`prop-cw-compact-subsets`, the implication from (c) to (b) in {prf:ref}`prop-cw-subcomplexes`, {prf:ref}`prop-cw-skeletons`(4), {prf:ref}`prop-one-skeleton-multigraph`(3), and {prf:ref}`ex-relative-cw-complexes` except for the discrete spaces in its first part.
