(sec-closure-operators)=
# Closure operators

A closure operator on a partially ordered set is a monotone map that sends every element upwards and does not move an element it has already produced. The elements left fixed are exactly the values of the operator. Every Galois connection determines such an operator by composing the upper adjoint after the lower adjoint.

For example, let $B$ be a subset of a set $X$. On the set of the subsets of $X$, ordered by inclusion, the map $A\mapsto A\cup B$ is a closure operator. The elements that it leaves fixed are the subsets of $X$ that contain $B$. Another example comes from an algebra $A$ ({prf:ref}`def-algebra`): the map that sends a subset $E$ of $A\times A$ to the least congruence of $A$ that contains $E$ ({prf:ref}`prop-congruence-lattice`(1)) is a closure operator, and the elements that it leaves fixed are the congruences of $A$.

This page contains the following statements.

* {prf:ref}`def-closure-operator`: closure operators.
* {prf:ref}`def-closed-elements`: closed elements.
* {prf:ref}`prop-closed-elements-range`: the closed elements are the range.
* {prf:ref}`thm-galois-connection-closure`: the closure operator of a Galois connection.
* {prf:ref}`thm-lower-adjoint-closure`: the closure operator of a lower adjoint.

Partial orders and monotone maps are those of {prf:ref}`def-chain-partial-order` and {prf:ref}`def-monotone-map`, and Galois connections those of {prf:ref}`def-galois-connection`. For the connection of {prf:ref}`ex-subset-galois-connection`, the closure operator of {prf:ref}`thm-galois-connection-closure` sends $A$ to $A\cup(X\setminus C)$.

:::{prf:definition} Closure operator
:label: def-closure-operator

A *closure operator* on a partially ordered set $P$ is a monotone map $c\colon P\to P$ such that $x\leq c(x)$ for every $x\in P$ and $c(c(x))=c(x)$ for every $x\in P$.
:::

:::{prf:definition} Closed elements
:label: def-closed-elements

Let $c$ be a closure operator on a partially ordered set $P$. An element $x\in P$ is *closed* when $c(x)=x$. The set of closed elements, ordered by the order of $P$, is denoted by $P_c$.
:::

:::{prf:proposition} Closed elements and the range
:label: prop-closed-elements-range

Let $c$ be a closure operator on a partially ordered set $P$. The closed elements are exactly the values of $c$: an element $x\in P$ satisfies $c(x)=x$ if and only if $x=c(y)$ for some $y\in P$.
:::

:::{prf:proof}
If $c(x)=x$, then $x=c(x)$. If $x=c(y)$, then $c(x)=c(c(y))=c(y)=x$.
:::

:::{prf:theorem} Closure operator of a Galois connection
:label: thm-galois-connection-closure

Let $(l,u)$ be a Galois connection between partially ordered sets $P$ and $Q$, with $l\colon P\to Q$ and $u\colon Q\to P$. The map $c\colon P\to P$ given by $c(x)=u(l(x))$ is a closure operator on $P$.
:::

:::{prf:proof}
By {prf:ref}`prop-galois-connection-inequalities`(1), both $l$ and $u$ are monotone, so $c$ is monotone. By part (2) of that proposition, $x\leq u(l(x))=c(x)$ for every $x\in P$. For the idempotence, take any $b\in Q$. Part (3) gives $l(u(b))\leq b$, and monotonicity of $u$ gives $u(l(u(b)))\leq u(b)$. Part (2), applied to $u(b)$, gives $u(b)\leq u(l(u(b)))$. The two inequalities and antisymmetry yield $u(l(u(b)))=u(b)$. Taking $b=l(x)$ gives $c(c(x))=u(l(u(l(x))))=u(l(x))=c(x)$.
:::

:::{prf:theorem} Closure operator of a lower adjoint
:label: thm-lower-adjoint-closure

Let $P$ and $Q$ be partially ordered sets, and let $u\colon Q\to P$. A map $l\colon P\to Q$ is a *lower adjoint* of $u$ when $(l,u)$ is a Galois connection. If $l$ is a lower adjoint of $u$, then $x\mapsto u(l(x))$ is a closure operator on $P$.
:::

:::{prf:proof}
The map is the closure operator of {prf:ref}`thm-galois-connection-closure`.
:::

% history

Kuratowski gave axioms for the closure of a set of points in 1922 {cite:p}`Kuratowski1922Closure`. Ore treated closure
operations on an arbitrary partially ordered set in 1944. His closure $\bar{a}$ of an element $a$ satisfies three
conditions: it contains $a$, which he writes with the symbol $\supset$, the closure of a closure is the closure itself, and
$a\supset b$ implies $\bar{a}\supset\bar{b}$ (Section 1, p. 494 of {cite}`Ore1944`). These are the conditions of
{prf:ref}`def-closure-operator`, where the order is written $\leq$. An element is closed there, as in
{prf:ref}`def-closed-elements`, if it equals its closure, and {prf:ref}`prop-closed-elements-range` is from
the same place (Section 1, pp. 494 and 496 of {cite}`Ore1944`).

In the same paper the composite of the two maps of a Galois connexion is a closure operation, and its closed elements are
the values of the second map (Section 2, Theorem 2, p. 496 of {cite}`Ore1944`). Ore's maps invert the order, and those of
{prf:ref}`def-galois-connection` are monotone; one form becomes the other when one of the two orders is reversed.
{prf:ref}`thm-galois-connection-closure` is the monotone form of the first statement.

For monotone maps, the theorem is in the book of Gierz, Hofmann, Keimel, Lawson, Mislove, and Scott,
where closure operators are defined as here (Definition O-3.8, p. 26 of {cite}`GierzEtAl2003`) and where it is also proved
that, conversely, every closure operator is obtained from a Galois connection
(Proposition O-3.10, p. 27 of {cite}`GierzEtAl2003`). {prf:ref}`thm-lower-adjoint-closure` is the same statement for a map
that has a lower adjoint.

% formalisation-note

The statements are formalised in Mathlib, in the file `Order/Closure.lean`, by Bhavik Mehta and Yaël Dillies. Closure operators and lower adjoints are defined there for orders that need not be antisymmetric.
