(sec-galois-connections)=
# Galois connections

A Galois connection between partially ordered sets is a pair of maps, each determined by the other, under which an inequality between a value of the first map and an element is the same as an inequality between the argument and the value of the second map. The two maps are monotone, and each element lies on the expected side of the composite. An order isomorphism gives a Galois connection whose maps are inverse, and a Galois insertion or coinsertion is a Galois connection in which one composite is the identity.

This page contains the following statements.

* {prf:ref}`def-monotone-map`: monotone maps.
* {prf:ref}`def-galois-connection`: Galois connections.
* {prf:ref}`ex-subset-galois-connection`: intersection with a fixed subset.
* {prf:ref}`prop-galois-connection-inequalities`: monotonicity, and the unit and counit inequalities.
* {prf:ref}`def-galois-insertion`: Galois insertions.
* {prf:ref}`def-galois-coinsertion`: Galois coinsertions.
* {prf:ref}`prop-order-iso-galois`: order isomorphisms.

Partial orders are those of {prf:ref}`def-chain-partial-order`. A set of sets is ordered by inclusion, as there.

:::{prf:definition} Monotone map
:label: def-monotone-map

A map $f\colon P\to Q$ between partially ordered sets is *monotone* if $x\leq y$ implies $f(x)\leq f(y)$. For a self-map of a complete lattice this is the meaning fixed in {prf:ref}`def-transfinite-iteration`.
:::

:::{prf:definition} Galois connection
:label: def-galois-connection

Let $P$ and $Q$ be partially ordered sets. A *Galois connection* between $P$ and $Q$ is a pair of maps $l\colon P\to Q$ and $u\colon Q\to P$ such that, for all $a\in P$ and $b\in Q$,

$$
l(a)\leq b\quad\text{if and only if}\quad a\leq u(b).
$$

The map $l$ is the *lower adjoint* and the map $u$ is the *upper adjoint*.
:::

:::{prf:example} Intersection with a fixed subset
:label: ex-subset-galois-connection

Let $X$ be a set, let $C\subseteq X$, and let $\mathcal{P}(X)$ be the set of subsets of $X$, ordered by inclusion. The maps $l(A)=A\cap C$ and $u(B)=B\cup(X\setminus C)$ form a Galois connection between $\mathcal{P}(X)$ and itself.
:::

:::{prf:proof}
Let $A,B\subseteq X$. If $A\cap C\subseteq B$ and $x\in A$, then either $x\in C$, in which case $x\in A\cap C\subseteq B$, or $x\notin C$, in which case $x\in X\setminus C$. Thus $A\subseteq B\cup(X\setminus C)$. Conversely, if $A\subseteq B\cup(X\setminus C)$ and $x\in A\cap C$, then $x\in B\cup(X\setminus C)$ and $x\notin X\setminus C$, so $x\in B$. Therefore $A\cap C\subseteq B$ if and only if $A\subseteq B\cup(X\setminus C)$. The composite is $u(l(A))=(A\cap C)\cup(X\setminus C)$. This equals $A\cup(X\setminus C)$, because

$$
(A\cap C)\cup(X\setminus C)=(A\cup(X\setminus C))\cap(C\cup(X\setminus C))=A\cup(X\setminus C).
$$
:::

:::{prf:proposition} Monotonicity and the unit and counit
:label: prop-galois-connection-inequalities

Let $(l,u)$ be a Galois connection between partially ordered sets $P$ and $Q$, with $l\colon P\to Q$ and $u\colon Q\to P$.

1. The maps $l$ and $u$ are monotone.
1. For every $a\in P$, $a\leq u(l(a))$.
1. For every $b\in Q$, $l(u(b))\leq b$.
:::

:::{prf:proof}
(2) Since $l(a)\leq l(a)$, the defining equivalence gives $a\leq u(l(a))$.
(3) Since $u(b)\leq u(b)$, the same equivalence gives $l(u(b))\leq b$.
(1) Let $a\leq a'$ in $P$. By (2), $a'\leq u(l(a'))$, so $a\leq u(l(a'))$ and therefore $l(a)\leq l(a')$. Let $b\leq b'$ in $Q$. By (3), $l(u(b))\leq b\leq b'$, so $u(b)\leq u(b')$.
:::

:::{prf:definition} Galois insertion
:label: def-galois-insertion

A *Galois insertion* is a Galois connection $(l,u)$ between partially ordered sets $P$ and $Q$, with $l\colon P\to Q$ and $u\colon Q\to P$, such that $l(u(b))=b$ for every $b\in Q$. Equivalently, $b\leq l(u(b))$ for every $b\in Q$.
:::

:::{prf:proof}
By {prf:ref}`prop-galois-connection-inequalities`(3), $l(u(b))\leq b$ for every $b\in Q$. In a partial order, $l(u(b))=b$ if and only if $b\leq l(u(b))$ as well.
:::

:::{prf:definition} Galois coinsertion
:label: def-galois-coinsertion

A *Galois coinsertion* is a Galois connection $(l,u)$ between partially ordered sets $P$ and $Q$, with $l\colon P\to Q$ and $u\colon Q\to P$, such that $u(l(a))=a$ for every $a\in P$. Equivalently, $u(l(a))\leq a$ for every $a\in P$.
:::

:::{prf:proof}
By {prf:ref}`prop-galois-connection-inequalities`(2), $a\leq u(l(a))$ for every $a\in P$. Equality holds if and only if $u(l(a))\leq a$ as well.
:::

:::{prf:proposition} Order isomorphisms
:label: prop-order-iso-galois

Let $P$ and $Q$ be partially ordered sets, and let $e\colon P\to Q$ be a bijection such that $a\leq b$ if and only if $e(a)\leq e(b)$, for all $a,b\in P$. Write $e^{-1}$ for the inverse map. Then $(e,e^{-1})$ is a Galois connection between $P$ and $Q$.
:::

:::{prf:proof}
Let $a\in P$ and $b\in Q$. Applying the hypothesis to $a$ and $e^{-1}(b)$ gives $a\leq e^{-1}(b)$ if and only if $e(a)\leq e(e^{-1}(b))$. The right-hand side is $e(a)\leq b$.
:::

% history

Ore's Galois connexion of 1944 is a pair of order-inverting maps $\varphi$ and $\psi$ such that $p$ is contained in
$\psi(\varphi(p))$ and $q$ is contained in $\varphi(\psi(q))$ (Section 2, pp. 495–496 of {cite}`Ore1944`). That is not the
monotone adjoint form of {prf:ref}`def-galois-connection`, in which $l(a)\leq b$ if and only if $a\leq u(b)$.
The two formulations differ by which order the maps reverse. The page uses the adjoint form, and it does not
attribute that form. It does not attribute the monotone maps, the inequalities for a Galois connection, the Galois
insertions and coinsertions, or the order isomorphisms treated on the page.

% formalisation-note

The formalisation note is written in a later pass.
