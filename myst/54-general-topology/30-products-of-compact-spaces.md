(sec-products-of-compact-spaces)=
# Products of compact spaces

Tychonoff's theorem says that every product of compact spaces is compact, for the product
topology and for families of any size ({prf:ref}`thm-tychonoff`). For two factors there is
also the tube lemma: every neighbourhood of a product $A\times B$ of compact sets contains a
product of neighbourhoods of $A$ and of $B$ ({prf:ref}`thm-tube-lemma`). A space $X$ is
compact if and only if the projection of $X\times Y$ onto $Y$ is a closed map for every space
$Y$ ({prf:ref}`thm-closed-projection`). It follows that a map into a compact space is
continuous if its graph is closed ({prf:ref}`prop-closed-graph`).

Compact spaces are those of [](#sec-compact-spaces); they need not be Hausdorff
spaces.

:::{prf:theorem} Tube lemma
:label: thm-tube-lemma

Let $X$ and $Y$ be topological spaces, $A\subseteq X$ and $B\subseteq Y$ compact sets, and
$W\subseteq X\times Y$ a neighbourhood of $A\times B$. Then there are open sets $U\supseteq A$
of $X$ and $V\supseteq B$ of $Y$ with $U\times V\subseteq W$. In particular,
if $W$ is a neighbourhood of $\{x\}\times B$ for a point $x\in X$, there is a neighbourhood $U$
of $x$ with $U\times B\subseteq W$.
:::

:::{prf:proof}
Let $x\in A$. For every $y\in B$ there are open sets $P_y\ni x$ and $Q_y\ni y$ with
$P_y\times Q_y\subseteq W$ ({prf:ref}`prop-product-topology`). Since $B$ is compact, there
is a finite set $E\subseteq B$ with $B\subseteq\bigcup_{y\in E}Q_y$. The sets
$U_x=\bigcap_{y\in E}P_y$ and $V_x=\bigcup_{y\in E}Q_y$ are open, $x\in U_x$, $B\subseteq V_x$,
and $U_x\times V_x\subseteq W$. Since $A$ is compact, there is a finite set $D\subseteq A$ with
$A\subseteq\bigcup_{x\in D}U_x$. Put $U=\bigcup_{x\in D}U_x$ and $V=\bigcap_{x\in D}V_x$. These
sets are open, they contain $A$ and $B$, and $U\times V\subseteq W$. The last assertion is the
case $A=\{x\}$, since $\{x\}$ is compact ({prf:ref}`prop-compact-sets`).
:::

:::{prf:theorem} Tychonoff's theorem
:label: thm-tychonoff

Let $(X_i)_{i\in I}$ be a family of topological spaces and $A_i\subseteq X_i$ for every
$i\in I$.

1. If every $A_i$ is compact, then $\prod_{i\in I}A_i$ is a compact subset of
   $\prod_{i\in I}X_i$. In particular every product of compact spaces is a compact space.
1. If $\prod_{i\in I}A_i$ is compact and nonempty, then every $A_i$ is compact.

:::

:::{prf:proof}
(1) Let $X=\prod_{i\in I}X_i$ and $A=\prod_{i\in I}A_i$, and let $\mathcal{U}$ be an ultrafilter
on $X$ with $A\in\mathcal{U}$. For every $i\in I$ the image $(\mathrm{pr}_i)_*(\mathcal{U})$ is
an ultrafilter on $X_i$ ({prf:ref}`prop-ultrafilter-images`), and it contains $A_i$,
because $A\subseteq\mathrm{pr}_i^{-1}(A_i)$. By {prf:ref}`thm-compact-criteria` it converges
to a point of $A_i$; choose such a point $x_i$. Then $x=(x_i)_{i\in I}$ belongs to $A$. A
neighbourhood of $x$ contains a set $\bigcap_{j\in J}\mathrm{pr}_j^{-1}(U_j)$ with $J\subseteq I$
finite and $U_j$ an open set that contains $x_j$ ({prf:ref}`prop-product-topology`).
Every $\mathrm{pr}_j^{-1}(U_j)$ belongs to $\mathcal{U}$, so $\mathcal{U}$ converges to $x$. By
{prf:ref}`thm-compact-criteria`, $A$ is compact. For $A_i=X_i$ this is the second assertion.

(2) If $\prod_{i\in I}A_i$ is nonempty, its image under $\mathrm{pr}_i$ is $A_i$. This image is
compact by {prf:ref}`prop-compact-sets`, since the projections are continuous
({prf:ref}`prop-product-continuity`).
:::

:::{prf:proposition} Compact subsets of products
:label: prop-compact-sets-in-products

Let $X$, $Y$, and $(X_i)_{i\in I}$ be topological spaces.

1. If $A\subseteq X$ and $B\subseteq Y$ are compact, then $A\times B$ is a compact subset of
   $X\times Y$. The space $X\times Y$ is compact if and only if $X$ or $Y$ is empty or both $X$
   and $Y$ are compact spaces.
1. A closed set $A\subseteq\prod_{i\in I}X_i$ is compact if and only if $\mathrm{pr}_i(A)$ is
   compact for every $i\in I$.
1. A set $A\subseteq\prod_{i\in I}X_i$ is contained in a compact subset of
   $\prod_{i\in I}X_i$ if and only if $\mathrm{pr}_i(A)$ is contained in a compact subset of
   $X_i$ for every $i\in I$.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-tychonoff` for two factors.

(2) and (3) The projections are continuous ({prf:ref}`prop-product-continuity`), so if
$A$ is compact, or is contained in a compact set $K$, the set $\mathrm{pr}_i(A)$ is compact, or is
contained in the compact set $\mathrm{pr}_i(K)$ ({prf:ref}`prop-compact-sets`).
Conversely, if $\mathrm{pr}_i(A)$ is contained in a compact set $K_i$ for every $i$, then $A$ is
contained in $\prod_{i\in I}K_i$, which is compact by {prf:ref}`thm-tychonoff`. If moreover
$A$ is closed, it is compact as a closed subset of a compact set.
:::

:::{prf:proposition} Compact subsets of sums
:label: prop-compact-sums

Let $(X_i)_{i\in I}$ be a family of topological spaces and $X=\bigsqcup_{i\in I}X_i$. A set
$K\subseteq X$ is compact if and only if $\mathrm{in}_i^{-1}(K)$ is compact for every $i\in I$ and
empty for all but finitely many $i$. In particular, $X$ is a compact space if and only if every
$X_i$ is a compact space and $X_i=\emptyset$ for all but finitely many $i$.
:::

:::{prf:proof}
The images $\mathrm{in}_i(X_i)$ are open and disjoint, and they cover $X$; every $\mathrm{in}_i$ is
a closed embedding ({prf:ref}`prop-sum-topology`). If $K$ is compact, it is covered by
finitely many of the images, so $\mathrm{in}_i^{-1}(K)$ is empty for all other $i$, and every
$\mathrm{in}_i^{-1}(K)$ is compact by {prf:ref}`prop-compact-sets`. Conversely, under the
condition $K$ is the union of the finitely many compact sets
$\mathrm{in}_i(\mathrm{in}_i^{-1}(K))$ with $\mathrm{in}_i^{-1}(K)\neq\emptyset$.
:::

:::{prf:theorem} Closed projections
:label: thm-closed-projection

Let $X$ be a topological space. The following are equivalent:

- (a) $X$ is a compact space;
- (b) for every topological space $Y$ the projection $X\times Y\to Y$ is a closed map.

:::

:::{prf:proof}
(a) implies (b): let $F\subseteq X\times Y$ be closed and let $y\in Y$ be a point that does not
belong to the projection of $F$. Then $(X\times Y)\setminus F$ is an open set that contains
$X\times\{y\}$. By {prf:ref}`thm-tube-lemma` there is an open set $V\ni y$ with
$X\times V\subseteq(X\times Y)\setminus F$, and $V$ does not meet the projection of $F$. So the
complement of the projection is open.

(b) implies (a): let $\mathcal{U}$ be an ultrafilter on $X$. By
{prf:ref}`thm-compact-criteria` it is enough to show that $\mathcal{U}$ converges. Let
$Y=X\cup\{\omega\}$ with a point $\omega\notin X$, and call a set $V\subseteq Y$ open if
$\omega\notin V$ or $V\cap X\in\mathcal{U}$. Since $\mathcal{U}$ is a filter, this is a topology.
Let $F$ be the closure of $\{(x,x):x\in X\}$ in $X\times Y$. By (b) the projection of $F$ to $Y$ is
closed. It contains $X$, and every open set that contains $\omega$ meets $X$, so it contains
$\omega$, and $(x,\omega)\in F$ for some $x\in X$. Let $N$ be an open set that contains $x$ and
$M\in\mathcal{U}$. The set $N\times(M\cup\{\omega\})$ is open and contains $(x,\omega)$, so it
contains $(z,z)$ for some $z\in X$, and $z\in N\cap M$. So every neighbourhood of $x$ meets every
set of $\mathcal{U}$, and $x$ is a cluster point of $\mathcal{U}$. By
{prf:ref}`prop-cluster-points`, $\mathcal{U}$ converges to $x$.
:::

:::{prf:proposition} Maps with closed graph
:label: prop-closed-graph

Let $X$ be a topological space, $Y$ a compact space, and $f\colon X\to Y$ a map with graph
$G=\{(x,f(x)):x\in X\}$.

1. If $G$ is closed in $X\times Y$, then $f$ is continuous.
1. If $Y$ is a compact Hausdorff space, then $f$ is continuous if and only if $G$ is closed in
   $X\times Y$.

:::

:::{prf:proof}
(1) Let $F\subseteq Y$ be closed. The set $G\cap(X\times F)$ is closed in $X\times Y$
({prf:ref}`prop-product-closure`), and $f^{-1}(F)$ is its projection to $X$, which is closed
by {prf:ref}`thm-closed-projection`. So $f$ is continuous
({prf:ref}`thm-continuity-criteria`).

(2) The graph of a continuous map into a Hausdorff space is closed
({prf:ref}`prop-coincidence-set`). The converse is (1).
:::

% history

In 1930 Tychonoff defined the product topology on an arbitrary power of the interval $[0,1]$ and
showed that these cubes are compact (pp. 546 and 548–550 of {cite}`Tychonoff1930`). The theorem
for all products of compact spaces is stated in Tychonoff's paper of 1935 on fixed points, with
the remark that the proof for intervals applies word for word (p. 772 of
{cite}`Tychonoff1935Fixpunkt`). Čech stated and proved it in 1937 without crediting Tychonoff
for it {cite:p}`Cech1937`. Herrlich and Strecker discuss the credit for the theorem and compare
the two proofs, which both construct the coordinates of a complete accumulation point of an
infinite set by transfinite induction (pp. 265–267 of {cite}`HerrlichStrecker1997`).

Shorter proofs came with the new descriptions of compactness. In 1939 Alexander deduced the
theorem from the lemma that is now the subbase theorem {cite:p}`Alexander1939`
({prf:ref}`thm-alexander-subbase`), and in 1941 Chevalley and Frink proved it with the finite
intersection property, for spaces that need not satisfy a separation axiom
{cite:p}`ChevalleyFrink1941`. The proof by ultrafilters given here is that of Bourbaki (Chapter
I, §9, no. 5, Theorem 3 of {cite}`Bourbaki1989`). Kelley showed in 1950 that Tychonoff's
theorem, for all compact spaces, implies the axiom of choice {cite:p}`Kelley1950Tychonoff`.

Kelley ascribes {prf:ref}`thm-tube-lemma` to Wallace (Chapter 5, Theorem 12 of
{cite}`Kelley1975`); it is also called the Wallace theorem, and it holds in a suitable form for
products of any number of compact sets (Theorem 3.2.10 and p. 145 of {cite}`Engelking1989`).
That projections along a compact space are closed was proved by Kuratowski in 1931 for metric
spaces {cite:p}`Kuratowski1931` and by Bourbaki in 1940 for topological spaces; Mrówka showed in
1959 that this property characterises compact spaces ({cite}`Mrowka1959`; p. 133 of
{cite}`Engelking1989`).

The text follows Bourbaki (Chapter I, §§9–10 of {cite}`Bourbaki1989`), Chapter 5 of Kelley's
book {cite:p}`Kelley1975`, and Engelking (Sections 3.1 and 3.2 of {cite}`Engelking1989`).
Engelking states {prf:ref}`thm-closed-projection` for Hausdorff spaces, and extends it to all
spaces at the end of Section 3.1; in Bourbaki it is a special case of the theorem on proper maps
(Chapter I, §10, no. 2, Corollaries 1 and 5 to Theorem 1 of {cite}`Bourbaki1989`).
{prf:ref}`prop-closed-graph` is an exercise in Engelking's book (Exercise 3.1.D(a) of
{cite}`Engelking1989`).

% formalisation-note

The statements are formalised in Mathlib, in the files
`Topology/Compactness/Compact.lean`, by Johannes Hölzl, Mario Carneiro, and Yury
Kudryashov, and `Topology/Maps/Proper/Basic.lean` and
`Topology/Maps/Proper/UniversallyClosed.lean`, by Anatole Dedecker and Etienne Marion.
