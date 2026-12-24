(sec-k-omega-groups)=
# k-omega groups and increasing unions of groups

A k-omega space is a space that is the union of an increasing sequence of compact Hausdorff subspaces
and whose topology is determined by them: a set is closed if its intersection with each of the compact
subspaces is closed. For example, the union
$\mathbb{R}^\infty=\bigcup_n\mathbb{R}^n$, in which a set is closed when its intersection with every
$\mathbb{R}^n$ is closed, is determined by the cubes $[-n,n]^n$. It is a topological group for the
addition of vectors, and it is not locally compact. A k-omega group is a topological group whose
topology is of this kind.

This page contains the following statements.

- {prf:ref}`def-k-omega-space`: $k_\omega$-decompositions and $k_\omega$-spaces.
- {prf:ref}`prop-k-omega-basic`: $k_\omega$-spaces are normal, and each compact subset lies in one of the
  sets of the decomposition.
- {prf:ref}`prop-k-omega-permanence`: closed subspaces, Hausdorff quotients, and finite products.
- {prf:ref}`prop-k-omega-local-compactness`: the relation with local compactness and metrizability.
- {prf:ref}`ex-k-omega-spaces`: Euclidean spaces, their union, and the rational numbers.
- {prf:ref}`def-k-omega-group`: $k_\omega$-groups.
- {prf:ref}`prop-k-omega-group-permanence`: closed subgroups, quotients, finite products, and
  metrizable $k_\omega$-groups.
- {prf:ref}`lem-k-omega-group-criterion`: when compact pieces of a group determine a group topology.
- {prf:ref}`thm-union-locally-compact-groups`: the final topology on an increasing union of locally compact
  groups is a group topology.
- {prf:ref}`thm-union-metrizable-groups`: for metrizable groups, the final topology is a group topology only
  if the groups are locally compact or one of them is open in all the following ones.
- {prf:ref}`ex-union-not-group`: a union of metrizable groups on which the multiplication is not continuous.

Such unions are the simplest groups beyond the locally compact ones, and results that are proved for a locally
compact group with an exhaustion by compact sets often extend to them. The unions of the classical compact
groups, such as $SU(\infty)=\bigcup_nSU(n)$, are treated in [](#sec-inductive-limits), the free Boolean
groups in [](#sec-free-boolean-groups), and the actions of $k_\omega$-groups on compact spaces in
[](#sec-torsion-fixed-points) and [](#sec-meagre-orbits). On this page locally compact groups are
Hausdorff, and the other topological groups are not assumed to be so.

## Spaces determined by a sequence of compact sets

:::{prf:definition} $k_\omega$-space
:label: def-k-omega-space

A *$k_\omega$-decomposition* of a topological space $X$ is a sequence $K_1\subseteq K_2\subseteq\cdots$ of
subsets of $X$ with $X=\bigcup_nK_n$ such that every $K_n$, with the subspace topology, is a compact Hausdorff space,
and such that a set $A\subseteq X$ is closed in $X$ if and only if $A\cap K_n$ is closed in $K_n$ for every $n$. So the
topology of $X$ is coherent with $\{K_n:n\geq1\}$. A *$k_\omega$-space* is a topological space that has a
$k_\omega$-decomposition.
:::

:::{prf:proposition} Elementary properties
:label: prop-k-omega-basic

Let $X$ be a topological space with a $k_\omega$-decomposition $(K_n)$.

1. Every $K_n$ is closed in $X$.
2. A map from $X$ to a topological space is continuous if and only if its restriction to every $K_n$ is
   continuous.
3. The space $X$ is normal and Hausdorff.
4. Every compact subset of $X$ is contained in some $K_n$.
5. Let $L_1\subseteq L_2\subseteq\cdots$ be compact subsets of $X$. Then $(L_n)$ is a $k_\omega$-decomposition of
   $X$ if and only if every $K_n$ is contained in some $L_m$.
:::

:::{prf:proof}
(i) If $m<n$, then $K_n\cap K_m=K_m$ is closed in $K_m$. If $m\geq n$, then $K_n$ is a compact subset of the Hausdorff
space $K_m$, so $K_n\cap K_m=K_n$ is closed in $K_m$ ({prf:ref}`thm-compact-sets-hausdorff`). Hence $K_n$ is closed in
$X$.

(ii) This is {prf:ref}`prop-coherent-criteria`.

(iii) The points of $X$ are closed, since a set with at most one point is closed in every $K_n$. Let $A$ and $B$ be
disjoint closed subsets of $X$. We construct continuous functions $f_n\colon K_n\to[0,1]$ such that $f_n$ is $0$ on
$A\cap K_n$ and $1$ on $B\cap K_n$, and such that $f_{n+1}$ extends $f_n$. The space $K_1$ is normal
({prf:ref}`thm-compact-normal`), and the function on $(A\cap K_1)\cup(B\cap K_1)$ that is $0$ on the first set and
$1$ on the second is continuous, so it has a continuous extension $f_1\colon K_1\to[0,1]$ by Tietze's theorem
({prf:ref}`thm-tietze-extension`). Given $f_n$, let $h$ be the function on the closed subset
$K_n\cup(A\cap K_{n+1})\cup(B\cap K_{n+1})$ of $K_{n+1}$ that is $f_n$ on $K_n$, $0$ on $A\cap K_{n+1}$, and $1$ on
$B\cap K_{n+1}$. It is well defined by the choice of $f_n$. It is continuous, because its restrictions to three closed
sets that cover its domain are continuous ({prf:ref}`prop-pasting`(ii)). Let $f_{n+1}\colon K_{n+1}\to[0,1]$ be a
continuous extension of $h$, which exists by Tietze's theorem. The function $f\colon X\to[0,1]$ that agrees with $f_n$ on
$K_n$ for every $n$ is continuous by (ii). So $\{x:f(x)<1/2\}$ and $\{x:f(x)>1/2\}$ are disjoint open sets that contain
$A$ and $B$. Hence $X$ is normal, and since its points are closed it is Hausdorff.

(iv) Suppose that $C\subseteq X$ is compact and contained in no $K_n$. Since every point of $X$ is in some $K_n$, there
are $n_1<n_2<\cdots$ and points $x_j\in C$ with $x_j\in K_{n_{j+1}}\setminus K_{n_j}$ for every $j$. These points are
distinct, and $K_{n_j}$ contains only $x_i$ with $i<j$. So every subset of $D=\{x_j:j\geq1\}$ has a finite intersection
with every $K_n$ and is closed in $X$. The sets $D_i=\{x_j:j\geq i\}$ are therefore closed subsets of $C$. Finitely many of
them have a common point, and $\bigcap_iD_i=\emptyset$, which contradicts the compactness of $C$
({prf:ref}`thm-compact-criteria`).

(v) If $(L_n)$ is a $k_\omega$-decomposition, then every $K_n$ is contained in some $L_m$ by (iv), applied to $(L_n)$.
Conversely, suppose that every $K_n$ is contained in some $L_m$. Then $X=\bigcup_mL_m$, and every $L_m$ is a compact
Hausdorff space by (iii). Let $A\subseteq X$ be a set such that $A\cap L_m$ is closed in $L_m$ for every $m$. Given $n$,
choose $m$ with $K_n\subseteq L_m$. Then $A\cap K_n=(A\cap L_m)\cap K_n$ is closed in $K_n$. So $A$ is closed in $X$. The
other implication holds because $L_m$ has the subspace topology.
:::

:::{prf:proposition} Subspaces, quotients, and products
:label: prop-k-omega-permanence

Let $(K_n)$ be a $k_\omega$-decomposition of a space $X$, and let $(L_n)$ be a $k_\omega$-decomposition of a space $Y$.

1. If $A\subseteq X$ is closed, then $(K_n\cap A)$ is a $k_\omega$-decomposition of the subspace $A$.
2. If $q\colon X\to Z$ is a quotient map onto a Hausdorff space $Z$, then $(q(K_n))$ is a
   $k_\omega$-decomposition of $Z$.
3. The sequence $(K_n\times L_n)$ is a $k_\omega$-decomposition of the product $X\times Y$.
:::

:::{prf:proof}
(i) Each $K_n\cap A$ is a closed subset of $K_n$, hence compact, and it is Hausdorff. If $F\subseteq A$ is such that
$F\cap K_n$ is closed in $K_n\cap A$ for every $n$, then $F\cap K_n$ is closed in $K_n$, because $K_n\cap A$ is closed in
$K_n$. So $F$ is closed in $X$ and in $A$. The converse is clear.

(ii) The sets $q(K_n)$ are compact ({prf:ref}`prop-compact-sets`), they are Hausdorff spaces because $Z$ is one,
they increase, and they cover $Z$. Let $F\subseteq Z$ be a set such that $F\cap q(K_n)$ is closed in $q(K_n)$ for every
$n$. The restriction $q_n\colon K_n\to q(K_n)$ of $q$ is continuous and $q^{-1}(F)\cap K_n=q_n^{-1}(F\cap q(K_n))$. So
$q^{-1}(F)$ is closed in $X$, and $F$ is closed in $Z$ because $q$ is a quotient map. The converse is clear.

(iii) The sets $K_n\times L_n$ are compact Hausdorff spaces that increase, and their union is $X\times Y$. By passing to
complements, it suffices to show the following. Let $W\subseteq X\times Y$ be a set such that $W\cap(K_n\times L_n)$ is
open in $K_n\times L_n$ for every $n$, and let $(x,y)\in W$. Then $W$ is a neighbourhood of $(x,y)$. After removing
finitely many of the sets $K_n\times L_n$, we may assume that $x\in K_1$ and $y\in L_1$. We construct compact sets
$A_n\subseteq K_n$ and $B_n\subseteq L_n$ and sets $U_n$ open in $K_n$ and $V_n$ open in $L_n$, for $n\geq1$, such that

$$
x\in U_1,\quad y\in V_1,\quad U_n\subseteq A_n\subseteq U_{n+1},\quad V_n\subseteq B_n\subseteq V_{n+1},
\quad A_n\times B_n\subseteq W .
$$

Put $A_0=\{x\}$ and $B_0=\{y\}$, and let $n\geq0$. The compact set $A_n\times B_n$ is contained in
$W\cap(K_{n+1}\times L_{n+1})$, which is open in $K_{n+1}\times L_{n+1}$. By the tube lemma
({prf:ref}`thm-tube-lemma`) there are open sets $U\supseteq A_n$ of $K_{n+1}$ and $V\supseteq B_n$ of $L_{n+1}$ with
$U\times V\subseteq W$. The set $A_n$ is closed in the normal space $K_{n+1}$, so there is an open set $U_{n+1}$ of
$K_{n+1}$ that contains $A_n$ and whose closure $A_{n+1}$ in $K_{n+1}$ is contained in $U$
({prf:ref}`prop-normal-criteria`). Choose $V_{n+1}$ and $B_{n+1}$ in the same way in $L_{n+1}$. Then
$A_{n+1}\times B_{n+1}\subseteq U\times V\subseteq W$.

Let $U_\infty=\bigcup_{n\geq1}U_n$ and $V_\infty=\bigcup_{n\geq1}V_n$. Since the sets $U_n$ increase,
$U_\infty\cap K_m=\bigcup_{n\geq m}(U_n\cap K_m)$ is open in $K_m$ for every $m$. So $U_\infty$ is open in $X$, and
similarly $V_\infty$ is open in $Y$. If $x'\in U_\infty$ and $y'\in V_\infty$, there is $n$ with $x'\in U_n$ and
$y'\in V_n$, so $(x',y')\in A_n\times B_n\subseteq W$. Hence $U_\infty\times V_\infty\subseteq W$.
:::

:::{prf:proposition} Local compactness and metrizability
:label: prop-k-omega-local-compactness

Let $X$ be a Hausdorff space.

1. Every exhaustion of $X$ by compact sets is a $k_\omega$-decomposition of $X$. So $X$ is a $k_\omega$-space if it is
   $\sigma$-compact and locally compact.
2. If $X$ is a first countable $k_\omega$-space, then it is locally compact. In particular every metrizable
   $k_\omega$-space is locally compact.
:::

:::{prf:proof}
(i) Let $(K_n)$ be an exhaustion of $X$ by compact sets. Every point of $X$ is in the interior of some $K_n$, so the
topology of $X$ is coherent with $\{K_n\}$ by {prf:ref}`prop-coherent-examples`(i). A $\sigma$-compact locally
compact space has an exhaustion by compact sets ({prf:ref}`thm-locally-compact-sigma-compact`).

(ii) Let $(K_n)$ be a $k_\omega$-decomposition of a first countable space $X$, let $x\in X$, and let
$U_1\supseteq U_2\supseteq\cdots$ be a basis of neighbourhoods of $x$. Suppose that $U_n\not\subseteq K_n$ for every $n$,
and choose $x_n\in U_n\setminus K_n$. The sequence $(x_n)$ converges to $x$, so $C=\{x\}\cup\{x_n:n\geq1\}$ is compact. By
{prf:ref}`prop-k-omega-basic`(iv) there is $m$ with $C\subseteq K_m$, which contradicts $x_m\notin K_m$. So
$U_n\subseteq K_n$ for some $n$, and $K_n$ is a compact neighbourhood of $x$. Since $X$ is Hausdorff
({prf:ref}`prop-k-omega-basic`(iii)), it is locally compact. Metrizable
spaces are first countable ({prf:ref}`prop-metrizable-spaces`).
:::

:::{prf:example}
:label: ex-k-omega-spaces

The space $\mathbb{R}^n$ is a $k_\omega$-space, with the closed balls of radius $k=1,2,\dots$ about the origin. The space
$\mathbb{Q}$ of rational numbers is a countable union of compact sets. It is metrizable and not locally compact, so it is
not a $k_\omega$-space, by {prf:ref}`prop-k-omega-local-compactness`(ii).

Let $\mathbb{R}^\infty$ be the union of the spaces $\mathbb{R}^n$, where $\mathbb{R}^n$ is identified with the subspace of
$\mathbb{R}^{n+1}$ of the points whose last coordinate is $0$, and let a subset be closed when its intersection with every
$\mathbb{R}^n$ is closed. The cubes $K_n=[-n,n]^n$ form a $k_\omega$-decomposition: if $A\cap K_n$ is closed for every $n$
and $m\geq1$, then $A\cap[-n,n]^m$ is closed for all $n\geq m$, and so $A\cap\mathbb{R}^m$ is closed. Every compact set
is contained in some $K_n$, and hence in $\mathbb{R}^n$ ({prf:ref}`prop-k-omega-basic`(iv)). No neighbourhood of
the origin is contained in $\mathbb{R}^n$, because its intersection with $\mathbb{R}^{n+1}$ is a neighbourhood of the
origin there. So the origin has no compact neighbourhood, and $\mathbb{R}^\infty$ is neither locally compact nor
metrizable.
:::

## $k_\omega$-groups

:::{prf:definition} $k_\omega$-group
:label: def-k-omega-group

A *$k_\omega$-group* is a topological group whose underlying space is a $k_\omega$-space.
:::

:::{prf:proposition} Subgroups, quotients, and products
:label: prop-k-omega-group-permanence

Let $G$ be a topological group.

1. If $G$ is locally compact and $\sigma$-compact, then $G$ is a $k_\omega$-group.
2. If $G$ is a $k_\omega$-group, then every closed subgroup of $G$ is a $k_\omega$-group, and so is $G/N$ for every
   closed normal subgroup $N$ of $G$.
3. If $G$ and $H$ are $k_\omega$-groups, then $G\times H$ is a $k_\omega$-group.
4. If $G$ is a metrizable $k_\omega$-group, then it is locally compact and $\sigma$-compact.
:::

:::{prf:proof}
Part (i) is {prf:ref}`prop-k-omega-local-compactness`(i). In (ii), a closed subgroup is a $k_\omega$-space by
{prf:ref}`prop-k-omega-permanence`(i). The projection $G\to G/N$ is an open continuous surjection, hence a
quotient map, and $G/N$ is Hausdorff because $N$ is closed ({prf:ref}`prop-quotient-groups`). So $G/N$ is a
$k_\omega$-space by {prf:ref}`prop-k-omega-permanence`(ii). Part (iii) follows from
{prf:ref}`prop-k-omega-permanence`(iii) and {prf:ref}`prop-product-groups`. Part (iv) is
{prf:ref}`prop-k-omega-local-compactness`(ii), since a $k_\omega$-space is a countable union of compact sets.
:::

:::{prf:lemma} Group topologies from compact pieces
:label: lem-k-omega-group-criterion

Let $G$ be a group that is the union of subsets $K_1\subseteq K_2\subseteq\cdots$. Let every $K_n$ have a compact
Hausdorff topology, such that $K_n$ is a subspace of $K_{n+1}$. Suppose that for every $n$ there is $m$ such that
$xy^{-1}\in K_m$ for all $x,y\in K_n$ and such that the map $K_n\times K_n\to K_m$, $(x,y)\mapsto xy^{-1}$, is
continuous. Let $G$ have the topology in which a set $A$ is closed if and only if $A\cap K_n$ is closed in $K_n$ for
every $n$. Then $G$ is a $k_\omega$-group, $(K_n)$ is a $k_\omega$-decomposition of $G$, and $G$ induces the given
topology on every $K_n$.
:::

:::{prf:proof}
The sets described are the closed sets of a topology, because the closed subsets of each $K_n$ are. Let $F$ be a closed
subset of $K_n$ for its given topology. If $m\geq n$, then $F$ is a compact subset of the Hausdorff space $K_m$, so it is
closed in $K_m$. If $m<n$, then $F\cap K_m$ is closed in the subspace $K_m$ of $K_n$. So $F$ is closed in $G$. Conversely,
the intersection of $K_n$ with a closed subset of $G$ is closed in $K_n$. Hence $G$ induces the given topology on $K_n$,
and $(K_n)$ is a $k_\omega$-decomposition of $G$.

By {prf:ref}`prop-k-omega-permanence`(iii) the sets $K_n\times K_n$ form a $k_\omega$-decomposition of
$G\times G$. The map $G\times G\to G$, $(x,y)\mapsto xy^{-1}$, is continuous on each of them by assumption. So it is
continuous ({prf:ref}`prop-k-omega-basic`(ii)), and $G$ is a topological group.
:::

## Increasing unions of topological groups

Let $G_1\subseteq G_2\subseteq\cdots$ be topological groups such that every $G_n$ is a topological subgroup of $G_{n+1}$,
that is, a subgroup with the subspace topology. The *final topology* on $G=\bigcup_nG_n$ is the topology in which a
set $A\subseteq G$ is open if and only if $A\cap G_n$ is open in $G_n$ for every $n$. Equivalently, $A$ is closed if and
only if $A\cap G_n$ is closed in $G_n$ for every $n$. It follows from the definition that a map on $G$ is continuous if and
only if its restrictions to the groups $G_n$ are continuous. The translations and the inversion of $G$ are homeomorphisms
for this topology, but the multiplication need not be continuous.

:::{prf:theorem} Increasing unions of locally compact groups
:label: thm-union-locally-compact-groups

Let $G_1\subseteq G_2\subseteq\cdots$ be locally compact groups such that every $G_n$ is a topological subgroup of
$G_{n+1}$, and let $G=\bigcup_nG_n$ have the topology in which a set $A$ is open if and only if $A\cap G_n$ is open in
$G_n$ for every $n$. Then $G$ is a Hausdorff topological group, and every $G_n$ is a closed topological subgroup of $G$. If
every $G_n$ is $\sigma$-compact, then $G$ is a $k_\omega$-group.
:::

:::{prf:proof}
*The groups $G_n$ in $G$.* Let $m\geq n$. The locally compact subspace $G_n$ of the Hausdorff space $G_m$ is locally
closed ({prf:ref}`prop-locally-compact-subspaces`), so the subgroup $G_n$ is closed in $G_m$
({prf:ref}`prop-open-subgroups`(iii)). Let $F$ be a closed subset of $G_n$. Then $F$ is closed in $G_m$ for all
$m\geq n$, and $F\cap G_m$ is closed in $G_m$ for $m<n$. So $F$ is closed in $G$. Hence $G_n$ is closed in $G$, and $G$
induces the given topology on $G_n$.

*Open subgroups that are $\sigma$-compact.* We choose open $\sigma$-compact subgroups $H_n$ of $G_n$ with
$H_n\subseteq H_{n+1}$ for all $n$. If every $G_n$ is $\sigma$-compact, let $H_n=G_n$. In general, let $H_1$ be an open
$\sigma$-compact subgroup of $G_1$ ({prf:ref}`prop-locally-compact-permanence`(iii)). Given $H_n$, let $C$ be a
compact neighbourhood of the identity in $G_{n+1}$ with $C=C^{-1}$. The set $C\cup H_n$ is the union of an increasing sequence of compact
sets $C_k$, and we may assume that $C_k=C_k^{-1}$ and that $C_k$ contains the identity. The subgroup $H_{n+1}$ generated by
$\bigcup_kC_k$ is the union of the sets $C_k\cdots C_k$ with $k$ factors, which are compact. It contains $C$, so it is open
in $G_{n+1}$ ({prf:ref}`prop-open-subgroups`(i)).

*The union of the groups $H_n$.* Let $H=\bigcup_nH_n$, a subgroup of $G$. For every $n$ let $(C_{n,k})_{k\geq1}$ be an
exhaustion of $H_n$ by compact sets ({prf:ref}`thm-locally-compact-sigma-compact`), and let
$K_n=C_{1,n}\cup\cdots\cup C_{n,n}$, a compact subset of $H_n$. These sets increase, and their union is $H$. The set
$K_nK_n^{-1}$ is a compact subset of $H_n$, so it is contained in $C_{n,k}$ for some $k$, because the interiors of the
sets $C_{n,k}$ cover $H_n$. So $K_nK_n^{-1}\subseteq K_m$ for $m=\max(n,k)$, and the map $(x,y)\mapsto xy^{-1}$ from
$K_n\times K_n$ to $K_m$ is continuous, since $K_n$ and $K_m$ have the topologies induced by the topological group $G_m$.
By {prf:ref}`lem-k-omega-group-criterion`, $H$ is a $k_\omega$-group for the topology in which a set $A$ is closed if and
only if $A\cap K_n$ is closed in $K_n$ for every $n$. This topology is the final topology of the groups $H_n$. Indeed, if
$A\cap H_n$ is closed in $H_n$ for every $n$, then $A\cap K_n$ is closed in $K_n$ for every $n$. Conversely, suppose that
$A\cap K_n$ is closed in $K_n$ for every $n$. Since $C_{n,k}\subseteq K_{\max(n,k)}$, the set $A\cap C_{n,k}$ is closed in
$C_{n,k}$ for all $n$ and $k$. The topology of $H_n$ is coherent with the sets $C_{n,k}$, whose interiors cover $H_n$
({prf:ref}`prop-coherent-examples`(i)), so $A\cap H_n$ is closed in $H_n$. If every $G_n$ is $\sigma$-compact, then
$H=G$ and the proof is complete.

*The general case.* The group $H\cap G_n$ contains the open subgroup $H_n$ of $G_n$, so it is open in $G_n$
({prf:ref}`prop-open-subgroups`(i)). Hence $H$ is open in $G$. The topology that $G$ induces on $H$ is the topology
of the preceding step. For this, let $U\subseteq H$. If $U$ is open in $G$, then $U\cap H_n=(U\cap G_n)\cap H_n$ is open in
$H_n$ for every $n$. Conversely, if $U\cap H_m$ is open in $H_m$ for every $m$, then $U\cap H_m$ is open in $G_m$, and

$$
U\cap G_n=\bigcup_{m\geq n}\bigl((U\cap H_m)\cap G_n\bigr)
$$

is open in $G_n$ for every $n$. So $H$ is an open subset of $G$ on which $G$ induces a group topology.

Let $a\in G_k$. For $n\geq k$ the left translation by $a$ maps $G_n$ homeomorphically onto itself, and a set
$A\subseteq G$ is open as soon as $A\cap G_n$ is open in $G_n$ for all $n\geq k$. So the left translation by $a$ is a
homeomorphism of $G$, and similarly for the right translation by $a$ and for the inversion. Let $\mathcal{V}$ be the filter of the neighbourhoods of the
identity $e$ in $G$. It has a base of neighbourhoods of $e$ in $H$. Since $H$ is a topological group, $\mathcal{V}$
satisfies the conditions (i) and (ii) of {prf:ref}`thm-identity-neighbourhoods`, and it satisfies (iii) because
$x\mapsto axa^{-1}$ is a homeomorphism of $G$ that fixes $e$. By that theorem there is a group topology on $G$ for which
the neighbourhoods of every $a\in G$ are the sets $aU$ with $U\in\mathcal{V}$. In the final topology the neighbourhoods of
$a$ are the same sets, because the left translation by $a$ is a homeomorphism. So the final topology is a group topology.
The set $\{e\}$ is closed in $G$, since it is closed in every $G_n$. So $G$ is Hausdorff
({prf:ref}`prop-separation-axioms`).
:::

For example, $U(\infty)=\bigcup_nU(n)$ and the group $\bigcup_nGL_n(\mathbb{R})$ are $k_\omega$-groups for their final
topologies, and so is $\mathbb{R}^\infty$. If the groups $G_n$ are countable and discrete, the final topology is discrete.

:::{prf:theorem} Increasing unions of metrizable groups
:label: thm-union-metrizable-groups

Let $G_1\subseteq G_2\subseteq\cdots$ be metrizable topological groups such that every $G_n$ is a closed topological subgroup
of $G_{n+1}$, and let $G=\bigcup_nG_n$ have the topology in which a set $A$ is open if and only if $A\cap G_n$ is open in
$G_n$ for every $n$. Then $G$ is a topological group if and only if every $G_n$ is locally compact or there is $N$ such
that $G_N$ is open in $G_n$ for every $n\geq N$.
:::

:::{prf:proof}
*Sufficiency.* If every $G_n$ is locally compact, $G$ is a topological group by
{prf:ref}`thm-union-locally-compact-groups`. Suppose that $G_N$ is open in $G_n$ for every $n\geq N$. Then a set
$U\subseteq G_N$ that is open in $G_N$ is open in $G_n$ for $n\geq N$, and $U\cap G_n$ is open in $G_n$ for $n<N$. So
$G_N$ is open in $G$, and $G$ induces on it its group topology. As in the last part of the proof of
{prf:ref}`thm-union-locally-compact-groups`, with $G_N$ in the place of $H$, it follows that $G$ is a topological group.

*Necessity.* Suppose that some $G_k$ is not locally compact and that for every $N$ there is $n\geq N$ such that $G_N$
is not open in $G_n$. For $n\geq k$ the group $G_n$ is not locally compact, because it has the closed subgroup $G_k$
({prf:ref}`prop-locally-compact-permanence`(i)). If $G_N$ is not open in $G_n$, it is not open in $G_m$ for any
$m\geq n$. The final topology does not change when the sequence $(G_n)$ is replaced by a subsequence. So we may assume that
$G_1$ is not locally compact and that $G_n$ is not open in $G_{n+1}$ for every $n$.

Let $W_1\supseteq W_2\supseteq\cdots$ be a basis of neighbourhoods of the identity $e$ of $G_1$ that consists of closed
sets. Let $n\geq1$. The set $W_n$ is not compact, since otherwise $G_1$ would be locally compact. So there is a sequence
$(y_i)$ in $W_n$ with no convergent subsequence in $W_n$ ({prf:ref}`thm-compact-metric-spaces`). Since $W_n$ is closed in
$G_1$ and $G_1$ is closed in $G_{n+1}$, the sequence $(y_i)$ has no convergent subsequence in $G_{n+1}$. The subgroup $G_n$
has empty interior in $G_{n+1}$ ({prf:ref}`prop-open-subgroups`(i)), so there is a sequence $(x_i)$ in
$G_{n+1}\setminus G_n$ that converges to $e$. Let $Z_n=\{y_ix_i:i\geq1\}\subseteq G_{n+1}$. Then

$$
Z_n\cap G_n=\emptyset ,
$$

because $y_i\in G_1\subseteq G_n$ and $x_i\notin G_n$. The set $Z_n$ is closed in $G_{n+1}$. Otherwise there would be a
sequence in $Z_n$ that converges to a point $z\notin Z_n$. It takes infinitely many values, so after passing to a
subsequence it has the form $(y_{i_j}x_{i_j})_j$ with $i_1<i_2<\cdots$. Then
$y_{i_j}=(y_{i_j}x_{i_j})x_{i_j}^{-1}$ converges to $z$ in $G_{n+1}$, a contradiction.

We now define open sets $U_n$ of $G_n$ with $U_{n+1}\cap G_n=U_n$. Let $U_1=G_1$. Given $U_n$, choose an open set $O$ of
$G_{n+1}$ with $O\cap G_n=U_n$, and let $U_{n+1}=O\setminus Z_n$. It is open because $Z_n$ is closed, and
$U_{n+1}\cap G_n=U_n$ because $Z_n\cap G_n=\emptyset$. Let $U=\bigcup_nU_n$. Then $U\cap G_n=U_n$ for every $n$, so $U$ is
open in $G$, and $e\in U$.

Suppose that $G$ is a topological group. Then there is a neighbourhood $V$ of $e$ in $G$ with $VV\subseteq U$. Choose $n$
with $W_n\subseteq V\cap G_1$, and let $(x_i)$ and $(y_i)$ be the sequences chosen for this $n$. The set $V\cap G_{n+1}$ is
a neighbourhood of $e$ in $G_{n+1}$, so there is $i$ with $x_i\in V$. Then $y_ix_i\in VV\subseteq U$. But
$y_ix_i\in Z_n$, and $U\cap G_{n+1}=U_{n+1}$ is disjoint from $Z_n$, a contradiction.
:::

:::{prf:example}
:label: ex-union-not-group

Let $G_n=\mathbb{Q}\times\mathbb{R}^n$, where $\mathbb{Q}$ has the topology of a subspace of $\mathbb{R}$, and let $G_n$ be the
subgroup of $G_{n+1}$ of the elements whose last coordinate is $0$. The groups $G_n$ are metrizable, $G_n$ is closed and not
open in $G_{n+1}$, and $G_n$ is not locally compact. So the final topology on $\bigcup_nG_n$ is not a group topology. It is
strictly finer than the topology of the product $\mathbb{Q}\times\mathbb{R}^\infty$, which is a group topology and also
induces the given topologies on the groups $G_n$.
:::

% history

Spaces whose topology is determined by a sequence of compact sets occur in the work of Graev on free topological groups of
1948 {cite:p}`Graev1948`, in Milnor's construction of universal bundles, where the product of two countable CW complexes is
treated (Lemma 2.1, p. 272 of {cite}`Milnor1956`), and in the work of Morita on quotients of locally compact spaces, both
of 1956. Morita showed that the $k_\omega$-spaces are exactly the Hausdorff quotients of the locally compact Hausdorff
spaces with the Lindelöf property, and that they are paracompact and normal (Theorem 5 and Lemma 5, p. 546 of
{cite}`Morita1956D`). Franklin and Smith Thomas collected their properties in a survey of 1977, which gives the history of
the notion {cite:p}`FranklinSmithThomas1977`. Mack, Morris, and Ordman used $k_\omega$-groups in 1973 in the study of free
topological groups (Section 2 and Theorem 4 of {cite}`MackMorrisOrdman1973`).

In general the final topology on an increasing union of topological groups is not a group topology. Tatsuuma, Shimomura,
and Hirai gave an example in 1998, and proved that for a sequence of locally compact groups it is one
(Example 1.2 and Theorem 2.7 of {cite}`TatsuumaShimomuraHirai1998`). In the same year Yamasaki proved that for
metrizable groups the only other case is that one of the groups is open in all the following ones,
{prf:ref}`thm-union-metrizable-groups` (Theorem 4 of {cite}`Yamasaki1998`). In 2012 Banakh and Repovš studied the finest group
topology on an increasing union $\bigcup_nG_n$ for which the inclusions of the groups $G_n$ are continuous, and compared it with a direct
limit of uniform spaces {cite:p}`BanakhRepovs2012`.

The statements on $k_\omega$-spaces follow the survey of Franklin and Smith Thomas. The proof of
{prf:ref}`thm-union-locally-compact-groups` given here reduces it to $\sigma$-compact subgroups. The proof of
{prf:ref}`thm-union-metrizable-groups` follows the idea of that of Yamasaki.
