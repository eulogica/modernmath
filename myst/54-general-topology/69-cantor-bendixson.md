(sec-cantor-bendixson)=
# Cantor–Bendixson derivatives and scattered spaces

If one removes the isolated points of a space, new isolated points can appear. The Cantor–Bendixson derivatives are obtained when this step is repeated along the ordinals ({prf:ref}`def-cantor-bendixson-derivative`). After some step nothing changes any more, and what is left is the perfect kernel, the largest subset without isolated points
({prf:ref}`thm-perfect-kernel`). In a second countable space this happens after countably many steps, and only countably many points are removed ({prf:ref}`thm-cantor-bendixson-rank`). This gives a second proof of the existence in the Cantor–Bendixson theorem ({prf:ref}`thm-cantor-bendixson`). The spaces with an empty perfect kernel are the
scattered spaces ({prf:ref}`def-scattered-space`).

No separation axiom is assumed unless it is stated. Accumulation points, preperfect and perfect sets are as in [](#sec-perfect-sets), and $A'$ is the derived set of $A$ ({prf:ref}`def-derived-set`).

:::{prf:definition} Cantor–Bendixson derivatives
:label: def-cantor-bendixson-derivative

Let $X$ be a topological space and $A\subseteq X$. The *Cantor–Bendixson derivatives* $A^{(\alpha)}$ of $A$, for ordinals $\alpha$, are defined by transfinite recursion:
$$
A^{(0)}=A,\qquad A^{(\alpha+1)}=A^{(\alpha)}\cap\bigl(A^{(\alpha)}\bigr)',\qquad A^{(\lambda)}=\bigcap_{\alpha<\lambda}A^{(\alpha)},
$$
for every ordinal $\alpha$ and every limit ordinal $\lambda$. So $A^{(\alpha+1)}$ is the set of limit points of the subspace $A^{(\alpha)}$, and $A^{(\alpha)}\setminus A^{(\alpha+1)}$ is the set of its isolated points. For $A=X$ these are the derivatives of Definition 6.10 of {cite}`Kechris1995`.
:::

The sets $A^{(\alpha)}$ depend only on the subspace $A$, and not on the space $X$ that contains it.

:::{prf:proposition} Properties of the derivatives
:label: prop-cantor-bendixson-derivatives

Let $X$ be a topological space and $A,B\subseteq X$.

1. If $\alpha\le\beta$, then $A^{(\beta)}\subseteq A^{(\alpha)}$. If $A\subseteq B$, then $A^{(\alpha)}\subseteq B^{(\alpha)}$ for every ordinal $\alpha$.
1. If $A$ is closed, then $A^{(\alpha)}$ is closed and $A^{(\alpha+1)}=\bigl(A^{(\alpha)}\bigr)'$ for every ordinal $\alpha$.
1. $A$ is preperfect if and only if $A^{(\alpha)}=A$ for every ordinal $\alpha$.
1. If $A^{(\alpha+1)}=A^{(\alpha)}$, then $A^{(\beta)}=A^{(\alpha)}$ for every $\beta\ge\alpha$. There is an ordinal $\alpha$ with this property.

:::

:::{prf:proof}
(1) The first claim is clear from the definition. The second one follows by induction on $\alpha$, because $C\subseteq D$ implies $C\cap C'\subseteq D\cap D'$ ({prf:ref}`prop-derived-sets`(2)).

(2) Intersections of closed sets are closed. So it is enough to show that for a closed set $C$ we have $C'\subseteq C$ and $C'$ is closed. The first claim is {prf:ref}`prop-derived-sets`(1). For the second one let $x\in X\setminus C'$. If $x\notin C$, then $X\setminus C$ is a neighbourhood of $x$ that does not meet $C'$. If $x\in C$, there
is an open neighbourhood $U$ of $x$ with $U\cap C=\{x\}$. Then $U\cap C'\subseteq U\cap C=\{x\}$, and $x\notin C'$, so $U$ does not meet $C'$.

(3) If $A$ is preperfect, then $A\cap A'=A$, and all derivatives are equal to $A$ by induction. Conversely $A^{(1)}=A$ says that $A\subseteq A'$.

(4) The first claim follows by induction on $\beta$. If $A^{(\alpha+1)}\neq A^{(\alpha)}$ for all ordinals $\alpha$, the sets $A^{(\alpha)}$ would be pairwise different by (1). But there is no injective map of the class of all ordinals into the set of subsets of $X$.
:::

:::{prf:definition} Perfect kernel, Cantor–Bendixson rank
:label: def-perfect-kernel

Let $X$ be a topological space and $A\subseteq X$. The *perfect kernel* $\mathrm{K}(A)$ of $A$ is the intersection of all derivatives $A^{(\alpha)}$. By {prf:ref}`prop-cantor-bendixson-derivatives`(4) there is an ordinal $\alpha$ with $A^{(\alpha)}=A^{(\alpha+1)}$, and then $\mathrm{K}(A)=A^{(\alpha)}$. The least ordinal $\alpha$ with
this property is the *Cantor–Bendixson rank* of $A$. For Polish spaces see Definitions 6.7 and 6.12 of {cite}`Kechris1995`.
:::

:::{prf:theorem} The perfect kernel
:label: thm-perfect-kernel

Let $X$ be a topological space and $A,B\subseteq X$.

1. The perfect kernel $\mathrm{K}(A)$ is the largest preperfect subset of $A$: it is preperfect, and every preperfect subset of $A$ is contained in $\mathrm{K}(A)$. That there is a largest preperfect subset is contained in Problem 1.7.10 of {cite}`Engelking1989`.
1. If $A\subseteq B$, then $\mathrm{K}(A)\subseteq\mathrm{K}(B)$. Moreover $\mathrm{K}(\mathrm{K}(A))=\mathrm{K}(A)$ and $\mathrm{K}(\emptyset)=\emptyset$.
1. If $A$ is closed, $\mathrm{K}(A)$ is the largest perfect subset of $A$.

:::

:::{prf:proof}
(1) Let $\alpha$ be an ordinal with $\mathrm{K}(A)=A^{(\alpha)}=A^{(\alpha+1)}$. Then $\mathrm{K}(A)\subseteq\mathrm{K}(A)'$, that is, $\mathrm{K}(A)$ is preperfect. If $P\subseteq A$ is preperfect, then $P=P^{(\beta)}\subseteq A^{(\beta)}$ for every ordinal $\beta$ by {prf:ref}`prop-cantor-bendixson-derivatives`(3) and (1), and so
$P\subseteq\mathrm{K}(A)$.

(2) follows from (1).

(3) All derivatives of $A$ are closed by {prf:ref}`prop-cantor-bendixson-derivatives`(2), and so is their intersection. Now the claim follows from (1).
:::

:::{prf:theorem} Cantor–Bendixson rank in second countable spaces
:label: thm-cantor-bendixson-rank

Let $X$ be a second countable space and $A\subseteq X$.

1. The Cantor–Bendixson rank of $A$ is a countable ordinal, and $A\setminus\mathrm{K}(A)$ is countable.
1. If $X$ is a Polish space, $\mathrm{K}(X)$ is the perfect set $P$ of {prf:ref}`thm-cantor-bendixson`. So $X$ is countable if and only if $\mathrm{K}(X)=\emptyset$.

For $A=X$ and Polish spaces $X$ this is Theorem 6.11 of {cite}`Kechris1995`.
:::

:::{prf:proof}
(1) We follow the proofs of Theorems 6.9 and 6.11 of {cite}`Kechris1995`. Subspaces of $X$ are second countable ({prf:ref}`prop-second-countable`(3)), and the derivatives of $A$ depend only on the subspace $A$. So we may assume that $A=X$. Let $(U_n)_{n\in\mathbb{N}}$ be a sequence of open sets that form a base of $X$, and let $\rho$ be the
Cantor–Bendixson rank of $X$. By {prf:ref}`prop-cantor-bendixson-derivatives`(4) we have $X^{(\alpha)}\neq X^{(\alpha+1)}$ for all $\alpha<\rho$.

Let $x\in X\setminus\mathrm{K}(X)$, and let $\beta$ be the least ordinal with $x\notin X^{(\beta)}$. By definition $\beta$ is not $0$ and not a limit ordinal. So $\beta=\alpha+1$, and $x$ is an isolated point of $X^{(\alpha)}$, where $\alpha<\rho$. Let $n(x)$ be a number with $U_{n(x)}\cap X^{(\alpha)}=\{x\}$. We show that the map
$x\mapsto n(x)$ is injective. Let $x\neq y$ be points of $X\setminus\mathrm{K}(X)$ that belong to the ordinals $\alpha\le\gamma$ in this way. Then $y\in X^{(\gamma)}\subseteq X^{(\alpha)}$ and $y\ne x$, and so $y\notin U_{n(x)}$. But $y\in U_{n(y)}$. Hence $n(x)\ne n(y)$, and $X\setminus\mathrm{K}(X)$ is countable. For every
$\alpha<\rho$ there is a point that belongs to $\alpha$. So the set of the ordinals $\alpha<\rho$ is countable, that is, $\rho$ is a countable ordinal.

(2) The set $\mathrm{K}(X)$ is perfect by {prf:ref}`thm-perfect-kernel`(3), and its complement is open, and countable by (1). So $\mathrm{K}(X)=P$ by the uniqueness in {prf:ref}`thm-cantor-bendixson`. If $X$ is countable, then $P=\emptyset$, again by the uniqueness, because $\emptyset$ is perfect. If $\mathrm{K}(X)=\emptyset$, then $X$ is
countable by (1).
:::

:::{prf:definition} Scattered set, scattered space
:label: def-scattered-space

A subset $A$ of a topological space $X$ is *scattered* if $\emptyset$ is the only preperfect subset of $A$, that is, if every nonempty set $B\subseteq A$ has a point that is isolated in the subspace $B$ (Problem 1.7.10 of {cite}`Engelking1989`). The space $X$ is *scattered* if the set $X$ is.
:::

:::{prf:proposition} Scattered sets
:label: prop-scattered-sets

Let $X$ be a topological space and $A\subseteq X$.

1. $A$ is scattered if and only if $\mathrm{K}(A)=\emptyset$, and if and only if $A^{(\alpha)}=\emptyset$ for some ordinal $\alpha$.
1. Subsets of scattered sets are scattered, and discrete subsets of $X$ are scattered.
1. There is exactly one pair of disjoint sets $P,S\subseteq X$ with $X=P\cup S$ such that $P$ is perfect and $S$ is scattered, namely $P=\mathrm{K}(X)$ and $S=X\setminus\mathrm{K}(X)$. The existence is Problem 1.7.10 of {cite}`Engelking1989`.
1. If $X$ is second countable, every scattered subset of $X$ is countable. If $X$ is completely metrizable, every countable closed subset of $X$ is scattered.

:::

:::{prf:proof}
(1) follows from {prf:ref}`thm-perfect-kernel`(1), because $\mathrm{K}(A)$ is one of the derivatives.

(2) The first claim is clear. A discrete set $A$ satisfies $A^{(1)}=A\cap A'=\emptyset$ by {prf:ref}`prop-discrete-subsets`(1).

(3) The set $\mathrm{K}(X)$ is perfect by {prf:ref}`thm-perfect-kernel`(3). A preperfect subset of $X\setminus\mathrm{K}(X)$ is contained in $\mathrm{K}(X)$, and so it is empty. Let $P$ and $S$ be another such pair. Then $P\subseteq\mathrm{K}(X)$. The set $X\setminus P$ is open, and so $\mathrm{K}(X)\setminus P$ is preperfect
({prf:ref}`prop-preperfect-basic`(2)). It is contained in $S$, and therefore empty. Hence $P=\mathrm{K}(X)$.

(4) The first claim follows from (1) and {prf:ref}`thm-cantor-bendixson-rank`(1). Let $X$ be completely metrizable and $A\subseteq X$ countable and closed. The set $\mathrm{K}(A)$ is perfect by {prf:ref}`thm-perfect-kernel`(3). If it were not empty, it would contain a homeomorphic copy of the uncountable space $2^{\mathbb{N}}$ by
{prf:ref}`thm-perfect-cantor`.
:::

:::{prf:example}
:label: ex-cantor-bendixson-derivatives

1. Let $A=\{0\}\cup\{\frac1n:n\ge1\}\cup\{\frac1n+\frac1m:n,m\ge1\}\subseteq\mathbb{R}$. Then $A^{(1)}=\{0\}\cup\{\frac1n:n\ge1\}$, $A^{(2)}=\{0\}$ and $A^{(3)}=\emptyset$. So $A$ is a scattered compact space of Cantor–Bendixson rank $3$.
1. The set $\mathbb{Q}\subseteq\mathbb{R}$ is preperfect. So $\mathbb{Q}^{(\alpha)}=\mathbb{Q}$ for all $\alpha$, and the rank is $0$. The countable space $\mathbb{Q}$ is not scattered, and in {prf:ref}`prop-scattered-sets`(4) the condition that the subset is closed cannot be omitted.
1. For $A=[0,1]\cup\mathbb{Z}\subseteq\mathbb{R}$ we have $A^{(1)}=[0,1]=\mathrm{K}(A)$, and the rank is $1$.

:::

% formalisation-note

{prf:ref}`def-cantor-bendixson-derivative`, {prf:ref}`prop-cantor-bendixson-derivatives`, the perfect kernel and {prf:ref}`thm-perfect-kernel` are formalised in Mathlib, in the file `Topology/CantorBendixson.lean` by Zikang Yu.
