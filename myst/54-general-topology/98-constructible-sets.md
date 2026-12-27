(sec-constructible-sets)=
# Quasi-separated spaces and constructible sets

In spaces that are not Hausdorff spaces the intersection of two compact sets need not be compact. A subset of a topological space is called retrocompact if its intersection with every compact open set is compact, and the space is
quasi-separated if all its compact open subsets are retrocompact. The constructible sets are the sets that are obtained from the retrocompact open sets by finite unions, finite intersections, and complements. In a Noetherian space they
are the finite unions of locally closed sets ({prf:ref}`prop-constructible-noetherian`). In algebraic geometry the image of a polynomial map between affine spaces over an algebraically closed field is constructible for the Zariski topology, but it is in
general neither open nor closed.

The page treats the behaviour of these sets under maps and in subspaces, and locally constructible sets. A space is prespectral if its compact open subsets form a base. In a compact space that is quasi-separated and prespectral, every locally constructible
set is constructible ({prf:ref}`thm-locally-constructible-sets`). Spectral spaces have these properties ([](#sec-spectral-spaces)).
A *compact* space is not assumed to be a Hausdorff space.

(sec-retrocompact-sets)=
## Retrocompact sets and quasi-separated spaces

:::{prf:definition} Retrocompact set
:label: def-retrocompact-set

Let $X$ be a topological space. A set $A\subseteq X$ is *retrocompact* in $X$ if $A\cap U$ is compact for every compact open set $U\subseteq X$.
:::

:::{prf:proposition} Retrocompact sets
:label: prop-retrocompact-sets

Let $X$ and $Y$ be topological spaces.

1. Closed subsets and finite subsets of $X$ are retrocompact in $X$, and so is $X$. The union of a finite family of retrocompact sets is retrocompact. If $A\subseteq X$ is retrocompact and $U\subseteq X$ is a retrocompact open set, then $A\cap U$ is retrocompact. In particular the
   intersection of finitely many retrocompact open sets is a retrocompact open set.
1. If $X$ is a compact space, every retrocompact subset of $X$ is compact.
1. Let $f\colon X\to Y$ be an embedding such that $f(X)$ is retrocompact in $Y$. If $A$ is retrocompact in $X$, then $f(A)$ is retrocompact in $Y$.
1. Let $f\colon X\to Y$ be an open embedding, or a closed embedding such that $Y\setminus f(X)$ is compact. If $B$ is retrocompact in $Y$, then $f^{-1}(B)$ is retrocompact in $X$.

:::

:::{prf:proof}
We use {prf:ref}`prop-compact-sets`.

(1) The intersection of a compact set with a closed set is compact, and finite sets are compact. If $A_1,\dots,A_n$ are retrocompact and $V$ is compact and open, then $(A_1\cup\dots\cup A_n)\cap V$ is a finite union of compact sets. If $A$ and $U$ are retrocompact, $U$ is open, and
$V$ is compact and open, then $U\cap V$ is compact and open, and so $(A\cap U)\cap V=A\cap(U\cap V)$ is compact.

(2) The set $X$ is compact and open, and so $A=A\cap X$ is compact if $A$ is retrocompact.

(3) Let $V\subseteq Y$ be compact and open. Then $f(f^{-1}(V))=f(X)\cap V$ is compact. As $f$ is inducing, $f^{-1}(V)$ is a compact open subset of $X$. So $A\cap f^{-1}(V)$ is compact, and $f(A)\cap V=f(A\cap f^{-1}(V))$ is compact.

(4) Let $U\subseteq X$ be compact and open. Since $f$ is injective, $f(f^{-1}(B)\cap U)=B\cap f(U)$. It suffices to show that this set is compact. If $f$ is an open embedding, then $f(U)$ is compact and open in $Y$, and the claim holds. Suppose that $f$ is a closed embedding and that $Y\setminus f(X)$ is
compact, and let $W=f(U)\cup(Y\setminus f(X))$. This set is compact, and it is open because its complement $f(X\setminus U)$ is closed. So $B\cap W$ is compact. Its intersection with the closed set $f(X)$ is $B\cap f(U)$, which is therefore compact.
:::

:::{prf:definition} Quasi-separated space
:label: def-quasi-separated-space

A topological space $X$ is *quasi-separated* if $U\cap V$ is compact for all compact open sets $U,V\subseteq X$.
:::

:::{prf:proposition} Quasi-separated spaces
:label: prop-quasi-separated-spaces

Let $X$ be a topological space.

1. The space $X$ is quasi-separated if and only if every compact open subset of $X$ is retrocompact. If $X$ is compact and quasi-separated, then an open subset of $X$ is retrocompact if and only if it is compact.
1. Hausdorff spaces and Noetherian spaces are quasi-separated.
1. Every open subspace of a quasi-separated space is quasi-separated. Conversely, if $X$ is the union of a family $(U_i)_{i\in I}$ of retrocompact open sets and every subspace $U_i$ is quasi-separated, then $X$ is quasi-separated.
1. If the topology of $X$ has a base $\mathcal{B}$ such that $B\cap C$ is compact for all $B,C\in\mathcal{B}$, then $X$ is quasi-separated.

:::

:::{prf:proof}
(1) The first claim is the definition, and the second one follows from it and {prf:ref}`prop-retrocompact-sets`(2).

(2) In a Hausdorff space compact sets are closed ({prf:ref}`thm-compact-sets-hausdorff`), and so the intersection of two compact sets is compact. All subsets of a Noetherian space are compact by {prf:ref}`thm-noetherian-criteria`.

(3) The compact open subsets of an open subspace $U$ of $X$ are the compact open subsets of $X$ that are contained in $U$. This gives the first claim. For the second one let $V$ and $W$ be compact open subsets of $X$. For every $i\in I$ the sets $V\cap U_i$ and $W\cap U_i$ are compact open subsets of $U_i$, and so
$V\cap W\cap U_i$ is compact. The compact set $V$ is covered by finitely many of the sets $U_i$. So $V\cap W$ is a finite union of compact sets.

(4) Every $B=B\cap B$ in $\mathcal{B}$ is compact. A compact open set is the union of finitely many sets of $\mathcal{B}$ ({prf:ref}`prop-compact-bases`(2)). So the intersection of two compact open sets is a finite union of sets $B\cap C$ with $B,C\in\mathcal{B}$, and it is compact.
:::

:::{prf:definition} Prespectral space
:label: def-prespectral-space

A topological space is *prespectral* if its compact open subsets form a base of the topology.
:::

:::{prf:proposition} Prespectral spaces
:label: prop-prespectral-spaces

Let $X$ be a topological space.

1. The space $X$ is prespectral if and only if its topology has a base that consists of compact sets.
1. Let $X$ be prespectral, $K\subseteq X$ compact, and $U\subseteq X$ an open set with $K\subseteq U$. There is a compact open set $W$ with $K\subseteq W\subseteq U$. In particular $X$ is locally compact.
1. Noetherian spaces are prespectral. A Hausdorff space is prespectral if and only if it is locally compact and zero-dimensional.
1. If $X$ is prespectral, then so is every open subspace of $X$. If $X$ is the union of a family of open sets that are prespectral as subspaces, then $X$ is prespectral.
1. Let $X$ be prespectral and let $A$ be a retrocompact subset of $X$, for example a closed set. Then the subspace $A$ is prespectral, and its compact open subsets are the sets $A\cap U$ with $U\subseteq X$ compact and open.
1. Let $X$ be prespectral and let $f\colon X\to Y$ be a continuous open map to a topological space $Y$. Every compact open set $V\subseteq f(X)$ is the image of a compact open subset of $X$. If $f$ is surjective, then $Y$ is prespectral.
1. Let $X$ be prespectral and let $\mathcal{K}$ be the set of the compact open subsets of $X$, ordered by inclusion. The map $U\mapsto\{K\in\mathcal{K}:K\subseteq U\}$ is an isomorphism of ordered sets from the set of the open subsets of $X$ onto the set of all nonempty sets $\mathcal{I}\subseteq\mathcal{K}$ with the following
   properties: if $K,L\in\mathcal{I}$, then $K\cup L\in\mathcal{I}$, and if $K\in\mathcal{K}$, $L\in\mathcal{I}$, and $K\subseteq L$, then $K\in\mathcal{I}$.

:::

:::{prf:proof}
(1) If a base consists of compact sets, then all its members are compact open sets, and so the set of all compact open sets is a base too.

(2) For every $x\in K$ there is a compact open set $W_x$ with $x\in W_x\subseteq U$. Finitely many of these sets cover $K$. Let $W$ be their union. For $K=\{x\}$ this shows that $X$ is locally compact.

(3) Every open subset of a Noetherian space is compact by {prf:ref}`thm-noetherian-criteria`. Let $X$ be a Hausdorff space. If $X$ is prespectral, then it is locally compact by (2), and it is zero-dimensional because compact open sets are clopen ({prf:ref}`thm-compact-sets-hausdorff`). Conversely, suppose that $X$ is locally compact and
zero-dimensional, and let $U$ be an open neighbourhood of a point $x$. There are a compact neighbourhood $K\subseteq U$ of $x$ and a clopen set $D$ with $x\in D\subseteq K$. Then $D$ is a closed subset of a compact set, and so it is compact and open.

(4) If $U\subseteq X$ is open, the compact open subsets of $X$ that are contained in $U$ form a base of the subspace $U$. Now let $X$ be the union of a family of prespectral open subspaces. The compact open subsets of these subspaces are compact and open in $X$, and they form a base of $X$ ({prf:ref}`prop-local-on-the-source`(2)).

(5) Closed sets are retrocompact by {prf:ref}`prop-retrocompact-sets`(1). The sets $A\cap U$ with $U\subseteq X$ compact and open are compact, and they form a base of the subspace $A$. So a compact open subset of $A$ is a finite union of such sets ({prf:ref}`prop-compact-bases`(2)), and it has the form $A\cap U$ too, because finite unions of compact open sets are compact and open.

(6) The set $f^{-1}(V)$ is the union of a family $(U_i)_{i\in I}$ of compact open sets. The open sets $f(U_i)$ cover $V$, because $V\subseteq f(X)$. So $V=\bigcup_{i\in J}f(U_i)$ for a finite set $J\subseteq I$, and $V$ is the image of $\bigcup_{i\in J}U_i$. If $f$ is surjective, the images of the compact open subsets of $X$ are compact and open, and they form a base
of $Y$ ({prf:ref}`prop-basis-constructions`(4)).

(7) For an open set $U$ let $\mathcal{I}_U=\{K\in\mathcal{K}:K\subseteq U\}$. This set has the two properties and contains $\emptyset$. Since $U=\bigcup\mathcal{I}_U$, we have $U\subseteq V$ if and only if $\mathcal{I}_U\subseteq\mathcal{I}_V$. Now let $\mathcal{I}$ be a nonempty set with the two properties, and let $U=\bigcup\mathcal{I}$. Then
$\mathcal{I}\subseteq\mathcal{I}_U$. If $K\in\mathcal{I}_U$, then $K$ is covered by finitely many members of $\mathcal{I}$, and hence it is contained in a member of $\mathcal{I}$. So $K\in\mathcal{I}$.
:::

:::{prf:example} A space that is not quasi-separated
:label: ex-not-quasi-separated

Let $X=\mathbb{N}\cup\{a,b\}$ with two different points $a,b\notin\mathbb{N}$. We call a set $U\subseteq X$ open if $U\subseteq\mathbb{N}$ or if $\mathbb{N}\setminus U$ is finite. This is a topology, and $X$ is a compact $T_1$ space. The sets $\mathbb{N}\cup\{a\}$ and $\mathbb{N}\cup\{b\}$ are compact and open, because every
open set that contains $a$ or $b$ contains almost all elements of $\mathbb{N}$. Their intersection $\mathbb{N}$ is an infinite discrete subspace, so it is not compact. Hence $X$ is not quasi-separated, and the compact open set $\mathbb{N}\cup\{a\}$ is not retrocompact in $X$. The sets $\{n\}$ with $n\in\mathbb{N}$ and the sets
$\{a\}\cup(\mathbb{N}\setminus F)$ and $\{b\}\cup(\mathbb{N}\setminus F)$ with finite $F\subseteq\mathbb{N}$ form a base of compact open sets, so $X$ is prespectral.
:::

(sec-constructible-sets-properties)=
## Constructible sets

:::{prf:definition} Constructible set
:label: def-constructible-set

Let $X$ be a topological space. The set of the *constructible* subsets of $X$ is the smallest set $\mathcal{C}$ of subsets of $X$ with the following properties: every retrocompact open set belongs to $\mathcal{C}$, and if $A,B\in\mathcal{C}$, then $A\cup B\in\mathcal{C}$ and $X\setminus A\in\mathcal{C}$.
:::

:::{prf:proposition} Constructible sets
:label: prop-constructible-sets

Let $X$ be a topological space.

1. The sets $\emptyset$ and $X$ are constructible. If $A$ and $B$ are constructible, then so are $A\cup B$, $A\cap B$, and $A\setminus B$.
1. A set $A\subseteq X$ is constructible if and only if it is the union of a finite family of sets $U\setminus V$ with retrocompact open sets $U,V\subseteq X$.
1. Every constructible set is retrocompact in $X$.
1. An open set is constructible if and only if it is retrocompact. A closed set is constructible if and only if its complement is retrocompact.
1. Suppose that $X$ is compact and quasi-separated. A set $A\subseteq X$ is constructible if and only if it is the union of a finite family of sets $U\setminus V$ with compact open sets $U,V\subseteq X$. If $\mathcal{B}$ is a base of the topology that consists of compact sets, then every constructible set is a finite union
   of sets $B\setminus(C_1\cup\dots\cup C_n)$ with $n\in\mathbb{N}$ and $B,C_1,\dots,C_n\in\mathcal{B}$.

:::

:::{prf:proof}
Let $\mathcal{R}$ be the set of the retrocompact open subsets of $X$. By {prf:ref}`prop-retrocompact-sets`(1) it contains $\emptyset$ and $X$, and it is closed under finite unions and finite intersections.

(1) As $\emptyset\in\mathcal{R}$, the sets $\emptyset$ and $X$ are constructible. The other claims hold because $A\cap B=X\setminus((X\setminus A)\cup(X\setminus B))$ and $A\setminus B=A\cap(X\setminus B)$.

(2) By (1) all these unions are constructible. Let $\mathcal{G}$ be the set of these unions. It contains $\mathcal{R}$, because $U=U\setminus\emptyset$, and it is closed under finite unions. Let $A=\bigcup_{i\in I}(U_i\setminus V_i)$ with a finite set $I$ and $U_i,V_i\in\mathcal{R}$. A point $x$ belongs to $X\setminus A$ if and only if
for every $i\in I$ we have $x\in V_i$ or $x\notin U_i$. So
$$
X\setminus A=\bigcup_{J\subseteq I}\Bigl(\bigcap_{i\in J}V_i\setminus\bigcup_{i\in I\setminus J}U_i\Bigr),
$$
where the intersection for $J=\emptyset$ is $X$. Hence $X\setminus A\in\mathcal{G}$, and $\mathcal{G}$ contains all constructible sets.

(3) If $U,V\in\mathcal{R}$, then $U\setminus V=(X\setminus V)\cap U$ is the intersection of a closed set and a retrocompact open set, so it is retrocompact ({prf:ref}`prop-retrocompact-sets`(1)). By (2) every constructible set is a finite union of such sets.

(4) The first claim follows from (3) and the definition. The second one follows from the first, because a set is constructible if and only if its complement is.

(5) In this case $\mathcal{R}$ is the set of the compact open subsets of $X$ ({prf:ref}`prop-quasi-separated-spaces`(1)). So the first claim is (2). For the second one let $U$ and $V$ be compact and open. By {prf:ref}`prop-compact-bases`(2) there are $B_1,\dots,B_m,C_1,\dots,C_n\in\mathcal{B}$ with $U=B_1\cup\dots\cup B_m$ and $V=C_1\cup\dots\cup C_n$, and $U\setminus V$ is the
union of the sets $B_k\setminus(C_1\cup\dots\cup C_n)$.
:::

:::{prf:proposition} Constructible sets, maps, and subspaces
:label: prop-constructible-maps

Let $X$ be a topological space.

1. Let $f\colon X\to Y$ be a continuous map to a topological space $Y$ such that $f^{-1}(V)$ is retrocompact in $X$ for every retrocompact open set $V\subseteq Y$. If $B\subseteq Y$ is constructible, then $f^{-1}(B)$ is constructible.
1. Let $S\subseteq X$ be an open set, or a closed set with compact complement. If $A$ is constructible in $X$, then $A\cap S$ is constructible in the subspace $S$.
1. Let $S\subseteq X$ be a retrocompact open set, or a closed set such that $X\setminus S$ is retrocompact. If a subset $A$ of $S$ is constructible in the subspace $S$, then it is constructible in $X$.
1. Let $X$ be the union of finitely many retrocompact open sets $U_1,\dots,U_n$. A set $A\subseteq X$ is constructible in $X$ if and only if $A\cap U_k$ is constructible in $U_k$ for every $k$.

:::

:::{prf:proof}
(1) The set of all $B\subseteq Y$ for which $f^{-1}(B)$ is constructible contains the retrocompact open sets, and it is closed under finite unions and complements. So it contains every constructible set.

(2) By {prf:ref}`prop-retrocompact-sets`(4) we can apply (1) to the inclusion map of $S$.

(3) Let $\mathcal{D}$ be the set of all subsets of $S$ that are constructible in $X$. The set $S$ is constructible in $X$ by {prf:ref}`prop-constructible-sets`(4). Hence $\mathcal{D}$ is closed under finite unions, and $S\setminus A\in\mathcal{D}$ for every $A\in\mathcal{D}$. It remains to show that $\mathcal{D}$ contains
every retrocompact open subset $V$ of the space $S$. If $S$ is open and retrocompact, then $V$ is open and retrocompact in $X$ ({prf:ref}`prop-retrocompact-sets`(3)). Suppose now that $S$ is closed and $X\setminus S$ is retrocompact. Let $V'=V\cup(X\setminus S)$. The complement $S\setminus V$ of $V'$ is closed in $S$, hence
in $X$. So $V'$ is open. Let $W\subseteq X$ be compact and open. Then
$$
V'\cap W=\bigl(V\cap(S\cap W)\bigr)\cup\bigl((X\setminus S)\cap W\bigr).
$$
The set $S\cap W$ is a compact open subset of $S$, so $V\cap(S\cap W)$ is compact. The other set is compact because $X\setminus S$ is retrocompact. Hence $V'$ is a retrocompact open subset of $X$, and $V=V'\cap S$ is constructible in $X$.

(4) If $A$ is constructible in $X$, then $A\cap U_k$ is constructible in $U_k$ by (2). Conversely, if this holds for every $k$, the sets $A\cap U_k$ are constructible in $X$ by (3), and so is their union $A$.
:::

:::{prf:proposition} Constructible sets and irreducible sets
:label: prop-constructible-irreducible

Let $X$ be a topological space, $A\subseteq X$ the union of a finite family of locally closed sets, and $Z\subseteq X$ an irreducible closed set. Every constructible set is such a union. The set $A\cap Z$ is dense in $Z$ if and only if it contains a nonempty open subset of the space $Z$. If $x$ is a generic point of $Z$, this holds
if and only if $x\in A$.
:::

:::{prf:proof}
A set $U\setminus V$ with open sets $U$ and $V$ is locally closed. So every constructible set is a finite union of locally closed sets by {prf:ref}`prop-constructible-sets`(2).

Every nonempty open subset of $Z$ is dense in $Z$ by {prf:ref}`prop-irreducible-criteria`. Now suppose that $A\cap Z$ is dense in $Z$, and let $A=L_1\cup\dots\cup L_n$ with locally closed sets $L_k$. Then $Z$ is the union of the closed sets $\overline{L_k\cap Z}$. Since $Z$ is irreducible, $Z=\overline{L_k\cap Z}$ for some $k$. The set
$L_k\cap Z$ is locally closed, so it is open in its closure $Z$ ({prf:ref}`prop-locally-closed`). It is not empty, because $Z$ is not empty.

Let $x$ be a generic point of $Z$. It belongs to every nonempty open subset of the space $Z$ ({prf:ref}`prop-generic-points`(2)). So $x\in A$ if $A\cap Z$ contains such a set. Conversely, if $x\in A$, then $A\cap Z$ is dense in $Z=\overline{\{x\}}$.
:::

:::{prf:proposition} Constructible sets in Noetherian spaces
:label: prop-constructible-noetherian

Let $X$ be a Noetherian space.

1. All subsets of $X$ are retrocompact. A set $A\subseteq X$ is constructible if and only if it is the union of a finite family of locally closed sets.
1. A set $A\subseteq X$ is constructible if and only if, for every irreducible closed set $Z\subseteq X$, either $A\cap Z$ is not dense in $Z$ or $A\cap Z$ contains a nonempty open subset of the space $Z$.
1. If $f\colon Y\to X$ is a continuous map from a Noetherian space $Y$, then $f^{-1}(A)$ is constructible for every constructible set $A\subseteq X$.

:::

:::{prf:proof}
(1) All subsets of $X$ are compact by {prf:ref}`thm-noetherian-criteria`, and so they are retrocompact. In particular all open sets are constructible, and locally closed sets are constructible too. The claim now follows from {prf:ref}`prop-constructible-sets`(2).

(2) The condition is necessary by {prf:ref}`prop-constructible-irreducible`. Suppose that it holds and that $A$ is not constructible. By {prf:ref}`thm-noetherian-criteria` there is a minimal element $F$ of the set of all closed sets $F\subseteq X$ for which $A\cap F$ is not constructible. The set $F$ is not empty. If $F$ is not
irreducible, then $F=F_1\cup F_2$ with closed proper subsets of $F$ ({prf:ref}`prop-irreducible-criteria`). The sets $A\cap F_1$ and $A\cap F_2$ are constructible, and so is their union $A\cap F$, a contradiction. So $F$ is irreducible. If $A\cap F$ is not dense in $F$, then its closure $G$ is a closed proper subset of $F$, and
$A\cap F=A\cap G$ is constructible, a contradiction. Otherwise $A\cap F$ contains a nonempty open subset $U$ of $F$. The set $U$ is locally closed in $X$, and $F\setminus U$ is a closed proper subset of $F$. So $A\cap F=U\cup(A\cap(F\setminus U))$ is constructible, again a contradiction.

(3) All open subsets of $Y$ are retrocompact by (1). So we can apply {prf:ref}`prop-constructible-maps`(1).
:::

(sec-locally-constructible-sets)=
## Locally constructible sets

:::{prf:definition} Locally constructible set
:label: def-locally-constructible-set

Let $X$ be a topological space. A set $A\subseteq X$ is *locally constructible* in $X$ if every point of $X$ has an open neighbourhood $U$ such that $A\cap U$ is a constructible subset of the space $U$.
:::

:::{prf:theorem} Locally constructible sets
:label: thm-locally-constructible-sets

Let $X$ be a topological space.

1. Every constructible subset of $X$ is locally constructible. If $A$ and $B$ are locally constructible, then so are $A\cup B$, $A\cap B$, and $X\setminus A$. If $f\colon Y\to X$ is an open embedding, then $f^{-1}(A)$ is locally constructible in $Y$.
1. Let $(U_i)_{i\in I}$ be a family of open sets with union $X$. A set $A\subseteq X$ is locally constructible if and only if $A\cap U_i$ is locally constructible in $U_i$ for every $i\in I$.

Suppose now that $X$ is quasi-separated and prespectral.

- (3) A locally constructible set that is contained in a compact subset of $X$ is constructible. In particular, if $X$ is compact, a subset of $X$ is locally constructible if and only if it is constructible.
- (4) Let $(U_i)_{i\in I}$ be a family of compact open sets with union $X$. A set $A\subseteq X$ is locally constructible if and only if $A\cap U_i$ is constructible in $X$ for every $i\in I$.
- (5) Every locally constructible subset of $X$ is retrocompact.

:::

:::{prf:proof}
(1) For a constructible set we can take $U=X$. Let $A$ and $B$ be locally constructible and $x\in X$. There are open neighbourhoods $U$ and $V$ of $x$ such that $A\cap U$ is constructible in $U$ and $B\cap V$ is constructible in $V$. By {prf:ref}`prop-constructible-maps`(2) the sets $A\cap U\cap V$ and $B\cap U\cap V$ are constructible in $U\cap V$, and so are their
union, their intersection, and the complement of the first one in $U\cap V$. For the last claim we may assume that $Y$ is an open subspace of $X$ and $f$ the inclusion map. For $x\in Y$ and $U$ as before, the set $A\cap U\cap Y$ is constructible in $U\cap Y$.

(2) If $A$ is locally constructible, then so are the sets $A\cap U_i$ in $U_i$, by (1). The converse holds because an open neighbourhood of a point in $U_i$ is an open neighbourhood in $X$.

(3) Let $A$ be locally constructible and $A\subseteq K$ with a compact set $K$. Every $x\in K$ has an open neighbourhood $U$ such that $A\cap U$ is constructible in $U$, and there is a compact open set $V_x$ with $x\in V_x\subseteq U$. By {prf:ref}`prop-constructible-maps`(2) the set $A\cap V_x$ is constructible in $V_x$. As $X$ is quasi-separated, $V_x$ is
retrocompact in $X$, and so $A\cap V_x$ is constructible in $X$ ({prf:ref}`prop-constructible-maps`(3)). Finitely many of the sets $V_x$ cover $K$, and $A$ is the union of the corresponding sets $A\cap V_x$.

(4) Compact open sets are constructible, because $X$ is quasi-separated. So if $A$ is locally constructible, then $A\cap U_i$ is locally constructible by (1), and it is constructible by (3). Conversely, if $A\cap U_i$ is constructible in $X$, then it is constructible in $U_i$ by {prf:ref}`prop-constructible-maps`(2). If this holds for every $i\in I$, then $A$ is
locally constructible.

(5) Let $A$ be locally constructible and $U$ compact and open. By (4), applied to the family of all compact open sets, $A\cap U$ is constructible. Hence it is retrocompact ({prf:ref}`prop-constructible-sets`(3)), and $A\cap U=(A\cap U)\cap U$ is compact.
:::

:::{prf:example} Constructible sets
:label: ex-constructible-sets

1. Let $X$ be an infinite set with the cofinite topology. It is a Noetherian space by {prf:ref}`ex-noetherian-spaces`. Its locally closed sets are finite or have a finite complement. So the constructible subsets of $X$ are the finite sets and their complements.
1. Let $X$ be a compact Hausdorff space. By {prf:ref}`prop-quasi-separated-spaces` the retrocompact open sets are the compact open sets, which are the clopen sets. Hence the constructible subsets of $X$ are the clopen sets.
1. By (2) the only constructible subsets of $[0,1]$ are $\emptyset$ and $[0,1]$. But $A=[0,\tfrac12]$ is locally constructible in $[0,1]$. The space $U=[0,1)$ is a connected Hausdorff space and not compact, so $\emptyset$ is its only compact open subset. Hence all subsets of $U$ are retrocompact in $U$, and the closed set $A$ is
   constructible in $U$. In the same way $A\cap(0,1]$ is constructible in $(0,1]$. So the last claim of {prf:ref}`thm-locally-constructible-sets`(3) is not true for all compact Hausdorff spaces.

:::

% history

Retrocompact, constructible, and locally constructible sets are defined in the preliminaries to
the third chapter of the *Éléments de géométrie algébrique*, of 1961. The results on this page
on subspaces, on finite covers, and on Noetherian spaces are proved there (Chapitre 0, 9.1 and 9.2
of {cite}`EGAIII1`). These preliminaries also single out the spaces in which the intersection of
two compact open sets is compact, without a name for them (Chapitre 0, 9.1.6 of {cite}`EGAIII1`).
Hochster called them *semispectral* in his paper on spectral spaces, and he showed that the
quasi-separated spaces that are covered by spectral open subspaces are, up to homeomorphism, the
open subspaces of spectral spaces, and that they are the underlying spaces of separated schemes
(Section 12 and Proposition 16 of {cite}`Hochster1969`). The terminology is not uniform. The
Stacks Project uses the names of this page, and notes that the constructible sets are called
globally constructible in the second edition of the first chapter of the *Éléments* (Tag 04ZC of
{cite}`StacksProject`). The book of Görtz and Wedhorn also has this name, and there the locally
constructible sets are called constructible (Definition 10.39 of {cite}`GortzWedhorn2020`). For
Noetherian spaces there is no difference. The word *prespectral* is from Mathlib. Stone proved in
1937 that a prespectral $T_0$ space with two further properties is determined by the lattice of
its compact open subsets, and that its open sets correspond to the ideals of this lattice (Theorem
16 of {cite}`Stone1937Lattices`).

% formalisation-note

The notions of this page are formalised in Mathlib, in the files `QuasiSeparated.lean` (by Andrew Yang), `Spectral/Prespectral.lean` (by Andrew Yang), and `Constructible.lean` (by Yaël Dillies) of the folder `Topology`. The characterisations for Noetherian spaces and the relation to irreducible sets are not in Mathlib.
