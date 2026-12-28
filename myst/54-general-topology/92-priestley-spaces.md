---
description: "Priestley spaces are compact ordered spaces dual to bounded distributive lattices: each such lattice is the lattice of clopen upper sets of one of them."
---

(sec-priestley-spaces)=
# Priestley spaces

A Priestley space is a compact space with a partial order such that points $x\not\le y$ are separated by a clopen upper set. Its clopen upper sets form a bounded distributive lattice. Conversely, the
prime filters of a bounded distributive lattice form a Priestley space, whose lattice of clopen upper sets is isomorphic to the given lattice ({prf:ref}`thm-priestley-representation`). Every Priestley space
is obtained in this way, up to isomorphism ({prf:ref}`thm-priestley-duality-spaces`), and lattice homomorphisms correspond to continuous order-preserving maps ({prf:ref}`thm-priestley-duality-maps`). For Boolean
algebras the order of the space is the equality relation ({prf:ref}`ex-priestley-spaces`).

Lattices, prime filters, and homomorphisms of lattices are defined on [](#sec-heyting-algebras). A bounded lattice has a least element $0$ and a greatest element $1$. We write
$[x,\to)=\{y:x\le y\}$ and $(\leftarrow,x]=\{y:y\le x\}$. Upper sets, lower sets, and closed orders are on [](#sec-closed-orders).

:::{prf:definition} Totally order-disconnected space, Priestley space
:label: def-priestley-space

Let $X$ be a topological space with a partial order $\le$. The space $X$ is *totally order-disconnected* if for all $x,y\in X$ with $x\not\le y$ there is a clopen upper set $U\subseteq X$ with $x\in U$ and
$y\notin U$. A *Priestley space* is a compact totally order-disconnected space.
:::

:::{prf:proposition} Totally order-disconnected spaces
:label: prop-totally-order-disconnected

1. Let $X$ be a totally order-disconnected space. If $x\not\le y$, there is a clopen lower set that contains $y$ and does not contain $x$. If $x\neq y$, there is a clopen set $U$ with $x\in U$ and $y\notin U$ that is an upper
   set or a lower set.
1. Every totally order-disconnected space is a totally separated space with a closed order. In particular it is a Hausdorff space.
1. Subspaces of totally order-disconnected spaces, with the restricted order, and products of totally order-disconnected spaces, with the componentwise order, are totally order-disconnected. In particular closed subspaces and
   products of Priestley spaces are Priestley spaces.

:::

:::{prf:proof}
(1) Let $U$ be a clopen upper set with $x\in U$ and $y\notin U$. Then $X\setminus U$ is a clopen lower set that contains $y$ and does not contain $x$. If $x\neq y$, then $x\not\le y$ or $y\not\le x$. In the first case there is a clopen
upper set that contains $x$ and does not contain $y$, and in the second case there is such a lower set.

(2) The space is totally separated by (1), and so it is a Hausdorff space ({prf:ref}`prop-totally-separated-spaces`(1)). Let $x\not\le y$, and let $U$ be as in (1). If $v\in U$ and $w\in X\setminus U$, then $v\not\le w$. So the order is
closed by {prf:ref}`prop-closed-order-criteria`(1).

(3) Let $A$ be a subspace of $X$ and let $x,y\in A$ with $x\not\le y$. If $U$ is a clopen upper set of $X$ with $x\in U$ and $y\notin U$, then $U\cap A$ is a clopen upper set of $A$. Let $x$ and $y$ be points of a product $\prod_{i\in I}X_i$ with
$x\not\le y$. There is $i\in I$ with $x_i\not\le y_i$. If $U$ is a clopen upper set of $X_i$ with $x_i\in U$ and $y_i\notin U$, its inverse image under the projection to $X_i$ is a clopen upper set that contains $x$ and does not contain $y$. The last claim
holds because closed subspaces and products of compact spaces are compact ({prf:ref}`thm-tychonoff`).
:::

:::{prf:proposition} Clopen sets in Priestley spaces
:label: prop-priestley-clopen

Let $X$ be a Priestley space.

1. If $F$ is a closed upper set and $G$ is a closed lower set with $F\cap G=\emptyset$, there is a clopen upper set $U$ with $F\subseteq U$ and $U\cap G=\emptyset$.
1. Every open upper set is a union of clopen upper sets, and every closed upper set is an intersection of clopen upper sets.
1. The sets $U\setminus V$, where $U$ and $V$ are clopen upper sets, form a base of the topology of $X$, and every clopen set is a union of finitely many of them. In particular $X$ is zero-dimensional.

:::

:::{prf:proof}
Closed subsets of $X$ are compact.

(1) Let $x\in F$. If $y\in G$, then $x\not\le y$, because otherwise $y\in F$. So there is a clopen upper set $U_y$ with $x\in U_y$ and $y\notin U_y$. The sets $X\setminus U_y$ cover the compact set $G$. So finitely many of them cover it, and the
intersection $W_x$ of the corresponding sets $U_y$ is a clopen upper set with $x\in W_x$ and $W_x\cap G=\emptyset$. Finitely many of the sets $W_x$ with $x\in F$ cover the compact set $F$. Let $U$ be their union.

(2) The sets $[x,\to)$ and $(\leftarrow,y]$ are closed ({prf:ref}`prop-totally-order-disconnected`(2) and {prf:ref}`prop-closed-order-criteria`(2)). Let $W$ be an open upper set and $x\in W$. By (1), applied to $[x,\to)$ and $X\setminus W$, there is a clopen upper set
$U$ with $x\in U\subseteq W$. Let $F$ be a closed upper set and $y\notin F$. Then $(\leftarrow,y]\cap F=\emptyset$, and by (1) there is a clopen upper set $U$ with $F\subseteq U$ and $y\notin U$.

(3) Let $W$ be an open set and $x\in W$. If $y\in X\setminus W$, then $x\not\le y$ or $y\not\le x$. So there is a clopen upper set that contains $x$ but not $y$, or one that contains $y$ but not $x$. Since $X\setminus W$ is compact, there are
clopen upper sets $U_1,\dots,U_m$ that contain $x$ and clopen upper sets $V_1,\dots,V_n$ that do not contain $x$ such that every point of $X\setminus W$ is outside some $U_i$ or inside some $V_j$. Let $U$ be the intersection of the sets $U_i$ and
$V$ the union of the sets $V_j$. Then $x\in U\setminus V\subseteq W$. So the sets $U\setminus V$ form a base. A clopen set is a union of sets of this base, and it is compact, so it is a union of finitely many of them.
:::

:::{prf:definition} Dual space, dual lattice
:label: def-priestley-dual

Let $L$ be a bounded distributive lattice. For $a\in L$ let $\hat a$ be the set of the prime filters $P$ of $L$ with $a\in P$. The *dual space* $X(L)$ of $L$ is the set of the prime filters of $L$, ordered by inclusion, with the topology
generated by the sets $\hat a$ and $X(L)\setminus\hat a$ with $a\in L$.

The *dual lattice* $D(X)$ of a Priestley space $X$ is the set of its clopen upper sets, ordered by inclusion. It is a bounded distributive lattice with the operations $U\cap V$ and $U\cup V$, with $0=\emptyset$ and $1=X$.
:::

:::{prf:theorem} Priestley's representation theorem
:label: thm-priestley-representation

Let $L$ be a bounded distributive lattice. Its dual space $X(L)$ is a Priestley space, and $a\mapsto\hat a$ is an isomorphism of $L$ onto the lattice of the clopen upper sets of $X(L)$.
:::

:::{prf:proof}
Let $\{0,1\}^L$ carry the product topology. It is compact ({prf:ref}`thm-tychonoff`). The topology of $X(L)$ is induced by the injective map that sends a prime filter $P$ to its characteristic function. The image consists of the functions
$\chi\colon L\to\{0,1\}$ with $\chi(0)=0$, $\chi(1)=1$, $\chi(a\wedge b)=\min(\chi(a),\chi(b))$, and $\chi(a\vee b)=\max(\chi(a),\chi(b))$ for all $a,b\in L$. Each of these conditions involves only finitely many values of $\chi$, so it defines a closed set. Hence the
image is closed, and $X(L)$ is compact. The sets $\hat a$ are clopen upper sets. If $P\not\subseteq Q$, there is $a\in P\setminus Q$, and then $P\in\hat a$ and $Q\notin\hat a$. So $X(L)$ is a Priestley space.

Since the elements of $X(L)$ are prime filters, $\hat0=\emptyset$, $\hat1=X(L)$, $\widehat{a\wedge b}=\hat a\cap\hat b$, and $\widehat{a\vee b}=\hat a\cup\hat b$. If $a\not\le b$, there is a prime filter $P$ with $a\in P$ and $b\notin P$
({prf:ref}`lem-prime-filter`), so $\hat a\not\subseteq\hat b$. Hence $\hat a\subseteq\hat b$ if and only if $a\le b$.

It remains to show that every clopen upper set $U$ of $X(L)$ has the form $\hat a$. Let $P\in U$. For $Q\in X(L)\setminus U$ we have $P\not\subseteq Q$, because $U$ is an upper set. So there is $a\in P\setminus Q$, that is, $P\in\hat a$ and $Q\notin\hat a$. The set
$X(L)\setminus U$ is compact, so there are $a_1,\dots,a_n\in P$ such that no $Q\in X(L)\setminus U$ belongs to all sets $\hat a_1,\dots,\hat a_n$. For $a_P=a_1\wedge\dots\wedge a_n$, which is $1$ if $n=0$, we get $P\in\hat a_P\subseteq U$. The
set $U$ is compact, so it is the union of finitely many of the sets $\hat a_P$, and $U=\hat a$ for the join $a$ of the corresponding elements $a_P$.
:::

:::{prf:theorem} The dual space of the dual lattice
:label: thm-priestley-duality-spaces

Let $X$ be a Priestley space with dual lattice $D(X)$. For $x\in X$ let $\varepsilon(x)=\{U\in D(X):x\in U\}$. Then $\varepsilon$ is a homeomorphism of $X$ onto the dual space of $D(X)$, and $x\le y$ if and only if
$\varepsilon(x)\subseteq\varepsilon(y)$, for all $x,y\in X$.
:::

:::{prf:proof}
The set $\varepsilon(x)$ is a prime filter of $D(X)$. If $x\le y$, then $\varepsilon(x)\subseteq\varepsilon(y)$, because the elements of $D(X)$ are upper sets. If $x\not\le y$, there is $U\in D(X)$ with $x\in U$ and $y\notin U$, so
$\varepsilon(x)\not\subseteq\varepsilon(y)$. In particular $\varepsilon$ is injective.

We show that $\varepsilon$ is surjective. Let $P$ be a prime filter of $D(X)$. Consider the closed sets $U$ with $U\in P$ and $X\setminus V$ with $V\in D(X)\setminus P$. Suppose that finitely many of them have an empty intersection. Then there are
$U_1,\dots,U_m\in P$ and $V_1,\dots,V_n\in D(X)\setminus P$ with $U_1\cap\dots\cap U_m\subseteq V_1\cup\dots\cup V_n$, where we may assume that $m,n\ge1$, because $X\in P$ and $\emptyset\notin P$. The intersection belongs to $P$, and so does the union. Since $P$ is prime,
some $V_j$ belongs to $P$, a contradiction. As $X$ is compact, there is a point $x$ that belongs to all these sets ({prf:ref}`thm-compact-criteria`), and $\varepsilon(x)=P$.

For $U\in D(X)$ the inverse image of $\hat U$ under $\varepsilon$ is $U$, which is clopen. So $\varepsilon$ is continuous. It is a homeomorphism, because $X$ is compact and the dual space of $D(X)$ is a Hausdorff space ({prf:ref}`thm-compact-to-hausdorff`(2)).
:::

:::{prf:theorem} Lattice homomorphisms and maps of dual spaces
:label: thm-priestley-duality-maps

Let $L$ and $M$ be bounded distributive lattices. For a lattice homomorphism $f\colon L\to M$ with $f(0)=0$ and $f(1)=1$ let $f^*\colon X(M)\to X(L)$ be the map $P\mapsto f^{-1}(P)$. Then $f\mapsto f^*$ is a bijection of the set of
these homomorphisms onto the set of the continuous order-preserving maps $X(M)\to X(L)$.
:::

:::{prf:proof}
Let $f$ be such a homomorphism and $P\in X(M)$. Then $f^{-1}(P)$ is a prime filter of $L$: it contains $1$ and does not contain $0$, and the other conditions hold because $f$ preserves the operations. The map $f^*$ is order-preserving. It is continuous,
because the inverse image of $\hat a$ under $f^*$ is $\widehat{f(a)}$ for $a\in L$. This also shows that $f^*$ determines the sets $\widehat{f(a)}$, and hence $f$, by {prf:ref}`thm-priestley-representation`.

Let $\varphi\colon X(M)\to X(L)$ be continuous and order-preserving. For $a\in L$ the set $\varphi^{-1}(\hat a)$ is a clopen upper set of $X(M)$. So there is exactly one $f(a)\in M$ with $\widehat{f(a)}=\varphi^{-1}(\hat a)$
({prf:ref}`thm-priestley-representation`). Inverse images preserve unions and intersections, so $f$ is a lattice homomorphism with $f(0)=0$ and $f(1)=1$. For $P\in X(M)$ and $a\in L$ we have $a\in f^*(P)$ if and only if $P\in\widehat{f(a)}=\varphi^{-1}(\hat a)$,
that is, if and only if $a\in\varphi(P)$. So $f^*=\varphi$.
:::

:::{prf:corollary} Representation of finite distributive lattices
:label: cor-finite-distributive-representation

Every finite nonempty distributive lattice is isomorphic to the lattice of all upper sets of a finite partially ordered set, namely of the set of its prime filters, ordered by inclusion.
:::

:::{prf:proof}
A finite nonempty lattice $L$ is bounded. The space $X(L)$ is a finite Hausdorff space, so it is discrete, and all of its upper sets are clopen. Now apply {prf:ref}`thm-priestley-representation`.
:::

:::{prf:example}
:label: ex-priestley-spaces

1. With the equality relation a topological space is totally order-disconnected if and only if it is totally separated. So the Priestley spaces with this order are the compact totally separated spaces. The dual lattice of such a space is
   the Boolean algebra of all clopen sets.
1. A bounded distributive lattice $L$ is a Boolean algebra if and only if the order of $X(L)$ is the equality relation. Indeed, if it is, all clopen subsets of $X(L)$ are upper sets, so $L$ is isomorphic to the Boolean algebra of the
   clopen sets. Conversely, let $L$ be a Boolean algebra and let $P\subseteq Q$ be prime filters. If $a\in Q\setminus P$ has the complement $b$, then $b\in P$, because $a\vee b=1\in P$. So $0=a\wedge b\in Q$, a contradiction.
1. Let $S$ be a set. The set $\{0,1\}$ with $0<1$ and the discrete topology is a Priestley space, and so is the set $\{0,1\}^S$ of the subsets of $S$, ordered by inclusion ({prf:ref}`prop-totally-order-disconnected`(3)).
1. The Cantor set $C\subseteq[0,1]$ with the usual order of real numbers is a Priestley space. Let $x,y\in C$ with $y<x$. The set $C$ contains no interval of positive length, so there is $z\in(y,x)\setminus C$, and $\{t\in C:t>z\}$ is a clopen upper set of $C$
   that contains $x$ and does not contain $y$. The interval $[0,1]$ is not a Priestley space, because it is connected and has more than one point.

:::

% history

In 1937 Stone represented distributive lattices by topological spaces {cite:p}`Stone1937Lattices`.
The points of his space are the prime ideals of the lattice, and the elements of the lattice
correspond to the compact open sets, as Priestley's paper of 1970 recalls (Section 1 of
{cite}`Priestley1970`). That paper introduced the description by ordered spaces that is used here.
The points of the dual space are there the homomorphisms $L\to\{0,1\}$, which correspond to the
prime filters. Total order-disconnectedness is taken from the thesis of Canfell (Section 2 of
{cite}`Priestley1970`). {prf:ref}`thm-priestley-representation` is proved in the paper, and
{prf:ref}`cor-finite-distributive-representation` is derived from it.
{prf:ref}`thm-priestley-duality-spaces` and {prf:ref}`thm-priestley-duality-maps` are stated there
without a proof (Theorems 2 and 3 of {cite}`Priestley1970`). A paper of Priestley of 1972 recalls
them, and proves that a homomorphism is injective if and only if its dual map is surjective, and
that it is surjective if and only if its dual map is an order isomorphism onto its image (Section
6, Proposition 11 of {cite}`Priestley1972`).

The name Priestley space is used in Goubault-Larrecq's book (Definition 9.5.23 of
{cite}`GoubaultLarrecq2013`). The book relates these spaces to the spectral spaces. A spectral
space with its patch topology and its specialisation order is a Priestley space, and the open
upper sets of a Priestley space are the open sets of a spectral space (Theorems 9.5.24 and 9.5.26
of {cite}`GoubaultLarrecq2013`).

% formalisation-note

The definition and {prf:ref}`prop-totally-order-disconnected`(1) and (2) are formalised in Mathlib, in the file `Topology/Order/Priestley.lean` (by Yaël Dillies). The class `PriestleySpace` there does not include compactness, so it
corresponds to the totally order-disconnected spaces of this page, and it is defined for preorders. The duality with distributive lattices is not in Mathlib.
