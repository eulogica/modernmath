(sec-galois-connections)=
# Galois connections

A Galois connection between partially ordered sets is a pair of maps, each determined by the other, under which an inequality between a value of the first map and an element is the same as an inequality between the argument and the value of the second map. The two maps are monotone, and each element lies on the expected side of the composite. An order isomorphism gives a Galois connection whose maps are inverse, and a Galois insertion or coinsertion is a Galois connection in which one composite is the identity. This holds exactly when one of the two maps is surjective, and exactly when the other is injective.

For example, the inclusion of $\mathbb{Z}$ into $\mathbb{R}$ and the map that sends a real number $x$ to the greatest integer $\lfloor x\rfloor$ that is at most $x$ form a Galois connection: an integer $n$ satisfies $n\le x$ if and only if it satisfies $n\le\lfloor x\rfloor$.

This page contains the following statements.

* {prf:ref}`def-monotone-map`: monotone maps.
* {prf:ref}`def-galois-connection`: Galois connections.
* {prf:ref}`ex-subset-galois-connection`: intersection with a fixed subset.
* {prf:ref}`prop-galois-connection-inequalities`: monotonicity, and the unit and counit inequalities.
* {prf:ref}`def-galois-insertion`: Galois insertions.
* {prf:ref}`def-galois-coinsertion`: Galois coinsertions.
* {prf:ref}`prop-galois-insertion-surjective`: surjective and injective adjoints.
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

Let $X$ be a set, let $C\subseteq X$, and let $\mathcal{P}(X)$ be the set of subsets of $X$, ordered by inclusion. The maps $l(A)=A\cap C$ and $u(B)=B\cup(X\setminus C)$ form a Galois connection between $\mathcal{P}(X)$ and itself. The composite is $u(l(A))=A\cup(X\setminus C)$.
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

:::{prf:proposition} Surjective and injective adjoints
:label: prop-galois-insertion-surjective

Let $(l,u)$ be a Galois connection between partially ordered sets $P$ and $Q$, with $l\colon P\to Q$ and $u\colon Q\to P$.

1. The connection is a Galois insertion if and only if $l$ is surjective, and also if and only if $u$ is injective.
1. The connection is a Galois coinsertion if and only if $u$ is surjective, and also if and only if $l$ is injective.
:::

:::{prf:proof}
For all $a\in P$ and $b\in Q$,

$$
l(u(l(a)))=l(a)\quad\text{and}\quad u(l(u(b)))=u(b).
$$

For the first equality, $a\leq u(l(a))$ by {prf:ref}`prop-galois-connection-inequalities`(2), so $l(a)\leq l(u(l(a)))$, because $l$ is monotone, and $l(u(l(a)))\leq l(a)$ by part (3) of that proposition, applied to $l(a)$. For the second, $l(u(b))\leq b$ by part (3), so $u(l(u(b)))\leq u(b)$, because $u$ is monotone, and $u(b)\leq u(l(u(b)))$ by part (2), applied to $u(b)$.

(1) If $l(u(b))=b$ for every $b\in Q$, then every element of $Q$ is a value of $l$, and $u(b)=u(b')$ implies $b=l(u(b))=l(u(b'))=b'$; so $l$ is surjective and $u$ is injective. If $l$ is surjective and $b=l(a)$, then $l(u(b))=l(u(l(a)))=l(a)=b$. If $u$ is injective, then the equality $u(l(u(b)))=u(b)$ gives $l(u(b))=b$.

(2) If $u(l(a))=a$ for every $a\in P$, then every element of $P$ is a value of $u$, and $l(a)=l(a')$ implies $a=u(l(a))=u(l(a'))=a'$; so $u$ is surjective and $l$ is injective. If $u$ is surjective and $a=u(b)$, then $u(l(a))=u(l(u(b)))=u(b)=a$. If $l$ is injective, then the equality $l(u(l(a)))=l(a)$ gives $u(l(a))=a$.
:::

:::{prf:proposition} Order isomorphisms
:label: prop-order-iso-galois

Let $P$ and $Q$ be partially ordered sets, and let $e\colon P\to Q$ be a bijection such that $a\leq b$ if and only if $e(a)\leq e(b)$, for all $a,b\in P$. Write $e^{-1}$ for the inverse map. Then $(e,e^{-1})$ is a Galois connection between $P$ and $Q$.
:::

:::{prf:proof}
Let $a\in P$ and $b\in Q$. Applying the hypothesis to $a$ and $e^{-1}(b)$ gives $a\leq e^{-1}(b)$ if and only if $e(a)\leq e(e^{-1}(b))$. The right-hand side is $e(a)\leq b$.
:::

% history

In Galois theory, the inclusions between fields correspond to the inclusions between groups of automorphisms, in the
reverse order. Ore studied in 1944 the pairs of maps of this kind between two partially ordered sets, under the name of
Galois connexions {cite:p}`Ore1944`. They are pairs of order-inverting maps $\varphi$ and $\psi$ such that $p$ is contained in
$\psi(\varphi(p))$ and $q$ is contained in $\varphi(\psi(q))$ (Section 2, pp. 495–496 of {cite}`Ore1944`).

The two maps of {prf:ref}`def-galois-connection` are monotone, by
{prf:ref}`prop-galois-connection-inequalities`, and do not invert the order. If the order of one of the two sets
is replaced by the reverse order, then each of the two forms becomes the other. Both are in use
(Old notes of Section O-3, p. 35 of {cite}`GierzEtAl2003`).

A Galois connection in the monotone form is a pair of adjoint functors, in the sense of {prf:ref}`def-adjunction`,
between ordered sets regarded as categories. Lawvere noticed this early on
(Old notes of Section O-3, p. 35 of {cite}`GierzEtAl2003`). The words lower adjoint and upper adjoint were chosen by
Gierz, Hofmann, Keimel, Lawson, Mislove, and Scott because left adjoint and right adjoint had been used
in both senses (Section O-3, p. 23 of {cite}`GierzEtAl2003`).

{prf:ref}`def-galois-connection` is that of their book, where the monotonicity of the two maps is part of the
definition (Definition O-3.1, p. 22 of {cite}`GierzEtAl2003`). Parts (2) and (3) of
{prf:ref}`prop-galois-connection-inequalities` are contained in Theorem O-3.6 of the book (p. 25 of {cite}`GierzEtAl2003`), and
{prf:ref}`prop-galois-insertion-surjective` is its Proposition O-3.7 (p. 26 of {cite}`GierzEtAl2003`). The Galois
insertions and coinsertions have no name there; their names here are those of Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the files `Defs.lean` and `Basic.lean` of the folder `Order/GaloisConnection`, by Johannes Hölzl, for orders that need not be antisymmetric. Monotone maps are defined in the file `Order/Monotone/Defs.lean`, by Jeremy Avigad, Mario Carneiro, and Yaël Dillies. {prf:ref}`ex-subset-galois-connection` is a case of a theorem on Heyting algebras in the file `Order/Heyting/Basic.lean`, by Yaël Dillies. Of {prf:ref}`prop-galois-insertion-surjective`, those files contain the implications from an insertion or a coinsertion to surjectivity and injectivity. The converse for a surjective map follows at once from a theorem there, by which an element is a value of one of the two maps if and only if the composite fixes it. The converse for an injective map is not stated.
