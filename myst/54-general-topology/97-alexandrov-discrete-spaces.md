(sec-alexandrov-discrete-spaces)=
# Alexandrov-discrete spaces

A topological space is Alexandrov-discrete if the intersection of every family of open sets is open. All finite spaces have this property. An Alexandrov-discrete space is determined by the specialisation relation of its points, so that these spaces are preordered sets in another form
({prf:ref}`thm-alexandrov-preorders`). Under this correspondence continuous maps become order-preserving maps.

The upper set topology of a preordered set was defined on [](#sec-topologies-preordered-sets). This page characterises the topologies that arise in this way, and it describes topological properties of Alexandrov-discrete spaces in terms of the preorder. We write $x\rightsquigarrow y$ if $x$ specialises to $y$
({prf:ref}`def-specialisation`), and $\ker(A)$ for the intersection of the neighbourhoods of a set $A$ ({prf:ref}`def-neighbourhood-kernel`). In a preordered set, $[x,\to)=\{y:x\le y\}$ and $(\leftarrow,x]=\{y:y\le x\}$.

:::{prf:definition} Alexandrov-discrete space
:label: def-alexandrov-discrete-space

A topological space $X$ is *Alexandrov-discrete* if the intersection of every family of open subsets of $X$ is open.
:::

These spaces are also called *Alexandroff spaces* or *$A$-spaces*.

:::{prf:theorem} Characterisations of Alexandrov-discrete spaces
:label: thm-alexandrov-discrete-criteria

Let $X$ be a topological space. The following are equivalent:

- (a) $X$ is Alexandrov-discrete;
- (b) the union of every family of closed subsets of $X$ is closed;
- (c) $\ker(A)$ is open for every $A\subseteq X$;
- (d) every point of $X$ has a smallest neighbourhood;
- (e) every subset of $X$ that is stable under generalisation is open;
- (f) $\overline{\bigcup_{i\in I}A_i}=\bigcup_{i\in I}\overline{A_i}$ for every family $(A_i)_{i\in I}$ of subsets of $X$;
- (g) the interior of $\bigcap_{i\in I}A_i$ is the intersection of the interiors of the sets $A_i$, for every family $(A_i)_{i\in I}$ of subsets of $X$.

If they hold, the smallest neighbourhood of a point $x$ is $\ker(\{x\})=\{y\in X:y\rightsquigarrow x\}$, and it is open.
:::

:::{prf:proof}
(a) and (b) are equivalent by passing to complements, and so are (f) and (g).

(a) implies (c), because $\ker(A)$ is the intersection of the open sets that contain $A$ ({prf:ref}`prop-neighbourhood-kernel`(1)).

(c) implies (d). The set $\ker(\{x\})$ is contained in every neighbourhood of $x$. If it is open, it is a neighbourhood of $x$, hence the smallest one. By {prf:ref}`prop-neighbourhood-kernel`(1) it is the set of all $y\in X$ with $y\rightsquigarrow x$. This also proves the last claim.

(d) implies (e). Let $U\subseteq X$ be stable under generalisation, $x\in U$, and let $V$ be the smallest neighbourhood of $x$. Every $y\in V$ belongs to all neighbourhoods of $x$, that is $y\rightsquigarrow x$ ({prf:ref}`prop-specialisation-criteria`(1)), and so $y\in U$. Hence $V\subseteq U$, and $U$ is a
neighbourhood of each of its points.

(e) implies (a). Open sets are stable under generalisation, and so are their intersections ({prf:ref}`prop-stable-under-specialisation`).

(b) implies (f). The set $\bigcup_{i\in I}\overline{A_i}$ is closed and contains $\bigcup_{i\in I}A_i$, so it contains the closure of this set. The other inclusion holds in every topological space.

(f) implies (b), by applying (f) to a family of closed sets.
:::

:::{prf:theorem} Alexandrov-discrete topologies and preorders
:label: thm-alexandrov-preorders

Let $X$ be a set.

1. The upper set topology of a preorder on $X$ is Alexandrov-discrete. The map that sends a preorder on $X$ to its upper set topology is a bijection from the set of the preorders on $X$ onto the set of the Alexandrov-discrete topologies on $X$. The inverse map sends a topology to the preorder with $x\le y$ if and only if
   $y\rightsquigarrow x$.
1. Let $X$ be equipped with an Alexandrov-discrete topology, and let $Y$ be a topological space. A map $f\colon X\to Y$ is continuous if and only if $x\rightsquigarrow y$ implies $f(x)\rightsquigarrow f(y)$ for all $x,y\in X$.
1. An Alexandrov-discrete space is a $T_0$ space if and only if the corresponding preorder is a partial order. It is a $T_1$ space if and only if it is discrete.

:::

:::{prf:proof}
(1) Intersections of upper sets are upper sets, so the upper set topology is Alexandrov-discrete. By {prf:ref}`prop-topologies-given-specialisation` a point $y$ specialises to $x$ in this topology if and only if $x\le y$. So the preorder can be recovered from the topology. Now let $\mathcal{T}$ be an Alexandrov-discrete
topology on $X$. The relation $y\rightsquigarrow x$ is a preorder on $X$ by {prf:ref}`prop-specialisation-criteria`(3), and its upper sets are the sets that are stable under generalisation. By {prf:ref}`thm-alexandrov-discrete-criteria`(e) and {prf:ref}`prop-stable-under-specialisation`(1) these are
the open sets of $\mathcal{T}$. So $\mathcal{T}$ is the upper set topology of this preorder.

(2) Continuous maps preserve the relation $\rightsquigarrow$ ({prf:ref}`prop-specialisation-maps`(1)). Conversely suppose that $f$ preserves it, and let $V\subseteq Y$ be open. If $y\in f^{-1}(V)$ and $x\rightsquigarrow y$, then $f(x)\rightsquigarrow f(y)\in V$, so $f(x)\in V$. Hence $f^{-1}(V)$ is stable under
generalisation, and it is open by {prf:ref}`thm-alexandrov-discrete-criteria`(e).

(3) The first claim is {prf:ref}`prop-t0-criteria`. If $X$ is a $T_1$ space, then $x\rightsquigarrow y$ implies $x=y$ ({prf:ref}`thm-t1-criteria`), so $\{x\}=\ker(\{x\})$ is open for every $x\in X$, and $X$ is discrete by {prf:ref}`prop-discrete-indiscrete`. Discrete spaces are $T_1$ spaces.
:::

By (1) and (2) the category of Alexandrov-discrete spaces and continuous maps is isomorphic to the category of preordered sets and order-preserving maps.

:::{prf:proposition} Constructions of Alexandrov-discrete spaces
:label: prop-alexandrov-constructions

1. Every topological space with only finitely many open sets is Alexandrov-discrete. In particular this holds for finite spaces and for indiscrete spaces. Discrete spaces are Alexandrov-discrete.
1. If $f\colon Y\to X$ is an inducing map and $X$ is Alexandrov-discrete, then so is $Y$. In particular subspaces of Alexandrov-discrete spaces are Alexandrov-discrete.
1. Let $X$ carry the final topology of a family $(f_i\colon Y_i\to X)_{i\in I}$ of maps. If the spaces $Y_i$ are Alexandrov-discrete, then so is $X$. In particular this holds for quotient spaces and sums of Alexandrov-discrete spaces, and for the intersection of a family of Alexandrov-discrete topologies on a set.
1. The product of a finite family of Alexandrov-discrete spaces is Alexandrov-discrete. The product of an infinite family of discrete spaces with two points is not Alexandrov-discrete.

:::

:::{prf:proof}
(1) An intersection of open sets is a finite intersection if there are only finitely many open sets. In a discrete space all sets are open.

(2) The open subsets of $Y$ are the sets $f^{-1}(U)$ with $U\subseteq X$ open, and $\bigcap_{i\in I}f^{-1}(U_i)=f^{-1}(\bigcap_{i\in I}U_i)$.

(3) By {prf:ref}`prop-final-topologies`(1) a set $U\subseteq X$ is open if and only if $f_i^{-1}(U)$ is open for every $i\in I$. Inverse images preserve intersections. The intersection of a family $(\mathcal{T}_i)_{i\in I}$ of topologies on $X$ is the final topology of the identity maps from $X$ with $\mathcal{T}_i$ to $X$.

(4) Let $X=X_1\times\dots\times X_n$ with Alexandrov-discrete spaces $X_k$, and let $x\in X$. The product of the smallest neighbourhoods of the points $x_k$ is a neighbourhood of $x$, and by {prf:ref}`prop-product-topology`(2) it is contained in every neighbourhood of $x$. So $X$ is Alexandrov-discrete by
{prf:ref}`thm-alexandrov-discrete-criteria`(d). An infinite product of discrete spaces with two points is a $T_1$ space and not discrete. So it is not Alexandrov-discrete by {prf:ref}`thm-alexandrov-preorders`(3).
:::

:::{prf:proposition} Topological properties of Alexandrov-discrete spaces
:label: prop-alexandrov-properties

Let $X$ be an Alexandrov-discrete space.

1. The space $X$ is first countable, locally compact, and locally path-connected. The smallest neighbourhood of every point is compact and path-connected.
1. A set $A\subseteq X$ is compact if and only if $A\subseteq\ker(F)$ for some finite set $F\subseteq A$.
1. Suppose that $X$ is not empty. The following are equivalent: $X$ is connected; $X$ is path-connected; for all $x,y\in X$ there are $x_0,\dots,x_n\in X$ with $x_0=x$ and $x_n=y$ such that $x_{k-1}\rightsquigarrow x_k$ or $x_k\rightsquigarrow x_{k-1}$ for every $k$ with $1\le k\le n$.

:::

:::{prf:proof}
(2) The sets $\ker(\{x\})$ with $x\in A$ are open and cover $A$. If $A$ is compact, there is a finite set $F\subseteq A$ with $A\subseteq\bigcup_{x\in F}\ker(\{x\})=\ker(F)$ ({prf:ref}`prop-neighbourhood-kernel`(2)). Conversely, let $F\subseteq A$ be finite with $A\subseteq\ker(F)$, and let $\mathcal{U}$ be an open
cover of $A$. There is a finite set $\mathcal{V}\subseteq\mathcal{U}$ with $F\subseteq\bigcup\mathcal{V}$. This union is open, so it contains $\ker(F)$, and thus $A$.

(1) Let $x\in X$, and let $K=\ker(\{x\})$ be its smallest neighbourhood. Then $\{K\}$ is a fundamental system of neighbourhoods of $x$, and $X$ is first countable. By (2) the set $K$ is compact. So $X$ is locally compact.

Let $y\in K$, that is $y\rightsquigarrow x$. We define $\gamma\colon[0,1]\to X$ by $\gamma(t)=y$ for $t<1$ and $\gamma(1)=x$. Every open set that contains $x$ contains $y$. So the inverse image under $\gamma$ of an open set is one of the sets $\emptyset$, $[0,1)$, and $[0,1]$, and $\gamma$ is continuous. Hence all points of
$K$ are joined to $x$ in $K$, and $K$ is path-connected. Therefore $X$ is locally path-connected.

(3) If $X$ is connected, it is path-connected by (1) and {prf:ref}`thm-locally-path-connected-components`(3), and path-connected spaces are connected. For $x,y\in X$ we write $x\mathrel{R}y$ if there are points $x_0,\dots,x_n$ as in the third condition. This is an equivalence relation, and $x\mathrel{R}y$ for every $y$ in
the smallest neighbourhood of $x$. If $X$ is connected, $x\mathrel{R}y$ for all $x,y\in X$ by {prf:ref}`prop-connected-chains`(1). Conversely suppose that the third condition holds. By the proof of (1), $x$ is joined to $y$ if $y\rightsquigarrow x$. Being joined by a path is an equivalence relation on $X$
({prf:ref}`prop-path-components`), so $X$ is path-connected.
:::

:::{prf:proposition} Sober, Noetherian, and finite-dimensional upper set topologies
:label: prop-upper-set-topology-chains

Let $X$ be a partially ordered set with the upper set topology.

1. The irreducible closed subsets of $X$ are the directed lower sets.
1. The space $X$ is sober if and only if every sequence $x_0\le x_1\le x_2\le\cdots$ in $X$ is stationary.
1. The space $X$ is Noetherian if and only if for every sequence $(x_n)_{n\in\mathbb{N}}$ in $X$ there are $m<n$ with $x_m\le x_n$.
1. If $X$ is not empty, $\dim X$ is the supremum of all $n\in\mathbb{N}$ for which there are $x_0,\dots,x_n\in X$ with $x_0<x_1<\dots<x_n$.

:::

:::{prf:proof}
(1) The closed subsets of $X$ are the lower sets ({prf:ref}`prop-upper-set-topology`(1)). By {prf:ref}`ex-irreducible-spaces`(3) a subset of $X$ is irreducible if and only if it is directed.

(2) By {prf:ref}`prop-upper-set-topology`(1) a point $x$ is a generic point of a closed set $Z$ if and only if $Z=(\leftarrow,x]$, that is, if $x$ is the greatest element of $Z$. So by (1) the space is sober if and only if every directed lower set has a greatest element.

Suppose that this holds, and let $x_0\le x_1\le\cdots$ be a sequence in $X$. The set of all $y\in X$ with $y\le x_n$ for some $n$ is a directed lower set. Its greatest element $x$ satisfies $x\le x_m$ for some $m$. For $n\ge m$ we have $x\le x_m\le x_n\le x$, and so $x_n=x_m$.

Conversely suppose that a directed lower set $Z$ has no greatest element. For every $x\in Z$ there is $y\in Z$ with $y\not\le x$, and there is $z\in Z$ with $x\le z$ and $y\le z$. Then $x<z$. So there is a sequence $x_0<x_1<\cdots$ in $Z$, which is not stationary.

(3) Suppose that $X$ is Noetherian, and let $(x_n)_{n\in\mathbb{N}}$ be a sequence in $X$. By {prf:ref}`thm-noetherian-criteria`(f) the sequence of the open sets $U_n=\bigcup_{k\le n}[x_k,\to)$ is stationary. So there is $n\ge1$ with $U_n=U_{n-1}$. Then $x_n\in[x_m,\to)$ for some $m\le n-1$. Conversely, if $X$ is not Noetherian,
the same theorem gives a sequence $U_0\subsetneq U_1\subsetneq\cdots$ of upper sets. We choose $x_n\in U_{n+1}\setminus U_n$ for every $n$. If $m<n$, then $x_m\in U_{m+1}\subseteq U_n$ and $x_n\notin U_n$. So $x_m\not\le x_n$.

(4) If $x_0<\dots<x_n$, the sets $(\leftarrow,x_k]=\overline{\{x_k\}}$ form a chain of irreducible closed sets of length $n$. Conversely let $Z_0\subsetneq\dots\subsetneq Z_n$ be a chain of irreducible closed subsets of $X$. We choose $x_0\in Z_0$. If $k\ge1$ and $x_{k-1}\in Z_{k-1}$ is chosen, there is $z\in Z_k\setminus Z_{k-1}$, and
there is $x_k\in Z_k$ with $x_{k-1}\le x_k$ and $z\le x_k$, because $Z_k$ is directed. Since $Z_{k-1}$ is a lower set that does not contain $z$, it does not contain $x_k$. So $x_{k-1}<x_k$.
:::

:::{prf:example} Khalimsky topology
:label: ex-khalimsky-topology

Let $\mathbb{Z}$ carry the partial order in which $m<n$ if and only if $m$ is even and $n\in\{m-1,m+1\}$. In the upper set topology of this order the smallest neighbourhood of an odd number $n$ is $\{n\}$, and the smallest neighbourhood of an even number $m$ is $\{m-1,m,m+1\}$. This topology is called the *Khalimsky topology*. The space is connected by
{prf:ref}`prop-alexandrov-properties`(3), because any two consecutive integers are comparable. It is a sober space of Krull dimension $1$ by {prf:ref}`prop-upper-set-topology-chains`. It is not Noetherian, because no two odd numbers are comparable.
:::

% history

Alexandroff studied the spaces in which every intersection of open sets is open in 1937, under the
name of discrete spaces, which he had introduced in a note of 1935 (p. 501, note 1, and §1, pp.
503–504 of {cite}`Alexandroff1937`). Finite spaces were investigated by Stong and
McCord in two papers of 1966. Stong classified them up to homeomorphism by means of their smallest
bases, which consist of the smallest neighbourhoods of the points, and noted that most of his
results hold for spaces with only finitely many open sets (Sections 1 and 2 of {cite}`Stong1966`).
McCord introduced the name *$A$-spaces* for the spaces on this page, and proved that every $T_0$
space of this kind is weakly homotopy equivalent to a simplicial complex whose vertices are the
points of the space (Theorem 2 of {cite}`McCord1966`). In a paper of 1999, after these spaces had
become relevant for digital topology, Arenas studied their topological properties systematically.
The paper contains the statements on subspaces and finite products in
{prf:ref}`prop-alexandrov-constructions` and, for $T_0$ spaces, the correspondence with partially
ordered sets, first countability, local path-connectedness, and the equivalence of connectedness
and path-connectedness (Section 2 of {cite}`Arenas1999`). The Krull dimension of a partially
ordered set with this topology was determined by Wiederhold and Wilson, who defined the Krull
dimension by means of the prime filters of the lattice of closed sets
{cite:p}`WiederholdWilson1996`. The characterisation of the Noetherian upper set topologies is in
the book of Goubault-Larrecq (Proposition 9.7.17 of {cite}`GoubaultLarrecq2013`).

% formalisation-note

Alexandrov-discrete spaces are formalised in Mathlib, in the files `AlexandrovDiscrete.lean`, `Specialization.lean`, and `Order/Category/AlexDisc.lean` of the folder `Topology` (all by Yaël Dillies). The upper set topology is in `Order/UpperLowerSetTopology.lean` (by Christopher Hoskin). The statements on path-connectedness and on
compact sets, and the last proposition, are not in Mathlib.
