(sec-derived-sets)=
# Derived sets and discrete subsets

The derived set of a set $A$ consists of the accumulation points of $A$ ({prf:ref}`def-derived-set`). It describes the closure of $A$, and it tells whether $A$ is closed, preperfect or perfect ({prf:ref}`prop-derived-sets`). At the other extreme are the discrete subsets, which contain none of their accumulation points
({prf:ref}`def-discrete-subset`), and the closed discrete subsets, which have no accumulation points at all ({prf:ref}`prop-closed-discrete-subsets`). The sets with a closed discrete complement form a filter, the codiscrete filter ({prf:ref}`def-codiscrete-set`). Statements that hold away from a closed discrete set can be expressed with it.

No separation axiom is assumed unless it is stated. The iteration of the derived set is treated in [](#sec-cantor-bendixson).

:::{prf:definition} Derived set
:label: def-derived-set

Let $X$ be a topological space and $A\subseteq X$. The *derived set* $A'$ of $A$ is the set of all accumulation points of $A$ in $X$ ({prf:ref}`def-accumulation-point`). The set $A\cap A'$ is the *relative derived set* of $A$.
:::

The points of $A\cap A'$ are the limit points of the subspace $A$, and the points of $A\setminus A'$ are its isolated points.

:::{prf:proposition} Properties of derived sets
:label: prop-derived-sets

Let $X$ be a topological space and $A,B\subseteq X$.

1. A point $x\in X$ belongs to $A'$ if and only if $x\in\overline{A\setminus\{x\}}$. Moreover
   $\overline{A}=A\cup A'$. So $A$ is closed if and only if $A'\subseteq A$.
1. If $A\subseteq B$, then $A'\subseteq B'$. Moreover $(A\cup B)'=A'\cup B'$.
1. $A$ is preperfect if and only if $A\subseteq A'$, and perfect if and only if $A=A'$.
1. If $f\colon X\to Y$ is an injective continuous map, then $f(A')\subseteq f(A)'$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-closure`(5) the condition $x\in\overline{A\setminus\{x\}}$ says that every neighbourhood of $x$ contains a point of $A$ different from $x$. If $x\notin A$, then $A\setminus\{x\}=A$, and so $x\in A'$ if and only if $x\in\overline{A}$. This gives $\overline{A}=A\cup A'$, and the last claim follows from
{prf:ref}`prop-closure`(2).

(2) The first claim is clear, and it gives $A'\cup B'\subseteq(A\cup B)'$. If $x\notin A'\cup B'$, there are neighbourhoods $U$ and $V$ of $x$ with $U\cap A\subseteq\{x\}$ and $V\cap B\subseteq\{x\}$. Then $U\cap V\cap(A\cup B)\subseteq\{x\}$, and so $x\notin(A\cup B)'$.

(3) The first claim is the definition. The second one follows with (1), because $A$ is closed if and only if $A'\subseteq A$.

(4) Let $x\in A'$ and let $V$ be a neighbourhood of $f(x)$. The neighbourhood $f^{-1}(V)$ of $x$ contains a point $a\in A$ with $a\ne x$. Then $f(a)\in V\cap f(A)$, and $f(a)\ne f(x)$ because $f$ is injective.
:::

:::{prf:proposition} Derived sets in $T_1$ spaces
:label: prop-derived-sets-t1

Let $X$ be a $T_1$ space and $A,B\subseteq X$.

1. A point $x\in X$ belongs to $A'$ if and only if every neighbourhood of $x$ contains infinitely
   many points of $A$. In particular the derived set of a finite set is empty.
1. The set $A'$ is closed. So $(A')'\subseteq A'$, and $(\overline{A})'=A'$.
1. Let $S\subseteq A\cup B$ be a preconnected set that meets $A'$ and $B'$. Then $S$ meets $A'\cap B'$.

:::

:::{prf:proof}
(1) Let $U$ be an open neighbourhood of $x$ that contains only finitely many points of $A$. The set $F=(U\cap A)\setminus\{x\}$ is finite and therefore closed. So $U\setminus F$ is a neighbourhood of $x$ that contains no point of $A$ different from $x$, and $x\notin A'$. The other direction is clear.

(2) Let $x\in X\setminus A'$. There is an open neighbourhood $U$ of $x$ with $U\cap A\subseteq\{x\}$. For $y\in U$ with $y\ne x$, the set $U\setminus\{x\}$ is a neighbourhood of $y$ that does not meet $A$, and so $y\notin A'$. Hence $U\subseteq X\setminus A'$, and $A'$ is closed. Now $(A')'\subseteq A'$ and
$(\overline{A})'=(A\cup A')'=A'\cup(A')'=A'$ by {prf:ref}`prop-derived-sets`(1) and (2).

(3) If $S$ has only one point, this point belongs to $A'$ and to $B'$. Otherwise $S$ is preperfect by {prf:ref}`prop-perfect-space`(2). Hence $S\subseteq S'\subseteq(A\cup B)'=A'\cup B'$. The sets $A'$ and $B'$ are closed by (2), and they meet $S$. So $S\cap A'\cap B'\neq\emptyset$ by
{prf:ref}`prop-connected-subsets`(1).
:::

:::{prf:definition} Discrete subset
:label: def-discrete-subset

A subset $S$ of a topological space $X$ is *discrete* if the subspace topology on $S$ is the discrete topology.
:::

:::{prf:proposition} Criteria for discrete subsets
:label: prop-discrete-subsets

Let $X$ be a topological space and $S\subseteq X$.

1. The following are equivalent:
   - (a) $S$ is discrete;
   - (b) every $x\in S$ has an open neighbourhood $U$ in $X$ with $U\cap S=\{x\}$;
   - (c) $S\cap S'=\emptyset$, that is, no point of $S$ is an accumulation point of $S$;
   - (d) for every $T\subseteq S$ there is an open set $U\subseteq X$ with $U\cap S=T$;
   - (e) for every $T\subseteq S$ there is a closed set $F\subseteq X$ with $F\cap S=T$.
1. Every subset of a discrete subset of $X$ is discrete, and every subset of $X$ with at most one point is discrete. The set $X$ is a discrete subset of $X$ if and only if $X$ is a discrete space.
1. If $X$ is a $T_1$ space, every discrete subset of $X$ is locally closed.

:::

:::{prf:proof}
(1) The open sets of the subspace $S$ are the sets $U\cap S$ with $U$ open in $X$, and its closed sets are the sets $F\cap S$ with $F$ closed in $X$. A space is discrete if and only if all its subsets are open, if and only if all its subsets are closed, and if and only if all its singletons are open. So (a), (b), (d) and (e) are equivalent.
Condition (c) says that every $x\in S$ has a neighbourhood $U$ with $U\cap S\subseteq\{x\}$, which is (b).

(2) follows from (1).

(3) For $x\in S$ let $U_x$ be an open set with $U_x\cap S=\{x\}$, and let $U$ be the union of these sets. We show that $\overline{S}\cap U=S$. Let $y\in\overline{S}\cap U$. There is $x\in S$ with $y\in U_x$. If $y\neq x$, then $U_x\setminus\{x\}$ is an open neighbourhood of $y$ that does not meet $S$, a contradiction. So $y=x\in S$. Hence $S$ is locally closed by {prf:ref}`prop-locally-closed`.
:::

:::{prf:proposition} Images and inverse images of discrete subsets
:label: prop-discrete-subsets-maps

Let $f\colon X\to Y$ be a map of topological spaces.

1. Let $S\subseteq X$ be discrete. If $f$ is inducing, or if $f$ is injective and open, then $f(S)$ is discrete. If $S$ is open and $f$ is open, then $f(S)$ is discrete. In particular $f(X)$ is discrete if $X$ is a discrete space and $f$ is inducing or open.
1. Let $S\subseteq Y$ be discrete, $f$ continuous and $f^{-1}(y)$ discrete for every $y\in Y$. Then $f^{-1}(S)$ is discrete. In particular the inverse image of a discrete subset under an injective continuous map is discrete.

:::

:::{prf:proof}
We use criterion (b) of {prf:ref}`prop-discrete-subsets`(1).

(1) Let $x\in S$ and let $U\subseteq X$ be open with $U\cap S=\{x\}$. If $f$ is inducing, there is an open set $V\subseteq Y$ with $U=f^{-1}(V)$, and then $V\cap f(S)=f(U\cap S)=\{f(x)\}$. If $f$ is injective and open, $f(U)$ is open and $f(U)\cap f(S)=f(U\cap S)=\{f(x)\}$. If $S$ and $f$ are open, then $\{x\}=U\cap S$ is open, and so $\{f(x)\}$ is open.

(2) Let $x\in f^{-1}(S)$. There are an open set $V\subseteq Y$ with $V\cap S=\{f(x)\}$ and an open set $W\subseteq X$ with $W\cap f^{-1}(f(x))=\{x\}$. Then $W\cap f^{-1}(V)$ is open, and $W\cap f^{-1}(V)\cap f^{-1}(S)=W\cap f^{-1}(f(x))=\{x\}$.
:::

:::{prf:proposition} Closed discrete subsets
:label: prop-closed-discrete-subsets

Let $X$ be a topological space and $S\subseteq X$.

1. The set $S$ is closed and discrete if and only if $S'=\emptyset$, that is, every $x\in X$ has a neighbourhood $U$ with $U\cap S\subseteq\{x\}$. If $X$ is a $T_1$ space, this is the case if and only if every $x\in X$ has a neighbourhood that contains only finitely many points of $S$, that is, the family
   $(\{s\})_{s\in S}$ is locally finite.
1. Every subset of a closed discrete subset of $X$ is closed and discrete, and so is the union of finitely many closed discrete subsets of $X$.
1. Let $S$ be closed. If $S$ is discrete, then $S\cap K$ is finite for every compact set $K\subseteq X$. If $X$ is a weakly locally compact $T_1$ space, the converse is true.
1. Let $f\colon Y\to X$ be a continuous map such that $f^{-1}(K)$ is finite for every compact set $K\subseteq X$. If $Y$ is a $T_1$ space and $X$ is weakly locally compact, then $Y$ is a discrete space.

:::

:::{prf:proof}
(1) The set $S$ is closed if and only if $S'\subseteq S$ ({prf:ref}`prop-derived-sets`(1)), and discrete if and only if $S\cap S'=\emptyset$ ({prf:ref}`prop-discrete-subsets`(1)). Both hold if and only if $S'=\emptyset$. The claim on $T_1$ spaces follows from {prf:ref}`prop-derived-sets-t1`(1).

(2) follows from (1) and {prf:ref}`prop-derived-sets`(2).

(3) If $S$ is discrete, $S\cap K$ is compact and discrete, and hence finite ({prf:ref}`prop-compact-sets`(2) and (6)). Conversely, if $S\cap K$ is finite for every compact set $K$ and every point has a compact neighbourhood, the criterion of (1) for $T_1$ spaces holds.

(4) Let $y\in Y$ and let $K$ be a compact neighbourhood of $f(y)$. The set $f^{-1}(K)$ is a finite neighbourhood of $y$. As $Y$ is a $T_1$ space, the finite set $f^{-1}(K)\setminus\{y\}$ is closed, and so $\{y\}$ is a neighbourhood of $y$.
:::

:::{prf:definition} Codiscrete set, codiscrete filter
:label: def-codiscrete-set

Let $X$ be a topological space and $T\subseteq X$. A set $S\subseteq X$ is *codiscrete within $T$* if no point of $T$ is an accumulation point of $T\setminus S$. It is *codiscrete* in $X$ if it is codiscrete within $X$. The sets that are codiscrete within $T$ form a filter on $X$, the *codiscrete filter* within $T$.
:::

:::{prf:proposition} Codiscrete sets
:label: prop-codiscrete-sets

Let $X$ be a topological space and $S,T\subseteq X$.

1. The set $S$ is codiscrete within $T$ if and only if every $x\in T$ has a neighbourhood $U$ with $U\cap T\subseteq S\cup\{x\}$. The sets that are codiscrete within $T$ form a filter on $X$ that contains $T$. If $S$ is codiscrete within $T$, it is codiscrete within every subset of $T$.
1. If $S$ is codiscrete within $T$, then $T\setminus S$ is discrete, and it is closed if $T$ is closed. The set $S$ is codiscrete in $X$ if and only if $X\setminus S$ is closed and discrete.
1. The empty set is codiscrete within $T$ if and only if $T$ is discrete.
1. If $f\colon X\to Y$ is an embedding, $S$ is codiscrete within $T$ if and only if $f(S)$ is codiscrete within $f(T)$. In particular a subset of $T$ is codiscrete in the subspace $T$ if and only if it is codiscrete within $T$.
1. If $X$ is a $T_1$ space, $S$ is codiscrete within $T$ if and only if every $x\in T$ has a neighbourhood that contains only finitely many points of $T\setminus S$. In particular $X\setminus F$ is codiscrete within $T$ for every finite set $F\subseteq X$.
1. If $T$ is compact and $S$ is codiscrete within $T$, then $T\setminus S$ is finite. So if $X$ is a $T_1$ space and $T$ is compact, $S$ is codiscrete within $T$ if and only if $T\setminus S$ is finite. In particular the codiscrete sets of a compact $T_1$ space are the sets with a finite complement.

:::

:::{prf:proof}
(1) The first claim is the definition, because $U\cap(T\setminus S)\subseteq\{x\}$ means $U\cap T\subseteq S\cup\{x\}$. From this criterion it is clear that $T$ is codiscrete within $T$, that a set that contains a codiscrete set within $T$ is codiscrete within $T$, and that the intersection of two such sets is one. The last claim follows from it too.

(2) Let $D=T\setminus S$. No point of $D$ is an accumulation point of $D$, and so $D$ is discrete by {prf:ref}`prop-discrete-subsets`(1). If $T$ is closed, then $D'\subseteq T'\subseteq T$ by {prf:ref}`prop-derived-sets`. But $D'\cap T=\emptyset$, and so $D'=\emptyset$ and $D$ is closed. For $T=X$ the condition $D'=\emptyset$ is
the criterion of {prf:ref}`prop-closed-discrete-subsets`(1).

(3) is {prf:ref}`prop-discrete-subsets`(1).

(4) We have $f(T)\setminus f(S)=f(T\setminus S)$. As $f$ is an embedding, the neighbourhoods of $x\in X$ are the sets that contain $f^{-1}(V)$ for some neighbourhood $V$ of $f(x)$. So $f(x)$ is an accumulation point of $f(D)$ if and only if $x$ is an accumulation point of $D$, for every $D\subseteq X$. For the last claim take the inclusion of $T$.

(5) follows from {prf:ref}`prop-derived-sets-t1`(1).

(6) By (1) every $x\in T$ has an open neighbourhood $U_x$ with $U_x\cap(T\setminus S)\subseteq\{x\}$. Finitely many of the sets $U_x$ cover $T$, and so $T\setminus S$ is finite. The converse holds by (5).
:::

:::{prf:example}
:label: ex-discrete-subsets

1. The set $\mathbb{Z}$ is a closed discrete subset of $\mathbb{R}$. The set $S=\{\frac1n:n\ge1\}$ is a discrete subset of $\mathbb{R}$ with $S'=\{0\}$, and so it is not closed. The union $S\cup\{0\}$ of two discrete sets is not discrete.
1. With this set $S$, the set $\mathbb{R}\setminus S$ is codiscrete within $(0,\infty)$, but it is not codiscrete in $\mathbb{R}$, because $0$ is an accumulation point of $S$.
1. Let $X=\{a,b\}$ be an indiscrete space with two points and $A=\{a\}$. Then $A'=\{b\}$ and $(A')'=\{a\}$. So in {prf:ref}`prop-derived-sets-t1`(2) the $T_1$ axiom cannot be omitted.

:::

% history

Cantor introduced the derived set of a set of real numbers in 1872, in a paper on the uniqueness
of the representation of a function by a trigonometric series {cite:p}`Cantor1872`, and found
its basic properties (Section 1.3, historical notes of {cite}`Engelking1989`). The sets that are
equal to their derived set were called perfect in 1883 {cite:p}`Cantor1883`. How the study of
derived sets led to the Cantor–Bendixson theorem is told in [](#sec-perfect-sets).

Riesz took the limit points of sets as the basic notion of a theory of abstract spaces, in 1907
{cite:p}`Riesz1907` and in an address of 1908 {cite:p}`Riesz1909`. Hausdorff carried the notions
over to topological spaces in the book of 1914. A set is called closed there if it contains its
limit points, dense in itself if it consists of limit points of itself, and perfect if both
hold, as in {prf:ref}`prop-derived-sets`. The opposite of a set dense in itself is an isolated
set, which contains none of its limit points; these are the discrete subsets of
{prf:ref}`def-discrete-subset` (Chapter VII, §3 of {cite}`Hausdorff1914`). The spaces of
Hausdorff satisfy the Hausdorff axiom, and so derived sets are closed there. The last example of
{prf:ref}`ex-discrete-subsets` shows that this may fail without a separation axiom.

The statements on derived sets are in Engelking's book (Section 1.3 of {cite}`Engelking1989`),
where they are partly exercises.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/DerivedSet.lean` by Daniel Weber and `Topology/DiscreteSubset.lean` by Oliver Nash, Bhavik Mehta, Daniel Weber and Stefan Kebekus.
