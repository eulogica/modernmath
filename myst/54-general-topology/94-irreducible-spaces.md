(sec-irreducible-spaces)=
# Irreducible spaces

A topological space is irreducible if it is not empty and any two nonempty open subsets have a common point. A Hausdorff space with this property has only one point ({prf:ref}`prop-irreducible-hausdorff`). For spaces with few open sets, such as
infinite sets with the cofinite topology, algebraic varieties with the Zariski topology, or spaces of prime ideals, the notion takes the place of connectedness. Every space is the union of its maximal irreducible subsets, which are closed and are
called its irreducible components ({prf:ref}`thm-irreducible-components`). In contrast to connected components they can overlap.

This page contains the elementary properties of irreducible sets and components. [](#sec-sober-spaces) and [](#sec-noetherian-spaces) apply them to sober spaces and to Noetherian spaces.

:::{prf:definition} Irreducible space, irreducible set
:label: def-irreducible-space

A topological space $X$ is *preirreducible* if $U\cap V\neq\emptyset$ for all nonempty open sets $U,V\subseteq X$. It is *irreducible* if it is preirreducible and not empty. A subset $A$ of a topological space $X$ is *preirreducible*, or
*irreducible*, if it is so as a subspace of $X$. So $A$ is preirreducible if and only if $U\cap V$ meets $A$ for all open sets $U,V\subseteq X$ that meet $A$.
:::

Every subset with exactly one point is irreducible.

:::{prf:proposition} Criteria for irreducible sets
:label: prop-irreducible-criteria

Let $X$ be a topological space and $A\subseteq X$. The following are equivalent:

- (a) $A$ is irreducible;
- (b) for every finite set $\mathcal{U}$ of open subsets of $X$ that meet $A$, there is a point of $A$ that belongs to every $U\in\mathcal{U}$;
- (c) if $\mathcal{F}$ is a finite set of closed subsets of $X$ and $A\subseteq\bigcup\mathcal{F}$, then $A\subseteq F$ for some $F\in\mathcal{F}$;
- (d) $A$ is not empty, and it is not the union of two closed subsets of the subspace $A$ that are both different from $A$;
- (e) $A$ is not empty, and every nonempty open subset of the subspace $A$ is dense in $A$;
- (f) $A$ is not empty, and every nonempty open subset of the subspace $A$ is connected.

In particular every irreducible set is connected.
:::

:::{prf:proof}
(a) implies (b) by induction on the number of elements of $\mathcal{U}$. For $\mathcal{U}=\emptyset$ the claim is that $A\neq\emptyset$. If $\mathcal{U}=\mathcal{U}'\cup\{U\}$ and the claim holds for $\mathcal{U}'$, then the open sets
$\bigcap\mathcal{U}'$ and $U$ meet $A$, and so does their intersection.

(b) implies (c). If no $F\in\mathcal{F}$ contains $A$, then the open sets $X\setminus F$ with $F\in\mathcal{F}$ meet $A$. By (b) a point of $A$ belongs to none of the sets $F$, which contradicts $A\subseteq\bigcup\mathcal{F}$.

(c) implies (d). For $\mathcal{F}=\emptyset$ we obtain $A\neq\emptyset$. Let $A=A_1\cup A_2$ with $A_i$ closed in $A$. There are closed sets $F_i\subseteq X$ with $A_i=F_i\cap A$, and $A\subseteq F_1\cup F_2$. By (c) we have $A\subseteq F_i$, that
is $A_i=A$, for some $i$.

(d) implies (e). Let $W$ be a nonempty open subset of the subspace $A$, and let $F$ be its closure in $A$. Then $A=(A\setminus W)\cup F$ and $A\setminus W\neq A$. So $F=A$.

(e) implies (f). Suppose that a nonempty open subset of $A$ is the union of two disjoint nonempty sets $W_1$ and $W_2$ that are open in it. Then $W_1$ and $W_2$ are open in $A$, and $W_1$ is not dense in $A$.

(f) implies (a). Let $U,V\subseteq X$ be open sets that meet $A$. The set $(U\cup V)\cap A$ is open in $A$ and connected, and it is the union of its nonempty open subsets $U\cap A$ and $V\cap A$. So these are not disjoint.

The last claim is (f) for the open subset $A$ of $A$.
:::

:::{prf:proposition} Closure and open subsets of irreducible sets
:label: prop-irreducible-closure

Let $X$ be a topological space.

1. A set $A\subseteq X$ is irreducible if and only if $\overline{A}$ is irreducible.
1. Let $A\subseteq X$ be irreducible, and let $U\subseteq X$ be an open set that meets $A$. Every set $B$ with $U\cap A\subseteq B\subseteq\overline{A}$ is irreducible, and $\overline{B}=\overline{A}$.
1. Let $U\subseteq X$ be open. The map $Z\mapsto Z\cap U$ is a bijection from the set of the irreducible closed subsets of $X$ that meet $U$ onto the set of the irreducible closed subsets of the space $U$. The inverse map sends $Y$ to its closure
   $\overline{Y}$ in $X$. Both maps preserve inclusions.

:::

:::{prf:proof}
(1) An open set meets $\overline{A}$ if and only if it meets $A$. So $U\cap V$ meets $A$ for all open sets $U$ and $V$ that meet $A$ if and only if the same holds for $\overline{A}$.

(2) Let $V$ and $W$ be open sets that meet $B$. Then they meet $\overline{A}$, hence $A$. By {prf:ref}`prop-irreducible-criteria`(b) there is a point of $A$ in $U\cap V\cap W$, and it belongs to $B$. The same argument with $V=W=X$ shows that $B$
is not empty. So $B$ is irreducible. The set $U\cap A$ is dense in $A$ by {prf:ref}`prop-irreducible-criteria`(e), so $\overline{A}\subseteq\overline{U\cap A}\subseteq\overline{B}\subseteq\overline{A}$.

(3) Let $Z$ be an irreducible closed subset of $X$ that meets $U$. By (2) the set $Z\cap U$ is irreducible, and its closure in $X$ is $Z$. It is closed in $U$. Conversely let $Y$ be an irreducible closed subset of $U$. Then $\overline{Y}$ is irreducible by
(1), it meets $U$, and $\overline{Y}\cap U$ is the closure of $Y$ in $U$ ({prf:ref}`prop-subspace-closure`), that is $Y$. Clearly both maps preserve inclusions.
:::

:::{prf:proposition} Images, products, and inverse images
:label: prop-irreducible-images

1. Let $f\colon X\to Y$ be a continuous map between topological spaces. If $A\subseteq X$ is irreducible, then $f(A)$ is irreducible.
1. Let $(X_i)_{i\in I}$ be a family of topological spaces and $A_i\subseteq X_i$ an irreducible set for every $i\in I$. Then $\prod_{i\in I}A_i$ is an irreducible subset of $\prod_{i\in I}X_i$. In particular a product of irreducible spaces is
   irreducible.
1. Let $f\colon X\to Y$ be an open map between topological spaces, and let $B\subseteq Y$ be irreducible. If the set of the points $y\in B$ for which $f^{-1}(\{y\})$ is irreducible is dense in $B$, then $f^{-1}(B)$ is irreducible.

:::

:::{prf:proof}
(1) Let $U,V\subseteq Y$ be open sets that meet $f(A)$. The open sets $f^{-1}(U)$ and $f^{-1}(V)$ meet $A$, so there is $x\in A$ with $f(x)\in U\cap V$. Also $f(A)\neq\emptyset$.

(2) The product is not empty by the axiom of choice. Let $U$ and $V$ be open sets that meet $\prod_iA_i$. By {prf:ref}`prop-product-topology`(2) they contain products $\prod_iU_i$ and $\prod_iV_i$ of open sets that meet $\prod_iA_i$, where
$U_i=V_i=X_i$ for all but finitely many $i$. For every $i$ the sets $U_i$ and $V_i$ meet $A_i$, so there is a point $x_i\in A_i\cap U_i\cap V_i$. The point $(x_i)_{i\in I}$ belongs to $U\cap V$.

(3) Let $U,V\subseteq X$ be open sets that meet $f^{-1}(B)$. Then $f(U)$ and $f(V)$ are open sets that meet $B$. So $B\cap f(U)\cap f(V)$ is a nonempty open subset of $B$, and it contains a point $y$ whose fibre $f^{-1}(\{y\})$ is irreducible. The sets
$U$ and $V$ meet this fibre, and so does $U\cap V$. Hence $U\cap V$ meets $f^{-1}(B)$. Since $B$ is not empty, it contains a point whose fibre is irreducible, and so $f^{-1}(B)$ is not empty either.
:::

:::{prf:proposition} Covers by irreducible open sets
:label: prop-irreducible-open-cover

Let $X$ be a nonempty topological space. The following are equivalent:

- (a) $X$ is irreducible;
- (b) $X$ is the union of a family of irreducible open sets any two of which have a common point;
- (c) $X$ is connected, and every point of $X$ has an irreducible open neighbourhood.

:::

:::{prf:proof}
Clearly (a) implies (b), and (a) implies (c) by {prf:ref}`prop-irreducible-criteria`.

(b) implies (a). Let $(U_i)_{i\in I}$ be such a family, and let $V$ and $W$ be nonempty open subsets of $X$. There are $i,j\in I$ such that $V$ meets $U_i$ and $W$ meets $U_j$. The sets $V\cap U_i$ and $U_i\cap U_j$ are open and not empty, and $U_i$ is
irreducible. So $V$ meets $U_i\cap U_j$, and likewise $W$ meets $U_i\cap U_j$. Therefore $V\cap U_i$ and $W\cap U_i$ are nonempty open subsets of the irreducible space $U_i$, and $V\cap W\neq\emptyset$.

(c) implies (b). Let $(U_i)_{i\in I}$ be the family of all irreducible open subsets of $X$, and write $i\sim j$ if $U_i\cap U_j\neq\emptyset$. This relation is transitive: if $i\sim j$ and $j\sim k$, then $U_i\cap U_j$ and $U_j\cap U_k$ are nonempty open
subsets of the irreducible space $U_j$, so they have a common point, and $i\sim k$. By {prf:ref}`prop-connected-chains`(2) any two indices are connected by a finite chain $i_0\sim i_1\sim\dots\sim i_n$. Hence $i\sim j$ for all $i,j\in I$.
:::

:::{prf:proposition} Irreducible sets in Hausdorff spaces
:label: prop-irreducible-hausdorff

Let $X$ be a topological space and $A$ a nonempty subset of $X$.

1. If $X$ is an $R_1$ space, then $A$ is irreducible if and only if any two points of $A$ are inseparable, and if and only if $A\subseteq\overline{\{x\}}$ for every $x\in A$.
1. If $X$ is a Hausdorff space, then $A$ is irreducible if and only if it has exactly one point.
1. A continuous map from an irreducible space to a Hausdorff space is constant.

:::

:::{prf:proof}
(1) Let $A$ be irreducible. Two points of $A$ do not have disjoint neighbourhoods, so they are inseparable. If any two points of $A$ are inseparable, then $A\subseteq\overline{\{x\}}$ for every $x\in A$ ({prf:ref}`prop-inseparable-points`(1)).
Finally suppose that $A\subseteq\overline{\{x\}}$ for every $x\in A$, and let $U$ and $V$ be open sets that contain $y\in A$ and $z\in A$ respectively. Since $z\in\overline{\{y\}}$, the open set $V$ contains $y$. So $y\in A\cap U\cap V$.

(2) A Hausdorff space is an $R_1$ space and a $T_0$ space ({prf:ref}`thm-hausdorff-criteria`), and inseparable points of a $T_0$ space are equal.

(3) The image of an irreducible space is irreducible by {prf:ref}`prop-irreducible-images`(1), so it has exactly one point by (2).
:::

:::{prf:example} Irreducible spaces
:label: ex-irreducible-spaces

1. Let $X$ be an infinite set with the cofinite topology, whose closed sets are $X$ and the finite subsets of $X$. Then $X$ is an irreducible $T_1$ space. Indeed, the union of two finite sets is not $X$.
1. Every nonempty indiscrete space is irreducible.
1. Let $X$ be a preordered set with the upper set topology. A subset $A$ of $X$ is irreducible if and only if it is not empty and for all $x,y\in A$ there is $z\in A$ with $x\le z$ and $y\le z$. If $A$ is irreducible, the sets $[x,\to)$ and $[y,\to)$ are
   open and meet $A$, so there is such a point $z$. Conversely let $U$ and $V$ be upper sets, $x\in A\cap U$, and $y\in A\cap V$. If $z\in A$, $x\le z$, and $y\le z$, then $z\in A\cap U\cap V$.

:::

:::{prf:definition} Irreducible component
:label: def-irreducible-component

Let $X$ be a topological space. An *irreducible component* of $X$ is a maximal element of the set of the irreducible subsets of $X$, ordered by inclusion.
:::

:::{prf:theorem} Irreducible components
:label: thm-irreducible-components

Let $X$ be a topological space.

1. Every irreducible subset of $X$ is contained in an irreducible component of $X$. In particular $X$ is the union of its irreducible components.
1. The irreducible components of $X$ are closed in $X$. They are the maximal elements of the set of the irreducible closed subsets of $X$.
1. Every irreducible component of $X$ is contained in a connected component of $X$.
1. If $X$ is the union of a finite set $\mathcal{F}$ of irreducible closed subsets and no element of $\mathcal{F}$ is contained in another one, then $\mathcal{F}$ is the set of the irreducible components of $X$.

:::

:::{prf:proof}
(1) Let $A\subseteq X$ be irreducible. We apply Zorn's lemma to the set of the irreducible subsets of $X$ that contain $A$. Let $\mathcal{C}$ be a nonempty chain of such sets, $E=\bigcup\mathcal{C}$, and let $U$ and $V$ be open sets that meet $E$. Then $U$ meets
some $C\in\mathcal{C}$, and $V$ meets some $D\in\mathcal{C}$. The larger one of $C$ and $D$ meets both $U$ and $V$, and so it meets $U\cap V$. Hence $E$ is irreducible, and it is an upper bound of $\mathcal{C}$. So there is a maximal irreducible set that contains $A$.
The second claim follows because the sets with one point are irreducible.

(2) If $A$ is an irreducible component, $\overline{A}$ is irreducible by {prf:ref}`prop-irreducible-closure`(1), so $\overline{A}=A$. An irreducible closed set that is maximal among the irreducible closed sets is contained in an irreducible component by (1), and
it is equal to it, because the component is closed.

(3) Irreducible sets are connected ({prf:ref}`prop-irreducible-criteria`), and every nonempty connected set is contained in a connected component ({prf:ref}`prop-connected-components`(1)).

(4) If $A\subseteq X$ is irreducible, then $A\subseteq F$ for some $F\in\mathcal{F}$ by {prf:ref}`prop-irreducible-criteria`(c). So every irreducible component belongs to $\mathcal{F}$. Conversely let $F\in\mathcal{F}$. By (1) there is an irreducible component
$F'$ that contains $F$. It belongs to $\mathcal{F}$, so $F=F'$.
:::

:::{prf:proposition} Finitely many irreducible components
:label: prop-finitely-many-components

Let $X$ be a topological space and $Z$ an irreducible component of $X$.

1. If $Z$ is contained in the union of a finite set $\mathcal{S}$ of irreducible components of $X$, then $Z\in\mathcal{S}$.
1. Suppose that $X$ has only finitely many irreducible components, and let $U$ be the complement of the union of the components different from $Z$. Then $U$ is open and not empty, and $\overline{U}=Z$. So $Z$ is the closure of a nonempty open subset of $X$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-irreducible-criteria`(c) the set $Z$ is contained in some $S\in\mathcal{S}$, and $Z=S$ because $Z$ is maximal.

(2) The components are closed, so $U$ is open. As $X$ is the union of its components, $U\subseteq Z$. By (1) the set $Z$ is not contained in the union of the other components, so $U\neq\emptyset$. Now $\overline{U}=Z$ by {prf:ref}`prop-irreducible-closure`(2).
:::

:::{prf:proposition} Irreducible components and maps
:label: prop-irreducible-components-maps

Let $X$ and $Y$ be topological spaces.

1. Let $U\subseteq X$ be open. The map $Z\mapsto Z\cap U$ is a bijection from the set of the irreducible components of $X$ that meet $U$ onto the set of the irreducible components of $U$.
1. Let $f\colon X\to Y$ be continuous and surjective. If $X$ has only finitely many irreducible components, then $Y$ has at most as many irreducible components as $X$.
1. Let $f\colon X\to Y$ be continuous and open, and suppose that $f^{-1}(\{y\})$ is irreducible for every $y\in Y$. Then $Z\mapsto f^{-1}(Z)$ is a bijection from the set of the irreducible components of $Y$ onto the set of the irreducible components of $X$. The
   inverse map sends $W$ to $f(W)$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-irreducible-closure`(3) the map $Z\mapsto Z\cap U$ is an isomorphism between the ordered set of the irreducible closed subsets of $X$ that meet $U$ and the ordered set of the irreducible closed subsets of $U$. An irreducible closed set
that contains a set that meets $U$ meets $U$ as well. So the maximal elements of the first ordered set are the irreducible components of $X$ that meet $U$, by {prf:ref}`thm-irreducible-components`(2).

(2) Let $X_1,\dots,X_n$ be the irreducible components of $X$. By {prf:ref}`prop-irreducible-images`(1) and {prf:ref}`prop-irreducible-closure`(1) the sets $\overline{f(X_i)}$ are irreducible, and their union is $Y$. The maximal ones among them
satisfy the hypothesis of {prf:ref}`thm-irreducible-components`(4).

(3) The fibres are not empty, so $f$ is surjective and $f(f^{-1}(B))=B$ for every $B\subseteq Y$. If $B\subseteq Y$ is irreducible, so is $f^{-1}(B)$, by {prf:ref}`prop-irreducible-images`(3).

Let $W$ be an irreducible component of $X$. Then $f(W)$ is irreducible. If $B\subseteq Y$ is irreducible and contains $f(W)$, then $f^{-1}(B)$ is irreducible and contains $W$, so $f^{-1}(B)=W$ and $B=f(W)$. Hence $f(W)$ is an irreducible component of $Y$, and
$f^{-1}(f(W))=W$.

Let $Z$ be an irreducible component of $Y$. The irreducible set $f^{-1}(Z)$ is contained in an irreducible component $W$ of $X$. Then $Z\subseteq f(W)$, so $Z=f(W)$ and $f^{-1}(Z)=W$. Therefore the two maps are well defined and inverse to each other.
:::

% history

The notion comes from algebraic geometry, where a variety is irreducible if it is not the union of
two proper subvarieties. Serre's paper of 1955 on coherent algebraic sheaves defines irreducible
topological spaces by this condition on closed sets. It proves
{prf:ref}`prop-irreducible-open-cover` for finite covers, and it uses the words *irreducible
components* for the members of the decomposition of a space with the descending chain condition
for closed sets (no. 30 of {cite}`Serre1955`). The preliminary chapter of Grothendieck's
*\'Eléments de géométrie algébrique*, of 1960, defines the irreducible components of an arbitrary
space as the maximal irreducible subsets. It contains the equivalence of the conditions (a) and
(b) in {prf:ref}`prop-irreducible-open-cover`, for arbitrary covers, and the statement on open
subsets in {prf:ref}`prop-irreducible-components-maps` (Chapitre 0, 2.1 of {cite}`EGAI`). Many of
the results on this page are exercises in the book of Atiyah and Macdonald (Chapter 1, Exercises
19 and 20 of {cite}`AtiyahMacdonald1969`), or are proved in the book of G\"ortz and Wedhorn
(Section (1.5) of {cite}`GortzWedhorn2020`) and in the Stacks Project (Tag 004U of
{cite}`StacksProject`). The statement on products is in the book of Goubault-Larrecq (Proposition
8.4.7 of {cite}`GoubaultLarrecq2013`).

% formalisation-note

The definitions and most of the results are formalised in Mathlib, in the file `Irreducible.lean` of the folder `Topology` (by Johannes H\"olzl, Mario Carneiro, and Yury Kudryashov). The statements on Hausdorff spaces are in `Separation/Hausdorff.lean`, and the ordered set of the irreducible
closed subsets is in `Sets/Closeds.lean`. The proposition on covers by irreducible open sets and the statement on products are not in Mathlib.
