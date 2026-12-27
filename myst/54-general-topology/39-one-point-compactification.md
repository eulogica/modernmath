(sec-one-point-compactification)=
# One-point compactification

Every topological space $X$ becomes an open subspace of a compact space by the addition of one point, whose
neighbourhoods are the complements of the closed compact sets
({prf:ref}`def-one-point-compactification` and {prf:ref}`thm-one-point-compactification`). The new space is
a Hausdorff space exactly when $X$ is a weakly locally compact Hausdorff space
({prf:ref}`prop-one-point-separation`), and it is then the only compact Hausdorff space that arises from $X$ by
adding one point ({prf:ref}`thm-one-point-uniqueness`). Continuity at the added point expresses the behaviour of a
function outside large compact sets ({prf:ref}`prop-one-point-maps`), and the one-point compactification of a
finite-dimensional normed space is a sphere ({prf:ref}`thm-one-point-sphere`).

Compact sets and weakly locally compact spaces are those of {prf:ref}`def-compact-space` and
{prf:ref}`def-locally-compact-space`; neither notion includes a separation axiom. The one-point
compactification is defined here for all topological spaces, compact ones included. Elsewhere
$X$ is often required to be a locally compact Hausdorff space that is not compact. The one-point
compactification is also called the Alexandroff compactification.

:::{prf:definition} One-point compactification
:label: def-one-point-compactification

Let $X$ be a topological space and $\infty$ an object that is not a point of $X$. The *one-point compactification*
of $X$ is the set $X^{+}=X\cup\{\infty\}$ with the topology whose open sets are the open subsets of $X$ and the sets
$X^{+}\setminus K$, where $K\subseteq X$ is closed and compact in $X$. The point
$\infty$ is the *point at infinity* of $X^{+}$.

These sets are the open sets of a topology. The sets $\emptyset$ and $X^{+}=X^{+}\setminus\emptyset$ are among them. Let
$U$ and $U'$ be open subsets of $X$, and let $K$ and $K'$ be closed compact subsets of $X$. Then $U\cap U'$ and
$U\cap(X^{+}\setminus K)=U\setminus K$ are open in $X$, and
$(X^{+}\setminus K)\cap(X^{+}\setminus K')=X^{+}\setminus(K\cup K')$, where $K\cup K'$ is closed and compact. Consider the
union of a family of these sets. If all of them are open subsets of $X$, so is the union. If one of them is
$X^{+}\setminus K$, the complement of the union is the intersection of $K$ with closed subsets of $X$, so it is closed and
compact in $X$ ({prf:ref}`prop-compact-sets`).
:::

:::{prf:theorem} Topology of the one-point compactification
:label: thm-one-point-compactification

Let $X$ be a topological space.

1. The space $X^{+}$ is compact, the inclusion $X\to X^{+}$ is an open embedding, and $\{\infty\}$ is closed in $X^{+}$.
1. A set $A\subseteq X$ is closed in $X^{+}$ if and only if it is closed and compact in $X$. A set $A\subseteq X^{+}$
   with $\infty\in A$ is closed in $X^{+}$ if and only if $A\cap X$ is closed in $X$.
1. The sets $X^{+}\setminus K$, where $K$ is a closed compact subset of $X$, form a fundamental system of
   neighbourhoods of $\infty$.
1. The set $X$ is dense in $X^{+}$ if and only if $X$ is a noncompact space. If $X$ is a compact space, $\{\infty\}$ is
   open in $X^{+}$.

:::

:::{prf:proof}
(1) An open subset of $X$ is open in $X^{+}$, and the trace on $X$ of an open subset of $X^{+}$ is open in $X$. So $X$ is
an open subspace of $X^{+}$, and the inclusion is an open embedding ({prf:ref}`prop-open-closed-embeddings`). The
complement $X$ of $\{\infty\}$ is open. Let $(W_i)_{i\in I}$ be an open cover of $X^{+}$, and let $\infty\in W_j$. Then
$W_j=X^{+}\setminus K$ for a closed compact set $K\subseteq X$. The set $K$ is a compact subset of $X^{+}$
({prf:ref}`prop-compact-sets`), so finitely many of the $W_i$ cover it, and together with $W_j$ they cover $X^{+}$.

(2) If $A\subseteq X$, the set $X^{+}\setminus A$ contains $\infty$, so it is open if and only if $A$ is closed and compact
in $X$. If $\infty\in A$, the set $X^{+}\setminus A$ is contained in $X$, so it is open in $X^{+}$ if and only if it is open
in $X$, that is, if and only if $A\cap X$ is closed in $X$.

(3) The open sets that contain $\infty$ are the sets $X^{+}\setminus K$.

(4) The set $X$ is dense if and only if it meets every nonempty open set ({prf:ref}`prop-dense`), that is, if and
only if $\{\infty\}$ is not open. Since $\{\infty\}=X^{+}\setminus X$, the set $\{\infty\}$ is open if and only if $X$ is a
compact space.
:::

:::{prf:proposition} Separation axioms
:label: prop-one-point-separation

Let $X$ be a topological space.

1. The point $\infty$ is not inseparable from any point of $X$, and two points of $X$ are
   inseparable in $X^{+}$ if and
   only if they are inseparable in $X$.
1. The space $X^{+}$ is a $T_0$ space if and only if $X$ is a $T_0$ space, and it is a $T_1$ space
   if and only if $X$ is
   a $T_1$ space.
1. If $X$ is a weakly locally compact $R_1$ space, then $X^{+}$ is normal.
1. The space $X^{+}$ is a Hausdorff space if and only if $X$ is a weakly locally compact
   Hausdorff space. In this case $X^{+}$ is a $T_4$ space.

:::

:::{prf:proof}
We use {prf:ref}`thm-one-point-compactification`.

(1) The open set $X$ contains every point of $X$ and does not contain $\infty$. The traces on $X$ of the open subsets of
$X^{+}$ are the open subsets of $X$, so the second assertion follows from {prf:ref}`prop-inseparable-points`.

(2) A space is a $T_0$ space if and only if inseparable points are equal ({prf:ref}`prop-t0-criteria`), so the first
assertion follows from (1). If $X^{+}$ is a $T_1$ space, so is its subspace $X$
({prf:ref}`prop-t0-t1-permanence`). If $X$ is a $T_1$ space and $x\in X$, the set $\{x\}$ is closed and compact in
$X$, so it is closed in $X^{+}$. The set $\{\infty\}$ is closed in every case.

(3) Let $A$ and $B$ be disjoint closed subsets of $X^{+}$. One of them, say $A$, does not contain $\infty$. So $A$ is a
compact subset of $X$, and it is contained in the open subset $X\setminus B$ of $X$. By
{prf:ref}`prop-compact-neighbourhoods` there is an open set $V\subseteq X$ with $A\subseteq V$ whose closure
$\overline{V}$ in $X$ is compact and does not meet $B$. The sets $V$ and $X^{+}\setminus\overline{V}$ are open in $X^{+}$, they
are disjoint, and they contain $A$ and $B$.

(4) Let $X$ be a weakly locally compact Hausdorff space. It is a $T_1$ space and an $R_1$ space
({prf:ref}`prop-hausdorff-hierarchy`), so $X^{+}$ is a normal $T_1$ space by (2) and (3). Two distinct points $x$ and
$y$ of $X^{+}$ are separated by neighbourhoods, because $\{x\}$ and $\{y\}$ are disjoint closed sets. Conversely, let $X^{+}$
be a Hausdorff space. The subspace $X$ is a Hausdorff space ({prf:ref}`prop-hausdorff-permanence`). The compact
Hausdorff space $X^{+}$ is locally compact ({prf:ref}`prop-locally-compact-r1`), so its open subspace $X$ is locally
compact ({prf:ref}`prop-locally-compact-constructions`).
:::

:::{prf:proposition} Continuous maps on the one-point compactification
:label: prop-one-point-maps

Let $X$ and $Y$ be topological spaces and $f\colon X^{+}\to Y$ a map.

1. The map $f$ is continuous at $\infty$ if and only if for every neighbourhood $W$ of $f(\infty)$ there is a closed compact
   set $K\subseteq X$ with $f(X\setminus K)\subseteq W$. It is continuous if and only if this holds and the restriction
   $f|_X\colon X\to Y$ is continuous.
1. Let $X$ be discrete. Then $f$ is continuous if and only if $f|_X$ has limit $f(\infty)$ along the cofinite filter on
   $X$, that is, if and only if every neighbourhood of $f(\infty)$ contains $f(x)$ for all but finitely many $x\in X$. If
   $X$ is moreover infinite and $Y$ is a Hausdorff space, then $f\mapsto f|_X$ is a bijection from the set of the continuous
   maps $X^{+}\to Y$ onto the set of the maps $X\to Y$ that have a limit along the cofinite filter.
1. Let $X$ be the discrete space $\mathbb{N}$. Then $f$ is continuous if and only if the sequence $(f(n))_{n\in\mathbb{N}}$
   converges to $f(\infty)$. If $Y$ is a Hausdorff space, $f\mapsto(f(n))_{n\in\mathbb{N}}$ is a bijection from the set of the
   continuous maps $\mathbb{N}^{+}\to Y$ onto the set of the convergent sequences in $Y$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-one-point-compactification`, $f$ is continuous at $\infty$ if and only if for every neighbourhood $W$
of $f(\infty)$ there is a closed compact set $K\subseteq X$ with $X^{+}\setminus K\subseteq f^{-1}(W)$, and this is the
condition. The set $X$ is open in $X^{+}$, so $f$ is continuous at every point of $X$ if and only if it is continuous on $X$
({prf:ref}`prop-relative-continuity`), that is, if and only if $f|_X$ is continuous
({prf:ref}`prop-subspace-maps`).

(2) Every subset of $X$ is closed, the compact subsets of $X$ are the finite ones ({prf:ref}`prop-compact-sets`), and
every map on $X$ is continuous. So the first assertion is (1). If $X$ is infinite, the cofinite filter on $X$ is proper, so a
map $X\to Y$ has at most one limit along it if $Y$ is a Hausdorff space ({prf:ref}`prop-unique-limits`). A map
$g\colon X\to Y$ with limit $y$ is therefore the restriction of exactly one continuous map $X^{+}\to Y$, the one with value
$y$ at $\infty$.

(3) A sequence converges to a point if and only if it has this limit along the cofinite filter on $\mathbb{N}$
({prf:ref}`def-filter-convergence`), so this is a case of (2).
:::

:::{prf:proposition} Extension of maps
:label: prop-one-point-extension

For a map $f\colon X\to Y$ of topological spaces let $f^{+}\colon X^{+}\to Y^{+}$ be the map with $f^{+}(x)=f(x)$ for
$x\in X$ and $f^{+}(\infty)=\infty$.

1. The map $f^{+}$ is continuous if and only if $f$ is continuous and $f^{-1}(K)$ is compact for
   every closed compact set
   $K\subseteq Y$.
1. If $f$ is proper, $f^{+}$ is continuous. If $Y$ is a locally compact Hausdorff space, $f$
   is proper if and only if $f^{+}$ is continuous.
1. We have $(\mathrm{id}_X)^{+}=\mathrm{id}_{X^{+}}$ and $(g\circ f)^{+}=g^{+}\circ f^{+}$ for
   every map $g\colon Y\to Z$ of
   topological spaces. If $f$ is a homeomorphism, so is $f^{+}$.

:::

:::{prf:proof}
(1) Since $Y$ is a subspace of $Y^{+}$, the restriction of $f^{+}$ to $X$ is continuous as a map to $Y^{+}$ if and only if $f$
is continuous ({prf:ref}`prop-subspace-maps`). By {prf:ref}`prop-one-point-maps` and
{prf:ref}`thm-one-point-compactification`, $f^{+}$ is continuous at $\infty$ if and only if for every closed compact set
$K\subseteq Y$ there is a closed compact set $L\subseteq X$ with $f^{-1}(K)\subseteq L$. If $f$ is continuous,
$f^{-1}(K)$ is closed, so it is compact if it is contained in a compact set $L$; conversely, if it is compact, we may take
$L=f^{-1}(K)$.

(2) The first assertion follows from (1) and {prf:ref}`prop-proper-map-compact`. In a Hausdorff space every compact set
is closed ({prf:ref}`thm-compact-sets-hausdorff`), so the second follows from (1) and
{prf:ref}`thm-proper-maps-compact-sets`.

(3) The two equalities are clear. If $f$ is a homeomorphism, $f^{+}$ and $(f^{-1})^{+}$ are continuous by (1), because the
image of a compact set under a continuous map is compact, and they are inverse to each other.
:::

:::{prf:theorem} Uniqueness of the one-point compactification
:label: thm-one-point-uniqueness

Let $Y$ be a compact Hausdorff space, $y\in Y$, $X$ a topological space, and $j\colon X\to Y$ an embedding with
$j(X)=Y\setminus\{y\}$. Then the map $X^{+}\to Y$ that agrees with $j$ on $X$ and sends $\infty$ to $y$ is a homeomorphism.

Consequently, for a weakly locally compact Hausdorff space $X$, the space $X^{+}$ is a compact Hausdorff space that contains
$X$ as a subspace whose complement is one point, and if $Y$ is another such space, there is exactly one homeomorphism
$X^{+}\to Y$ that fixes every point of $X$.
:::

:::{prf:proof}
The map $h\colon X^{+}\to Y$ of the statement is bijective, and its restriction to $X$ is continuous. Let $W$ be an open set
that contains $y$. The set $Y\setminus W$ is closed in the compact space $Y$, so it is compact, and it is contained in
$j(X)$. So $K=j^{-1}(Y\setminus W)$ is closed in $X$, and it is compact, because $j$ is an embedding and
$j(K)=Y\setminus W$ ({prf:ref}`prop-compact-sets`). Moreover $h(X\setminus K)\subseteq W$. By
{prf:ref}`prop-one-point-maps` the map $h$ is continuous. Since $X^{+}$ is compact and $Y$ is a Hausdorff space, $h$ is
a homeomorphism ({prf:ref}`thm-compact-to-hausdorff`).

For the second part, $X^{+}$ is a compact Hausdorff space by {prf:ref}`thm-one-point-compactification` and
{prf:ref}`prop-one-point-separation`. If $Y$ is as described, with $Y\setminus X=\{y\}$, the first part gives the
homeomorphism, and a bijection $X^{+}\to Y$ that fixes every point of $X$ sends $\infty$ to $y$.
:::

:::{prf:example} A continuous bijection onto a compact $T_1$ space
:label: ex-one-point-cofinite

In {prf:ref}`thm-compact-to-hausdorff` the target must be a Hausdorff space: a continuous bijection of a compact
Hausdorff space onto a compact $T_1$ space need not be a homeomorphism. Let $X$ be an infinite discrete space, and let $Y$ be
the set $X^{+}$ with the topology whose closed sets are $Y$ and the finite subsets of $Y$. The space $X^{+}$ is a compact
Hausdorff space, because $\{x\}$ is a compact neighbourhood of $x$ in $X$ for every $x\in X$. In particular $X^{+}$ is a
$T_1$ space, so its topology is finer than that of $Y$ ({prf:ref}`thm-t1-criteria`), and the identity $X^{+}\to Y$ is a
continuous bijection. The space $Y$ is a $T_1$ space, and it is compact as the image of a compact space. Two nonempty open
subsets of $Y$ have finite complements, so they meet, because $Y$ is infinite. So $Y$ is not a Hausdorff space, and it is
not homeomorphic to $X^{+}$.
:::

:::{prf:theorem} Spheres as one-point compactifications
:label: thm-one-point-sphere

1. Let $E$ be a finite-dimensional real inner product space, $v\in E$ a vector with $\|v\|=1$, $H=\{x\in E:\langle
   x,v\rangle=0\}$, and $S=\{x\in E:\|x\|=1\}$. The map

   $$
   \sigma\colon H\to S,\qquad \sigma(h)=\frac{2h+(\|h\|^2-1)v}{\|h\|^2+1},
   $$

   is an embedding with image $S\setminus\{v\}$; its inverse is the *stereographic
   projection* $s\mapsto(s-\langle s,v\rangle v)/(1-\langle s,v\rangle)$. The map
   $H^{+}\to S$ that agrees with $\sigma$ on $H$ and sends $\infty$ to $v$ is a
   homeomorphism.
1. Let $V$ be a real normed space of finite dimension $n$. Then $V^{+}$ is homeomorphic to the sphere
   $\{x\in\mathbb{R}^{n+1}:x_1^2+\dots+x_{n+1}^2=1\}$. In particular this sphere is the one-point
   compactification of the
   Euclidean space $\mathbb{R}^n$.

:::

:::{prf:proof}
(1) Let $h\in H$. Since $h$ and $v$ are orthogonal,
$$
\|2h+(\|h\|^2-1)v\|^2=4\|h\|^2+(\|h\|^2-1)^2=(\|h\|^2+1)^2,
$$
so $\sigma(h)\in S$. Moreover $\langle\sigma(h),v\rangle=(\|h\|^2-1)/(\|h\|^2+1)=1-2/(\|h\|^2+1)$, so $\sigma(h)\neq v$. For
$s\in S\setminus\{v\}$ let $c=\langle s,v\rangle$ and $p=s-cv$. Then $p\in H$ and $c^2+\|p\|^2=1$, so $c\leq1$, and $c\neq1$,
because $c=1$ gives $p=0$ and $s=v$. So $\tau(s)=p/(1-c)$ is a well-defined element of $H$. For $h\in H$ and $s=\sigma(h)$ we
have $1-c=2/(\|h\|^2+1)$ and $p=2h/(\|h\|^2+1)$, so $\tau(\sigma(h))=h$. Conversely, for $s\in S\setminus\{v\}$ we have
$\|\tau(s)\|^2=(1-c^2)/(1-c)^2=(1+c)/(1-c)$, so $\|\tau(s)\|^2+1=2/(1-c)$ and $\|\tau(s)\|^2-1=2c/(1-c)$, and therefore
$$
\sigma(\tau(s))=\frac{1-c}{2}\left(\frac{2p}{1-c}+\frac{2c}{1-c}\,v\right)=p+cv=s .
$$
The maps $\sigma$ and $\tau$ are continuous, so $\sigma$ is a homeomorphism of $H$ onto the subspace $S\setminus\{v\}$, and an
embedding into $S$. The set $S$ is a closed subset of the closed unit ball of $E$, which is compact
({prf:ref}`thm-riesz-compact-ball`), so $S$ is compact, and it is a Hausdorff space, because its topology is given by a
metric. The assertion follows from {prf:ref}`thm-one-point-uniqueness`.

(2) Let $E=\mathbb{R}^{n+1}$ with the Euclidean inner product, and let $v$ be the last vector of the standard basis. Then $H$ is
$\mathbb{R}^n$ with the Euclidean norm. Let $T\colon\mathbb{R}^n\to V$ be a linear isomorphism. The norms $u\mapsto\|Tu\|$ and
$u\mapsto\|u\|$ on $\mathbb{R}^n$ are equivalent ({prf:ref}`thm-finite-dimensional-norms`), so $T$ is a homeomorphism. By
{prf:ref}`prop-one-point-extension` the spaces $V^{+}$ and $H^{+}$ are homeomorphic, and $H^{+}$ is homeomorphic to $S$ by
(1).
:::

% history

Compactifications were first studied in the theory of conformal maps: in 1913 Carathéodory
analysed the boundary of a simply connected plane domain by adding ideal elements, the prime
ends ({cite}`Caratheodory1913`; p. 171 of {cite}`Engelking1989`).

The theorem on locally compact spaces is due to Alexandroff. The paper, submitted in 1923 and
published in 1924, defines a space to be locally compact if every point has a neighbourhood with
compact closure, and shows that such a Hausdorff space, if it is not compact, becomes a compact
Hausdorff space by the addition of a single point, in only one way (Fundamentalsatz 1 of
{cite}`Alexandroff1924`). It follows that the locally compact Hausdorff spaces are the open
subspaces of the compact ones. Alexandroff used the theorem to deduce the metrisability of
locally compact spaces with a countable base from Urysohn's theorem on compact spaces. In 1924
Tietze studied more generally the introduction of ideal elements that turn a space into one in
which the covering theorem of Borel holds {cite:p}`Tietze1924`.

The text follows Kelley, whose definition applies to every topological space (Chapter 5, Theorem
21 of {cite}`Kelley1975`). In Willard's and Engelking's books $X$ is a locally compact Hausdorff
space that is not compact (Definition 19.2 of {cite}`Willard1970`; Theorem 3.5.11 of
{cite}`Engelking1989`), and Engelking calls the new space the Alexandroff compactification. The
uniqueness is also in Bourbaki (Chapter I, §9, no. 8, Theorem 4 of {cite}`Bourbaki1989`), and so
are the continuity of the extension of a proper map between locally compact Hausdorff spaces
(Chapter I, §10, no. 3, Corollary to Proposition 7 of {cite}`Bourbaki1989`) and the example of
the sphere in three-dimensional space (Chapter I, §9, no. 8, Example of {cite}`Bourbaki1989`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Compactification/OnePoint/Basic.lean`, by
Yourong Zang and Yury Kudryashov, and `Topology/Compactification/OnePoint/Sphere.lean`, by Bjørn Kjos-Hanssen
and Oliver Nash.
